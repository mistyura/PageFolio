"""W05c recorder改修(quick 261115-m9j)の隔離検証。

実台帳・06-UAT.md・06-05-evidence へは書き込まない(実repoへは --dry-run だけ)。
使い方: python 261115-m9j-verify-w05c.py <e2e|legacy|static>
成功時はJSON要約を出して exit 0、失敗時は理由を出して exit 1。
"""

import hashlib
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PHASE_REL = ".planning/phases/06-release-validation"
PHASE = ROOT / PHASE_REL
RECORDER = "06-05-record-w05c-python.cjs"
BASE = "921ed60"
NODE = shutil.which("node")
GIT = shutil.which("git")
MISSING = "formal_provenance欠落"
# Task 1 の verify が数える文字列と同じもの(recorder のコメントにも書かない)。
FORBIDDEN_DIRECT_READ = "final_release.final_dir"
FORBIDDEN_LF_MARKER = "'### ' + s.row"
LEGACY_SESSIONS = (
    "W05c_quit-no_at_script-20261106T104952Z.json",
    "W05c_quit-no_at_module-20261031T085031Z.json",
)


def fail(why):
    print("FAIL: " + why, file=sys.stderr)
    raise SystemExit(1)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(directory):
    return {
        p.relative_to(directory).as_posix(): p.read_bytes()
        for p in sorted(directory.rglob("*"))
        if p.is_file()
    }


def run_recorder(case, phase, filename, *, dry, env=None):
    command = [NODE, str(phase / RECORDER), filename]
    if dry:
        command.append("--dry-run")
    return subprocess.run(  # noqa: S603 — 隔離したtemp repoの複製recorderを既知の引数で起動する。
        command,
        cwd=str(phase.parents[2]),
        env=env if env is not None else helper_env(case),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=60,
        check=False,
    )


def load_fixtures():
    sys.path.insert(0, str(ROOT))
    evidence = importlib.import_module("tests.test_w05c_evidence")
    runner = importlib.import_module("tests.test_w05c_runner")
    return evidence, runner


EVIDENCE, RUNNER = load_fixtures()
helper_env = EVIDENCE.helper_env


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def new_case(base, name):
    case = base / name
    case.mkdir()
    return case


def make_script(case):
    phase, filename = EVIDENCE.helper_fixture(case)
    return phase, filename


def make_v3(case):
    phase, filename, _ = RUNNER.v3_fixture(case)
    return phase, filename


def make_module(case):
    """helper_fixture を module 経路へ書き換え、最終配布を復元配布にする。"""
    phase, old_name = EVIDENCE.helper_fixture(case)
    root = phase.parents[2]
    evidence = phase / "06-05-evidence"
    answer = read_json(evidence / old_name)
    new_name = old_name.replace("_at_script-", "_at_module-")
    row = "W05c/quit-no@module"
    answer.update(
        entry="module",
        row=row,
        answer_original=(
            "いいえを押しました。1・2ページが横向き、3ページが縦向きのまま残っていました。"
        ),
    )
    run = Path(answer["run"])
    obs = run / "observation.md"
    obs.write_text(f"回答原文: 「{answer['answer_original']}」", encoding="utf-8")
    answer["observation_record_sha256"] = sha(obs.read_bytes())
    for dirname in answer["peers"].values():
        (run / dirname / "stderr.log").write_text(
            "'pagefolio.__main__' found in sys.modules\n", encoding="utf-8"
        )
    (evidence / old_name).unlink()
    write_json(evidence / new_name, answer)
    ledger = read_json(phase / "06-MANUAL-EVIDENCE.json")
    sub = ledger["cases"][0]["subrows"][0]
    sub.update(card=row, entry="module")
    write_json(phase / "06-MANUAL-EVIDENCE.json", ledger)
    supersession = phase / "06-05-evidence/PYTHON-INPUT-SUPERSESSION-20261106.json"
    sup = read_json(supersession)
    sup["rows"][0]["card"] = row
    write_json(supersession, sup)
    uat = phase / "06-UAT.md"
    uat.write_bytes(uat.read_bytes().replace(b"@script", b"@module"))
    # 最終配布dirを消失させ、同じtreeを復元配布として照合させる。
    build = read_json(phase / "06-BUILD-EVIDENCE.json")
    final_dir = Path(build["final_release"]["final_dir"])
    restored = root / "restored-distribution"
    shutil.copytree(final_dir, restored)
    shutil.rmtree(final_dir)
    build["final_release"]["loss_incident"] = {
        "restored_final_dir": str(restored),
        "restoration_verification": {"embedded_report_run_id": "rebuild"},
    }
    write_json(phase / "06-BUILD-EVIDENCE.json", build)
    return phase, new_name


