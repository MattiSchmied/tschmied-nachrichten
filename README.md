# tschmied-nachrichten

Das tägliche Briefing für [tschmied.de/nachrichten](https://tschmied.de/nachrichten/) und das Nachrichten-Widget.

## Ablauf

1. Jeden Morgen schreibt eine geplante Aufgabe nach [REDAKTION.md](REDAKTION.md) eine Datei `daten/JJJJ-MM-TT.json` im [Format](FORMAT.md) und pusht sie auf `main`.
2. Der Workflow **Nachrichten veröffentlichen** prüft alle Dateien mit `scripts/pruefen.py`. Eine fehlerhafte Datei geht nie online.
3. `scripts/hochladen.py` überträgt über FTPES nur die Tagesdateien der letzten 7 Tage, `index.json` und `heute.json`. Ein Lauf dauert unter einer Minute.
4. Die Seite `/nachrichten/` aus dem Repo tschmied-de lädt diese Dateien im Browser. Das Widget liest `heute.json`.

Dieses Repo hat bewusst keinen Zugriff auf die übrige Website. Wer hier schreiben darf, kann höchstens die Nachrichten-Dateien ändern.

## Einrichtung

1. Bei netcup einen zusätzlichen FTP-Benutzer anlegen, dessen Basisordner ausschließlich `/tschmied.de/httpdocs/nachrichten/daten` ist.
2. Unter **Settings → Secrets and variables → Actions** die Secrets `NACHRICHTEN_FTP_USER` und `NACHRICHTEN_FTP_PASSWORD` dieses Kontos anlegen.
3. Die Seite `/nachrichten/` einmal mit dem normalen Workflow von tschmied-de veröffentlichen. Sie bringt die `.htaccess` für den Datenordner mit.

## Lokal prüfen

```sh
python3 scripts/pruefen.py
```

Braucht nur Python 3.9 oder neuer, keine Pakete. Unter **Actions → Nachrichten veröffentlichen → Run workflow** lassen sich mit „Alle Tage“ auch ältere Tage erneut hochladen.
