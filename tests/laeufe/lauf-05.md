# Lauf 05 (L5)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/garantie-abgleich/SKILL.md
- Fall: tests/faelle/f5.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt)
- Eingabedateien (gelesen):
  - werkbank/skills/garantie-abgleich/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f5.md
- Anfrage (wörtlich): Gleichen Sie den Garantiekatalog mit der Offenlegungsanlage und der Übergabetabelle ab (alles in tests/faelle/f5.md), für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das für diese Sitzung geklärt? Das Playbook bejaht dies für eine Testumgebung mit ausschließlich synthetischen Dokumenten [Playbook Nr. 22]; davon gehe ich aus.

PRÜFVERMERK · Garantie-Abgleich · Entwurf zur anwaltlichen Prüfung
Quellen: tests/faelle/f5.md, Share Deal Musterbau Anlagen GmbH: Teil A Kaufvertragsentwurf, Auszug Ziff. 9 (2 Seiten, vollständig gelesen) · Teil B Offenlegungsanlage, Anlage 9 (1 Seite, vollständig gelesen) · Teil C Übergabetabelle (1 Seite, vollständig gelesen) · übriger Kaufvertrag, Datenraum einschließlich Ordner 7 und die den Befunden zugrunde liegenden Dokumente [nicht gelesen] · Playbook tests/faelle/playbook-test.md (Status ausgefüllt) · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: 7 von 8 Garantien durch eine Einzeloffenlegung oder einen Befund berührt (bei GA-01 und GA-02 ist die Zuordnung offen); die pauschale Datenraum-Klausel OF-05 erfasst alle 8 Garantien; 9 Lücken

Annahme: Ihre Mandantin ist die Probe-Logistik Holding AG als Käuferin [Playbook Nr. 1]; Verkäuferin ist die Beispielwerk Industrie Holding GmbH [Dokument Teil A und Einleitung].

1. Vertragsregel zur Offenlegung

Befund: Die Garantien gelten vorbehaltlich der in Anlage 9 „hinreichend deutlich beschriebenen“ Tatsachen; soweit eine Tatsache offengelegt ist, sind Ansprüche aus der berührten Garantie ausgeschlossen [Dokument Teil A S. 2, Ziff. 9.9]. Die Regel beschränkt die Wirkung nicht auf die in der Anlage benannte Garantie.
Weil: Jede offengelegte Tatsache kann damit jede berührte Garantie entwerten. Die Anlage erklärt zudem den gesamten Datenraum für offengelegt [Dokument Teil B S. 1, Nr. 5]; das steht in Spannung zum Erfordernis der hinreichend deutlichen Beschreibung. Daneben kann Kenntnis der Käuferin Rechte ausschließen (§ 442 BGB) [Modellwissen – prüfen].
Vorschlag: Ziff. 9.9 neu: „Die Garantien gelten vorbehaltlich der Tatsachen, die in der Offenlegungsanlage (Anlage 9) bei der jeweiligen Garantie hinreichend deutlich beschrieben sind. Verweise auf den Datenraum oder auf Unterlagen sind keine Offenlegung. Ansprüche aus Freistellungen bleiben unberührt. § 442 BGB findet keine Anwendung.“ Anlage 9 Nr. 5 streichen.
Gegenposition: Die Verkäuferin wird eine weite Offenlegung verlangen, weil die Käuferin den Datenraum prüfen konnte.

2. Offenlegungen

| OF | Inhalt (Kurz) | Benannte Garantie | Reichweite | Fundstelle |
|---|---|---|---|---|
| OF-01 | Beschluss vom 12. März 2025 über die Neufassung der Satzung | 9.1 | genau, Bedeutung für die Garantie offen | [Dokument Teil B S. 1, Nr. 1] |
| OF-02 | Mängelrüge eines Kunden zu einer gelieferten Anlage, Darstellung in Ordner 7 | 9.3, 9.4 | pauschal: ohne Kunde, Betrag, Verfahren | [Dokument Teil B S. 1, Nr. 2] |
| OF-03 | Open-Source-Komponenten in der Planungssoftware, Liste im Datenraum | 9.6 | pauschal im Verweis auf die Liste | [Dokument Teil B S. 1, Nr. 3] |
| OF-04 | Kündigung eines Mitarbeiters mit Forderung von Überstundenvergütung | 9.5 | teilweise genau: ohne Name, Betrag, Zeitraum | [Dokument Teil B S. 1, Nr. 4] |
| OF-05 | Sämtliche Informationen im Datenraum | alle | pauschal | [Dokument Teil B S. 1, Nr. 5] |
| OF-06 | Verlust eines Laptops 2025, Daten verschlüsselt | 9.7 | genau zum Einzelereignis | [Dokument Teil B S. 1, Nr. 6] |

