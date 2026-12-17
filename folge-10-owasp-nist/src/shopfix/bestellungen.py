"""Kleine Beispiel-Datenbank für Folge 9: erfundene Kundinnen und Bestellungen, keine echten Personen."""
from dataclasses import dataclass


@dataclass
class Bestellung:
    nr: str
    kunde: str
    artikel: str
    status: str  # "offen", "versendet" oder "storniert"


def beispiel() -> dict[str, Bestellung]:
    """Jedes Mal frische Daten – Tests und Vorführungen beeinflussen sich so nicht gegenseitig."""
    return {
        "4711": Bestellung("4711", "anna", "Wasserkocher K2", "offen"),
        "4712": Bestellung("4712", "anna", "Toaster T1", "versendet"),
        "5120": Bestellung("5120", "ben", "Mixer M3", "offen"),
    }
