'use strict';
// X06/about の採用撤回と、X06/sample-llm-ui-read 不採用試行の保全。
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execFileSync } = require('child_process');

const [phase, tmp, mode] = process.argv.slice(2);
const write = mode === '--write';
const sha = (b) => crypto.createHash('sha256').update(b).digest('hex');
const rel = (p) => path.relative(phase, p).split(path.sep).join('/');
const fail = (m) => { throw new Error(m); };
const py = path.resolve(phase, '../../../.venv/Scripts/python.exe');
const repo = path.resolve(phase, '../../..');

function verifyAfter(run) {
  const out = execFileSync(py, ['-c', [
    'import sys,json; sys.path.insert(0,"tests")',
    'from release_uat_support import verify_copy, load_run',
    'from pathlib import Path',
    'print(json.dumps(verify_copy(load_run(Path(sys.argv[1]))),ensure_ascii=False))',
  ].join('\n'), run], { cwd: repo, encoding: 'utf8' });
  return JSON.parse(out);
}

const ledgerPath = path.join(phase, '06-MANUAL-EVIDENCE.json');
const ledgerText = fs.readFileSync(ledgerPath, 'utf8');
const ledger = JSON.parse(ledgerText);
const subrows = ledger.cases.flatMap((c) => c.subrows || []);
const ev = path.join(phase, '06-05-evidence');
const files = []; // {dest, bytes}

// ---- X06/about ----
const about = subrows.find((s) => s.card === 'X06/about-version-match@production-exe');
if (about.status !== 'pass' || about.run_id !== '59d6b4bb287b43539b0452bd8f73e809') fail('about 行が想定状態ではない');
const aboutRun = path.join(tmp, 'release-uat-59d6b4bb287b43539b0452bd8f73e809');
const aboutVerify = verifyAfter(aboutRun);
if (aboutVerify.ok || aboutVerify.undeclared.join() !== 'pagefolio_settings.json' || aboutVerify.distribution_changed.length) fail('about verify が想定外');
const aboutBase = 'X06_about-version-match_at_production-exe-20261209T043903Z';
const aboutVerifyBytes = Buffer.from(JSON.stringify({ at: new Date().toISOString(), run_id: about.run_id, verify_after_stop: aboutVerify }, null, 2) + '\n');
files.push({ dest: path.join(ev, `${aboutBase}-raw`, 'evidence', 'verify-after-stop.json'), bytes: aboutVerifyBytes });
const aboutAttempt = {
  status: 'not-run',
  reason: '終了時に製品が作成した pagefolio_settings.json を起動前に不存在宣言しておらず、停止後 verify_copy が undeclared=[pagefolio_settings.json] で ok=false。配布物の変更はなし。画面観測は一致したが、W01 の前例に従い保護監査不成立として採用しない（2026-12-09 に一度 pass 採用したが、停止後照合の未実施が判明し利用者判断で撤回）。設定不存在を事前宣言した新 run で再実施。',
  session_file: about.observation_basis.answer_file,
  session_sha256: about.observation_basis.answer_file_sha256,
  run_id: about.run_id,
  observed_at: about.observed_at,
  answer: about.answer,
  raw_inputs: about.raw_inputs,
  observations_at_attempt: about.observations,
  verify_after: aboutVerify,
  verify_after_file: rel(path.join(ev, `${aboutBase}-raw`, 'evidence', 'verify-after-stop.json')),
  verify_after_sha256: sha(aboutVerifyBytes),
  stop: [{ pid: 24288, result: 'closed' }],
  raw_copy_manifest: about.observation_basis.raw_copy_manifest,
  superseded_adoption_commit: '5a9d898',
};
const prevAttempts = about.attempts || [];
for (const k of ['observation_basis']) delete about[k];
Object.assign(about, {
  status: 'not-run',
  preparation: { status: 'not-prepared', note: '世代5。初回試行 59d6b4bb は設定不存在の事前宣言漏れで不採用（attempts 参照）。設定不存在を宣言した新 run で再実施。' },
  observations: {}, answer: '', raw_inputs: [], run_id: '', observed_at: '', environment: {},
  binary_sha256: '', input_manifest_sha256: '',
  attempts: [...prevAttempts, aboutAttempt],
});