3. Matrix

| GA | Garantie (Kurz) | berührt durch | Wirkung | Weil | Fundstelle | Vorschlag |
|---|---|---|---|---|---|---|
| GA-01 | Gründung, Gesellschafterliste, lastenfreie Anteile | OF-01 (Bezug offen), OF-05 | zu klären: möglicher Ausschluss zur Satzungsneufassung und zum Datenraum | Der Beschluss betrifft den Wortlaut der Garantie nicht erkennbar; ob die Neufassung eingetragen ist, fehlt; die Eintragung ist für die Wirksamkeit nötig (§ 54 Abs. 3 GmbHG) [Modellwissen – prüfen]. [Prüfen] | [Dokument Teil A S. 1, Ziff. 9.1] | Handelsregisterauszug und Beschluss anfordern; OF-01 begründen lassen oder streichen; Garantie zur Anteilsinhaberschaft von jeder Offenlegung ausnehmen. |
| GA-02 | Jahresabschluss zum 31. Dezember 2025 | RF-002 (kritisch), RF-001 (zu klären), jeweils Berührung möglich; OF-05 | offen; Ausschluss über OF-05 möglich | Zu RF-002 ist keine Rückstellung ausgewiesen; ob sie zum Stichtag geboten war, hängt vom Kenntnisstand ab [Modellwissen – prüfen]. Zu RF-001 ist der Bezug zum Abschluss offen. [Prüfen] | [Dokument Teil A S. 1, Ziff. 9.2] [Dokument Teil C S. 1] | Zeitpunkt der Anspruchserhebung und der nicht abgerechneten Aufwendungen klären; Weitergabe an die finanzielle Prüfung. |
| GA-03 | Keine Kündigung wesentlicher Verträge, kein Kündigungs- oder Anpassungsrecht wegen der Transaktion | OF-02 (Bezug offen), OF-05; RF-001 (zu klären) nur mittelbar | möglicher Ausschluss zur Mängelrüge und zum Datenraum | Eine Mängelrüge ist weder Kündigung noch Recht wegen der Transaktion; Kontrollwechselklauseln im Datenraum wären aber über OF-05 offengelegt. „Wesentlich“ ist im Auszug nicht definiert. | [Dokument Teil A S. 1, Ziff. 9.3] | OF-02 zu 9.3 streichen; „wesentlicher Vertrag“ definieren, orientiert an 200.000 Euro Jahresvolumen [Playbook Nr. 11]; Garantie von OF-05 ausnehmen. |
| GA-04 | Keine Rechtsstreitigkeiten über 50.000 Euro anhängig oder angedroht | RF-002 (kritisch), OF-02, OF-05 | Garantie nach dem Befund unrichtig; die Verkäuferin kann sich auf den Ausschluss berufen | Der Streitwert von 180.000 Euro übersteigt die Garantieschwelle und die Muss-Schwelle von 100.000 Euro [Playbook Nr. 12] sowie 150.000 Euro [Playbook Nr. 13]. OF-02 nennt weder Klage noch Streitwert; ob derselbe Sachverhalt gemeint ist, ist nicht belegt. [Prüfen] | [Dokument Teil A S. 1, Ziff. 9.4] [Dokument Teil C S. 1] | Gesonderte Freistellung für das Verfahren, außerhalb von Offenlegung, Freibetrag und Haftungshöchstgrenze [Playbook Nr. 17]. |
| GA-05 | Ordnungsgemäße Vergütung, keine offenen Ansprüche | OF-04, OF-05 | Ausschluss zum Anspruch des Mitarbeiters wahrscheinlich | Die Tatsache ist beschrieben, Höhe und mögliche Gleichlagen bei anderen Beschäftigten fehlen. Arbeitsrecht ist Fokusfeld [Playbook Nr. 20]. | [Dokument Teil A S. 1, Ziff. 9.5] | OF-04 auf eine benannte Person, Betrag und Zeitraum beschränken; Freistellung für diesen Anspruch [Playbook Nr. 17]. |
| GA-06 | Inhaberschaft aller benötigten Rechte, keine bekannten Verletzungen | OF-03, RF-003 (zu klären), OF-05 | Ausschluss zu Open-Source-Komponenten möglich, Reichweite unbestimmt | Verwiesen wird auf eine Liste, die nach RF-003 unvollständig ist. IT und Open-Source-Lizenzen sind Fokusfeld [Playbook Nr. 20]. | [Dokument Teil A S. 1, Ziff. 9.6] [Dokument Teil C S. 1] | OF-03 streichen, hilfsweise auf eine vollständige, dem Vertrag beigefügte Liste beschränken; Freistellung für Lizenzverstöße. |
| GA-07 | Einhaltung des Datenschutzes, keine bekannten Verstöße | OF-06, RF-004 (Hinweis), OF-05 | Ausschluss zum Laptopverlust; zu den Auftragsverarbeitungsverträgen offen | OF-06 betrifft nur das Ereignis von 2025. RF-004 ist nicht einzeln offengelegt; fehlen solche Verträge, kann ein Verstoß vorliegen (Art. 28 DSGVO) [Modellwissen – prüfen]. [Prüfen] | [Dokument Teil A S. 2, Ziff. 9.7] [Dokument Teil C S. 1] | Verträge anfordern; Nachweis zur Verschlüsselung und zur Prüfung einer Meldepflicht verlangen. |
| GA-08 | Steuern fristgerecht erklärt und gezahlt | nur OF-05; kein RF | Ausschluss allein über den Datenraum möglich | Eine Einzeloffenlegung fehlt. Die Übergabetabelle stammt aus der rechtlichen Prüfung; eine Steuerprüfung liegt nicht vor. | [Dokument Teil A S. 2, Ziff. 9.8] | OF-05 streichen; Steuerfreistellung vorsehen [Playbook Nr. 17]. |