def phase_files(phase):
    root = phase.parents[2]
    return {
        "ledger": phase / "06-MANUAL-EVIDENCE.json",
        "uat": phase / "06-UAT.md",
        "supersession": phase
        / "06-05-evidence/PYTHON-INPUT-SUPERSESSION-20261106.json",
        "build": phase / "06-BUILD-EVIDENCE.json",
        "cli": root.parent / "user/.codex/gsd-core/bin/gsd-tools.cjs",
        "verification04": root
        / ".planning/phases/04-startup-control/04-VERIFICATION.md",
        "startup": root / "tests/test_startup_windows.py",
    }


def session_run(phase, filename):
    return Path(read_json(phase / "06-05-evidence" / filename)["run"])


def positive(base, label, maker, expect_source):
    case = new_case(base, label)
    phase, filename = maker(case)
    run = session_run(phase, filename)
    files = phase_files(phase)
    before = snapshot(case)
    dry = run_recorder(case, phase, filename, dry=True)
    if dry.returncode != 0:
        fail(f"{label}: dry-run が失敗: {dry.stderr}")
    summary = json.loads(dry.stdout)
    if summary.get("status") != "validated":
        fail(f"{label}: dry-run の status が validated でない")
    if summary.get("final_report_source") != expect_source:
        fail(f"{label}: final_report_source={summary.get('final_report_source')}")
    if snapshot(case) != before:
        fail(f"{label}: dry-run が temp tree を変更した")
    # 本記録
    ledger_before = read_json(files["ledger"])
    uat_before = files["uat"].read_bytes().decode("utf-8")
    real = run_recorder(case, phase, filename, dry=False)
    if real.returncode != 0:
        fail(f"{label}: 本記録が失敗: {real.stderr}")
    after = snapshot(case)
    stem = filename.removesuffix(".json")
    raw_prefix = f"repo/{PHASE_REL}/06-05-evidence/{stem}-raw/"
    changed = {k for k in after if before.get(k) != after[k]}
    removed = set(before) - set(after)
    allowed = {
        f"repo/{PHASE_REL}/06-MANUAL-EVIDENCE.json",
        f"repo/{PHASE_REL}/06-UAT.md",
    }
    stray = {k for k in changed if k not in allowed and not k.startswith(raw_prefix)}
    if removed or stray or not allowed <= changed:
        fail(f"{label}: 変更範囲が想定外 removed={removed} stray={stray}")
    if not any(k.endswith("run-provenance-before-stop.json") for k in changed):
        fail(f"{label}: raw に run-provenance-before-stop.json がない")
    ledger_after = read_json(files["ledger"])
    row = ledger_after["cases"][0]["subrows"][0]
    old = ledger_before["cases"][0]["subrows"][0]
    basis = row["observation_basis"]
    manifest = read_json(run / "manifest.json")
    startup_sha = sha(files["startup"].read_bytes())
    checks = {
        "status": row["status"] == "pass",
        "python_input_generation": row["python_input_generation"]
        == old["python_input_generation"],
        "supersedes": row["supersedes"] == old["supersedes"],
        "formal_provenance": basis["formal_provenance"]
        == manifest["formal_provenance"],
        "observed_label": basis["observed_python_input"]["label"]
        == "python-input-" + startup_sha[:12],
        "provenance_before_stop": basis["provenance_before_stop"] is True,
        "final_report_source": basis["final_report_source"] == expect_source,
        "recorder_sha256": basis["recorder_sha256"]
        == sha((phase / RECORDER).read_bytes()),
        "module_sha256": basis["provenance_module_sha256"]
        == sha((phase / "06-05-python-provenance.cjs").read_bytes()),
        "elevated": isinstance(row["environment"]["elevated"], bool),
    }
    bad = [k for k, ok in checks.items() if not ok]
    if bad:
        fail(f"{label}: 台帳行の照合が不一致: {bad}")
    uat_after = files["uat"].read_bytes().decode("utf-8")
    if re.search(r"(?<!\r)\n", uat_after):
        fail(f"{label}: UAT に CRLF でない改行がある")
    b_lines, a_lines = uat_before.split("\r\n"), uat_after.split("\r\n")
    idx = next(
        i for i, ln in enumerate(b_lines) if ln.startswith("- **状態**: not-run")
    )
    if len(a_lines) != len(b_lines) + 1:
        fail(f"{label}: UAT の行数変化が想定外")
    if not a_lines[idx].startswith("- **状態**: pass") or not a_lines[
        idx + 1
    ].startswith("- **回答原文**: "):
        fail(f"{label}: UAT の状態行・回答原文行が想定外")
    summary_line = "本受入は必須108行中1行pass・107行not-run・W11対象外2行not-run。"
    expected = b_lines[:idx] + a_lines[idx : idx + 2] + b_lines[idx + 1 :]
    expected = [
        summary_line if ln.startswith("本受入は必須108行") else ln for ln in expected
    ]
    if expected != a_lines:
        fail(f"{label}: 状態行・集計行以外の行が変化した")
    # 再実行は拒否され、temp tree は変化しない
    settled = snapshot(case)
    again = run_recorder(case, phase, filename, dry=False)
    if again.returncode == 0 or snapshot(case) != settled:
        fail(f"{label}: 同じ session の再実行が拒否されない")
    return {"case": label, "final_report_source": expect_source}


