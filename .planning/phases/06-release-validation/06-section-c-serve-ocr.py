"""区分C X06/sample-ocr-actual-read: 受信プロンプトを照合できる合成OCRサーバー。

release_uat_support.py serve-ocr の代わりに使う。既存の合成サーバーを継承し、受信した
テキスト項目を同じ attempt の記録に残す。画像本体とHTTPヘッダーは保存しない。

使い方（作業ツリー直下。サンプルの overlay 宣言後、製品の start 前に別シェルで動かす）:
    .venv/Scripts/python.exe -u <this> --run <run> [--mode hold|success]
応答の解放: <run>/release.flag（hold のみ。待機上限は90秒）
停止と判定: <run>/stop-fake-ocr.flag

出力（いずれも <run>/evidence/）:
    fake-ocr-events.jsonl   受信ごとの原文 request_texts と SHA-256
    fake-ocr-summary.json   既存 serve-ocr と同じ集計
    ocr-prompt-check.json   必須観測2項目の判定（recorder の artifact に指定する）
終了コード: 0=両項目成立 / 1=不成立 / 2=前提不成立で起動せず
"""

import argparse
import hashlib
import io
import json
import sys
import threading
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "tests"))

import release_fake_ocr  # noqa: E402
import release_uat_support as support  # noqa: E402

CASE = "X06.sample-ocr-actual-read"
PROMPT = "ocr_custom_prompt.md"
SAMPLE = "ocr_custom_prompt_sample.md"
EVENTS = "fake-ocr-events.jsonl"
SUMMARY = "fake-ocr-summary.json"
CHECK = "ocr-prompt-check.json"


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def product_text(data):
    """製品の load_prompt_file と同じ読み方をする（BOM除去・改行LF化・strip）。"""
    return io.TextIOWrapper(io.BytesIO(data), encoding="utf-8-sig").read().strip()


def request_texts(payload):
    """全messageのテキストを順に返す。画像項目は含めない。"""
    texts = []
    messages = payload.get("messages") if isinstance(payload, dict) else None
    for message in messages if isinstance(messages, list) else []:
        content = message.get("content") if isinstance(message, dict) else None
        if isinstance(content, str):
            texts.append(content)
        for item in content if isinstance(content, list) else []:
            if isinstance(item, dict) and item.get("type") == "text":
                texts.append(str(item.get("text", "")))
    return texts


class PromptCaptureServer(release_fake_ocr.FakeOcrServer):
    """受信・拒否イベントに、その要求のテキスト項目を付ける。"""

    def __init__(self, **kwargs):
        self._request = threading.local()
        super().__init__(**kwargs)

    def _handle_chat(self, payload):
        self._request.texts = request_texts(payload)
        try:
            return super()._handle_chat(payload)
        finally:
            self._request.texts = None

    def _record(self, event, **fields):
        texts = getattr(self._request, "texts", None)
        if texts is not None and event in ("received", "rejected"):
            fields["request_texts"] = texts
            fields["request_text_sha256"] = [_sha(t.encode("utf-8")) for t in texts]
        return super()._record(event, **fields)


def load_expected(run):
    """起動前条件を確認し、照合に使う期待値を返す。"""
    manifest = support.load_run(run)
    evidence = Path(run) / "evidence"
    if manifest["case"] != CASE:
        raise support.SupportError(f"対象の行ではありません: {manifest['case']}")
    if manifest["processes"]:
        raise support.SupportError("製品の起動前に実行してください")
    existing = [n for n in (EVENTS, SUMMARY, CHECK) if (evidence / n).exists()]
    if existing:
        raise support.SupportError(f"記録済みのrunです: {existing}")
    sample_sha = manifest["distribution_manifest"].get(SAMPLE)
    path = Path(manifest["copy"]) / PROMPT
    if sample_sha is None or manifest["overlay"].get(PROMPT) != sample_sha:
        raise support.SupportError("同梱サンプルのコピーがoverlayに宣言されていません")
    data = path.read_bytes() if path.is_file() else b""
    text = product_text(data)
    if _sha(data) != sample_sha or not text:
        raise support.SupportError("コピーしたプロンプトが同梱サンプルと一致しません")
    return {
        "path": path,
        "file_sha256": sample_sha,
        "text_sha256": _sha(text.encode("utf-8")),
        "text": text,
    }


def build_check(run_id, expected, server):
    """受信記録から必須観測2項目を判定する。"""
    events = server.summary()["events"]
    requests = [e for e in events if e["event"] in ("received", "rejected")]
    single, reasons = server.single_attempt_ok()
    path = expected["path"]
    unchanged = path.is_file() and _sha(path.read_bytes()) == expected["file_sha256"]
    matches = [e.get("request_texts") == [expected["text"]] for e in requests]
    result = {
        "prompt_used_in_request": bool(matches) and all(matches) and unchanged,
        "post_count_1": single,
    }
    return {
        "schema": "pagefolio-section-c-ocr-prompt-v1",
        "run_id": run_id,
        "observed_at": support._now(),
        "ok": all(result.values()),
        **result,
        "post_count_reasons": reasons,
        "expected": {
            "source": SAMPLE,
            "copied_as": PROMPT,
            "file_sha256": expected["file_sha256"],
            "text_sha256": expected["text_sha256"],
            "normalization": "utf-8-sig / 改行LF / strip（製品の読込と同じ）",
            "file_unchanged_at_stop": unchanged,
        },
        "requests": [
            {
                "event": e["event"],
                "time": e["time"],
                "attempt_id": e.get("attempt_id"),
                "request_id": e.get("request_id"),
                "text_sha256": e.get("request_text_sha256"),
                "exact_match": matched,
            }
            for e, matched in zip(requests, matches, strict=True)
        ],
    }


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--mode", choices=("hold", "success"), default="hold")
    parser.add_argument("--serve-seconds", type=float, default=3600.0)
    args = parser.parse_args(argv)
    try:
        expected = load_expected(args.run)
    except (support.SupportError, OSError, UnicodeError) as error:
        print(f"起動しません: {error}", file=sys.stderr)
        return 2
    run_id = support.load_run(args.run)["run_id"]
    evidence = args.run / "evidence"
    server = PromptCaptureServer(
        mode=args.mode,
        run_id=run_id,
        log_path=evidence / EVENTS,
        release_flag=args.run / "release.flag",
    ).start()
    try:
        info = support.prepare_ocr_connection(args.run, server)
        print(json.dumps(info, ensure_ascii=False, indent=2), flush=True)
        stop_flag = args.run / "stop-fake-ocr.flag"
        deadline = time.monotonic() + args.serve_seconds
        while time.monotonic() < deadline and not stop_flag.exists():
            time.sleep(0.2)
    except KeyboardInterrupt:
        pass
    finally:
        server.stop()
        support.write_json(evidence / SUMMARY, server.summary())
        check = build_check(run_id, expected, server)
        support.write_json(evidence / CHECK, check)
    print(json.dumps(check, ensure_ascii=False, indent=2), flush=True)
    return 0 if check["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
