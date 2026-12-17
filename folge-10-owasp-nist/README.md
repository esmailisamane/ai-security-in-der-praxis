# Folge 10 – OWASP Top 10 for LLM Applications 2026 + NIST-Einteilung, an ShopFix angewendet (Modul 3, Teil 2)

Listen wie die OWASP Top 10 helfen nur, wenn jeder Eintrag auf eine Stelle in deinem eigenen Code zeigt. Diese Folge legt
ShopFix auf die **OWASP Top 10 for LLM Applications 2026**: für jedes der zehn Risiken, wo es auftaucht, welcher Schutz
dort sitzt, in welcher Folge wir ihn gebaut haben – oder warum es noch offen ist. Die erste Karte, aus dem Gedächtnis
geschrieben, vergisst zwei Risiken; `pruefen()` findet sie.

## Vorbereitung
Das Labor aus [Folge 1](../folge-01-ki-labor) (Ollama, `llama3.2:3b`) und [uv](https://docs.astral.sh/uv/).
Das Projekt ist ShopFix aus [Folge 9](../folge-09-bedrohungsmodell) plus die Änderungen dieser Folge (ShopFix v1.3).
```bash
uv sync
```

## Ausführen
```bash
uv run pytest -m "not modell"              # schnelle Tests ohne Modell, neu: tests/test_risikokarte.py
uv run python versuche/zeigen.py erste     # pruefen() auf der ersten Karte -> zwei Risiken fehlen
uv run python versuche/zeigen.py pruefen   # pruefen() auf der verbesserten Karte
uv run python versuche/zeigen.py bericht   # die ganze Karte, ein Block pro Risiko
```
Echte Ausgaben: `outputs/zeigen_*.txt`, `outputs/pytest.txt`.

## Für dein eigenes Projekt
- **[VORLAGE_owasp_check.md](VORLAGE_owasp_check.md)** – die zehn Risiken als Tabelle mit je einer Frage:
  wo in deiner App, welcher Schutz, Status, Plan.

## Was sich an ShopFix ändert
| Datei | Änderung |
|---|---|
| `src/shopfix/risikokarte.py` | neu: die zehn OWASP-Risiken 2026, NIST-Ziele, `Eintrag`, `SHOPFIX_V1` (erste Karte), `SHOPFIX` (verbessert), `pruefen()`, `bericht()`, `zaehlen()` |
| `versuche/zeigen.py` | neu: die drei Ansichten |
| `tests/test_risikokarte.py` | 7 neue Tests |

## Status (unsere Wörter)
- `geschützt` – ein Schutz im Code macht das Risiko kleiner. Nie „gelöst“: Laut OWASP 2026 gibt es keinen zuverlässigen
  Schutz gegen Prompt Injection. Wir bauen für den Tag, an dem ein Schutz umgangen wird.
- `offen` – betrifft uns heute, noch kein Schutz. Braucht Begründung und Plan.
- `noch_nicht` – ShopFix hat die Funktion noch nicht (kein Vektorspeicher). Wieder prüfen, wenn sie kommt.

## Ehrlich
Die Fragen pro Risiko und das NIST-Ziel pro ShopFix-Eintrag sind unsere eigene Einordnung, kein Text von OWASP oder NIST.
Die Karte ist ein Lern-Werkzeug für kleine Projekte; sie ersetzt weder das OWASP-Dokument noch ein echtes Review.

## Quellen
- OWASP Top 10 for LLM Applications 2026 (v1.0): https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
- NIST AI 100-2e2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations (März 2025): https://csrc.nist.gov/pubs/ai/100/2/e2025/final
- NIST AI 600-1, Generative AI Profile (Juli 2024): https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- MITRE ATLAS (Daten 2026.06): https://atlas.mitre.org · https://github.com/mitre-atlas/atlas-data
- CWE-1427, Improper Neutralization of Input Used for LLM Prompting: https://cwe.mitre.org/data/definitions/1427.html