def mutate_json(path, edit):
    value = read_json(path)
    edit(value)
    write_json(path, value)


def mutation_table():
    def m_remove_formal(phase, run, root, files):
        mutate_json(run / "manifest.json", lambda v: v.pop("formal_provenance"))
        mutate_json(
            run / "inspection.json", lambda v: v["manifest"].pop("formal_provenance")
        )

    def m_inspection_only(phase, run, root, files):
        def edit(v):
            v["manifest"]["formal_provenance"]["phase04"]["covered_digest"] = "x"

        mutate_json(run / "inspection.json", edit)

    def m_matched_false(phase, run, root, files):
        write_json(run / "provenance-before-stop.json", {"matched": False})

    def m_remove_stop(phase, run, root, files):
        (run / "provenance-before-stop.json").unlink()

    def m_remove_inspection(phase, run, root, files):
        (run / "inspection.json").unlink()

    def m_change_startup(phase, run, root, files):
        files["startup"].write_text("changed", encoding="utf-8")

    def m_new_input(phase, run, root, files):
        (root / "tests/new_input.py").write_text("x = 1\n", encoding="utf-8")

    def m_plugin(phase, run, root, files):
        (root / "plugins").mkdir()
        (root / "plugins/x.py").write_text("x = 1\n", encoding="utf-8")

    def m_cli_stale(phase, run, root, files):
        files["cli"].write_text(
            'process.stdout.write(JSON.stringify({status:"stale"}));\n',
            encoding="utf-8",
        )

    def m_digest(phase, run, root, files):
        text = files["verification04"].read_text(encoding="utf-8")
        files["verification04"].write_text(
            text.replace("fixture", "other"), encoding="utf-8"
        )

    def m_duplicate_row(phase, run, root, files):
        def edit(v):
            subrows = v["cases"][0]["subrows"]
            subrows.append(dict(subrows[0]))

        mutate_json(files["ledger"], edit)

    def m_generation(phase, run, root, files):
        def edit(v):
            v["cases"][0]["subrows"][0]["python_input_generation"] = "python-input-x"

        mutate_json(files["ledger"], edit)

    def m_supersedes_path(phase, run, root, files):
        def edit(v):
            v["cases"][0]["subrows"][0]["supersedes"]["path"] = "06-05-evidence/x.json"

        mutate_json(files["ledger"], edit)

    def m_report(phase, run, root, files):
        build = read_json(files["build"])
        report = Path(build["final_release"]["final_dir"]) / "release-report.json"
        mutate_json(report, lambda v: v.update(extra=True))

    def m_environment(phase, run, root, files):
        mutate_json(run / "manifest.json", lambda v: v.pop("environment"))

    def m_card_duplicate(phase, run, root, files):
        uat = files["uat"]
        data = uat.read_bytes()
        uat.write_bytes(data + data[data.index(b"### ") :])

    def m_summary_removed(phase, run, root, files):
        uat = files["uat"]
        text = uat.read_bytes().decode("utf-8")
        uat.write_bytes(
            re.sub(r"本受入は必須108行[^\r\n]*\r\n", "", text).encode("utf-8")
        )

    return [
        ("remove_formal_provenance", m_remove_formal, MISSING),
        ("inspection_only_changed", m_inspection_only, None),
        ("matched_false", m_matched_false, None),
        ("stop_record_removed", m_remove_stop, None),
        ("inspection_removed", m_remove_inspection, None),
        ("harness_changed", m_change_startup, None),
        ("new_python_input", m_new_input, None),
        ("plugin_added", m_plugin, None),
        ("cli_stale", m_cli_stale, None),
        ("phase04_digest_changed", m_digest, None),
        ("ledger_duplicate_row", m_duplicate_row, None),
        ("python_input_generation_changed", m_generation, None),
        ("supersedes_path_changed", m_supersedes_path, None),
        ("release_report_changed", m_report, None),
        ("environment_removed", m_environment, None),
        ("uat_card_duplicate", m_card_duplicate, None),
        ("uat_summary_removed", m_summary_removed, None),
    ]


