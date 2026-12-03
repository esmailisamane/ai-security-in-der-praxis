# Folge 9 – Bedrohungsmodell für KI-Apps: Datenflüsse, Vertrauensgrenzen, 30-Minuten-Vorlage (Modul 3, Teil 1)

Bevor du eine neue KI-Funktion baust: Wo kommt fremder Text herein, wo gehen private Daten hin, und wo muss dein Code prüfen?
Diese Folge zeichnet ShopFix als **Datenfluss-Diagramm**, findet die **Vertrauensgrenzen**, stellt an jeder Grenze die
sechs **STRIDE**-Fragen und spielt eine neue Funktion – **Bestellung stornieren** – in 30 Minuten durch. Der erste Entwurf
fällt dabei durch; gebaut wird der zweite.

## Vorbereitung
Das Labor aus [Folge 1](../folge-01-ki-labor) (Ollama, `llama3.2:3b`) und [uv](https://docs.astral.sh/uv/).
Das Projekt ist ShopFix aus [Folge 8](../folge-08-trifecta) plus die Änderungen dieser Folge (ShopFix v1.2).
```bash
uv sync
```

## Ausführen
```bash
uv run pytest -m "not modell"               # schnelle Tests ohne Modell, neu: tests/test_bedrohungsmodell.py
uv run python versuche/zeigen.py grenzen    # welche Flüsse überqueren eine Vertrauensgrenze? + STRIDE-Fragen
uv run python versuche/zeigen.py pruefen    # Design-Prüfung von ShopFix v1.1
uv run python versuche/zeigen.py entwurf    # "Stornieren": Entwurf 1 (fällt durch) und Entwurf 2
uv run python versuche/zeigen.py storno     # die gebaute Funktion mit vier Fällen
uv run python versuche/zeigen.py mermaid    # das Diagramm als Mermaid-Text (GitHub zeigt es als Bild)
```
Echte Ausgaben: `outputs/zeigen_*.txt`, `outputs/pytest.txt`.

## Für dein eigenes Projekt
- **[VORLAGE_bedrohungsmodell.md](VORLAGE_bedrohungsmodell.md)** – die 30-Minuten-Vorlage (5 + 10 + 10 + 5 Minuten, vier Fragen)
- **[bedrohungsmodell_storno.md](bedrohungsmodell_storno.md)** – dieselbe Vorlage, ausgefüllt für „Bestellung stornieren“

## Die vier Fragen im Code (`src/shopfix/bedrohungsmodell.py`)
| Frage | Im Code |
|---|---|
| 1 Woran arbeiten wir? | `TEILE` (extern / prozess / speicher, jeweils mit Zone) und `FLUESSE` (Nummer, von, nach, Daten, privat?, verändert?, Prüfung) |
| 2 Was kann schiefgehen? | `grenzen()` findet Flüsse zwischen zwei Zonen, `fragen()` wählt die passenden STRIDE-Fragen, `pruefen()` meldet Probleme |
| 3 Was tun wir dagegen? | jeder Fluss nennt seine Prüfung im Code – oder bleibt „offen“ |
| 4 Gut genug? | `pruefen()` meldet nur noch `ok`, die Tests sind grün |

Zwei Faustregeln, die im Code stecken:
- **Das Modell hat eine eigene Zone.** Seine Ausgabe ist nur so vertrauenswürdig wie der fremdeste Text in seinem Kontext.
- **Ein Speicher erbt das Vertrauen dessen, der hineinschreibt.** Die Bewertungen liegen bei uns, schreiben darf sie aber jeder – also Zone „fremd“.

## Was sich an ShopFix ändert
| Datei | Änderung |
|---|---|
| `src/shopfix/bedrohungsmodell.py` | neu: Zonen, Teile, Flüsse, STRIDE, `grenzen()`, `fragen()`, `pruefen()`, `als_mermaid()`, zwei Storno-Entwürfe |
| `src/shopfix/storno.py` | neu: `stornieren()` – Anmeldung, Besitz, Status, gleiche Meldung für fremd/unbekannt, Protokoll |
| `src/shopfix/bestellungen.py` | neu: drei erfundene Beispiel-Bestellungen |
| `src/shopfix/web.py` | neu: `POST /storno/{nr}` mit Vorführ-Sitzung (Cookie) – das Modell ruft ihn nie auf |
| `src/shopfix/trifecta.py` | neue Zeile `bestellung_stornieren` (Meta: „etwas verändern“ zählt zum dritten Bein) |
| `tests/test_bedrohungsmodell.py`, `tests/test_web.py` | 14 neue Tests |

## Merksatz
Zeichne, wo die Daten fließen. Wo sie eine Zone verlassen, prüft dein Code – nicht das Modell.

## Ehrlich
Kundinnen, Bestellungen und Sitzungen sind erfunden; die Vorführ-Anmeldung ersetzt keine echte Anmeldung (kommt in Modul 7).
`bedrohungsmodell.py` ist ein Lern-Werkzeug für kleine Projekte, kein Ersatz für Werkzeuge wie OWASP Threat Dragon oder
das Microsoft Threat Modeling Tool. Die Grenze „Denial of Service“ beim Stornieren ist bewusst noch offen (Modul 9).

## Quellen
- Threat Modeling Manifesto: https://threatmodelingmanifesto.org/
- OWASP Threat Modeling Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- Adam Shostack, Four Question Frame: https://github.com/adamshostack/4QuestionFrame
- Microsoft, STRIDE-Kategorien (Threat Modeling Tool): https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats
- Microsoft, Threat Modeling AI/ML Systems and Dependencies: https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml
- OWASP Top 10 for LLM Applications 2026, Anhang B (Architektur und Bedrohungsmodell): https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
- BSI/ANSSI, Design Principles for LLM-based Systems with Zero Trust (08/2025): https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/ANSSI-BSI-joint-releases/LLM-based_Systems_Zero_Trust.html
- NIST SP 800-218 (SSDF 1.1), PW.1.1 und PW.1.2: https://csrc.nist.gov/pubs/sp/800/218/final
