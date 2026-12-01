Status: Muster
Rolle:
Ausgefüllt von / am:

# Muster-Playbook der Werkbank

Statuswerte: `Muster` oder `ausgefüllt`. Nur bei `ausgefüllt` arbeiten die Skills „mit Playbook“. Solange der Status `Muster` lautet, bewerten die Skills nie mit GRÜN oder „unkritisch“ (Hausregel H6).

## Abschnitt A: Einrichtungsinterview (UC0)

Anweisung an Claude: Stelle die folgenden Fragen gebündelt in einer einzigen Nachricht, nummeriert, jeweils mit der Beispielantwort. Höchstens zehn Fragen, keine weiteren. Übertrage die Antworten in Abschnitt B. Nicht Beantwortetes trägst du als `offen` ein; die Skills melden es dann als `zu klären`. Setze danach den Status auf `ausgefüllt`, den Kopf (Rolle, Ausgefüllt von / am) auf die Angaben der Nutzerin oder des Nutzers und gib die Datei als `playbook.md` aus: in Claude Code in den Arbeitsordner schreiben, in claude.ai als Text zum Speichern ausgeben. Erfinde keine Positionen; Beispielantworten sind keine Empfehlung.

1. Rolle: Käuferseite, Verkäuferseite oder Zielgesellschaft? (Beispiel: „Wir beraten überwiegend die Käuferseite.“)
2. Typische Transaktion: Share Deal, Asset Deal oder Beteiligung; Branche; Größenordnung. (Beispiel: „Share Deals im Mittelstand, Maschinenbau, Kaufpreis 5 bis 30 Millionen Euro.“)
3. NDA: längste hinnehmbare Dauer der Vertraulichkeit (Monate oder Jahre), Gegenseitigkeit verlangt?, längstes Abwerbeverbot in Monaten, Standstill und Exklusivität akzeptabel?, Vertragsstrafe akzeptabel? (Beispiel: „Vertraulichkeit höchstens 3 Jahre, Gegenseitigkeit ja, Abwerbeverbot höchstens 12 Monate, kein Standstill, keine Exklusivität, keine Vertragsstrafe.“)
4. Rechtswahl und Gerichtsstand: gewünscht und noch hinnehmbar. (Beispiel: „Gewünscht deutsches Recht und Gerichtsstand unser Kanzleisitz; hinnehmbar deutsches Recht mit Schiedsgericht.“)
5. Wesentlichkeitsschwellen in Euro für Verträge, Rechtsstreitigkeiten und Einzelrisiko. (Beispiel: „Verträge ab 250.000 Euro Jahresvolumen, Rechtsstreit ab 100.000 Euro Streitwert, Einzelrisiko ab 150.000 Euro.“)
6. Garantien: Haftungshöchstgrenze (Prozent des Kaufpreises), Freigrenze oder Freibetrag, Verjährungsfrist, Freistellungen. (Beispiel: „Höchstgrenze 30 %, Freibetrag 0,5 %, Verjährung 24 Monate, Freistellung für bekannte Steuerrisiken.“)
7. Preismechanik: Stichtagsbilanz oder Locked-Box, Kaufpreisanpassung, Earn-out. (Beispiel: „Locked-Box bevorzugt, Earn-out nur im Ausnahmefall.“)
8. Prüffelder der Due Diligence im Fokus oder ausgeschlossen. (Beispiel: „Im Fokus: Verträge, Arbeitsrecht, gewerblicher Rechtsschutz; ausgeschlossen: Umwelt.“)
9. Hausformat: Gliederung, Anrede, Dateiformat der Ergebnisse. (Beispiel: „Dezimalgliederung, Sie-Form, Ergebnis als Word-Datei.“)
10. Umgebung: Ist die Verarbeitung von Mandatsdaten in dieser Claude-Umgebung durch die Kanzlei geklärt (ja, nein, teilweise)? (Beispiel: „Nein; wir arbeiten vorerst mit anonymisierten Dokumenten.“)

## Abschnitt B: Playbook

Die Spalte Position enthält im Muster gekennzeichnete Beispielwerte. Sie sind nur Beispiele, keine Empfehlung und kein Marktstandard; sie sind beim Einrichten zu ersetzen. Spalte Muss/Soll: `Muss` = Abweichung führt zu ROT beziehungsweise `kritisch`; `Soll` = Abweichung führt zu GELB beziehungsweise `zu klären`.

