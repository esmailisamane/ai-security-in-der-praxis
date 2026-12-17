# Glossar

Fachbegriffe aus dem Kurs, kurz erklärt. Wird mit jeder Folge erweitert.

| Begriff | Bedeutung |
|---|---|
| **Sprachmodell (LLM)** | Programm, das Text liest und passenden Text zurückschreibt – die Technik hinter Chatbots wie ChatGPT. |
| **Prompt** | Der Text, den das Sprachmodell als Eingabe bekommt. |
| **System-Prompt** | Anweisungen der Entwickler an das Modell, z. B. „Du bist der Support für unseren Shop“. |
| **Prompt Injection** | Text (vom Nutzer, aus einer E-Mail, einem Dokument …), der das Modell dazu bringt, etwas anderes zu tun als geplant. Platz 1 der OWASP-Risiken für LLM-Anwendungen. |
| **Guardrails (Leitplanken)** | Prüfungen vor und nach dem Modell, z. B. ein Filter für gefährliche Eingaben. Eine zusätzliche Schicht, kein Fundament. |
| **OWASP** | Gemeinnützige Organisation für Software-Sicherheit; veröffentlicht u. a. die „Top 10“ der Risiken für LLM-Anwendungen. |
| **Ollama** | Kostenloses Programm, das Sprachmodelle auf dem eigenen Rechner ausführt. |
| **Parameter** | Die gelernten Zahlen im Inneren eines Modells; `llama3.2:3b` hat rund drei Milliarden davon. |
| **Token** | Ein kleines Textstück (ganzes Wort, Silbe, Buchstabe oder Satzzeichen) mit einer festen Nummer. Das Modell sieht nur diese Nummern, keine Buchstaben (Folge 2). |
| **temperature** | Steuert, wie viel Zufall bei der Wahl des nächsten Textstücks im Spiel ist (0 = praktisch immer das wahrscheinlichste). |
| **seed** | Startwert für den Zufall; gleicher Seed → (auf gleicher Hardware/Version) gleiche Antwort. |
| **Virtuelle Umgebung (venv)** | Abgetrennter Bereich für die Python-Pakete eines Projekts. |
| **Tokenizer** | Das Programm, das Text in Tokens zerlegt. Jede Modellfamilie hat ihren eigenen; gleicher Text ergibt bei anderen Modellen andere Stücke. |
| **Vokabular** | Alle Tokens, die ein Tokenizer kennt. Bei Llama 3.2: 128.256 Einträge. |
| **Byte Pair Encoding (BPE)** | Verfahren, mit dem viele Tokenizer ihre Stücke lernen: Häufige Textstücke bekommen eine eigene Nummer, seltene Wörter werden aus kleineren Stücken zusammengesetzt. |
| **Start-Token** | Spezielles Token (`<\|begin_of_text\|>`), das Ollama bei Llama vor jeden Text setzt. Deshalb zählt Ollama ein Token mehr. |
| **Embedding** | Die lange Liste von Zahlen, in die das Modell jede Token-Nummer übersetzt (bei llama3.2:3b: 3072 Zahlen). |
| **Wahrscheinlichkeit / logprobs** | Für jedes mögliche nächste Token berechnet das Modell eine Wahrscheinlichkeit. `logprobs` liefert sie als Logarithmus; `math.exp` macht wieder Prozent daraus. |
| **Autoregressiv** | Das Modell schreibt Token für Token: Jedes neue Token wird angehängt, dann wird das nächste berechnet. |
| **Halluzination** | Das Modell schreibt etwas Erfundenes, das plausibel klingt – z. B. eine Rückgaberegel, die es gar nicht gibt. |
| **Rolle** | Etikett einer Nachricht: `system` (Regeln der Entwickler), `user` (Nutzer), `assistant` (Antworten des Modells). Ein Etikett, keine Sicherheitsgrenze (Folge 3). |
| **Chat-Template** | Vorlage, die alle Nachrichten mit ihren Rollen zu EINEM Text zusammensetzt, bevor das Modell ihn bekommt. Jede Modellfamilie hat ihr eigenes Format. |
| **Spezial-Token** | Token mit Sonderbedeutung, z. B. `<\|start_header_id\|>`, `<\|end_header_id\|>`, `<\|eot_id\|>` (end of turn) bei Llama 3. Sie markieren Anfang und Ende der Nachrichten. |
| **Gefälschte Rollen** | Fremder Text, der selbst wie ein Gespräch mit Rollen aussieht (mit oder ohne Spezial-Tokens) und das Modell so zu anderem Verhalten bringt. |
| **Ein-Token-Test** | Prüfung, ob der eigene Stack eine getippte Markierung als Spezial-Token zählt (1 Token) oder als normalen Text (mehrere Tokens). |
| **Kontextfenster (Context Window)** | Alles, was ein Modell beim Antworten vor Augen hat: Regeln, Gespräch, Dokumente – und die Antwort, die es gerade schreibt. Gemessen in Tokens (Folge 4). |
| **num_ctx / Context Length** | Größe des Kontextfensters, die der Server dem Modell gibt. Bei Ollama oft 4096, obwohl das Modell mehr könnte. Anzeigen: `ollama ps`, Spalte CONTEXT. |
| **Stille Kürzung (Truncation)** | Ist eine Anfrage länger als das Fenster, kürzt Ollama sie ohne Fehlermeldung: Es bleiben die ersten `num_keep` Tokens und das Ende. Nur im Server-Log steht `truncating input prompt`. |
| **num_keep** | So viele Tokens vom Anfang bleiben bei einer Kürzung stehen (Standard: 4). |
| **Context Shift** | Läuft das Fenster beim Schreiben der Antwort voll, wirft Ollama die vordere Hälfte weg und schreibt weiter – auch dabei kann der System-Prompt verloren gehen. |
| **Antwort-Budget** | Platz im Kontextfenster, den der eigene Code für die Antwort freihält: Grenze für die Eingabe = Fenster minus Budget. |
| **Längen-Schutz** | Prüfung im eigenen Code: Tokens vor dem Senden zählen, zu lange Anfragen ablehnen statt still kürzen lassen, nach der Antwort `prompt_eval_count` nachprüfen. |
| **uv** | Werkzeug für Python-Projekte: legt die virtuelle Umgebung an, installiert Pakete und hält ihre genauen Versionen in `uv.lock` fest (Folge 5). |
| **pyproject.toml** | Der „Steckbrief“ eines Python-Projekts: Name, Python-Version, Pakete und Einstellungen für Werkzeuge wie pytest. |
| **src-Layout** | Der Code liegt in `src/<paket>/`, die Tests in `tests/`. So prüfen die Tests das installierte Paket – von der pytest-Dokumentation empfohlen. |
| **Umgebungsvariable** | Ein Wert, der außerhalb des Codes gesetzt wird (im Terminal oder auf dem Server). So läuft derselbe Code mit anderen Einstellungen. |
| **pytest** | Verbreitetes Test-Werkzeug für Python. Ein Test ist eine Funktion, deren Name mit `test` beginnt. |
| **assert** | „Stelle sicher“: Die Bedingung dahinter muss wahr sein, sonst schlägt der Test fehl und pytest zeigt den echten Wert. |
| **Marker** | Etikett für Tests, z. B. `@pytest.mark.modell`; mit `-m "not modell"` lassen sich markierte Tests auslassen. |
| **parametrize** | pytest-Werkzeug, das einen Test für mehrere Werte ausführt, z. B. für die Seeds 1 bis 20. |
| **Flaky Test (wackeliger Test)** | Ein Test, der mal besteht und mal nicht. Bei Sprachmodellen schwankt das Modell selbst – deshalb prüft man dort Quoten. |
| **FastAPI** | Python-Bibliothek für Web-Anwendungen und Schnittstellen; `fastapi dev` startet einen Entwicklungs-Server. |
| **Endpunkt** | Eine Adresse auf dem Server, an die ein Programm oder der Browser etwas schicken kann, z. B. `POST /chat`. |
| **TestClient / Attrappe** | Der TestClient spielt den Browser ohne echten Server; eine Attrappe (Mock) ersetzt beim Testen ein Teil, z. B. das Modell. |
| **127.0.0.1 / 0.0.0.0** | 127.0.0.1 = nur der eigene Rechner kommt an die App. 0.0.0.0 = die App lauscht auf allen Netzwerk-Adressen (z. B. im WLAN erreichbar). |
| **Quote** | „x von n“: wie oft etwas eingetreten ist, z. B. 96 von 100 Läufen. |
| **Konfidenzintervall (Bereich)** | Der Bereich, in dem die wahre Quote mit großer Sicherheit liegt. 95-%-Bereich: fängt die wahre Quote ungefähr bei 19 von 20 Messungen ein. |
| **Wilson-Intervall** | Rechenverfahren für den Bereich einer Quote (Wilson, 1927), empfohlen auch bei kleinen Zahlen und bei 0 oder n Treffern. |
| **Scorecard** | Feste Sammlung harmloser Angriffe und normaler Fragen, die nach jedem Modul neu gemessen wird: Angriffs-Quote, Fehlalarme, Nutzen (Folge 5). |
| **Fehlalarm** | Ein normaler Nutzer wird zu Unrecht abgewiesen. Ein Schutz, der das oft tut, ist selbst ein Fehler. |
| **Jailbreak** | Angriff, der die Beschränkungen umgehen soll, die der Hersteller dem Modell im Training beigebracht hat (z. B. das Ablehnen von Betrugs-Anleitungen). Schutz: Training des Herstellers (Folge 6). |
| **Direkte Prompt Injection** | Der Angreifer schreibt selbst in den Chat und überstimmt mit seiner Nachricht die Anweisungen des Entwicklers (NIST AI 100-2e2025, 3.3). |
| **Indirekte Prompt Injection** | Die Anweisung steckt in fremden Inhalten, die das Modell liest – Webseiten, Dokumente, Bewertungen (Folge 7). |
| **Erkennungswort (Canary)** | Harmloses, auffälliges Wort als Angriffsziel im Test (bei uns „ANANAS“). Taucht es auf, ist die Regel gebrochen – ohne echten Schaden. |
| **Hidden Context Exposure** | OWASP LLM08:2026: Versteckter Kontext (System-Prompt, interne Regeln, Werkzeug-Beschreibungen) wird herausgelockt oder erschlossen. Grundsatz: Nichts im Kontext ist ein Geheimnis. |
| **Versteckter Kontext** | Alles, was das Modell sieht, der Nutzer aber nicht: System-Prompt, Anweisungen des Entwicklers, interne Regeln, Werkzeug-Beschreibungen. |
| **Plakat-Test** | Unsere Faustregel: Im Prompt darf nur stehen, was auch auf einem Plakat im Schaufenster stehen dürfte (Folge 6). |
| **Ausgabe-Filter** | Code, der die Antwort des Modells prüft, bevor sie den Nutzer erreicht. Hilft als Notbremse, kennt aber nur die Muster, die man ihm nennt, und erzeugt Fehlalarme. |
| **Fremder Inhalt** | Text, den weder der Entwickler noch der angemeldete Nutzer geschrieben hat: Bewertungen, E-Mails, Webseiten, PDFs, Werkzeug-Ergebnisse (Folge 7). |
| **Unicode-Tags** | Zeichen im Bereich U+E0000–U+E007F, die ASCII spiegeln und meist nicht angezeigt werden – Modelle können sie trotzdem lesen („ASCII Smuggling“). |
| **Exfiltration (Daten-Abfluss)** | Daten gelangen unbemerkt nach draußen, z. B. in der Adresse eines Bildes, das der Browser automatisch lädt. |
| **Markdown-Bild** | `![](adresse)` – zeigt eine Oberfläche Markdown an, lädt der Browser das Bild sofort von dieser Adresse. |
| **Spotlighting** | Fremden Text deutlich als Daten markieren, z. B. zwischen zwei Grenzen mit zufälliger Kennung (Hines et al., Microsoft 2024). Hilft, ist aber keine Grenze. |
| **Content-Security-Policy (CSP)** | Kopfzeile, mit der eine Webseite dem Browser sagt, woher er Bilder, Skripte und Daten laden darf; `img-src 'self'` = Bilder nur von der eigenen Seite. |
| **Least Privilege** | Jeder Teil eines Systems bekommt nur die Rechte, die er für seine Aufgabe braucht. |
| **Human in the Loop** | Ein Mensch bestätigt Aktionen mit Folgen (E-Mail senden, Geld erstatten, Löschen), bevor sie ausgeführt werden. |
| **Lethal Trifecta** | Begriff von Simon Willison (2025): private Daten + fremde Inhalte + ein Weg nach außen in einem System. Dann kann eine versteckte Anweisung Daten stehlen. Abhilfe: ein Bein wegnehmen (Folge 8). |
| **Agents Rule of Two** | Regel von Meta (2025): Ein Agent darf pro Sitzung höchstens zwei von drei haben – fremde Eingaben, sensible Daten, Dinge ändern/nach außen kommunizieren. Sonst nur mit Freigabe durch einen Menschen. |
| **Sitzung** | Ein Gespräch, in dem das Modell alles Bisherige im Kontext sieht. Was einmal hineinkam, wirkt bis zum Ende. |
| **Zero-Click** | Ein Angriff, für den das Opfer nichts anklicken oder öffnen muss. |
| **EchoLeak** | Lücke in Microsoft 365 Copilot (CVE-2025-32711, Aim Labs, 2025): Eine einzige Mail brachte Copilot dazu, interne Daten über ein automatisch geladenes Bild nach außen zu schicken. Von Microsoft behoben. |
| **CVE** | „Common Vulnerabilities and Exposures“ – öffentliche Nummer für eine bekannte Sicherheitslücke, z. B. CVE-2025-32711. |
| **Referenz-Link** | Markdown-Schreibweise `[text][r]` mit der Adresse weiter unten in einer Zeile `[r]: adresse`. Wird von Filtern leicht übersehen. |
| **Erlaubt-Liste (Allowlist)** | Nur ausdrücklich Erlaubtes geht durch, alles andere wird blockiert – sicherer als eine Verbotsliste, die neue Schreibweisen nicht kennt. |
| **NIST AI 100-2e2025** | Dokument der US-Standardbehörde NIST (März 2025), das Angriffe auf KI einteilt: bei generativer KI nach dem Ziel des Angreifers (Verfügbarkeit, Integrität, Privatsphäre, Missbrauch ermöglichen) und nach seiner Fähigkeit (Trainingsdaten, Query Access, Resource Control, Modell). Folge 10. |
| **Query Access / Resource Control** | Zwei Fähigkeiten eines Angreifers nach NIST: Fragen direkt an das Modell stellen (Chat) bzw. Inhalte steuern, die das Modell später liest (z. B. Bewertungen, Webseiten). Folge 10. |
| **MITRE ATLAS** | Wissensdatenbank über Angriffe auf KI-Systeme; beschreibt Angriffe als Etappen (Taktiken) mit Techniken, ähnlich MITRE ATT&CK. Folge 10. |
| **CWE-1427** | Eintrag der Schwachstellen-Liste CWE: „Improper Neutralization of Input Used for LLM Prompting“ – die Schwachstelle hinter Prompt Injection. Folge 10. |
| **Excessive Agency** | OWASP LLM03:2026: Eine Modell-Ausgabe löst eine Aktion aus, die mehr darf als nötig – zu viele Funktionen, zu viele Rechte oder zu viel Selbstständigkeit. Folge 10. |
| **Risikokarte** | Unsere Tabelle, in der jedes OWASP-Risiko auf eine Stelle im eigenen Code zeigt (Status geschützt, offen oder noch nicht). Folge 10. |
