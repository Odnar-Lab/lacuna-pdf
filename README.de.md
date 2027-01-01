<p align="center"><img src="docs/banner-de.png" alt="" width="420"></p>

<h1 align="center">Lacuna PDF</h1>

**Alles Alltägliche rund ums PDF.** Lesen, kommentieren, unterschreiben, schwärzen und Seiten ordnen, in einem eigenen Fenster auf deinem Rechner.

[English](README.md) · **Deutsch**

> Frühe Version. Arbeite mit Kopien und behalte deine Originale.

**[Projektseite](https://odnar-lab.github.io/lacuna-pdf/)** · **[Handbuch](docs/Handbuch.md)**

## Was es kann
- Lesen, suchen, Notizen, Textmarker, Durchstreichen und Unterstreichen
- Unterschrift als Bild einsetzen (gezeichnet, getippt oder hochgeladen). Das ist **keine** qualifizierte elektronische Signatur.
- Formulare ausfüllen und Felder anlegen
- Seiten sortieren, drehen, löschen, einfügen und herauslösen
- Schwärzen: markieren und **mit dem Haken bestätigen**. Erst dann ist der Inhalt entfernt. „Speichern“ schreibt die Datei vollständig neu.

## Loslegen

Du brauchst Edge, Chrome oder Chromium. **Windows:** Lade `Lacuna-PDF-…-Windows.zip` aus der [neuesten Version](https://github.com/Odnar-Lab/lacuna-pdf/releases/latest); Python ist schon dabei. **macOS und Linux:** Du brauchst [Python](https://www.python.org/downloads/) ab Version 3.10; lade **Source code (zip)**. Entpacke die Datei dorthin, wo das Programm bleiben darf, und starte die Installation:

| System | Installieren | Danach |
|---|---|---|
| Windows | `Installieren.cmd` | „Lacuna PDF“ im Startmenü und auf dem Desktop |
| macOS | `Installieren.command` | App in deinem Programme-Ordner und auf dem Schreibtisch |
| Linux | `sh installieren.sh` | Eintrag im Anwendungsmenü und auf dem Schreibtisch |

Zum Ausprobieren ohne Verknüpfungen startest du `Starten.cmd`, `start.command` oder `start.sh`.

Lacuna PDF entsteht unter Windows. **macOS und Linux sind noch nicht ausprobiert.** Sperrt macOS die Datei beim ersten Start, erlaube sie unter Systemeinstellungen → Datenschutz & Sicherheit. Ohne Edge, Chrome oder Chromium öffnet sich die Seite im normalen Browser.

Kein Konto, keine weiteren Pakete. Entfernen: die Verknüpfungen, den entpackten Ordner und den Profilordner löschen (dort liegen auch gespeicherte Unterschriften): `%LOCALAPPDATA%\LacunaPDF` (Windows), `~/Library/Application Support/LacunaPDF` (macOS), `~/.local/share/LacunaPDF` oder `~/snap/chromium/common/LacunaPDF` (Linux).

## Datenschutz und Grenzen
- Das Fenster spricht nur mit einem kleinen Dienst auf deinem Rechner (127.0.0.1). Verbindungen nach außen sind für die Oberfläche gesperrt. Ein Klick auf einen Link in einem PDF kann eine Webseite öffnen.
- Gespeicherte Unterschriften und Stempel können unverschlüsselt im Profilordner liegen (Pfade oben).
- Noch wenig erprobt: Formulare, Drucken, große und digital signierte Dateien.
- Noch nicht enthalten: Texterkennung, Verkleinern, Passwortschutz, Umwandeln.

## Aus derselben Werkstatt
- [Lacuna Notes](https://github.com/Odnar-Lab/lacuna-notes): Notizbuch in einem Ordner auf deinem Rechner
- [Lacuna Agent](https://github.com/Odnar-Lab/lacuna-agent): KI-Helfer, der lokal läuft

## Lizenz
MIT für den eigenen Code. Der PDF-Kern ist [EmbedPDF](https://github.com/embedpdf/embed-pdf-viewer) mit PDFium, siehe [THIRD-PARTY.md](THIRD-PARTY.md).
