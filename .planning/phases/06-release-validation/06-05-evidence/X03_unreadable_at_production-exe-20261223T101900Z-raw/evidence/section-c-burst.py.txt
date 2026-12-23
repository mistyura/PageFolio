"""区分C: 起動前から製品プロセスの出現を待ち、0.5秒間隔で前面ウィンドウと
所有ウィンドウの PrintWindow 画像を記録する（通知の初期表示と入力先の外部観測）。

使い方（作業ツリー直下）:
    .venv/Scripts/python.exe -u <this> <run> <prefix> [seconds]
停止: 指定秒数経過、または <run>/<prefix>-stop.flag

出力:
    <run>/evidence/<prefix>.jsonl
        各フレームの時刻・前面ウィンドウ(HWND/PID)・所有ウィンドウ一覧と画像 sha。
        前面が製品外のときはウィンドウ名を記録しない（私的情報のため）
    <run>/evidence/<prefix>-f<frame>-w<i>.png
        直前と内容が変わった画像のみ保存
"""

import ctypes
import datetime
import hashlib
import importlib.util
import json
import sys
import time
from ctypes import wintypes
from pathlib import Path

INTERVAL_S = 0.5
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000


def _now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _load_pw():
    path = Path(".planning/phases/06-release-validation/06-section-c-printwindow.py")
    spec = importlib.util.spec_from_file_location("section_c_pw", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _image_path(kernel32, pid):
    handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not handle:
        return None
    try:
        size = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(1024)
        if kernel32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(size)):
            return buf.value
        return None
    finally:
        kernel32.CloseHandle(handle)


def _find_pids(psapi, kernel32, exe):
    arr = (wintypes.DWORD * 4096)()
    needed = wintypes.DWORD()
    psapi.EnumProcesses(arr, ctypes.sizeof(arr), ctypes.byref(needed))
    count = needed.value // ctypes.sizeof(wintypes.DWORD)
    target = str(exe).lower()
    found = []
    for pid in arr[:count]:
        if not pid:
            continue
        path = _image_path(kernel32, pid)
        if path and path.lower() == target:
            found.append(int(pid))
    return found


def _window_info(user32, hwnd):
    if not hwnd:
        return {"hwnd": 0, "pid": 0, "title": ""}
    owner = wintypes.DWORD()
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(owner))
    length = user32.GetWindowTextLengthW(hwnd)
    title = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, title, length + 1)
    return {"hwnd": int(hwnd), "pid": owner.value, "title": title.value}


def main(argv):
    if len(argv) not in (3, 4):
        print(__doc__, file=sys.stderr)
        return 2
    run, prefix = Path(argv[1]), argv[2]
    seconds = float(argv[3]) if len(argv) == 4 else 60.0
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    exe = Path(manifest["copy"]) / "PageFolio.exe"
    pw = _load_pw()
    user32 = ctypes.windll.user32
    gdi32 = ctypes.windll.gdi32
    kernel32 = ctypes.windll.kernel32
    psapi = ctypes.windll.psapi
    user32.GetForegroundWindow.restype = wintypes.HWND
    user32.SetProcessDPIAware()
    evidence = run / "evidence"
    out = evidence / f"{prefix}.jsonl"
    flag = run / f"{prefix}-stop.flag"
    last_sha = {}
    deadline = time.monotonic() + seconds
    frame = 0
    with out.open("a", encoding="utf-8") as stream:
        stream.write(
            json.dumps(
                {
                    "event": "burst-start",
                    "at": _now(),
                    "exe": str(exe),
                    "interval_s": INTERVAL_S,
                    "seconds": seconds,
                },
                ensure_ascii=False,
            )
            + "\n"
        )
        stream.flush()
        while time.monotonic() < deadline and not flag.exists():
            started = time.monotonic()
            pids = _find_pids(psapi, kernel32, exe)
            fg = _window_info(user32, user32.GetForegroundWindow())
            if fg["pid"] not in pids:  # 製品外のウィンドウ名は記録しない（私的情報）
                fg["title"] = "<製品外>" if fg["hwnd"] else ""
            windows = []
            for pid in pids:
                for index, hwnd in enumerate(pw._visible_windows(user32, pid)):
                    shot = pw._capture(user32, gdi32, hwnd)
                    if shot is None:
                        continue
                    image = shot.pop("image")
                    digest = hashlib.sha256(image.tobytes()).hexdigest()
                    shot["pixels_sha256"] = digest
                    shot["pid"] = pid
                    if last_sha.get(hwnd) != digest:
                        path = evidence / f"{prefix}-f{frame:03d}-w{index}.png"
                        image.save(path)
                        shot["file"] = path.name
                        saved = path.read_bytes()
                        shot["file_sha256"] = hashlib.sha256(saved).hexdigest()
                        last_sha[hwnd] = digest
                    windows.append(shot)
            record = {
                "event": "frame",
                "frame": frame,
                "at": _now(),
                "pids": pids,
                "foreground": fg,
                "windows": windows,
            }
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
            stream.flush()
            frame += 1
            time.sleep(max(0.0, INTERVAL_S - (time.monotonic() - started)))
        stream.write(
            json.dumps(
                {
                    "event": "burst-stop",
                    "at": _now(),
                    "frames": frame,
                    "by_flag": flag.exists(),
                },
                ensure_ascii=False,
            )
            + "\n"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
