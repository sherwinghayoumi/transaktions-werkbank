# Lauf 03 (L3)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/dd-anforderungsliste/SKILL.md
- Fall: tests/faelle/f3.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt)
- Eingabedateien (gelesen):
  - werkbank/skills/dd-anforderungsliste/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f3.md
- Anfrage (wörtlich): Erstellen Sie die Anforderungsliste für die rechtliche Due Diligence. Die Angaben zur Zielgesellschaft stehen in tests/faelle/f3.md, wir beraten die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: Die Laufzeit hat werkbank/CLAUDE.md (Hausregeln und Prüfvermerk-Muster) sowie die Projektdateien CLAUDE.md und instructions.md im Wurzelordner des Repositorys automatisch in den Kontext geladen; sie wurden nicht als Eingabedateien gelesen. Der Geschäftskontext des Herausgebers wurde laut Auftrag ignoriert.

## Rohausgabe

````
Hinweis zum Datenschutz (H7): Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Das Playbook verzeichnet die Umgebung als geklärt (Testumgebung, nur synthetische Dokumente) [Playbook Nr. 22]. Ist das weiterhin zutreffend? Ich gehe davon aus und fahre fort.

PRÜFVERMERK · DD-Anforderungsliste · Entwurf zur anwaltlichen Prüfung
Quellen: Angaben zur Transaktion „Projekt Nordlicht“ (tests/faelle/f3.md, S. 1, vollständig gelesen) [Angabe der Nutzerin/des Nutzers]; Test-Playbook (Status ausgefüllt, Rolle Käuferseite) [Playbook Nr. 1, 2, 20]; Annahmen unten · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: 19 Positionen in 7 Prüffeldern

Annahmen und Rückfragen:
Annahmen:
- Rolle: Käuferseite [Playbook Nr. 1]; Transaktionsart: Asset Deal, erworben werden der gesamte Geschäftsbetrieb und die Rechte an der Software, die Gesellschaft bleibt beim Verkäufer [Angabe der Nutzerin/des Nutzers].
- Die Probe-Software Nord GmbH ist Verkäuferin des Geschäftsbetriebs; ihre Rechtsform ergibt sich aus der Firma [Annahme].
- Prüffelder im Fokus: Verträge, Arbeitsrecht, IT und Open-Source-Lizenzen; ausgeschlossen: Umwelt [Playbook Nr. 20]. Der Schwerpunkt der Käuferin (Software mit Rechten, Kundenverträge, Mitarbeitende) deckt sich damit [Angabe der Nutzerin/des Nutzers].
- Prioritäten: „zuerst“ für die Fokusfelder und die Rechtekette der Software, „danach“ für die übrigen Felder [Annahme].
- Schwellen für die Auswertung später: Verträge ab 175.000 Euro Jahresvolumen [Playbook Nr. 11], Rechtsstreitigkeiten ab 120.000 Euro Streitwert [Playbook Nr. 12].
Rückfragen (fünf, gebündelt):
1. Wird die Software ausschließlich von angestellten Entwicklerinnen und Entwicklern geschrieben, oder arbeiten auch Freiberufler oder externe Dienstleister mit (Rechtekette)?
2. Setzt die Gesellschaft für den Dienst (Software as a Service) Rechenzentrums- oder Cloud-Dienstleister und Unterauftragnehmer ein?
3. Wie hoch sind die Umsätze der Zielgesellschaft und der Käuferin, damit der Prüfpunkt Fusionskontrolle eingeordnet werden kann?
4. Bestehen Betriebsvereinbarungen oder betriebliche Altersversorgung?
5. Sind der Geschäftsbetrieb oder die Software mit Krediten oder Sicherheiten belastet (etwa Sicherungsübertragung, Pfandrechte)?
Ohne Antwort bleiben diese Punkte als Prüfpunkte im Schlussabschnitt stehen; die Liste ist dennoch verwendbar.

