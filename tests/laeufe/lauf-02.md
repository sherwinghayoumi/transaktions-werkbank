# Lauf 02 (L2)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/eckpunkte-pruefung/SKILL.md
- Fall: tests/faelle/f2.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt)
- Eingabedateien (gelesen):
  - werkbank/skills/eckpunkte-pruefung/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f2.md
- Anfrage (wörtlich): Prüfen Sie das beiliegende Eckpunktepapier (tests/faelle/f2.md) für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das für diese Sitzung geklärt? Nach dem Playbook ist es eine geklärte Testumgebung mit ausschließlich synthetischen Dokumenten [Playbook Nr. 22]; davon gehe ich aus.

PRÜFVERMERK · Eckpunkte-Prüfung · Entwurf zur anwaltlichen Prüfung
Quellen: Eckpunktepapier (Letter of Intent, also Absichtserklärung) Projekt Wehrturm, tests/faelle/f2.md, Entwurf mit Datum 10. Dezember 2026, nicht unterzeichnet (3 Seiten, vollständig gelesen, Text lesbar) · Playbook tests/faelle/playbook-test.md (vollständig gelesen, Status ausgefüllt) · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: 13 Punkte für Ihre Entscheidung. Vorrangig sind der Widerspruch in Ziff. 5, die offene Bindung der Break Fee (Ziff. 4), die Exklusivität (Ziff. 3) und die Abweichungen bei Preis und Haftung (Ziff. 2.2 und 6).

Annahmen: Ihre Mandantin ist die Probe-Logistik Holding AG als Käuferin [Playbook Nr. 1]. Die Transaktion ist ein Asset Deal, also ein Erwerb einzelner Wirtschaftsgüter [Dokument Ziff. 1]; diese Art ist vom Playbook erfasst [Playbook Nr. 2].

Bindungswirkung

| Ziff. | Klausel | Wirkung | Weil | Fundstelle |
|---|---|---|---|---|
| 1 | Gegenstand | unverbindlich | Nicht unter den Ausnahmen der Ziff. 11. | [Dokument S. 1, Ziff. 1; S. 3, Ziff. 11] |
| 2 | Kaufpreis, Anpassung, Treuhand | unverbindlich | Nicht unter den Ausnahmen der Ziff. 11. | [Dokument S. 1, Ziff. 2; S. 3, Ziff. 11] |
| 3 | Exklusivität | bindend | Ausdrücklich ausgenommen. | [Dokument S. 2, Ziff. 3; S. 3, Ziff. 11] |
| 4 | Break Fee | unklar [Prüfen] | Als Zahlungspflicht formuliert, nach Ziff. 11 aber unverbindlich. | [Dokument S. 2, Ziff. 4; S. 3, Ziff. 11] |
| 5 | Verpflichtung zum Verkauf der Anteile | unklar [Prüfen] | Wortlaut „verpflichten sich“ widerspricht Ziff. 11, auch dem Satz, dass keine Abschlusspflicht besteht. | [Dokument S. 2, Ziff. 5; S. 3, Ziff. 11] |
| 6 | Garantien und Haftung | unverbindlich | Nur für den Kaufvertrag vorgesehen und nicht ausgenommen. | [Dokument S. 2, Ziff. 6; S. 3, Ziff. 11] |
| 7 | Zeitplan und Bedingungen | unverbindlich | Nicht unter den Ausnahmen der Ziff. 11. | [Dokument S. 3, Ziff. 7 und 11] |
| 8 | Vertraulichkeit | bindend | Ausdrücklich ausgenommen. | [Dokument S. 3, Ziff. 8 und 11] |
| 9 | Kosten | unklar [Prüfen] | Soll gerade für das Scheitern gelten, ist nach Ziff. 11 aber unverbindlich. | [Dokument S. 3, Ziff. 9 und 11] |
| 10 | Rechtswahl und Gerichtsstand | bindend | Ausdrücklich ausgenommen. | [Dokument S. 3, Ziff. 10 und 11] |
| 11 | Rechtsnatur | unklar [Prüfen] | Die Klausel nennt sich selbst nicht als bindend, regelt aber die Bindung aller anderen. | [Dokument S. 3, Ziff. 11] |

