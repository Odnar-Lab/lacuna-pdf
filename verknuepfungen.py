"""Legt Verknuepfungen mit Symbol an, damit Lacuna PDF wie ein normales Programm startet.

Windows: Startmenue und Desktop. macOS: kleines App-Paket in "Programme" des Benutzers und auf dem Schreibtisch.
Linux: Anwendungsmenue und Schreibtisch.
"""
import os
import plistlib
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "Lacuna PDF"

PS = ("$ErrorActionPreference='Stop';$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:LP_LNK);"
      "$s.TargetPath=$env:LP_TARGET;$s.Arguments=$env:LP_ARGS;$s.WorkingDirectory=$env:LP_WD;"
      "$s.IconLocation=$env:LP_ICON+',0';$s.Description='PDF';$s.Save()")


def desktop():
    """Der wirkliche Desktop: Bei OneDrive liegt er nicht unter dem Benutzerordner."""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as k:
            path = Path(os.path.expandvars(winreg.QueryValueEx(k, "Desktop")[0]))
        if path.is_dir():
            return path
    except OSError:
        pass
    return Path.home() / "Desktop"


def linux_desktop():
    """Schreibtischordner laut user-dirs.dirs (deutsch meist "Schreibtisch"), sonst ~/Desktop."""
    config = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "user-dirs.dirs"
    try:
        for line in config.read_text(encoding="utf-8").splitlines():
            name, _, value = line.strip().partition("=")
            path = Path(value.strip().strip('"').replace("$HOME", str(Path.home())))
            if name == "XDG_DESKTOP_DIR" and value and path.is_absolute() and path != Path.home():
                return path
    except OSError:
        pass
    return Path.home() / "Desktop"


def targets():
    """Erst Startmenue bzw. Anwendungsmenue, dann Schreibtisch."""
    if sys.platform == "win32":
        name = NAME + ".lnk"
    elif sys.platform == "darwin":
        name = NAME + ".app"
    else:
        name = "lacuna-pdf.desktop"
    forced = os.environ.get("LACUNA_PDF_SHORTCUT_DIR")  # nur fuer Tests
    if forced:
        return [Path(forced) / "menu" / name, Path(forced) / "desktop" / name]
    if sys.platform == "win32":
        return [Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs" / name, desktop() / name]
    if sys.platform == "darwin":
        return [Path.home() / "Applications" / name, Path.home() / "Desktop" / name]
    data = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share")
    return [data / "applications" / name, linux_desktop() / name]


def windows(path):
    pyw = Path(sys.executable).with_name("pythonw.exe")  # ohne Konsolenfenster
    env = dict(os.environ, LP_LNK=str(path), LP_TARGET=str(pyw if pyw.is_file() else sys.executable),
               LP_ARGS=f'-B "{ROOT / "start.py"}"', LP_WD=str(ROOT), LP_ICON=str(ROOT / "app" / "favicon.ico"))
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", PS], env=env,
                       capture_output=True, timeout=60)
    if r.returncode != 0 or not path.is_file():
        sys.exit(r.stderr.decode(errors="replace").strip()[:300] or f"Nicht angelegt: {path}")


def linux(path):
    def quote(s):
        for a in ('\\', '"', "`", "$"):
            s = s.replace(a, "\\" + a)
        return '"' + s + '"'
    path.write_text("\n".join(["[Desktop Entry]", "Type=Application", "Name=" + NAME, "Comment=PDF",
                               f"Exec={quote(sys.executable)} -B {quote(str(ROOT / 'start.py'))}", f"Path={ROOT}",
                               f"Icon={ROOT / 'app' / 'icon.png'}", "Terminal=false", "Categories=Office;"]) + "\n",
                    encoding="utf-8")
    path.chmod(0o755)
    if path.parent == linux_desktop() and shutil.which("gio"):
        subprocess.run(["gio", "set", str(path), "metadata::trusted", "true"], capture_output=True, timeout=10)


def mac(path):
    macos, resources = path / "Contents/MacOS", path / "Contents/Resources"
    macos.mkdir(parents=True, exist_ok=True)
    resources.mkdir(parents=True, exist_ok=True)

    def quote(s):
        return "'" + str(s).replace("'", "'\\''") + "'"
    script = macos / "LacunaPDF"
    script.write_text(f"#!/bin/sh\ncd {quote(ROOT)} || exit 1\nexec {quote(sys.executable)} -B start.py\n", encoding="utf-8")
    script.chmod(0o755)
    png = (ROOT / "app" / "icon.png").read_bytes()
    kind = {128: b"ic07", 256: b"ic08", 512: b"ic09"}[struct.unpack(">I", png[16:20])[0]]
    body = kind + struct.pack(">I", len(png) + 8) + png
    (resources / "LacunaPDF.icns").write_bytes(b"icns" + struct.pack(">I", len(body) + 8) + body)
    with open(path / "Contents/Info.plist", "wb") as f:
        plistlib.dump({"CFBundleName": NAME, "CFBundleIdentifier": "org.lacuna-pdf.app", "CFBundleExecutable": "LacunaPDF",
                       "CFBundleIconFile": "LacunaPDF", "CFBundlePackageType": "APPL", "CFBundleVersion": "1"}, f)


def create():
    make = windows if sys.platform == "win32" else mac if sys.platform == "darwin" else linux
    for path in targets():
        path.parent.mkdir(parents=True, exist_ok=True)
        make(path)
        print(path)


if __name__ == "__main__":
    create()
