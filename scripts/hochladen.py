"""Lädt die geprüfte Ausgabe per FTPES nach tschmied.de/nachrichten/daten/.

Aufruf: python3 scripts/hochladen.py [--alle]
Ohne --alle gehen nur die Tagesdateien der letzten 7 Tage hoch, dazu index.json und heute.json.

Umgebung:
  NACHRICHTEN_FTP_USER, NACHRICHTEN_FTP_PASSWORD  eigenes netcup-FTP-Konto mit dem Basisordner
                                                  /tschmied.de/httpdocs/nachrichten/daten
  NACHRICHTEN_FTP_HOST                            Standard a2f7b.netcup.net
"""
import argparse
import os
import ssl
from datetime import date, datetime, timedelta
from ftplib import FTP_TLS
from pathlib import Path
from zoneinfo import ZoneInfo

AUSGABE = Path("ausgabe")


def auswahl(alle):
    tage = sorted(AUSGABE.glob("????-??-??.json"))
    if not alle:
        grenze = datetime.now(ZoneInfo("Europe/Berlin")).date() - timedelta(days=7)
        tage = [pfad for pfad in tage if date.fromisoformat(pfad.stem) >= grenze]
    # Erst die Tage, dann das Archiv, zuletzt heute.json: das Widget zeigt nie auf einen Tag, der noch fehlt.
    return tage + [AUSGABE / "index.json", AUSGABE / "heute.json"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--alle", action="store_true")
    alle = parser.parse_args().alle
    dateien = [pfad for pfad in auswahl(alle) if pfad.is_file()]
    if not (AUSGABE / "index.json").is_file():
        raise SystemExit("ausgabe/ fehlt. Zuerst scripts/pruefen.py ausführen.")
    host = os.environ.get("NACHRICHTEN_FTP_HOST") or "a2f7b.netcup.net"
    with FTP_TLS(host, context=ssl.create_default_context(), timeout=60) as ftp:
        ftp.login(os.environ["NACHRICHTEN_FTP_USER"], os.environ["NACHRICHTEN_FTP_PASSWORD"])
        ftp.prot_p()
        for pfad in dateien:
            zwischen = pfad.name + ".tschmied-upload"
            with pfad.open("rb") as strom:
                ftp.storbinary(f"STOR {zwischen}", strom)
            ftp.rename(zwischen, pfad.name)
    print(f"{len(dateien)} Dateien übertragen: {', '.join(pfad.name for pfad in dateien)}")


if __name__ == "__main__":
    main()
