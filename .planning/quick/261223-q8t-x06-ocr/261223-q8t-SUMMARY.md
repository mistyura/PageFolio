---
quick_id: 261223-q8t
status: complete
commit: a86aa8f
---

# X06/sample-ocr-actual-read の受信プロンプト照合

`06-section-c-serve-ocr.py` を追加し、必須観測 `prompt_used_in_request`・`post_count_1` を同じ run の機械記録で判定できるようにした。手順は `06-SECTION-C-COMPUTER-USE.md` の「X06 の OCR 行」。

- 対象試験: 12 passed（製品の読込関数と OllamaProvider からの実送信を含む）
- 配布候補の実コピーでの予行: プロンプト完全一致・POST 1件・停止後 verify_copy ok=true。EXE は起動しておらず、受入の証拠には使わない
- 単一全件: 2493 passed / 失敗0 / ERROR0 / 1 warning / 752秒。Ruff check・format 成功
- 製品コード・`tests/`・固定配布EXE・台帳は不変。台帳行は not-run のまま

## 実行方法の差異

- 既定の分岐元 main には Phase 06 のファイルが無いため、feature/v1.10.0 上で作業した
- 計画と実装はサブエージェントを使わず同じセッションで行った

## 確認中に分かったこと

Phase 04・05 の検証は本作業の前から stale（所有 CLI の表示: 04 は `tests/test_startup_windows.py`、05 はそれに加えて `開発履歴.md`）。試験ファイルの最終変更は ba4f221（2026-12-09）。06-06 の出荷判定までに再検証が必要。