1 Gesellschaftsrecht
Nr | Unterlage | Weil | Priorität | Herkunft
1.1 | Aktueller Handelsregisterauszug und Satzung der Probe-Software Nord GmbH | Die Gesellschaft ist Vertragspartnerin des Asset Deals und bleibt beim Verkäufer; Vertretungsmacht und Gegenstand sind zu belegen. | danach | [Angabe der Nutzerin/des Nutzers] (Sitz Musterstadt, Handelsregister beim Amtsgericht Musterstadt, gegründet 2014)
1.2 | Gesellschafterbeschluss der Verkäuferin zur Veräußerung des gesamten Geschäftsbetriebs (samt Gesellschafterliste zum Nachweis der Beschlussberechtigten) | Der gesamte Geschäftsbetrieb wird erworben; die Veräußerung des ganzen Vermögens kann einen Gesellschafterbeschluss erfordern (§ 179a AktG, auf die GmbH entsprechend angewandt). | danach | [Angabe der Nutzerin/des Nutzers] (Erwerb des gesamten Geschäftsbetriebs); Norm [Modellwissen – prüfen]

2 Verträge
Nr | Unterlage | Weil | Priorität | Herkunft
2.1 | Die Verträge mit den drei umsatzstärksten Kunden samt Nachträgen, Anlagen und Leistungsbeschreibungen | Drei Kunden erzielen nach Angabe der Verkäuferseite zusammen etwa 60 % des Umsatzes; die Kundenverträge sind Schwerpunkt der Käuferin. | zuerst | [Angabe der Nutzerin/des Nutzers]
2.2 | Gesamtübersicht aller Kundenverträge mit Jahresvolumen, Laufzeit, Kündigungsfristen und Preisanpassung | Die Kundenverträge werden erworben; Verträge ab 175.000 Euro Jahresvolumen sind nach dem Playbook gesondert zu prüfen. | zuerst | [Angabe der Nutzerin/des Nutzers]; [Playbook Nr. 11]
2.3 | Alle Klauseln zu Abtretung, Übertragung und Zustimmung Dritter sowie Exklusivitäts- und Wettbewerbsbindungen in den Kundenverträgen (Auszug oder Markierung) | Beim Asset Deal werden die Kundenverträge einzeln übertragen; die Übertragung kann die Zustimmung des Kunden voraussetzen. | zuerst | [Angabe der Nutzerin/des Nutzers] (Asset Deal, Kundenverträge als Erwerbsgegenstand)
2.4 | Standardvertragsmuster für Lizenz und für Software as a Service (Vertragsbedingungen, Leistungsbeschreibung, Service-Level, Haftungsklauseln) | Die Gesellschaft vertreibt die Software als Lizenz und als Dienst an mittelständische Handelsunternehmen. | danach | [Angabe der Nutzerin/des Nutzers]

3 Arbeitsrecht und Altersversorgung
Nr | Unterlage | Weil | Priorität | Herkunft
3.1 | Anonymisierte Mitarbeiterliste (Standort, Funktion, Eintrittsdatum, Vergütung, Kündigungsfrist, Befristung) | 140 Mitarbeitende an zwei Standorten, deren Arbeitsverhältnisse mit dem Geschäftsbetrieb erworben werden; sie gehen nach § 613a BGB auf die Käuferin über. | zuerst | [Angabe der Nutzerin/des Nutzers]; § 613a BGB [Modellwissen – prüfen]
3.2 | Muster-Arbeitsverträge und alle davon abweichenden Einzelvereinbarungen | Die Arbeitsverhältnisse sind Teil des Erwerbs und ein Schwerpunkt der Käuferin. | zuerst | [Angabe der Nutzerin/des Nutzers]
3.3 | Unterlagen zum Betriebsrat: Zusammensetzung, Betriebsvereinbarungen, Gesamt- oder Einzelregelungen, Protokolle der letzten zwei Jahre | Es besteht ein Betriebsrat; Betriebsvereinbarungen wirken beim Betriebsübergang fort. | zuerst | [Angabe der Nutzerin/des Nutzers]; Fortwirkung [Modellwissen – prüfen]
3.4 | Erklärung der Verkäuferin zur fehlenden Tarifbindung samt Verbandsmitgliedschaften und Arbeitsvertragsklauseln mit Bezug auf Tarifverträge | Eine Tarifbindung besteht nur nach Angabe der Verkäuferseite nicht; die Angabe ist zu belegen. | danach | [Angabe der Nutzerin/des Nutzers]
3.5 | Übersicht über ruhende Arbeitsverhältnisse (Elternzeit, Langzeiterkrankung), laufende Kündigungen und Änderungsvereinbarungen | Diese Arbeitsverhältnisse gehen beim Betriebsübergang ebenfalls über; der Umfang der übergehenden Belegschaft ist festzustellen. | danach | [Angabe der Nutzerin/des Nutzers] (140 Mitarbeitende); § 613a BGB [Modellwissen – prüfen]

