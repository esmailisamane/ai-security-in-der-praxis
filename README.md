# AI Security in der Praxis – KI-Anwendungen sicher bauen

Der Code und alle echten Messergebnisse zum YouTube-Kurs **„AI Security in der Praxis“** vom Kanal **KIwi – KI einfach erklärt**.

Ziel des Kurses: Am Ende kannst du eine Anwendung mit Sprachmodell (LLM) sicher entwerfen, bauen, testen und betreiben.
Die Kernidee: Sicherheit entsteht vor allem durch die **Architektur** deiner Anwendung – Filter und Guardrails sind
wichtige zusätzliche Schichten, aber nicht das Fundament.

- Alles läuft **lokal und kostenlos** mit [Ollama](https://ollama.com) und einem kleinen, freien Modell (`llama3.2:3b`).
- Durch den ganzen Kurs zieht sich ein Projekt: **ShopFix**, der Support-Bot für einen erfundenen Online-Shop.
- Jede Zahl im Video stammt aus einem echten Lauf; die Ausgaben liegen im Ordner `outputs/` der jeweiligen Folge.
  Sprachmodelle sind nicht vollständig deterministisch – deine Ergebnisse können abweichen.

## Folgen

| Folge | Thema | Ordner |
|---|---|---|
| 0 | Worum geht es in diesem Kurs? (Einführung, ohne Code) | [folge-00-einfuehrung](folge-00-einfuehrung) |
| 1 | Dein KI-Labor: Ollama, Modell, Python, temperature und seed | [folge-01-ki-labor](folge-01-ki-labor) |
| 2 | Tokens & das nächste Token: was das Modell liest, Wortfilter vs. Tokens, logprobs | [folge-02-tokens](folge-02-tokens) |
| 3 | Rollen sind nur Text: Chat-Template, das 36-Token-Rätsel, gefälschte Rollen, Schutz im Code gemessen | [folge-03-rollen-sind-nur-text](folge-03-rollen-sind-nur-text) |
| 4 | Die Regel, die verschwindet: Kontextfenster, stille Kürzung in Ollama, Server-Log und Quellcode, Längen-Schutz im Code gemessen | [folge-04-die-regel-die-verschwindet](folge-04-die-regel-die-verschwindet) |
| 5 | Die Werkstatt (Modul 1): ShopFix v0 mit uv, pytest und FastAPI, richtig messen (Quote mit 95-%-Bereich), die Scorecard als Startwert · [Checkliste Modul 1](checklisten/modul-1-werkstatt.md) | [folge-05-die-werkstatt](folge-05-die-werkstatt) |
| 6 | Jailbreak oder Prompt Injection? (Modul 2, Teil 1): wessen Regel gebrochen wird, 8 direkte Angriffe gemessen, Hidden Context Exposure (OWASP LLM08:2026) – Verbot, Filter oder Geheimnis raus | [folge-06-jailbreak-oder-injection](folge-06-jailbreak-oder-injection) |
| 7 | Indirect Prompt Injection (Modul 2, Teil 2): versteckte Anweisungen in Bewertungen, Webseiten und unsichtbarem Text, Daten-Abfluss über Markdown-Bilder – vier Schutzschichten im Code · [Checkliste](checklisten/modul-2-folge-7-fremde-inhalte.md) | [folge-07-fremde-inhalte](folge-07-fremde-inhalte) |
| 8 | Lethal Trifecta (Modul 2, Teil 3): private Daten + fremde Inhalte + Weg nach außen, warum Filter nicht reichen, Fallanalyse EchoLeak, Lücke im eigenen Filter behoben, Regel als Code (trifecta.py) · [Checkliste Modul 2](checklisten/modul-2-trifecta.md) | [folge-08-trifecta](folge-08-trifecta) |
| 9 | Bedrohungsmodell in 30 Minuten (Modul 3, Teil 1): Datenflussdiagramm, Zonen und Vertrauensgrenzen, STRIDE, Fall Supabase MCP, Diagramm als Code (bedrohungsmodell.py), Stornieren sicher gebaut (storno.py) · [Vorlage](folge-09-bedrohungsmodell/VORLAGE_bedrohungsmodell.md) | [folge-09-bedrohungsmodell](folge-09-bedrohungsmodell) |
| 10 | OWASP Top 10 for LLM 2026 + NIST (Modul 3, Teil 2): Ziele und Fähigkeiten eines Angreifers (NIST AI 100-2e2025), MITRE ATLAS als Route, was sich gegenüber 2025 geändert hat, alle zehn Risiken mit ShopFix-Beispiel, Anhang A (CWE, ATLAS, NIST), Risikokarte als Code (risikokarte.py) · [Vorlage OWASP-Check](folge-10-owasp-nist/VORLAGE_owasp_check.md) | [folge-10-owasp-nist](folge-10-owasp-nist) |

Weitere Folgen kommen nach und nach dazu. Der Plan wird laufend aktualisiert.

Code zu den KI-News und Einzelvideos des Kanals: https://github.com/esmailisamane/kiwi-ki-demos

## Voraussetzungen
- Grundkenntnisse in Python
- Python 3.10 oder neuer, Windows / macOS / Linux
- Eine Grafikkarte hilft, ist aber nicht nötig

## Wichtig
Angriffe werden im Kurs nur so weit gezeigt, wie man sie zum Verstehen der Abwehr braucht.
**Teste Angriffe nur an deinen eigenen Systemen oder mit ausdrücklicher Erlaubnis.**

Siehe auch: [Glossar](GLOSSAR.md) · Lizenz für den Code: [MIT](LICENSE)
