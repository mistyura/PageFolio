---
status: resolved
trigger: "Windows通知の重複抑止・手動クローズの2試験が失敗する（個別再実行でも失敗、原因未確定）。FAILED tests/test_startup_windows.py::test_notice_dedup_eight_processes_keep_original_deadline / FAILED tests/test_startup_windows.py::test_notice_dedup_different_reasons_and_manual_close_allow_new_owner。全件 2491 passed / 2 failed / 1 warning（2026-11-28）。初回失敗出力: .planning/tmp/w12-external-preflight-261128-pytest-failures.txt。Phase 06／06-05 のコミット保留の原因。"
phase: 06-release-validation
created: 2026-12-09
updated: 2026-12-09
---

## Symptoms

- expected: 両試験が合格する（2026-11-15 時点の単一全件 2488 passed / 失敗0 では合格していた）
- actual:
  - test_notice_dedup_eight_processes_keep_original_deadline: 子プロセスが returncode 1。`NoticeLease.__enter__` → `_verified_join()`（pagefolio/startup_win32.py:1423）が `OSError("表示中の通知を確認できない")` を送出（tests/test_startup_windows.py:297, 2443, 3333）
  - test_notice_dedup_different_reasons_and_manual_close_allow_new_owner: `post(audit["snapshot"]["hwnd"], 0x10, 0, 0)`（WM_CLOSE の PostMessage）が 0 を返す（tests/test_startup_windows.py:985）→ 通知ウィンドウ hwnd が既に存在しない/別スレッド・別デスクトップの可能性
- errors: 上記。全文は .planning/tmp/w12-external-preflight-261128-pytest-failures.txt
- timeline: 2026-11-15 全件合格 → 2026-11-28（W12 外部観測準備 quick 261128-1v6 後）に失敗を初観測。個別再実行でも再現。間に WinDbg 1.2611.4001.0 / 独立 TTD 1.11.611.0 を導入している。
- repro: `.\.venv\Scripts\python.exe -m pytest -q tests/test_startup_windows.py -k "notice_dedup_eight_processes_keep_original_deadline or notice_dedup_different_reasons_and_manual_close"`

## Related

- 過去の解決済みセッション: .planning/debug/constructor-notice-dedup-20261106.md（2026-11-06 constructor 通知重複抑制2条件の失敗。同系統の可能性）
- 未コミット差分あり（Phase06 証拠類）。本調査ではそれらを変更・コミットしないこと。
- 禁止: テスト削除・skip・-k 除外でゲートを通すこと（CLAUDE.md リリースゲート）。pyproject.toml 編集禁止。

## Current Focus

hypothesis: （確定）試験が owner 表示後に子を起動する設計で、子の起動・import 時間が通知寿命1800msへ混入していた。CPU 高負荷（環境）と同期欠如（試験設計）の AND で 11-28 の2症状が出る。
test: 修正後の2試験を無負荷／load 8／load 16 で計測し、全件合格・呼出tickが表示〜期限内に入ることを確認済み。修正前の試験を同負荷（16本）で pytest 実行すると 2 failed を確認（revert 対照）。
expecting: 全件（単一プロセス）が失敗0・ERROR0・クラッシュなしで完走する → 2493 passed（確認済み）。
next_action: なし（2026-12-09 利用者が修正を承認し解決。resolved/ へ移動）

