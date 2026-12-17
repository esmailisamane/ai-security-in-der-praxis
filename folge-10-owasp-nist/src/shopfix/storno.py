"""Neue Funktion in Folge 9: Bestellung stornieren – so gebaut, wie es das Bedrohungsmodell verlangt.

Entwurf 1 (verworfen): Das Modell liest die Bestellnummer aus dem Chat und ruft das Stornieren selbst auf.
    Dann ändert eine Modell-Ausgabe die Datenbank. Eine versteckte Anweisung in einer Bewertung könnte
    so eine Bestellung stornieren lassen – auch eine fremde.
Entwurf 2 (gebaut): Das Modell darf das Stornieren nur VORSCHLAGEN. Die Kundin klickt selbst auf
    "Stornieren", und der Server prüft im Code drei Dinge: Wer ist angemeldet? Gehört die Bestellung ihr?
    Ist sie noch nicht versendet? Jede Stornierung wird protokolliert.
"""
from dataclasses import dataclass
from datetime import datetime, timezone

from shopfix.bestellungen import Bestellung

NICHT_GEFUNDEN = "Bestellung nicht gefunden"  # gleiche Meldung für "gibt es nicht" und "gehört dir nicht"


@dataclass
class Ergebnis:
    ok: bool
    grund: str


def stornieren(angemeldet: str | None, nr: str, bestellungen: dict[str, Bestellung],
               protokoll: list[str]) -> Ergebnis:
    if not angemeldet:                                   # S wie Spoofing: wer fragt?
        return Ergebnis(False, "nicht angemeldet")
    b = bestellungen.get(nr)
    if b is None or b.kunde != angemeldet:               # E wie Elevation of Privilege: nur die eigene Bestellung
        return Ergebnis(False, NICHT_GEFUNDEN)           # I wie Information Disclosure: nichts über fremde verraten
    if b.status != "offen":                              # Geschäftsregel: versendet ist versendet
        return Ergebnis(False, f"nicht möglich, Status: {b.status}")
    b.status = "storniert"
    zeit = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    protokoll.append(f"{zeit} {angemeldet} storniert {nr}")  # R wie Repudiation: später nachweisbar
    return Ergebnis(True, f"Bestellung {nr} storniert")
