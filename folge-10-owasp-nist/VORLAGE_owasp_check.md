# OWASP-LLM-Top-10-Check (2026) – Vorlage für deine eigene KI-App

Nutze sie nach dem Bedrohungsmodell aus Folge 9 ([VORLAGE_bedrohungsmodell.md](../folge-09-bedrohungsmodell/VORLAGE_bedrohungsmodell.md)):
Du kennst dann schon deine Datenflüsse und Vertrauensgrenzen. Jetzt gehst du einmal die zehn Risiken durch. Jede Zeile
bekommt eine Stelle in deinem Code – oder eine Begründung.

Zeit: etwa 20 Minuten für eine kleine App. Mach es mit mindestens einer weiteren Person.

| Risiko | Frage | Wo in unserer App? | Schutz (Datei / Funktion) | Status | Plan / Begründung |
|---|---|---|---|---|---|
| LLM01 Prompt Injection | Kann Text, den wir nicht geschrieben haben, ändern, was das Modell tut? | | | | |
| LLM02 Sensitive Information Disclosure | Können private Daten über irgendeinen Weg hinausgehen (Antwort, Links, Logs, Werkzeug-Aufrufe)? | | | | |
| LLM03 Excessive Agency | Kann eine Modell-Ausgabe eine Aktion auslösen, die mehr darf als nötig? | | | | |
| LLM04 Supply Chain | Wissen wir, woher unser Modell, unsere Adapter und Pakete kommen? | | | | |
| LLM05 Data and Model Poisoning | Kann jemand ändern, was das Modell gelernt hat oder als Tatsache liest? | | | | |
| LLM06 Unbounded Consumption | Kann uns jemand Zeit, Geld oder Tokens verbrennen lassen? | | | | |
| LLM07 Misinformation | Kann aus einer falschen Antwort eine falsche Entscheidung werden? | | | | |
| LLM08 Hidden Context Exposure | Würde es wehtun, wenn der ganze Prompt öffentlich wäre? | | | | |
| LLM09 Vector and Embedding Weaknesses | Kann die Ähnlichkeitssuche Daten der falschen Person zeigen? | | | | |
| LLM10 Improper Output Handling | Prüfen wir die Ausgabe, bevor der nächste Teil sie benutzt? | | | | |

Status: `geschützt` (ein Schutz macht das Risiko kleiner – nie „gelöst“) · `offen` (betrifft uns, noch kein Schutz) ·
`noch_nicht` (die Funktion gibt es noch nicht – wieder prüfen, wenn sie kommt).

## Regeln
1. Keine Zeile bleibt leer. „Betrifft uns nicht“ ist erlaubt – mit Begründung.
2. `geschützt` braucht einen Schutz, auf den man im Code zeigen kann, und einen Test.
3. `offen` und `noch_nicht` brauchen einen Plan: wann und wer.
4. Sobald dein Modell selbst handelt (Werkzeuge, Gedächtnis, andere Agenten), nimm zusätzlich die
   OWASP Top 10 for Agentic Applications – diese Liste betrachtet das Modell als Bauteil.
5. Schreib in Tickets die Kennung (zum Beispiel `LLM01:2026`). Mehr Details? Anhang A des OWASP-Dokuments ordnet
   jedes Risiko MITRE ATLAS, CWE und NIST zu.

Quelle: OWASP Top 10 for LLM Applications 2026 (v1.0) – https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
Die Fragen sind unsere eigene Kurzform, kein Text von OWASP.
