---
phase: quick-261115-m9j
plan: 01
subsystem: release-validation
tags: [phase06, w05c, recorder, formal_provenance, revalidation]
requires:
  - quick 261115-gna（共通 06-05-python-provenance.cjs と区分A 18行の recorder 改修）
provides:
  - W05c/quit-no の script・module recorder が他の区分A行と同じ記録ゲートを持つ
  - Phase04/05 の fresh passed（単一全件 2488 passed）
affects:
  - W05c script/module の実機採取（本 quick 完了後に開始する）
tech-stack:
  added: []
  patterns: [formal_provenance gate before answer checks, build-in-memory-then-write recorder]
key-files:
  created:
    - .planning/quick/261115-m9j-phase06-w05c-quit-no-script-module-recor/261115-m9j-verify-w05c.py
    - .planning/quick/261115-m9j-phase06-w05c-quit-no-script-module-recor/261115-m9j-reverify.cjs
    - .planning/phases/04-startup-control/04-reverify-20261115-w05crec/
    - .planning/phases/04-startup-control/04-QUALITY-W05CREC-20261115.json
    - .planning/phases/04-startup-control/04-REVALIDATION-W05CREC-20261115.md
    - .planning/phases/05-config-notification/05-REVALIDATION-W05CREC-20261115.md
  modified:
    - .planning/phases/06-release-validation/06-05-record-w05c-python.cjs
    - tests/test_w05c_evidence.py
    - tests/test_w05c_runner.py
    - .planning/phases/04-startup-control/04-VERIFICATION.md
    - .planning/phases/05-config-notification/05-VERIFICATION.md
    - 開発履歴.md
decisions:
  - W05c の回答取り込み方式（チャット直接回答の原文を observation_record に記録＋採用承認）は変更しない（利用者判断）
  - 来歴ゲートの起点は harness が inspect/stop で保存する run/inspection.json の manifest（W05c の session は manifest を内包しないため）
  - Phase04/05 の digest は全条件成立のため executor が機械的に再計算して更新した（261115-gna と同じ手順・利用者承認済み）
metrics:
  duration: 約2時間（うち全件 pytest 15分36秒）
  completed: 2026-11-15
  tasks: 3
  files: 16
status: complete
commits: 3
plan_head_before: 921ed60c87fcbb4f933da80a76048363ec5adce8
plan_head_after: a0ed2641b00f3a4e9201e6b033964f9161691d19
actuals:
  tokens: 90000
  tasks: 3
  commits: 3
---

# Phase quick-261115-m9j Plan 01: W05c recorder の来歴ゲート改修と Phase04/05 再検証 Summary

W05c/quit-no の script・module の正式記録 recorder に、区分A の他18行と同じ formal_provenance 照合・restored_final_dir 読込・新有効行選択・CRLF 対応・全照合 dry-run を入れ、W05c 試験145件と単一全件 pytest（2488 passed）を通して Phase04/05 を fresh passed に戻した。回答の照合は変更していない。

## 実施内容

### Task 1: recorder 改修と試験 fixture の限定変更（161bbaa）

`06-05-record-w05c-python.cjs` を共通 module `06-05-python-provenance.cjs`（変更なし）経由で改修した。

- 引数数の検査（`session.json [--dry-run]`）を追加。
- 来歴ゲート: session の行ID照合（case・condition・row・entry）の直後に、`run/inspection.json` の `manifest` を起点に `checkFormalProvenance` を呼ぶ。`observation_record` の読込・回答照合・run の他ファイル読込・書込のいずれよりも前。run は `path.resolve(root, s.run)` の絶対パスを渡す。
- 凍結65入力は `resolveFinalReport` で配布 tree hash・PageFolio.exe hash・rebuild run_id を照合した `restored_final_dir`（無ければ `final_dir`）の release-report.json から読む。generation===5、凍結入力の hash と mtime の照合は維持。
- 台帳行は `selectEffectiveRow`、UAT は `locateUatCard`＋`applyUatPass`（CRLF 対応・集計行は丁度1件置換）。`python_input_generation`・`supersedes` は書き換えず、`observation_basis` に `provenanceBasis` の6欄を追加。
- `manifest.environment`（os・session_id・is_admin:boolean）を書込前に assert。raw copy に `provenance-before-stop.json` を追加。
- 原本 copy・台帳行・台帳 JSON・UAT 全文をメモリ上で組み立ててから dry-run 判定。dry-run は既存の出力キーに `status:'validated'`・`final_report_source`・`observed_python_input` を加える。本記録の書込順は raw dir → raw copy → copies.json → 台帳 → UAT。
- `tests/test_w05c_evidence.py` の `helper_fixture`: 共通 module の複製、偽の所有 CLI、Python 入力と 04-VERIFICATION.md、formal_provenance 付きの run/manifest.json と inspection.json の manifest、provenance-before-stop.json、environment、最終配布 tree（PageFolio.exe と tree_sha256・exe_sha256）、台帳行の新有効行欄・SUPERSESSION、CRLF の UAT＋集計行を追加。`helper_env` を新設し recorder 起動4箇所に env を渡した。`tests/test_w05c_runner.py` は import と起動3箇所への env 引渡しのみ。`v3_fixture` は変更不要だった。
- 試験の収集件数 145（39・68・38）、関数名・decorator・assert 数は不変。145 passed。

