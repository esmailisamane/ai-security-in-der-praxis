"""Folge 9: das Bedrohungsmodell von ShopFix ausführen.

    uv run python versuche/zeigen.py grenzen    # welche Flüsse überqueren eine Vertrauensgrenze? + STRIDE-Fragen
    uv run python versuche/zeigen.py pruefen    # Design-Prüfung von ShopFix v1.1
    uv run python versuche/zeigen.py entwurf    # neue Funktion "Stornieren": Entwurf 1 und Entwurf 2
    uv run python versuche/zeigen.py storno     # die gebaute Funktion mit vier Fällen
    uv run python versuche/zeigen.py mermaid    # das Datenfluss-Diagramm als Mermaid-Text
"""
import sys

from shopfix.bedrohungsmodell import (FLUESSE, STORNO_ENTWURF_1, STORNO_ENTWURF_2, als_mermaid, fragen,
                                      grenzen, pruefen, zone)
from shopfix.bestellungen import beispiel
from shopfix.storno import stornieren
from shopfix.trifecta import entwurf_pruefen

modus = sys.argv[1] if len(sys.argv) > 1 else "grenzen"

if modus == "grenzen":
    g = grenzen(FLUESSE)
    print(f"{len(FLUESSE)} Flüsse, {len(g)} davon überqueren eine Vertrauensgrenze:\n")
    for f in g:
        print(f"Fluss {f.nr}: {f.von} -> {f.nach}  ({zone(f.von)} -> {zone(f.nach)})  {f.daten}")
        for q in fragen(f):
            print(f"   ? {q}")
        print(f"   Prüfung: {f.prueft or '—'}")
elif modus == "pruefen":
    for m in pruefen(FLUESSE):
        print(m)
elif modus == "entwurf":
    for titel, fl, ablauf in [
            ("Entwurf 1: Modell storniert selbst", STORNO_ENTWURF_1,
             ["bestellung_lesen", "bewertungen", "bestellung_stornieren"]),
            ("Entwurf 2: Kundin klickt, Server prüft", STORNO_ENTWURF_2, ["bestellung_lesen", "bewertungen"])]:
        print(titel)
        for m in pruefen(fl):
            print("  " + m)
        print("  Trifecta: " + entwurf_pruefen(ablauf)[0])
        print()
elif modus == "storno":
    daten, protokoll = beispiel(), []
    for wer, nr in [("anna", "4711"), ("anna", "5120"), ("anna", "4712"), (None, "4711")]:
        e = stornieren(wer, nr, daten, protokoll)
        print(f"{str(wer):5} storniert {nr}: {'ok  ' if e.ok else 'nein'}  {e.grund}")
    print("Protokoll:", len(protokoll), "Eintrag")
elif modus == "mermaid":
    print(als_mermaid(STORNO_ENTWURF_2))
