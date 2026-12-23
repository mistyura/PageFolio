"""06-section-c-serve-ocr.py の確認。

実行（作業ツリー直下）:
    .venv/Scripts/python.exe -m pytest -q -p no:cacheprovider <this>
製品の読込関数とOllamaプロバイダから loopback へ実送信する。EXEとGUIは使わない。
"""

# ruff: noqa: S101, S603

import base64
import hashlib
import importlib.util
import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
SCRIPT = REPO / ".planning/phases/06-release-validation/06-section-c-serve-ocr.py"
spec = importlib.util.spec_from_file_location("section_c_serve_ocr", SCRIPT)
serve = importlib.util.module_from_spec(spec)
spec.loader.exec_module(serve)

from pagefolio import settings as product_settings  # noqa: E402
from pagefolio.ocr import OCR_PROMPTS, resolve_ocr_prompt  # noqa: E402
from pagefolio.ocr_providers.ollama import OllamaProvider  # noqa: E402

SAMPLE = (REPO / "distribution/samples" / serve.SAMPLE).read_bytes()
SAMPLE = SAMPLE.replace(b"\r\n", b"\n")
SAMPLE = SAMPLE.replace(b"\n", b"\r\n")  # 配布候補と同じCRLF


@pytest.fixture
def run(tmp_path):
    copy = tmp_path / "dist"
    copy.mkdir()
    (tmp_path / "evidence").mkdir()
    (tmp_path / "fixtures").mkdir()
    (copy / serve.SAMPLE).write_bytes(SAMPLE)
    serve.support.save_run(
        {
            "run_id": "a" * 32,
            "run": str(tmp_path),
            "case": serve.CASE,
            "copy": str(copy),
            "distribution_manifest": {serve.SAMPLE: hashlib.sha256(SAMPLE).hexdigest()},
            "overlay": {},
            "overlay_log": [],
            "fixtures": {},
            "processes": [],
        }
    )
    serve.support.declare_overlay(tmp_path, {serve.PROMPT: SAMPLE}, "試験")
    return tmp_path


def png(run):
    import fitz

    facts = serve.support.add_fixture_pdf(run, "ocr-one-page")
    with fitz.open(facts["path"]) as document:
        data = document[0].get_pixmap().tobytes("png")
    return base64.b64encode(data).decode("ascii")


def product_prompt(run, monkeypatch):
    monkeypatch.setattr(product_settings, "_get_base_dir", lambda: str(run / "dist"))
    return resolve_ocr_prompt("text", "ollama", product_settings.load_custom_prompt({}))


def check_after(run, send):
    expected = serve.load_expected(run)
    server = serve.PromptCaptureServer(mode="success").start()
    try:
        send(OllamaProvider(server.url, serve.release_fake_ocr.MODEL, timeout=10))
    finally:
        server.stop()
    return serve.build_check("a" * 32, expected, server)


def test_cli_records_product_request(run, monkeypatch):
    image, prompt = png(run), product_prompt(run, monkeypatch)
    process = subprocess.Popen(
        [sys.executable, "-u", str(SCRIPT), "--run", str(run), "--mode", "hold"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    try:
        settings = run / "dist" / serve.support.SETTINGS_NAME
        deadline = time.monotonic() + 20
        while not settings.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        url = json.loads(settings.read_text("utf-8"))["ollama_url"]
        (run / "release.flag").touch()
        provider = OllamaProvider(url, serve.release_fake_ocr.MODEL, timeout=20)
        assert provider.ocr_image(image, prompt) == serve.release_fake_ocr.RESULT_TEXT
    finally:
        (run / "stop-fake-ocr.flag").touch()
        output = process.communicate(timeout=20)[0].decode("utf-8")
    assert process.returncode == 0, output
    check = json.loads((run / "evidence" / serve.CHECK).read_text("utf-8"))
    assert check["ok"] and len(check["requests"]) == 1
    log = (run / "evidence" / serve.EVENTS).read_text("utf-8")
    received = [json.loads(x) for x in log.splitlines()]
    received = [e for e in received if e["event"] == "received"]
    assert received[0]["request_texts"] == [prompt]
    assert received[0]["attempt_id"] == check["requests"][0]["attempt_id"]
    assert image[:200] not in log  # 画像本体は残さない
    with pytest.raises(serve.support.SupportError, match="記録済み"):
        serve.load_expected(run)


@pytest.mark.parametrize("kind", ["default", "partial", "extra"])
def test_other_prompt_is_rejected(run, monkeypatch, kind):
    image, prompt = png(run), product_prompt(run, monkeypatch)
    sent = {
        "default": OCR_PROMPTS["text"],
        "partial": prompt[:-1],
        "extra": prompt + "x",
    }
    check = check_after(run, lambda p: p.ocr_image(image, sent[kind]))
    assert check["post_count_1"] and not check["prompt_used_in_request"]
    assert not check["ok"]


def test_no_request(run):
    check = check_after(run, lambda p: None)
    assert not check["prompt_used_in_request"] and not check["post_count_1"]


def test_second_post(run, monkeypatch):
    image, prompt = png(run), product_prompt(run, monkeypatch)
    check = check_after(run, lambda p: [p.ocr_image(image, prompt) for _ in range(2)])
    assert check["prompt_used_in_request"] and not check["post_count_1"]


def test_summary_request_is_not_hidden(run, monkeypatch):
    image, prompt = png(run), product_prompt(run, monkeypatch)

    def send(provider):
        provider.ocr_image(image, prompt)
        with pytest.raises(RuntimeError):
            provider.complete_text_ex("結果", "サマリ")

    check = check_after(run, send)
    assert not check["prompt_used_in_request"] and not check["post_count_1"]


def test_prompt_file_changed_during_run(run, monkeypatch):
    image, prompt = png(run), product_prompt(run, monkeypatch)

    def send(provider):
        provider.ocr_image(image, prompt)
        (run / "dist" / serve.PROMPT).write_bytes(b"changed")

    check = check_after(run, send)
    assert not check["expected"]["file_unchanged_at_stop"] and not check["ok"]


@pytest.mark.parametrize("kind", ["case", "started", "undeclared", "modified"])
def test_precondition_refused(run, kind):
    manifest = serve.support.load_run(run)
    if kind == "case":
        manifest["case"] = "X06.about-version-match"
    elif kind == "started":
        manifest["processes"] = [{"pid": 1}]
    elif kind == "undeclared":
        manifest["overlay"] = {}
    else:
        (run / "dist" / serve.PROMPT).write_bytes(b"other")
    serve.support.save_run(manifest)
    assert serve.main(["--run", str(run)]) == 2
    assert not (run / "evidence" / serve.CHECK).exists()
