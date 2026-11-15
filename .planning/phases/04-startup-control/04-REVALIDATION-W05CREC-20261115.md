---
phase: 04-startup-control
status: automated_passed_pending_verifier
reason: W05c/quit-no の script・module recorder の来歴照合改修と、試験 fixture 2ファイルの限定変更（製品コードは不変）
---

# W05c recorder 改修後の再検証

単一全件 `../04-startup-control/04-reverify-20261115-w05crec/` は2488 passed / 2 warnings、失敗・error・skip 0、935.99秒、exit0。直近の再検証（pyrec、187入力）と同じ187入力は実行前後で不変（changed・missing とも空）、標準エラー空。Ruff check / format --check（504 files）/ AST 成功。集約正本は `../04-startup-control/04-QUALITY-W05CREC-20261115.json`。

CLAUDE.md のリリースゲート上の注意: 今回の全件実行では ERROR・クラッシュは出ていない（症状①の `TclError` も再現しなかった）。ただし症状①は過去に再現しており、非再現を根拠にした判断はしていない。

## 変更内容（pyrec 再検証からの差分）

quick 261115-m9j（`../../quick/261115-m9j-phase06-w05c-quit-no-script-module-recor/`）による、Phase06 区分A の残り2行（W05c/quit-no の script・module）の正式記録 recorder `06-05-record-w05c-python.cjs` の改修。区分A の他18行が quick 261115-gna で得た来歴ゲートと同じものを入れた。

- harness が inspect/stop で保存した `run/inspection.json` の `manifest.formal_provenance` を起点に、run/manifest.json との一致・`provenance-before-stop.json` の matched・現行 Python 入力集合と hash・元 plugins・Phase04（report sha256・covered_digest・所有 CLI の fresh）を照合する。`formal_provenance` を持たない採取は、回答照合・run の他ファイル読込・書込のどれよりも前に `formal_provenance欠落` で拒否する。
- 凍結65入力は、消失した最終配布 dir ではなく、配布 tree hash・`PageFolio.exe` hash・rebuild run_id を照合した `restored_final_dir`（無ければ元の配布 dir）の release-report.json から読む。
- 台帳は新有効行（not-run・世代5・python-real・entry 一致・SUPERSESSION リンク一致）だけを一意に選ぶ。`python_input_generation` と `supersedes` は書き換えず、`observation_basis` に `formal_provenance` ほか6欄を加える。
- CRLF の現行 06-UAT.md で card を一意に特定する（従来の recorder は LF 前提で card missing になっていた）。状態行以外の行の bytes と改行は変えず、集計行だけを更新する。
- `--dry-run` は台帳行の新しい値と UAT 全文をメモリ上で組み立て終えるまでのすべての照合を行い、何も書かない。本記録の書込順は raw copy → 台帳 → UAT。
- 回答の照合（原文完全一致・observation_record の hash・採用承認『採用』の完全一致・module の文言条件・非 v3 script の機構検証・w05c-v3 の封印と採用判定）は1つも弱めていない。

変更した `.py` は試験 fixture の2ファイル（`tests/test_w05c_evidence.py`・`tests/test_w05c_runner.py`）だけで、helper_fixture への入力追加（共通 provenance module の複製・偽の所有 CLI・formal_provenance 付き run・最終配布 tree の hash・新有効行・CRLF の UAT）と recorder 起動4箇所への env 引渡しに限る。試験関数名・decorator・assert 数・収集件数（W05c 3ファイルで145件）は不変で、試験の追加・削除・skip 付与はない。共通 provenance module・他の recorder・台帳・06-UAT.md・06-05-evidence・pyproject.toml・製品コード・版番号・固定最終EXE は不変。

- Nyquist: 既存の要件/タスク被覆を再利用。recorder の新しい照合境界は隔離 temp repo で、正例3経路（非 v3 script・w05c-v3 script・module＋restored_final_dir）と改変17件（拒否理由を個別に確認）、旧 pass session 2件の復元 run の拒否、実 repo の dry-run 拒否と実台帳・UAT・SUPERSESSION・evidence 一覧の無変化で確認した。全件成功を人手受入へ転用しない。
- Security: 製品側の権限/namespace/起動/通知/設定処理は不変。recorder の照合は旧条件より緩めていない（既存の判定条件は変更せず、来歴・配布 tree・行選択の照合を前段に追加）。残存リスク: 共通 module は w05c-v3 plan の `source_inputs`（`tests/w05c_runner.py` の INPUTS）に含まれない（承認範囲外のため変更していない）。代わりに `observation_basis.provenance_module_sha256` に module の hash を残し、本再検証の入力集合に module を含めた。W05c の回答は driver への直接入力ではなくチャット回答の原文記録＋採用承認で、この方式は変えていない。
- UI: 製品表示変更なし。
- Code review: 独立コードレビューは未実施（quick の executor による機械的な再検証）。
- Verification: 独立 verifier ではなく quick の executor が、所有 CLI の fingerprint で `04-VERIFICATION.md` の covered_digest を機械的に再計算して更新した。更新条件（全件成功、入力の changed・missing が空、変更ファイルと covered_files の共通部分が `06-05-record-w05c-python.cjs`・`tests/test_w05c_evidence.py`・`tests/test_w05c_runner.py` の3件だけ）をすべて満たした場合だけ実施した。

## 台帳状態と次の手順

Phase06 は41 pass / 67 not-run / W11対象外2 not-run、release_allowed=false（台帳・06-UAT.md は未変更）。W05c script/module の実機採取は、この更新後の `04-VERIFICATION.md` を前提に本 quick 完了後に始める必要がある（`formal_provenance.phase04.report_sha256` は採取開始時の `04-VERIFICATION.md` を、`source_inputs` は今回の tests 変更後の hash を固定するため、更新前に始めた採取は記録できない）。W05c/script の w05c-v3 採取には recorder の新しい hash を含む新しい plan が必要（`06-resume-20261106/w05c-v3-plan.json` は使用済み）。最初の実 session は必ず `--dry-run` を先に通すこと。
