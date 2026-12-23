# tschmied-nachrichten

Das tägliche Briefing für [tschmied.de/nachrichten](https://tschmied.de/nachrichten/) und das Nachrichten-Widget.

## Ablauf

1. Jeden Morgen schreibt eine geplante Aufgabe nach [REDAKTION.md](REDAKTION.md) eine Datei `daten/JJJJ-MM-TT.json` im [Format](FORMAT.md) und pusht sie auf `main`.
2. Der Workflow **Nachrichten prüfen** prüft hier jede Änderung mit `scripts/pruefen.py`.
3. Im Repo tschmied-de holt der Workflow **Nachrichten übernehmen** die Dateien morgens mehrmals ab, prüft sie dort noch einmal mit seiner eigenen Kopie des Prüfskripts und lädt nur JSON nach `/nachrichten/daten/`. Eine fehlerhafte Datei geht nie online.
4. Die Seite `/nachrichten/` lädt diese Dateien im Browser. Das Widget liest `heute.json`.

Dieses Repo enthält nur Daten und Regeln, keine Zugangsdaten. Code von hier wird beim Veröffentlichen nie ausgeführt.

## Lokal prüfen

```sh
python3 scripts/pruefen.py
```

Braucht nur Python 3.9 oder neuer, keine Pakete. Ändert sich das Format, muss `scripts/pruefen.py` hier und `scripts/nachrichten_pruefen.py` in tschmied-de gleich bleiben.