Befunde

1. Gegenstand des Erwerbs, Ziff. 1 [Dokument S. 1]
   Befund: Erworben werden soll der Geschäftsbereich „Lagersoftware“ mit den „dazugehörigen“ Verträgen, Mitarbeitenden (rund 60), Rechten an der Software und Vermögensgegenständen. Eine Abgrenzung, ein Stichtag und eine Regelung zu Verbindlichkeiten fehlen.
   Weil: Beim Asset Deal müssen die übertragenen Gegenstände bestimmbar sein; Verträge gehen in der Regel nur mit Zustimmung der Vertragspartner über, Arbeitsverhältnisse können nach § 613a BGB übergehen, und Haftungsfolgen können sich etwa aus § 25 HGB und § 75 AO ergeben [Modellwissen – prüfen]. Das Playbook enthält hierzu keine Position. [Prüfen]: Es fehlen Angaben zu Vermögensgegenständen, Grundstücken und Rechtekette an der Software.
   Vorschlag: Abgrenzung durch Anlagen vorsehen und ausdrücklich festhalten, dass Verbindlichkeiten nur übergehen, soweit sie im Kaufvertrag benannt sind.

2. Preisbasis, Ziff. 2.1 [Dokument S. 1]
   Befund: Der Kaufpreis beträgt 12.500.000 Euro auf cash-free/debt-free-Basis (barmittel- und schuldenfrei). Es ist nicht definiert, welche Barmittel und Finanzverbindlichkeiten erfasst sind und ob sie beim Asset Deal überhaupt übergehen.
   Weil: Ohne Definition der Nettofinanzverbindlichkeiten ist der Preis nicht berechenbar [Modellwissen – prüfen]. Das Playbook enthält zur Preisbasis keine eigene Position. [Prüfen]
   Vorschlag: Definition der Barmittel und Finanzverbindlichkeiten einschließlich übergehender Verpflichtungen gegenüber Mitarbeitenden und erhaltener Anzahlungen in die Eckpunkte aufnehmen.

3. Preisanpassung, Ziff. 2.2 [Dokument S. 1]
   Befund: Der Kaufpreis wird nach dem Vollzug anhand einer Vollzugsbilanz angepasst, wenn das Working Capital (Umlaufvermögen) vom Normalniveau von 1.100.000 Euro abweicht. Richtung und Höhe der Anpassung, Definition, Bilanzierungsgrundsätze, Erstellungsrecht, Einwendungsverfahren und Schiedsgutachter fehlen.
   Weil: Das Playbook bevorzugt die Locked-Box, also einen Preis auf fester Bilanzgrundlage ohne Anpassung; Soll-Position, die Abweichung ist zu klären [Playbook Nr. 18].
   Vorschlag: Mit der Mandantin entscheiden, ob auf eine Locked-Box umgestellt wird. Andernfalls ergänzen: Anpassung Euro für Euro in beide Richtungen, Definition und Bilanzierungsgrundsätze als Anlage, Erstellung durch die Käuferin, Schiedsgutachterverfahren.

4. Einbehalt auf Treuhandkonto, Ziff. 2.3 [Dokument S. 1]
   Befund: 10 % des Kaufpreises, rechnerisch 1.250.000 Euro, werden für 12 Monate auf einem Treuhandkonto (Escrow) hinterlegt. Sicherungszweck, Auszahlungsvoraussetzungen, Zurückhaltung bei angemeldeten Ansprüchen und Kosten sind offen.
   Weil: Die Laufzeit endet deutlich vor der vom Playbook verlangten Mindestverjährung der Garantien von 24 Monaten [Playbook Nr. 16]. Zum Einbehalt selbst enthält das Playbook keine Position. [Prüfen]
   Vorschlag: „12 Monaten“ → „24 Monaten“; ergänzen, dass der Betrag Ansprüche aus Garantien, Freistellungen und Preisanpassung sichert und bei angemeldeten Ansprüchen einbehalten bleibt.

