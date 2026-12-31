import './vendor/embedpdf.js';

const viewer = document.getElementById('viewer');
const start = document.getElementById('start');

// Speichern schreibt die Datei immer NEU. Ab Werk haengt der Betrachter Aenderungen hinten an,
// dann bliebe auch geschwaerzter oder geloeschter Inhalt in der Datei lesbar.
async function save({ viewer: api, documentId }) {
  const id = documentId || api.documents.getActiveId();
  const name = api.documents.get(id)?.name || 'Dokument.pdf';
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
    window.alert(`Nicht gespeichert: ${error.message || error}`);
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
    locale: 'de',
    features: { forms: true, redaction: true, shapes: false }, // Formular/Schwaerzen ab Werk aus, "Zeichnen" braucht hier niemand
    // Hervorheben und Link blenden wir aus, zum Markieren reicht der Textmarker.
    layout: (layout) => layout.add('document:download', { to: 'main', section: 'end' }).add('document:open', { to: 'main', section: 'end' }),
    disable: ['tool:highlight', 'tool:link', 'annotation:link'],
    commands: [{ id: 'document:download', label: 'Speichern', icon: 'download', shortcut: 'Mod+S', run: save }], // ersetzt den eingebauten Befehl
  };
}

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
    viewer.shadowRoot.querySelector('button[aria-label="Schließen"]')?.click();
    // Den Rahmen am Werkzeugknopf wegnehmen, sonst sieht er noch aktiv aus.
    let focused = document.activeElement;
    while (focused?.shadowRoot?.activeElement) focused = focused.shadowRoot.activeElement;
    if (focused?.tagName === 'BUTTON') focused.blur();
  });
}, true);

document.getElementById('open').addEventListener('change', (e) => e.target.files[0] && show(e.target.files[0]));
document.getElementById('sample').addEventListener('click', () => show('beispiel.pdf'));
addEventListener('dragover', (e) => e.preventDefault());
addEventListener('drop', (e) => {
  e.preventDefault();
  const file = [...(e.dataTransfer?.files || [])].find((f) => /\.pdf$/i.test(f.name));
  if (file) show(file);
});