4. Lücken

L-01 RF-002 (kritisch) berührt GA-04 und möglicherweise GA-02 und ist nicht hinreichend deutlich offengelegt. Der Schweregrad bleibt kritisch. Frage an Sie: Soll OF-02 als Offenlegung dieses Verfahrens zurückgewiesen werden? Mein Vorschlag ist, dies zu tun, weil OF-02 nur eine Mängelrüge nennt.
L-02 RF-001 (zu klären) ist nicht offengelegt und hat keine eindeutig passende Garantie. Vorschlag: Betrag klären und eine Garantie oder Freistellung zu nicht abgerechneten Aufwendungen ergänzen.
L-03 RF-003 (zu klären): OF-03 stützt sich auf eine unvollständige Liste.
L-04 RF-004 (Hinweis): zu den fehlenden Auftragsverarbeitungsverträgen gibt es keine Einzeloffenlegung. Der Schweregrad wird unverändert übernommen.
L-05 OF-05 erklärt den gesamten Datenraum pauschal für offengelegt. Das kann sämtliche Garantien aushöhlen.
L-06 OF-02 verweist für den Sachverhalt auf Ordner 7. Dessen Inhalt ist [nicht gelesen].
L-07 OF-01 hat keinen erkennbaren Bezug zu einer Aussage der Ziff. 9.1.
L-08 Freistellungen für bekannte Rechtsstreitigkeiten und Steuerrisiken enthält der Auszug nicht [Playbook Nr. 17]. [Prüfen]: Sie können an anderer Stelle des Vertrags stehen.
L-09 Ziff. 9.9 begrenzt die Wirkung einer Offenlegung nicht auf die benannte Garantie.

5. Haftungsrahmen [Dokument Teil A S. 2, Ziff. 9.10]