REAL_REJECT = {"remove_formal_provenance", "cli_stale", "uat_summary_removed"}


def run_mutations(base):
    done = []
    for label, edit, expect in mutation_table():
        modes = (True, False) if label in REAL_REJECT else (True,)
        for dry in modes:
            case = new_case(base, f"mut-{label}-{'dry' if dry else 'real'}")
            phase, filename = make_script(case)
            run = session_run(phase, filename)
            files = phase_files(phase)
            edit(phase, run, phase.parents[2], files)
            before = snapshot(case)
            result = run_recorder(case, phase, filename, dry=dry)
            if result.returncode == 0:
                fail(f"改変 {label} ({'dry' if dry else 'real'}) が受理された")
            if expect and expect not in result.stderr:
                fail(f"改変 {label}: stderr に {expect} がない: {result.stderr}")
            if snapshot(case) != before:
                fail(f"改変 {label} ({'dry' if dry else 'real'}) が tree を変更した")
        done.append(label)
    return done


def mode_e2e():
    base = Path(tempfile.mkdtemp(prefix="pf-m9j-"))
    try:
        positives = [
            positive(base, "script-nonv3", make_script, "final_dir"),
            positive(base, "script-v3", make_v3, "final_dir"),
            positive(base, "module-restored", make_module, "restored_final_dir"),
        ]
        rejected = run_mutations(base)
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print(json.dumps({"mode": "e2e", "positive": positives, "rejected": rejected}))


