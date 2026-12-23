"""Prüft alle Tagesdateien in daten/ und erzeugt daraus ausgabe/.

Aufruf: python3 scripts/pruefen.py [--ausgabe ausgabe]

Ergebnis in ausgabe/:
  JJJJ-MM-TT.json  jede Tagesdatei, geprüft und kompakt
  index.json       Archiv: alle Tage, neuester zuerst
  heute.json       Kurzfassung des neuesten Tages für das Widget

Nur die Standardbibliothek, damit es überall ohne Installation läuft.
"""
import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

FORMAT = 1
SEITE = "https://tschmied.de/nachrichten/"
BEREICHE = ["wissenschaft", "innenpolitik", "raumfahrt", "aussenpolitik", "wirtschaft"]
LAENGE = {"titel": 75, "kurz": 160, "text": 1600, "einordnung": 400, "ueberblick": 400, "name": 60}
TAG = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BERLIN = ZoneInfo("Europe/Berlin")

fehler = []


def melde(datei, text):
    fehler.append(f"{datei}: {text}")
    print(f"::error file={datei}::{text}")


def text(datei, wert, feld, pflicht=True):
    if wert is None and not pflicht:
        return None
    if not isinstance(wert, str) or not wert.strip():
        melde(datei, f"{feld} fehlt oder ist leer")
        return ""
    schluessel = feld.split(".")[-1]
    if schluessel == "text":
        wert = "\n\n".join(" ".join(absatz.split()) for absatz in re.split(r"\n\s*\n", wert.strip()) if absatz.strip())
    else:
        wert = " ".join(wert.split())
    grenze = LAENGE[schluessel]
    if len(wert) > grenze:
        melde(datei, f"{feld} ist {len(wert)} Zeichen lang, erlaubt sind {grenze}")
    return wert


def https(datei, url, feld):
    teile = urlsplit(url) if isinstance(url, str) else None
    if not teile or teile.scheme != "https" or not teile.netloc or len(url) > 500:
        melde(datei, f"{feld} ist keine gültige https-Adresse")
        return None
    return url


