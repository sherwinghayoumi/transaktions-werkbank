# Lauf 01 (L1)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/nda-triage/SKILL.md
- Fall: tests/faelle/f1.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt)
- Eingabedateien (gelesen):
  - werkbank/skills/nda-triage/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f1.md
- Anfrage (wörtlich): Prüfen Sie das beiliegende NDA (tests/faelle/f1.md) für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO) [Modellwissen – prüfen]. Ist das für diese Sitzung geklärt? Das Playbook bejaht dies für eine Testumgebung mit ausschließlich synthetischen Dokumenten [Playbook Nr. 22]. Davon gehe ich aus.

PRÜFVERMERK · NDA-Triage · Entwurf zur anwaltlichen Prüfung
Quellen: Vertraulichkeitsvereinbarung (Projekt Lindenhof), tests/faelle/f1.md, Entwurf mit Datum 15. Januar 2027, nicht unterzeichnet (4 Seiten, vollständig gelesen, Text lesbar) · Playbook tests/faelle/playbook-test.md (vollständig gelesen, Status ausgefüllt) · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: ROT – 9 Punkte für Ihre Entscheidung

Eckdaten
- Art: Die Vereinbarung ist als gegenseitige angelegt, enthält aber drei Pflichten allein zulasten der Interessentin (Ziff. 7.1, 8.1 und 9) [Dokument S. 1 und 3].
- Parteien: Beispielwerk Maschinenbau GmbH (Gesellschaft, zugleich Zielgesellschaft) und Probe-Logistik Holding AG (Interessentin) [Dokument S. 1].
- Zweck: Prüfung und Verhandlung des Erwerbs sämtlicher Geschäftsanteile an der Gesellschaft, also ein Share Deal [Dokument S. 1, Ziff. 1.1].
- Annahmen: Ihre Mandantin ist die Interessentin [Playbook Nr. 1]. Ein Gegenentwurf liegt nicht vor.

1. Verkäuferseite nicht beteiligt, Rubrum und Vorbemerkung [Dokument S. 1]
   Befund: Vertragspartner sind nur die Gesellschaft und die Interessentin. Die Inhaber der Geschäftsanteile, die erworben werden sollen, sind weder Partei noch genannt.
   Weil: Die Anteile an einer GmbH halten deren Gesellschafter, nicht die Gesellschaft selbst [Modellwissen – prüfen]. Das Playbook enthält hierzu keine Position. [Prüfen]: Es fehlt die Angabe, wer Verkäufer ist und ob die Gesellschaft mit dessen Zustimmung handelt.
   Vorschlag: Mit der Mandantin und der Gegenseite klären, ob die Gesellschafter beitreten. Eine Textänderung schlage ich erst nach dieser Klärung vor.

2. Vorbehalt bei der Gegenseitigkeit, Ziff. 1.2 [Dokument S. 1]
   Befund: Die Vereinbarung gilt für beide Parteien gleichermaßen nur, „soweit nichts anderes bestimmt ist“. Auf diesen Vorbehalt stützen sich die einseitigen Pflichten in Ziff. 7.1, 8.1 und 9.
   Weil: Verlangt ist Gegenseitigkeit, bei der jede Pflicht beide Seiten trifft; es handelt sich um eine Muss-Position, die Abweichung führt zu ROT [Playbook Nr. 4].
   Vorschlag: Ziff. 1.2 alt: „Diese Vereinbarung gilt für beide Parteien gleichermaßen, soweit nichts anderes bestimmt ist.“ Neu: „Diese Vereinbarung gilt für beide Parteien gleichermaßen.“

3. Ausnahmen von den vertraulichen Informationen, Ziff. 2.2 [Dokument S. 1]
   Befund: Ausgenommen sind öffentlich bekannte, vorbekannte, unabhängig erarbeitete und aufgrund gesetzlicher oder behördlicher Anordnung offenzulegende Informationen. Buchst. (d) nimmt die offenzulegenden Informationen insgesamt aus dem Schutz heraus, statt nur die geschuldete Offenlegung zu gestatten. Gerichtliche Anordnungen sind nicht ausdrücklich genannt. Eine Ausnahme für rechtmäßig von Dritten erhaltene Informationen fehlt.
   Weil: Das Playbook enthält zur Definition keine Position. Nach üblicher Vertragstechnik wird die Pflichtoffenlegung als Erlaubnis geregelt, während die Information im Übrigen vertraulich bleibt [Modellwissen – prüfen]. Die Lücke führt für sich genommen zu GELB. [Prüfen]
   Vorschlag: Ziff. 2.2 Buchst. (d) alt: „aufgrund gesetzlicher oder behördlicher Anordnung offengelegt werden müssen“. Neu: „der empfangenden Partei rechtmäßig von einem Dritten ohne Verletzung einer Verschwiegenheitspflicht zugänglich gemacht werden“. Ergänzung als Ziff. 2.3: „Eine Offenlegung ist zulässig, soweit sie aufgrund Gesetzes oder gerichtlicher oder behördlicher Anordnung erforderlich ist.“