def listing(directory):
    return sorted(
        p.relative_to(directory).as_posix() for p in directory.rglob("*") if p.is_file()
    )


def mode_legacy():
    guarded = [
        PHASE / "06-MANUAL-EVIDENCE.json",
        PHASE / "06-UAT.md",
        PHASE / "06-05-evidence/PYTHON-INPUT-SUPERSESSION-20261106.json",
    ]
    before = {str(p): sha(p.read_bytes()) for p in guarded}
    names_before = listing(PHASE / "06-05-evidence")
    base = Path(tempfile.mkdtemp(prefix="pf-m9j-legacy-"))
    out = []
    try:
        for name in LEGACY_SESSIONS:
            # 復元拒否: 旧採取の raw から run を復元しても拒否される。
            case = new_case(base, name.removesuffix(".json"))
            phase = case / "repo" / PHASE_REL
            (phase / "06-05-evidence").mkdir(parents=True)
            for module in (
                RECORDER,
                "06-05-python-provenance.cjs",
                "06-05-w05c-evidence.cjs",
                "06-05-w05c-v3.cjs",
            ):
                shutil.copyfile(PHASE / module, phase / module)
            shutil.copyfile(
                PHASE / "06-05-evidence" / name, phase / "06-05-evidence" / name
            )
            session = read_json(PHASE / "06-05-evidence" / name)
            run = case / "repo" / session["run"]
            run.mkdir(parents=True)
            raw = PHASE / "06-05-evidence" / (name.removesuffix(".json") + "-raw")
            shutil.copyfile(raw / "run-manifest.json", run / "manifest.json")
            shutil.copyfile(raw / "run-inspection.json", run / "inspection.json")
            restored = run_recorder(case, phase, name, dry=True, env=dict(os.environ))
            if restored.returncode == 0 or MISSING not in restored.stderr:
                fail(f"{name}: 復元 run が {MISSING} で拒否されない: {restored.stderr}")
            # 実 repo: --dry-run のみ。拒否され、台帳等は不変。
            real = subprocess.run(  # noqa: S603 — 実recorderを --dry-run だけで起動する。
                [NODE, str(PHASE / RECORDER), name, "--dry-run"],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=60,
                check=False,
            )
            if real.returncode == 0:
                fail(f"{name}: 実 repo の dry-run が受理された")
            out.append(
                {
                    "session": name,
                    "restored_stderr": MISSING,
                    "real_exit": real.returncode,
                }
            )
    finally:
        shutil.rmtree(base, ignore_errors=True)
    after = {str(p): sha(p.read_bytes()) for p in guarded}
    if before != after or names_before != listing(PHASE / "06-05-evidence"):
        fail("実台帳・UAT・SUPERSESSION・evidence 一覧が変化した")
    print(json.dumps({"mode": "legacy", "sessions": out, "real_repo_unchanged": True}))


def git_show(path):
    return subprocess.run(  # noqa: S603 — gitのblobを読むだけ。
        [GIT, "show", f"{BASE}:{path}"],
        cwd=str(ROOT),
        capture_output=True,
        check=True,
    ).stdout


