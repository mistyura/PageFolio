# 区分Cの実機採取手順

対象は 06-05-02 の設定通知・サンプル配布 X01〜X06 の20行。試行は配布候補 v1.10.2 の隔離コピーで1行ずつ行う。共通条件と正式採用の条件は [06-UAT.md](06-UAT.md#x01-設定ファイル不存在の既定起動) と [06-UAT-PREPARATION.md](06-UAT-PREPARATION.md) に従う。

初回は **X06/about-version-match** から始める。画面操作と配布メタデータの照合だけで試行でき、通知の表示時間や設定障害の準備が不要。

## 試行の準備

1. Phase 04・05 の検証鮮度、配布候補の EXE・配布ツリー・report の識別子を確認する。復元配布物を使う場合も [台帳](06-MANUAL-EVIDENCE.json) の target に一致するものを指定する。通常利用の PageFolio は利用者に保存と終了を任せる。
2. シェル実行ツールで作業ツリー直下から下の準備コマンドを実行する。カードの `@production-exe` を外し、`/` を `.` に変えた文字列を `--case` にする。既存 CLI が全ファイルと report を照合し、既定の `.planning/tmp/release-uat-<ID>` にコピーする。
3. 付表の設定障害が必要なら、別のシェル実行セッションで `fault` を起動する。出力を run の `evidence/fault.json` に保存し、`established` と probe の結果を読んでから `start` へ進む。保持プロセスは採取の終わりまで維持する。X02 の破損用 JSON など、宣言済み overlay としてのみ変更する。
4. `start` の結果で一次プロセスの PID・生成時刻・EXE パスを確認する。通知の初期表示を測る X01〜X03 は、起動前から独立した観測を準備する。CLI の安定待ちと画面の取得には遅延がある。
5. 製品は終了時に `pagefolio_settings.json` を作成する。設定障害を使わない行でも、起動前に `declare_overlay(run, {"pagefolio_settings.json": None}, ...)` で不存在を宣言しておく（未宣言だと停止後の照合が `undeclared` で不成立になり、W01 の前例どおり採用できない。2026-12-09 の X06 初回2件で発生）。操作直前と直後を記録し、終了後は run の `inspect`・`stop` の出力、設定やサンプルの前後ハッシュ、必要な probe を保存する。通常終了自体を評価する行は終了を観測してから回収する。障害保持を解くときは所有 run の `release-fault.flag` を使う。元の配布ツリーと設定・プロンプトの不変を確認する。**採用判断の前に、停止後の `verify_copy` が `ok: true` であることを必ず確認する。**

```powershell
$uat = 'tests/release_uat_support.py'
$card = 'X06/about-version-match@production-exe'
$case = $card.Split('@')[0].Replace('/', '.')
$distribution = Join-Path $env:LOCALAPPDATA 'PageFolio-release/pf06_final_3f96a37a7cef4ee1ab3a1c1b2f2c435f/PageFolio-v1.10.2'
$prepared = & .venv/Scripts/python.exe $uat prepare --distribution $distribution --case $case
if ($LASTEXITCODE -ne 0) { throw '隔離コピーの準備に失敗' }
$manifest = $prepared | ConvertFrom-Json
$run = $manifest.run
$target = (Get-Content -Raw -Encoding utf8 '.planning/phases/06-release-validation/06-MANUAL-EVIDENCE.json' | ConvertFrom-Json).target
if ($manifest.source.exe_sha256 -ne $target.exe_sha256 -or
    $manifest.source.tree_sha256 -ne $target.tree_sha256 -or
    $manifest.source.report_run_id -ne $target.final_run_id -or
    $manifest.source.version -ne $target.version) { throw '隔離コピーが台帳の対象と不一致' }
```

必要な overlay を宣言し、障害がある行は別のシェル実行で `fault` を起動する。次は `save-write` の例。

```powershell
& .venv/Scripts/python.exe -u $uat fault --run $run --kind save-write |
  Set-Content -Encoding utf8 (Join-Path $run 'evidence/fault.json')
```

準備の結果を照合してから起動する。

```powershell
& .venv/Scripts/python.exe $uat start --run $run
```

画面操作と観察が終わってから、同じ run を点検して回収する。

```powershell
& .venv/Scripts/python.exe $uat inspect --run $run |
  Set-Content -Encoding utf8 (Join-Path $run 'evidence/section-c-inspect.json')
& .venv/Scripts/python.exe $uat stop --run $run |
  Set-Content -Encoding utf8 (Join-Path $run 'evidence/section-c-stop.json')
```

`$distribution` は確認済み配布元の絶対パス。X06 では次のように、2種類のサンプルを許可された実ファイル名にバイト同一でコピーし、起動前に既存の `declare_overlay` で宣言する。X06 の OCR 行は `prepare --pdf ocr-one-page` と既存のループバック OCR 設定を使う。コピー・ハッシュ取得・障害準備・サーバー起動はシェル側で行う。

```powershell
$sampleOverlay = @'
import sys
from pathlib import Path
sys.path.insert(0, "tests")
from release_uat_support import declare_overlay, load_run

run = Path(sys.argv[1])
copy = Path(load_run(run)["copy"])
declare_overlay(run, {
    "pagefolio_settings.json": None,
    "ocr_custom_prompt.md": (copy / "ocr_custom_prompt_sample.md").read_bytes(),
    "ocr_summary_prompt.md": (copy / "ocr_summary_prompt_sample.md").read_bytes(),
}, "X06 で使う同梱サンプルの個別コピー")
'@
& .venv/Scripts/python.exe -c $sampleOverlay $run
if ($LASTEXITCODE -ne 0) { throw 'サンプル overlay の準備に失敗' }
```

## Computer Use の進め方

1. `node_repl` で `@oai/sky` を初期化し、`sky.list_windows()` から、隔離 run の操作対象として一意に識別できるウィンドウを探す。製品ウィンドウの見出しが同一の場合は、CLI の所有プロセスやウィンドウ記録と照合できるまで入力を保留する。モーダルが親の画面に映らない場合は、一覧を取り直して該当の子ウィンドウを選ぶ。
2. `sky.get_window_state` で最新状態を表示する。アクセシビリティツリーに対象があれば `element_index` を使う。対象が無ければ最新の表示画像と `screenshotId` から対象を選ぶ。1操作ごとに状態を取り直し、文字を入力する前にはフォーカスを確認する。作用が不明なときは現状を観察してから判断する。
3. 画面で読めた文言は原文と観察時刻を記す。通常操作の準備や予行を Computer Use に任せられる。正式カードが利用者操作・直接回答を要求する段階は本人に引き継ぎ、本人の操作後に回答原文を同じ run ID に紐づける。表示時間やフォーカスを測る区間では、途中のアクティブ化や追加クリックを避ける。
4. 画面から読み取れない事実は機械記録を参照する。画面取得に間に合わなかった通知は観察欠落として残す。異常や想定外のダイアログがあれば、その時点の観察と原本を保存し 06-UAT の回収手順へ移る。

```js
if (!globalThis.sky) {
  const { sky } = await import("@oai/sky");
  globalThis.sky = sky;
}
globalThis.sectionCWindows = await sky.list_windows();
nodeRepl.write(JSON.stringify(globalThis.sectionCWindows));
```

続くセルで、一覧から照合したウィンドウを `sky.get_window` で取得し、`sky.get_window_state({window})` で表示する。観察結果が出た後の別セルで、対象を指定して入力し再観察する。

### 最初の試行の手順

X06/about-version-match の隔離 run を開始したら、まず本体タイトルを読む。右ペインの「⚙ 設定」にある「ℹ About」を開き、版文字列をそのまま記録する。利用者の直接回答と、同じ run の配布フォルダー名・`release-report.json`・`APP_VERSION` の照合結果を採取する。ダイアログを閉じたら、隔離 run を回収して補助記録の dry-run を行う。

次のコマンドで照合元の3つの値を記録できる。画面で読んだ版文字列と、この3つの値を照合する。

```powershell
$manifest = Get-Content -Raw -Encoding utf8 (Join-Path $run 'manifest.json') | ConvertFrom-Json
$report = Get-Content -Raw -Encoding utf8 (Join-Path $manifest.copy 'release-report.json') | ConvertFrom-Json
[ordered]@{
  run_id = $manifest.run_id
  folder_name = Split-Path -Leaf $manifest.source.distribution
  report_version = $report.version
  app_version = $manifest.source.app_version_in_repo
  observed_at = [DateTimeOffset]::Now.ToString('o')
} | ConvertTo-Json | Set-Content -Encoding utf8 (Join-Path $run 'evidence/version-check.json')
```

## カードごとの操作と観測

ID は末尾の `@production-exe` を省略している。各行で必要な観測キーは recorder の `--list` で現行台帳から確認できる。

| カード | 準備と画面操作 | 別に記録する事実 |
|---|---|---|
| X01/missing | `missing`。起動後の既定画面と警告の有無を観察し、終了する。 | 起動時と安定時点で設定が無いこと、独立した終了後に設定が生成されたか。 |
| X02/corrupt | `corrupt`。起動直後の非モーダル通知を読む。既定画面と入力先を観察する。 | 破損 JSON の前後ハッシュと通知前後のフォーカス。 |
| X03/unreadable | `unreadable`。起動通知を読み、「設定」を開いて同値を適用し、その結果を観察する。 | 外部保持 PID・生成時刻、共有違反32、保持の継続と解放後の原本ハッシュ。 |
| X04/general-settings | `save-write`。「⚙ 設定」で一般設定を同値適用。 | 下記の X04 共通計測。 |
| X04/llm-or-external-prompt | `save-write`。隔離された LLM 設定か外部プロンプト編集を開き、試験値で保存する。 | 選んだ保存経路と X04 共通計測。 |
| X04/shortcut | `save-write`。ショートカット設定で未使用の入力に変更し、適用する。 | X04 共通計測。 |
| X04/plugin-change | `save-write`。隔離環境内の既存ローカルプラグインの有効・無効を切り替える。 | 対象プラグインと X04 共通計測。 |
| X04/ocr-conditions | `save-write`。OCR 条件の並列数などを変更する。 | X04 共通計測。 |
| X04/tool-settings | `save-write`。モザイク粒度などの値を変更する。 | X04 共通計測。 |
| X04/window-exit | `save-write`。終了操作と確認を進め、初回終了後のウィンドウと通知を観察する。 | 確認応答、保存試行、ウィンドウの存続、X04 共通計測。 |
| X04/replace-notification | `save-replace`。一般設定を同値適用する。 | X04 共通計測。共有モードと DELETE 拒否32で置換失敗を確認する。 |
| X05/fifo-10s | `save-write`。同値適用を2回。各通知を観察し、自然消去を測った試行と閉じる操作を識別できるように記録する。 | 適用と表示・消去の時刻、通知の順序と件数、障害 probe。 |
| X05/rebuild-remaining-time | `save-write`。通知が表示されている間に言語を切り替える。 | 再構築前の表示開始、切替、再表示・消去の時刻、障害 probe。 |
| X05/exit-no-first-fail-second-exit | `save-replace`。終了→「いいえ」、再度終了→「はい」、その後もう一度終了を別々に記録する。 | 各段階の保存試行または抑止の外部観測、元設定、probe、通常終了と強制回収の区別。 |
| X05/unreadable-save-suppressed | `unreadable`。同値適用を複数回行って通知を読み、終了確認後も観察する。 | 保存抑止、発生順、設定保持の probe、通常終了と強制回収の区別。 |
| X06/sample-llm-ui-read | サンプルを `ocr_custom_prompt.md` として宣言し、LLM 設定の外部プロンプトを開いて先頭を読む。 | 同梱・コピー・表示先頭の照合と配布物のハッシュ。 |
| X06/sample-ocr-actual-read | ループバック合成 OCR と画像1ページ PDF を準備する。コピーしたプロンプトで OCR を実行し結果画面を確認する。 | 完了した POST 1件と受信プロンプトの一致。既存の `serve-ocr` は本文を保存しないため、[06-section-c-serve-ocr.py](06-section-c-serve-ocr.py) を使う（下の「X06 の OCR 行」）。 |
| X06/name-collision-stops | 既存同名の合成ファイルを用意し、ガイドに従って衝突した時点で停止する。 | 両ファイルの前後ハッシュと上書き無し。上書き、置換、削除の操作は使わない。 |
| X06/guide-update-steps | 使い捨ての新旧フォルダーで同梱ガイドを開く。対象を選び、既存名を保護しながら試験用コピーを確認する。 | コピーしたファイル、両フォルダー、旧側の保持と配布物のハッシュ。 |
| X06/about-version-match | 本体タイトルと右ペインの「ℹ About」を観察する。 | 表示版をフォルダー・同梱 report・`APP_VERSION` と照合。 |

X04 共通では、操作前後の画面値、通知原文、同じタイムライン上の操作・通知時刻、障害 probe、設定原本と一時ファイルの状態を採る。write と replace の区別には外部 probe を使う。X05 の「表示されなかった」「保存試行がなかった」を画面の点観測だけで判定しない。X04 の変更や X06 のコピーは合成 fixture に限定する。LLM プロバイダー、認証、Windows の権限設定には触れず、OCR の接続先は同じ run のループバックに固定する。

## 補助記録を保存する

機械原本の JSON・JSONL・テキストは同じ run の `evidence/` 直下に保存する。`evidence/section-c-input.json` に次の構造で観察を書き、実際の run ID・値・時刻を入れる。欠落がある場合は `notes` に事情を記し、そのキーの観察を省略できる。記録される項目名は台帳の必須観測キーと一致させる。

```json
{
  "run_id": "<隔離 run の ID>",
  "card": "X06/about-version-match@production-exe",
  "observations": [
    {
      "field": "about_version_text",
      "source": "computer-use",
      "observed_at": "<タイムゾーン付き ISO 8601>",
      "original": "<画面で読めた原文>"
    },
    {
      "field": "about_version_text",
      "source": "human-direct",
      "observed_at": "<タイムゾーン付き ISO 8601>",
      "original": "<利用者の直接回答の原文>",
      "source_ref": "<回答したメッセージまたは専用記録>"
    },
    {
      "field": "matches_folder_and_report",
      "source": "machine",
      "observed_at": "<タイムゾーン付き ISO 8601>",
      "original": "<照合の結果>",
      "artifact": "version-check.json"
    }
  ],
  "notes": ""
}
```

```powershell
$recorder = '.planning/phases/06-release-validation/06-section-c-record.cjs'
node $recorder --list
node $recorder --row $card --run $run --dry-run
node $recorder --row $card --run $run --write
```

この recorder は `evidence/section-c-observations.json` に観察原文、機械原本の SHA-256、未観察の項目を保存する。1 runにつき1回だけ書ける。復元に備え、補助記録と、その参照先の原本・入力ファイル・manifest を同じ試行として保全する。正式採用は本人回答と該当行の機械観測を別途照合し、採用対象が確定してから台帳の監査を行う。

## 補助スクリプト（2026-12-09 追加）

Computer Use が使えない環境で、X01・X06 の採取に使った補助です。

| ファイル | 用途 |
|----------|------|
| [06-section-c-printwindow.py](06-section-c-printwindow.py) | 所有 PID の可視ウィンドウを PrintWindow で画像として取得し、`evidence/<prefix>-<n>.png` と `<prefix>.json`（SHA-256 付き）を保存する。前面の重なりの影響を受けない。recorder の機械観察の artifact には `<prefix>.json` を指定する |
| [06-section-c-settings-watch.py](06-section-c-settings-watch.py) | 起動前から別のシェル実行で動かし、設定ファイルと `.tmp` の有無の変化を 100ms 間隔で `evidence/settings-watch.jsonl` に記録する。回収後に `<run>/watch-stop.flag` で止める |
| [06-section-c-burst.py](06-section-c-burst.py) | 2026-12-19 追加（X02 で使用）。起動前から別のシェル実行で動かし、製品 EXE のプロセス出現を待って 0.5 秒間隔で前面ウィンドウ（HWND/PID）と所有ウィンドウの PrintWindow 画像を `evidence/<prefix>.jsonl` と、変化した画像だけの `<prefix>-f<n>-w<i>.png` に記録する。数秒で消える通知の表示・消去時刻と入力先の外部観測に使う。前面が製品外のときはウィンドウ名を記録しない。`<run>/<prefix>-stop.flag` で止める。recorder の artifact には `<prefix>.jsonl` を指定する |
| [06-section-c-adopt.cjs](06-section-c-adopt.cjs) | 利用者の採用承認を受けて、1 行を台帳へ pass として記録する。原本を `06-05-evidence/` へ写し、ハッシュ一覧と回答記録を作ってから台帳を更新する。dry-run を先に行う。spec の例は [06-section-c-specs/X01_missing.json](06-section-c-specs/X01_missing.json) |
| [06-section-c-serve-ocr.py](06-section-c-serve-ocr.py) | 2026-12-23 追加（X06/sample-ocr-actual-read 専用）。合成 OCR サーバーに受信プロンプトの記録を加え、停止時に `evidence/ocr-prompt-check.json` へ `prompt_used_in_request` と `post_count_1` の判定を書く。画像本体は保存しない |

一回限りの台帳操作に使ったスクリプトは [06-section-c-oneoff/](06-section-c-oneoff/README.md) に来歴として残す。

### X06 の OCR 行

カードの `serve-ocr` の代わりに次を使う。順序は、`prepare --pdf ocr-one-page` → サンプル overlay の宣言 → サーバー起動 → `start`。overlay の宣言は設定ファイルを消すため、サーバー起動より後に行わない。

```powershell
& .venv/Scripts/python.exe -u .planning/phases/06-release-validation/06-section-c-serve-ocr.py --run $run
```

1. 起動時に接続情報が表示されたことを確認してから `start` する。コピーが同梱サンプルと違う、製品が起動済み、記録済みの run のいずれかなら、終了コード 2 で起動しない。
2. 利用者は `fixtures/ocr-one-page.pdf` を開き、1ページの OCR を1回だけ実行する。サマリは実行しない。
3. 応答は待機する。`<run>/release.flag` を作ると返る。上限は90秒で、超えると `post_count_1` は不成立になる。
4. 結果の画面を確認し、製品を `stop` してから `<run>/stop-fake-ocr.flag` を作る。終了コードは、両項目が成立なら 0、不成立なら 1。
5. recorder の `prompt_used_in_request` と `post_count_1` の artifact に `ocr-prompt-check.json` を指定する。受信した原文は `fake-ocr-events.jsonl` の `request_texts` にある。

### 1 行の流れ

1. `prepare` → 台帳 target と照合 → `declare_overlay` で設定不存在（障害行は `fault` がこれを行う）や必要なファイルを宣言する。
2. 必要なら `fault` と `06-section-c-settings-watch.py` をそれぞれ別のシェル実行で起動しておく。通知の初期表示を測る行（X01〜X03 など）は `06-section-c-burst.py` も起動前に動かす。
   - 起動元のシェルが前面でないと製品が前面化せず、利用者が通知を見られないことがある（X02 初回 b43c985e）。他のウィンドウを最小化し、利用者が画面を見ている状態で `start` する。
   - 通知は約 10 秒で消えて読み直せない。文言は表示中にその場で書き写してもらう。
   - 案内は「準備できた」を受ける前にすべて伝え、以後は返信を待たず画面を見てもらう。起動後の案内は通知の表示開始に間に合わない（X03 初回 98371d34）。文言はスマートフォンでの撮影を勧める。
   - ボタン名は画面の表記で伝える。一般設定は「⚙ テーマ・フォント設定…」→「✔ 適用」。
3. `start` → 利用者に操作と回答を依頼し、表示中に `06-section-c-printwindow.py` で画像を取得する。
4. `inspect` → `stop` → `release-fault.flag`・`watch-stop.flag` で保持を解放する。
5. 停止後の照合を `evidence/verify-after-stop.json` に保存し、`ok: true` を確認する。

   ```powershell
   $verify = @'
   import sys, json
   sys.path.insert(0, "tests")
   from pathlib import Path
   from release_uat_support import verify_copy, load_run
   run = Path(sys.argv[1])
   result = verify_copy(load_run(run))
   (run / "evidence" / "verify-after-stop.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
   print(json.dumps(result, ensure_ascii=False))
   '@
   & .venv/Scripts/python.exe -c $verify $run
   ```

6. `evidence/section-c-input.json` を書き、`06-section-c-record.cjs` を dry-run してから `--write` する。
7. 利用者に採用可否を確認し、承認後に spec を作って `06-section-c-adopt.cjs` を dry-run してから `--write` する。その後 `audit --allow-pending` を実行する。
