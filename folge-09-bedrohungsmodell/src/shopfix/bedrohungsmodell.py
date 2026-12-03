"""Das Bedrohungsmodell von ShopFix als Code (Folge 9).

Die vier Fragen (Threat Modeling Manifesto, nach Adam Shostack):
  1. Woran arbeiten wir?               -> TEILE und FLUESSE: das Datenfluss-Diagramm
  2. Was kann schiefgehen?             -> grenzen(), fragen() mit STRIDE, pruefen()
  3. Was tun wir dagegen?              -> jeder Fluss nennt seine Prüfung (oder es bleibt offen)
  4. Haben wir gut genug gearbeitet?   -> pruefen() meldet nichts mehr, Tests sind grün

Eine Vertrauensgrenze liegt überall dort, wo Daten von einer Zone in eine andere wechseln.
Genau dort muss unser Code prüfen – nicht das Modell.
"""
from dataclasses import dataclass

# Zonen: wem vertrauen wir wie weit? Das Modell bekommt eine eigene Zone: Seine Ausgabe ist nur so
# vertrauenswürdig wie der fremdeste Text in seinem Kontext.
ZONEN = {
    "internet": "fremd: jeder kann schreiben",
    "browser": "Kundin: angemeldet, Eingaben ungeprüft",
    "modell": "Modell: Ausgabe nicht vertrauenswürdig",
    "server": "unser Code",
    "daten": "unsere Datenbank",
}


@dataclass(frozen=True)
class Teil:
    name: str
    art: str   # "extern", "prozess" oder "speicher" – die Bausteine eines Datenfluss-Diagramms
    zone: str


@dataclass(frozen=True)
class Fluss:
    nr: int
    von: str
    nach: str
    daten: str
    privat: bool = False      # enthält private Daten?
    aendert: bool = False     # verändert etwas (Datenbank, Bestellung, Geld)?
    prueft: str = ""          # welche Prüfung im Code sitzt an diesem Fluss? leer = keine


TEILE = {t.name: t for t in [
    Teil("Kundin", "extern", "browser"),
    Teil("Bewertende", "extern", "internet"),
    Teil("web.py", "prozess", "server"),
    Teil("bot.py", "prozess", "server"),
    Teil("Modell", "prozess", "modell"),
    Teil("Bewertungen", "speicher", "internet"),  # liegt bei uns, aber schreiben darf jeder
    Teil("Bestellungen", "speicher", "daten"),
]}

# ShopFix v1.1, wie er nach Folge 8 läuft.
FLUESSE = [
    Fluss(1, "Kundin", "web.py", "Chat-Nachricht", prueft="Länge (FastAPI), Rollen-Marker (Folge 3)"),
    Fluss(2, "web.py", "bot.py", "Chat-Nachricht"),
    Fluss(3, "bot.py", "Modell", "System-Prompt + Nachricht", prueft="Token-Grenze (Folge 4)"),
    Fluss(4, "Modell", "bot.py", "Antwort", prueft="Sprache (Folge 3), ausgabe_pruefen (Folge 7/8)"),
    Fluss(5, "Bewertende", "Bewertungen", "Bewertungstext"),
    Fluss(6, "Bewertungen", "bot.py", "Bewertungen", prueft="fremd.pruefen + einpacken (Folge 7)"),
    Fluss(7, "web.py", "Kundin", "Antwort", prueft="CSP + reiner Text (Folge 7)"),
]

# Neue Funktion "Bestellung stornieren" – zwei Entwürfe, bevor eine Zeile Code geschrieben wird.
STORNO_ENTWURF_1 = FLUESSE + [
    Fluss(8, "Bestellungen", "bot.py", "Bestellung der Kundin", privat=True, prueft="nur eigene Bestellungen"),
    Fluss(9, "Modell", "Bestellungen", "storniere(bestell_nr)", aendert=True),
]
STORNO_ENTWURF_2 = FLUESSE + [
    Fluss(8, "Kundin", "web.py", "Klick: Stornieren 4711", aendert=True, prueft="Sitzung, Besitz, Status (storno.py)"),
    Fluss(9, "web.py", "Bestellungen", "Status = storniert", aendert=True, prueft="stornieren() + Protokoll"),
]

# STRIDE (Microsoft): sechs Fragen, je eine pro Buchstabe.
STRIDE = {
    "S": "Spoofing – kann jemand vortäuschen, wer er ist?",
    "T": "Tampering – kann jemand die Daten unterwegs verändern?",
    "R": "Repudiation – können wir später beweisen, wer was getan hat?",
    "I": "Information Disclosure – können private Daten hier rausgehen?",
    "D": "Denial of Service – kann jemand das hier lahmlegen oder teuer machen?",
    "E": "Elevation of Privilege – kann jemand hier mehr tun, als er darf?",
}


def zone(name: str) -> str:
    return TEILE[name].zone


def grenzen(fluesse: list[Fluss]) -> list[Fluss]:
    """Alle Flüsse, die eine Vertrauensgrenze überqueren (Zone vorher != Zone nachher)."""
    return [f for f in fluesse if zone(f.von) != zone(f.nach)]


def fragen(f: Fluss) -> list[str]:
    """Welche STRIDE-Fragen passen zu diesem Fluss? Eingänge in unseren Code: S, T, D, E.
    Was etwas verändert: zusätzlich R. Was private Daten trägt: zusätzlich I."""
    buchstaben = ["S", "T", "D", "E"] if zone(f.nach) in ("server", "daten") else ["T"]
    if f.aendert:
        buchstaben.append("R")
    if f.privat:
        buchstaben.append("I")
    return [STRIDE[b] for b in sorted(set(buchstaben), key="STRIDE".index)]


def pruefen(fluesse: list[Fluss]) -> list[str]:
    """Design-Prüfung: Was ist an den Vertrauensgrenzen noch offen?"""
    meldungen = []
    for f in grenzen(fluesse):
        von, nach = zone(f.von), zone(f.nach)
        if f.aendert and von in ("internet", "browser", "modell") and not f.prueft:
            meldungen.append(f"PROBLEM Fluss {f.nr}: {f.von} -> {f.nach} ändert Daten, "
                             f"Eingang aus Zone '{von}' wird nicht im Code geprüft")
        elif f.privat and nach == "internet":
            meldungen.append(f"PROBLEM Fluss {f.nr}: private Daten verlassen ShopFix ({f.daten})")
        elif not f.prueft:
            meldungen.append(f"offen   Fluss {f.nr}: {f.von} -> {f.nach} ({f.daten}) ohne Prüfung")
    return meldungen or ["ok: jede Vertrauensgrenze hat eine Prüfung im Code"]


def als_mermaid(fluesse: list[Fluss]) -> str:
    """Das Datenfluss-Diagramm als Mermaid-Text – GitHub zeigt es direkt als Bild an."""
    zeilen = ["flowchart LR"]
    for z, text in ZONEN.items():
        zeilen.append(f'  subgraph {z}["{text}"]')
        zeilen += [f'    {t.name.replace(".", "_")}["{t.name}"]' for t in TEILE.values() if t.zone == z]
        zeilen.append("  end")
    for f in fluesse:
        zeilen.append(f'  {f.von.replace(".", "_")} -->|"{f.nr}: {f.daten}"| {f.nach.replace(".", "_")}')
    return "\n".join(zeilen)
