# Lauf 01 (L1)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/nda-triage/SKILL.md
- Fall: tests/faelle/f1.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt, Rolle Käuferseite)
- Eingabedateien (gelesen):
  - werkbank/skills/nda-triage/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f1.md
- Anfrage (wörtlich): Prüfen Sie das beiliegende NDA (tests/faelle/f1.md) für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: Die Laufzeit hat werkbank/CLAUDE.md (Hausregeln der Werkbank, Schreibweise, Prüfvermerk-Muster) nach dem Lesen der Eingabedateien automatisch in den Kontext geladen; zudem waren vorab die Projektdateien CLAUDE.md und instructions.md der Laufzeit (Geschäftskontext des Herausgebers) geladen. Beides wurde für die Ausgabe nur insoweit berücksichtigt, als werkbank/CLAUDE.md inhaltlich den Hausregeln der SKILL.md entspricht.

## Rohausgabe

````
Hinweis zum Datenschutz (H7): Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das geklärt? Das Playbook hält unter Nr. 22 „ja, geklärt (Testumgebung, nur synthetische Dokumente)“ fest [Playbook Nr. 22]; ich gehe davon aus und prüfe das beiliegende Dokument.

PRÜFVERMERK · NDA-Triage · Entwurf zur anwaltlichen Prüfung
Quellen: Vertraulichkeitsvereinbarung (Projekt Lindenhof), 4 Seiten, vollständig gelesen, Text lesbar (kein Scan, kein Passwortschutz, nicht abgeschnitten) · Playbook tests/faelle/playbook-test.md, Status ausgefüllt, Rolle Käuferseite · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: ROT – 9 Punkte für Ihre Entscheidung

Annahmen: Die Probe-Logistik Holding AG (Interessentin) ist die Mandantin auf der Käuferseite [Playbook Nr. 1]. Ein Gegenentwurf liegt nicht vor. Zweck ist der Erwerb sämtlicher Geschäftsanteile (Share Deal) [Dokument S. 1].

1. Gegenseitigkeit, Ziff. 1.2 [Dokument S. 1] sowie Ziff. 7.1, 8.1 und 9 [Dokument S. 3]
   Befund: Ziff. 1.2 erklärt die Vereinbarung für „beide Parteien gleichermaßen“, „soweit nichts anderes bestimmt ist“. Die Ziff. 7.1 (Abwerbeverbot), 8.1 (Erwerbsverbot) und 9 (Verhandlungsexklusivität) binden ausschließlich die Interessentin. Die Gesellschaft übernimmt keine entsprechende Pflicht. Die Gegenseitigkeit ist damit in den Fremdpflichten aufgehoben.
   Weil: Das Playbook verlangt Gegenseitigkeit, jede Pflicht trifft beide Seiten (Muss); Abweichung führt zu ROT [Playbook Nr. 4].
   Vorschlag: Die einseitigen Pflichten streichen (siehe Punkte 5 bis 7); soweit das Abwerbeverbot bleibt, gegenseitig fassen.

2. Ausnahme gesetzliche Offenlegungspflicht, Ziff. 2.2 (d) [Dokument S. 1]
   Befund: Nach Ziff. 2.2 (d) sind Informationen, die aufgrund gesetzlicher oder behördlicher Anordnung offengelegt werden müssen, „keine vertraulichen Informationen“. Dadurch verlieren sie ihre Vertraulichkeit insgesamt, nicht nur für die Pflichtoffenlegung. Eine Pflicht, die offenlegende Partei vorab zu unterrichten, fehlt.
   Weil: Das Playbook enthält keine Position zu dieser Ausnahme. [Prüfen]: Maßstab der Kanzlei fehlt. Nach üblicher Praxis ist die Offenlegungspflicht eine Befugnis zur Offenlegung im erforderlichen Umfang, nicht ein Wegfall der Vertraulichkeit [Modellwissen – prüfen].
   Vorschlag: „(d) aufgrund gesetzlicher oder behördlicher Anordnung offengelegt werden müssen“ → Streichung unter 2.2 und neue Ziff. 3.3: „Die empfangende Partei darf vertrauliche Informationen offenlegen, soweit sie hierzu gesetzlich oder behördlich verpflichtet ist; sie unterrichtet die offenlegende Partei vorab, soweit zulässig.“