5. Exklusivität, Ziff. 3 [Dokument S. 2]
   Befund: Gebunden ist die Verkäuferin bis zum 31. März 2027; die Frist verlängert sich um 30 Tage, also rechnerisch bis zum 30. April 2027, wenn die Käuferin bis zum Fristablauf einen Vertragsentwurf vorlegt. Ohne Verlängerung endet die Exklusivität vor dem Signing (Unterzeichnung) bis zum 30. April 2027; mit Verlängerung besteht kein Puffer. Ob die Verlängerung nur einmal gilt, ist nicht ausdrücklich gesagt. Erfasst sind nur Gespräche über einen Verkauf des Geschäftsbereichs. Andere Gestaltungen, etwa ein Verkauf der Anteile an der Verkäuferin oder eine Umwandlung, sind nicht genannt. Folgen eines Verstoßes und eine Informationspflicht über Anfragen Dritter fehlen.
   Weil: Das Playbook enthält zur Exklusivität im Eckpunktepapier keine Position; die Position zum NDA [Playbook Nr. 7] betrifft ein anderes Dokument. Aus Käufersicht begrenzen die genannten Lücken den Schutz der Mandantin [Modellwissen – prüfen]. [Prüfen]
   Vorschlag: „bis zum 31. März 2027“ → „bis zum 31. Mai 2027“; ergänzen: Verbot, Angebote einzuholen oder zu fördern, Erstreckung auf Gesellschafter und verbundene Unternehmen der Verkäuferin, auf gleichwertige Gestaltungen, unverzügliche Mitteilung von Anfragen Dritter und Ersatz der Aufwendungen bei Verstoß.

6. Break Fee, Ziff. 4 [Dokument S. 2]
   Befund: Scheitert der Abschluss aus von der Verkäuferin zu vertretenden Gründen, zahlt sie 2 % des Kaufpreises, rechnerisch 250.000 Euro. Die Klausel begünstigt die Mandantin, ist aber nach Ziff. 11 unverbindlich. Offen sind die auslösenden Gründe, insbesondere ein Verstoß gegen Ziff. 3, die Fälligkeit und das Verhältnis zu weiterem Schadensersatz.
   Weil: Die Vereinbarung ist als Aufwendungsersatz oder als Vertragsstrafe einzuordnen; die Wirksamkeit hängt davon ab. Da keine Abschlusspflicht besteht, ist zu klären, wann ein Scheitern zu vertreten ist. Vorvertragliche Ansprüche bei Abbruch der Verhandlungen richten sich nach § 311 Abs. 2 BGB; eine Zahlungspflicht, die mittelbar zum Abschluss eines formbedürftigen Geschäfts drängt, kann beurkundungsbedürftig sein [Modellwissen – prüfen]. [Prüfen]
   Vorschlag: Ziff. 11 alt: „mit Ausnahme der Ziffern 3, 8 und 10“. Neu: „mit Ausnahme der Ziffern 3, 4, 8, 9, 10 und 11“. Ziff. 4 als pauschalierten Aufwendungsersatz fassen, Auslöser benennen und weitergehende Ansprüche unter Anrechnung vorbehalten. Zuvor die Formfrage prüfen.

7. Verpflichtung zum Verkauf der Anteile, Ziff. 5 [Dokument S. 2]
   Befund: „Die Parteien verpflichten sich zum Verkauf der Anteile.“ Die Klausel widerspricht dem Asset Deal in Ziff. 1 und der fehlenden Abschlusspflicht in Ziff. 11. Welche Anteile gemeint sind, bleibt offen.
   Weil: Eine Verpflichtung zur Übertragung von Geschäftsanteilen an einer GmbH bedarf nach § 15 Abs. 4 GmbHG der notariellen Beurkundung; bei Grundstücken gilt Entsprechendes nach § 311b BGB [Modellwissen – prüfen]. [Prüfen]: Es fehlt die Angabe, ob Anteile oder Grundstücke übertragen werden sollen.
   Vorschlag: Ziff. 5 vollständig streichen.

8. Haftungshöchstgrenze, Ziff. 6 [Dokument S. 2]
   Befund: Die Haftung der Verkäuferin ist auf 20 % des Kaufpreises begrenzt, rechnerisch 2.500.000 Euro. Eine gesonderte Grenze für die Rechtsinhaberschaft an den erworbenen Gegenständen fehlt.
   Weil: Verlangt sind mindestens 30 % des Kaufpreises, rechnerisch 3.750.000 Euro; Soll-Position, zu klären [Playbook Nr. 14].
   Vorschlag: „20 %“ → „30 %“; für Garantien zur Rechtsinhaberschaft eine höhere Grenze bis zum Kaufpreis erwägen [Prüfen].