reasoning_checkpoint:
  hypothesis: "notice_dedup 2試験の失敗は、試験が owner 表示後に子を起動するため、子の起動・import 時間（無負荷で約0.5s、高負荷で数秒）が通知寿命1800ms に混入し、子の NoticeLease 呼出/PostMessageW が deadline 後になることで起きる。製品コードの回帰ではない（11-06 constructor と同系統）。"
  confirming_evidence:
    - "CPU負荷のみで両試験が決定的に再現し、11-28 と同一シグネチャ（OSError 表示中の通知を確認できない / PostMessageW=0）。失敗時は常に子の呼出tick > deadline_tick（余裕が負）。"
    - "無負荷でも試験2の PostMessageW 余裕は 331〜1003ms と薄い。load=8 は合格、load=16 は全失敗（閾値が明瞭）。"
    - "pagefolio/startup_win32.py・notice 試験本体は 11-15 以降無変更。今日の無負荷は合格。11-28 全件は約3倍遅かった（1957秒）。"
  falsification_test: "試験側で子を呼出直前まで準備→owner表示後に release する同期へ変えても、load=16 で同じ失敗が出るなら、起動遅延の混入が原因という仮説は誤り（release→呼出の遅延だけで deadline を越える別機構を疑う）。"
  fix_rationale: "原因は『試験の前提（子の呼出が owner の表示〜deadline 内）を同期で保証していない』こと。11-06 の constructor 試験と同じく、子を通知呼出直前まで準備してから owner を表示し、表示ready後に同時解放する。寿命1800ms・製品期限・重複抑制の期待値は不変。実呼出tickが [shown_tick, deadline_tick) に入ることも試験内で assert し、前提不成立を失敗として明示する。"
  blind_spots: "11-28 の実際の負荷源（WinDbg/TTD 導入直後の常駐・Defender 走査等）は未特定。release→呼出の遅延（8 peer の polling）が極端な負荷で deadline を越える可能性は残る（同期で実質的な混入は数十〜数百msに縮小するが 0 にはならない）。試験3/4 や他の notice-case 利用箇所への影響は grep で確認する。"
  candidate_causes:
    - "[code] 製品の notice lease/表示ロジックの回帰 → git log・無負荷合格で棄却"
    - "[environment] CPU 負荷・プロセス起動遅延による寿命内同期欠如 → 負荷再現で確認"
    - "[config/data] 試験の固定寿命1800msが起動時間に対して余裕不足（試験設計の前提）→ 環境要因と AND で成立"
  and_gate: "yes — 失敗には『環境負荷による起動遅延（環境）』と『試験が子の準備を同期していない（試験設計）』の2条件が同時に必要。無負荷では余裕があり、同期があれば負荷下でも成立する。root_cause は両者を併記する。"

## Evidence

- timestamp: 2026-12-09
  checked: git log / git status（pagefolio/startup_win32.py, tests/test_startup_windows.py, tests/startup_foreground_audit.py）
  found: startup_win32.py の最終変更は 11-09（aceed78）、startup_foreground_audit.py も 11-09。tests/test_startup_windows.py は 11-23（c0a565d）に `_uat_harness`（W05c v3 の entry 引数）のみ変更で notice_dedup 系試験・子bootstrapは無変更。pagefolio/ tests/ に未コミット差分なし。
  implication: 11-15（全件合格）以降、通知lease/通知表示・試験本体のコード回帰は無い。コード起因ではなく環境/タイミング起因の可能性が高い。
- timestamp: 2026-12-09
  checked: 失敗2件の再実行 `pytest -q tests/test_startup_windows.py -k "notice_dedup_eight_processes_keep_original_deadline or notice_dedup_different_reasons_and_manual_close"`
  found: 2 passed in 4.99s（今日 12-09、OS 再起動後。LastBootUpTime 2026-12-09 10:37）
  implication: 11-28 には「個別再実行でも失敗」だったが現在は再現しない。11-28 時点の環境状態（負荷・常駐・未再起動）が条件だった可能性。非再現を「解決」とせず、機構の確認が必要。
- timestamp: 2026-12-09
  checked: .planning/tmp/w12-external-preflight-261128-pytest-failures.txt、quick 261128-1v6 SUMMARY
  found: 11-28 全件 1957.45秒（11-06 検証で 629.77秒、11-06 初回で 725.85秒）。失敗1は子の `NoticeLease.__enter__`→`_verified_join`（WAIT_TIMEOUT=ownerがmutex保持中なのに `_owner_status` が visible でない）。失敗2は PostMessageW(WM_CLOSE)=0（hwnd 3935852）。診断用の生記録 `%TEMP%/pagefolio-w12-notice-diagnostic-*` は現存しない。
  implication: 失敗1は「mutexは保持中・通知はdeadline到達後（ownerがまだ解放前）」の窓に子が入る時の挙動と整合。失敗2は hwnd が既に消えている（寿命1800ms経過）と整合。いずれも寿命超過の時間依存で説明可能。
