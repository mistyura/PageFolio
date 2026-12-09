'use strict';
// 区分C 1行を、利用者の採用承認に基づき台帳（06-MANUAL-EVIDENCE.json）へ pass として記録する。
//
// 使い方（作業ツリー直下で実行。必ず dry-run を先に行う）:
//   node .planning/phases/06-release-validation/06-section-c-adopt.cjs <phaseDir(絶対)> <.planning/tmp(絶対)> <spec.json> [--write]
//
// 前提: 同じ run に evidence/section-c-inspect.json・section-c-stop.json・verify-after-stop.json・
//       section-c-observations.json（06-section-c-record.cjs --write の出力）がそろっていること。
// 拒否条件: 台帳 target との不一致、停止後 verify_copy が ok でない/undeclared あり、stop が closed でない、
//       primary 不一致、未観察項目あり、台帳行が not-run でない、spec の observations が必須観測を欠く。
// --write: run の manifest と evidence/ 全体を 06-05-evidence/<card>-<stamp>-raw/ へ写し（copies.json に SHA-256）、
//       回答原文と採用判断を 06-05-evidence/<card>-<stamp>.json に保存してから台帳行を更新する。
// spec の例: 06-section-c-specs/X01_missing.json
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const [phase, tmp, specPath, mode] = process.argv.slice(2);
const write = mode === '--write';
const sha = (b) => crypto.createHash('sha256').update(b).digest('hex');
const rel = (p) => path.relative(phase, p).split(path.sep).join('/');
const fail = (m) => { throw new Error(m); };
const readJ = (p) => JSON.parse(fs.readFileSync(p, 'utf8').replace(/^﻿/, ''));
const s = readJ(specPath);

const ledgerPath = path.join(phase, '06-MANUAL-EVIDENCE.json');
const ledgerText = fs.readFileSync(ledgerPath, 'utf8');
const ledger = JSON.parse(ledgerText);
const target = ledger.target;
const subrows = ledger.cases.flatMap((c) => c.subrows || []);
const ev = path.join(phase, '06-05-evidence');
const files = [];

const run = path.join(tmp, `release-uat-${s.runId}`);
const manifest = readJ(path.join(run, 'manifest.json'));
const inspect = readJ(path.join(run, 'evidence/section-c-inspect.json'));
const stop = readJ(path.join(run, 'evidence/section-c-stop.json'));
const verify = readJ(path.join(run, 'evidence/verify-after-stop.json'));
const obs = readJ(path.join(run, 'evidence/section-c-observations.json'));
if (manifest.run_id !== s.runId) fail('run_id 不一致');
for (const k of ['exe_sha256', 'tree_sha256', 'version']) if (manifest.source[k] !== target[k]) fail(`${k} 不一致`);
if (manifest.source.report_run_id !== target.final_run_id) fail('report_run_id 不一致');
if (!verify.ok || verify.undeclared.length || verify.distribution_changed.length || verify.exe_sha256 !== target.exe_sha256) fail('verify 不成立');
if (!(stop.length >= 1 && stop.every((x) => ['closed', 'already-exited'].includes(x.result)) && stop.some((x) => x.pid === s.pid && x.result === 'closed'))) fail('stop 想定外');
const primary = inspect.processes.find((p) => p.role === 'primary');
if (primary.pid !== s.pid || primary.identity !== 'same') fail('primary 不一致');
if (obs.card !== s.card && obs.row !== s.card && !JSON.stringify(obs).includes(s.card)) fail('observations のカード不一致');
if (obs.fields_without_observation.length) fail('未観察項目あり');
for (const f of s.requiredFiles || []) if (!fs.existsSync(path.join(run, f))) fail(`必要な原本なし: ${f}`);

const row = subrows.find((r) => r.card === s.card);
if (!row) fail('台帳行なし');
if (row.status !== 'not-run' || row.run_id !== '') fail('未実施ではない');
const missingObs = row.required_observations.filter((k) => !(k in s.observations));
if (missingObs.length) fail('spec の観察不足: ' + missingObs);

const base = `${s.card.replace('/', '_').replace('@', '_at_')}-${s.stamp}`;
const srcs = ['manifest.json', ...fs.readdirSync(path.join(run, 'evidence')).sort().map((f) => `evidence/${f}`)];
const copies = srcs.map((src) => {
  const bytes = fs.readFileSync(path.join(run, src));
  files.push({ dest: path.join(ev, `${base}-raw`, src), bytes });
  return { source: path.join(run, src), copy: `${base}-raw/${src}`, sha256: sha(bytes) };
});
const copiesPath = path.join(ev, `${base}-raw`, 'copies.json');
files.push({ dest: copiesPath, bytes: Buffer.from(JSON.stringify(copies, null, 2) + '\n') });
const session = {
  card: s.card, run_id: s.runId,
  recorded_by: 'Claude Code セッション（/gsd-execute-phase 06）',
  provenance: '利用者が Claude Code セッションへ直接返信した原文。observed_at は返信受領時刻の概算。',
  answers: s.answers,
  adoption: { decision: '採用', note: s.adoptionNote },
  verify_after_stop: verify, stop, raw_copies: copies,
};
const sessionBytes = Buffer.from(JSON.stringify(session, null, 2) + '\n');
const sessionPath = path.join(ev, `${base}.json`);
files.push({ dest: sessionPath, bytes: sessionBytes });

Object.assign(row, {
  status: 'pass',
  preparation: { status: 'prepared', run_id: s.runId, note: s.note },
  observations: s.observations,
  answer: `${s.card.split('/')[0]} ${s.card.split('/')[1].split('@')[0]} production-exe：` + s.answers.map((a) => a.text).join(' → '),
  raw_inputs: s.answers,
  run_id: s.runId,
  observed_at: s.observedAt,
  environment: {
    os: 'Windows-11-10.0.26300',
    observer_python: inspect.observer.python, observer_tk: inspect.observer.tk,
    exe_embedded_python: inspect.exe_embedded.python,
    elevated: primary.elevated, session_id: primary.session_id,
  },
  binary_sha256: verify.exe_sha256,
  input_manifest_sha256: target.input_manifest_sha256,
  observation_basis: {
    answer_file: rel(sessionPath), answer_file_sha256: sha(sessionBytes),
    raw_copy_manifest: rel(copiesPath),
    verify_after_stop: { ok: verify.ok, undeclared: verify.undeclared, overlay_changed: verify.overlay_changed, tree_sha256: verify.tree_sha256 },
    section_c_observations_sha256: copies.find((c) => c.copy.endsWith('section-c-observations.json')).sha256,
    limitations: s.limitations || 'Computer Use は利用不可。画面の機械観測は PrintWindow 画像で代替。',
  },
});
ledger.updated_at = new Date().toISOString();
console.log(JSON.stringify({ mode: write ? 'write' : 'dry-run', card: s.card, copies: copies.length, passes: subrows.filter((r) => r.status === 'pass').length }));
if (!write) return;
for (const f of files) {
  fs.mkdirSync(path.dirname(f.dest), { recursive: true });
  fs.writeFileSync(f.dest, f.bytes, { flag: 'wx' });
  if (sha(fs.readFileSync(f.dest)) !== sha(f.bytes)) fail('copy hash 不一致');
}
if (fs.readFileSync(ledgerPath, 'utf8') !== ledgerText) fail('台帳が途中で変更された');
fs.writeFileSync(ledgerPath, JSON.stringify(ledger, null, 2) + '\n');
