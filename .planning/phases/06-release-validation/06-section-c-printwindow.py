"""区分C: 所有プロセスの可視ウィンドウを PrintWindow で画像として取得する。

Computer Use が使えない環境で、画面の機械観測の原本を残すための補助。
前面に別ウィンドウが重なっていても、対象ウィンドウ単体を取得できる
（PW_RENDERFULLCONTENT）。

使い方（作業ツリー直下で実行）:
    .venv/Scripts/python.exe
        .planning/phases/06-release-validation/06-section-c-printwindow.py
        <run> <pid> <prefix>

出力:
    <run>/evidence/<prefix>-<n>.png   可視ウィンドウごとの画像
    <run>/evidence/<prefix>.json      取得時刻・HWND・タイトル・矩形・画像の SHA-256

recorder（06-section-c-record.cjs）は画像を直接の根拠にできないため、
機械観察の artifact には <prefix>.json を指定する。
"""

import ctypes
import datetime
import hashlib
import json
import sys
from ctypes import wintypes
from pathlib import Path

from PIL import Image

PW_RENDERFULLCONTENT = 2
MIN_SIZE = 50


class _BitmapInfoHeader(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD),
        ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG),
        ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD),
        ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD),
        ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG),
        ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD),
    ]


def _visible_windows(user32, pid):
    found = []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def callback(hwnd, _lparam):
        owner = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(owner))
        if owner.value == pid and user32.IsWindowVisible(hwnd):
            found.append(hwnd)
        return True

    user32.EnumWindows(callback, 0)
    return found


def _capture(user32, gdi32, hwnd):
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    width, height = rect.right - rect.left, rect.bottom - rect.top
    if width < MIN_SIZE or height < MIN_SIZE:
        return None
    length = user32.GetWindowTextLengthW(hwnd)
    title = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, title, length + 1)
    window_dc = user32.GetWindowDC(hwnd)
    memory_dc = gdi32.CreateCompatibleDC(window_dc)
    bitmap = gdi32.CreateCompatibleBitmap(window_dc, width, height)
    try:
        gdi32.SelectObject(memory_dc, bitmap)
        ok = user32.PrintWindow(hwnd, memory_dc, PW_RENDERFULLCONTENT)
        header = _BitmapInfoHeader(
            ctypes.sizeof(_BitmapInfoHeader), width, -height, 1, 32, 0, 0, 0, 0, 0, 0
        )
        buffer = ctypes.create_string_buffer(width * height * 4)
        gdi32.GetDIBits(memory_dc, bitmap, 0, height, buffer, ctypes.byref(header), 0)
        image = Image.frombuffer("RGB", (width, height), buffer, "raw", "BGRX", 0, 1)
    finally:
        gdi32.DeleteObject(bitmap)
        gdi32.DeleteDC(memory_dc)
        user32.ReleaseDC(hwnd, window_dc)
    return {
        "hwnd": hwnd,
        "title": title.value,
        "rect": [rect.left, rect.top, rect.right, rect.bottom],
        "printwindow_ok": ok,
        "image": image,
    }


def main(argv):
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    run, pid, prefix = Path(argv[1]), int(argv[2]), argv[3]
    user32 = ctypes.windll.user32
    gdi32 = ctypes.windll.gdi32
    user32.SetProcessDPIAware()
    evidence = run / "evidence"
    windows = []
    for index, hwnd in enumerate(_visible_windows(user32, pid)):
        shot = _capture(user32, gdi32, hwnd)
        if shot is None:
            continue
        path = evidence / f"{prefix}-{index}.png"
        shot.pop("image").save(path)
        shot["file"] = path.name
        shot["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        windows.append(shot)
    record = {
        "at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "pid": pid,
        "method": "PrintWindow(PW_RENDERFULLCONTENT)",
        "windows": windows,
    }
    text = json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    (evidence / f"{prefix}.json").write_text(text, encoding="utf-8")
    print(json.dumps(record, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
