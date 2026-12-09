---
status: resolved
trigger: phase06-w05c-module-foreground
created: 2026-11-23
updated: 2026-11-23
---

# W05c module 初回の前面化拒否

## 症状と証拠

- 初回 module は利用者が終了確認を手前で見られず操作しなかった。機械ログに `native_no` と `marker_created` はない。隔離 owner を単発回収し、原本の写し74件を照合済み。
- 確認中 peer は対象 owner と終了確認 HWND を照合した。`AllowSetForegroundWindow` は `allowed=false`、`os_error=5`、終端は `foreground_denied`。初回 script の成功証拠では同 API が `allowed=true`、`os_error=0`、終端 `completed`。同一 Windows ログインセッションで通常権限。前面だった HWND は採取開始時点から異なる。
- Windows は、フォアグラウンドのプロセスから開始されたプロセスなどに前面化を許可する。実行条件を変え、利用者操作で前面になった専用開始ウィンドウから既存 v3 採取を開始する。拒否の具体的な原因はこの比較では特定できていない。 [SetForegroundWindow](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow)

## 再試行の区別

開始ボタン操作直後にそのウィンドウが実際の前面かを照合する。新しい plan・run を1回だけ使う。アプリの前面化を代行せず、製品・試験・タイムアウト・記録条件は現行のまま。機械記録と利用者の直接観察の両方で判定する。

## 前面の開始ウィンドウからの新規採取

- plan `06-05-w05c-v3-module-20261123T052354Z.json`、run `pagefolio-uat-ed146e68e4bc45c0b43dd6b62f46eacc`。開始ボタン操作直後の前面 HWND は 7606228 で開始ウィンドウの PID に一致。
- 確認中 peer は `allowed=true`、`os_error=0`、終端 `completed`。実 No と元マーカーが記録された。No 後 peer では `allowed=false`、`os_error=5` と終端 `completed` をそれぞれ記録した。
- 機械採取を完了し、元の検証用プロセスの終了・原本不変・封印91ファイルの SHA-256 一致を確認した。封印記録 SHA-256 `46e5041afbe83fd8878b4f2ab3480ae9b6188fe5807deb48d84a941303447865`。正式採用は本人の観察回答と承認待ち。


## 正式記録

本人の回答と採用承認が機械証拠と一致。dry-run後に module を正式記録し、W05c指定監査3/3、保存原本80件のハッシュ一致を確認した。初回の拒否原因は特定範囲を増やせないため、今後も前面の開始ウィンドウを起点とする。