### Task 2: 隔離検証スクリプト（15e35f1）

`261115-m9j-verify-w05c.py`（e2e / legacy / static）を新規作成し、3モードとも成功。

- e2e: 非 v3 script・w05c-v3 script・module＋restored_final_dir の正例3経路で、dry-run 無変化・本記録（変更は台帳・UAT・新しい raw dir だけ、python_input_generation・supersedes 不変、observation_basis の6欄が期待値、UAT は CRLF のまま状態行・集計行以外の行が不変）・再実行拒否を確認。改変17件はすべて意図した理由（`formal_provenance欠落`・`provenance-before-stop.jsonがmatched:trueでない`・`親Phase04 freshでない`・`最終配布tree hash不一致`・`UAT cardが一意でない` ほか）で拒否され、temp tree は無変化。formal_provenance 削除・CLI stale・集計行削除の3件は本記録でも拒否され何も書かれない。
- legacy: 旧 pass session 2件（script 20261106T104952Z・module 20261031T085031Z）は、raw から復元した run で `formal_provenance欠落` として拒否。実 repo の `--dry-run` も exit 1 で、実台帳・06-UAT.md・SUPERSESSION の sha256 と 06-05-evidence の一覧は不変。
- static: 24ファイル（共通 module・他 recorder・harness・台帳・UAT 等）が 921ed60 と一致、`.py` の変更は tests 2ファイル＋本スクリプトのみ、試験関数名・@pytest.mark 行の集合は 921ed60 と一致、assert 数は減っていない。
- gna の `real-report`・`legacy-reject all`・`e2e-w01` も成功（回帰なし）。

### Task 3: Phase04/05 再検証（a0ed264）

- 単一全件 pytest: 2488 passed / 2 warnings / 失敗0 / ERROR0 / skip0、935.99秒、exit0、stderr 空。187入力の前後 hash は一致（changed・missing 空）。ruff check・format --check（504 files）・AST 成功。
- 開発履歴.md に1項目追記（CRLF 保持）。追記後の再 hash の差分は 開発履歴.md のみ（`post-history-inputs.json`）。
- 更新条件3点（全件成功、changed/missing 空、`git diff --name-only 921ed60` と covered_files の共通部分が 04 は3件・05 は4件のみ）が成立したため、所有 CLI の fingerprint で covered_digest を再計算して更新: 04 `v4:sha256:d10dda30…`、05 `v4:sha256:888e52f1…`。`verification.status` は両 phase とも passed。
- 集約 `04-QUALITY-W05CREC-20261115.json` と REVALIDATION 文書2本（04・05）を作成。

## 検証結果（一覧）

| 項目 | 結果 |
|------|------|
| W05c 3試験ファイル | 145 passed（収集145、HEAD と同数） |
| 単一全件 pytest | 2488 passed / 2 warnings / 失敗0 / ERROR0（935.99秒） |
| ruff check / format --check / AST | 成功（504 files） |
| e2e 正例3経路 / 改変17件 | すべて期待どおり |
| 旧 pass session 2件 | 復元 run で `formal_provenance欠落` 拒否、実 repo dry-run exit 1、実台帳等は無変化 |
| Phase04 / Phase05 verification.status | passed / passed |

## Deviations from Plan

None - plan executed exactly as written.

軽微な実施上の注記（逸脱ではない）:

- 検証スクリプトの出力で見つけた細部の調整のみ（ruff の E501・F841 を直した）。recorder・試験の挙動に影響する修正はない。
- `04-QUALITY-W05CREC-20261115.json` の `changes_since_pyrec_baseline.files` は `git diff --name-only 921ed60` から、オーケストレータ管理の `.planning/STATE.md` を除いて記載した（注記は JSON 内）。

## Known Stubs

なし。

## Threat Flags

なし（新しいネットワーク入口・認証経路・信頼境界のスキーマ変更は導入していない）。recorder は既存の回答照合を変えず、前段に照合を追加しただけで、実台帳・UAT・SUPERSESSION・06-05-evidence への書込は検証中に一切行っていない。

## 次の手順（オーケストレータ向け）

- W05c script/module の実機採取は本 quick 完了後に始める（`formal_provenance.phase04.report_sha256` は採取開始時の 04-VERIFICATION.md を固定する。更新済みの現行版が前提）。
- W05c/script の w05c-v3 採取には recorder の新しい hash を含む新しい plan が必要（`06-resume-20261106/w05c-v3-plan.json` は使用済み）。
- 最初の実 session は必ず `--dry-run` を先に通す。
- 全件実行で ERROR・クラッシュは出なかった（症状① TclError は今回再現せず。非再現を前提にした判断はしていない）。

## Self-Check: PASSED

- 作成ファイル: recorder・2試験・verify-w05c.py・reverify.cjs・04-reverify-20261115-w05crec/・QUALITY JSON・REVALIDATION 2本・VERIFICATION 2本・開発履歴.md はすべて存在。
- コミット: 161bbaa・15e35f1・a0ed264 はすべて HEAD の祖先として存在（`rev-list --count` で3件）。
