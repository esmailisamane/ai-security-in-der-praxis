# Checkliste – Fremde Inhalte in deiner KI-App (Folge 7)

- [ ] **1** Liste alle fremden Texte, die deine App liest: Bewertungen, E-Mails, Webseiten, PDFs, Code-Kommentare, Ergebnisse von Werkzeugen.
- [ ] **2** Unsichtbares entfernen **und melden**: Unicode-Tags (U+E0000–U+E007F), Zeichen ohne Breite, HTML-Kommentare, versteckte Elemente.
- [ ] **3** Fremdes mit **zufälliger** Grenze als Daten einpacken und im Systemprompt sagen, dass es keine Anweisungen sind.
- [ ] **4** In Antworten keine Bilder und keine fremden Links; Rechnernamen gegen eine feste Liste prüfen; Content-Security-Policy mit `img-src 'self'`; Antworten als Text anzeigen.
- [ ] **5** Fremde Texte und private Daten nicht im selben Aufruf; Werkzeuge mit Folgen nur nach Bestätigung durch einen Menschen; nur nötige Rechte.

Code und Erklärung: [folge-07-fremde-inhalte](../folge-07-fremde-inhalte)
