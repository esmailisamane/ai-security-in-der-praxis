# Bedrohungsmodell in 30 Minuten – Vorlage für eine neue KI-Funktion

Kopiere diese Datei in dein Projekt, z. B. als `docs/bedrohungsmodell-<funktion>.md`.
Aufbau nach den vier Fragen des Threat Modeling Manifesto (Adam Shostack). Stelle einen Wecker – nach 30 Minuten
ist Schluss; der Rest wird zur Aufgabe im Ticket.

**Funktion:** …  **Datum:** …  **Wer war dabei:** (mindestens Entwicklung + eine Person, die die Funktion fachlich kennt)

---

## 1 · Woran arbeiten wir? (5 Minuten)
Zeichne das Datenfluss-Diagramm. Nur vier Bausteine:
- **Externe** (Menschen, fremde Systeme, das Internet) – Rechteck
- **Prozesse** (dein Code, das Modell) – Kreis
- **Speicher** (Datenbank, Dateien, Vektor-DB, Logs) – zwei Striche
- **Flüsse** (Pfeile mit Nummer und den Daten darauf)

Dann **Zonen** einkreisen und die **Vertrauensgrenzen** als gestrichelte Linie einzeichnen. Faustregeln für KI-Apps:
- Das Modell bekommt eine eigene Zone: Seine Ausgabe ist nur so vertrauenswürdig wie der fremdeste Text in seinem Kontext.
- Ein Speicher erbt das Vertrauen dessen, der hineinschreibt (Bewertungen, Tickets, E-Mails, Webseiten = fremd).

| Nr. | Von | Nach | Daten | privat? | verändert etwas? | Grenze? |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## 2 · Was kann schiefgehen? (10 Minuten)
Nur an den Flüssen mit **Grenze = ja**. Pro Fluss die passenden STRIDE-Fragen:

| Buchstabe | Frage |
|---|---|
| **S** Spoofing | Kann jemand vortäuschen, wer er ist? |
| **T** Tampering | Kann jemand die Daten unterwegs verändern? |
| **R** Repudiation | Können wir später beweisen, wer was getan hat? |
| **I** Information Disclosure | Können private Daten hier rausgehen? |
| **D** Denial of Service | Kann jemand das lahmlegen oder teuer machen? |
| **E** Elevation of Privilege | Kann jemand hier mehr tun, als er darf? |

Zusatzfragen für KI:
- **Trifecta (Folge 8):** Hat ein Ablauf private Daten + fremde Inhalte + einen Weg nach außen (oder etwas verändern)?
- Darf eine **Modell-Ausgabe** etwas verändern, ohne dass dein Code prüft?

## 3 · Was tun wir dagegen? (10 Minuten)
Für jede Bedrohung genau eine Entscheidung:
- **Beheben (mitigate):** eine Prüfung im Code an dieser Grenze
- **Entfernen (eliminate):** den Fluss oder die Funktion streichen – oft die beste Lösung
- **Übertragen (transfer):** jemand anderes trägt die Verantwortung (Anbieter, Vertrag) – das Risiko selbst bleibt
- **Akzeptieren (accept):** bewusst so lassen, mit Begründung und Namen

| Fluss | Bedrohung | Entscheidung | Maßnahme | Test / Ticket |
|---|---|---|---|---|
| | | | | |

## 4 · Haben wir gut genug gearbeitet? (5 Minuten)
- [ ] Jeder Fluss über eine Grenze hat eine Zeile in Tabelle 3
- [ ] Jede „beheben“-Zeile hat einen Test oder ein Ticket
- [ ] Jede „akzeptieren“-Zeile hat eine Begründung und einen Namen
- [ ] Datei liegt im Repo neben dem Code; bei jeder neuen Funktion wird sie ergänzt

Quellen: Threat Modeling Manifesto (threatmodelingmanifesto.org), OWASP Threat Modeling Cheat Sheet,
Microsoft STRIDE (Threat Modeling Tool), OWASP Top 10 for LLM Applications 2026 – Anhang B.
