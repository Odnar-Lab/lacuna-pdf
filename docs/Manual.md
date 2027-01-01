# Lacuna PDF – Manual

Lacuna PDF is for the everyday things you do with PDF files: reading, adding remarks, signing, filling in a form, arranging pages and redacting confidential passages. Everything happens in a window of its own on your computer. Your files are not uploaded anywhere. The interface follows your system language: German on German systems, otherwise English.

## Install and start

Unpack the download to a place where the program may stay. On Windows double-click `Installieren.cmd`, on macOS `Installieren.command`, on Linux run `sh installieren.sh`. Lacuna PDF then appears in the Start menu and on the desktop. macOS and Linux have not been tried yet.

At the start you see an almost empty page. Drag a PDF into the window or click **Open PDF**. To try things safely first, use the sample page (**View sample page**). All pictures in this manual were made with it.

![The start screen](../app/handbuch/start.jpg)
*The start screen*

## The window

At the top you choose what you want to do: **View**, **Annotate**, **Insert**, **Form** or **Redact**. The matching tools appear below. On the left are the sidebar, zoom, hand and arrow, on the right search, the comment list, **save** (floppy disk) and **open**.

![The toolbar in view mode](../app/handbuch/ansicht.jpg)
*The toolbar in view mode*

The **hand** moves the page, the **arrow** selects text and items. To put a tool away, press **Esc**.

## Comment and highlight

**Annotate** holds everything that leaves a trace in a document. You will mostly want the **highlighter**: choose it and drag across the line. Nearly straight strokes are straightened. Because you draw freely, it also works on scanned pages.

When you place a **note**, the comment column opens on the right. Write your text and send it with the small arrow.

![A highlighted sentence](../app/handbuch/textmarker.jpg)
*A highlighted sentence*

The icons from left to right:

| | |
|---|---|
| **Note** | pin a speech bubble somewhere |
| **Strike out, underline, squiggle** | mark existing text |
| **Pen** | draw and scribble |
| **Highlighter** | colour passages |
| **Text** | write anywhere on the page |
| **Note with arrow** | a text box pointing at a spot |
| **Palette and arrows** | choose colour, undo, redo |

## Sign

Choose **Insert**, then the signature icon and **New Signature** at the bottom right. Enter a name so you can find the signature again. Then decide whether to **draw** it with the mouse, **type** your name or **upload** a photo of your signature. Initials are optional.

![Creating a typed signature](../app/handbuch/unterschrift-dialog.jpg)
*Creating a typed signature*

After **Save**, click the signature in the sidebar and then the spot in the document. Drag it into place or resize it at the corners. It will be ready for the next document.

![The signature on the line](../app/handbuch/unterschrift-gesetzt.jpg)
*The signature on the line*

Important: this is a picture of your signature and **not** a qualified electronic signature. Where one is required, it is not enough.

## Stamps

**Insert** also holds the **stamps**: confidential, sign here, a check mark and a cross. Pick one and click the spot in the document. **Import PDF** adds your own stamps.

## Forms

If a PDF already has fields, click one and type. If not, create your own under **Form**: choose a tool and drag out the field on the page. There are text field, checkbox, radio button, two kinds of lists and button. To add your signature, use **Insert**.

![A new text field and checkbox](../app/handbuch/formular.jpg)
*A new text field and checkbox*

## Sort, split and merge pages

The icon at the top left opens the **page thumbnails**. Drag a page to change the order. Click a page to rotate or delete it with the icons above. The first icon inserts a blank page.

The three dots hide the two things you often need a second program for. **Insert from File** adds the pages of another PDF, which merges documents. **Extract Pages** saves the selected pages as a file of their own, which splits them off.

![Sidebar with the first page selected and the menu open](../app/handbuch/seiten.jpg)
*Sidebar with the first page selected and the menu open*

## Redact

A black bar on top of text only hides it. Real redaction **removes** the content from the file. It takes three steps.

First: choose **Redact**, then the marking tool and drag across the passage. Nothing is lost yet, it is only marked.

![Marked, but still readable](../app/handbuch/schwaerzen-markiert.jpg)
*Marked, but still readable*

Second: click the **tick** and confirm with **Apply**. This cannot be undone.

![The question before removal](../app/handbuch/schwaerzen-anwenden.jpg)
*The question before removal*

Third: **save** the file, preferably under a new name. Lacuna PDF rewrites it completely. Pass on only that new file. Before you do, search for the term to make sure it does not appear elsewhere.

![The account number is gone](../app/handbuch/schwaerzen-fertig.jpg)
*The account number is gone*

## Saving

Save with the floppy disk or `Ctrl+S`. While Lacuna PDF is young, keep your original and save under a new name. If you close the window with unsaved changes, the browser asks first. Choose to cancel and Lacuna PDF offers to save. With several files open, the x on a tab closes only that one.

## Good to know

- Clicking a link inside a PDF can open a web page.
- Saved signatures may be kept unencrypted in the Lacuna PDF profile folder.
- Little tested so far: filling existing forms, printing, large and digitally signed files.
- Not included yet: text recognition, compression, password protection and conversion.
