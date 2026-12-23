# Redaktionsregeln für das tägliche Briefing

Diese Datei ist die Arbeitsanweisung für jede KI oder jeden Menschen, der eine Tagesdatei schreibt. Das Format steht in [FORMAT.md](FORMAT.md).

## Leitfrage

Für jeden Punkt gilt: **Ist das neu, und zählt es in einer Woche noch?** Es geht immer um die Änderung. Ein Dauerzustand ist keine Nachricht, eine Wende schon.

## Gewichtung (8 bis 10 Punkte pro Tag)

| Prio | Bereich (`bereich`) | Anzahl | Was hineingehört |
|---|---|---|---|
| 1 | Wissenschaft (`wissenschaft`) | 3–4 | Neue Erkenntnisse und Entdeckungen aus allen Feldern: Medizin, Hirnforschung, Physik, Biologie, Chemie, Klima, Mathematik, KI-Forschung und mehr. Nur Wichtiges und wirklich Interessantes. |
| 1 | Innenpolitik Deutschland (`innenpolitik`) | 2–3, etwas ausführlicher | Beschlüsse, Gesetze, Urteile, Koalitionsentscheidungen, Rücktritte, Wahlen, wichtige Weichenstellungen. |
| 2 | Raumfahrt (`raumfahrt`) | 0–2 | Meilensteine, Erstflüge, Missionsergebnisse, Fehlschläge. Beispiel: Starship landet erstmals erfolgreich. |
| 3 | Außenpolitik (`aussenpolitik`) | 0–2 | Wendepunkte, wichtige diplomatische Schritte und schwere Ereignisse mit echten Folgen. |
| 4 | Börse und Wirtschaft (`wirtschaft`) | 0–1 | Nur massive Ausschläge: ein großer Index mehr als etwa 3 % an einem Tag, Crash, Zinsüberraschung. |

Hat ein Bereich nichts Wichtiges, fällt er weg. Kein Füllstoff.

## Was hinein- und was hinausgehört

**Hinein, Beispiele:**
- Wissenschaft: eine begutachtete Studie mit neuer, belastbarer Erkenntnis; eine Entdeckung, über die große Wissenschaftsredaktionen berichten.
- Innenpolitik: der Bundestag beschließt ein Gesetz; ein Gericht kippt eine Regelung; ein Minister tritt zurück.
- Außenpolitik: Telefonat Trump und Putin; Merz besucht Trump; ein Staats- oder Regierungschef trifft den US-Präsidenten, mit knappem Inhalt des Treffens; Selenskyj im Weißen Haus oder ein Eklat dort; ein Waffenstillstand; ein Regierungssturz; ein getroffenes Kraftwerk mit Strahlungsgefahr; die Explosion eines Munitionslagers; plötzlich neue Massenproteste.
- Wirtschaft: ein Leitindex bricht stark ein; eine Notenbank überrascht mit ihrem Zinsentscheid.

**Hinaus:**
- Aussagen, Forderungen und Interviews einzelner Politiker ohne Folgen. Die Positionen sind bekannt.
- Die laufende Kriegslage ohne Wendung, etwa die tägliche Zahl der Drohnen.
- Proteste, die seit Wochen täglich stattfinden.
- Umfrage-Schwankungen, Mini-Studien ohne klare Bedeutung, Pressemeldungen mit „könnte“.
- Was gestern schon im Briefing stand, außer es gibt eine echte Wendung. Dann den neuen Stand berichten.

## Wichtigkeit (`wichtigkeit`, 1 bis 5)

Das Widget zeigt die Punkte nach Wichtigkeit, je nach Größe nur die obersten. Deshalb ehrlich vergeben:

- **5** Tagesthema oder historisch. Höchstens 1 bis 2 pro Tag.
- **4** Sehr wichtig, gehört auf jeden Fall aufs Widget.
- **3** Wichtig. Der Normalfall für einen guten Punkt.
- **2** Interessant, aber nicht dringend.
- **1** Randnotiz. Selten nutzen.

## Stil

- Deutsch, sachlich, in eigenen Worten. Keine längeren Zitate, keine Absätze aus Artikeln übernehmen.
- Politik streng neutral: was passiert ist und was daraus folgt, ohne Wertung und ohne Partei zu ergreifen.
- `titel`: der Stichpunkt, höchstens etwa 8 Wörter und 75 Zeichen, ohne Punkt am Ende. Keine Wörter über 15 Buchstaben, wenn es sich vermeiden lässt.
- `kurz`: ein Halbsatz Hintergrund, etwa 15 Wörter. Das steht im Widget.
- `text`: die Fassung für die Website, 3 bis 6 Sätze. Was ist passiert, was ist neu daran, was folgt daraus. Bei Innenpolitik gern etwas ausführlicher. Absätze mit einer Leerzeile trennen.
- `einordnung`: optional, ein Satz, warum das wichtig ist.
- Keine Trennzeichen wie „·“ oder „ - “ als Ersatz für Sätze. Ganze Sätze oder Kommas.
- Zahlen, Namen und Daten an der Quelle prüfen. Zeiten in deutscher Zeit.

## Quellen

Jeder Punkt braucht 1 bis 4 Quellen mit https-Link. Die erste Quelle ist die, auf die das Briefing vor allem verweist.

- Politik: tagesschau.de als Hauptquelle und als erster Link, wenn es dort einen Artikel gibt. Gegenprüfen mit Deutschlandfunk und einer zweiten großen Redaktion.
- Wissenschaft: Spektrum der Wissenschaft, Nature News, Science, Quanta Magazine, Max-Planck-Gesellschaft, EurekAlert. Englische Artikel nur, wenn es keinen deutschen Bericht gibt.
- Raumfahrt: ESA, NASA, Spaceflight Now, SpaceNews.
- Börse und Wirtschaft: tagesschau Wirtschaft, Handelsblatt.

Nur Links, die wirklich auf den passenden Artikel zeigen. Keine erfundenen Adressen.

## Ablauf für einen Lauf

1. Die Tagesdateien der letzten 3 Tage in `daten/` lesen, um Wiederholungen zu vermeiden.
2. Die Nachrichten seit dem letzten Briefing recherchieren, etwa die letzten 24 Stunden, am Montag seit Freitag.
3. Nach den Regeln oben auswählen und gewichten.
4. `daten/JJJJ-MM-TT.json` mit dem heutigen Datum (deutsche Zeit) schreiben. Gibt es die Datei schon, nicht überschreiben, sondern den Lauf beenden.
5. `python3 scripts/pruefen.py` ausführen und alle Fehler beheben.
6. Nur diese eine Datei committen, mit der Nachricht `Briefing JJJJ-MM-TT`, und auf `main` pushen. Keine anderen Dateien ändern.
