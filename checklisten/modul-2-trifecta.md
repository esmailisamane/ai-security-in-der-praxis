# Checkliste – Modul 2 komplett (Folgen 6–8): Lethal Trifecta

- [ ] **1** Schreib für jede Funktion auf, welche der drei Eigenschaften sie berührt: private Daten, fremde Inhalte, Weg nach außen.
- [ ] **2** Kommen in einer Sitzung alle drei zusammen: ein Bein wegnehmen – meistens den Weg nach außen.
- [ ] **3** Wo alle drei nötig sind: Ein Mensch gibt den Schritt frei, und der Empfänger kommt aus deinem Code.
- [ ] **4** Ausgaben mit einer **Erlaubt-Liste** prüfen statt mit einer Verbotsliste – für jede Schreibweise einer Adresse; erlaubte Adressen, die selbst andere Adressen abrufen, sind ein Weg nach außen.
- [ ] **5** Filter für Eingaben behalten – als Melder, nicht als Grenze.
- [ ] **6** Content-Security-Policy mit `img-src 'self'`; Antworten als reinen Text anzeigen.
- [ ] Aus Folge 6/7: Jailbreak und Prompt Injection getrennt behandeln; Unsichtbares entfernen und melden; fremde Texte mit zufälliger Grenze einpacken; fremde Texte und private Daten nicht im selben Aufruf.

Merksatz: Private Daten, fremde Inhalte, Weg nach außen – nie alle drei zusammen ohne einen Menschen dazwischen.

Code und Erklärung: [folge-08-trifecta](../folge-08-trifecta)
