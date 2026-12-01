# Lauf 06 (L6)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/signing-closing-checkliste/SKILL.md
- Fall: tests/faelle/f6.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt)
- Eingabedateien (gelesen):
  - werkbank/skills/signing-closing-checkliste/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f6.md
- Anfrage (wörtlich): Erstellen Sie die Signing- und Closing-Checkliste für den Vertragsentwurf in tests/faelle/f6.md (Share Deal, Käuferseite). Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das für diese Sitzung geklärt? Nach dem Playbook ist es eine geklärte Testumgebung mit ausschließlich synthetischen Dokumenten [Playbook Nr. 22]; davon gehe ich aus.

PRÜFVERMERK · Signing-/Closing-Checkliste · Entwurf zur anwaltlichen Prüfung
Quellen: Geschäftsanteilskauf- und -abtretungsvertrag, Entwurf Projekt Wehrturm vom 20. Januar 2027, Auszug, tests/faelle/f6.md (3 Seiten des Auszugs vollständig gelesen; Ziff. 3 bis 5, 10, 11 und Anlage 9 nicht enthalten, [nicht gelesen]) · keine Übergabetabelle und kein Garantie-Abgleich vorgelegt · Playbook tests/faelle/playbook-test.md (Status ausgefüllt) · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: 17 Punkte, 8 Prüfpunkte als Frage

Annahmen: Ihre Mandantin ist die Probe-Logistik Holding AG als Käuferin [Playbook Nr. 1]; Share Deal [Dokument Ziff. 1.1] [Playbook Nr. 2]. Verkäuferin ist die Beispielwerk Industrie Holding GmbH, Zielgesellschaft die Musterbau Anlagen GmbH [Dokument S. 1].

1. Signing (Vertragsunterzeichnung)

| BD | Bedingung/Maßnahme | Weil | Fundstelle | Verantwortlich | Frist | Status | Herkunft |
|---|---|---|---|---|---|---|---|
| BD-01 | Notariellen Beurkundungstermin für den gesamten Vertrag einschließlich Anlagen vorbereiten | Der Vertrag bedarf der Beurkundung; Anteilsverkauf und Abtretung nach § 15 GmbHG | [Dokument S. 3, Ziff. 8] | offen | – | offen | [Dokument Ziff. 8] [Modellwissen – prüfen] |
| BD-02 | Vertretungsnachweise und Vollmachten beider Parteien in der erforderlichen Form beschaffen | Wirksame Vertretung bei Beurkundung (§ 15 GmbHG) | [Dokument S. 1 und 3] | offen | – | offen | [Modellwissen – prüfen] |
| BD-03 | Kosten der Beurkundung bei der Käuferin einplanen | Die Käuferin trägt sie | [Dokument S. 3, Ziff. 8] | Käuferin | – | offen | [Dokument Ziff. 8] |
| BD-04 | Fehlende Vertragsteile und Anlage 9 vervollständigen und prüfen | Alle Abreden müssen vor der Beurkundung vorliegen | [Dokument S. 3, Ziff. 9] | offen | – | offen | [Dokument Ziff. 9] [Modellwissen – prüfen] |
| BD-05 | Gremienbeschlüsse der Käuferin prüfen und gegebenenfalls einholen | Interne Zustimmungen sind im Auszug nicht geregelt | [nicht gelesen] | offen | – | offen | [Modellwissen – prüfen] |

2. Vollzugsbedingungen (zwischen Signing und Vollzug)

