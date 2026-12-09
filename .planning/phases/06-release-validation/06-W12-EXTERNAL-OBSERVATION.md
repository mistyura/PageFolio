# W12b・W12c　未改変EXEの外部観測予行

世代5の配布候補について、二次プロセス自身が呼ぶ `user32!AllowSetForegroundWindow` をWindowsのTime Travel Debugging（TTD）で記録し、終了後にWinDbgで読み取るための予行。対象はW12bのEXE二次7行とW12cのEXE二次2行。正式な観察・回答の時点は [W12b](06-W12B-COLLECTION.md) と [W12c](06-W12C-COLLECTION.md) のカードに従う。

## 配布物と起動経路の照合

リポジトリ直下から次を実行すると、現行台帳・各driverの起動経路・配布元の全ファイル・Phase04の検証状態を照合する。tracerを含む行では既存のtracer検証も実行する。各行の primary と secondary は起動順、route は二次の起動方法を表す。

```powershell
$preflight = '.planning/phases/06-release-validation/06-w12-external-preflight.py'
& .venv/Scripts/python.exe $preflight
```

最初の予行は `W12c/terminal-exe@production-exe`。一次・二次の両方に同じ隔離コピーを使う。新しい予行を始めるときだけコピーを作る。下記の `start` は、管理者端末でTTDの利用許諾と対象限定フィルターを確認し、通常権限の端末と録画端末の両方が使用できる時点で実行する。

```powershell
$card = 'W12c/terminal-exe@production-exe'
$result = & .venv/Scripts/python.exe $preflight --row $card --prepare-peer
if ($LASTEXITCODE -ne 0) { throw '隔離コピーの照合に失敗' }
$pilot = ($result | ConvertFrom-Json).pilot
$uat = 'tests/release_uat_support.py'
& .venv/Scripts/python.exe $uat start --run $pilot.run
if ($LASTEXITCODE -ne 0) { throw '一次起動に失敗' }
```

準備済みrunを再開するときは、その `evidence/w12-observation-plan.json` を `Get-Content -Raw -Encoding utf8` と `ConvertFrom-Json` で読み、`pilot` フィールドを `$pilot` に代入する。同じカードの現行preflightを `--row` だけで再確認し、記録中のreleaseのrun_id・EXE・配布ツリーのSHA-256が一致することを確かめてから `start` に進む。

W12bの `--prepare-peer` が作るのは各行の二次専用コピー。一次は行の primary に合わせる。EXE同士の予行では既存CLIの `peer --run <一次run> --with-run <二次run>` が一次の所有確認と二次の起動を行う。Python一次の2行では既存W12b driverの固定namespaceの一次を使う。正式driverは独自にrunを作るため、予行用コピーのフィルターを流用すると別パスを監視してしまう。実測方式を正式driverに組み込む際は、二次を起動する前にその試行の実コピーのパスを録画担当へ渡す。

## 隔離した二次EXEを一度だけ記録する

1. 通常権限の一次が起動したら、上の start が返したPID・生成FILETIME・sessionとイメージパスを保存する。別の管理者端末には `$pilot.image` と `$pilot.trace_directory` の**今回の絶対パス**を渡す。Explorerと端末の起動経路はカードどおりに保つ。
2. 管理者端末でMicrosoftの独立パッケージ `Microsoft.TimeTravelDebugging` の `TTD.exe` を使い、下記の条件で二次起動を待つ。事前に `TTD.exe -help` で使用版のオプションを照合する。フィルターが使えない場合は予行を止める。TTDの初回ライセンス画面は利用者が確認する。

```powershell
# $image と $traceDir はこの試行の pilot.image と pilot.trace_directory の完全な値。
TTD.exe -out $traceDir -noUI -cmdLineFilter $image -monitor PageFolio.exe
```

3. 監視の開始を確認してから、端末予行では次を通常権限の元の端末で一度だけ実行する。PIDと生成時刻を取得し、二次終了直後の前景を保存する。正式試行では各driverが指定した起動方法を使う。W12cのExplorer行では本人が隔離EXEをダブルクリックする。W12bの `exe-tracer` ではtracerの隔離コピーが二次、`tracer-exe` では最終版の隔離コピーが二次になる。