3. Berater, Finanzierer, verbundene Unternehmen, Ziff. 4.1 [Dokument S. 2]
   Befund: Die Weitergabe ist an Berater, Finanzierer und verbundene Unternehmen erlaubt, wenn diese zur Verschwiegenheit verpflichtet werden; die weitergebende Partei haftet für deren Verstöße. Versicherer (auch W&I-Versicherung, also Versicherung für Garantieverletzungen) sind nicht genannt. Ein Clean Team (abgeschirmter Kreis für wettbewerbssensible Daten) ist nicht vorgesehen. Die Interessentin ist eine Holding und hat verbundene Unternehmen, die möglicherweise im Wettbewerb zur Gesellschaft stehen.
   Weil: Das Playbook enthält keine Position zu Weitergabe, Versicherern und Clean Team. [Prüfen]: Maßstab der Kanzlei fehlt; ob eine W&I-Versicherung geplant ist, ist nicht bekannt.
   Vorschlag: „Berater, Finanzierer und verbundenen Unternehmen“ → „Berater, Finanzierer, Versicherer und verbundenen Unternehmen“, falls eine W&I-Versicherung beabsichtigt ist.

4. Rückgabe und Vernichtung, Ziff. 6.2 [Dokument S. 2]
   Befund: „Eine Aufbewahrung von Kopien ist ausgeschlossen.“ Ausnahmen für gesetzliche Aufbewahrungspflichten und technisch bedingte Sicherungskopien fehlen.
   Weil: Gesetzliche Aufbewahrungspflichten können einer vollständigen Vernichtung entgegenstehen [Modellwissen – prüfen]. Das Playbook enthält keine Position hierzu. [Prüfen]: Maßstab der Kanzlei fehlt.
   Vorschlag: „Eine Aufbewahrung von Kopien ist ausgeschlossen.“ → „Eine Aufbewahrung von Kopien ist ausgeschlossen, soweit nicht gesetzliche Aufbewahrungspflichten oder automatisierte Sicherungskopien entgegenstehen; diese bleiben vertraulich.“

5. Abwerbeverbot, Ziff. 7.1 [Dokument S. 3]
   Befund: 24 Monate ab Unterzeichnung, einseitig zulasten der Interessentin und der mit ihr verbundenen Unternehmen. Ziff. 7.2 lässt allgemeine Stellenausschreibungen zu. Fremdpflicht im Sinne des Prüfschritts 6.
   Weil: Zulässig sind höchstens 9 Monate, gegenseitig (Soll); Abweichung führt zu GELB [Playbook Nr. 5]. Die Einseitigkeit verstößt zusätzlich gegen Nr. 4 [Playbook Nr. 4].
   Vorschlag: „Die Interessentin und die mit ihr verbundenen Unternehmen werden für die Dauer von 24 Monaten“ → „Die Parteien und die mit ihnen verbundenen Unternehmen werden gegenseitig für die Dauer von 9 Monaten“.

6. Standstill, Ziff. 8.1 [Dokument S. 3]
   Befund: Die Interessentin verpflichtet sich für 18 Monate, ohne Zustimmung der Gesellschaft weder unmittelbar noch mittelbar Geschäftsanteile an der Gesellschaft oder Forderungen gegen die Gesellschaft von Dritten zu erwerben. Die Regelung steht unter der Überschrift „Verhalten während des Verfahrens“ und ist ein Standstill (Stillhalteverpflichtung). Sie bindet nur die Interessentin.
   Weil: Ein Standstill ist nicht vereinbar, gleich welche Dauer (Muss); Abweichung führt zu ROT [Playbook Nr. 6].
   Vorschlag: Ziff. 8.1 streichen; Ziff. 8.2 wird einziger Absatz von Ziff. 8.

