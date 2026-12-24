# tschmied-nachrichten

Das tägliche Briefing für [tschmied.de/nachrichten](https://tschmied.de/nachrichten/) und das Nachrichten-Widget.

## Ablauf

1. Jeden Morgen schreibt eine geplante Aufgabe nach [REDAKTION.md](REDAKTION.md) eine Datei `daten/JJJJ-MM-TT.json` im [Format](FORMAT.md) und pusht sie auf `main`.
2. Der Workflow **Nachrichten prüfen** prüft hier jede Änderung mit `scripts/pruefen.py` und startet danach sofort den Upload in tschmied-de.
3. Im Repo tschmied-de holt der Workflow **Nachrichten übernehmen** die Dateien ab, sobald er gestartet wird, und zur Sicherheit morgens noch mehrmals nach Zeitplan. Er prüft sie dort noch einmal mit seiner eigenen Kopie des Prüfskripts und lädt nur JSON nach `/nachrichten/daten/`. Eine fehlerhafte Datei geht nie online.
4. Die Seite `/nachrichten/` lädt diese Dateien im Browser. Das Widget liest `heute.json`.

Dieses Repo enthält nur Daten und Regeln, keine FTP-Zugangsdaten. Code von hier wird beim Veröffentlichen nie ausgeführt.

## Schlüssel zum Starten

Das Actions-Secret `TSCHMIED_DE_START` ist ein Fine-grained Token nur für das Repo tschmied-de mit dem einzigen Recht **Actions: Read and write**. Damit lassen sich dort Workflows starten, aber kein Code ändern. Fehlt das Secret, warnt der Workflow nur. Ist das Token abgelaufen, schlägt er fehl und GitHub meldet es per E-Mail. In beiden Fällen kommen die Daten weiter über den Zeitplan von tschmied-de.

## Lokal prüfen

```sh
python3 scripts/pruefen.py
```

Braucht nur Python 3.9 oder neuer, keine Pakete. Ändert sich das Format, muss `scripts/pruefen.py` hier und `scripts/nachrichten_pruefen.py` in tschmied-de gleich bleiben.
