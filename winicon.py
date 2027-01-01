"""Windows: scharfes Symbol in der Taskleiste.

Edge und Chrome nehmen fuer ein App-Fenster nur das kleine Seitensymbol (32 px) und vergroessern es. Deshalb bekommt das Fenster
die grosse Symboldatei als Eigenschaft mit (System.AppUserModel), dazu den Befehl, mit dem eine angeheftete Kachel neu startet.
"""
import ctypes
import sys
import threading
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ICON = ROOT / "app" / "favicon.ico"
TITLE = "Lacuna PDF"
CLASS = "Chrome_WidgetWin_1"  # Fenster aller Chromium-Browser
APP_ID = "LacunaPDF.Window"


def relaunch_command():
    pyw = Path(sys.executable).with_name("pythonw.exe")
    return f'"{pyw if pyw.is_file() else sys.executable}" -B "{ROOT / "start.py"}"'


def _windows() -> list:
    from ctypes import wintypes as W
    u = ctypes.WinDLL("user32")
    found = []

    @ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
    def check(h, _):
        title, cls = ctypes.create_unicode_buffer(64), ctypes.create_unicode_buffer(64)
        u.GetWindowTextW(h, title, 64)
        u.GetClassNameW(h, cls, 64)
        if u.IsWindowVisible(h) and title.value == TITLE and cls.value == CLASS:
            found.append(h)
        return True

    u.EnumWindows(check, 0)
    return found


def _set(hwnd) -> bool:
    from ctypes import wintypes as W

    class Guid(ctypes.Structure):
        _fields_ = [("b", ctypes.c_ubyte * 16)]

    class Key(ctypes.Structure):
        _fields_ = [("fmtid", Guid), ("pid", W.DWORD)]

    class Value(ctypes.Structure):           # PROPVARIANT mit Zeichenkette
        _fields_ = [("vt", W.WORD), ("reserved", W.WORD * 3), ("text", ctypes.c_wchar_p), ("pad", ctypes.c_void_p)]

    def guid(text):
        return Guid((ctypes.c_ubyte * 16)(*uuid.UUID(text).bytes_le))

    get_store = ctypes.WinDLL("shell32").SHGetPropertyStoreForWindow
    get_store.argtypes = [W.HWND, ctypes.POINTER(Guid), ctypes.POINTER(ctypes.c_void_p)]
    get_store.restype = ctypes.c_long
    store = ctypes.c_void_p()
    if get_store(hwnd, ctypes.byref(guid("886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99")), ctypes.byref(store)):
        return False
    table = ctypes.cast(ctypes.cast(store, ctypes.POINTER(ctypes.c_void_p))[0], ctypes.POINTER(ctypes.c_void_p))
    set_value = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.POINTER(Key), ctypes.POINTER(Value))(table[6])
    fmtid = guid("9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3")
    ok = True
    # 2 Startbefehl, 4 Name, 3 Symbol; die Kennung (5) zuletzt, erst sie lässt Windows die anderen übernehmen.
    for pid, text in ((2, relaunch_command()), (4, TITLE), (3, str(ICON) + ",0"), (5, APP_ID)):
        value = Value(31, (W.WORD * 3)(), text, None)
        ok = set_value(store, ctypes.byref(Key(fmtid, pid)), ctypes.byref(value)) == 0 and ok
    ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(table[2])(store)      # Release
    return ok


def _watch(timeout: float) -> None:
    try:
        ctypes.WinDLL("ole32").CoInitialize(None)
        end = time.time() + timeout
        done = set()
        while time.time() < end:                   # bis zum Ablauf: Ein älteres Fenster kann vor dem neuen gefunden werden
            for hwnd in set(_windows()) - done:
                if _set(hwnd):
                    done.add(hwnd)
            time.sleep(0.5)
    except Exception:      # noqa: BLE001 - ein Symbol darf den Start nie stören
        pass


def apply(timeout=15.0):
    """Wartet im Hintergrund auf das Programmfenster und gibt ihm das Symbol. Ausserhalb von Windows geschieht nichts."""
    if sys.platform == "win32" and ICON.is_file():
        threading.Thread(target=_watch, args=(timeout,), daemon=True).start()
