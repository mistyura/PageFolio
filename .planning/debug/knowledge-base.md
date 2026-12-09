# GSD Debug Knowledge Base

解決済みデバッグの知見。類似症状の調査で仮説と再発防止策を参照する。

---

## w02-preview-peer-expired — Tclのイベント待機停止で二次起動が期限切れになる

- **Date:** 2026-10-28
- **Error patterns:** W02/preview@module, os_error=233, connection_failed, expired, accepted後に5秒期限切れ, Alt+Tab, after停止, NtUserGetMessage, CPU/ctx増分0
- **Root cause(s):** Tk/Tclの通知器がタイムアウトのないGetMessageで待ち続け、afterによる起動要求処理が停止する機構を観測・人工再現。TclNotifier窓のない状態ではWM_TIMERによる回復も働かない。Alt+Tab直後に自然発生するきっかけは未特定であり、IME等が原因と確定したわけではない。
- **Fix:** 一次プロセスのTk初期化後にUiThreadWakeを開始し、生成元UIスレッドへ120ms周期でWM_NULLを投稿する。root破棄前に停止・回収し、補助スレッドはTk APIや入力/前面化APIを使わない。5秒期限は維持。ソース版v1.10.1で利用者確認済み。
- **Files changed:** pagefolio/startup_wake.py, pagefolio/__main__.py, pagefolio/startup_win32.py, tests/test_startup_wake.py, tests/startup_wake_child.py（ほか版同期・文書。詳細はresolved/w02-preview-peer-expired.md）
- **Why not caught:** 仮想時計の期限処理テストは停止後の期限切れを検証するが、Windows通知器のメッセージ消失からの回復を検証するゲートがなかった。
- **Recurrence guard:** tests/test_startup_wake.py:test_native_tcl_getmessage_stall_recovers_with_product_wakeで人工停止の対照群と製品見張りの回復を比較。test_entry_stops_wake_before_root_destructionで正常/異常終了の回収順を検証。投稿1か所を無効化した隔離コピーでは800.86ms停止し、実製品では122.73msで回復。全件2036件成功・通常操作の利用者確認済み。
- **Scope:** 本デバッグの解決確認。Phase 06正式受入・元のW02失敗証拠の変更・EXE再生成・出荷承認は別。追加の30回再走は要求しない。

---

## notice-dedup-tests-fail-261209 — 通知重複抑止2試験が高負荷時に通知寿命を超えて失敗

- **Date:** 2026-12-09
- **Error patterns:** test_notice_dedup_eight_processes_keep_original_deadline, test_notice_dedup_different_reasons_and_manual_close_allow_new_owner, OSError 表示中の通知を確認できない, _verified_join, PostMessageW=0, WM_CLOSE, 通知寿命1800ms, 全件が通常の約3倍遅い
- **Root cause(s):** AND条件。(1) 試験が owner の通知表示後に子 process を起動しており、子の起動・import 時間が通知寿命1800msに混入する設計。(2) 子の起動が遅くなる機械状態（CPU高負荷）。busy 16本で両症状を決定的に再現。2026-11-28 の実際の負荷源は未特定。製品コードの回帰ではない。2026-11-06 の constructor 重複抑制試験と同系統。
- **Fix:** 子を通知呼出直前まで準備（hold_before_notice）してから owner を表示し、同時解放。呼出tick が表示〜期限内に入ることを検査。通知寿命・製品期限・期待値は不変（コミット ba4f221）。
- **Files changed:** tests/test_startup_windows.py
- **Why not caught:** notice-case 試験に、子の呼出が通知寿命内であることを保証する同期と検査がなかった。無負荷では余裕（最小331ms）で偶然通っていた。
- **Recurrence guard:** tests/test_startup_windows.py の hold-before-notice 同期と peers_called_while_notice_visible 検査。修正前ファイルは busy 16本で2 failed、release 前 sleep(2.0) の mutant は failed で検出。単一全件 2493 passed。
- **Scope:** 子 process を通知表示後に起動する他の試験を追加する際は同じ同期を使う。再発時は notice-call-audit の tick と同時刻のプロセス負荷を採取する。

---