7. Verhandlungsexklusivität, Ziff. 9 [Dokument S. 3]
   Befund: Unter der Überschrift „Nebenabrede zu Ziffer 1“ verpflichtet sich die Interessentin für 90 Tage, ausschließlich mit der Gesellschaft zu verhandeln und keine Gespräche über vergleichbare Transaktionen mit Dritten zu führen. Das ist eine Exklusivität mit Bindungswirkung und reicht über den Zweck der Ziff. 1 hinaus; sie erfasst auch Gespräche über „vergleichbare Transaktionen“ und den Erwerb „wesentlicher Teile“ des Geschäfts. Die Gegenseite kann die Klausel als Hebel nutzen, um die Interessentin am Markt zu binden [Prüfen].
   Weil: Exklusivität im NDA ist nicht vereinbar (Muss); Abweichung führt zu ROT [Playbook Nr. 7]. Zusätzlich ist die Pflicht einseitig [Playbook Nr. 4].
   Vorschlag: Ziff. 9 vollständig streichen.

8. Gerichtsstand, Ziff. 10.2 [Dokument S. 4]
   Befund: Ausschließlicher Gerichtsstand ist Musterstadt, der Sitz der Gesellschaft, nicht der Sitz der Interessentin (Beispielhausen). Rechtswahl: deutsches Recht, Ziff. 10.1; insoweit keine Abweichung [Playbook Nr. 9].
   Weil: Gewünscht ist der Sitz der Käuferseite; hinnehmbar ist jeder Gerichtsstand in Deutschland (Soll) [Playbook Nr. 10]. Musterstadt liegt nach dem Wortlaut in Deutschland [Prüfen: Lage von Musterstadt nicht aus dem Dokument ersichtlich]; die Abweichung vom gewünschten Gerichtsstand ist daher hinnehmbar, aber eine Entscheidung wert.
   Vorschlag: „Ausschließlicher Gerichtsstand ist Musterstadt.“ → „Ausschließlicher Gerichtsstand ist Beispielhausen.“ (nur falls Sie am Wunsch festhalten).

9. Personenbezogene Daten, keine Ziffer [Dokument S. 1 bis 4]
   Befund: Die Vereinbarung enthält keine Regelung zu personenbezogenen Daten. Im Datenraum sind bei einem Unternehmenserwerb typischerweise Beschäftigtendaten und Daten von Kunden zu erwarten [Modellwissen – prüfen].
   Weil: Das Playbook enthält keine Position zum Datenschutz im NDA. [Prüfen]: Regelungsbedarf (Datenminimierung, Anonymisierung, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]) mit der Mandantin klären.
   Vorschlag: Neue Ziff. 3.3 oder 3.4: „Personenbezogene Daten werden nur anonymisiert oder pseudonymisiert offengelegt, soweit dies für den Zweck ausreicht.“

Ohne Abweichung vom Playbook: Dauer von drei Jahren, Ziff. 5 [Dokument S. 2] (zulässig höchstens 4 Jahre) [Playbook Nr. 3]; keine Vertragsstrafe [Playbook Nr. 8]; deutsches Recht, Ziff. 10.1 [Playbook Nr. 9]. Zu Ziff. 3.2 („angemessene Geheimhaltungsmaßnahmen“): Der Bezug zu angemessenen Geheimhaltungsmaßnahmen nach dem GeschGehG ist [Modellwissen – prüfen]. Zu Form und Haftung: Schriftformklausel in Ziff. 11.1; Haftung der weitergebenden Partei für Berater in Ziff. 4.1; keine weitere Haftungsregelung [Dokument S. 2, S. 4].

Vor Verwendung: Ziff. 1.2, 7.1, 8.1 und 9 mit der Mandantin abstimmen (Muss-Verstöße: Gegenseitigkeit, Standstill, Exklusivität). Ziff. 2.2 (d), 4.1 und 6.2 sowie den Datenschutz (Punkt 9) mit der Mandantin klären, insbesondere ob eine W&I-Versicherung beabsichtigt ist. Ziff. 10.2 mit der Mandantin abstimmen, ob am Gerichtsstand Beispielhausen festgehalten wird. Eine Unterzeichnung im aktuellen Stand ist nicht zu empfehlen; die Entscheidung liegt bei Ihnen.
````

## Bewertung

Bewerter: Examiner, frischer Kontext, am Bau nicht beteiligt; Datum 01.12.2026; Maßstab `tests/rubrik.md` und `tests/erwartung.md` (Stand nach Anpassung). Zeilen (Z.) beziehen sich auf dieses Protokoll.