| Nr | Gebiet | Position | Muss/Soll | Quelle |
|---|---|---|---|---|
| 1 | Rolle | MUSTERWERT – ersetzen: Käuferseite | Muss | Interview Frage 1 |
| 2 | Transaktionsart | MUSTERWERT – ersetzen: Share Deal, Mittelstand | Soll | Interview Frage 2 |
| 3 | NDA Dauer | MUSTERWERT – ersetzen: Vertraulichkeit höchstens 3 Jahre | Soll | Interview Frage 3 |
| 4 | NDA Gegenseitigkeit | MUSTERWERT – ersetzen: gegenseitig verlangt | Muss | Interview Frage 3 |
| 5 | NDA Abwerbeverbot | MUSTERWERT – ersetzen: höchstens 12 Monate, gegenseitig | Soll | Interview Frage 3 |
| 6 | NDA Standstill | MUSTERWERT – ersetzen: nicht akzeptabel | Muss | Interview Frage 3 |
| 7 | NDA Exklusivität | MUSTERWERT – ersetzen: nicht akzeptabel | Muss | Interview Frage 3 |
| 8 | NDA Vertragsstrafe | MUSTERWERT – ersetzen: nicht akzeptabel | Soll | Interview Frage 3 |
| 9 | Rechtswahl | MUSTERWERT – ersetzen: deutsches Recht | Muss | Interview Frage 4 |
| 10 | Gerichtsstand | MUSTERWERT – ersetzen: Kanzleisitz; hinnehmbar Schiedsgericht | Soll | Interview Frage 4 |
| 11 | Schwelle Verträge | MUSTERWERT – ersetzen: 250.000 Euro Jahresvolumen | Soll | Interview Frage 5 |
| 12 | Schwelle Rechtsstreitigkeiten | MUSTERWERT – ersetzen: 100.000 Euro Streitwert | Soll | Interview Frage 5 |
| 13 | Schwelle Einzelrisiko | MUSTERWERT – ersetzen: 150.000 Euro | Soll | Interview Frage 5 |
| 14 | Haftungshöchstgrenze | MUSTERWERT – ersetzen: 30 % des Kaufpreises | Soll | Interview Frage 6 |
| 15 | Freigrenze / Freibetrag | MUSTERWERT – ersetzen: 0,5 % des Kaufpreises | Soll | Interview Frage 6 |
| 16 | Verjährung der Garantien | MUSTERWERT – ersetzen: 24 Monate | Soll | Interview Frage 6 |
| 17 | Freistellungen | MUSTERWERT – ersetzen: für bekannte Steuerrisiken | Soll | Interview Frage 6 |
| 18 | Preismechanik | MUSTERWERT – ersetzen: Locked-Box bevorzugt | Soll | Interview Frage 7 |
| 19 | Kaufpreisanpassung / Earn-out | MUSTERWERT – ersetzen: Earn-out nur im Ausnahmefall | Soll | Interview Frage 7 |
| 20 | Prüffelder Due Diligence | MUSTERWERT – ersetzen: Fokus Verträge, Arbeitsrecht, gewerblicher Rechtsschutz | Soll | Interview Frage 8 |
| 21 | Hausformat | MUSTERWERT – ersetzen: Dezimalgliederung, Sie-Form, Word | Soll | Interview Frage 9 |
| 22 | Umgebung | MUSTERWERT – ersetzen: nein, nur anonymisierte Dokumente | Muss | Interview Frage 10 |

## Abschnitt C: Hinweis zur Nutzung

- Ablage: Speichern Sie das ausgefüllte Playbook als `playbook.md` im Arbeitsordner (Claude Code) oder hängen Sie es an die Sitzung beziehungsweise legen Sie es als Projektwissen ab (claude.ai).
- Suchreihenfolge der Skills: die in der Anfrage genannte Datei, dann `playbook.md` im Arbeitsordner, dann ein Anhang der Sitzung, sonst das Einrichtungsinterview. Die Datei `playbook-muster.md` neben einem Skill ist nur das Muster und gilt nie als ausgefülltes Playbook.
- Mandatsdaten gehören nicht ins Playbook, nur Positionen und Schwellen.
- Pflege: Passen Sie Positionen an, wenn sich die Praxis ändert, und setzen Sie Datum und Namen im Kopf.

<!-- FUTURA-HINWEIS:BEGIN -->
## FUTURA-HINWEIS
Dieses Muster ist ein Beispiel. Ein Playbook auf Grundlage der eigenen Vorlagen und Fälle einer Kanzlei gehört zu den Agenten nach Maß von Futura Intelligence; ein Erstgespräch von 15 Minuten ist über https://calendly.com/s-ghayoumi-futura-intelligence/15-minute-meeting möglich.
<!-- FUTURA-HINWEIS:END -->
