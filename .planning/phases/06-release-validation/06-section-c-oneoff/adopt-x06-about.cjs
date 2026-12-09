'use strict';
// X06/about-version-match@production-exe を利用者の採用承認に基づき台帳へ記録する。
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const phase = process.argv[2];
const run = process.argv[3];
const write = process.argv[4] === '--write';
const card = 'X06/about-version-match@production-exe';
const stamp = '20261209T043903Z';
const base = `X06_about-version-match_at_production-exe-${stamp}`;
const sha = (b) => crypto.createHash('sha256').update(b).digest('hex');
const rel = (p) => path.relative(phase, p).split(path.sep).join('/');

const ledgerPath = path.join(phase, '06-MANUAL-EVIDENCE.json');
const ledgerText = fs.readFileSync(ledgerPath, 'utf8');
const ledger = JSON.parse(ledgerText);
const target = ledger.target;
const manifest = JSON.parse(fs.readFileSync(path.join(run, 'manifest.json'), 'utf8'));
const inspect = JSON.parse(fs.readFileSync(path.join(run, 'evidence/section-c-inspect.json'), 'utf8'));
const stop = JSON.parse(fs.readFileSync(path.join(run, 'evidence/section-c-stop.json'), 'utf8'));
const check = JSON.parse(fs.readFileSync(path.join(run, 'evidence/version-check.json'), 'utf8'));

const fail = (m) => { throw new Error(m); };
if (manifest.run_id !== '59d6b4bb287b43539b0452bd8f73e809') fail('run_id 不一致');
for (const [k, t] of [['exe_sha256', 'exe_sha256'], ['tree_sha256', 'tree_sha256'], ['version', 'version']]) {
  if (manifest.source[k] !== target[t]) fail(`manifest.source.${k} が台帳 target と不一致`);
}
if (manifest.source.report_run_id !== target.final_run_id) fail('report_run_id 不一致');
if (!inspect.copy.ok || inspect.copy.exe_sha256 !== target.exe_sha256 || inspect.copy.tree_sha256 !== target.tree_sha256) fail('inspect の copy 照合不成立');
if (!(stop.length === 1 && stop[0].result === 'closed' && stop[0].pid === 24288)) fail('stop 結果が想定外');
if (!(check.folder_name === 'PageFolio-v1.10.2' && check.report_version === 'v1.10.2' && check.app_version === 'v1.10.2')) fail('版照合元の不一致');
const primary = inspect.processes.find((p) => p.role === 'primary');
const titleWin = primary.windows.find((w) => w.visible && w.class === 'TkTopLevel');
if (!titleWin || titleWin.title !== 'PageFolio') fail('本体タイトルの機械観測が不足');

const subrows = ledger.cases.flatMap((c) => c.subrows || []);
const row = subrows.find((s) => s.card === card);
if (!row) fail('台帳行なし');
if (row.status !== 'not-run' || row.run_id !== '') fail('台帳行が未実施ではない（二重採用防止）');

// 証拠原本の保全
const rawDir = path.join(phase, '06-05-evidence', `${base}-raw`);
const sources = ['manifest.json', ...fs.readdirSync(path.join(run, 'evidence')).sort().map((f) => `evidence/${f}`)];
const copies = sources.map((s) => {
  const bytes = fs.readFileSync(path.join(run, s));
  return { source: path.join(run, s), copy: `${base}-raw/${s}`, sha256: sha(bytes), bytes };
});

const answers = [
  { at: '2026-12-09T13:37:00+09:00', key: 'title_and_about', attempt: 1, text: 'タイトル:Pagefolio/About:Pagefolioについて', rejected: 'About はダイアログ見出しで版文字列ではないため、版の行を読み直すよう依頼' },
  { at: '2026-12-09T13:38:00+09:00', key: 'about_version_text', attempt: 1, text: 'v0.10.2', rejected: '照合元3値 v1.10.2 と先頭1文字が不一致。読み違いか表示差か未確定のため、拡大して読み直すよう依頼（誘導の値は示していない）' },
  { at: '2026-12-09T13:38:40+09:00', key: 'about_version_text', attempt: 2, text: 'v1.10.2', rejected: null },
  { at: '2026-12-09T13:40:30+09:00', key: 'adoption', attempt: 1, text: '採用', rejected: null, role: 'adoption-approval' },
];
const session = {
  card,
  run_id: manifest.run_id,
  recorded_by: 'Claude Code セッション（/gsd-execute-phase 06）',
  provenance: '利用者が Claude Code セッションへ直接返信した原文。observed_at は返信受領時刻の概算。',
  answers,
  adoption: {
    decision: '採用',
    note: '2回目回答 v0.10.2 の不一致を提示し、画像原本なし・Computer Use 観察なしを説明した上で利用者が採用を選択した。',
  },
  machine: {
    version_check: check,
    title_observed: { hwnd: titleWin.hwnd, title: titleWin.title, at: inspect.at, pid: primary.pid },
    stop,
  },
  raw_copies: copies.map(({ source, copy, sha256 }) => ({ source, copy, sha256 })),
};
const sessionPath = path.join(phase, '06-05-evidence', `${base}.json`);
const sessionText = JSON.stringify(session, null, 2) + '\n';
const copiesManifestPath = path.join(rawDir, 'copies.json');

