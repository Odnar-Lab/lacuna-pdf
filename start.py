"""Lacuna PDF: eigenes Fenster ohne Browserleisten, nur auf diesem Rechner, ohne Verbindung nach aussen.

Schliesst man das Fenster, endet auch der kleine Dienst dahinter.
"""
import http.server
import os
import shutil
import socket
import subprocess
import sys
import threading
import urllib.request
import webbrowser
from functools import partial
from pathlib import Path

PORT = 8791
URL = f"http://127.0.0.1:{PORT}/"
MARKER = "X-Lacuna-PDF"
CSP = ("default-src 'self'; script-src 'self' 'wasm-unsafe-eval' blob:; worker-src 'self' blob:; "
       "style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data: blob:; "
       "connect-src 'self' blob: data:; frame-src 'self' blob:")


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".wasm": "application/wasm"}

    def end_headers(self):
        self.send_header(MARKER, "1")
        self.send_header("Content-Security-Policy", CSP)
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):  # ohne Konsole (pythonw) gibt es nichts zu beschreiben
        pass


class Server(http.server.ThreadingHTTPServer):
    # Windows liesse sonst zwei Dienste auf demselben Port zu.
    allow_reuse_address = os.name != "nt"

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def find_browser():
    """Edge, Chrome oder Chromium: sie koennen eine Seite als eigenes Programmfenster zeigen."""
    if sys.platform == "win32":
        for env in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"):
            for rel in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"):
                exe = Path(os.environ.get(env, "")) / rel
                if exe.is_file():
                    return str(exe)
    elif sys.platform == "darwin":
        for base in (Path("/Applications"), Path.home() / "Applications"):
            for name in ("Microsoft Edge", "Google Chrome", "Chromium"):
                exe = base / f"{name}.app/Contents/MacOS/{name}"
                if exe.is_file():
                    return str(exe)
    names = ("msedge", "microsoft-edge", "microsoft-edge-stable", "google-chrome", "google-chrome-stable",
             "chrome", "chromium", "chromium-browser")
    return next(filter(None, map(shutil.which, names)), None)


def profile_home(exe):
    if os.environ.get("LACUNA_PDF_HOME"):
        return Path(os.environ["LACUNA_PDF_HOME"])
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA", Path.home())) / "LacunaPDF"
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/LacunaPDF"
    if exe.startswith("/snap/"):  # Snap-Programme duerfen nicht in versteckte Ordner schreiben
        return Path.home() / "snap/chromium/common/LacunaPDF"
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share") / "LacunaPDF"


def window_command(exe):
    return [exe, f"--app={URL}", f"--user-data-dir={profile_home(exe) / 'Fenster'}", "--window-size=1200,900",
            "--no-first-run", "--no-default-browser-check", "--disable-sync", "--disable-extensions"]


def already_running():
    """Antwortet auf dem Port wirklich Lacuna PDF und nicht ein fremdes Programm?"""
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(URL, timeout=3) as reply:
            return reply.headers.get(MARKER) == "1"
    except OSError:
        return False


if __name__ == "__main__":
    try:
        server = Server(("127.0.0.1", PORT), partial(Handler, directory=str(Path(__file__).parent / "app")))
    except OSError:  # laeuft schon: nur ein weiteres Fenster oeffnen
        server = None
        if not already_running():  # in ein fremdes Fenster soll niemand Dateien ziehen
            message = f"Port {PORT} ist von einem anderen Programm belegt. / Port {PORT} is used by another program."
            if sys.stderr is None:  # pythonw hat keine Konsole
                import ctypes
                ctypes.windll.user32.MessageBoxW(None, message, "Lacuna PDF", 0x30)
            sys.exit(message)
    if "--no-window" in sys.argv:
        if server:
            server.serve_forever()
        sys.exit()
    exe = find_browser()
    if exe:
        if server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
        sys.path.insert(0, str(Path(__file__).resolve().parent))  # das mitgelieferte Python sucht dort nicht von selbst
        import winicon
        winicon.apply()
        subprocess.run(window_command(exe))  # wartet, bis das Fenster geschlossen ist
    else:
        webbrowser.open(URL)
        if server:
            server.serve_forever()
