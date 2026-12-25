---
gsd_state_version: "1.0"
milestone: v1.10.0
milestone_name: 多重起動防止・起動操作の改善
current_phase: 06
current_phase_name: サンプル配布とリリース検証
current_plan: 5
status: 区分C 5件合格（X06 2件・X01/missing・X02/corrupt・X03/unreadable）。48件合格・60件未実施・対象外2件、出荷保留。
stopped_at: "06-05 区分C 5/20: X04/general-settings 1回目不採用、次は新しい隔離コピーで2回目（利用者同席が必要）"
last_updated: "2026-12-25T07:11:21.525Z"
last_activity: 2026-12-23
last_activity_desc: X03/unreadable を run 91424eb3 で採取し利用者承認で合格採用。
state_head: f6e1112548be3ccabc060ed65531e5f5005fa798
progress:
  total_phases: 3
  completed_phases: 2
  total_plans: 18
  completed_plans: 16
  percent: 67
---

## 2026-11-15 区分A 残8行完了（以下の履歴に優先）

W03/W04/W05a/W05b 各 script/module 8行を pass 記録（b550bb1〜915087d）。台帳 41 pass / 67 not-run / 対象外2、release_allowed=false。区分A Python 再採取は W05c 2行（recorder 未改修・別quick）を残すのみ。次は W05c recorder 改修 quick の開始判断（利用者）。正本は HANDOFF.json と phases/06-release-validation/.continue-here.md。

## 2026-11-15 中断時点（履歴）

quick 261115-gna の recorder 改修後、W01×4・W02×6 を現行Python入力で再採取し pass 記録（ac364a0 まで）。台帳 33 pass / 75 not-run / 対象外2、release_allowed=false。次は W03/pdf-3page@script（案内済み・未開始）→W04/W05a/W05b 各 script/module、記録は必ず --dry-run 先行。W05c 2行は recorder 別quick。正本は HANDOFF.json と phases/06-release-validation/.continue-here.md。

## 2026-11-15 最新の実行状態（以下の履歴に優先）