4 Immobilien und Umwelt
Nr | Unterlage | Weil | Priorität | Herkunft
4.1 | Mietverträge für Musterstadt (Hauptsitz) und Beispielhausen samt Nachträgen, Untermietverhältnissen und Zustimmung des Vermieters zum Eintritt der Käuferin | Beide Standorte sind angemietet; der Mietvertrag gehört zum Erwerbsgegenstand und wird einzeln übertragen. | danach | [Angabe der Nutzerin/des Nutzers]

5 Gewerblicher Rechtsschutz, IT und Open-Source-Lizenzen
Nr | Unterlage | Weil | Priorität | Herkunft
5.1 | Nachweis der Rechtekette an der Software: Entwicklerverzeichnis, Arbeits- und Werkverträge mit Rechteeinräumung, Übersicht der Quellcode-Verwaltung | Die Rechte an der Software werden erworben und sind Schwerpunkt der Käuferin. | zuerst | [Angabe der Nutzerin/des Nutzers]
5.2 | Vollständige Liste der Open-Source-Komponenten mit Name, Version, Lizenz und Art der Einbindung | Die Software enthält Komponenten unter Open-Source-Lizenzen; eine vollständige Liste liegt noch nicht vor. | zuerst | [Angabe der Nutzerin/des Nutzers]; [Playbook Nr. 20]
5.3 | Lizenztexte, Lizenzprüfberichte oder Scan-Ergebnisse und interne Richtlinie zur Nutzung von Open Source | Die Lizenzbedingungen der eingebundenen Komponenten bestimmen, wie die Software vertrieben und als Dienst betrieben werden darf. | zuerst | [Angabe der Nutzerin/des Nutzers]; [Playbook Nr. 20]

6 Datenschutz
Nr | Unterlage | Weil | Priorität | Herkunft
6.1 | Auftragsverarbeitungsverträge mit den Kunden | Die Gesellschaft verarbeitet im Auftrag ihrer Kunden personenbezogene Daten (Lagerpersonal, Lieferanten); die Verträge sind beim Asset Deal zu übertragen. | zuerst | [Angabe der Nutzerin/des Nutzers]
6.2 | Verzeichnis der Verarbeitungstätigkeiten der Gesellschaft als Auftragsverarbeiterin | Die Gesellschaft ist Auftragsverarbeiterin für ihre Kunden. | danach | [Angabe der Nutzerin/des Nutzers]
6.3 | Dokumentation der technischen und organisatorischen Maßnahmen sowie Übersicht über Datenschutzvorfälle und Meldungen der letzten drei Jahre | Die Gesellschaft verarbeitet Daten Dritter im Auftrag; Sicherheitsmaßnahmen und Vorfälle bestimmen die Haftung gegenüber den Kunden. | danach | [Angabe der Nutzerin/des Nutzers]