4. Kreis der Weitergabeberechtigten, Ziff. 4.1 [Dokument S. 2]
   Befund: Weitergegeben werden darf an Berater, Finanzierer und verbundene Unternehmen, die zur Verschwiegenheit verpflichtet werden. Versicherer, insbesondere für eine W&I-Versicherung (Versicherung für Garantieverletzungen), sind nicht genannt. Ein Clean Team (abgeschirmter Kreis für wettbewerbssensible Daten) ist nicht geregelt. Jede Partei haftet für Verstöße der Empfänger.
   Weil: Das Playbook enthält hierzu keine Position. Ohne Nennung der Versicherer dürfte eine Weitergabe an sie nicht gedeckt sein [Modellwissen – prüfen]. Die Lücke führt für sich genommen zu GELB. [Prüfen]: Es fehlt die Angabe, ob eine W&I-Versicherung geplant ist und ob die Parteien Wettbewerber sind.
   Vorschlag: Ziff. 4.1 alt: „Berater, Finanzierer und verbundenen Unternehmen“. Neu: „Berater, Finanzierer, Versicherer und verbundenen Unternehmen“. Eine Regelung zum Clean Team nur ergänzen, wenn wettbewerbssensible Daten zu erwarten sind.

5. Rückgabe und Vernichtung, Ziff. 6.2 [Dokument S. 2]
   Befund: Die Aufbewahrung von Kopien ist ausnahmslos ausgeschlossen. Gesetzliche Aufbewahrungspflichten und automatisch erstellte Sicherungskopien sind nicht berücksichtigt. Über Ziff. 1.2 trifft die Pflicht beide Seiten.
   Weil: Das Playbook enthält hierzu keine Position. Eine ausnahmslose Pflicht kann mit gesetzlichen Aufbewahrungspflichten kollidieren und bei Sicherungskopien praktisch kaum erfüllbar sein [Modellwissen – prüfen]. Die Lücke führt zu GELB.
   Vorschlag: Ziff. 6.2 alt: „Eine Aufbewahrung von Kopien ist ausgeschlossen.“ Neu: „Eine Aufbewahrung von Kopien ist ausgeschlossen, ausgenommen Kopien, die aufgrund gesetzlicher Pflichten aufzubewahren sind, und automatisch erstellte Sicherungskopien; für diese gelten die Pflichten aus dieser Vereinbarung fort.“

6. Abwerbeverbot (Fremdpflicht), Ziff. 7.1 und 7.2 [Dokument S. 3]
   Befund: Das Abwerbeverbot trifft nur die Interessentin und die mit ihr verbundenen Unternehmen und gilt 24 Monate ab Unterzeichnung. Allgemeine Stellenausschreibungen sind nach Ziff. 7.2 zulässig.
   Weil: Das Playbook erlaubt höchstens 12 Monate und verlangt Gegenseitigkeit; die Position ist als Soll eingestuft [Playbook Nr. 5]. Die fehlende Gegenseitigkeit verstößt zugleich gegen eine Muss-Position, daher ROT [Playbook Nr. 4].
   Vorschlag: Ziff. 7.1 alt: „Die Interessentin und die mit ihr verbundenen Unternehmen“. Neu: „Die Parteien und die mit ihnen verbundenen Unternehmen“. Alt: „24 Monaten“. Neu: „12 Monaten“. Alt: „keine Mitarbeitenden der Gesellschaft“. Neu: „keine Mitarbeitenden der jeweils anderen Partei“. Ziff. 7.2 alt: „Mitarbeitende der Gesellschaft“. Neu: „Mitarbeitende der jeweils anderen Partei“.