```powershell
$peer = Start-Process -FilePath $pilot.image -WorkingDirectory (Split-Path $pilot.image) -PassThru
try {
    $identity = [ordered]@{
        pid = $peer.Id
        created_filetime = $peer.StartTime.ToUniversalTime().ToFileTimeUtc().ToString()
        session = $peer.SessionId
        image = $peer.MainModule.FileName
    }
    if ($identity.image -ne $pilot.image) { throw '二次のイメージパスが不一致' }
    $identity | ConvertTo-Json | Out-File (Join-Path $pilot.trace_directory 'pilot-peer.json') -NoClobber -Encoding utf8
    if (-not $peer.WaitForExit(38000)) { throw '二次の終了期限を超過' }
    & .venv/Scripts/python.exe $uat inspect --run $pilot.run
} finally {
    $peer.Dispose()
}
```
4. 外部から二次PID・生成FILETIME・session・イメージパス・実foregroundを同じ試行で保存する。TTDの監視表示には記録したPID・親PID・ファイル名が出る。一次や別プロセスが記録された場合、二次が複数ある場合、既存の制限時間を超えた場合は不成立。予行では入力欄を戻した後の人手による正式採用を求めない。
5. 二次の終了と記録の確定を確認し、監視端末の Ctrl+C で今回の監視を終了する。失敗・中断時も監視を終了し、元の端末で `inspect --run $pilot.run`、`stop --run $pilot.run` を同じCLIで実行する。出力・trace・TTDの付随ログとSHA-256をrunの evidence に保存する。記録後の配布元・隔離コピーは既存の回収手順で照合する。

## 終了後に実測値を取り出す

WinDbgで今回の二次PIDの .run を開く。再生用シンボルを読み込み、user32がロードされた位置で次を実行する。シンボル名は `x USER32!AllowSetForegroundWindow` で確認できる。先頭の件数が1の場合だけ2行目以降を実行する。

```text
dx @$cursession.TTD.Calls("USER32!AllowSetForegroundWindow").Count()
dx @$w12call = @$cursession.TTD.Calls("USER32!AllowSetForegroundWindow")[0]
dx -r2 @$w12call
dx @$w12call.TimeEnd.SeekTo()
dx @$curprocess.Id
dx @$curthread.Id
dx @$teb->LastErrorValue
```

| 照合するもの | 必要な原本 |
|---|---|
| 呼び出し元 | 呼び出しが1件で、再生対象が今回の二次PID・イメージ。外部記録の生成FILETIME・session・配布物hashを紐づける。 |
| 許可先と戻り | Callsの第1引数が今回の一次PID。戻りのWin32 BOOLは下位32ビットの0／非0を記録する。 |
| OSエラー | TimeEndで選ばれたスレッドがCallsのThreadIdと一致した時点のLastErrorValue。成功時も観測した整数を残す。成功時の残存値は失敗の理由に使わない。 |
| 観測の独立性 | 生の .run、TTD出力、WinDbgの時点・引数・戻り・エラーを含む全文、同じ試行の一次・二次身元、実foreground、入力経路を残す。 |

呼び出しが欠落・複数、シンボルや戻り時点が不明、別スレッド、対象PID不一致の場合は採用を保留する。現行の正式recorderはEXE二次を拒否する。初回予行で実値・身元・時間内の動作が揃った後に、W12bのPython一次／配布一次とW12cのEXE一次それぞれのmanifest照合、証拠保全、別runの拒否を実装・検証する。準備結果や手入力の数値だけでは正式台帳を更新しない。

TTDの監視には管理者権限が必要で、録画中は対象プロセスに記録機構が入り、実行時間も変わり得る。起動経路・権限・前景・既存の時間上限への影響を予行で評価し、現行カードの「hookなし」との整合を確認してから正式採用の可否を判断する。[MicrosoftのTTD録画手順](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/time-travel-debugging-ttd-exe-command-line-util)・[Callsの項目](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/time-travel-debugging-calls-objects)・[スレッドのLastErrorValue](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/time-travel-debugging-object-model)
