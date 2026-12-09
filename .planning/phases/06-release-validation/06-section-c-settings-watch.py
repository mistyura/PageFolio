"""区分C: 隔離 copy の設定ファイルの有無を独立に監視して記録する。

X01〜X05 の「起動安定まで設定が無い」「保存試行の有無」などを、
画面の点観測ではなく時系列で外部観測するための補助。
起動前に別のシェル実行（バックグラウンド）で開始し、回収後に
<run>/watch-stop.flag を作って終了させる。

使い方（作業ツリー直下で実行）:
    .venv/Scripts/python.exe -u
        .planning/phases/06-release-validation/06-section-c-settings-watch.py <run>

出力:
    <run>/evidence/settings-watch.jsonl
        watch-start / 状態変化ごとの state / watch-stop
        （state は settings・tmp の有無と、存在時の SHA-256）
"""

import datetime
import hashlib
import json
import sys
import time
from pathlib import Path

INTERVAL_S = 0.1
SETTINGS_NAME = "pagefolio_settings.json"


def _now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    run = Path(argv[1])
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    copy = Path(manifest["copy"])
    settings = copy / SETTINGS_NAME
    tmp = copy / (SETTINGS_NAME + ".tmp")
    out = run / "evidence" / "settings-watch.jsonl"
    stop_flag = run / "watch-stop.flag"
    last = None
    with out.open("a", encoding="utf-8") as stream:

        def emit(record):
            stream.write(json.dumps(record) + "\n")
            stream.flush()

        emit(
            {
                "event": "watch-start",
                "at": _now(),
                "mono": time.monotonic(),
                "path": str(settings),
                "interval_s": INTERVAL_S,
            }
        )
        while not stop_flag.exists():
            state = (settings.exists(), tmp.exists())
            if state != last:
                record = {
                    "event": "state",
                    "at": _now(),
                    "mono": time.monotonic(),
                    "settings_exists": state[0],
                    "tmp_exists": state[1],
                }
                if state[0]:
                    try:
                        record["sha256"] = hashlib.sha256(
                            settings.read_bytes()
                        ).hexdigest()
                    except Exception as e:
                        record["read_error"] = repr(e)
                emit(record)
                last = state
            time.sleep(INTERVAL_S)
        emit(
            {
                "event": "watch-stop",
                "at": _now(),
                "mono": time.monotonic(),
                "settings_exists": settings.exists(),
            }
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