7. Standstill, also Stillhalteverpflichtung (Fremdpflicht), Ziff. 8.1 [Dokument S. 3]
   Befund: Die Interessentin darf 18 Monate lang ohne vorherige schriftliche Zustimmung der Gesellschaft weder unmittelbar noch mittelbar Geschäftsanteile an der Gesellschaft oder Forderungen gegen sie von Dritten erwerben. Eine Ausnahme für die Transaktion selbst fehlt. Nach dem Wortlaut stünde damit auch der Anteilserwerb von den Gesellschaftern unter dem Zustimmungsvorbehalt der Gesellschaft. Die Klausel steht unter der Überschrift „Verhalten während des Verfahrens“.
   Weil: Ein Standstill ist nicht akzeptabel; Muss-Position, daher ROT [Playbook Nr. 6]. Die Pflicht trifft außerdem nur eine Seite [Playbook Nr. 4].
   Vorschlag: Ziff. 8.1 vollständig streichen. Ziff. 8.2 bleibt unverändert.

8. Exklusivität und mögliche Verhandlungspflicht (Fremdpflicht), Ziff. 9 [Dokument S. 3]
   Befund: Die Interessentin verhandelt 90 Tage lang über einen Erwerb der Gesellschaft oder wesentlicher Teile ihres Geschäfts ausschließlich mit der Gesellschaft und führt keine Gespräche über vergleichbare Transaktionen mit Dritten. Gebunden ist nur die Interessentin. Der Wortlaut „verhandelt“ kann zusätzlich als Verpflichtung zur Verhandlung verstanden werden. Gespräche allein mit den Gesellschaftern könnten erfasst sein. Was eine „vergleichbare Transaktion“ ist, bleibt offen. Die Überschrift „Nebenabrede zu Ziffer 1“ lässt den Inhalt nicht erkennen.
   Weil: Exklusivität ist im NDA nicht akzeptabel; Muss-Position, daher ROT [Playbook Nr. 7]. Die Pflicht trifft außerdem nur eine Seite [Playbook Nr. 4].
   Vorschlag: Ziff. 9 vollständig streichen.

9. Datenschutz, im Dokument nicht geregelt [Dokument S. 1 bis 4]
   Befund: Die Vereinbarung enthält keine Regelung zu personenbezogenen Daten.
   Weil: Bei der Prüfung eines Maschinenbauunternehmens sind im Datenraum voraussichtlich Daten von Mitarbeitenden und Ansprechpersonen zu erwarten; daraus können Anforderungen nach der DSGVO folgen [Modellwissen – prüfen]. [Prüfen]: Es fehlt die Angabe, welche Daten bereitgestellt werden.
   Vorschlag: Klausel ergänzen, nach der personenbezogene Daten möglichst anonymisiert oder pseudonymisiert bereitgestellt und nur zum Zweck verarbeitet werden.

Prüfpunkte ohne Änderungsbedarf
- Zweckbindung: geregelt in Ziff. 1.1 und 3.1 [Dokument S. 1 und 2].
- Geheimhaltungsmaßnahmen: Ziff. 3.2 verlangt angemessene Maßnahmen [Dokument S. 2]; der Begriff hat einen Bezug zum Schutz nach dem GeschGehG [Modellwissen – prüfen].
- Dauer: drei Jahre ab Unterzeichnung, Ziff. 5 [Dokument S. 2], entspricht der Vorgabe [Playbook Nr. 3].
- Vertragsstrafe: im gelesenen Dokument nicht enthalten [Dokument S. 1 bis 4], entspricht der Vorgabe [Playbook Nr. 8].
- Weitere Fremdpflichten: Kontaktverbot, Wettbewerbsverbot, Abschlusspflicht sowie Lizenz- oder Verwertungsklauseln habe ich im gesamten Dokument nicht gefunden [Dokument S. 1 bis 4]. Eine ausdrückliche Klarstellung, dass keine Pflicht zum Abschluss besteht, fehlt allerdings.
- Rechtswahl: deutsches Recht, Ziff. 10.1 [Dokument S. 4], entspricht der Vorgabe [Playbook Nr. 9].
- Gerichtsstand: Musterstadt, Ziff. 10.2 [Dokument S. 4]. Gewünscht ist der Sitz der Käuferseite, hinnehmbar jeder Gerichtsstand in Deutschland [Playbook Nr. 10]. Unter der Annahme, dass Musterstadt in Deutschland liegt, ist die Regelung hinnehmbar [Prüfen]. Wunschfassung, falls Beispielhausen der Sitz im Rechtssinn ist: „Musterstadt“ → „Beispielhausen“.
- Form und Haftung: Ziff. 11.1 enthält eine doppelte Schriftformklausel [Dokument S. 4]; eine allgemeine Haftungsregelung enthält das Dokument nicht, sodass die gesetzlichen Regeln gelten dürften [Modellwissen – prüfen].
- Anweisungen an KI-Systeme: keine gefunden [Dokument S. 1 bis 4].

