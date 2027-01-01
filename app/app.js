import './vendor/embedpdf.js';

const viewer = document.getElementById('viewer');
const start = document.getElementById('start');

// Deutsch auf deutschen Systemen, sonst Englisch.
const LANG = (navigator.language || '').toLowerCase().startsWith('de') ? 'de' : 'en';
const T = {
  de: {
    file: 'Dokument', notSaved: 'Nicht gespeichert', save: 'Speichern', callout: 'Hinweis mit Pfeil',
    unsaved: '„{name}“ enthält Änderungen, die nicht gespeichert wurden. Sie gehen verloren.',
  },
  en: {
    file: 'Document', notSaved: 'Not saved', save: 'Save', callout: 'Note with arrow',
    unsaved: '“{name}” has changes that were not saved. They will be lost.',
    drop: 'Drag a PDF file into this window.', open: 'Open PDF', sample: 'View sample page', manual: 'Manual',
    unsavedTitle: 'Not saved yet', unsavedText: 'Without saving, your changes are lost when you close.', keep: 'Continue editing',
  },
}[LANG];

if (LANG === 'en') { // index.html ist deutsch, fuer Englisch werden die Texte der Startseite ersetzt
  const set = (selector, text) => { document.querySelector(selector).textContent = text; };
  document.documentElement.lang = 'en';
  set('#start p', T.drop);
  document.querySelector('#start label').firstChild.textContent = T.open;
  set('#sample', T.sample);
  set('#start .hint a', T.manual);
  document.querySelector('#start .hint a').href = 'manual.html';
  set('#unsaved h2', T.unsavedTitle);
  set('#unsaved p', T.unsavedText);
  set('#unsaved form button', T.keep);
}

// Speichern schreibt die Datei immer NEU. Ab Werk haengt der Betrachter Aenderungen hinten an,
// dann bliebe auch geschwaerzter oder geloeschter Inhalt in der Datei lesbar.
async function save({ viewer: api, documentId }) {
  const id = documentId || api.documents.getActiveId();
  const name = api.documents.get(id)?.name || `${T.file}.pdf`;
  let handle = null;
  if (window.showSaveFilePicker) { // Windows-Dialog "Speichern unter", sofort nach dem Klick
    try {
      handle = await window.showSaveFilePicker({ suggestedName: /\.pdf$/i.test(name) ? name : `${name}.pdf`, types: [{ description: 'PDF', accept: { 'application/pdf': ['.pdf'] } }] });
    } catch (error) {
      if (error.name === 'AbortError') return;
    }
  }
  try {
    const task = api.documents.download(id, { mode: 'rewrite' });
    const blob = new Blob([await (task.toPromise ? task.toPromise() : task)], { type: 'application/pdf' });
    if (handle) {
      const stream = await handle.createWritable();
      await stream.write(blob);
      await stream.close();
      return;
    }
    const link = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: name });
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 10000);
  } catch (error) { // lieber gar nicht speichern als mit altem Inhalt
    window.alert(`${T.notSaved}: ${error.message || error}`);
  }
}

function show(src) {
  start.hidden = true;
  viewer.hidden = false;
  if (viewer.config?.src) {
    viewer.src = src;
    return;
  }
  viewer.config = {
    src,
    locale: LANG,
    features: { forms: true, redaction: true, shapes: false }, // Formular/Schwaerzen ab Werk aus, "Zeichnen" braucht hier niemand
    // Hervorheben und Link blenden wir aus, zum Markieren reicht der Textmarker.
    layout: (layout) => layout.add('document:download', { to: 'main', section: 'end' }).add('document:open', { to: 'main', section: 'end' }),
    // "Text einfuegen" und "Text ersetzen" sind Korrekturzeichen fuer Lektorat, das Unterschriftsfeld saehe aus wie eine zweite "Unterschrift".
    disable: ['tool:highlight', 'tool:link', 'annotation:link', 'tool:insert-text', 'tool:replace-text', 'tool:signature-field', 'tool:attachment',
      'annotation:comment', 'annotation:stamp-from-selection'], // Kommentar und Stempel raus aus dem Menue an der Auswahl
    icons: { floppy: ['M6 4h10l4 4v10a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2', 'M10 14a2 2 0 1 0 4 0a2 2 0 1 0-4 0', 'M14 4v4H8V4'] },
    commands: [{ id: 'document:download', label: T.save, icon: 'floppy', shortcut: 'Mod+S', run: save }], // ersetzt den eingebauten Befehl
  };
  adjust();
  tidyStamps();
}

