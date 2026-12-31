<p align="center"><img src="docs/logo.png" alt="" width="128"></p>

<h1 align="center">Lacuna PDF</h1>

**The everyday things you do with PDFs.** Read, comment, sign, redact and arrange pages in a window of its own, on your computer.

**English** · [Deutsch](README.de.md)

> Early version. Work on copies and keep your originals. The interface is German for now.

**[Manual](docs/Manual.md)**

## What it does
- Read, search, notes, highlighter pen, strikeout and underline
- Place a signature image (drawn, typed or uploaded). This is **not** a qualified electronic signature.
- Fill in forms and create fields
- Reorder, rotate, delete, insert and extract pages
- Redact: mark, then **confirm with the tick**. Only then is the content removed. “Speichern” (save) rewrites the whole file.

## Get started (Windows)
1. Install [Python 3](https://www.python.org/downloads/) if it is missing. Edge or Chrome is required.
2. Click **Code → Download ZIP** above and unpack it.
3. Double-click `Starten.cmd`.

No account, no further packages.

## Privacy and limits
- The window only talks to a small service on your own computer (127.0.0.1). The interface is blocked from connecting anywhere else. Clicking a link inside a PDF can open a web page.
- Saved signatures and stamps may be kept unencrypted in the profile folder `%LOCALAPPDATA%\LacunaPDF`.
- Little tested so far: forms, printing, large and digitally signed files.
- Not included yet: text recognition, compression, password protection, conversion.

## From the same workshop
- [Lacuna Notes](https://github.com/Odnar-Lab/lacuna-notes): a notebook in a folder on your computer
- [Lacuna Agent](https://github.com/Odnar-Lab/lacuna-agent): an AI helper that runs locally

## Licence
MIT for our own code. The PDF core is [EmbedPDF](https://github.com/embedpdf/embed-pdf-viewer) with PDFium, see [THIRD-PARTY.md](THIRD-PARTY.md).
