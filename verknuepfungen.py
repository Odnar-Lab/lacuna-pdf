"""Legt Verknuepfungen mit Symbol im Startmenue und auf dem Desktop an. Nur Windows, sonst wird nichts veraendert."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "Lacuna PDF.lnk"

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


def targets():
    forced = os.environ.get("LACUNA_PDF_SHORTCUT_DIR")  # nur fuer Tests
    if forced:
        return [Path(forced) / "menu" / NAME, Path(forced) / "desktop" / NAME]
    return [Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs" / NAME, desktop() / NAME]


def create():
    pyw = Path(sys.executable).with_name("pythonw.exe")  # ohne Konsolenfenster
    for path in targets():
        path.parent.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, LP_LNK=str(path), LP_TARGET=str(pyw if pyw.is_file() else sys.executable),
                   LP_ARGS=f'-B "{ROOT / "start.py"}"', LP_WD=str(ROOT), LP_ICON=str(ROOT / "app" / "favicon.ico"))
        r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", PS], env=env,
                           capture_output=True, timeout=60)
        if r.returncode != 0 or not path.is_file():
            sys.exit(r.stderr.decode(errors="replace").strip()[:300] or f"Nicht angelegt: {path}")
        print(path)


if __name__ == "__main__":
    create()