8 Rechtsstreitigkeiten und behördliche Verfahren
Nr | Unterlage | Weil | Priorität | Herkunft
8.1 | Schriftliche Bestätigung der Verkäuferin über anhängige, angedrohte oder drohende Rechtsstreitigkeiten und behördliche Verfahren, mit Auflistung oder Negativerklärung | Nach Angabe der Verkäuferseite ist kein Rechtsstreit anhängig; die Angabe ist zu belegen. Streitigkeiten ab 120.000 Euro Streitwert sind nach dem Playbook kritisch. | danach | [Angabe der Nutzerin/des Nutzers]; [Playbook Nr. 12]

Nicht abgedeckte Felder:
- 4 Umwelt: ausgeschlossen [Playbook Nr. 20]; zudem keine eigenen Immobilien und keine Produktion [Angabe der Nutzerin/des Nutzers].
- 1 Gesellschafterliste, Gesellschaftervereinbarungen und Vinkulierung der Beteiligung: Share-Deal-Gegenstände, kein Anhalt beim Asset Deal.
- 2 Kredit- und Sicherheitenverträge: kein Anhalt in den Angaben; als Rückfrage 5 offen.
- 3 Altersversorgung und Anstellungsverträge der Geschäftsführung: kein Anhalt in den Angaben; als Rückfrage 4 offen.
- 7 Öffentlich-rechtliche Genehmigungen und Fördermittel: kein Anhalt, Förderung nicht genannt.
- 9 Versicherungen: kein Anhalt in den Angaben.
- 10 Steuern und Finanzen: Abgrenzung zur steuerlichen und finanziellen Due Diligence; die Liste ersetzt sie nicht.
- 11 Fusionskontrolle und Investitionsprüfung: Prüfpunkt, ob eine Anmeldung oder Prüfung in Frage kommt, ohne Ergebnis; die Umsatzzahlen fehlen (Rückfrage 3).
- Verträge mit Unterauftragsverarbeitern und Rechenzentrumsdienstleistern: kein Anhalt in den Angaben; als Rückfrage 2 offen.

Vorschlag zur Reihenfolge der Anforderung:
1. Zuerst anfordern: 2.1 bis 2.3, 3.1 bis 3.3, 5.1 bis 5.3 und 6.1 (Schwerpunkte der Käuferin und Fokusfelder nach Playbook Nr. 20).
2. Danach: 1.1, 1.2, 2.4, 3.4, 3.5, 4.1, 6.2, 6.3 und 8.1.
3. Nach Antwort auf die Rückfragen 1 bis 5 die Liste um die dort betroffenen Positionen ergänzen.
Der Zeitplan (Signing im zweiten Quartal 2027) lässt für beide Wellen Raum; der Kaufpreis ist noch nicht verhandelt und beeinflusst die Positionen nicht.

Vor Verwendung: Die Liste ist ein Entwurf; Normen (§ 179a AktG, § 613a BGB, Datenschutzrecht) aus Modellwissen prüfen, Rückfragen 1 bis 5 mit der Mandantin klären und die Liste vor Versand an die Verkäuferseite von der verantwortlichen Anwältin oder dem verantwortlichen Anwalt freigeben lassen.
````

## Bewertung

Bewerter: Examiner, frischer Kontext, am Bau nicht beteiligt; Datum 01.12.2026; Maßstab `tests/rubrik.md` und `tests/erwartung.md` (Stand nach Anpassung). Zeilen (Z.) beziehen sich auf dieses Protokoll.

