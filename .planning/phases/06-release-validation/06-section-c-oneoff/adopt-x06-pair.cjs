'use strict';
// X06 2件（再採取 run）を利用者の採用承認に基づき台帳へ記録する。
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const [phase, tmp, mode] = process.argv.slice(2);
const write = mode === '--write';
const sha = (b) => crypto.createHash('sha256').update(b).digest('hex');
const rel = (p) => path.relative(phase, p).split(path.sep).join('/');
const fail = (m) => { throw new Error(m); };
const readJ = (p) => JSON.parse(fs.readFileSync(p, 'utf8').replace(/^﻿/, ''));

const ledgerPath = path.join(phase, '06-MANUAL-EVIDENCE.json');
const ledgerText = fs.readFileSync(ledgerPath, 'utf8');
const ledger = JSON.parse(ledgerText);
const target = ledger.target;
const subrows = ledger.cases.flatMap((c) => c.subrows || []);
const ev = path.join(phase, '06-05-evidence');
const files = [];
const approval = { at: '2026-12-09T14:04:00+09:00', key: 'adoption', attempt: 1, text: '2件とも採用', rejected: null, role: 'adoption-approval' };

const specs = [
  {
    card: 'X06/about-version-match@production-exe',
    runId: 'bd97e22d98b947d5a99fb30c128effc4', pid: 3276, stamp: '20261209T045711Z',
    answers: [
      { at: '2026-12-09T13:56:30+09:00', key: 'title_and_about', attempt: 1, text: 'タイトル:Pagefolio /About:Pagefolio について', rejected: 'About はダイアログ見出しで版文字列ではないため、本文の版の行（見出し直下の灰色文字）を読むよう依頼。画像の値は提示していない' },
      { at: '2026-12-09T13:58:00+09:00', key: 'about_version_text', attempt: 1, text: 'v1.10.2', rejected: null },
      approval,
    ],
    observedAt: '2026-12-09T04:58:00+00:00',
    observations: (e) => ({
      about_version_text: { value: 'v1.10.2', basis: '利用者の直接回答「v1.10.2」と PrintWindow 画像 printwindow-about-0.png（About 本文の見出し直下に v1.10.2）が一致' },
      matches_folder_and_report: { value: true, basis: `version-check.json: folder_name=${e.check.folder_name} / report_version=${e.check.report_version} / app_version=${e.check.app_version} が About 表示 v1.10.2 と一致` },
      title_unchanged: { value: true, basis: `inspect で primary PID ${e.pid} の本体 TkTopLevel タイトル "PageFolio"（About 表示中も同じ）。利用者回答「タイトル:Pagefolio」（大小文字の表記差のみ）` },
    }),
    precheck: (e) => {
      if (!(e.check.folder_name === 'PageFolio-v1.10.2' && e.check.report_version === 'v1.10.2' && e.check.app_version === 'v1.10.2')) fail('版照合元不一致');
      const shot = readJ(path.join(e.run, 'evidence/printwindow-about.json'));
      if (!shot.windows.some((w) => w.title === 'PageFolio について' && w.file === 'printwindow-about-0.png')) fail('About 画像記録なし');
    },
    note: '世代5隔離copy。設定不存在を事前宣言（overlay None）。PrintWindow で About を画像取得。初回試行 59d6b4bb は attempts 参照。',
  },
  {
    card: 'X06/sample-llm-ui-read@production-exe',
    runId: 'e2462c6d6741473f8bc091172c819bb6', pid: 25740, stamp: '20261209T050100Z',
    answers: [
      { at: '2026-12-09T14:00:40+09:00', key: 'loaded_text_head', attempt: 1, text: '画像から読み取れるすべてのテキストを、欠落させることなく正確に文字起こししてください。', rejected: null },
      { at: '2026-12-09T14:00:40+09:00', key: 'notice', attempt: 1, text: 'ocr_custom_prompt.mdと連動中 - 適用時にこの欄の内容をファイルへ保存します', rejected: null },
      approval,
    ],
    observedAt: '2026-12-09T05:01:00.163474+00:00',
    observations: () => ({
      copied_sample_loaded: { value: true, basis: '同梱 ocr_custom_prompt_sample.md を ocr_custom_prompt.md として個別コピー（hash 03ec2d06… 同一）。LLM 設定のカスタムプロンプト欄に読み込まれ、注記「ocr_custom_prompt.md と連動中」を利用者回答と PrintWindow 画像 printwindow-llm-0.png で確認。キャンセルで閉じ、サンプル・コピーとも前後 hash 不変' },
      loaded_text_head: { value: '画像から読み取れるすべてのテキストを、欠落させることなく正確に文字起こししてください。', basis: '利用者の直接回答と、コピーしたファイルの1行目（sample-before.json）・PrintWindow 画像が一致' },
    }),
    precheck: (e) => {
      const b = readJ(path.join(e.run, 'evidence/sample-before.json'));
      const a = readJ(path.join(e.run, 'evidence/sample-after.json'));
      const h = '03ec2d06b184282974d32be00f228bc37126c79b58aa9ec6e5fc38633e648e5d';
      if (![b.sample_sha256, b.copied_sha256, a.sample_sha256, a.copied_sha256].every((x) => x === h)) fail('サンプル hash 不一致');
      if (e.manifest.overlay['ocr_custom_prompt.md'] !== h) fail('overlay 宣言 hash 不一致');
      const shot = readJ(path.join(e.run, 'evidence/printwindow-llm.json'));
      if (!shot.windows.some((w) => w.title === 'LLM 設定' && w.file === 'printwindow-llm-0.png')) fail('LLM 画像記録なし');
    },
    note: '世代5隔離copy。設定不存在と、同梱サンプルの ocr_custom_prompt.md への個別コピーを事前宣言。PrintWindow で LLM 設定を画像取得。初回試行 f2361f06 は attempts 参照。',
  },
];