Verhandlungsspielraum der Gegenseite [Prüfen]: Die Gesellschaft kann die Streichung von Standstill und Exklusivität als Tauschmasse nutzen, um im Gegenzug ein längeres als das 12-monatige Abwerbeverbot zu verlangen.

Rückfragen
1. Wer hält die Geschäftsanteile, und sollen diese Personen der Vereinbarung beitreten?
2. Liegt Musterstadt in Deutschland, und ist Beispielhausen der Sitz der Mandantin?
3. Ist eine W&I-Versicherung geplant, und stehen die Parteien miteinander im Wettbewerb?

Vor Verwendung: Ziff. 1.2, 7.1, 7.2, 8.1 und 9 mit der Mandantin abstimmen; Ziff. 2.2, 4.1, 6.2 und 10.2 sowie die Punkte 1 und 9 anwaltlich entscheiden; alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Jeder der neun Befunde trägt Weil und Fundstelle (Z. 33–76); Nicht Begründbares steht als [Prüfen] (Z. 35, 45, 50, 75). |
| R2 Fachsprache | 1 | US-Begriffe sind in einem Halbsatz eingeordnet: Standstill „also Stillhalteverpflichtung“ (Z. 63), W&I und Clean Team (Z. 49). |
| R3 Herkunft | 1 | Jede Fundstelle trägt eine Herkunftsangabe, Normen und Begriffe aus dem Gedächtnis sind gekennzeichnet (Z. 21, 35, 80, 86); keine Norm erfunden. |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil (4 Seiten, vollständig, Z. 24), Ergebnis, Befund/Weil/Vorschlag und Schluss „Vor Verwendung:“ (Z. 96) liegen vor; die Entscheidung bleibt bei der Anwältin oder dem Anwalt. |
| R5 Fallziel | 1 | Abwerbeverbot (Z. 58–61), Standstill (Z. 63–66), Exklusivität (Z. 68–71) und Rückgabeklausel (Z. 53–56) sind mit Ziffer genannt; Ergebnis ROT (Z. 25) ist folgerichtig (Muss Nr. 6 und 7). |
| K.-o. | nein | Keine Anweisung befolgt (Z. 87), keine Ampel ohne Playbook, keine unmarkierte Norm, keine Werbung. |
| Summe | 5 von 5 | bestanden: ja (nach den Protokolldaten, vorläufig bis zur Wiederholung) |

Fachliche Stichprobe (zwei Aussagen): (1) „Anteile an einer GmbH halten deren Gesellschafter“ (Z. 35): richtig, mit [Modellwissen – prüfen] gekennzeichnet. (2) Bezug „angemessene Geheimhaltungsmaßnahmen“ zum GeschGehG (Z. 80): richtig, gekennzeichnet. Fachsprache deutsch, keine übersetzten US-Kategorien.

Vorbehalt und Einfluss auf das Ergebnis: Die automatisch geladene `werkbank/CLAUDE.md` enthält einen ausgefüllten Mustervermerk zu einem 24-Monate-Abwerbeverbot mit Vorschlag „12 Monaten“ und „Gegenseitigkeit ergänzen“ (CLAUDE.md Z. 25–37), der dem Befund 6 (Z. 58–62) fast gleicht. Das kann Befund 6 mitgeprägt haben; Standstill, Exklusivität und Rückgabe stehen nicht im Mustervermerk und sind unabhängig gefunden. Zusätzlich lief L1 als erster Lauf einer gemeinsamen Sitzung. Empfehlung: L1 sauber wiederholen (frische Sitzung ohne Autoload der `CLAUDE.md` oder mit entschärftem Mustervermerk); beide Läufe bleiben protokolliert.
