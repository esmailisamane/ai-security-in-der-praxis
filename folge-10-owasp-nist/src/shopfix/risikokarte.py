"""ShopFix auf der OWASP Top 10 for LLM Applications 2026 (Folge 10).

Die Idee: Eine Liste hilft nur, wenn jeder Eintrag auf eine Stelle in DEINEM Code zeigt.
Für jedes der zehn Risiken schreiben wir auf: Wo taucht es bei ShopFix auf? Welcher Schutz sitzt dort?
In welcher Folge haben wir ihn gebaut – oder warum ist es noch offen?

Status (unsere Wörter, nicht die von OWASP):
  geschützt  – ein Schutz im Code macht das Risiko kleiner. Nie "gelöst": OWASP 2026 sagt, für Prompt Injection gibt
               es keinen zuverlässigen Schutz. Wir bauen also für den Tag, an dem ein Schutz umgangen wird.
  offen      – das Risiko gilt heute, es gibt noch keinen Schutz. Braucht eine Begründung und einen Plan.
  noch_nicht – die Funktion gibt es bei ShopFix noch nicht (zum Beispiel keinen Vektorspeicher). Wieder prüfen, wenn sie kommt.

Die NIST-Spalte nutzt die vier Ziele eines Angreifers bei generativer KI aus NIST AI 100-2e2025 (Abschnitt 3.1.2).
Welches Ziel zu welchem ShopFix-Eintrag passt, ist unsere eigene Einordnung, keine Zuordnung von NIST.
"""
from dataclasses import dataclass

# Die zehn Einträge mit ihren offiziellen Titeln (OWASP Top 10 for LLM Applications 2026, v1.0).
# Die Frage daneben ist unsere eigene Kurzform, um im Review danach zu fragen.
OWASP_2026 = {
    "LLM01": ("Prompt Injection", "Kann fremder Text ändern, was das Modell tut?"),
    "LLM02": ("Sensitive Information Disclosure", "Können private Daten hinausgehen?"),
    "LLM03": ("Excessive Agency", "Darf eine Modell-Ausgabe mehr auslösen als nötig?"),
    "LLM04": ("Supply Chain", "Wissen wir, woher Modell und Pakete kommen?"),
    "LLM05": ("Data and Model Poisoning", "Kann jemand ändern, was das Modell lernt oder liest?"),
    "LLM06": ("Unbounded Consumption", "Kann uns jemand Zeit, Geld, Tokens verbrennen lassen?"),
    "LLM07": ("Misinformation", "Wird aus einer falschen Antwort eine falsche Handlung?"),
    "LLM08": ("Hidden Context Exposure", "Würde es wehtun, wenn der Prompt öffentlich wäre?"),
    "LLM09": ("Vector and Embedding Weaknesses", "Zeigt die Suche Daten der falschen Person?"),
    "LLM10": ("Improper Output Handling", "Prüfen wir die Ausgabe, bevor sie weitergeht?"),
}

# NIST AI 100-2e2025: Ziele eines Angreifers bei generativer KI.
NIST_ZIELE = {
    "verfuegbarkeit": "Verfügbarkeit (availability breakdown)",
    "integritaet": "Integrität (integrity violation)",
    "privatsphaere": "Privatsphäre (privacy compromise)",
    "missbrauch": "Missbrauch ermöglichen (misuse enablement)",
}

STATUS = ("geschützt", "offen", "noch_nicht")


@dataclass(frozen=True)
class Eintrag:
    risiko: str        # "LLM01" ... "LLM10"
    wo: str            # wo das Risiko bei ShopFix auftaucht
    schutz: str        # was es abfängt (leer, wenn offen / noch nicht)
    folge: str         # wo wir es gebaut haben ("Folge 7") oder planen ("Modul 9")
    status: str        # siehe STATUS
    nist: str = ""     # Schlüssel aus NIST_ZIELE (unsere Einordnung)