// ---- X06/sample-llm-ui-read ----
const llm = subrows.find((s) => s.card === 'X06/sample-llm-ui-read@production-exe');
if (llm.status !== 'not-run' || llm.run_id !== '') fail('llm 行が想定状態ではない');
const llmRun = path.join(tmp, 'release-uat-f2361f069e084d0cb6c0ce2c5b260bc8');
const llmVerify = verifyAfter(llmRun);
if (llmVerify.ok || llmVerify.undeclared.join() !== 'pagefolio_settings.json' || llmVerify.distribution_changed.length) fail('llm verify が想定外');
const llmBase = 'X06_sample-llm-ui-read_at_production-exe-20261209T045158Z';
const srcs = ['manifest.json', ...fs.readdirSync(path.join(llmRun, 'evidence')).sort().map((f) => `evidence/${f}`)];
const copies = srcs.map((s) => {
  const bytes = fs.readFileSync(path.join(llmRun, s));
  files.push({ dest: path.join(ev, `${llmBase}-raw`, s), bytes });
  return { source: path.join(llmRun, s), copy: `${llmBase}-raw/${s}`, sha256: sha(bytes) };
});
const copiesBytes = Buffer.from(JSON.stringify(copies, null, 2) + '\n');
files.push({ dest: path.join(ev, `${llmBase}-raw`, 'copies.json'), bytes: copiesBytes });
const llmAnswers = [
  { at: '2026-12-09T13:47:00+09:00', key: 'loaded_text_head', attempt: 1, text: '画像から読み取れるすべてのテキストを、欠落させることなく正確に文字起こししてください。', rejected: null },
  { at: '2026-12-09T13:47:00+09:00', key: 'notice', attempt: 1, text: '注記あり ocr_custom_prompt_sample.mdと連動中 - 適用時にこの欄の内容をファイルへ保存します。', rejected: '製品定数 CUSTOM_PROMPT_FILE=ocr_custom_prompt.md と不一致のため、ダイアログを開いたまま読み直しを依頼' },
  { at: '2026-12-09T13:50:20+09:00', key: 'notice', attempt: 2, text: 'ocr_custom_prompt.md と連動中、開いたままです', rejected: null },
];
const session = {
  card: llm.card, run_id: 'f2361f069e084d0cb6c0ce2c5b260bc8',
  provenance: '利用者が Claude Code セッションへ直接返信した原文。observed_at は返信受領時刻の概算。',
  answers: llmAnswers,
  machine: {
    sample_before_after: 'evidence/sample-before.json, evidence/sample-after.json（サンプル・コピーとも 03ec2d06… で不変）',
    printwindow: 'evidence/printwindow-llm-dialog.png（先頭文と注記 ocr_custom_prompt.md と連動中 を表示）',
    screen_grab_note: 'screen-llm-dialog-*.png は前面ターミナルの重なりで不成立、参考保持',
  },
  verify_after_stop: llmVerify,
  disposition: '不採用（設定不存在の事前宣言漏れ）',
  raw_copies: copies,
};
const sessionBytes = Buffer.from(JSON.stringify(session, null, 2) + '\n');
const sessionPath = path.join(ev, `${llmBase}.json`);
files.push({ dest: sessionPath, bytes: sessionBytes });
llm.attempts = [...(llm.attempts || []), {
  status: 'not-run',
  reason: '観測（先頭文一致・注記 ocr_custom_prompt.md・PrintWindow 画像・サンプル前後 hash 不変）は成立したが、終了時に作成された pagefolio_settings.json を事前宣言しておらず停止後 verify_copy が ok=false。W01 の前例に従い採用せず、設定不存在を宣言した新 run で再実施。',
  session_file: rel(sessionPath), session_sha256: sha(sessionBytes),
  run_id: 'f2361f069e084d0cb6c0ce2c5b260bc8', observed_at: '2026-12-09T04:50:48.563596+00:00',
  answer: 'X06 sample-llm-ui-read production-exe：' + llmAnswers.map((a) => a.text).join(' → '),
  raw_inputs: llmAnswers, verify_after: llmVerify, stop: [{ pid: 10960, result: 'closed' }],
  raw_copy_manifest: rel(path.join(ev, `${llmBase}-raw`, 'copies.json')),
}];
llm.preparation = { status: 'not-prepared', note: '世代5。初回試行 f2361f06 は設定不存在の事前宣言漏れで不採用（attempts 参照）。' };
ledger.updated_at = new Date().toISOString();

console.log(JSON.stringify({ mode: write ? 'write' : 'dry-run', files: files.length, passes: subrows.filter((s) => s.status === 'pass').length }));
if (!write) return;
for (const f of files) {
  fs.mkdirSync(path.dirname(f.dest), { recursive: true });
  fs.writeFileSync(f.dest, f.bytes, { flag: 'wx' });
}
if (fs.readFileSync(ledgerPath, 'utf8') !== ledgerText) fail('台帳が途中で変更された');
fs.writeFileSync(ledgerPath, JSON.stringify(ledger, null, 2) + '\n');
