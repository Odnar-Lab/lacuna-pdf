# Zeigt, dass Python fehlt, und öffnet auf Wunsch die Download-Seite. Ändert nichts am Rechner.
Add-Type -AssemblyName System.Windows.Forms
if ((Get-UICulture).TwoLetterISOLanguageName -eq 'de') {
  $title = 'Lacuna PDF: Python fehlt'
  $text = "Lacuna PDF braucht Python (ab Version 3.10).`n`n1. Klicke auf Ja, die Seite python.org/downloads öffnet sich.`n2. Klicke unter dem gelben Knopf auf `"Python 3.x.x`" und starte die geladene Datei.`n3. Setze im ersten Fenster den Haken bei `"Add python.exe to PATH`".`n4. Klicke auf `"Install Now`".`n5. Starte danach diese Datei noch einmal.`n`nDie Download-Seite jetzt öffnen?"
} else {
  $title = 'Lacuna PDF: Python is missing'
  $text = "Lacuna PDF needs Python (3.10 or newer).`n`n1. Click Yes, the page python.org/downloads opens.`n2. Below the yellow button click `"Python 3.x.x`" and run the file.`n3. Tick `"Add python.exe to PATH`" in the first window.`n4. Click `"Install Now`".`n5. Then start this file again.`n`nOpen the download page now?"
}
$r = [System.Windows.Forms.MessageBox]::Show($text, $title, [System.Windows.Forms.MessageBoxButtons]::YesNo, [System.Windows.Forms.MessageBoxIcon]::Information)
if ($r -eq [System.Windows.Forms.DialogResult]::Yes) { Start-Process 'https://www.python.org/downloads/' }