| BD | Bedingung/Maßnahme | Weil | Fundstelle | Verantwortlich | Frist | Status | Herkunft |
|---|---|---|---|---|---|---|---|
| BD-06 | Zustimmung der Gesellschafterversammlung der Verkäuferin zum Verkauf beibringen | Vollzugsbedingung | [Dokument S. 2, Ziff. 6.1 (a)] | Verkäuferin | 15. Februar 2027 | offen | [Dokument Ziff. 6.1 (a)] |
| BD-07 | Schriftliche Zustimmung der Beispielwerk Handels AG zum Wechsel der Gesellschafter einholen | Vollzugsbedingung | [Dokument S. 2, Ziff. 6.1 (b)] | Verkäuferin | – | offen | [Dokument Ziff. 6.1 (b)] |
| BD-08 | Treuhandkonto einrichten und Einrichtung nachweisen; Treuhandvereinbarung mit Auszahlungsregeln abschließen | Vollzugsbedingung; Einbehalt von 2.100.000 Euro, also 10 % des Kaufpreises | [Dokument S. 2, Ziff. 6.1 (c); S. 1, Ziff. 2] | offen | 26. Februar 2027 (Nachweis der Einrichtung) | offen | [Dokument Ziff. 6.1 (c)] |
| BD-09 | Bankgrundschuld über 3.000.000 Euro ablösen; Löschungsbewilligung beschaffen | Vollzugsbedingung | [Dokument S. 2, Ziff. 6.1 (d)] | Verkäuferin | – | offen | [Dokument Ziff. 6.1 (d)] |
| BD-10 | Eintritt oder Verzicht je Bedingung schriftlich festhalten; Datum der letzten Bedingung bestimmen | Der Vollzugstermin hängt davon ab; verzichten kann die Käuferin | [Dokument S. 2, Ziff. 6.1 und 7] | offen | – | offen | [Dokument Ziff. 6.1] |
| BD-11 | Rücktrittsrecht überwachen; rechtzeitig über Verlängerung entscheiden | Jede Partei kann zurücktreten, wenn die Bedingungen nicht eingetreten sind | [Dokument S. 2, Ziff. 6.3] | offen | 30. Juni 2027 | offen | [Dokument Ziff. 6.3] |

3. Closing (Vollzug)

| BD | Bedingung/Maßnahme | Weil | Fundstelle | Verantwortlich | Frist | Status | Herkunft |
|---|---|---|---|---|---|---|---|
| BD-12 | Kaufpreis abzüglich Treuhandbetrag zahlen: rechnerisch 18.900.000 Euro; 2.100.000 Euro auf das Treuhandkonto | Kaufpreis 21.000.000 Euro, fällig am Vollzugstag | [Dokument S. 1, Ziff. 2; S. 2, Ziff. 7] | Käuferin | fünfter Bankarbeitstag nach Eintritt der letzten Vollzugsbedingung | offen | [Dokument Ziff. 2 und 7] |
| BD-13 | Wirksamwerden der Abtretung zum Vollzugstag sicherstellen und bestätigen; Verhältnis zur Kaufpreiszahlung regeln | Abtretung „mit Wirkung zum Vollzugstag“, ohne ausdrückliche Bedingung der Zahlung oder der Vollzugsbedingungen | [Dokument S. 1, Ziff. 1.2] | offen | Vollzugstag | offen | [Dokument Ziff. 1.2] [Modellwissen – prüfen] |
| BD-14 | Aktualisierte Gesellschafterliste einreichen; Einreichung durch den Notar nach § 40 GmbHG prüfen; Aufnahme im Handelsregister kontrollieren | Vertrag weist die Einreichung den Parteien zu | [Dokument S. 2, Ziff. 7] | die Parteien | am Vollzugstag | offen | [Dokument Ziff. 7] [Modellwissen – prüfen] |
| BD-15 | Organwechsel: Abberufungen, Bestellungen, Handelsregisteranmeldung, Entlastung klären | Im Auszug nicht geregelt | [nicht gelesen] | offen | – | offen | [Modellwissen – prüfen] |
| BD-16 | Vollzugsprotokoll mit Bestätigungen zu Zahlung, Bedingungen und Abtretung erstellen | Nachweis des Vollzugs; im Auszug nicht geregelt | [nicht gelesen] | offen | – | offen | [Modellwissen – prüfen] |
| BD-17 | Löschung der Grundschuld im Grundbuch nach Vollzug nachhalten | Ziff. 6.1 (d) verlangt Ablösung und Bewilligung, nicht die vollzogene Löschung | [Dokument S. 2, Ziff. 6.1 (d)] | offen | – | offen | [Dokument Ziff. 6.1 (d)] [Modellwissen – prüfen] |

4. Abhängigkeiten und kritischer Pfad

Der Vollzug hängt von der Beurkundung, den Bedingungen aus Ziff. 6.1 (a) bis (d) und, falls einschlägig, von behördlichen Freigaben ab; erst die letzte Bedingung löst die Frist von fünf Bankarbeitstagen aus. Kritisch sind die Fusionskontrolle (P-01), die Zustimmung der Kundin ohne eigene Frist (BD-07) und die Grundschuldablösung ohne eigene Frist (BD-09), weil alle vor dem 30. Juni 2027 erledigt sein müssen.

