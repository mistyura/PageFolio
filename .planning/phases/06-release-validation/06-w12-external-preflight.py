"""W12b/c の外部観測用。GUI・録画を起動せず、配布物を照合する。"""

import argparse
import json
import runpy
from pathlib import Path

PHASE = Path(__file__).resolve().parent


def read(name):
    return json.loads((PHASE / name).read_text(encoding="utf-8"))


def observation_rows(ledger, drivers):
    rows = {}
    for case in ledger["cases"]:
        if case["id"] not in drivers:
            continue
        for row in case["subrows"]:
            case_id, condition = row["card"].split("/", 1)
            if case_id != case["id"] or row["card"] in rows:
                raise ValueError(f"カードIDが不正: {row['card']}")
            primary, secondary, *_ = drivers[case_id][condition]
            if case["id"] == "W12c":
                if secondary == "python":
                    continue
                route, primary, secondary = primary, "final", "final"
            else:
                if secondary in {"script", "module"}:
                    continue
                route = "driver"
            if (
                "api_return" not in row["required_observations"]
                or row["generation"] != 5
            ):
                raise ValueError(f"対象世代または必要観測が不一致: {row['card']}")
            rows[row["card"]] = {
                "primary": primary,
                "secondary": secondary,
                "route": route,
                "status": row["status"],
            }
    if len(rows) != 9:
        raise ValueError(f"世代5のEXE二次は9行。検出件数: {len(rows)}")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", help="1行だけ照合する完全なカードID")
    parser.add_argument(
        "--prepare-peer", action="store_true", help="予行用の隔離コピーを作成する"
    )
    args = parser.parse_args()
    if args.prepare_peer and not args.row:
        parser.error("--prepare-peer には --row が必要です")
    driver = runpy.run_path(str(PHASE / "06-05-w12c-driver.py"))
    mixed_driver = driver["base"]
    support = mixed_driver.support
    ledger = read("06-MANUAL-EVIDENCE.json")
    rows = observation_rows(ledger, {"W12b": mixed_driver.ROWS, "W12c": driver["ROWS"]})
    if args.row:
        if args.row not in rows or rows[args.row]["status"] != "not-run":
            parser.error("対象は未実施のW12b/c EXE二次行です")
        rows = {args.row: rows[args.row]}
    build = read("06-BUILD-EVIDENCE.json")
    final = build["final_release"]
    source = Path(
        final.get("loss_incident", {}).get("restored_final_dir") or final["final_dir"]
    )
    info = support.read_distribution(source)
    if (
        build["generation"] != 5
        or any(
            info[key] != ledger["target"][key]
            for key in ("exe_sha256", "tree_sha256", "version")
        )
        or info["run_id"] != ledger["target"]["final_run_id"]
        or any(info[key] != final[key] for key in ("exe_sha256", "tree_sha256"))
    ):
        raise ValueError("保管配布物と世代5のbuild記録・台帳が不一致")
    report = {
        "phase04": mixed_driver.windows._formal_parent_gate()["status"],
        "release": {
            key: info[key] for key in ("run_id", "version", "exe_sha256", "tree_sha256")
        },
        "rows": rows,
    }
    if any("tracer" in (row["primary"], row["secondary"]) for row in rows.values()):
        tracer = mixed_driver.tracer_contract()
        report["tracer"] = {
            key: tracer[key] for key in ("run_id", "version", "exe_sha256")
        }
        if args.row and rows[args.row]["secondary"] == "tracer":
            source = Path(tracer["retained_path"])
    if args.prepare_peer:
        secondary = rows[args.row]["secondary"]
        role = {
            "tracer": "technical-tracer-real-exe",
            "copy": "same-version-copy",
            "final": "final-release-candidate",
        }[secondary]
        manifest = support.prepare(
            source,
            args.row.split("/")[0],
            role=role,
            overlays={support.SETTINGS_NAME: None},
        )
        expected = report["tracer"] if secondary == "tracer" else report["release"]
        origin = manifest["source"]
        if (
            origin["exe_sha256"] != expected["exe_sha256"]
            or origin["report_run_id"] != expected["run_id"]
            or origin["version"] != expected["version"]
            or (secondary != "tracer" and origin["tree_sha256"] != info["tree_sha256"])
        ):
            raise ValueError(f"隔離コピーの元配布物が照合後に変化: {manifest['run']}")
        report["pilot"] = {
            "row": args.row,
            "run": manifest["run"],
            "image": str(Path(manifest["copy"]) / "PageFolio.exe"),
            "command_line_filter": str(Path(manifest["copy"]) / "PageFolio.exe"),
            "trace_directory": str(Path(manifest["run"]) / "evidence"),
        }
        plan = Path(manifest["run"]) / "evidence/w12-observation-plan.json"
        with plan.open("x", encoding="utf-8") as out:
            json.dump(report, out, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