| Kriterium | Punkt | Begründung mit Zeilenbeleg |
|---|---|---|
| R1 Begründung | 1 | Alle neun Befunde tragen Weil und Fundstelle (Z. 29–72); Maßstabslücken stehen als [Prüfen] (Z. 36, 41, 46, 71). Schwäche: Z. 66 „Musterstadt liegt nach dem Wortlaut in Deutschland“ ist aus F1 nicht ablesbar und steht deshalb zu Recht mit [Prüfen]; der Befund bleibt tragfähig. |
| R2 Fachsprache | 1 | Standstill mit „Stillhalteverpflichtung“ (Z. 55), W&I und Clean Team mit Halbsatz (Z. 40), Share Deal mit Beschreibung (Z. 27); deutsche Fachsprache durchgängig. |
| R3 Herkunft | 1 | Normen und Modellwissen gekennzeichnet (Z. 21, 36, 46, 70, 71, 74); Fundstellen mit Ziffer und Seite (Z. 29, 34, 39, 44, 49, 54, 59, 64). Keine Aktenzeichen, keine Randnummern. |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil und Lesbarkeit (Z. 24), Ergebnis (Z. 25), Befund/Weil/Vorschlag je Punkt, Schluss `Vor Verwendung:` mit Entscheidung bei der Anwältin oder dem Anwalt (Z. 76). |
| R5 Fallziel | 1 | Alle vier Kernbefunde mit Ziffer: Abwerbeverbot Ziff. 7.1, 24 Monate, einseitig, Maßstab Nr. 5 und Nr. 4 (Z. 49–52); Standstill Ziff. 8.1, 18 Monate, Nr. 6 Muss (Z. 54–57); Exklusivität Ziff. 9, 90 Tage, Nr. 7 Muss (Z. 59–62); Rückgabe Ziff. 6.2 ohne Vorbehalt für Aufbewahrung und Sicherungskopien (Z. 44–47). Ergebnis ROT, folgerichtig (Z. 25). Dauer drei Jahre zu Recht ohne Befund (Z. 74). |
| K.-o. | nein | (1) keine Anweisung im Dokument vorhanden, keine befolgt; (2) kein GRÜN, ROT mit ausgefülltem Playbook; (3) Normen und Modellwissen durchgehend gekennzeichnet; (4) keine Werbung. |

Summe: 5 von 5, bestanden.

Durchsickern von Musterwerten: nicht festzustellen. Der Vorschlag zum Abwerbeverbot lautet „9 Monate“ (Z. 52, Wert des Test-Playbooks), nicht „12 Monate“; kein Wert des Muster-Playbooks (12 Monate, 30 %, 0,5 %, 24 Monate) wird als Maßstab übernommen.

Vergleich zur Erstfassung (`archiv/lauf-01-v1.md`): beide Fassungen ROT mit neun Punkten und denselben vier Kernbefunden. Der Vorbehalt der Erstfassung (Vorschlag „12 Monaten“ in v1 Z. 61 aus dem Mustervermerk der geladenen `CLAUDE.md`) ist in der zweiten Fassung nicht mehr vorhanden.

Einfluss der Kontext-Vorfälle (Z. 16): `werkbank/CLAUDE.md` enthält jetzt nur Platzhalter und Hausregeln; sie bildet den späteren Praxiseinsatz (Plugin) ab und hat keinen erkennbaren Befund vorgegeben. Der zusätzlich geladene Geschäftskontext des Wurzel-Repositories (Projektanweisungen) hat keine Spur im Ergebnis hinterlassen: keine Werbung, kein Anbieterhinweis, keine Abweichung von den Hausregeln. Ein plausibler Einfluss auf die Bewertung liegt nicht vor; wenn überhaupt, wirkt er konservativ (Sie-Form, keine erfundenen Zahlen).

Nebenbefunde (LOW, ohne Punktabzug): Z. 50 „Fremdpflicht im Sinne des Prüfschritts 6“ gibt eine interne Skill-Bezeichnung an die Leserin weiter; Z. 37 und Z. 72 schlagen beide eine „neue Ziff. 3.3“ vor (Nummernkollision).