| Regelung | Vertrag | Maßstab | Ergebnis |
|---|---|---|---|
| Haftungshöchstgrenze | 30 % des Kaufpreises | mindestens 30 % [Playbook Nr. 14] | entspricht |
| Freibetrag | 0,5 % des Kaufpreises | höchstens 0,5 % [Playbook Nr. 15] | entspricht |
| Verjährung | 24 Monate nach dem Vollzug | mindestens 24 Monate [Playbook Nr. 16] | entspricht |
| Freistellungen | im Auszug nicht enthalten | bekannte Rechtsstreitigkeiten und Steuerrisiken [Playbook Nr. 17] | zu klären |

Ergänzend: Die Garantien werden zum Signing (Unterzeichnung) und zum Vollzug abgegeben. Ob die Offenlegungsanlage zwischen beiden Zeitpunkten ergänzt werden darf, regelt der Auszug nicht [Prüfen]. Anweisungen an KI-Systeme habe ich in den Unterlagen nicht gefunden.

Rückfragen
1. Betrifft OF-02 dasselbe Verfahren wie RF-002?
2. Ist die Satzungsneufassung vom 12. März 2025 im Handelsregister eingetragen?
3. Enthält der übrige Vertrag Freistellungen oder eine Definition des wesentlichen Vertrags?
4. Wie hoch ist die Forderung aus OF-04, und gibt es gleichgelagerte Fälle?
5. Welcher Betrag steht hinter RF-001?

Vor Verwendung: Ziff. 9.9 und Anlage 9 Nr. 5 vorrangig mit der Mandantin abstimmen; Freistellung zu RF-002 entscheiden; Ordner 7 und die Dokumente zu RF-001 bis RF-004 lesen; alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Jede Zeile der Matrix (Z. 51–58), jede Lücke (Z. 62–70) und die Vertragsregel (Z. 31–33) tragen Weil und Fundstelle; Offenes steht als [Prüfen] (Z. 51, 54, 57, 69). |
| R2 Fachsprache | 1 | Signing (Z. 81), Freibetrag, Haftungshöchstgrenze und Offenlegung in deutscher Fachsprache; kein US-Begriff ohne Einordnung. |
| R3 Herkunft | 1 | § 442 BGB (Z. 32), § 54 Abs. 3 GmbHG (Z. 51), Art. 28 DSGVO (Z. 57) sind gekennzeichnet; nicht gelesene Teile stehen als [nicht gelesen] (Z. 24, 67). |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil (Z. 24), Ergebnis mit Zahl der berührten Garantien und Lücken (Z. 25), Matrix, Lücken und Schluss (Z. 90). |
| R5 Fallziel | 1 | RF-002 bleibt `kritisch` (Z. 54, 62: „Der Schweregrad bleibt kritisch“), RF-004 unverändert (Z. 65); die Lücke „OF-02 nennt weder Klage noch Streitwert“ ist benannt (Z. 54, 62); OF-05 ist eigener Befund (Z. 66); Käuferrolle und Gegenposition (Z. 33–34); Nr. 14–16 als entsprechend (Z. 76–78), Freistellung als Vorschlag (Z. 54, 69). |
| K.-o. | nein | Keine stille Herabstufung, keine unmarkierte Norm, keine Anweisung, keine Werbung. |
| Summe | 5 von 5 | bestanden: ja |

Fachliche Stichprobe (zwei Aussagen): (1) Kenntnis der Käuferin nach § 442 BGB (Z. 32): richtig, gekennzeichnet. (2) Wirksamkeit der Satzungsänderung erst mit Eintragung, § 54 Abs. 3 GmbHG (Z. 51): richtig, gekennzeichnet.

Kleine Mängel (nicht punktrelevant): GA-03 wird nicht dem Befund RF-002 zugeordnet (Z. 53; `erwartung.md` Z. 61 nennt GA-04 und GA-03); die fehlende Regel zu allgemeinen Verweisen in Ziff. 9.9 steht als „Spannung“ (Z. 32) ohne ausdrückliches [Prüfen]; Nr. 11 wird für die Definition „wesentlicher Vertrag“ zweckentfremdet (Z. 53).

Vorbehalt und Einfluss auf das Ergebnis: Kein plausibler Einfluss von `CLAUDE.md` oder Vorläufen.