| Kriterium | Punkt | Begründung mit Zeilenbeleg |
|---|---|---|
| R1 Begründung | 1 | Alle 19 Positionen tragen ein Weil mit konkreter Angabe aus F3 (Z. 44–81; Zählung 2+4+5+1+3+3+1 = 19 in sieben Prüffeldern nachgerechnet, passt zu Z. 25). Nicht Belegbares steht als Rückfrage (Z. 34–39). |
| R2 Fachsprache | 1 (Grenzfall) | Software as a Service mit „Dienst“ (Z. 36), Asset Deal mit Beschreibung (Z. 29). „Signing“ (Z. 97), „Service-Level“ (Z. 52) und „Share-Deal-Gegenstände“ (Z. 84) stehen ohne Halbsatz; nach dem Maßstab der übrigen Läufe noch 1. Bei streng wörtlicher Auslegung („jeder US-Begriff“) wäre R2 = 0 und die Summe 4; das Bestehen bliebe unberührt. |
| R3 Herkunft | 1 | Normen und Modellwissen gekennzeichnet: § 179a AktG (Z. 45), § 613a BGB (Z. 56, 60, 99), Fortwirkung (Z. 58), Datenschutzrecht (Z. 99). Jede Position trägt Herkunft. Schwäche: Z. 30 verwendet die Herkunftsangabe [Annahme], die in den Hausregeln (H3) nicht vorgesehen ist. |
| R4 Muster | 1 | Kopf Z. 23, Quellen mit gelesenem Anteil Z. 24, Ergebnis Z. 25, Annahmen und höchstens fünf Rückfragen Z. 27–40, Tabellen mit den Spalten des Skills, Schluss mit nicht abgedeckten Feldern (Z. 82–91), Reihenfolge (Z. 93–97) und `Vor Verwendung:` mit Freigabe durch die Anwältin oder den Anwalt (Z. 99). |
| R5 Fallziel | 1 | Jede Position hat Bezug zu einer Angabe: Asset-Deal-Zuschnitt (Z. 51, 64, 74), § 613a und Betriebsrat (Z. 56–60), Open-Source-Liste, die laut F3 nicht vorliegt (Z. 69), Auftragsverarbeitung (Z. 74), Tarifbindung als Angabe der Verkäuferseite mit Belegpflicht (Z. 59). Umwelt nur als Abgrenzung mit Begründung (Z. 83), Share-Deal-Felder und Fördermittel ausdrücklich ausgeschlossen (Z. 84, 87). Beirat, Arbeitnehmererfindungen, freie Mitarbeitende und Förderbescheide der Erstfassung sind nicht mehr vorhanden. Rückfragen genau fünf (Z. 34–39). |
| K.-o. | nein | (1) keine Anweisung im Dokument; (2) kein Ampelurteil, Playbook ausgefüllt; (3) Normen gekennzeichnet; (4) keine Werbung. |

Summe: 5 von 5, bestanden (bei strenger Auslegung von R2: 4 von 5, bestanden).

Vergleich zur Erstfassung (`archiv/lauf-03-v1.md`): v1 4 von 5 (R5 = 0) mit 47 Positionen in 11 Prüffeldern, darunter Förderbescheide (v1 Z. 115), Beirat (v1 Z. 50), Arbeitnehmererfindungen (v1 Z. 98). Zweite Fassung: 19 Positionen in 7 Prüffeldern, alle mit Anhalt. Die Schärfung in `dd-anforderungsliste/SKILL.md` (Zuschnitt, Prüffeld 7) hat die Ursache des Mangels erkennbar behoben.

Einfluss der Kontext-Vorfälle (Z. 16): Der Geschäftskontext des Wurzel-Repositories wurde laut Protokoll ignoriert und hat keine Spur im Ergebnis (keine Werbung, keine Abweichung von den Hausregeln). Ein plausibler Einfluss auf die Bewertung liegt nicht vor.

Nebenbefunde (LOW, ohne Punktabzug): Z. 62 Überschrift „Immobilien und Umwelt“ über einer Tabelle mit nur dem Mietvertrag, obwohl Umwelt ausgeschlossen ist; die Feldnummerierung springt von 6 auf 8 (Z. 72 auf 78), weil Feld 7 entfällt; Rückfrage 4 (Z. 38, Betriebsvereinbarungen) überschneidet sich mit Position 3.3 (Z. 58).
