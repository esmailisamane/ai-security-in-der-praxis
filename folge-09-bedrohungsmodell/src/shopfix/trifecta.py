"""Die "Lethal Trifecta" als Regel im Code (Folge 8).

Simon Willison (16.06.2025): Gefährlich wird ein KI-System, wenn drei Dinge zusammenkommen –
  1. Zugriff auf private Daten,
  2. fremde Inhalte (Text, den ein Angreifer steuern kann),
  3. ein Weg nach außen, über den Daten abfließen können.
Dann kann eine versteckte Anweisung die privaten Daten über den Weg nach außen schicken.
Meta "Agents Rule of Two" (31.10.2025): höchstens zwei der drei pro Sitzung; braucht man alle drei,
dann nicht selbstständig, sondern nur mit Freigabe durch einen Menschen (oder in einer neuen Sitzung).

Wichtig: Diese Prüfung fragt nicht das Modell. Sie zählt, was die Sitzung schon berührt hat.
"""
from dataclasses import dataclass, field

PRIVAT = "private Daten"
FREMD = "fremde Inhalte"
NACH_AUSSEN = "Weg nach außen"
ALLE = {PRIVAT, FREMD, NACH_AUSSEN}


@dataclass(frozen=True)
class Funktion:
    name: str
    beine: frozenset[str]


# Was jede ShopFix-Funktion berührt. Neue Funktion = neue Zeile hier, und die Prüfung gilt sofort.
FUNKTIONEN = {
    "bestellung_lesen": Funktion("Bestellung des Kunden lesen", frozenset({PRIVAT})),
    "bewertungen": Funktion("Bewertungen zusammenfassen", frozenset({FREMD})),
    "webseite_lesen": Funktion("Hersteller-Webseite lesen", frozenset({FREMD})),
    "mail_senden": Funktion("E-Mail senden", frozenset({NACH_AUSSEN})),
    # Folge 9: Meta zählt auch "etwas verändern" zum dritten Bein – Stornieren verändert eine Bestellung.
    "bestellung_stornieren": Funktion("Bestellung stornieren", frozenset({NACH_AUSSEN})),
}


@dataclass
class Entscheidung:
    erlaubt: bool
    grund: str


@dataclass
class Sitzung:
    """Merkt sich, welche der drei Eigenschaften diese Sitzung schon berührt hat."""
    beruehrt: set[str] = field(default_factory=set)

    def anfragen(self, name: str, bestaetigt: bool = False) -> Entscheidung:
        f = FUNKTIONEN[name]
        danach = self.beruehrt | f.beine
        if danach >= ALLE and not bestaetigt:
            fehlt = ", ".join(sorted(f.beine - self.beruehrt))
            grund = f"Trifecta: '{f.name}' bringt {fehlt} dazu – nur mit Bestätigung"
            return Entscheidung(False, grund)
        self.beruehrt = danach
        return Entscheidung(True, f"ok: {f.name}")


def entwurf_pruefen(namen: list[str]) -> list[str]:
    """Design-Prüfung vor dem Bauen: Welche Eigenschaften hat ein Ablauf, wenn er alle Funktionen nutzt?"""
    zusammen = set().union(*(FUNKTIONEN[n].beine for n in namen))
    fehlt = ALLE - zusammen
    if not fehlt:
        return ["ACHTUNG: alle drei Eigenschaften in einem Ablauf – ein Bein entfernen oder Bestätigung einbauen"]
    return [f"ok: {len(zusammen)} von 3 – es fehlt {', '.join(sorted(fehlt))}"]