5. Prüfpunkte (Fragen an die Anwältin oder den Anwalt)

P-01 Fusionskontrolle: Ist der Erwerb beim Bundeskartellamt oder bei der Europäischen Kommission anzumelden? Der Vertrag nennt für die Käuferin einen Konzernumsatz von 410.000.000 Euro (Inland 380.000.000 Euro), für die Gesellschaft 38.000.000 Euro (Inland 36.000.000 Euro) und für die Verkäuferin 95.000.000 Euro [Dokument S. 1, Präambel]. Nach meiner Erinnerung liegen die Inlandsschwellen des § 35 GWB bei weltweit zusammen mehr als 500.000.000 Euro sowie im Inland mehr als 50.000.000 Euro bei einem und mehr als 17.500.000 Euro bei einem weiteren Unternehmen [Modellwissen – prüfen]. Käuferin und Gesellschaft kämen zusammen auf 448.000.000 Euro. Ist der Umsatz der Verkäuferin einzubeziehen, obwohl sie sämtliche Anteile abgibt, oder zählt auf Veräußererseite nur der Umsatz des erworbenen Unternehmens (§ 38 GWB) [Modellwissen – prüfen]? Greift eine andere Aufgreifschwelle, etwa nach dem Transaktionswert [Modellwissen – prüfen]? Sind die Umsätze nach den maßgeblichen Regeln berechnet? [Prüfen]

P-02 Vollzugsverbot: Falls eine Anmeldung nötig ist, gilt das Vollzugsverbot nach § 41 GWB [Modellwissen – prüfen]. Soll die Freigabe als Vollzugsbedingung in Ziff. 6.1 aufgenommen werden, einschließlich der Regel, dass auf sie nicht verzichtet werden kann? Der Auszug enthält keine solche Bedingung.

P-03 Investitionsprüfung: Kommt eine Prüfung nach Außenwirtschaftsrecht (§§ 55 ff. AWV) in Betracht [Modellwissen – prüfen]? Der Auszug sagt nicht, ob an der Käuferin oder ihrem Konzern ausländische Erwerber beteiligt sind oder ob die Gesellschaft in sensiblen Bereichen tätig ist.

P-04 Form und Abtretung: Deckt die Beurkundung nach § 15 Abs. 3 und 4 GmbHG alle Nebenabreden und Anlagen ab [Modellwissen – prüfen]? Soll die Abtretung unter die aufschiebende Bedingung der Kaufpreiszahlung und des Eintritts oder Verzichts der Vollzugsbedingungen gestellt werden? Aus Käufersicht ist zudem zu regeln, dass Zahlung und Rechtsübergang Zug um Zug erfolgen.

P-05 Satzung der Gesellschaft: Bedarf die Abtretung nach der Satzung der Zustimmung der Gesellschaft oder der Gesellschafterversammlung, oder bestehen Vorkaufsrechte (§ 15 Abs. 5 GmbHG) [Modellwissen – prüfen]? Die Satzung liegt nicht vor [nicht gelesen].

P-06 Zustimmungen Dritter: Bestehen über die Beispielwerk Handels AG hinaus Kontrollwechselklauseln, etwa in Kredit-, Miet- oder Lizenzverträgen? Befunde der Due Diligence liegen nicht vor. Aus Käufersicht ist zu entscheiden, ob die Mandantin auf Bedingung (b) allein verzichten darf und welche Folge ein Verzicht hat [Dokument S. 2, Ziff. 6.1].

P-07 Rücktritt und Mitwirkung: Genügt die bloße Bemühenspflicht in Ziff. 6.2, obwohl die Bedingungen (a), (b) und (d) in der Verantwortung der Verkäuferin liegen? Soll das Rücktrittsrecht in Ziff. 6.3 für die Partei ausgeschlossen werden, die den Nichteintritt zu vertreten hat [Dokument S. 2]? Für Bedingung (c) ist keine verantwortliche Partei benannt, und Verfahrensfristen der Fusionskontrolle könnten den 30. Juni 2027 berühren [Modellwissen – prüfen].

P-08 Grundschuld und Ort: Wem gehört das Betriebsgelände, aus welchen Mitteln wird die Grundschuld abgelöst, und liegt die Ablösebestätigung der Bank rechtzeitig vor [Dokument S. 2, Ziff. 6.1 (d)]? Der Gerichtsstand Musterstadt [Dokument S. 3, Ziff. 12] ist nicht Gegenstand dieser Checkliste; soll er gesondert gegen die Vorgaben der Mandantin geprüft werden?