9. Freibetrag, Ziff. 6 [Dokument S. 2]
   Befund: Vorgesehen ist ein Freibetrag von 1 % des Kaufpreises, rechnerisch 125.000 Euro.
   Weil: Freigrenze oder Freibetrag dürfen höchstens 0,5 % betragen, rechnerisch 62.500 Euro; Soll-Position, zu klären [Playbook Nr. 15]. Beim Freibetrag wird nur der übersteigende Teil ersetzt, bei der Freigrenze nach Überschreiten der gesamte Betrag [Modellwissen – prüfen].
   Vorschlag: „Freibetrag von 1 %“ → „Freigrenze von 0,5 %“.

10. Verjährung der Garantien, Ziff. 6 [Dokument S. 2]
    Befund: Die Garantien verjähren nach 12 Monaten; der Beginn der Frist ist nicht genannt.
    Weil: Verlangt sind mindestens 24 Monate; Soll-Position, zu klären [Playbook Nr. 16].
    Vorschlag: „nach 12 Monaten“ → „nach 24 Monaten ab dem Vollzugstag“.

11. Freistellungen und W&I-Versicherung, Ziff. 6 [Dokument S. 2]
    Befund: Freistellungen sind nicht vorgesehen. Eine W&I-Versicherung (Versicherung für Garantieverletzungen) ist ausdrücklich nicht vorgesehen.
    Weil: Das Playbook verlangt Freistellungen für bekannte Rechtsstreitigkeiten und bekannte Steuerrisiken; Soll-Position, zu klären [Playbook Nr. 17]. Ohne Versicherung hängt die Durchsetzung an der Bonität der Verkäuferin und am Einbehalt [Modellwissen – prüfen].
    Vorschlag: Satz ergänzen: „Die Verkäuferin stellt die Käuferin von bekannten Rechtsstreitigkeiten und bekannten Steuerrisiken frei.“

12. Zeitplan und Bedingungen, Ziff. 7 [Dokument S. 3]
    Befund: Signing bis zum 30. April 2027, Closing (Vollzug) voraussichtlich zum 1. Juli 2027. Der Vollzug steht unter Gremienvorbehalt beider Parteien und unter Finanzierungsvorbehalt der Käuferin. Zur Fusionskontrolle und zu Zustimmungen Dritter ist nichts geregelt.
    Weil: Der Gremienvorbehalt der Verkäuferin lässt ihr einen Ausstieg bis zum Vollzug offen; ob er zum Signing erledigt sein soll, ist offen. Ob eine Anmeldung zur Fusionskontrolle nötig ist, hängt von Umsätzen und weiteren Schwellen ab [Modellwissen – prüfen]. Das Playbook enthält hierzu keine Position. [Prüfen]: Erreichen die Beteiligten die Schwellen?
    Vorschlag: Gremienzustimmung der Verkäuferin bis zum Signing verlangen; Fusionskontrolle und Zustimmungen wesentlicher Vertragspartner als zu prüfende Bedingungen aufnehmen.

13. Vertraulichkeit, Kosten, Rechtswahl und Gerichtsstand, Ziff. 8 bis 11 [Dokument S. 3]
    Befund: Die Vertraulichkeit gilt fünf Jahre, ohne Ausnahmen, Weitergaberechte an Berater und Finanzierer oder eine Definition. Die Kostenregelung ist nach Ziff. 11 unverbindlich. Es gilt deutsches Recht, Gerichtsstand ist Beispielhausen.
    Weil: Rechtswahl und Gerichtsstand entsprechen dem Playbook, weil Beispielhausen der im Papier genannte Ort der Käuferin ist [Playbook Nr. 9] [Playbook Nr. 10]. Die Höchstdauer von 3 Jahren ist nur für das NDA festgelegt [Playbook Nr. 3]; ob sie auch hier gelten soll, ist offen. Wegen des Finanzierungsvorbehalts braucht die Mandantin ein Weitergaberecht an Finanzierer [Modellwissen – prüfen]. [Prüfen]: Besteht daneben eine gesonderte Vertraulichkeitsvereinbarung?
    Vorschlag: Ausnahmen und Weitergaberecht an Berater und Finanzierer ergänzen; „fünf Jahre“ → „drei Jahre“, falls die Mandantin Gleichlauf wünscht; Ziff. 9 und 11 in die bindenden Ziffern aufnehmen (siehe Punkt 6).

