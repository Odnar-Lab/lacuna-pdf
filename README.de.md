<p align="center"><img src="docs/logo.png" alt="" width="128"></p>

<h1 align="center">Lacuna PDF</h1>

**Alles Alltägliche rund ums PDF.** Lesen, kommentieren, unterschreiben, schwärzen und Seiten ordnen, in einem eigenen Fenster auf deinem Rechner.

[English](README.md) · **Deutsch**

> Frühe Version. Arbeite mit Kopien und behalte deine Originale.

**[Handbuch](docs/Handbuch.md)**

## Was es kann
- Lesen, suchen, Notizen, Textmarker, Durchstreichen und Unterstreichen
- Unterschrift als Bild einsetzen (gezeichnet, getippt oder hochgeladen). Das ist **keine** qualifizierte elektronische Signatur.
- Formulare ausfüllen und Felder anlegen
- Seiten sortieren, drehen, löschen, einfügen und herauslösen
- Schwärzen: markieren und **mit dem Haken bestätigen**. Erst dann ist der Inhalt entfernt. „Speichern“ schreibt die Datei vollständig neu.

## Loslegen (Windows)
1. [Python 3](https://www.python.org/downloads/) installieren, falls es fehlt. Edge oder Chrome müssen vorhanden sein.
2. Die [neueste Version](https://github.com/Odnar-Lab/lacuna-pdf/releases/latest) herunterladen (**Source code (zip)**) und dorthin entpacken, wo das Programm bleiben darf.
3. `Installieren.cmd` doppelklicken. Danach steht „Lacuna PDF“ im Startmenü und auf dem Desktop. Zum Ausprobieren ohne Verknüpfungen genügt `Starten.cmd`.

Kein Konto, keine weiteren Pakete. Entfernen: beide Verknüpfungen, den entpackten Ordner und `%LOCALAPPDATA%\LacunaPDF` löschen (dort liegen auch gespeicherte Unterschriften).

## Datenschutz und Grenzen
- Das Fenster spricht nur mit einem kleinen Dienst auf deinem Rechner (127.0.0.1). Verbindungen nach außen sind für die Oberfläche gesperrt. Ein Klick auf einen Link in einem PDF kann eine Webseite öffnen.
- Gespeicherte Unterschriften und Stempel können unverschlüsselt im Profilordner `%LOCALAPPDATA%\LacunaPDF` liegen.
- Noch wenig erprobt: Formulare, Drucken, große und digital signierte Dateien.
- Noch nicht enthalten: Texterkennung, Verkleinern, Passwortschutz, Umwandeln.

## Aus derselben Werkstatt
- [Lacuna Notes](https://github.com/Odnar-Lab/lacuna-notes): Notizbuch in einem Ordner auf deinem Rechner
- [Lacuna Agent](https://github.com/Odnar-Lab/lacuna-agent): KI-Helfer, der lokal läuft

## Lizenz
MIT für den eigenen Code. Der PDF-Kern ist [EmbedPDF](https://github.com/embedpdf/embed-pdf-viewer) mit PDFium, siehe [THIRD-PARTY.md](THIRD-PARTY.md).