row.status = 'pass';
row.preparation = {
  status: 'prepared',
  run_id: manifest.run_id,
  note: '世代5隔離copy（prepare で EXE・tree・report・版を台帳 target と照合）。overlay なし。区分C手順の初回試行。',
};
row.observations = {
  about_version_text: {
    value: 'v1.10.2',
    basis: '利用者の直接回答（読み直し後）「v1.10.2」。直前の回答「v0.10.2」は不一致として原文保持。画像原本・Computer Use 観察なし。',
  },
  matches_folder_and_report: {
    value: true,
    basis: 'version-check.json: folder_name=PageFolio-v1.10.2 / report_version=v1.10.2 / app_version=v1.10.2 が About 回答 v1.10.2 と一致',
  },
  title_unchanged: {
    value: true,
    basis: `inspect で primary PID 24288 の可視 TkTopLevel HWND ${titleWin.hwnd} のタイトル "PageFolio"。利用者回答「タイトル:Pagefolio」（大小文字の表記差のみ）`,
  },
};
row.answer = 'X06 about-version-match production-exe：タイトル:Pagefolio/About:Pagefolioについて → v0.10.2 → 読み直し v1.10.2（採用承認: 採用）';
row.raw_inputs = answers;
row.run_id = manifest.run_id;
row.observed_at = '2026-12-09T04:38:40+00:00';
row.environment = {
  os: 'Windows-11-10.0.26300',
  observer_python: inspect.observer.python,
  observer_tk: inspect.observer.tk,
  exe_embedded_python: inspect.exe_embedded.python,
  elevated: primary.elevated,
  session_id: primary.session_id,
};
row.binary_sha256 = inspect.copy.exe_sha256;
row.input_manifest_sha256 = target.input_manifest_sha256;
row.observation_basis = {
  answer_file: rel(sessionPath),
  answer_file_sha256: sha(Buffer.from(sessionText, 'utf8')),
  raw_copy_manifest: rel(copiesManifestPath),
  section_c_observations_sha256: copies.find((c) => c.copy.endsWith('section-c-observations.json')).sha256,
  limitations: 'Computer Use 観察なし・画面画像なし。版文字列は利用者の直接回答のみ（2回目に不一致回答あり）。',
};
ledger.updated_at = new Date().toISOString();

const out = JSON.stringify(ledger, null, 2) + '\n';
console.log(JSON.stringify({ mode: write ? 'write' : 'dry-run', row: card, copies: copies.length, session: rel(sessionPath), passes: subrows.filter((s) => s.status === 'pass').length }, null, 2));
if (!write) return;
if (fs.existsSync(rawDir) || fs.existsSync(sessionPath)) fail('保全先が既に存在');
for (const c of copies) {
  const dest = path.join(phase, '06-05-evidence', c.copy);
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.writeFileSync(dest, c.bytes, { flag: 'wx' });
  if (sha(fs.readFileSync(dest)) !== c.sha256) fail(`copy hash 不一致: ${c.copy}`);
}
fs.writeFileSync(copiesManifestPath, JSON.stringify(copies.map(({ source, copy, sha256 }) => ({ source, copy, sha256 })), null, 2) + '\n', { flag: 'wx' });
fs.writeFileSync(sessionPath, sessionText, { flag: 'wx' });
if (fs.readFileSync(ledgerPath, 'utf8') !== ledgerText) fail('台帳が途中で変更された');
fs.writeFileSync(ledgerPath, out);