- timestamp: 2026-12-09
  checked: 計測ハーネス（scratchpad の harness.py / child_driver.py。実試験関数を無改変で呼び、子の NoticeLease.__enter__ 呼出tickと PostMessageW 呼出tickを記録）を無負荷で実行
  found: 試験1（5回）= 全合格。peer が NoticeLease を呼ぶのは owner 表示後 594〜750ms、deadline までの余裕は最小 1050ms。試験2（5回）= 全合格。PostMessageW 呼出から deadline までの余裕は 331 / 659 / 878 / 1003 / 1003 ms。
  implication: 無負荷でも試験2の余裕は 331ms まで落ちる（寿命1800msに対し、子spawn+import 約0.5s と 150ms 通知表示、_finish を直列で挟むため）。試験1の peer は spawn→lease 約0.5〜0.65秒。いずれも「子の起動時間が寿命内に収まる」ことを偶然に頼っており、同期が無い。
- timestamp: 2026-12-09
  checked: 同ハーネスに CPU 負荷（無限ループの busy process を 8 / 16 / 32 本。論理16コア）を与えて実行
  found: 試験1 load=8: 4/4 合格（最小余裕 660ms）。試験1 load=16: 4/4 失敗、全て `OSError: 表示中の通知を確認できない`（11-28 と同一シグネチャ）。peer の呼出が owner 表示後 2906〜3766ms（deadline 超過、余裕 -1106〜-1966ms）。試験2 load=16: 5/5 失敗、PostMessageW=0（11-28 と同一シグネチャ）。呼出時点で deadline 超過 -340〜-1825ms。load=32: 5/5 失敗（超過 -6.6〜-10.5秒）。
  implication: 仮説成立。負荷だけで両症状を決定的に再現でき、失敗時は必ず「子の呼出/POST が deadline を越えている」。コード回帰ではなく、試験が 1800ms 寿命内に子の準備完了を同期していない設計上の余裕不足。11-28 の全件が約3倍遅かった（1957秒）のと整合。11-28 時点の負荷源（WinDbg/TTD導入直後の常駐・Defender走査・未再起動など）は今日の再起動後は確認できず、特定は未了。

- timestamp: 2026-12-09
  checked: 修正（tests/test_startup_windows.py のみ。コミット ba4f221）後の計測。`_spawn(hold_before_notice=True)` と `_run_scenario` の notice-case 分岐に「通知呼出直前で待機→`notice-calls-release` で同時解放→`notice_call_tick` 記録」を追加し、試験1/2を「子を通知呼出直前まで準備→ownerを表示→release」の順に変更
  found: 計測ハーネス（修正後）: 試験1 は無負荷/load 8/load 16 の各5回=15/15 合格。peer の呼出は owner 表示後 31〜94ms、deadline までの余裕 1706ms 以上（修正前は load16 で -1106〜-1966ms）。試験2 は同じ15/15 合格。PostMessageW 呼出の deadline までの余裕 1300〜1581ms（修正前は load16 で -340〜-1825ms）。pytest 経由でも load 16（busy 16本）下で 2 passed ×3 回。
  implication: falsification_test（同期後も load16 で失敗するなら仮説誤り）は反証されず、仮説が支持された。release→呼出の遅延は load16 でも最大94ms。
- timestamp: 2026-12-09
  checked: revert 対照・mutant 対照
  found: 修正前の試験（HEAD のファイル）を同じ busy 16本下で pytest 実行 → 2 failed。修正を戻して再実行 → 2 passed。mutant（release の直前に time.sleep(2.0) を挿入して呼出を deadline 後へずらす）→ 試験1 は failed（peer が OSError）。いずれも検査後にファイルを元へ復元（cmp 一致、MUTANT 残存0）。
  implication: この変更が失敗の有無を決めている（Agans Rule 9）。同期が壊れた場合に試験が失敗として検知する。
- timestamp: 2026-12-09
  checked: 隣接試験・リリースゲート
  found: tests/test_startup_windows.py + tests/test_startup_foreground_audit.py = 114 passed（383秒）。単一プロセス全件 `pytest -q -p no:cacheprovider --basetemp=...` = 2493 passed, 1 warning, 804.01秒、exit 0（失敗0・ERROR0・クラッシュなし）。Ruff check / format --check（505ファイル）/ AST 成功。製品コード（pagefolio/）は無変更。
  implication: ゲート合格条件を満たす。2026-11-28 の 2491 passed + 2 failed = 2493 件と総数が一致し、除外・skip なし。

## Eliminated

- hypothesis: 11-15 以降の製品コード（pagefolio/startup_win32.py の通知lease/表示）の回帰
  evidence: git log で startup_win32.py の最終変更は 11-09（11-15 の全件合格より前）。pagefolio/・tests/ に未コミット差分なし。負荷なしでは同一コードが今日合格。
  timestamp: 2026-12-09
