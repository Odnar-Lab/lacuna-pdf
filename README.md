<p align="center"><img src="docs/banner-en.png" alt="" width="420"></p>

<h1 align="center">Lacuna PDF</h1>

**The everyday things you do with PDFs.** Read, comment, sign, redact and arrange pages in a window of its own, on your computer.

**English** · [Deutsch](README.de.md)

> Early version. Work on copies and keep your originals. The interface is available in English and German.

**[Website](https://odnar-lab.github.io/lacuna-pdf/)** · **[Manual](docs/Manual.md)**

## What it does
- Read, search, notes, highlighter pen, strikeout and underline
- Place a signature image (drawn, typed or uploaded). This is **not** a qualified electronic signature.
- Fill in forms and create fields
- Reorder, rotate, delete, insert and extract pages
- Redact: mark, then **confirm with the tick**. Only then is the content removed. “Speichern” (save) rewrites the whole file.

## Get started

You need Edge, Chrome or Chromium. **Windows:** download `Lacuna-PDF-…-Windows.zip` from the [latest release](https://github.com/Odnar-Lab/lacuna-pdf/releases/latest); it brings its own Python. **macOS and Linux:** you need [Python](https://www.python.org/downloads/) 3.10 or newer; download **Source code (zip)**. Unpack it where the program may stay, and run the installer:

| System | Install | Afterwards |
|---|---|---|
| Windows | `Installieren.cmd` | "Lacuna PDF" in the Start menu and on the desktop |
| macOS | `Installieren.command` | App in your Applications folder and on the desktop |
| Linux | `sh installieren.sh` | Entry in the application menu and on the desktop |

To try it without shortcuts, run `Starten.cmd`, `start.command` or `start.sh`.

Lacuna PDF is built on Windows. **macOS and Linux have not been tried yet.** If macOS blocks the file the first time, allow it under System Settings → Privacy & Security. Without Edge, Chrome or Chromium the page opens in your normal browser.

No account, no further packages. To remove it, delete the shortcuts, the unpacked folder and the profile folder (saved signatures are stored there too): `%LOCALAPPDATA%\LacunaPDF` (Windows), `~/Library/Application Support/LacunaPDF` (macOS), `~/.local/share/LacunaPDF` or `~/snap/chromium/common/LacunaPDF` (Linux).

## Privacy and limits
- The window only talks to a small service on your own computer (127.0.0.1). The interface is blocked from connecting anywhere else. Clicking a link inside a PDF can open a web page.
- Saved signatures and stamps may be kept unencrypted in the profile folder (paths above).
- Little tested so far: forms, printing, large and digitally signed files.
- Not included yet: text recognition, compression, password protection, conversion.

## From the same workshop
- [Lacuna Notes](https://github.com/Odnar-Lab/lacuna-notes): a notebook in a folder on your computer
- [Lacuna Agent](https://github.com/Odnar-Lab/lacuna-agent): an AI helper that runs locally

## Licence
MIT for our own code. The PDF core is [EmbedPDF](https://github.com/embedpdf/embed-pdf-viewer) with PDFium, see [THIRD-PARTY.md](THIRD-PARTY.md).