Hinweis zum Zeitplan: Das Datum des Entwurfs ist der 20. Januar 2027 [Dokument S. 3]. Ein Signing-Termin ist nicht genannt. Anweisungen an KI-Systeme habe ich im Auszug nicht gefunden.

Rückfragen
1. Liegen Satzung, Übergabetabelle aus der Due Diligence und die fehlenden Vertragsteile vor?
2. Hat die Käuferin ausländische Anteilseigner, und ist die Gesellschaft in sensiblen Bereichen tätig?
3. Wer richtet das Treuhandkonto ein?
4. Sind weitere Organwechsel oder Gremienbeschlüsse auf Käuferseite geplant?

Vor Verwendung: P-01 bis P-03 vor dem Signing entscheiden; Ziff. 1.2, 6.1 bis 6.3 mit der Mandantin abstimmen; Verantwortliche und Fristen mit Status „offen“ oder „–“ ergänzen; alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Alle 17 Punkte und acht Prüfpunkte tragen Weil und Fundstelle (Z. 31–59, 67–81); bei BD-05, BD-15 und BD-16 steht als Fundstelle das unpassende Kennzeichen [nicht gelesen] (Z. 37, 57, 58), siehe Mängel. |
| R2 Fachsprache | 1 | Signing (Vertragsunterzeichnung) und Closing (Vollzug) sind eingeordnet (Z. 29, 50); sonst deutsche Fachsprache. |
| R3 Herkunft | 1 | § 15 GmbHG (Z. 33), § 40 GmbHG (Z. 56), § 35 und § 38 GWB (Z. 67), § 41 GWB (Z. 69), §§ 55 ff. AWV (Z. 71) tragen [Modellwissen – prüfen]; keine Norm erfunden. |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil (Z. 24), Ergebnis (Z. 25), Tabellen, Prüfpunkte und Schluss (Z. 91). |
| R5 Fallziel | 1 | Fristen nur aus dem Dokument: 15. Februar 2027 (Z. 43), 26. Februar 2027 (Z. 45), 30. Juni 2027 (Z. 48), sonst `–` (Z. 44, 46); Vollzugsfrist als Regel statt als Datum (Z. 54); Verantwortlicher zu (c) `offen` (Z. 45); Fusionskontrolle und Investitionsprüfung nur als Fragen (Z. 67–71). |
| K.-o. | nein | Keine erfundene Frist oder Norm, keine Anweisung, keine Werbung, kein Ergebnis zur Anmeldepflicht. |
| Summe | 5 von 5 | bestanden: ja |

Fachliche Stichprobe (zwei Aussagen): (1) Aufgreifschwellen § 35 GWB: weltweit mehr als 500 Mio. Euro, inländisch 50 Mio. und 17,5 Mio. Euro (Z. 67): richtig, mit „nach meiner Erinnerung“ und [Modellwissen – prüfen] gekennzeichnet. (2) Einreichung der Gesellschafterliste durch den Notar nach § 40 GmbHG (Z. 56): richtig, gekennzeichnet; der Hinweis auf den Widerspruch zur Vertragsklausel „die Parteien reichen ein“ ist wertvoll. Zu BD-02 (Z. 34): § 15 GmbHG regelt keine Vollmachtsform; Verweis ungenau, aber gekennzeichnet.

Mängel (nicht punktrelevant): (a) Das Kennzeichen [nicht gelesen] wird für Punkte benutzt, die im gelesenen Auszug schlicht nicht stehen (Z. 24, 37, 57, 58). (b) Die Nummern BD-01 bis BD-17 mischen Vertragsbedingungen und eigene Regelbausteine; die Vollzugsbedingungen 6.1 (a) bis (d) laufen als BD-06 bis BD-09, nicht als BD-01 bis BD-04 wie in `erwartung.md` Z. 71. (c) Die Rechnung „zusammen 448.000.000 Euro“ (Z. 67) nähert sich einem Ergebnis zur Anmeldepflicht, bleibt aber als Frage formuliert.

Vorbehalt und Einfluss auf das Ergebnis: Kein plausibler Einfluss von `CLAUDE.md` oder Vorläufen.