- hypothesis: notice dedup の期待挙動そのもの（deadline 据置・同理由重複抑制）が壊れた
  evidence: 負荷なし・load=8 では deadline 据置・coalesced とも成立。load=16 の失敗は子の呼出が deadline を越えた場合に限られ、この場合は期限後の新規表示/確認不能が仕様どおり（11-06 と同じ前提不成立）。
  timestamp: 2026-12-09
- hypothesis: デスクトップ/ウィンドウ可視性・フォアグラウンド・stale な通知ウィンドウ/mutex 残骸が原因
  evidence: 今日の失敗再現は純CPU負荷のみ（可視性・フォアグラウンド条件は無変更）で、失敗は常に deadline 超過と連動。無負荷では可視性条件下で連続合格。stale mutex は名前空間が uuid4 で試験ごとに独立。
  timestamp: 2026-12-09

## Resolution

root_cause: "（AND 条件）(1) 試験設計: test_notice_dedup_eight_processes_keep_original_deadline と test_notice_dedup_different_reasons_and_manual_close_allow_new_owner は owner の通知表示後に子 process を起動しており、子の Python 起動・import 時間が通知寿命1800ms に混入する。子の NoticeLease 呼出／PostMessageW が deadline_tick を越えると、試験1 は mutex 保持中・期限後の `_verified_join` が OSError「表示中の通知を確認できない」、試験2 は hwnd 消滅で PostMessageW=0 となる（期限後の新規表示/確認不能は仕様どおりで、試験が『表示中の重複』の前提を満たしていなかった。2026-11-06 の constructor 重複抑制試験と同系統）。無負荷では余裕が 331〜1050ms（試験2が薄い）しかない。(2) 環境: 子の起動が遅くなる機械状態。CPU 高負荷（busy 16本=論理コア数）で両症状を決定的に再現。2026-11-28 は全件が約3倍遅く（1957秒 対 630〜725秒）同一シグネチャで失敗した。ただし 11-28 の実際の負荷源（WinDbg/TTD 導入直後の常駐・Defender 走査など）は再起動後の今日は特定できず、推定にとどまる。製品コードの回帰ではない（startup_win32.py の最終変更は 11-09）。"
fix: "tests/test_startup_windows.py のみ変更（製品コード不変、通知寿命1800ms・製品期限・重複抑制の期待値は不変）。`_spawn` に `hold_before_notice`、`_run_scenario` の notice-case 分岐に『通知呼出直前で notice-call-ready を出して notice-calls-release を待つ→呼出tick を notice_call_tick に記録』を追加。試験1 は peer 8本を呼出直前まで準備→owner 表示→release、試験2 は other-reason 子を準備→owner 表示→PostMessage用 backend 構築後に release の順へ変更。試験1 に peers_called_while_notice_visible（表示〜期限内に呼出）の検査、試験2 の PostMessage assert に呼出tick/期限tick のメッセージを追加。"
verification:
  target_test: { result: pass, note: "2試験 無負荷/load8/load16 で 15/15 + 15/15、pytest 経由 load16 で 3/3" }
  mutation_check: { result: skipped, reason_if_skipped: "Stryker 非対応（Python プロジェクト）。代替として release 直前に sleep(2.0) を挿入した手動 mutant を試験1 で実行し failed を確認", mutant_killed: true }
  no_op_deletion: { result: pass, deletion_justified_by_rca: false, note: "削除行は spawn 順序の組替えのみ。assert は削減せず1検査と失敗メッセージを追加" }
  adjacent_tests: { result: pass, suites_run: ["tests/test_startup_windows.py", "tests/test_startup_foreground_audit.py", "全件 2493 passed 単一プロセス 804秒"] }
  revert_and_reconfirm: { result: pass, bug_returned_on_revert: true, fixed_on_reapply: true }
  guardrail_verdict: accepted
files_changed: [tests/test_startup_windows.py]
commit: ba4f221
open_items:
  - "11-28 の負荷源は未特定（再起動後で観測不能）。再発時は notice-call-audit の tick と同時刻のプロセス負荷を採る。"
  - "開発履歴.md へ 2026-12-09 付で追記済み（Phase06 差分と同じコミット）。"
  - "Phase 06 / 06-05 のコミット保留解除・STATE/HANDOFF 更新は本セッションの対象外。"