def git_out(*args):
    return subprocess.run(  # noqa: S603 — 読み取り専用のgit照会。
        [GIT, *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout


def test_names(text):
    return set(re.findall(r"^def (test_\w+)", text, re.M))


def mark_lines(text):
    return {
        ln.strip() for ln in text.splitlines() if ln.strip().startswith("@pytest.mark")
    }


def assert_count(text):
    return len(re.findall(r"^\s*assert\b", text, re.M))


def mode_static():
    source = (PHASE / RECORDER).read_text(encoding="utf-8")
    lines = [ln for ln in source.splitlines() if not ln.lstrip().startswith("//")]
    code = "\n".join(lines)
    for needle in (
        "require('./06-05-python-provenance.cjs')",
        "checkFormalProvenance",
        "resolveFinalReport",
        "selectEffectiveRow",
        "applyUatPass",
        "provenanceBasis",
    ):
        if needle not in code:
            fail(f"recorder に {needle} がない")
    if FORBIDDEN_DIRECT_READ in code or FORBIDDEN_LF_MARKER in code:
        fail("recorder に最終配布dirの直読みまたはLF前提の見出し連結が残っている")
    if "process.argv.length === (dryRun ? 4 : 3)" not in code:
        fail("recorder に引数数の検査がない")

    unchanged = [
        f"{PHASE_REL}/06-05-python-provenance.cjs",
        *(
            f"{PHASE_REL}/06-05-record-{n}.cjs"
            for n in (
                "w01-python",
                "w02-settings",
                "w03-python",
                "w04",
                "w05b",
                "w05c-exe",
                "w12a",
                "w12b",
                "w12c",
            )
        ),
        f"{PHASE_REL}/06-05-w05c-evidence.cjs",
        f"{PHASE_REL}/06-05-w05c-v3.cjs",
        f"{PHASE_REL}/06-05-w12a-driver.py",
        "tests/w05c_runner.py",
        "tests/w05c_evidence.py",
        "tests/test_w05c_exe_evidence.py",
        "tests/test_startup_windows.py",
        "tests/release_uat_support.py",
        f"{PHASE_REL}/06-MANUAL-EVIDENCE.json",
        f"{PHASE_REL}/06-UAT.md",
        f"{PHASE_REL}/06-05-evidence/PYTHON-INPUT-SUPERSESSION-20261106.json",
        f"{PHASE_REL}/06-BUILD-EVIDENCE.json",
    ]
    drivers = git_out(
        "ls-tree", "-r", "--name-only", BASE, f"{PHASE_REL}/06-05-drivers/"
    )
    unchanged += [p for p in drivers.splitlines() if p.endswith(".py")]
    for rel in unchanged:
        if sha((ROOT / rel).read_bytes()) != sha(git_show(rel)):
            fail(f"{rel} が {BASE} と一致しない")

    allowed_py = {
        "tests/test_w05c_evidence.py",
        "tests/test_w05c_runner.py",
        ".planning/quick/261115-m9j-phase06-w05c-quit-no-script-module-recor/"
        "261115-m9j-verify-w05c.py",
    }
    changed_py = set(git_out("diff", "--name-only", BASE, "--", "*.py").split())
    if not changed_py <= allowed_py or any(
        p.startswith("pagefolio/") for p in changed_py
    ):
        fail(f".py の変更範囲が想定外: {sorted(changed_py - allowed_py)}")
    if git_out("diff", "--name-only", BASE, "--", "pyproject.toml").strip():
        fail("pyproject.toml が変更されている")

    for rel in ("tests/test_w05c_evidence.py", "tests/test_w05c_runner.py"):
        old = git_show(rel).decode("utf-8")
        new = (ROOT / rel).read_text(encoding="utf-8")
        if test_names(old) != test_names(new):
            fail(f"{rel}: 試験関数名の集合が変わった")
        if mark_lines(old) != mark_lines(new):
            fail(f"{rel}: @pytest.mark 行の集合が変わった")
        if assert_count(new) < assert_count(old):
            fail(f"{rel}: assert の数が減った")
    print(
        json.dumps(
            {
                "mode": "static",
                "unchanged_files": len(unchanged),
                "py_changed": sorted(changed_py),
            }
        )
    )


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in {"e2e", "legacy", "static"}:
        fail("usage: 261115-m9j-verify-w05c.py <e2e|legacy|static>")
    if not NODE or not GIT:
        fail("node または git が見つからない")
    {"e2e": mode_e2e, "legacy": mode_legacy, "static": mode_static}[sys.argv[1]]()


if __name__ == "__main__":
    main()