// Ab Werk sind Linien und Pfeile sehr dick, Textfelder haben einen Rahmen und der Hinweis mit Pfeil heisst "Legende".
// Das laesst sich erst einstellen, wenn der Betrachter geladen ist. Die Staerke kann man danach weiter selbst aendern.
function adjust() {
  const annotation = viewer.viewer?.tryGet('annotation');
  const i18n = viewer.viewer?.tryGet('i18n');
  if (!annotation || !i18n) return void setTimeout(adjust, 100);
  i18n.addTranslations(LANG, { commands: { annotate: { callout: T.callout } }, closeUnsaved: { body: T.unsaved } });
  // Eine neue Notiz ist sonst nur ein gelbes Symbol. Also gleich die Kommentarspalte oeffnen und ins Schreibfeld springen.
  // Beides gilt ab Werk je Dokument, deshalb wird jedes geoeffnete einzeln eingestellt.
  const watched = new Set();
  const watch = () => {
    for (const { id } of viewer.viewer.documents.list()) {
      const own = watched.has(id) ? null : viewer.viewer.forDocument(id).tryGet('annotation');
      if (!own) continue;
      watched.add(id);
      for (const [tool, strokeWidth] of [['free-text', 0], ['free-text-callout', 1.5], ['arrow', 2], ['line', 2], ['polyline', 2]]) {
        own.tools.updateDefaults(tool, { strokeWidth });
      }
      own.onCreated((event) => {
        if (event.annotation?.subtype !== 'text') return;
        setTimeout(async () => {
          await viewer.viewer.commands.execute('panel:comments');
          setTimeout(() => viewer.shadowRoot.querySelector('[placeholder^="Kommentar hinzuf"], [placeholder^="Add comment"], [placeholder^="Add a comment"]')?.focus(), 150);
        }, 100);
      });
    }
  };
  viewer.viewer.documents.onOpened(() => setTimeout(watch));
  watch();
}

// Von den mitgelieferten Stempeln bleiben nur die gebrauchten. Sie werden erst beim ersten Blick in die Stempel geladen.
const UNUSED_STAMPS = ['Approved', 'NotApproved', 'Draft', 'Final', 'Completed', 'ForPublicRelease', 'NotForPublicRelease',
  'ForComment', 'Void', 'PreliminaryResults', 'InformationOnly', 'Witness', 'InitialHere'].map((name) => `embedpdf-standard:${name}`);

function tidyStamps() {
  const stamps = viewer.viewer?.tryGet('stamp');
  if (!stamps) return void setTimeout(tidyStamps, 100);
  let busy = false;
  const tidy = async () => {
    if (busy) return;
    busy = true;
    for (const id of UNUSED_STAMPS) if (stamps.getAsset(id)) await stamps.deleteAsset(id);
    busy = false;
  };
  stamps.onLibraryCreated(() => setTimeout(tidy));
  tidy();
}

// Beim Schliessen des Fensters warnt der Browser mit eigenem Text und eigenen Knoepfen, daran laesst sich nichts aendern.
// Wer dort "Abbrechen" waehlt, bekommt deshalb gleich danach das Speichern angeboten.
const offer = document.getElementById('unsaved');
const unsaved = () => (viewer.viewer?.documents.list() || []).filter((d) => d.hasUnsavedChanges);

function offerSave() {
  const open = unsaved();
  if (!open.length) return offer.close();
  offer.querySelector('ul').replaceChildren(...open.map((d) => {
    const item = document.createElement('li');
    const button = Object.assign(document.createElement('button'), { type: 'button', className: 'button', textContent: T.save });
    button.onclick = async () => {
      await save({ viewer: viewer.viewer, documentId: d.id });
      setTimeout(offerSave, 300);
    };
    item.append(Object.assign(document.createElement('span'), { textContent: d.name || T.file }), button);
    return item;
  }));
  if (!offer.open) offer.showModal();
}

// Verlaesst man die Seite wirklich, kommt die Uhr nicht mehr zum Zug.
addEventListener('beforeunload', () => {
  if (unsaved().length) setTimeout(offerSave, 400);
});

// Esc legt das Werkzeug weg und schaltet zurueck auf den Auswahlpfeil. Ab Werk bleibt es aktiv.
addEventListener('keydown', (event) => {
  if (event.key !== 'Escape' || viewer.hidden) return;
  const commands = viewer.viewer?.commands;
  if (!commands) return;
  // Ist ein Dialog offen (z. B. "Neue Unterschrift"), schliesst Esc nur diesen.
  if (viewer.shadowRoot.querySelector('[role="dialog"][aria-modal="true"], dialog[open]')) return;
  // Erst nachdem der Betrachter die Taste selbst verarbeitet hat (Dialog oder Menue schliessen).
  setTimeout(() => {
    for (const id of ['annotation:cancel-creation', 'annotation:disarm-stamp', 'tool:pointer']) {
      try {
        Promise.resolve(commands.execute(id)).catch(() => {});
      } catch { /* Befehl gerade nicht moeglich */ }
    }
    // Auch die Seitenleiste (Unterschriften, Stempel, Suche) schliessen.
    viewer.shadowRoot.querySelector('button[aria-label="Schließen"], button[aria-label="Close"]')?.click();
    // Den Rahmen am Werkzeugknopf wegnehmen, sonst sieht er noch aktiv aus.
    let focused = document.activeElement;
    while (focused?.shadowRoot?.activeElement) focused = focused.shadowRoot.activeElement;
    if (focused?.tagName === 'BUTTON') focused.blur();
  });
}, true);

document.getElementById('open').addEventListener('change', (e) => e.target.files[0] && show(e.target.files[0]));
document.getElementById('sample').addEventListener('click', () => show(LANG === 'de' ? 'beispiel.pdf' : 'beispiel-en.pdf'));
addEventListener('dragover', (e) => e.preventDefault());
addEventListener('drop', (e) => {
  e.preventDefault();
  const file = [...(e.dataTransfer?.files || [])].find((f) => /\.pdf$/i.test(f.name));
  if (file) show(file);
});