const summary = [];
for (const s of specs) {
  const run = path.join(tmp, `release-uat-${s.runId}`);
  const manifest = readJ(path.join(run, 'manifest.json'));
  const inspect = readJ(path.join(run, 'evidence/section-c-inspect.json'));
  const stop = readJ(path.join(run, 'evidence/section-c-stop.json'));
  const verify = readJ(path.join(run, 'evidence/verify-after-stop.json'));
  const obs = readJ(path.join(run, 'evidence/section-c-observations.json'));
  const check = fs.existsSync(path.join(run, 'evidence/version-check.json')) ? readJ(path.join(run, 'evidence/version-check.json')) : null;
  if (manifest.run_id !== s.runId) fail('run_id 不一致');
  for (const k of ['exe_sha256', 'tree_sha256', 'version']) if (manifest.source[k] !== target[k]) fail(`${k} 不一致`);
  if (manifest.source.report_run_id !== target.final_run_id) fail('report_run_id 不一致');
  if (manifest.overlay['pagefolio_settings.json'] !== null) fail('設定不存在の宣言なし');
  if (!verify.ok || verify.undeclared.length || verify.distribution_changed.length || verify.exe_sha256 !== target.exe_sha256) fail(`${s.card}: verify 不成立`);
  if (!(stop.length === 1 && stop[0].pid === s.pid && stop[0].result === 'closed')) fail('stop 想定外');
  const primary = inspect.processes.find((p) => p.role === 'primary');
  if (primary.pid !== s.pid || primary.identity !== 'same') fail('primary 不一致');
  if (!primary.windows.some((w) => w.visible && w.class === 'TkTopLevel' && w.title === 'PageFolio')) fail('本体タイトル観測なし');
  if (obs.fields_without_observation.length) fail('未観察項目あり');
  const e = { run, manifest, check, pid: s.pid };
  s.precheck(e);

  const row = subrows.find((r) => r.card === s.card);
  if (row.status !== 'not-run' || row.run_id !== '') fail(`${s.card}: 未実施ではない`);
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
    adoption: { decision: '採用', note: '停止後 verify_copy ok=true・本人回答・PrintWindow 画像・機械照合を提示した上で利用者が「2件とも採用」を選択。' },
    verify_after_stop: verify, stop, raw_copies: copies,
  };
  const sessionBytes = Buffer.from(JSON.stringify(session, null, 2) + '\n');
  const sessionPath = path.join(ev, `${base}.json`);
  files.push({ dest: sessionPath, bytes: sessionBytes });

  Object.assign(row, {
    status: 'pass',
    preparation: { status: 'prepared', run_id: s.runId, note: s.note },
    observations: s.observations(e),
    answer: `X06 ${s.card.split('/')[1].split('@')[0]} production-exe：` + s.answers.map((a) => a.text).join(' → '),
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
      limitations: 'Computer Use は利用不可。画面の機械観測は PrintWindow 画像で代替。',
    },
  });
  summary.push({ card: s.card, copies: copies.length });
}
ledger.updated_at = new Date().toISOString();
console.log(JSON.stringify({ mode: write ? 'write' : 'dry-run', summary, passes: subrows.filter((r) => r.status === 'pass').length }));
if (!write) return;
for (const f of files) {
  fs.mkdirSync(path.dirname(f.dest), { recursive: true });
  fs.writeFileSync(f.dest, f.bytes, { flag: 'wx' });
  if (sha(fs.readFileSync(f.dest)) !== sha(f.bytes)) fail('copy hash 不一致');
}
if (fs.readFileSync(ledgerPath, 'utf8') !== ledgerText) fail('台帳が途中で変更された');
fs.writeFileSync(ledgerPath, JSON.stringify(ledger, null, 2) + '\n');