def pruefe_tag(pfad):
    datei = pfad.as_posix()
    try:
        tag = json.loads(pfad.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as fehlerobjekt:
        melde(datei, f"kein gültiges JSON: {fehlerobjekt}")
        return None
    if not isinstance(tag, dict):
        melde(datei, "oberste Ebene muss ein Objekt sein")
        return None
    if tag.get("format") != FORMAT:
        melde(datei, f"format muss {FORMAT} sein")
    if tag.get("datum") != pfad.stem:
        melde(datei, "datum muss zum Dateinamen passen")
    try:
        heute = datetime.now(BERLIN).date()
        if date.fromisoformat(pfad.stem) > heute + timedelta(days=1):
            melde(datei, "datum liegt in der Zukunft")
    except ValueError:
        melde(datei, "Dateiname ist kein Datum")
    try:
        erstellt = datetime.fromisoformat(tag.get("erstellt", ""))
        if erstellt.tzinfo is None:
            melde(datei, "erstellt braucht eine Zeitzone, zum Beispiel +01:00")
    except (TypeError, ValueError):
        melde(datei, "erstellt ist kein ISO-Zeitpunkt")
    ergebnis = {"format": FORMAT, "datum": pfad.stem, "erstellt": tag.get("erstellt"),
                "ueberblick": text(datei, tag.get("ueberblick"), "ueberblick"), "punkte": []}
    punkte = tag.get("punkte")
    if not isinstance(punkte, list) or not 3 <= len(punkte) <= 16:
        melde(datei, "punkte muss eine Liste mit 3 bis 16 Einträgen sein")
        return ergebnis
    ids = set()
    for nummer, punkt in enumerate(punkte, 1):
        stelle = f"punkte[{nummer}]"
        if not isinstance(punkt, dict):
            melde(datei, f"{stelle} muss ein Objekt sein")
            continue
        pid = punkt.get("id")
        if not isinstance(pid, str) or not ID.match(pid) or len(pid) > 40:
            melde(datei, f"{stelle}.id: nur Kleinbuchstaben, Ziffern und Bindestriche, höchstens 40 Zeichen")
        elif pid in ids:
            melde(datei, f"{stelle}.id {pid} kommt doppelt vor")
        ids.add(pid)
        if punkt.get("bereich") not in BEREICHE:
            melde(datei, f"{stelle}.bereich muss einer von {', '.join(BEREICHE)} sein")
        wichtigkeit = punkt.get("wichtigkeit")
        if not isinstance(wichtigkeit, int) or isinstance(wichtigkeit, bool) or not 1 <= wichtigkeit <= 5:
            melde(datei, f"{stelle}.wichtigkeit muss eine ganze Zahl von 1 bis 5 sein")
        quellen = punkt.get("quellen")
        sauber = []
        if not isinstance(quellen, list) or not 1 <= len(quellen) <= 4:
            melde(datei, f"{stelle}.quellen braucht 1 bis 4 Einträge")
        else:
            for q, quelle in enumerate(quellen, 1):
                if not isinstance(quelle, dict):
                    melde(datei, f"{stelle}.quellen[{q}] muss ein Objekt sein")
                    continue
                name = text(datei, quelle.get("name"), f"{stelle}.quellen[{q}].name")
                url = https(datei, quelle.get("url"), f"{stelle}.quellen[{q}].url")
                if url:
                    sauber.append({"name": name, "url": url})
        ergebnis["punkte"].append({
            "id": pid, "bereich": punkt.get("bereich"), "wichtigkeit": wichtigkeit,
            "titel": text(datei, punkt.get("titel"), f"{stelle}.titel"),
            "kurz": text(datei, punkt.get("kurz"), f"{stelle}.kurz"),
            "text": text(datei, punkt.get("text"), f"{stelle}.text"),
            **({"einordnung": text(datei, punkt.get("einordnung"), f"{stelle}.einordnung")} if punkt.get("einordnung") else {}),
            "quellen": sauber,
        })
    return ergebnis


def rang(punkt, reihenfolge):
    return (-(punkt["wichtigkeit"] or 0), BEREICHE.index(punkt["bereich"]) if punkt["bereich"] in BEREICHE else 9, reihenfolge)


def kompakt(daten):
    return json.dumps(daten, ensure_ascii=False, separators=(",", ":"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--daten", default="daten")
    parser.add_argument("--ausgabe", default="ausgabe")
    argumente = parser.parse_args()
    ziel = Path(argumente.ausgabe)
    dateien = sorted(Path(argumente.daten).glob("*.json"))
    if len(dateien) > 4000:
        melde(argumente.daten, f"{len(dateien)} Dateien, erlaubt sind 4000")
        dateien = []
    tage = []
    for pfad in dateien:
        if not TAG.match(pfad.stem):
            melde(pfad.as_posix(), "Dateiname muss JJJJ-MM-TT.json sein")
            continue
        if pfad.is_symlink() or not pfad.is_file() or pfad.stat().st_size > 200_000:
            melde(pfad.as_posix(), "muss eine normale Datei unter 200 KB sein")
            continue
        tag = pruefe_tag(pfad)
        if tag:
            tage.append(tag)
    if fehler:
        print(f"{len(fehler)} Fehler, nichts erzeugt.", file=sys.stderr)
        sys.exit(1)
    ziel.mkdir(parents=True, exist_ok=True)
    for alt in ziel.glob("*.json"):
        alt.unlink()
    tage.sort(key=lambda tag: tag["datum"], reverse=True)
    for tag in tage:
        (ziel / f"{tag['datum']}.json").write_text(kompakt(tag), encoding="utf-8")
    index = {"format": FORMAT, "tage": []}
    for tag in tage:
        oben = sorted(enumerate(tag["punkte"]), key=lambda paar: rang(paar[1], paar[0]))
        index["tage"].append({"datum": tag["datum"], "anzahl": len(tag["punkte"]),
                              "top": oben[0][1]["titel"] if oben else "", "ueberblick": tag["ueberblick"]})
    (ziel / "index.json").write_text(kompakt(index), encoding="utf-8")
    if tage:
        neu = tage[0]
        seite = f"{SEITE}?tag={neu['datum']}"
        sortiert = [punkt for _, punkt in sorted(enumerate(neu["punkte"]), key=lambda paar: rang(paar[1], paar[0]))]
        heute = {"format": FORMAT, "datum": neu["datum"], "erstellt": neu["erstellt"], "ueberblick": neu["ueberblick"], "seite": seite,
                 "punkte": [{"id": p["id"], "bereich": p["bereich"], "wichtigkeit": p["wichtigkeit"], "titel": p["titel"],
                             "kurz": p["kurz"], "link": f"{seite}#{p['id']}"} for p in sortiert]}
        (ziel / "heute.json").write_text(kompakt(heute), encoding="utf-8")
    print(f"{len(tage)} Tage geprüft, Ausgabe in {ziel}/.")


if __name__ == "__main__":
    main()