凍結を利用者承認で部分解除し、quick 261115-gna で区分A Python recorder 6経路（W05c除外）を formal_provenance 照合付きに改修。git clone やり直しで消えた .venv を requirements.txt 固定版で再作成（Python 3.15.2/PyMuPDF 1.28.2/Tk 9.0）、.planning/tmp も消失（生データは evidence/*-raw に保存済み）。単一全件 2488 passed/失敗0/ERROR0、187入力不変、Phase04/05 再検証 passed（digest 更新は executor の機械計算）。台帳は 23 pass/85 not-run のまま、release_allowed=false。次は W01/normal@script の実機採取（最初は --dry-run で記録確認）。W05c recorder は別 quick（tests fixture 変更・Phase04/05 再検証要）。

## 2026-11-07 最新の実行状態（以下の履歴に優先）

G4 W12a/b/c採取基盤の独立レビュー7指摘は全解消。単一全件2481passed/2warnings、174入力と追加12入力不変、全Ruff/format/AST成功。開発履歴追記のみを別記し、04は21/21・05は23/23で公式fresh passed。新tracer1回build成功/64入力照合、最終EXE不変。現行10pass/98必須not-run/対象外2、release_allowed=false。次はW12a/script-scriptを1行だけ利用者同席で採取。EXE内部API未取得のW12b7/W12c2は正式helper拒否、G5/G6・06-06未完了。

計画16/18、Phase06 6/8。新tracer生成だけ利用者の明示承認で実施済み。製品v1.10.2/固定最終EXEは不変、stage/commit/pushなし。現在UAT GUI/pytestの稼働なし。

## 2026-11-06 constructor同期後の実行状態（履歴）

Phase04 21/21・05 23/23は再検証fresh passed。通知試験同期修正後全件2401passed/2warnings、171入力前後不変、事後変更はMANUAL/UAT出力2件だけでmetadata49passed。Python20旧passをhash付き退避し現行not-run、EXE10pass維持。現行10pass/98not-run/対象外2。次はG4採取基盤と共通provenanceを整えてからPython20再採取、G4/G5/G6→06-06。

計画は16/18、Phase06は6/8。全件品質・親検証・人手受入・出荷判定は別々に管理する。旧30pass/G3 9/9は変更前入力の履歴であり現在の合格数ではない。記録の根拠はHANDOFF.jsonとphases/06-release-validation/.continue-here.md。製品/凍結EXE不変、commit/build/pushなし。


# Project State

## 2026-11-05 現行停止点（候補1回未完了）

計測39件/全件2293件成功・167入力不変、Phase04/05 fresh passed。新候補1回でNo/False/元マーカー成立。回答後処理前にwatchdog終了してnot-run、原本30ファイル＋回答copyを保全。追加試行0、元主因未解決。

$gsd-debug continue phase06-w05c-no-marker。保存済み新runの時系列から、120秒以内に回答後peer/回収前採取を完了させる実行手順を見直す。期限延長/追加GUI/追加試行/製品推測修正/commitなし。 正式台帳28pass/80not-run・対象外2、06-06未開始、出荷不可。正本は `phases/06-release-validation/06-W05C-CANDIDATE-STOP-20261105.md`。以下の開始待ちは過去の履歴。

## 2026-11-05 再試行前の再開点（履歴）

W05c v2計測/回収前検査/helperと39件の正負/実Windows対照を実装。native全件2293成功、167一意入力前後/現行一致。Phase04/05を必須ゲートで再検証し公式passed/fresh。正式script候補0回、製品/版/配布物/台帳不変・再build/commit/pushなし。元No不成立と過去事故は未解除。

利用者の操作可能時間の回答待ち。開始直前に入力/親鮮度/owner/lockを再照合し、新規W05c/scriptを1回だけ確認する。before_peer→回答後peer→before_stop→inspect→stop→正式helper dry-run→書込→行監査。 ready_for_retry=false、正式台帳28pass/80not-run・対象外2、出荷不可。詳細は `phases/06-release-validation/06-W05C-INSTRUMENTATION.md`。下記は方針設計時の履歴。

## 2026-11-05 方針設計時の再開方針

利用者指示によりW05cの証拠採取・再試行方針を見直し、`phases/06-release-validation/06-W05C-RETRY-POLICY.md` を設計正本とした。方針設計は完了、計測・回収前確認・helperの実装/正負対照は未実施、ready_for_retry=false。次はGSD内でその実装/検証を行う。実装/品質/鮮度/親再開ゲート成立前のGUI起動・同じ正常診断の反復を行わない。成立後の新規script候補は1回だけ、再発時は保存・回収してdebugへ戻す。元原因は未特定、正式受入28pass/80not-run・対象外2、06-05停止/06-06未開始・出荷不可を維持する。製品・試験・正式台帳を変更せず、今回の方針改訂で版更新や再buildは行わない。以下の再開履歴は本段落より古い。

## Project Reference

See: .planning/PROJECT.md (updated 2026-10-28)

**Core value:** 大きな PDF でも Undo/Redo が正しく・速く動作し、コードが読みやすく保守しやすい状態にする
**Current focus:** Phase 06 — サンプル配布とリリース検証

**過去のPhase 05 再検証（CR-03修正前）:** `$gsd-execute-phase 05` で全4計画の既存完了を確認し、staleだった独立検証を現行入力で23/23 passedへ更新した。Nyquistは4要件/9タスク・追加gap0、登録済みSecurity14 closed/open0、UIは利用者指定で既存静的22/24を再利用。製品/試験/依存/環境一致の全件2071 passed証拠を再利用した。新規CR-03（OCR無効化後も旧providerでサマリを送信できる）は重大・openのまま、Phase 05の設定I/O通知/原本保護とは別契約として追跡する。出荷停止を維持し、修正・回帰・再レビューを要する。Phase 06のW05b初回停止・限定debug再開点は変更しない。正本は `phases/05-config-notification/05-VERIFICATION.md` と `05-REVIEW.md`。

## Shipped Milestone: v1.9.0（2026-08-11・verified_closeout）

3 フェーズ / 15 プラン / 48 タスク。V190-* 全 27 要件 Complete（被覆 27/27）。
検証 3/3 passed・Nyquist COMPLIANT・セキュリティ threats_open 0・UAT 19/19 pass（issue 0）。
`APP_VERSION = v1.9.0`・テスト 1404 件グリーン・ruff クリーン。

アーカイブ: `milestones/v1.9.0-ROADMAP.md` / `milestones/v1.9.0-REQUIREMENTS.md` /
`milestones/v1.9.0-MILESTONE-AUDIT.md` / `milestones/v1.9.0-phases/`

> クローズ時の判断: 事前監査（audit-open）が検出した Phase 03 `03-UAT-RESULTS.md` [unknown]
> は誤検出（同ファイルは Plan 03-03 の成果物であり GSD の UAT セッションファイルではない。
> 実体である `03-UAT.md` は `status: complete`・19/19 pass・pending 0）。
> `v1.9.0-MILESTONE-AUDIT.md`（status: gaps_found）は Phase 2 完了時点（2026-08-11 17:03）の
> 監査であり、その 40 分後に開始した Phase 3 が指摘ギャップ（V190-QA-01/02/03）を全て解消済み。
> 以上より verified_closeout として確定した。

**2026-10-28 現行再開点:** 案B承認（W11-B-20261028）に基づく06-07/08を完了。CR-03=e13a00b、世代5の配布・実2build・保護/接続準備=8e83658、SUMMARY=4f90cde。Phase04 21/21・Phase05 23/23再検証済み。06-05はG1のW01全6行・W02全9行pass、指定ID監査成功。必須108行中15pass/93not-run、W11対象外2not-run。G1確定入力の全件2237 passed/2 warnings/159入力不変・Ruff/format/AST成功（g1-closeout-diagnostic-20261028）。一度のnative Tcl対照群timeoutは原因未確定・再現なしとして原本と追加診断を保持。G2/W03は自動Undo/Redoをmanual時に行わない準備へ修正し、対象実機26passed・監視機構確認成功。21:30:35 JSTにW03/pdf-3page@scriptの可視PowerShell PID31424を開始し、人手確認中。製品・凍結65入力は不変。Phase06は6/8計画完了・出荷未承認、pushなし。現在の詳細は06-05-CHECKPOINT.md、旧世代は06-08-SUMMARY.md。以下の旧停止記録は当時の判断。

**2026-11-05 ????:** W05c/script???????????quit-cancelled???????dry-run??????TclError???34????????owner?????/118?????????28pass/80not-run+???2???????/??/commit?????gsd-debug phase06-w05c-no-marker? ???`phases/06-release-validation/06-W05C-STOP-20261105.md`????paused????????????????????

## Current Position

Phase: 06 (サンプル配布とリリース検証) — EXECUTING
Current Plan: 5
Total Plans in Phase: 8
Plan: 5 of 8
Status: 区分C 5件合格。48件合格・60件未実施・対象外2件、出荷保留。
Last Activity: 2026-12-23 - X03/unreadable(91424eb3) を利用者承認で採用。quick 261223-q8t: X06/sample-ocr-actual-read の受信プロンプト照合を追加(a86aa8f)。前回 2026-12-19 - X02/corrupt(f5db24fc: fault corrupt保持、独立監視で破損JSON sha256 ed0de187… が起動前〜停止後不変・tmpなし、stop closed後 verify ok=true。起動前からの0.5秒間隔PrintWindow＋前面記録で本体内の非モーダル通知「保存済みの設定が破損しているため、既定値で起動しました。」を16:11:44.47Z表示〜16:11:54.49Z消去で取得、前面は本体HWNDのまま・通知用ウィンドウなし)を利用者承認で採用。本人回答は文言が記憶による食い違いあり(再読不可)・入力先「わからない」で、利用者が画像と機械観測を根拠とする選択Aの上で採用。初回 b43c985e は製品が前面化せず利用者が通知を目視できず不採用(.planning/tmp に残置、製品外ウィンドウ名を含むため未保全)。それ以前: 2026-12-09 - X01/missing(9b7da59a: fault missing保持、独立監視で起動前〜停止要求まで設定不存在、警告なし・既定起動、終了時作成は停止要求後、verify ok)を利用者承認で採用。それ以前: X06/about-version-match(bd97e22d: About v1.10.2・タイトルPageFolio・フォルダー/report/APP_VERSION一致)と X06/sample-llm-ui-read(e2462c6d: 同梱サンプルの個別コピーがLLM設定に読込・注記 ocr_custom_prompt.md 連動・前後hash不変)を、設定不存在宣言・PrintWindow画像付きで採取し停止後 verify_copy ok=true。利用者承認で採用。初回2件(59d6b4bb/f2361f06)は宣言漏れで不採用として attempts に保持。

**過去の再開点（世代3 W05b接続実証停止）:** 次は `$gsd-debug phase06-w05b-manual-switch` で、peer後の前景観測とチャット回答/手動切替の影響を限定調査する。再試行・driver/製品修正・追加GUI/build・06-05/06・commitを行わず、最初の現場を保持する。sandbox `d04061c65a42406c90736c4a3e183368` は画面不可視で未成立。native ocr-single `0d73a0cdf5b8465f9970b3702c2653e7` は同1POST完了と合成結果回答を記録したがprimary terminated/診断を保持し正常終了と書換えない。native W05b `cf52cf1df4db42a3b384db6f13a6c103` は同modal HWND6753582/同request完了、peer後前景はChatGPT側PID18044でprimary9920と不一致。利用者補足「自分で PageFolio に切り替えて確認した」により自動復帰成功の解釈を取り下げ、peer_returned_to_modal=false・原因/製品関与未確定とする。準備監査はこのW05b観測不足だけでexit1。原本copy/hash/補足/監査は `phases/06-release-validation/06-CONNECTION-STOP-20261028-evidence/`、停止報告は同 `06-CONNECTION-STOP-20261028.md`。全110行not-run、06-04-02未完了、06-05停止/06-06not-ready、Phase未完了・出荷停止。Phase04fresh/品質停止resolved/2071件成功の既存判定を戻さず、DEP-05/owner_missing等の原因解決とも混同しない。製品/tests/版/既存dirty/index/全失敗原本を保全、commitなし。

**過去の再開点（CR-03修正前の品質停止解除後）:** `$gsd-execute-phase 06` のresume_contractで現行入力・依存検証の鮮度・台帳を照合する。利用者の停止条件解消指示後、過去診断1件の原本を保存してAST不変で整形、全体Ruff137件成功。実OS監査接続/owner＋8 peer試験は各1回成功し、単一全件2071 passed/2 warnings/480.86秒/exit0、失敗0・ERROR0・skip0・入力不変で品質停止を解除した。証拠は `debug/quality-gate-unblock-20261028/`、判断は `debug/quality-gate-unblock.md`。元の1846 passed/1 failedと47原本は保持し、過去の原因/製品関与は未確定のまま。実2回build/build監査/自動準備と旧世代原本を保持し、古い成功hashへ新しい入力を付け替えない。接続人手2条件と全110受入、準備監査の旧世代16 run参照不足、依存検証の鮮度再照合は未実施。Phase06完了・出荷は未承認、DEP-05/owner_missing/WR-01等の過去原因は未解除。Phaseの後続実行・commit・出荷は本修正では行っていない。

**最新のPhase 04再検証（2026-10-28）:** 6/6計画・13タスク・5要件のゲートを順に再監査。Nyquist validated/compliant、Security 22 closed/open 0、UI partialとWR-01 deferredを維持。独立verifierは承認済みPhase 4の自動/Windows subprocess・A1〜A5・証拠照合について21/21 passed、v4指紋を再計算しowner照会もpassedでstaleなし。全件2047 passed/1 warning/427.01秒の生証拠は、監査開始時118/118入力一致を確認して再利用した。VALIDATION更新後のDoDは19 passed。製品・試験・版番号は本再検証で変更なし。禁止事項3件はflagged-unverified、W人手項目はPhase 6でnot-run、リリース停止を維持。初回前景変化の発生原因・DEP-05・owner_missing・WR-01等は未解除。旧停止報告と失敗原本を保持し、本結果で当時の失敗を書き換えない。証拠は`phases/04-startup-control/04-GATES-RESUME-20261028.md`と`04-VERIFICATION.md`。

以下の「今回の調査」「今回の再開結果」は本再検証より前の経過。現行判定と再開点は本段落と下記「現行再開点」を優先する。

**今回の調査（2026-10-28）:** `debug/startup-wake-foreground.md` に試験の偽陽性を実証した正負対照と修正を記録。実前景・待ち解除・worker終了が正常でも、前景観測値への外部変化注入だけで旧assertは失敗した。製品は変更せず、担当2テストで許可API/自スレッドWM_NULL/呼出TID/worker停止を直接検証し、子JSONをassert前に保存。対象23件成功。初回原本の前景変化の原因はデータ欠落で未確定。調査中の全件初回は198 passed / 1 failedでDoDがPhase 04のROADMAP完了表示とVALIDATION draftの不整合を検出したため、過去の6/6 SUMMARYを保持したままPhase 04をIn Progressへ戻した。VALIDATIONや独立verificationを合格へ書換えていない。全件再検証結果は同debug証拠へ追記する。正式なPhase 04/06完了・実機受入・EXE再生成・出荷合格を意味しない。

**今回の再開結果（2026-10-28）:** Phase 06は06-01〜04のSUMMARYあり、06-05/06は未完了。W02デバッグのF1修正と通常操作確認は完了済みだが、現行ソースはv1.10.1、実EXE/台帳はv1.10.0・世代2のため06-03のresume_contractで再検証・新世代buildが必要。先行するPhase 04再検証のnative単一全件は1810 passed / 1 failed / 1 warning / 144.87秒で最初の失敗に停止した。`tests/test_startup_wake.py:216` の `test_native_tcl_getmessage_stall_recovers_with_product_wake[True]` が `foreground_unchanged=False`。原因は未確定で、製品の前景変更と断定しない。113入力の前後hash一致。Ruff全体check・F1関連format確認・AST・対象diff確認は成功。最初のsandbox実行のTcl資源到達エラーも別attemptとして保持。再走・製品修正・commit・EXE再生成は未実施。停止報告は `phases/04-startup-control/04-REVERIFY-GATES-20261028.md`、native初回証拠は同dirの `04-reverify-20261028/native/`。Phase 04はstale、Nyquistはdraft/noncompliant、Phase 06完了・出荷停止を維持する。

**今回のデバッグ完了（2026-10-24）:** Phase06計画は6計画・6wave、独立checker blocker/warning 0・要件6/6・決定16/16。コミット前のnative 2失敗は、通知テストの不要なDnD初期化失敗による残留Tk rootと後続画像のinterpreter不一致という連鎖を故障注入で再現した。当該通知再構築テストだけを通常Tkへ隔離し、実Appの通知検証を維持。修正後native単一全件は1797 passed / 1 warning / 269.43秒 / exit 0、Ruff check/format・ASTも合格し、今回のテスト保留を解除した。証拠は`debug/resolved/config-notice-tk-lifecycle.md`と`debug/config-notice-tk-lifecycle-evidence/RESULTS.md`。最終専用basetempは`C:/Users/shdwf/AppData/Local/Temp/pf_config_notice_full_20261024_1`。元の失敗ログ2件とbasetempは保持。製品コード・版番号は変更なし。外部tkdndの間欠読込失敗の発生条件とDEP-05等の既存原因は未解除。成功結果は既存dirtyの入力を含む作業ツリー上の検証であり、それらの別作業差分を今回commitへ混入させない。

**前回の再開点（履歴）:** `$gsd-execute-phase 06`。Phase 04のstaleとNyquist未完了による停止は解除済み。06-03のresume_contractで現行v1.10.1と旧EXE/台帳v1.10.0・世代2の差を照合し、06-04の2回build・保護・接続を新世代で再実施して06-05へ戻る。旧EXE観測を新hashへ結び替えず原本を保持する。初回foreground変化の原因は未確定として残す。Phase 05のH01〜H14/意味評価2件の既存完了を維持し、DEP-05・owner_missing・通知前景不一致・Tcl警告・未分類edge等の未解除条件を今回のW02修正と混同しない。

`DEP-05-REGRESSION` は未充足のまま。元のnormal-entry-scriptのcommunicate期限超過は未再現・原因未確定で、Tcl警告との因果も未証明。レビュー時の1 failed / 1634 passedは履歴として保持する。診断強化は `9384268` で独立commit済み、実装前の単一全件は1637 passed / 1 warning / 263.66秒 / exit 0で対象hash一致を確認した。2026-10-23の利用者判断による条件付き実行の下、05-01の実装後単一全件は1660 passed / 1 warning / 234.19秒 / exit 0。上記05-01時点の実装位置は履歴。現行は05-01〜04・Nyquist・人手受入まで完了。今回の成功を原因修復や依存解除とは扱わない。後続の単一全件ゲートで同種失敗が再発したら実装・後続実行・コミットを停止し、最初の失敗出力と専用basetempの診断を保持して `$gsd-debug continue dep-05-regression` で再開する。証拠正本は `debug/dep-05-regression.md`、`05-VALIDATION.md`、`05-01-SUMMARY.md`。

Progress: [███████░░░] 67%（正式完了はPhase 4/5の2/3フェーズ、計画16/18にSUMMARYあり。Phase 06は6/8計画にSUMMARYあり、06-05/06未完了。必須108行中6pass/102not-run、W11対象外2not-run。必須実機受入と出荷停止を維持する。）

## v1.10.0 Phase Map（構成承認済み）

| Phase | Name | Requirements | 状態 |
|-------|------|--------------|------|
| 4 | 起動制御と既存画面への復帰 | V110-START-01〜03, V110-FOCUS-01/02 | Complete（6/6、現行入力のNyquist compliant・独立検証21/21 passed）。人手WはPhase 6へ移管 |
| 5 | 設定読込・保存失敗の通知 | V110-CFG-01〜04 | Complete（4/4、検証23/23 passed、人手16 pass）。回帰原因未解決・再発時停止を維持 |
| 6 | サンプル配布とリリース検証 | V110-DIST-01〜03, V110-QA-01〜03 | W05b接続実証で停止（4/6計画の旧SUMMARYを保持、現行入力・依存照合済み。自動復帰未実証、実機受入・出荷停止） |

Phase 4は自動受入/A1〜A5と証拠照合を行い、未実施人手W項目は承認によりPhase 6へ移管。Phase 5は機能テストと必要な実機確認を行う。Phase 6 は PyInstaller の実ビルド・再ビルドと実 EXE の UAT を含む最終検証。各フェーズ完了時は `/gsd-validate-phase` を実行する。

## v1.9.0 Phase Map

| Phase | Name | Requirements | リスク/性質 |
|-------|------|--------------|------------|
| 1 | 保存・編集・設定の安全性是正（失敗時ロールバック担保） | V190-SAFE-01〜05, V190-CFG-01/02, V190-UNDO-01/02 | 既存機能レビュー課題 REV-01〜07 の是正。「記録後置」パターンを確立し UNDO-01/02 の安全網に構造的に流用する。P0/P1 かつ Phase 2 の前提（SAFE-03 の `off` 生成不可化） |
| 2 | OCR プロバイダ基盤整理 + OpenAI(ChatGPT) プロバイダ追加 | V190-CAT-01/02, V190-OAI-01〜13 | catalog 一元化（REV-08）が OpenAI 追加の requires-before。Phase 1 の SAFE-03 完了が前提。モデルラインナップ/一覧フィルタ方式は実装開始時に実キーで確認（研究 Gap） |
| 3 | 品質保証・リリースゲート | V190-QA-01〜03 | Tcl/Tk 環境修復の根本原因評価がリサーチ間で食い違い（STACK: 実機再現せず／PITFALLS: 早期対応推奨）。Phase 1/2 完了後の全テスト完走・human-verify を最終ゲートとする |

## Performance Metrics

**Velocity (v1.3.0 実績):**

- Total plans completed: 38
- Average duration: 約 22.5 分
- Total execution time: 約 45 分

**By Phase (v1.3.0):**

| Phase | Plans | Total | Avg/Plan |
|-------|-------|-------|----------|
| Phase 01 | 3 | - | 約 22.5 分 |
| Phase 02 | 3 | - | - |
| Phase 03 | 2 | - | - |
| 06 | 4 | - | - |
| 07 | 1 | - | - |
| 01 | 7 | - | - |
| 02 | 4 | - | - |
| 03 | 4 | - | - |
| 04 | 6 | - | - |
| 05 | 4 | - | - |

*v1.4.0 フェーズ完了後に追記*
| Phase 04-provider-abstraction P01 | 3min | 2 tasks | 2 files |
| Phase 04-provider-abstraction P02 | 8min | 2 tasks | 4 files |
| Phase 04-provider-abstraction P03 | 6min | 2 tasks | 3 files |
| Phase 04-provider-abstraction P04 (gap) | 10min | 3 tasks | 4 files |
| Phase 05-claude-provider-ui P01 | 25 | 3 tasks | 2 files |
| Phase 05-claude-provider-ui P02 | 10min | 3 tasks | 3 files |
| Phase 05-claude-provider-ui P03 | 30min | 3 tasks | 3 files |
| Phase 05-claude-provider-ui P04 | 30min | 3 tasks | 3 files |
| Phase 06-gemini-provider P01 | 6min | 3 tasks | 4 files |
| Phase 06-gemini-provider P02 | 20min | 3 tasks | 3 files |
| Phase 06-gemini-provider P03 | 12min | 3 tasks | 9 files |
| Phase 06-gemini-provider P04 (gap) | 6min | 3 tasks | 5 files |
| Phase 01-ui-ocr P01 | 約25分 | 2 tasks | 3 files |
| Phase 01-ui-ocr P02 | 約10分 | 2 tasks | 4 files |
| Phase 02 P01 | 4min | 2 tasks | 3 files |
| Phase 02 P02 | 約12分 | 2 tasks | 4 files |
| Phase 04 P01 | 5min | 2 tasks | 2 files |
| Phase 04 P02 | 4min | 2 tasks | 2 files |
| Phase 01-api-llm P01 | 5min | 3 tasks | 3 files |
| Phase 01-api-llm P02 | 15min | 3 tasks | 4 files |
| Phase 01-api-llm P03 | 10min | 2 tasks | 3 files |
| Phase 01-api-llm P04 | 15min | 2 tasks | 3 files |
| Phase 02 P02 | 25min | 2 tasks | 9 files |
| Phase 02 P03 | 35min | 2 tasks | 6 files |
| Phase 02 P04 | 約55分 | 3 tasks | 7 files |
| Phase 03-v1-5-0 P01 | 6min | 2 tasks | 4 files |
| Phase 03-v1-5-0 P02 | 7min | 3 tasks | 4 files |
| Phase 03-v1-5-0 P03 | 7min | 3 tasks | 5 files |
| Phase 03-v1-5-0 P04 | 18min | 2 tasks | 6 files |
| Phase 04 P01 | 3min | 3 tasks | 2 files |
| Phase 04 P02 | 12min | 3 tasks | 6 files |
| Phase 04 P03 | 20min | 3 tasks | 5 files |
| Phase 04 P04 | 9min | 3 tasks | 5 files |
| Phase 01 P01 | 6min | 2 tasks | 1 files |
| Phase 01-foundation-split P03 | 5min | 2 tasks | 3 files |
| Phase 01-foundation-split P04 | 約16分 | 2 tasks | 6 files |
| Phase 02-ai P01 | 10min | 3 tasks | 4 files |
| Phase 02-ai P02 | 約20min | 2 tasks | 4 files |
| Phase 02-ai P03 | 約15min | 2 tasks | 4 files |
| Phase 02-ai P05 | 約20min | 3 tasks | 4 files |
| Phase 02-ai P06 | 約15分 | 2 tasks | 1 files |
| Phase 03-ocr-e2e P01 | 32min | 2 tasks | 4 files |
| Phase 03-ocr-e2e P02 | 約16分 | 2 tasks | 1 files |
**Per-Plan Metrics:**

| Plan | Duration | Tasks | Files |
|------|----------|-------|-------|
| Phase 04 P01 | 8min | 2 tasks | 2 files |
| Phase 04-ocr P02 | 27min | 3 tasks | 3 files |
| Phase 04 P03 | 15min | 3 tasks | 6 files |
| Phase 05 P01 | 20min | 3 tasks | 5 files |
| Phase 05 P03 | 15min | 2 tasks | 2 files |
| Phase 05 P04 | 15min | 3 tasks | 3 files |
| Phase 05 P02 | 20min | 2 tasks | 5 files |
| Phase 06-ux-ui P01 | 20min | 3 tasks | 8 files |
| Phase 06-ux-ui P02 | 17min | 3 tasks | 5 files |
| Phase 06 P03 | 20min | 3 tasks | 5 files |
| Phase 01 P01 | 71min | 3 tasks | 2 files |
| Phase 01 P02 | 約35min | 3 tasks | 9 files |
| Phase 01 P03 | 約20min | 3 tasks | 2 files |
| Phase 01 P04 | 約20min | 3 tasks | 4 files |
| Phase 01 P05 | 約20min | 3 tasks | 2 files |
| Phase 01 P06 | 約45min | 3 tasks | 3 files |
| Phase 01 P07 | 約70分 | 3 tasks | 4 files |
| Phase 02 P01 | 38min | 3 tasks | 9 files |
| Phase 02 P02 | 16min | 3 tasks | 5 files |
| Phase 02 P03 | 19min | 3 tasks | 7 files |
| Phase 02 P04 | 68min | 5 tasks | 11 files |
| Phase 03 P01 | 約20分 | 3 tasks | 3 files |
| Phase 03 P02 | 約20分 | 3 tasks | 2 files |
| Phase 03-qa-release-gate P03 | 約35分 | 5 tasks | 1 files |
| Phase 03 P04 | 約5分 | 2 tasks | 3 files |
| Phase 04 P06 | 未計測 | 2 tasks | 6 files |
| Phase 05 P01 | 54min | 2 tasks | 5 files |
| Phase 05 P02 | 27min | 2 tasks | 7 files |
| Phase 06 P01 | 1h | 2 tasks | 6 files |
| Phase 06 P02 | 1.5h | 2 tasks | 7 files |
| Phase 06 P03 | 約3時間 | 2 tasks | 4 files |
| Phase 06 P04 | 約5時間 | 2 tasks | 7 files |

## Accumulated Context

### Decisions

Decisions are logged in PROJECT.md Key Decisions table.

**v1.9.0 ロードマップ確定（2026-08-10）:**

- V190-R-01: 全 27 要件を 3 フェーズへ割当（coarse 粒度・100% 被覆・孤立要件なし）。フェーズ採番はマイルストーンごとに Phase 1 起点へリセット（プロジェクト方針）。
- V190-R-02: SAFE-01〜05・CFG-01/02・UNDO-01/02（計9要件・既存機能レビュー REV-01〜07）を **Phase 1** に統合。マイルストーン共通の受け入れ条件「失敗時は操作前の状態へ戻る」を体現する単一テーマで結束し、CFG は Phase 1 と並行実施可能・UNDO は Phase 1 の「記録後置」パターンを安全網として流用するというリサーチの依存構造を、個別フェーズに分割せず1フェーズ内の複数プランへ反映する。
- V190-R-03: CAT-01/02（catalog 一元化・REV-08）を単独フェーズ化せず **Phase 2** 内の先行プランとして OAI-01〜13 と同居させた。CAT は OpenAI 追加の requires-before だが単独では観測可能なユーザー挙動に乏しい内部構造要件のため、隣接する OpenAI 追加フェーズへ統合する方が自然（coarse 粒度の圧縮方針にも合致）。
- V190-R-04: QA-01〜03 を **Phase 3** の最終リリースゲートとして独立配置。Phase 1/2 の全コード変更が完了した後でなければ全テスト完走ゲート・human-verify の実施根拠が固まらないため。
- V190-R-05: Phase 2 は Phase 1 の V190-SAFE-03（`off` のプロバイダ生成不可化）完了を前提とする（リサーチ指摘: SAFE-03 未了のまま OpenAI を追加すると `off` 誤爆パターンが再現する構造）。

**v1.8.0 ロードマップ確定（2026-07-13）:**

- V180-R-01: 全 26 要件を 6 フェーズへ割当（coarse 粒度・100% 被覆・孤立要件なし）。フェーズ採番はマイルストーンごとに Phase 1 起点へリセット（プロジェクト方針）。26要件・4本柱構成のため coarse 既定の 2-4 より多い 6 フェーズとしたが、各フェーズは REFAC-01/02→TMPL/FALL、REFAC-03→BATCH の明示依存関係と BATCH 単独隔離方針を反映した必然的な境界であり、単一要件フェーズは作らない（REFAC-03 は QA-01 と同居させ Phase 3 を構成）。
- V180-R-02: REFAC-01（ocr_providers.py 分割）・REFAC-02（llm_config.py 分割）・ROBUST-02（`_SENSITIVE_KEYS` 中央レジストリ化）を **Phase 1** に同梱。ROBUST-02 は分割対象と同じファイル面（プロバイダ→環境変数マッピング）のため同フェーズが自然。
- V180-R-03: TMPL-01〜05・FALL-01〜03（計8要件）を **Phase 2** に集約。研究サマリの推奨（テンプレート管理→フォールバックは同一 LLM 設定ダイアログ UI を共有するため隣接配置が効率的）を採用し、coarse 粒度で1フェーズへ統合。
- V180-R-04: REFAC-03（OCRRunEngine 抽出）を QA-01（E2E モックテスト）と同居させ **Phase 3** とし、BATCH 着手の直前に配置。単体では1要件フェーズになる REFAC-03 を QA-01（抽出直後の方がテスト容易性が高い）と組み合わせることで自然な境界にした。
- V180-R-05: BATCH-01〜05 を **Phase 4** として単独隔離（PROJECT.md 確定方針）。他の柱の作業を混在させない。
- V180-R-06: PERF-01〜03・ROBUST-01・ROBUST-03（計5要件）を **Phase 5** に集約。「堅牢性強化」という機能非依存の単一テーマで結束し、BATCH（最大機能）が固まった後に回帰リスクを検証しやすい位置に配置（研究サマリの推奨に追従）。
- V180-R-07: QA-02〜04（計3要件）を **Phase 6** の最終仕上げとして配置。OCRRunEngine/堅牢性強化が完了した後の方が UI 一貫性監査・通知UX 改善の検証がしやすい。

**v1.7.1 ロードマップ確定（2026-07-04）:**

- V171-R-01: 全 17 要件を 4 フェーズへ割当（coarse 粒度・100% 被覆・孤立要件なし）。フェーズ採番はマイルストーンごとに Phase 1 起点へリセット（プロジェクト方針）。
- V171-R-02: V171-TEST-02（APIキー機能のテスト）は検証対象と同居させ **Phase 1 に同梱**（KEY 系は LLMConfigDialog/OCRDialog/ocr.py のキー解決に閉じたまとまり）。
- V171-R-03: V171-OCR-04（L-1 producer-consumer 一本化）は `ocr.py`/`ocr_dialog.py` 横断の高リスク項目のため、**Phase 2 内の独立プランへ隔離**して他の OCR 磨き込みと分離実行する。
- V171-R-04: V171-TEST-01（v1.5.0 回帰テスト）は同じ page_ops 面を触る **Phase 3 に同梱**し、透かし画像対応（PAGE-01）の前提となるテキスト透かし回帰を先に固める。ショートカット読込の回帰テストを Phase 3 で整備してから Phase 4 の GUI 化（UIUX-01）へ進む順序とする。
- V171-R-05: L-1〜L-6 は v1.4.0 期レビュー由来で v1.6.0〜v1.7.0 に解消済み項目があるため、各フェーズの**計画時に現行コード照合で「活き残り」を確定**してから対象化する（成功基準にも明記）。
- V171-R-06: 「棚卸し→改善」型要件（PAGE-02/03・TEST-03）は棚卸し結果と対応項目を計画時に確定・記録し、成功基準の照合対象とする。

**v1.6.0 ロードマップ確定（2026-06-18）:**

- V16-R-01: 全 9 要件を 4 フェーズへ割当（coarse 粒度・100% 被覆・孤立要件なし）。
- V16-R-02: S3 ページネーション（V16-UI-03）は viewer/dnd/全ページインデックス整合の高リスクのため、S1/S2（UI 層中心）から切り離して **Phase 2 単独**に隔離。
- V16-R-03: プランA（H1/H2/H5/M1）は viewer 即時反映と OCR/エラー系の混在だが、いずれも「体感品質・堅牢性」という単一目的で結束するため **Phase 3 に集約**。
- V16-R-04: プランC（M3/M4）は OCRDialog/プロバイダ層中心で AI 出力品質という独立価値を持つため **Phase 4** とし、プランA 完了後（OCR 堅牢性の土台の上）に着手。

**v1.3.0 確定済み決定事項（引き継ぎ）:**

- D-01: Undo/Redo を対称デルタ方式で実装
- D-04: insert/merge は巻き戻し直前に削除ページ bytes をキャプチャして redo 用デルタに格納
- D-05: _restore_state の pdf_bytes 分岐を完全撤廃
- D-06: _undo_stack/_redo_stack の両方を deque(maxlen=MAX_UNDO) 化

（v1.4.0〜v1.8.0 の確定済み決定事項は本ファイル履歴に蓄積済み。詳細は git 履歴または各マイルストーンアーカイブを参照）

- [Phase ?]: 後方互換 import 安全網の先行拡張: TestOcrProvidersImports は全17シンボル（private ヘルパー含む）を個別+一括の両方で package-level import 検証。既存 TestDialogsImports の記法をそのまま複製し新規パターンを持ち込まない（Wave 2/3 分割前の回帰検知装置確立・D-11）
- [Phase ?]: registry.primary_env_var() は未登録プロバイダで KeyError ではなく空文字を返す実装だったため ocr_dialog.py 側で try/except を追加せず直接呼び出しに置換
- [Phase ?]: sections.py/model_fetch.py の env var 参照を registry.env_vars_for() の単一ループへ一般化（D-09 #4/#5 完了・全参照面統合達成）
- [Phase ?]: monkeypatch 対象名前空間の断絶（Plan 02 の _detect_tesseract と同型）を _apply の遅延 import 化 + __init__.py re-export で解消
- [Phase ?]: D-01/D-02/D-03/D-04: settings.py にテンプレート CRUD 純関数（save/get/list/delete/rename/exists）を実装。delete_template はアクティブテンプレート削除を ValueError で拒否、save/rename_template は空名・重複名を ValueError で拒否（02-01）
- [Phase ?]: V180-TMPL-05: resolve_ocr_prompt/resolve_summary_prompt（ocr.py）のシグネチャは無改造。テンプレート層は load_custom_prompt/load_summary_prompt の3段解決（外部ファイル>アクティブテンプレート>設定欄）でのみ挿入（02-01）
- [Phase ?]: D-10/D-12: ocr_fallback.py（新規・Tk/fitz非依存）は next_fallback_candidate/next_summary_candidate の次候補選択のみを担う。確認ダイアログ・実際のプロバイダ切替は02-04の責務として分離（02-01）
- [Phase ?]: D-05: _has_unsaved_template_changes は外部mdファイル連動モード時のみ比較を行い、非連動モードでは常に False（確認ダイアログを出さない）
- [Phase ?]: テンプレート「保存」は常に新規名として重複拒否する設計（上書き更新はリネームの責務として分離）
- [Phase ?]: _apply の prompt_templates 収集は getattr フォールバックで既存の _apply スタブ経路との後方互換を保持
- [Phase ?]: D-13/D-15: MergeOrderDialogのListbox+上下ボタンウィジェット構成のみをTopLevelから埋め込みセクションへ移植（callback経由の親子通信は不要）
- [Phase ?]: D-14: フォールバック候補一覧は_base_fallback_providers(6種)+プラグイン登録の全実行可能プロバイダ。既知プロバイダ一覧外は読み込み時/_apply収集時の両方でホワイトリスト検証により除外（T-02-07）
- [Phase 02-ai gap closure 02-05]: CR-02（02-REVIEW.md BLOCKER・テンプレートCRUDがCancelで取り消せない）を解消。LLMConfigDialog.__init__でprompt_templates（items・各テンプレートdict含む）をcopy.deepcopyで分離しapp.settingsとの参照共有を断ち、sections.pyの3 CRUDハンドラから即時_save_settingsを除去してApply経由の一括確定へ一本化。_on_template_deleteにaskyesno削除確認も追加（02-REVIEW Fix案1+2の両方採用）
- [Phase ?]: D-07 検証をフェイク捕捉+tmp_path実ファイル読み取りの二段構えにし、behavior_unverified_items[1] の実I/O検証要求を満たした（settings._get_base_dir のみ monkeypatch）
- [Phase ?]: 新設スタブはText/Comboboxのみに限定し、既存の_SetGetVarStub（02-05）・_ButtonStub（OCR-UI-02）をテンプレートUIハンドラテストでも再利用した（重複定義回避）
- [Phase 03-01]: queue.Queue/PipelineState は OCRRunEngine.start() 内で一度だけ生成し self.queue プロパティで公開。producer（OCRDialog._render_next_page）は self._engine.queue のみを参照する（落とし穴10・T-03-02 対応）
- [Phase 03-01]: self._pstate は Engine 抽出後も vestigial 属性として維持（_clear_text/_on_run が None へリセットする既存の観測可能な挙動・既存回帰テスト TestClearResetsFatalState との後方互換のため）。実際の共有状態は self._engine（OCRRunEngine._pstate）が所有
- [Phase 03-ocr-e2e]: [Phase 03-02] E2E producer スタブは cancel_flag を自前でチェックせず consume_one の再確認契約に委ねる設計 — consume_one が各アイテム処理開始時に is_fatal()/キャンセル判定を再確認するため、producer側での重複実装を避け既存契約への信頼を優先した
- [Phase 03-ocr-e2e]: [Phase 03-02] サーキットブレーカーテストは OCRRetryableError(retry_after=0.01) で実待機を極小化 — MAX_RETRIES=3・DEFAULT_CIRCUIT_BREAKER_THRESHOLD=3 の構造をそのまま利用しつつテスト実行時間を短縮するため
- [Phase ?]: count_pending(entries) を新設し STATUS_PENDING のみを実行対象=分母として算入。STATUS_ERROR を BatchState.total_files から除外し remaining() の完了時0収束を保証（レビュー懸念6反映）
- [Phase ?]: OCRDialog のコスト確認系メソッドは継承・cross-importせず同一シグネチャ・同一挙動でコピペ移植（ocr_dialog.py無変更・レビュー懸念5）
- [Phase ?]: バッチ中止でキャンセルされたファイルはSTATUS_PENDINGへ戻し、次回実行でcount_pending経由の再処理対象とする（完了/確定失敗とは区別）
- [Phase ?]: E2EテストのTk駆動はPython 3.14のtkinter制約（ワーカースレッドからのafter()にmainloop内実行を要求）に対応しmainloop()/quit()方式を採用
- [Phase ?]: _format_pages_text は entry(BatchFileEntry)を明示引数に取る形で実装（OCRDialogの同名メソッドは単一self参照だが複数ファイル管理のため必然的差分）
- [Phase ?]: メニューバーは app.py の __init__/_rebuild_ui 双方で _build_menubar() を呼ぶ設計（テーマ切替でroot.winfo_children()が全破棄されメニューが消失するのを防ぐ・Rule2追加）
- [Phase ?]: ui_builder.py の Treeview 用 style.configure/mapは # fmt: off/on + noqa E501 で単一物理行に保持（plan acceptanceのliteral grepパターン一致のため）
- [Phase ?]: 05-01: LruCache は新規モジュール pagefolio/thumb_cache.py に配置（pagination.py は窓計算専用の責務を保つ）
- [Phase ?]: 05-01: compute_visible_range/prioritized_render_order は pagination.py へ追加し新規座標系モジュールを作らない（落とし穴1回避策）
- [Phase ?]: 05-01: D&D シミュレーションは既存 _dnd_drop の実装どおり移動後に selected_pages を clear する挙動を踏襲
- [Phase ?]: D-14② の回帰テストは delete+undo+redo+undo（計画書許可の代替案）を採用。insert 版は file_ops.py の insert_redo restore に既存のページ重複バグを発見したため対象外とし deferred-items.md へ記録（05-03）
- [Phase ?]: V180-ROBUST-03: WR-02はキャプチャ時の登録拒否ではなく発火側フォーカスガード(should_suppress_for_focused_input)で解消。Ctrl/Alt組合せは常に非抑止、修飾なし単キー/Shiftのみは入力系ウィジェットフォーカス中のみ抑止（D-09/D-10）
- [Phase ?]: 05-02: THUMB_CACHE_MAX=300はPAGE_SIZE_MAXの3倍を採用しユーザー設定UIは追加しない（D-05/D-06）
- [Phase ?]: 05-02: _build_thumbnails はprioritized_render_orderの返り値を可視件数でスライスし、可視分はafter(0)連鎖・残りはafter_idle連鎖の2チェーンに分割する実装を採用（新規座標系を作らずpagination純関数のみで完結）
- [Phase ?]: 06-01: トースト対象は保存3操作+印刷のみ（D-01/D-02）。約80箇所のmessageboxは網羅置換しない
- [Phase ?]: 06-01: 印刷の一時ファイル生成失敗とOS印刷コマンド失敗は同一カテゴリprintだが異なるLANGキー（err_print_msg/err_print_no_handler）で文言区別（レビューR1）
- [Phase ?]: 06-01: getattr(self,'_toast',None)→messageboxフォールバックをUIBuilderMixin._show_error_or_toastへ共通化（レビューR2）
- [Phase ?]: 06-02: about.pyのdelta値は実測(font_size既定12)に基づき4を採用。RESEARCH.mdのbase=10前提は誤りだったため実装時に実測で再確定
- [Phase ?]: 06-02: スクロール是正はplugin.py(ホイール未対応)とocr_dialog.py(高さクランプ欠如)の2箇所のみに限定。ui_builder.py等の静的bind方式は受容差分として監査記録に根拠付きで残す(D-11)
- [Phase ?]: 06-03: insert_redo は delete_redo 対称パターン（昇順を降順で delete_page）へ修正。修正範囲は _restore_state の insert_redo ブロックのみに限定（D-17）
- [Phase ?]: 06-03: 開発履歴.md の v1.6.1 日付誤記（2026-06-22→2026-06-23）を検出・修正。V16-D-04 が懸念した一時v1.7.0バンプの痕跡は既に解消済みと確認（D-14）
- [Phase ?]: 01-01: D-01/D-02/D-03を実装。_save_asは無条件でPDF_ENCRYPT_KEEP付与、_overwrite_current_fileはsetdefaultで既定化（明示指定は破壊しない）、pdf_has_passwordはderive_pdf_has_password単一関数で保存kwargsから論理導出（実行時I/Oなし）
- [Phase ?]: 01-01: _save_compressedの別パス保存分岐（doc.save直接呼び出し）もencryption未指定で平文化する同型バグだったため、RESEARCH.mdの対応表に明示がなくても同時是正した（V190-SAFE-01の全経路化）
- [Phase ?]: [01-02] D-06: OCRDisabledError は pagefolio/ocr_providers/errors.py に配置（既存3例外と同じ RuntimeError 継承・同一ファイル集約の precedent に揃えた）
- [Phase ?]: [01-02] D-04/D-05: バッチOCR メニューの活性制御は _update_ocr_buttons_state 末尾からの呼び出しに相乗りさせ新規配線を増やさなかった
- [Phase ?]: [01-02] ocr_dialog.py の off 分岐は build_provider を経由せず provider を保持したまま中断する設計とし、旧実装の直接構築の穴（T-01-06）を解消した
- [Phase ?]: [01-03] D-15: sections.py:_on_template_change の save_prompt_file 即時呼び出し2箇所を削除し、外部プロンプトファイルへの書き込みを dialog.py:_apply の1経路へ一本化した（dialog.py は無改造）
- [Phase ?]: [01-03] D-18: _has_unsaved_template_changes から prompt_file_exists による早期False分岐のみを削除し、未選択時ロジックには触れない最小差分にした（Pitfall 5 回避）
- [Phase ?]: [01-03] テストの書き込み監視は撤去済みシンボルではなく pagefolio.settings.save_prompt_file を横断的にモニタするスタブへ統一した
- [Phase ?]: [01-04]: D-08〜D-10/D-14 の通りに _do_insert を実装。プラン原文の『total を直書き』ではなく、delete_page が巻き戻しループ途中で失敗する部分成功ケースにも対応できるよう removed（実際に削除できた件数）を差し引いた residual を Undo state の件数フィールドへ反映する版を採用（Rule 1: 既存ページ誤削除の潜在バグ防止）。典型的な失敗系テストでは removed=0 のため計画の想定挙動と結果は同一
- [Phase ?]: [01-04]: D-11 の通り _duplicate_page の _save_undo("duplicate") を try ブロック内・実処理成功後へ移動。D-13/D-14 の通り _undo/_redo の _restore_state 失敗時は _push_evicting でスタックへ戻し _dispose_state は呼ばない（Pitfall 4 回避・履歴喪失とBlob二重解放を同時に防止）
- [Phase ?]: [01-05]: duplicate/merge/merge_resizeの4手往復回帰テスト（3件）+ 境界・隣接・順序・精度エッジ（5件）をTestAllOpsUndoRedoRoundtripへ追加（V190-UNDO-02）。既存3手往復テストは無変更。全て一発でgreen（duplicate/mergeの逆デルタはinsertと異なりインデックス再計算方式のためinsert_redoと同型の非対称復元バグは発見されず）
- [Phase ?]: [01-05]: D-12棚卸しをgrep実測（page_ops.py 13/dnd.py 2/redact_ops.py 1=計16件）で確定。PLAN.md記載の「12件」は実測と不一致のため実測値を正として記録。先置きのまま残る10 opは次マイルストーン候補として明示、本フェーズではコード変更ゼロ
- [Phase ?]: [01-05]: 開発履歴.md/APP_VERSION更新はPhase 3（V190-QA-03リリースゲート）へ委譲。既存エントリはリリース単位の書式のためマイルストーン途中での追記は書式を崩す
- [Phase ?]: [01-06]: Task 0 checkpoint:decision は方式 A（mutation ループ内で実際に適用できたページ分の逆データを蓄積し部分失敗時は _pending_inverse として remaining_state へ引き継ぐ）を採用。7 op（delete/delete_redo/page_edit/insert_undo/insert_redo/merge_resize/merge_resize_undo）へ展開し、merge_undo は old_count スカラーのみのため非該当であることをピン留めした
- [Phase ?]: [01-07]: Task 0 checkpoint:decision は option-b（mutation順序反転による構造的解消）をユーザー選択済みとして実行。page_edit の delete_page→insert_pdf 順を insert_pdf→delete_page へ反転し、doc がページ内容を失っている瞬間を構造的に排除。option-a（Blob保持方式）は未実装
- [Phase ?]: [01-07]: option-b選択に伴い警告文言は「内容が失われた可能性」ではなく「二重化または欠落している可能性」とした（err_undo/redo_restore_failed_content_at_risk）。option-bの構造上、ロールバック失敗時も旧ページはpage_i+1に必ず残存し内容喪失は起こり得ないため
- [Phase ?]: [01-07]: APP_VERSION・開発履歴.md・READMEバッジは本プランで更新せず、Phase 3（V190-QA-03リリースゲート）へ委譲（01-05/01-06と同じ既定方針の継続）
- [Phase ?]: [01-07]: merge（base op）の削除ループがinsertと同型の未保護構造（一括捕捉＋保護なし削除ループ）を持つことを棚卸しで確認。D-12方針に従いコード変更せず次マイルストーン候補として記録
- [Phase ?]: 02-01: catalog.py新設+OpenAIProvider縦スライス。is_reasoning_modelはo-series OR gpt-5ファミリ(除chat-latest)のOR判定に再設計（実データでgpt-5.1がo系以外の推論モデル真ケースと判明・レビューHIGH02-01-2対応）。default_model=gpt-5.1
- [Phase ?]: 02-02: _resolved_host_text をモジュールレベル関数として実装（既存フローズンテストスタブとの両立を優先）
- [Phase ?]: 02-02: ミューテーション検証で env_var 埋め込みだけでは msg_key 誤フォールバックを検知できないと判明し、openai専用文言の直接アサーションへ強化
- [Phase ?]: 02-03: _EXCLUDED_MODEL_MARKERSから単独imageを除外し画像生成モデルはgpt-imageという限定的マーカーで除外（レビューMEDIUM 02-03-3）。order_models_for_displayはVERIFIED_VISION_MODELSを宣言順で先頭に据える（レビューHIGH 02-03-1）
- [Phase ?]: 02-03: D-08の観測同一性をtest_on_error_matches_zero_result_fallback_of_list_modelsで固定。_on_errorのフォールバック値とlist_models()の0件合流値が完全一致することを保証（レビューMEDIUM-11）
- [Phase ?]: 02-03: sections.pyのプロバイダ一覧2箇所をcatalog.provider_names()/fallback_candidate_names()へ置換しD-03の6参照面移行が完走（V190-CAT-01完了）
- [Phase ?]: 02-04: Task1着手時に作業ツリー先行実装済みだったEFFORT_VALUES_BY_MODEL/effort_values_for_model/_sanitize_header_valueを能力マトリクスと突き合わせ検証のうえ引き継いだ
- [Phase ?]: 02-04: organization/projectの許可文字は英数字限定ではなくHTTPヘッダ値として安全な印字可能ASCII(\x21-\x7E)・長さ1-128とし、不正時は_validate_openai_idが明示エラーでApplyを中断する（黙って空文字化しない）
- [Phase ?]: 02-04: reasoning effortはClaudeのeffort_frame/ocr_effort/_EFFORT_VALUESを流用せずOpenAI専用ウィジェットとopenai_reasoning_effortキーで実装（D-15）
- [Phase ?]: 02-04: フォールバック実機手順はHTTP401がRuntimeErrorになりfatalにならないと実コード照合で判明したため、到達不能URLによるConnectionError誘発へ変更（レビューHIGH02-04-2）
- [Phase ?]: 02-04: Task3B実機確認でOpenAIのAPIキーがOCR実行時に送信されない実バグを発見。ocr_dialog.pyの_apply_llm_settings/_on_runにopenai専用elifが無く汎用else（APIキー不要前提）へ落ちていたことが原因。claude/geminiと同型elifを追加し36e7cc2で修正・回帰テスト2件追加
- [Phase ?]: 03-01: _save_file/_save_as/_save_compressedを確認・パス選択層とpath引数を取る実保存層(_do_save_*)へ分離。retry_cbはfunctools.partialで確定パスを束縛し再試行時は確認・保存先ピッカーを再表示しない（V190-QA-02/D-09〜D-11）
- [Phase ?]: 03-01: Task1(tracer)のverify完全自動通過後、mode:yolo（02-01前例と同一）を根拠に対話モードのtracerゲートを人手待ちにせずTask2へ自動続行
- [Phase ?]: 03-01: REQUIREMENTS.mdのV190-QA-02文言をD-12訂正後表現へ更新。ROADMAP.mdは計画時点で既に訂正済みのため内容確認のみ（二重書き換え回避）
- [Phase ?]: [03-02]: Task1で両症状とも0/10で非再現だったため分岐A（D-05）を採用。tests/conftest.pyへの修復コード追加はゼロ
- [Phase ?]: [03-02]: D-03の2仮説（assertion rewriting/二分探索）は再現しなかったため未検証のまま次マイルストーンへ保存。検証していないものを検証済みと書かない
- [Phase ?]: [03-02]: リリースゲートは単一プロセス完走を採用（10回連続グリーンの統計的根拠により分割実行は不要と判断）
- [Phase ?]: 遡及UAT候補14項目を現行コード照合で活き残り13項目/未実施2項目(③max_tokens・429リトライ実API検証、⑤-Claude実API出力品質)に確定し、実機目視で13項目全てpass記録（03-03・V190-QA-03充足）
- [Phase ?]: [03-04]: 開発履歴.mdのv1.9.0エントリはユーザー指示によりPhase 1〜3全体を対象として記述（03-04単体の作業内容ではない）。事実源はPhase 1/2のVERIFICATION.md・Phase 3の03-01/02/03-SUMMARY.md
- [Phase ?]: [03-04]: 開発履歴.mdの詳細節は新設せずv1.8.0/v1.8.1と同型の1段落形式を踏襲。テスト件数は本セッション実測の1398件のみを出典とした
- [Phase 04]: 起動backend未完成時は独立した通知専用Win32 backendで確認済みcheck_failedだけを案内する
- [Phase 04]: 通知同期・表示・解放が確認できなければnotification_unavailableとして両入口を非zero終了させる
- [Phase 05]: 読込失敗時は例外本文を通知・ログに出さず固定文言と例外型・errnoのみを使う
- [Phase 05]: 終了自動保存は読込失敗中にメモリ値の収集より前で止める
- [Phase 05]: 05-02は既存差分と承認済み証拠を照合し、通知残時間と世代管理を実装。1694 passedで両タスク完了、未解決起動問題と手動UATの出荷停止は維持
- [Phase 06]: 06-01: 管理済み再ビルドは同梱reportのrun_idから外部run reportを引き、manifest/hash/dirsの三者一致を要求。成功reportは書込成功後にのみ反映
- [Phase 06]: [06-02] ガイドの詳細リンクは同梱する docs/CONFIGURATION.md のみとし、同梱されない docs/PLUGINS.md はテキスト案内にする。plugins は自動移行せず旧フォルダー保持で既存導入手順へ案内する
- [Phase 06]: [06-02] Ruff等の版表記の同期は、qv7 の requirements.txt 変更が commit されるまで見送り（docs が commit 済み pin と矛盾するのを避ける）
- [Phase 06]: 06-03: audit入力schemaは06-UAT-PREPARATION.mdを正本とし、RELEASE-GATE.mdはrelease-gate付きjsonブロックを機械可読部とする
- [Phase 06]: 06-03: fake OCRは描画hashを事前確定できないため既定は最初の1画像をp1へ束縛(対象ページ数超過は拒否)、事前登録hashで厳格モード
- [Phase 06]: 06-04: 接続実証のw05b-modalは準備監査(peer後の前景)が不成立のまま status=recorded-audit-failing で保持し、成立済みにしない。06-05-02で許可API戻りと実foregroundを別記して扱う

### Pending Todos

- なし。v1.9.0 はクローズ済み（3フェーズ / 15プラン / 27要件すべて Complete）。次は `/gsd-new-milestone` で次マイルストーンの questioning → research → requirements → roadmap を実行する。

### Blockers/Concerns

- [Phase 04 / 検証鮮度] 現行コード5ファイルの変更により04-VERIFICATION.mdはstale。Phase 05のpassedで代替せず、後続で `$gsd-execute-phase 04` により再検証する。
- [全体監査CLI] audit-openは旧v1.6.0の03-VERIFICATION-REALAPI.mdのstatus draftで拒否された。全体監査成功とは扱わない。今回のPhase 05は固有のverification.statusとphase uat-passed --require-verificationで合格を確認した。

- [2026-10-22 quick 261022-qv7・未完了] 仮想環境をPython 3.15.1へ修復し依存更新。監査0件、依存整合性とPythonコード検査は合格。全1629テストは1620成功・9失敗、段階的な再検証で8件成功・起動引継ぎテスト1件残存。既存計画Markdownの整形指摘59ファイルも未解消。詳細は `quick/261022-qv7-security-dependency-update/261022-qv7-SUMMARY.md`。コミットと完了登録は保留。

v1.9.0 クローズ時点で次マイルストーンへ引き継ぐ未解決項目（いずれも非ブロッキング）:

- [v1.6.0 Phase 3 継続 → v1.9.0 Phase 3 で維持]: V16-QUAL-03（max_tokens/429 実機検証）は実 API 課金・レート制限誘発が必要なため「未実施（理由付き）」で維持。あわせて ⑤-Claude（Claude 実 API 出力品質・`ANTHROPIC_API_KEY` 未設定）も同様に未実施 → **次マイルストーンで実 API キーが用意でき次第消化**。消化条件は `milestones/v1.9.0-phases/03-qa-release-gate/03-UAT-RESULTS.md`「## 未実施（理由付き・D-14）」に記録済み
- [v1.9.0 コードレビュー由来・技術的負債 10 件]: Phase 1 の WR-01〜WR-06・AR-03、Phase 2 の WR-01/02・IN-01（Warning 4 / Info 6）。`page_ops.py` 側の WR-03〜WR-06 は `file_ops.py` 側で 01-07 が解消済みのパターンの水平展開であり一括で閉じやすい → **v1.10.0 候補（PROJECT.md「Next Milestone Goals」参照）**
- [v1.9.0 Phase 3 検証で Info 記録]: リポジトリルートの追跡外一時ディレクトリ `UsersshdwfAppDataLocalTemppfb/`（過去セッションの pytest basetemp 誤設定による残骸・161 ファイル）が `ruff check .`（無限定）を 31 件のエラーで汚染し、CLAUDE.md チェックリスト文言どおりの実行が失敗する。`pagefolio`/`tests` 限定なら常にクリーン → **`.gitignore` 追加または削除が望ましい**
- [v1.9.0 Phase 3・未検証のまま保存]: D-03 の2仮説（pytest assertion rewriting 後のメモリレイアウト／`tests/test_pdf_ops.py` の二分探索）は症状が再現しなかったため検証していない。再発時の調査入口として `milestones/v1.9.0-phases/03-qa-release-gate/03-TEST-ENV-INVESTIGATION.md`「## 検証しなかった仮説と理由」に保存済み

過去の懸念は全て解決済み:

  - ~~[v1.7.1 Phase 4 UAT] 人手確認7件はユーザー判断で一旦pass（実機目視未検証）~~ → v1.9.0 Phase 3（V190-QA-03）で ⑥〜⑫ として現行コード照合のうえ実機目視により正式消化。v1.4.0/v1.6.0 由来分と合わせ実施13項目すべて pass
  - ~~[06-03 defer・レビューR6] duplicate/merge/merge_resize 等の他ページ構造変更 op に対する do→undo→redo→undo 4手往復回帰テストの水平展開~~ → v1.9.0 Phase 1（01-05・V190-UNDO-02）で完了。境界・隣接・順序・精度の5エッジテストも追加
  - ~~[v1.8.0 Phase 6 由来] IN-01 保存トースト再試行時の上書き確認ダイアログ再表示~~ → v1.9.0 Phase 3（03-01・V190-QA-02）で解消。確認/パス選択層と実保存層 `_do_save_*` の分離＋`bound_doc` による doc 同一性ガード

  - ~~[v1.8.0 リリース作業で発見] フルスイート連続実行で毎回異なる2件が `_tkinter.TclError`（Tk インタプリタ生成失敗）で ERROR になる~~ → v1.9.0 Phase 3（V190-QA-01）で現行 HEAD に対し10回連続実行し 0/10 で非再現を確認。`TCL_LIBRARY`/`TK_LIBRARY` のハードコードは入れずコード変更ゼロでクローズ（`03-TEST-ENV-INVESTIGATION.md` 症状①）
  - ~~[01-07 で特定] フルスイート単一プロセス実行が `test_cancel_finite_time_no_deadlock` 実行中に `Windows fatal exception: 0x80000003`（STATUS_BREAKPOINT）でプロセスごとクラッシュ（約10回中7回）~~ → v1.9.0 Phase 3（V190-QA-01）で同じ10回連続実行にてクラッシュ 0 回。リサーチセッションの7回と合算し累計17回連続グリーン。当面の運用だった分割実行は不要になり、リリースゲートは単一プロセス `pytest -q` 完走に確定（`CLAUDE.md`「## リリースゲート」節・`03-TEST-ENV-INVESTIGATION.md` 症状②）

  - ~~fitz のスレッドセーフ制約~~ → Phase 04 でスレッド境界を明確化（ワーカーには bytes のみ渡す）
  - ~~Gemini Free Tier 10 RPM~~ → Phase 06 で並列度 1 を既定化
  - ~~Claude temperature/effort の実 API 確認~~ → Phase 05 で完了
  - ~~S3 ページネーションのインデックス整合~~ → v1.6.0 Phase 02 で `pagination.py` 純ロジック層に集約して解決
  - ~~v1.7.1 キー解決優先順の反転~~ → Phase 1 で完了（入力値→環境変数）
  - ~~v1.7.1 OCR-04 producer-consumer 一本化~~ → Phase 2 で `ocr_pipeline.py` へ一本化完了
  - ~~v1.7.1 L-1〜L-6 現行照合~~ → 各フェーズ計画時に照合済み、活き残りは全解消
  - ~~v1.7.1 PAGE-02/03・TEST-03 棚卸し→改善~~ → Phase 3/4 で棚卸し・解消完了
  - ~~[05-03 発見] pagefolio/file_ops.py の insert→undo→redo→undo（2回目の undo）でページが重複するバグ~~ → v1.8.0 Phase 6（06-03）で解消。`_restore_state` の `insert_redo` ブロックを `delete_redo` 対称パターン（降順 `delete_page`）へ修正し、4手往復回帰テストで担保（D-17）
  - ~~v1.7.1 Phase 4 follow-up: ShortcutsDialog WR-01（表示残留）/WR-02（キー衝突）~~ → v1.8.0 Phase 5（V180-ROBUST-03）で解消
  - ~~v1.8.0 Phase 6 コードレビュー WR-01/02/03（OCRダイアログ高さクランプ・プラグインダイアログスクロール再発・トースト retry_cb 取りこぼし）~~ → フェーズ検証前に `--fix` で即時修正・回帰テスト追加

### Quick Tasks Completed

| # | Description | Date | Commit | Directory |
|---|-------------|------|--------|-----------|
| 261115-gna | Phase06区分A Python recorder（W01/W02/W03/W04/W05a/W05b）にformal_provenance照合・restored_final_dir・新有効行選択・CRLF対応・--dry-runを追加、W12cにelevated出力。.venv再作成後に単一全件2488 passed、Phase04/05再検証passed。W05cは除外（別quick） | 2026-11-15 | 0832241, 0f98e58, 6c10a0e | [261115-gna-phase06-a-python-recorder-provenance](./quick/261115-gna-phase06-a-python-recorder-provenance/) |
| 261022-1ns | Phase 4の未実施人手受入をPhase 6へ移管し、04-05-02の証拠照合から再開可能にする | 2026-10-22 | 本行を含むコミット | [261022-1ns-phase-4-phase-6](./quick/261022-1ns-phase-4-phase-6/) |
| 260607-ccz | OCR 抽出画面に「⚙ LLM 設定…」ボタンを追加し既存 LLMConfigDialog でプロバイダ・モデルを変更可能化（ライブ更新・05-05 UAT 発見の不具合修正） | 2026-06-07 | f210f76 | [260607-ccz-ocr-llm-llmconfigdialog](./quick/260607-ccz-ocr-llm-llmconfigdialog/) |
| 260609-aaa | v1.4.0 ビルド（PyInstaller）・git push・GitHub Release 作成（PageFolio-v1.4.0-win64.zip） | 2026-06-09 | 9888c4f | [260609-aaa-v140-build-release](./quick/260609-aaa-v140-build-release/) |
| 260610-aaa | v1.4.0 リリース内容コードレビュー・修正計画文書化（H-1〜H-4 / M-1〜M-11 / L-1〜L-6） | 2026-06-10 | - | [260610-aaa-v140-review-fixplan](./quick/260610-aaa-v140-review-fixplan/) |
| 260610-qqq | v1.4.1 ホットフィックス（H-1〜H-5）: OCR max_tokens クランプ・Tesseract プロバイダ置換防止・並列度再クランプ・LLM 設定ダイアログ UI 修正 | 2026-06-10 | 1319c12 | [260610-qqq-review-md-260610-aaa-h-1-h-5-v1-4-1](./quick/260610-qqq-review-md-260610-aaa-h-1-h-5-v1-4-1/) |
| 260610-rkp | v1.4.2 安定化（M-1〜M-11）: スレッド/ライフサイクル安定・プロバイダ API 堅牢化・UI/i18n/コスト一貫性 | 2026-06-10 | 7d68f97 | [260610-rkp-v1-4-2-review-md-m-1-m-11](./quick/260610-rkp-v1-4-2-review-md-m-1-m-11/) |
| 260610-fast | CLAUDE.md を v1.4.2 時点の構成に最新化（dialogs/ パッケージ・OCR モジュール群反映、L-6 一部対応） | 2026-06-10 | bc4323d | — |
| 260611-omi | ブランチ claude/sleepy-fermi-y2z355 を main へ fast-forward マージし v1.4.3 を確定（OCR クリア後再実行バグ H-6・Gemini gemma 400 エラー H-7・埋め込みテキスト無視オプション・429/5xx メッセージ分離・モデル名表示）。PyInstaller リビルド・ドキュメント更新 | 2026-06-11 | abfe97c | [260611-omi-claude-sleepy-fermi-y2z355-v1-4-3](./quick/260611-omi-claude-sleepy-fermi-y2z355-v1-4-3/) |
| 260612-shc | ブランチ claude/sharp-carson-zqfduf を main へ fast-forward マージし v1.4.4 を確定（ページ→画像変換・縮小保存の上書き修正・OCR リラン/続きから再実行/サーキットブレーカー・OCR ヘッダー UI 改善・README Gemma 実績更新）。PyInstaller リビルド・ドキュメント更新・push・GitHub Release | 2026-06-12 | f9ec869 | [260612-shc-sharp-carson-zqfduf-v1-4-4](./quick/260612-shc-sharp-carson-zqfduf-v1-4-4/) |
| 260622-grm | OCR テキスト抽出画面・LLM 設定ダイアログのタイムアウト上限を 600 秒 → 900 秒へ拡大（Spinbox 上限・クランプ計 4 箇所）。APP_VERSION を v1.6.1 へ更新・README/開発履歴.md 同期 | 2026-06-22 | 2bff34b | [260622-grm-great-maxwell-k67sbc-v1-6-1](./quick/260622-grm-great-maxwell-k67sbc-v1-6-1/) |
| 260623-pwp | PDF パスワード対応（付与/解除・AES-256・暗号化PDFの認証オープン）と印刷機能（Ctrl+P・既定PDFハンドラ送信）を v1.6.1 に追加。新規 `password.py`/`print_ops.py`・テスト 16 件追加（計 611 件） | 2026-06-23 | — | [260623-pwp-great-maxwell-k67sbc-password-print](./quick/260623-pwp-great-maxwell-k67sbc-password-print/) |
| 260623-rel | ブランチ claude/great-maxwell-k67sbc を main へマージし v1.6.1 をリリース。pytest 613 件グリーン・ruff クリーン検証、PyInstaller リビルド（`dist/PageFolio` 更新）、PR #25 マージ、注釈付きタグ `v1.6.1` 付与、GitHub Release を Latest 公開（PageFolio-v1.6.1-win64.zip + .sha256 添付） | 2026-06-23 | fd20608 | [260623-rel-v161-merge-release](./quick/260623-rel-v161-merge-release/) |
| 260703-svm | v1.6.5（サマリ生成の安定化・進捗UX・エラーハンドリング統一・黒塗り/モザイク）+ v1.7.0（undo デルタの UndoBlobStore ディスク退避・undo no-op 3操作/透かし rotate=45 バグ修正・120ページストレステスト自動化）を実装。pytest 707 件グリーン | 2026-07-03 | 8949f65 / 3146706 | [260703-v165-v170-stabilization-memopt](./quick/260703-v165-v170-stabilization-memopt/) |
| 260630-rel | ブランチ feature/add-ollama-runpod（Ollama・RunPod プロバイダ追加・設定画面リプレース）を main へマージし v1.6.2 をリリース。ruff クリーン・pytest 619 件グリーン検証、PR #26 マージ、注釈付きタグ `v1.6.2-1` 付与（immutable release のタグ名再利用ブロック回避で `-1` サフィックス）、GitHub Release を Latest 公開（`PageFolio-v1.6.2-win64.zip` + `.sha256` 添付）。v1.6.1/v1.6.2 を MILESTONES.md へ遡及記録 | 2026-06-30 | ae16c22 | — |
| 260709-rel | ブランチ claude/prompt-markdown-formatting-1loozg を main へマージし v1.7.4 をリリース。pytest 880 件グリーン・ruff クリーン検証（Windows 実機）、PR #32 マージ、PyInstaller リビルド（`dist/PageFolio` 更新・起動確認済み）、注釈付きタグ `v1.7.4` 付与、GitHub Release を Latest 公開（PageFolio-v1.7.4-win64.zip + .sha256 添付） | 2026-07-09 | 0c92af4 | [260709-rel-v174-merge-release](./quick/260709-rel-v174-merge-release/) |
| 260709-oyg | README.md・CLAUDE.md・開発履歴.md を v1.7.4 の実コード状態へ同期。CLAUDE.md のモジュール構成・OCR モジュール群表・既知の制限に外部プロンプトファイル読込/非同期モデル取得/プロバイダ別タイムアウト/右ペインスクロールを反映、README.md の OCR プロバイダ列挙を6プロバイダへ更新。開発履歴.md は既に同期済みと確認（変更なし） | 2026-07-09 | 67bf570 | [260709-oyg-readme-md-claude-md-md-v1-7-4](./quick/260709-oyg-readme-md-claude-md-md-v1-7-4/) |
| 260722-gae | v1.8.1: Gemini 新世代モデル（gemini-3.6-flash / gemini-3.5-flash-lite）の OCR 400 エラー修正。`_build_generation_config` を世代ゲート化し temperature / thinkingConfig を gemini-2.x 以前のみに送信（`_model_generation` / `_is_legacy_gemini` 新設・回帰テスト 8 件・1109 件グリーン）。dist サンプルプロンプトの実在決済サービス名を架空化。リモート環境実装のため遡及 GSD 精査を 2026-07-22 に完了（[GSD-AUDIT-DIRECTIVE.md](./quick/260722-gae-gemini-api-400-error-5li33o/GSD-AUDIT-DIRECTIVE.md) status: complete・世代ゲート方式確定・RECOMMENDED_MODELS へ gemini-3.x 追加・検証/セキュリティ記録作成） | 2026-07-22 | 58c0de2 | [260722-gae-gemini-api-400-error-5li33o](./quick/260722-gae-gemini-api-400-error-5li33o/) |
| 260722-rel | PR #34（v1.8.1）マージ後のリリース作業。main ツリーとブランチ先端の diff ゼロ確認（pytest 1109 件・ruff の検証流用）、PyInstaller リビルド（`dist/PageFolio` 更新・exe 起動確認済み・サンプルプロンプト 2 ファイルは退避→復元で保全）、注釈付きタグ `v1.8.1` 付与、GitHub Release を Latest 公開（PageFolio-v1.8.1-win64.zip + .sha256 添付） | 2026-07-22 | d7aa217 | [260722-rel-v181-merge-release](./quick/260722-rel-v181-merge-release/) |
| 260810-f1u | v1.9.0向け既存機能レビュー結果を.planning/notesへ文書化 | 2026-08-10 | a553df7 | [260810-f1u-v1-9-0-planning-notes](./quick/260810-f1u-v1-9-0-planning-notes/) |
| 260811-asq | Codex 向け指示書 `AGENTS.md`・`.agents/skills/session-handoff/SKILL.md` の壊れた参照5箇所を修正（`Claude`→`Codex` 一括置換がディレクトリ名・スキル名・ドメイン名を巻き込んだ結果の未存在パス）。両ファイルを追跡対象化し、`.gsd/dispatch-isolation-sentinel.json` を `.gitignore` へ追加 | 2026-08-11 | 3f83067 | [260811-asq-agents-md-agents-skills-session-handoff-](./quick/260811-asq-agents-md-agents-skills-session-handoff-/) |
| 260812-9ev | ブランチ運用ルールを姉妹プロジェクト loto/numbers と統一。`docs/DEVELOPMENT.md`「ブランチ運用」「PR プロセス」節と `CONTRIBUTING.md`「プルリクエストのガイドライン」節を刷新（main への直接コミット禁止・機能ブランチ `feature/v<バージョン>`・PR は main 対象で日本語・Conventional Commits 準拠の日本語コミットメッセージ）。CI 未構成のため loto/numbers の「CI green」条件はローカルゲート（ruff + pytest 1404 件）へ読み替え、branch protection 未整備を VERIFY コメントで明記 | 2026-08-12 | 467b092 | [260812-9ev-loto-numbers](./quick/260812-9ev-loto-numbers/) |
| 260812-9tv | ブランチ運用の**設定と GSD 規範**を numbers/loto と統一（260812-9ev のドキュメント整備に続く第2弾）。`.planning/config.json` の `git` セクション 3 キーを 3 プロジェクト同値へ（`branching_strategy`=`milestone` / `milestone_branch_template`=`feature/{milestone}` / `quick_branch_template`=`quick/{num}-{slug}`）、`.planning/PROJECT.md` に `## ブランチ運用` 節（numbers 原典の5部構成）を新設し `## Context` へ入口1行を追加。発効は v1.10.0 以降。これにより quick task が `main` へ直接コミットされる経路を設定レベルで遮断 | 2026-08-12 | 55681ed | [260812-9tv-config-json-git-project-md-loto](./quick/260812-9tv-config-json-git-project-md-loto/) |
| 260812-a43 | `CLAUDE.md`「リリースゲート」節の記載を実測へ更新。2026-08-12 に症状①（`TclError` によるセットアップ ERROR）が再現したため（`tests/test_toast.py` 8 件・1396 passed/8 errors、単体 33 passed、フルスイート再実行 1404 passed）、「2 症状とも非再現・累計 17 回連続グリーン」の断定を症状別の現況表へ置換し、ERROR 発生時の切り分け手順を追加。合格条件（失敗0・ERROR0・クラッシュなしで完走）と「静かな除外の禁止」は据え置き。アーカイブ済み調査ログは無変更。**新ブランチ運用の初回適用**（`quick/260812-a43-claude-md` で作業し `main` へ --no-ff マージ） | 2026-08-12 | 74988d6 | [260812-a43-claude-md](./quick/260812-a43-claude-md/) |
| 260812-a8u | `.planning/PROJECT.md` に `## Constraints` 節を新設（9 項目・Tech stack / 互換性 / スレッド制約 / CropBox 安全処理 / 品質ゲート / 言語 / 禁止 / Security / ブランチ運用。正本は CLAUDE.md でその要約）。260812-9tv で暫定的に `## Context` 表へ置いたブランチ運用ポインタを Constraints 末尾へ移設し、loto/numbers と同型化。3プロジェクト比較の差分 #3 を解消 | 2026-08-12 | 19772f4 | [260812-a8u-project-md-constraints](./quick/260812-a8u-project-md-constraints/) |
| 260812-adk | `.planning/config.json` に `claude_md_assembly`（numbers/loto と同値・`mode: embed` + blocks 4つ `link`）を追加し、設定と実体の乖離を作らないよう `CLAUDE.md` の project / stack / conventions / architecture ブロックを `.planning/` 配下への参照文へ同時に差し替え（空だった stack / conventions も解消）。link 化で唯一失われるヘルパー名を `codebase/ARCHITECTURE.md` へ補記し情報損失ゼロを担保。3プロジェクト比較の差分 #5 を解消し #1〜#3・#5 が完了（残りは #4 のみ） | 2026-08-12 | 138968e | [260812-adk-config-json-claude-md-assembly-claude-md](./quick/260812-adk-config-json-claude-md-assembly-claude-md/) |
| 260812-and | フェーズ完了 DoD の機械ゲート `tests/test_gsd_dod.py`（6 テスト）を新設し、`PROJECT.md` に `## フェーズ完了 DoD` 節を追加。loto 実装は3前提（ROADMAP の Phase 列 / フェーズ番号の連番性 / PyYAML）が PageFolio で成立しないため走査の入口をディレクトリ列挙へ再設計。適用範囲は v1.9.0 以降で、v1.9.0 未満の除外集合は 実ディレクトリとの一致を assert して抜け穴を封じる。テスト 1404 → 1410 件。3プロジェクト比較の差分 #1〜#5 が全て完了 | 2026-08-12 | a1f5ad7 | [260812-and-dod](./quick/260812-and-dod/) |
| 261021-os9 | 多重起動防止と追加対応案のGSD引継ぎ文書を作成 | 2026-10-21 | cfc41de | [261021-os9-gsd](./quick/261021-os9-gsd/) |
| 261115-m9j | Phase06 W05c quit-no script/module recorder を formal_provenance・restored_final_dir・新有効行選択・CRLF・全照合dry-run に改修、Phase04/05 再検証（2488 passed）・digest 更新 | 2026-11-15 | a0ed264 | [261115-m9j-phase06-w05c-quit-no-script-module-recor](./quick/261115-m9j-phase06-w05c-quit-no-script-module-recor/) |
| 261123-iv8 | W05c module の実機採取経路を v3 に対応 | 2026-11-23 | c0a565d | [261123-iv8-w05c-module](./quick/261123-iv8-w05c-module/) |
| 261123-kas | 区分CのComputer Use手順、補助 recorder、初回の隔離コピーを準備 | 2026-11-23 | 6eeafcc | [261123-kas-phase06-section-c-computer-use](./quick/261123-kas-phase06-section-c-computer-use/) |
| 261128-1v6 | W12b・W12cのEXE二次9行の配布物照合、端末予行の隔離コピー、TTDでの観測手順 | 2026-11-28 | — | [261128-1v6-w12-exe-observation](./quick/261128-1v6-w12-exe-observation/) |
| 261223-q8t | 区分C X06/sample-ocr-actual-read の受信プロンプトを照合する補助サーバーを追加 | 2026-12-23 | a86aa8f | [261223-q8t-x06-ocr](./quick/261223-q8t-x06-ocr/) |

## Deferred Items

| Category | Item | Status | Deferred At |
|----------|------|--------|-------------|
| ~~v2~~ | ~~暗号化 PDF 対応~~ | **Shipped v1.6.1**（パスワード付与/解除・AES-256・認証オープン） | Init |
| ~~v2~~ | ~~印刷機能~~ | **Shipped v1.6.1**（Ctrl+P・既定 PDF ハンドラ送信） | Init |
| v2 | プラグイン API バージョン管理 | Out of scope | Init |
| v2 | OS キーストア連携（Windows Credential Manager）による APIキー永続化 | Out of scope | v1.4.0 |
| v2 | OCR 結果のページ埋め込み（検索可能 PDF 化） | Out of scope | v1.4.0 |
| v2 | プロバイダ別の詳細な実コスト計測・課金トラッキング | Out of scope | v1.4.0 |
| ~~Future~~ | ~~PERF-01: サムネイル仮想化によるパフォーマンス改善（大量ページ対応）~~ | **Shipped v1.8.0 Phase 5**（V180-PERF-01〜03） | v1.7.1 |
| v2 | バッチ OCR のバックグラウンド常駐継続（Tkinter シングルループ制約） | Out of scope（v1.8.0 Future Requirements BATCH-F01・v1.9.0 でも v2 継続 V190-F-05） | v1.8.0 |
| v2 | バッチジョブの永続化（アプリ再起動を跨いだ resume） | Out of scope（v1.8.0 Future Requirements BATCH-F02） | v1.8.0 |
| v2 | プロンプトテンプレートのバージョン履歴・差分表示 | Out of scope（v1.8.0 Future Requirements TMPL-F01・v1.9.0 でも v2 継続 V190-F-04） | v1.8.0 |
| v2 | サムネイルの連続スクロール型本格仮想化（react-window 相当） | Out of scope（v1.8.0 Future Requirements PERF-F01・v1.9.0 でも v2 継続 V190-F-06） | v1.8.0 |
| v2 | OpenAI Responses API への移行（ステートフルな会話継続・agentic 機能が必要になった場合） | Out of scope（V190-F-01） | v1.9.0 |
| v2 | organization / project ID の自動検出 | Out of scope（V190-F-02） | v1.9.0 |
| v2 | セッション API キー同期ループの完全動的化（ウィジェット変数のカタログ駆動化） | Out of scope（V190-F-03） | v1.9.0 |

### v1.4.0 クローズ時に Acknowledge した未クローズ項目（2026-06-14）

実作業は v1.4.0〜v1.4.4 として出荷済み。記録上の完了マーカー欠落のため tech debt として遅延受容。

| Category | Item | Status |
|----------|------|--------|
| verification | Phase 04 04-VERIFICATION.md | human_needed |
| quick_task | 260607-ccz-ocr-llm-llmconfigdialog | unknown |
| quick_task | 260610-aaa-v140-review-fixplan | missing |
| quick_task | 260610-qqq-review-md-260610-aaa-h-1-h-5-v1-4-1 | unknown |
| quick_task | 260610-rkp-v1-4-2-review-md-m-1-m-11 | unknown |

### v1.6.0 クローズ時に Acknowledge した項目（2026-06-20）

締め前監査の 5 件をユーザー判断で受容してクローズ。Phase 04 検証は human-verify スキップ由来（コード検証済・実描画/実 API のみ未確認）。クイックタスク 4 件は v1.4.0 期の記録マーカー欠落で既受容済の再掲。

| Category | Item | Status |
|----------|------|--------|
| verification | Phase 04（04-ai-c）04-VERIFICATION.md | human_needed（markdown 整形表示・実 API 出力品質の実機目視がスキップ・コード起因ブロッカーなし） |
| quick_task | 260607-ccz-ocr-llm-llmconfigdialog | unknown（既受容・v1.4.0 期） |
| quick_task | 260610-aaa-v140-review-fixplan | missing（既受容・v1.4.0 期） |
| quick_task | 260610-qqq-review-md-260610-aaa-h-1-h-5-v1-4-1 | unknown（既受容・v1.4.0 期） |
| quick_task | 260610-rkp-v1-4-2-review-md-m-1-m-11 | unknown（既受容・v1.4.0 期） |

### v1.7.1 クローズ時に Acknowledge した項目（2026-07-05）

締め前監査（audit-open）で同一の4件が再検出されたが、v1.4.0・v1.6.0 クローズ時に既受容済（記録上の完了マーカー欠落のみ・実作業は出荷済み）のため、ユーザー判断で今回も受容してクローズ。closeout_type=override_closeout（4件は quick_task の記録マーカー欠落のみ。フェーズ検証は4/4 passed・要件は17/17 Complete で verified）。

| Category | Item | Status |
|----------|------|--------|
| quick_task | 260607-ccz-ocr-llm-llmconfigdialog | unknown（既受容の再掲） |
| quick_task | 260610-aaa-v140-review-fixplan | missing（既受容の再掲） |
| quick_task | 260610-qqq-review-md-260610-aaa-h-1-h-5-v1-4-1 | unknown（既受容の再掲） |
| quick_task | 260610-rkp-v1-4-2-review-md-m-1-m-11 | unknown（既受容の再掲） |

## Session Continuity

**2026-12-25 休止:** X04/general-settings の1回目（run 2bd68ffa）は、「✔ 適用」直後の通知の有無が本人回答（2回とも「なし」）と PrintWindow 画像で食い違い、不採用。利用者がやり直しを選択。原因は未確定。2回目は準備のみで製品未起動。台帳は48件合格・60件未実施・対象外2件で不変。再開点と新しい補助記録は phases/06-release-validation/.continue-here.md。

**2026-12-23 X03 採用:** X03/unreadable を run 91424eb3 で採用（06-section-c-specs/X03_unreadable.json、06-05-evidence/X03_unreadable_at_production-exe-20261223T101900Z*）。初回 98371d34 は案内の遅れとボタン名の誤りで不採用（.planning/tmp に残置）。2つの通知文言は利用者の記憶による回答と一部食い違い、利用者が画面記録を根拠とする採用を選択。audit --allow-pending ok（48 pass / 60 not-run / 対象外2）。次は X04 または X06/sample-ocr-actual-read。

**2026-12-23 X06 OCR 行の準備:** 受信プロンプトを照合する 06-section-c-serve-ocr.py を追加（a86aa8f）。この行の技術的な未準備は解消し、残るのは利用者同席の実機採取。全件 2493 passed。台帳は47件合格・61件未実施・対象外2件で不変。次は X03/unreadable または X06/sample-ocr-actual-read。Phase 04・05 の検証は以前の変更（ba4f221 等）で stale のため、06-06 までに再検証する。

**2026-12-19 X02 採用:** X02/corrupt を run f5db24fc で採用（06-section-c-specs/X02_corrupt.json、06-05-evidence/X02_corrupt_at_production-exe-20261218T161414Z*）。audit --allow-pending ok（47 pass / 61 not-run / 対象外2）。画面記録補助 06-section-c-burst.py を正式配置し手順書に前面化・文言書き写しの注意を追記。次は X03/unreadable（起動前に他ウィンドウ最小化、通知文言は表示中に書き写してもらう。入力先を測る行ではキーボード焦点ウィジェットの記録追加を検討）。X06/sample-ocr-actual-read は受信本文照合の観測追加が先。

**2026-12-09 休止:** 区分Cを3件採用（5e7bd34・7f42ee6）。初回X06 2件は設定不存在の事前宣言漏れで停止後 verify_copy ok=false となり不採用、一度行ったaboutの採用（5a9d898）は利用者判断で撤回（9377993）。Computer Use は利用不可のため PrintWindow 画像で代替。補助スクリプト（06-section-c-printwindow.py・06-section-c-settings-watch.py・06-section-c-adopt.cjs）を正式配置し、手順書 06-SECTION-C-COMPUTER-USE.md に1行の流れを追記（d448bf8）。単一全件 2493 passed/失敗0/ERROR0/707秒、ruff check/format 成功。台帳は46件合格・62件未実施・対象外2件、出荷保留。次は X02/corrupt（起動前から PrintWindow を0.5秒間隔で取得して通知を捕捉）。X06/sample-ocr-actual-read は受信本文照合の観測追加が先。

**2026-11-23 再開:** 区分Cの採取手順と補助 recorder を準備済み。次は X06/about-version-match の隔離実機採取を1件行う。区分BのEXE内部観測不足9件を追跡する。 初回の About 確認用に `.planning/tmp/release-uat-6f36efca2b1241b091d94ec2197fb028` を準備した。配布物とサンプル2件を照合済み。EXE は未起動。 手順は `.planning/phases/06-release-validation/06-SECTION-C-COMPUTER-USE.md`。正式台帳は43件合格・65件未実施・対象外2件。

**Resume file:** .planning/phases/06-release-validation/.continue-here.md（構造化: .planning/HANDOFF.9813eb56-be89-4b28-9195-1d8dd0147394.json）

Last session: 2026-12-25T07:11:20.447Z
Stopped at: Paused at 06-05 区分C 5/20: X04/general-settings 1回目不採用、次は新しい隔離コピーで2回目（利用者同席が必要）

**2026-11-23 再開確認:** quick 261123-iv8（c0a565d / 2219e40）で module の v3 採取経路を実装。全件 pytest 2493件合格・187入力一致。利用者の「既存証拠を再利用する」を受け、42件の観測を継続利用する。32件の入力差分と承認は `.planning/phases/06-release-validation/06-EVIDENCE-REUSE-20261123.json` を参照。Phase 04・05 は GSD の現行検証で合格。次は `W05c/quit-no@module` の実機確認。

**2026-11-23 module 初回:** 確認中の二次起動は foreground_denied。利用者原文「手前に表示されていない。操作もしていない」。残時間不足で停止し同ownerを回収。74原本の写しを照合し、`.planning/phases/06-release-validation/06-05-evidence/W05c_quit-no_at_module-20261123T051632Z-failed.json` に保全。台帳は42件合格・66件未実施・対象外2件。次は前面化条件を見直す。

**2026-11-23 module 再採取合格:** 前面の開始ウィンドウから区分A最後の1件を採取し、本人回答と採用承認を正式記録。封印91件・保存原本80件のハッシュ一致、W05c指定監査3/3。W05c 全3入口合格。43件合格・65件未実施・対象外2件、出荷保留。 区分A完了。区分BのEXE内部観測不足9件を追跡し、区分Cの設定通知・サンプル20件の採取準備へ進む。 根拠は `.planning/phases/06-release-validation/06-05-evidence/W05c_quit-no_at_module-20261123T052704Z.json`。

## Operator Next Steps

- **2026-10-23T14:35Z 以前の実装位置:** 05-02完了、SUMMARYと実装はコミット済み。単一全件1694 passed、診断423ファイルの原本/コピーSHA256一致。この後05-03と05-04-01も完了済み。以下の停止記録は履歴として読み、上記の現行再開点を優先する。未解決原因と再発時停止条件は引き続き有効。

- **2026-10-23T13:50:58Z 現行の再開判定PASS:** 利用者が「一次生存・前景監査・対象3回連続・全件1回成功」で原因未確定のまま実装再開する条件を承認。最終対象9件×3回、全件1680 passed/1 warning/254.81秒、Ruff/AST成功。`debug/simultaneous-owner-missing-evidence/resume-check-20261023.md`と診断711ファイルを保存。次は`$gsd-execute-phase 5`で05-02-01既存差分を照合。owner_missing/DEP-05未解決、出荷不可、再発時停止を維持。以下の過去記録の「原因確定まで停止」「方針確認待ち」はこの承認と検証で置き換える。

- **2026-10-23T12:54:47Z 実OS経路検証完了・全件は別失敗:** 利用者が再発待ちから選択1「実OS経路検証」へ変更。実WM_CLOSE受信→Tk入口→_quit→破棄を確認し、既存3入口と識別できた。最新全件は1678 passed/1 failed/1 warning（274.31秒）。失敗は通知8プロセス試験の前景HWND不一致199190→134248で、owner_missing/DEP-05 timeoutとは別症状。証拠37ファイルを原本保持・SHA256一致で保存。`debug/simultaneous-owner-missing-evidence/native-audit-20261023.md`参照。Phase 5停止・未コミット・DEP-05未解除を維持し、次は新しい前景不一致の切り分け方針確認。下記の再発待ちだけの方針はこの承認で更新する。

- **2026-10-23T12:38:20Z利用者判断（選択1）:** 追加監査を保持し、新しい再発証拠を待つ。判断待ちは解消したが原因は未確定。同条件反復・外部トレース設計・Phase再開・コミットは行わない。再発時は最初の失敗ログとexit-audit.jsonl/resource-audit/result/tracebackを保存して `$gsd-debug continue simultaneous-owner-missing` で継続する。Phase 5停止・DEP-05未解除を維持。以下の調査方針の選択待ちはこの判断で更新する。

- **2026-10-23T12:30:59Z入口監査の検証:** WM/終了ボタン/watchdogを区別する診断と独立3試験を追加。3 passed、診断追加後の全件1回1678 passed/1 warning/266.92秒。通常同時起動3ケースはstop-allで正常終了。初回owner_missingは未再現・原因未確定で、製品修復・Phase再開・コミットなし。`debug/simultaneous-owner-missing-evidence/entry-audit-20261023.md`参照。次は新しい再発証拠を待つかOS入力元トレースの設計を進めるかの判断。DEP-05未解除を維持。

- **2026-10-23T12:11:30Z継続調査:** 原本時刻で一次はfresh fixture準備後・fresh bootstrap前に終了。通常のstop-all共有、時計変更、復帰処理の直接closeを支持する証拠なし。終了入口は未確定で、入口別診断または再発stackが必要。`debug/simultaneous-owner-missing-evidence/forensics-20261023.md`参照。コード変更・試験反復・コミットなし、Phase停止・DEP-05未解除を維持。

- **2026-10-23独立調査後の現況:** `debug/simultaneous-owner-missing.md`を参照。終了要求診断を追加し、対象1+10回および全件1675 passedを確認したが初回失敗は未再現。原因修復とは扱わず05-02-01未完了・未コミットとPhase停止を維持。次の入口は `$gsd-debug continue simultaneous-owner-missing`。DEP-05も未解除。

- **現行の最優先:** Phase 05のUATと検証は完了。次は `$gsd-discuss-phase 06`。Phase 04のstale再検証とPhase 6実EXE受入は別途必要。既存H01〜H14と意味評価2件の再実施は不要。

- **次アクション:** `$gsd-discuss-phase 06`。DEP-05-REGRESSION等は未解除。同種再発時は実装・後続実行・コミットを停止し、最初の証拠を保持して該当debugを再開する。Phase 4の未実施人手W項目とWR-01は06-UAT-CARRYOVERを引き続き正本とする。
- **タグの push は未実施** — ユーザー選択によりローカルにのみ `v1.9.0` タグを作成した。リリース作業時に `git push origin v1.9.0` を実行する
- **現在ブランチは `feature/v1.10.0`** — 引継ぎ文書を含む `quick/261021-os9-gsd` の HEAD（`ff6c5d3`）から作成。`main` への統合は PR 経由で行う
- サンプルプロンプト 2 ファイルの再ビルド時消失対策は v1.10.0 へ採用。原本保持と同梱の検証を要件化する（260722-rel SUMMARY 参照）
- 先送り課題（260722-gae 精査項目 3 ②③）: LLM 設定ダイアログへの「新世代 Gemini では
  temperature 欄が無視される」注記（UI 変更）/ 新世代 thinking 有効時の応答時間・
  トークン消費の実測（実 API 必要）— v1.9.0 Phase 2 では合流できず次マイルストーンへ継続

## 2026-10-22 承認済み受入再計画（現行）

ユーザー承認: 「受入条件を再計画し、別セッション確認など準備できない項目をPhase 6へ移す」。
従来のW全必須passまでPhase 4を停止する条件と移管不可の判断を置き換える。
機能契約・保証範囲・実測・未実施の事実は変更しない。

- Phase 4は自動/Windows subprocess受入、A1〜A5実証、証拠照合と移管追跡を確認する。
- W01〜W12の未実施人手部分はPhase 6のV110-QA-02へ移管し、全件passまでリリースを停止する。
- not-runをpassに変えない。別session準備不能も維持し、アカウント新設や資格情報取得は行わない。
- 自動試験の失敗・未解決の製品欠陥・セキュリティhighは免除しない。
- Phase 4正式完了にはSUMMARY→Progress→validate-phase実走→全件pytest→正式完了→DoD再確認を要する。
- 移管正本: `.planning/phases/06-release-validation/06-UAT-CARRYOVER.md`。5要件の最終実機受入もここで追跡する。

Quick task: `261022-1ns`。当時はPhase 4未完了・validate-phase未実走。2026-10-22の04-06実行と再検証で正式完了した。過去の人手停止記録は履歴。

## ????????2026-10-22?

04-05???Progress 5/5?validate-phase???????????0?????pytest 1603 passed / 1 warning / 209.19???????19/21 gaps_found?CR-01: Win32Backend?????????????????????SC3/D-09/V110-START-03??Phase???????Complete??????????: `$gsd-plan-phase 4 --gaps`?W??????Phase6?????????????????????????
