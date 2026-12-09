---
status: incomplete
quick_id: 261128-1v6
---

# W12b・W12c の外部観測準備

- 利用者選択は世代5の配布候補の維持。最終配布全体、Phase04のfresh判定、既存のtracer検証（64入力と配布物）を実行し、W12bのEXE二次7行とW12cのEXE二次2行の起動側・相手側・経路を確認した。
- [準備CLI](../../phases/06-release-validation/06-w12-external-preflight.py) は配布元を照合し、指定した未実施行の予行用コピーと計画を生成する。[外部観測手順](../../phases/06-release-validation/06-W12-EXTERNAL-OBSERVATION.md) に、通常権限の二次起動、対象コピーを限定した録画、呼び出しの戻りと同スレッドのOSエラーを照合する手順をまとめた。
- 最初の端末予行は `.planning/tmp/release-uat-6904045cc3b34ab0a348171697f92da2/evidence/w12-observation-plan.json` から再開する。準備完了時は `prepared`、所有プロセス0件。実EXEのSHA-256を計画と再照合した。
- Microsoft WinDbg 1.2611.4001.0、独立TTD 1.11.611.0を導入。現端末は通常権限。独立TTDは初回利用許諾待ちを返した。利用者による許諾確認と管理者端末での録画が必要。実トレースと正式recorderへの接続は未検証。
- 対象9行・tracer両方向・Explorerと端末の区別、重複・行欠落・世代違い・API観測欠落・対象外行の拒否を確認。手順内のPowerShell 4ブロックは構文検査済み。Ruff、format、AST、保留状態を許す台帳監査は成功。正式受入は必須108件中43件合格、65件未実施、対象外2件。
- 全件pytestは2491 passed / 2 failed / 1 warning（1957.45秒）。`test_notice_dedup_eight_processes_keep_original_deadline` は表示中の通知を確認できず、`test_notice_dedup_different_reasons_and_manual_close_allow_new_owner` は通知HWNDへの終了要求が0を返した。2件だけを別の一時領域で実行しても両方失敗した。原因は未確定。製品・試験コードの差分はない。全件合格を求めるプロジェクト規約に従いコミットを保留した。
- [初回失敗出力](../../tmp/w12-external-preflight-261128-pytest-failures.txt)。全件の生記録は `%TEMP%/pagefolio-w12-preflight-66a477d2ee2c4d6ba1d5ef6d4d0ae354`、2件の再現記録は `%TEMP%/pagefolio-w12-notice-diagnostic-bb476bc174b044dba788856d335830bb`。
