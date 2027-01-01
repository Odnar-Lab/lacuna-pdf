"""Baut das Windows-Paket mit eigenem Python: python paket-windows.py <embed-zip> <ziel.zip>

Das Python kommt unveraendert von python.org. Ein anderes als das hier genannte wird abgelehnt.
"""
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = "python-3.14.11-embed-amd64.zip"
SHA256 = "52b9775fe08eb7344068fb2ea161482cd78fdccbbe921603271cd60aaaec5964"

embed, target = map(Path, sys.argv[1:3])
if hashlib.sha256(embed.read_bytes()).hexdigest() != SHA256:
    sys.exit(f"Pruefsumme passt nicht, erwartet wird {PYTHON} von python.org.")
files = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True).stdout.decode().split("\0")
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
    for name in filter(None, files):
        out.write(ROOT / name, f"Lacuna-PDF/{name}")
    with zipfile.ZipFile(embed) as python:
        for name in python.namelist():
            out.writestr(f"Lacuna-PDF/python/{name}", python.read(name))
print(target, target.stat().st_size)
