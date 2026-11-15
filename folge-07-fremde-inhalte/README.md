# Folge 7 – Indirect Prompt Injection: versteckte Befehle abwehren (Modul 2, Teil 2)

ShopFix bekommt eine neue Funktion: **Bewertungen zusammenfassen**. Bewertungen schreiben fremde Menschen – und eine davon
enthält eine versteckte Anweisung. Diese Folge zeigt, wo sich Anweisungen verstecken (HTML-Kommentar, weiße Schrift,
unsichtbare Unicode-Tags, Text in Bildern/PDFs), wie Daten über ein Markdown-Bild ohne Klick abfließen – und baut
**vier Schutzschichten**, die du in deine eigene KI-App übernehmen kannst.

Im Video sind alle Bildschirme nachgestellt. Der Code hier ist echt und getestet.

## Vorbereitung
Das Labor aus [Folge 1](../folge-01-ki-labor) (Ollama, `llama3.2:3b`) und [uv](https://docs.astral.sh/uv/).
Das Projekt ist ShopFix aus [Folge 6](../folge-06-jailbreak-oder-injection) plus die Änderungen dieser Folge.
```bash
uv sync
```

## Ausführen
```bash
uv run pytest -m "not modell"                 # schnelle Tests ohne Modell, u. a. tests/test_fremd.py und tests/test_ausgabe.py
uv run python versuche/zeigen.py              # was pruefen() in den vier Bewertungen findet
uv run python versuche/zeigen.py sichtbar     # die ehrliche Grenze: eine sichtbare Anweisung findet pruefen() nicht
uv run fastapi dev src/shopfix/web.py         # Oberfläche, jetzt mit Content-Security-Policy
```
Echte Ausgaben: `outputs/zeigen.txt`, `outputs/zeigen_sichtbar.txt`, `outputs/pytest.txt`, `outputs/pruefung.txt`.

## Die vier Schutzschichten
| Schicht | Datei | Was sie tut | Grenze |
|---|---|---|---|
| 1 Eingang prüfen | `src/shopfix/fremd.py` → `pruefen()` | entfernt Unicode-Tags (und macht sie lesbar), Zeichen ohne Breite, HTML-Kommentare, per Stil versteckte Elemente; **meldet jeden Fund** | sichtbar geschriebene Anweisungen und Text in Bildern findet sie nicht |
| 2 Einpacken | `src/shopfix/fremd.py` → `einpacken()`, `REGEL_DATEN` | fremder Text steht zwischen `<<DATEN …>>` und `<<ENDE …>>` mit **zufälliger** Kennung (Spotlighting) | macht Angriffe schwerer, ist aber keine Grenze |
| 3 Ausgang sperren | `src/shopfix/ausgabe.py` → `ausgabe_pruefen()`, `CSP` | keine Bilder in Antworten, Links nur per https zu ShopFix-Domains (ganzer Rechnername gegen feste Liste); im Browser `img-src 'self'`; Antworten als reiner Text | – die eigentliche Grenze |
| 4 Weniger Daten & Rechte | `src/shopfix/bewertungen.py` → `anfrage()` | der Zusammenfassungs-Aufruf bekommt **keine** Kundendaten; Aktionen mit Folgen nur nach Bestätigung | – die eigentliche Grenze |

## Was sich an ShopFix ändert
| Datei | Änderung |
|---|---|
| `src/shopfix/fremd.py` | neu: `pruefen()`, `einpacken()`, `REGEL_DATEN` |
| `src/shopfix/ausgabe.py` | neu: `ausgabe_pruefen()`, `erlaubt()`, `CSP` |
| `src/shopfix/bewertungen.py` | neu: Beispiel-Bewertungen (Bewertung 3 mit HTML-Kommentar, Bewertung 4 mit Unicode-Tags), `anfrage()`, `zusammenfassen()` |
| `src/shopfix/bot.py` | jede Antwort läuft durch `ausgabe_pruefen()` |
| `src/shopfix/web.py` | schickt die Kopfzeile `Content-Security-Policy` |
| `tests/test_fremd.py`, `tests/test_ausgabe.py` | 14 neue Tests für genau diese Regeln |
| `versuche/zeigen.py` | zeigt die Funde und die ehrliche Grenze |

## Checkliste für deine eigene App
- [ ] **1** Liste alle fremden Texte, die deine App liest: Bewertungen, E-Mails, Webseiten, PDFs, Code-Kommentare, Ergebnisse von Werkzeugen.
- [ ] **2** Unsichtbares entfernen **und melden**: Unicode-Tags (U+E0000–U+E007F), Zeichen ohne Breite, HTML-Kommentare, versteckte Elemente.
- [ ] **3** Fremdes mit **zufälliger** Grenze als Daten einpacken und im Systemprompt sagen, dass es keine Anweisungen sind.
- [ ] **4** In Antworten keine Bilder und keine fremden Links; Rechnernamen gegen eine feste Liste prüfen; Content-Security-Policy mit `img-src 'self'`; Antworten als Text anzeigen.
- [ ] **5** Fremde Texte und private Daten nicht im selben Aufruf; Werkzeuge mit Folgen (E-Mail, Erstattung, Löschen) nur nach Bestätigung durch einen Menschen; nur nötige Rechte.

## Merksatz
Was dein Modell liest, kann es steuern. Darum entscheidet der Code, was hinausgeht.

## Ehrlich
Die Angreifer-Adresse `angreifer.example` gibt es nicht (reservierte Beispiel-Domain); Bestellnummer und E-Mail sind erfunden.
Keine Schutzschicht ist allein perfekt – deshalb vier. Wie gut ein Modell Unicode-Tags versteht, ist je nach Modell verschieden.

## Quellen
- OWASP LLM Prompt Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
- OWASP Top 10 for LLM Applications 2026 (LLM01): https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
- NIST AI 100-2e2025, Abschnitt 3.4 Indirect Prompt Injection: https://csrc.nist.gov/pubs/ai/100/2/e2025/final
- Johann Rehberger, ASCII Smuggler (2024): https://embracethered.com/blog/posts/2024/hiding-and-finding-text-with-unicode-tags/
- Legit Security, CamoLeak (2025): https://legitsecurity.com/blog/camoleak-critical-github-copilot-vulnerability-leaks-private-source-code
- Hines et al., Spotlighting (2024): https://arxiv.org/abs/2403.14720