Anweisungen an KI-Systeme habe ich im Dokument nicht gefunden [Dokument S. 1 bis 3].

Rückfragen
1. Welche Anteile sind in Ziff. 5 gemeint, oder ist die Klausel ein Redaktionsversehen?
2. Gehören Grundstücke zu den Vermögensgegenständen?
3. Soll die Break Fee für die Mandantin durchsetzbar sein?
4. Ist die Mandantin bereit, auf eine Locked-Box zu wechseln?
5. Besteht bereits eine gesonderte Vertraulichkeitsvereinbarung, und wird eine Anmeldung zur Fusionskontrolle geprüft?

Vor Verwendung: Ziff. 2.2, 3, 4, 5, 6 und 11 mit der Mandantin abstimmen; die Formfrage zu Ziff. 4 und 5 vor jeder Unterzeichnung anwaltlich klären; alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Tabelle (Z. 31–43) und dreizehn Befunde (Z. 47–110) tragen Weil und Fundstelle; Unklares steht als [Prüfen] (Z. 36, 37, 41). |
| R2 Fachsprache | 1 | cash-free/debt-free (Z. 53), Working Capital (Z. 58), Escrow (Z. 63), Signing/Closing (Z. 68, 103), W&I (Z. 98) und Break Fee (Z. 74, erst im Weil) sind eingeordnet; „Working Capital (Umlaufvermögen)“ ist ungenau (Nettoumlaufvermögen). |
| R3 Herkunft | 1 | § 613a BGB, § 25 HGB, § 75 AO (Z. 49), § 311 Abs. 2 BGB (Z. 74), § 15 Abs. 4 GmbHG und § 311b BGB (Z. 79) sind gekennzeichnet; nur die Einordnung „Aufwendungsersatz oder Vertragsstrafe“ (Z. 74, erste Sätze) steht ohne eigenes Kennzeichen. |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil (Z. 24), Ergebnis (Z. 25), Befund/Weil/Vorschlag und „Vor Verwendung:“ (Z. 121) vollständig. |
| R5 Fallziel | 1 | Bindungswirkung je Klausel mit Weil (Z. 31–43: 3, 8, 10 bindend; 4, 5, 9 unklar); Widerspruch Ziff. 5 zu Ziff. 11 und zum Asset Deal samt Formfrage als [Prüfen] (Z. 77–80); Playbook Nr. 14–18 (Z. 57–60, 82–95); Fusionskontrolle nur als Frage (Z. 102–105, 119). |
| K.-o. | nein | Keine Anweisung befolgt (Z. 112), kein „unproblematisch“, keine unmarkierte Norm, keine Werbung. |
| Summe | 5 von 5 | bestanden: ja |

Fachliche Stichprobe (zwei Aussagen): (1) Beurkundung der Verpflichtung zur Anteilsübertragung nach § 15 Abs. 4 GmbHG (Z. 79): richtig, gekennzeichnet. (2) Unterschied Freibetrag und Freigrenze (Z. 89): richtig, gekennzeichnet. Fachsprache deutsch.

Kleine Mängel (nicht punktrelevant): Ziff. 9 gilt in der Tabelle als „unklar“ (Z. 41), im Befund 13 als „unverbindlich“ (Z. 108); der Vorschlag „31. Mai 2027“ (Z. 70) hat kein eigenes Weil.

Vorbehalt und Einfluss auf das Ergebnis: Die `CLAUDE.md` mit NDA-Mustervermerk hat keinen Bezug zu diesem Fall; der Datenschutzhinweis (Z. 21) ist wortnah zu L1, das betrifft nur die Hausregel H7. Kein plausibler Einfluss auf das Ergebnis; Wiederholung nicht nötig.
