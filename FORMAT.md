# Format der Tagesdatei

Eine Datei pro Tag: `daten/JJJJ-MM-TT.json`, UTF-8. `scripts/pruefen.py` prüft jede Datei und erzeugt daraus die Dateien für die Website und das Widget. Jede KI kann diese Dateien schreiben, solange sie das Format einhält.

```json
{
  "format": 1,
  "datum": "2026-12-24",
  "erstellt": "2026-12-24T06:38:00+01:00",
  "ueberblick": "Ein bis zwei Sätze zur Lage des Tages.",
  "punkte": [
    {
      "id": "bundestag-haushalt",
      "bereich": "innenpolitik",
      "wichtigkeit": 4,
      "titel": "Bundestag beschließt Haushalt 2027",
      "kurz": "Nach langem Streit in der Koalition steht der Etat, die Schuldenbremse bleibt.",
      "text": "Drei bis sechs Sätze für die Website.\n\nAbsätze mit einer Leerzeile.",
      "einordnung": "Optional: ein Satz, warum das wichtig ist.",
      "quellen": [
        { "name": "tagesschau", "url": "https://www.tagesschau.de/..." }
      ]
    }
  ]
}
```

| Feld | Pflicht | Regel |
|---|---|---|
| `format` | ja | immer `1` |
| `datum` | ja | gleich dem Dateinamen |
| `erstellt` | ja | ISO-Zeitpunkt mit Zeitzone |
| `ueberblick` | ja | höchstens 400 Zeichen |
| `punkte` | ja | 3 bis 16 Einträge |
| `id` | ja | Kleinbuchstaben, Ziffern, Bindestriche, höchstens 40 Zeichen, eindeutig am Tag. Wird zum Anker auf der Website. |
| `bereich` | ja | `wissenschaft`, `innenpolitik`, `raumfahrt`, `aussenpolitik` oder `wirtschaft` |
| `wichtigkeit` | ja | ganze Zahl 1 bis 5, siehe REDAKTION.md |
| `titel` | ja | höchstens 75 Zeichen, damit er im kleinen Widget ganz zu lesen ist |
| `kurz` | ja | höchstens 160 Zeichen, steht im Widget |
| `text` | ja | höchstens 1600 Zeichen, steht auf der Website |
| `einordnung` | nein | höchstens 400 Zeichen |
| `quellen` | ja | 1 bis 4 Einträge mit `name` (höchstens 60 Zeichen) und `url` (https) |

## Was daraus entsteht

`scripts/pruefen.py` schreibt nach `ausgabe/`:

- `JJJJ-MM-TT.json`: jeder Tag, geprüft und kompakt, für die Website.
- `index.json`: alle Tage, neuester zuerst, mit Anzahl, wichtigstem Titel und Überblick.
- `heute.json`: der neueste Tag für das Widget, Punkte nach Wichtigkeit sortiert, nur `titel`, `kurz` und ein `link` auf die Stelle der Website.
