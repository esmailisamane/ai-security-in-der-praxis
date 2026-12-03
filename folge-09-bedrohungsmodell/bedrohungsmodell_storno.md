# Bedrohungsmodell: „Bestellung stornieren“ im ShopFix-Chat (ausgefüllte Vorlage, Folge 9)

**Funktion:** Kundin kann eine offene Bestellung stornieren.  **Stand:** ShopFix v1.2

## 1 · Woran arbeiten wir?
```mermaid
flowchart LR
  subgraph internet["fremd: jeder kann schreiben"]
    Bewertende["Bewertende"]
    Bewertungen["Bewertungen"]
  end
  subgraph browser["Kundin: angemeldet, Eingaben ungeprüft"]
    Kundin["Kundin"]
  end
  subgraph modell["Modell: Ausgabe nicht vertrauenswürdig"]
    Modell["Modell"]
  end
  subgraph server["unser Code"]
    web_py["web.py"]
    bot_py["bot.py"]
  end
  subgraph daten["unsere Datenbank"]
    Bestellungen["Bestellungen"]
  end
  Kundin -->|"1: Chat-Nachricht"| web_py
  web_py -->|"2: Chat-Nachricht"| bot_py
  bot_py -->|"3: System-Prompt + Nachricht"| Modell
  Modell -->|"4: Antwort"| bot_py
  Bewertende -->|"5: Bewertungstext"| Bewertungen
  Bewertungen -->|"6: Bewertungen"| bot_py
  web_py -->|"7: Antwort"| Kundin
  Kundin -->|"8: Klick: Stornieren 4711"| web_py
  web_py -->|"9: Status = storniert"| Bestellungen
```
(erzeugt mit `uv run python versuche/zeigen.py mermaid`)

## 2 · Was kann schiefgehen?
**Entwurf 1** – das Modell liest die Bestellnummer aus dem Chat und storniert selbst (Fluss 9: Modell → Bestellungen):
- **E:** Eine versteckte Anweisung in einer Bewertung (Fluss 6) landet im selben Kontext und lässt das Modell stornieren – auch eine fremde Bestellung.
- **Trifecta:** Bestellung lesen (privat) + Bewertungen (fremd) + Stornieren (verändert etwas) in einem Ablauf.
- `pruefen()` meldet: `PROBLEM Fluss 9: Modell -> Bestellungen ändert Daten, Eingang aus Zone 'modell' wird nicht im Code geprüft`

**Entwurf 2** – Fluss 8 und 9 wie im Diagramm:

| Fluss | STRIDE | Bedrohung |
|---|---|---|
| 8 Kundin → web.py | S | jemand gibt sich als Anna aus |
| 8 | E | Anna storniert die Bestellung von Ben (Nummer raten) |
| 8 | I | die Fehlermeldung verrät, dass Bestellung 5120 existiert |
| 8 | D | tausende Klicks pro Minute |
| 9 web.py → Bestellungen | T / R | Status wird geändert, später weiß niemand, wer es war |

## 3 · Was tun wir dagegen?
| Fluss | Bedrohung | Entscheidung | Maßnahme | Test |
|---|---|---|---|---|
| 9 (Entwurf 1) | Modell storniert | entfernen | Modell darf nur vorschlagen, nie stornieren | `test_entwurf_1_wird_gemeldet` |
| 8 | S | beheben | Sitzung nötig, sonst „nicht angemeldet“ | `test_ohne_anmeldung_nichts` |
| 8 | E | beheben | Besitz prüfen: `b.kunde == angemeldet` | `test_fremde_bestellung_sieht_aus_wie_keine` |
| 8 | I | beheben | gleiche Meldung für „gibt es nicht“ und „gehört dir nicht“ | `test_fremde_bestellung_sieht_aus_wie_keine` |
| 8 | D | akzeptieren (vorerst) | Begrenzung pro Sitzung kommt mit dem LLM-Gateway (Modul 9) | Ticket |
| 9 | R | beheben | Protokollzeile mit Zeit, Kundin, Nummer | `test_eigene_offene_bestellung_wird_storniert` |
| 8 | Geschäftsregel | beheben | nur Status „offen“ | `test_versendete_bestellung_bleibt` |

## 4 · Haben wir gut genug gearbeitet?
- [x] jeder Fluss über eine Grenze hat eine Zeile
- [x] jede „beheben“-Zeile hat einen Test (`uv run pytest -m "not modell"`)
- [x] „akzeptieren“ begründet (D, bis Modul 9)
- [x] `pruefen(STORNO_ENTWURF_2)` → `ok: jede Vertrauensgrenze hat eine Prüfung im Code`