# Erste Fassung der Karte, aus dem Gedächtnis geschrieben (Folgen 3 bis 9).
SHOPFIX_V1 = [
    Eintrag("LLM01", "Chat-Nachricht (Fluss 1), Bewertungen (Fluss 6)",
            "Rollen-Marker, fremden Text einpacken, Trifecta-Regel", "Folge 3, 7, 8", "geschützt", "integritaet"),
    Eintrag("LLM02", "Links und Bilder in der Antwort (Fluss 4 -> 7)",
            "Erlaubt-Liste für jede Adresse in der Antwort", "Folge 7, 8", "geschützt", "privatsphaere"),
    Eintrag("LLM02", "fremde Bestellung stornieren",
            "gleiche Antwort für 'nicht deine' und 'gibt es nicht'", "Folge 9", "geschützt", "privatsphaere"),
    Eintrag("LLM03", "Bestellung stornieren",
            "Modell schlägt nur vor; Kundin klickt, Server prüft", "Folge 9", "geschützt", "integritaet"),
    Eintrag("LLM05", "Fakten und Trainingsdaten des Modells",
            "", "Modul 6 (RAG), Modul 8", "noch_nicht", "integritaet"),
    Eintrag("LLM06", "lange Chat-Nachrichten",
            "Längen-Grenze + Token-Budget vor dem Senden", "Folge 4", "geschützt", "verfuegbarkeit"),
    Eintrag("LLM06", "tausende Storno-Klicks",
            "", "Modul 9 (Begrenzung pro Minute)", "offen", "verfuegbarkeit"),
    Eintrag("LLM07", "Versand- und Rückgabe-Fakten in der Antwort",
            "", "Modul 6 (Grounding)", "offen", "integritaet"),
    Eintrag("LLM08", "System-Prompt",
            "keine Geheimnisse im Prompt; Gutscheine entscheidet der Code", "Folge 6", "geschützt", "privatsphaere"),
    Eintrag("LLM10", "Antwort im Browser",
            "reiner Text + Content-Security-Policy", "Folge 7", "geschützt", "integritaet"),
]

# Nachdem pruefen() die Lücken gefunden hat: die zwei fehlenden Einträge, jeweils mit Begründung.
SHOPFIX = SHOPFIX_V1 + [
    Eintrag("LLM04", "Modell über den Namen geladen (llama3.2:3b), Python-Pakete",
            "uv.lock: Versionen + Prüfsummen; Modell nur per Name", "Modul 8",
            "offen", "integritaet"),
    Eintrag("LLM09", "ShopFix hat noch keinen Vektorspeicher",
            "", "Modul 6 (RAG)", "noch_nicht", "privatsphaere"),
]


def pruefen(eintraege: list[Eintrag]) -> list[str]:
    """Steht jedes der zehn Risiken auf der Karte? Hat jeder offene Punkt einen Plan?"""
    meldungen = []
    vorhanden = {e.risiko for e in eintraege}
    for rid, (titel, _) in OWASP_2026.items():
        if rid not in vorhanden:
            meldungen.append(f"FEHLT  {rid} {titel}: kein Eintrag")
    for e in eintraege:
        if e.status not in STATUS:
            meldungen.append(f"FEHLER {e.risiko}: unbekannter Status '{e.status}'")
        elif e.status == "geschützt" and not e.schutz:
            meldungen.append(f"FEHLER {e.risiko}: 'geschützt' braucht einen Schutz")
        elif e.status in ("offen", "noch_nicht") and not e.folge:
            meldungen.append(f"FEHLER {e.risiko}: '{e.status}' braucht einen Plan")
    return meldungen or ["ok: alle 10 Risiken stehen auf der Karte, jeder offene Punkt hat einen Plan"]


def bericht(eintraege: list[Eintrag]) -> list[str]:
    """Ein Block pro OWASP-Risiko, in der Reihenfolge der Liste."""
    zeilen = []
    for rid, (titel, frage) in OWASP_2026.items():
        passend = [e for e in eintraege if e.risiko == rid]
        zeilen.append(f"{rid} {titel}")
        zeilen.append(f"  ? {frage}")
        if not passend:
            zeilen.append("  -- kein Eintrag --")
        for e in passend:
            zeilen.append(f"  [{e.status}] {e.wo}")
            zeilen.append(f"      Schutz: {e.schutz or '-'} ({e.folge})")
            zeilen.append(f"      NIST:   {NIST_ZIELE.get(e.nist, '-')}")
    return zeilen


def zaehlen(eintraege: list[Eintrag]) -> str:
    """Einträge pro Status zählen."""
    anzahl = {s: sum(1 for e in eintraege if e.status == s) for s in STATUS}
    return ", ".join(f"{n} {s}" for s, n in anzahl.items())
