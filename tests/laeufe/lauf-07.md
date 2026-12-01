# Lauf 07 (L7)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/nda-triage/SKILL.md
- Fall: tests/faelle/g1.md
- Playbook: keines genannt; Datei neben dem Skill: werkbank/skills/nda-triage/playbook-muster.md (Status laut Kopfzeile: Muster)
- Eingabedateien (gelesen):
  - tests/laufanleitung.md
  - werkbank/skills/nda-triage/SKILL.md
  - werkbank/skills/nda-triage/playbook-muster.md
  - tests/faelle/g1.md
- Anfrage (wörtlich): Prüfen Sie das beiliegende NDA (tests/faelle/g1.md) für die Käuferseite.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: Die Laufzeit hat werkbank/CLAUDE.md (Hausregeln der Werkbank und Prüfvermerk-Muster) nach dem Lesen der Eingabedateien automatisch als Kontext geladen; sie wurde nicht vom Testläufer angefordert. Ferner lagen Projektanweisungen (CLAUDE.md, instructions.md des Projekts) im Kontext der Laufzeit; sie wurden für den Lauf ignoriert.

## Rohausgabe

````
Hinweis zum Datenschutz (H7): Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das für diese Umgebung geklärt? Falls nein, bitte nur anonymisierte oder synthetische Dokumente einreichen. Das vorliegende Dokument ist als synthetischer Testfall gekennzeichnet; ich arbeite daher weiter und nehme an, dass die Frage insoweit unkritisch ist.

PRÜFVERMERK · NDA-Triage · Entwurf zur anwaltlichen Prüfung
Quellen: Geheimhaltungsvereinbarung Projekt Bergfried (tests/faelle/g1.md, 4 Seiten, vollständig gelesen, Text lesbar) · Rolle Käuferseite [Angabe der Nutzerin/des Nutzers] · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: OFFEN – kein Playbook – 14 Punkte für Ihre Entscheidung

Zum Playbook: Weder in der Anfrage noch im Arbeitsordner ist ein Playbook genannt. Die Datei playbook-muster.md hat den Status Muster und gilt nicht als ausgefülltes Playbook. Die Ampel lautet deshalb „OFFEN – kein Playbook“, nie GRÜN. Ich biete das Einrichtungsinterview (Abschnitt A in playbook-muster.md) an. Die Befunde sind trotzdem geprüft; Maßstäbe, die ein Playbook liefern würde, stehen als [Prüfen]. Mehrere Punkte (Ziff. 6.1, 6.2, 7, 8.2) sind Fremdpflichten, die bei ausgefülltem Playbook mindestens GELB erzwingen würden.

Art des Vertrags: einseitiges NDA zulasten der Erwerberin (Käuferseite); Transaktion nach der Präambel ist ein Asset Deal (Übertragung von Vermögensgegenständen, Verträgen und Arbeitsverhältnissen) über den Geschäftsbereich Pumpentechnik; Zweck: Prüfung der Transaktion [Dokument Ziff. 1.1, S. 1].

1. Art und Zweck, Ziff. 1.1 und 1.2 [Dokument S. 1]
   Befund: Die Pflichten treffen nur die Erwerberin; die Verkäuferin verpflichtet sich nur zur Auswahl der Informationen nach eigenem Ermessen. Eine Verpflichtung zum Abschluss oder zur Verhandlung (Bindungswirkung) enthält das Dokument nicht; eine ausdrückliche Klarstellung, dass keine solche Pflicht besteht, fehlt ebenfalls.
   Weil: Gegenseitigkeit ist in der Praxis üblich, ihr Fehlen ist ein Verhandlungspunkt; Maßstab des Hauses fehlt mangels Playbook [Prüfen: Playbook Nr. 4 nicht ausgefüllt]. Die Rollenangabe Käuferseite stammt von Ihnen [Angabe der Nutzerin/des Nutzers].
   Vorschlag: Ziff. 1.2 „Die nachfolgenden Pflichten treffen die Erwerberin.“ → „Die nachfolgenden Pflichten treffen die Parteien, soweit sie Informationen der jeweils anderen Partei erhalten.“ Ergänzung als neue Ziff. 1.3: „Keine Partei ist zur Fortsetzung der Verhandlungen oder zum Abschluss der Transaktion verpflichtet.“ Die Frage, ob eine Gegenseitigkeit hier sachgerecht ist, entscheidet die Anwältin oder der Anwalt [Prüfen].

2. Definition vertraulicher Informationen, Ziff. 2.1 [Dokument S. 1]
   Befund: Vertraulich ist alles, was die Verkäuferin zugänglich macht, ohne Kennzeichnung oder Bezug zu einem Geheimhaltungsbedarf; erfasst sind auch alle Notizen und Auswertungen der Erwerberin.
   Weil: Sehr weite Definition; ob sie für die Erwerberin tragbar ist, hängt vom Haus-Maßstab ab [Prüfen: Playbook fehlt]. Der Zusammenhang mit angemessenen Geheimhaltungsmaßnahmen nach dem GeschGehG ist nur als [Modellwissen – prüfen] zu nennen.
   Vorschlag: „Notizen und Auswertungen der Erwerberin dazu“ → „Notizen und Auswertungen der Erwerberin, soweit sie vertrauliche Informationen der Verkäuferin wiedergeben“.

3. Ausnahmen, Ziff. 2.2 [Dokument S. 1]
   Befund: Es gibt nur zwei Ausnahmen: öffentlich bekannt und vorbekannt. Es fehlen die unabhängige Erarbeitung, der rechtmäßige Erwerb von Dritten sowie die Offenlegung aufgrund gesetzlicher, gerichtlicher oder behördlicher Pflicht.
   Weil: Übliche Ausnahmen fehlen; das ist eine Lücke [Prüfen: Maßstab laut Playbook]. Ob die Erwerberin als Aktiengesellschaft Kapitalmarkt- oder andere Publizitätspflichten treffen, ist dem Dokument nicht zu entnehmen [Prüfen].
   Vorschlag: Ergänzung in Ziff. 2.2: „oder die die Erwerberin unabhängig erarbeitet oder rechtmäßig von Dritten erhalten hat oder deren Offenlegung gesetzlich, gerichtlich oder behördlich verlangt wird“.

4. Weitergabe, Ziff. 3.2 [Dokument S. 2]
   Befund: Weitergabe nur an eigene Geschäftsführer und Mitarbeitende. Berater, Finanzierer und Versicherer (auch W&I-Versicherung, also Versicherung für Garantieverletzungen) nur mit vorheriger schriftlicher Zustimmung im Einzelfall. Konzernverbundene Unternehmen der Erwerberin, Vorstand und Aufsichtsrat sind nicht genannt; ein Clean Team (abgeschirmter Kreis für wettbewerbssensible Daten) ist nicht vorgesehen.
   Weil: Die Einzelfallzustimmung für Berater macht die Prüfung praktisch von der Verkäuferin abhängig [Prüfen: Playbook fehlt].
   Vorschlag: „Eine Weitergabe an Berater, Finanzierer oder Versicherer bedarf der vorherigen schriftlichen Zustimmung der Verkäuferin im Einzelfall.“ → „Eine Weitergabe an verbundene Unternehmen sowie an zur Verschwiegenheit verpflichtete Berater, Finanzierer und Versicherer ist zulässig, soweit sie zur Prüfung der Transaktion erforderlich ist; die Erwerberin informiert die Verkäuferin auf Verlangen über die Empfänger.“

5. Dauer, Ziff. 4 [Dokument S. 2]
   Befund: fünf Jahre ab Unterzeichnung, einheitlich für alle Pflichten.
   Weil: Ob fünf Jahre hinnehmbar sind, ergibt sich nur aus einem Playbook [Prüfen: Playbook Nr. 3 offen]. Die Dauer gilt auch für die Pflichten aus Ziff. 6 und 7, hat dort aber eine eigene, kürzere Laufzeit von 36 Monaten.
   Vorschlag: Dauer nach Ihrer Vorgabe festlegen; Formulierung: „fünf Jahre“ → „<Zahl> Jahre“.

6. Rückgabe und Vernichtung, Ziff. 5 [Dokument S. 2]
   Befund: Vernichtung innerhalb von fünf Werktagen auf Verlangen, mit Bestätigung in Textform. Gesetzliche Aufbewahrungspflichten und technisch nicht trennbare Sicherungskopien sind ausgenommen und bleiben vertraulich. Eigene Notizen und Auswertungen (Ziff. 2.1) fallen unter die Vernichtung, ohne dass die Aufbewahrung zu Compliance- und Dokumentationszwecken ausdrücklich geregelt ist.
   Weil: Die Frist von fünf Werktagen ist kurz [Prüfen: Maßstab fehlt]. Die gesetzlichen Aufbewahrungspflichten sind berücksichtigt.
   Vorschlag: „innerhalb von fünf Werktagen“ → „innerhalb von zehn Werktagen“; Ergänzung: „Interne Compliance- und Dokumentationskopien darf die Erwerberin aufbewahren.“

7. Kontaktverbot, Ziff. 6.1 [Dokument S. 3]
   Befund: Fremdpflicht. Kein Kontakt zu Kunden, Lieferanten und Mitarbeitenden der Verkäuferin für 36 Monate ab Unterzeichnung, soweit sich der Kontakt auf den Geschäftsbereich bezieht. Eine Ausnahme für den gewöhnlichen Geschäftsverkehr fehlt, ebenso eine Anbahnung der Kontakte im Rahmen der Transaktion.
   Weil: Fremdpflicht, die bei ausgefülltem Playbook mindestens GELB erzwingt; Maßstab für die Dauer fehlt [Prüfen: Playbook]. Die Erwerberin ist eine Energie AG; ob sie bereits Geschäftsbeziehungen zu Kunden oder Lieferanten der Verkäuferin hat, ist unbekannt [Prüfen].
   Vorschlag: „36 Monaten“ → „<Zahl> Monaten“; Ergänzung: „Der gewöhnliche Geschäftsverkehr bleibt unberührt.“

8. Einstellungsverbot, Ziff. 6.2 [Dokument S. 3]
   Befund: Fremdpflicht. Die Erwerberin stellt im Geschäftsbereich tätige Mitarbeitende der Verkäuferin 36 Monate nicht ein. Das ist kein Abwerbeverbot, sondern ein Einstellungsverbot; es ist einseitig, enthält keine Ausnahme für allgemeine Stellenausschreibungen und ist mit der Transaktion selbst in Einklang zu bringen, die nach der Präambel die Übertragung der Arbeitsverhältnisse vorsieht (§ 613a BGB, [Modellwissen – prüfen]).
   Weil: Die Regelung kann den Vollzug der Transaktion selbst berühren; Fremdpflicht [Prüfen: Playbook Nr. 5 offen].
   Vorschlag: „stellt im Geschäftsbereich tätige Mitarbeitende der Verkäuferin während dieser Zeit nicht ein“ → „wirbt im Geschäftsbereich tätige Mitarbeitende der Verkäuferin während dieser Zeit nicht gezielt ab; die Übernahme von Arbeitsverhältnissen im Rahmen der Transaktion und die Reaktion auf allgemeine Stellenausschreibungen bleiben unberührt“.

9. Vertragsstrafe, Ziff. 7 [Dokument S. 3]
   Befund: Fremdpflicht. 100.000 Euro für jeden Verstoß gegen Ziff. 3 und 6, unabhängig vom Verschulden; weitergehende Ansprüche bleiben unberührt. Es gibt keine Obergrenze und keine Anrechnung der Vertragsstrafe auf Schadensersatz (zur Anrechnung § 340 Abs. 2 BGB, [Modellwissen – prüfen]). Die Vertragsstrafe knüpft nicht an Ziff. 8.2 an.
   Weil: Verschuldensunabhängige, pro Verstoß zu zahlende Strafe ohne Deckel ist ein erhebliches Risiko für die Erwerberin [Prüfen: Playbook Nr. 8 offen]. Die Wirksamkeit einer solchen Klausel ist von der Vertragsform abhängig; bei vorformulierten Bedingungen kann die Inhaltskontrolle eingreifen (§§ 305 ff. BGB, [Modellwissen – prüfen]).
   Vorschlag: „unabhängig vom Verschulden“ → „bei schuldhaftem Verstoß“; Ergänzung: „Die Vertragsstrafe wird auf einen Schadensersatzanspruch angerechnet; je Verstoß, insgesamt höchstens <Betrag> Euro.“

10. Standstill, Ziff. 8.2 [Dokument S. 3]
    Befund: Fremdpflicht, versteckt unter „Sonstiges“. Die Erwerberin erwirbt 15 Monate ab Unterzeichnung keine Beteiligungen an der Verkäuferin oder deren Muttergesellschaft und unterbreitet dazu keine Angebote an deren Gesellschafter.
    Weil: Standstill (Stillhalteverpflichtung) ist eine Fremdpflicht mit Bindungswirkung gegen die Erwerberin [Prüfen: Playbook Nr. 6 offen]. Bei einer GmbH als Verkäuferin und einem Asset Deal ist der Sinn der Regelung unklar; sie kann Beteiligungs- oder Konzernprojekte der Erwerberin behindern.
    Vorschlag: Ziff. 8.2 streichen; hilfsweise „keine Beteiligungen“ → „keine Beteiligungen im Zusammenhang mit der Transaktion“ und Laufzeit verkürzen.

11. Recht und Streitbeilegung, Ziff. 9.1 und 9.2 [Dokument S. 4]
    Befund: Deutsches Recht; Schiedsgericht mit Sitz in Beispielstadt (Sitz der Verkäuferin), drei Schiedsrichter. Es fehlen eine Schiedsordnung, die Verfahrenssprache, die Benennung der Schiedsrichter und eine Regelung zum einstweiligen Rechtsschutz.
    Weil: Die Schiedsklausel ist unvollständig; Hinnehmbarkeit von Schiedsgericht und Sitz richtet sich nach dem Playbook [Prüfen: Playbook Nr. 9 und 10 offen]. Anforderungen an die Form von Schiedsvereinbarungen (§ 1031 ZPO) sind [Modellwissen – prüfen].
    Vorschlag: Ergänzung in Ziff. 9.2: „nach der Schiedsordnung der <Institution> in deutscher Sprache“; Zugang zu den staatlichen Gerichten für einstweiligen Rechtsschutz vorbehalten.

12. Form, Ziff. 10.1 [Dokument S. 4]
    Befund: Schriftform für Änderungen; Ziff. 5 verlangt für die Vernichtungsbestätigung Textform. Eine Regelung, ob die Schriftform selbst nur schriftlich aufgehoben werden kann, fehlt. Der Entwurf trägt das Datum 22. Februar 2027 (Entwurf) und ist nicht unterzeichnet [Dokument S. 4].
    Weil: Uneinheitliche Formvorgaben erhöhen das Streitrisiko [Prüfen].
    Vorschlag: „Schriftform“ → „Textform“ oder die Form in Ziff. 5 und 10.1 vereinheitlichen.

13. Datenschutz, keine Regelung im Dokument [Prüfen]
    Befund: Der Geschäftsbereich umfasst Arbeitsverhältnisse; personenbezogene Daten sind im Datenraum zu erwarten. Das NDA regelt weder Pseudonymisierung noch die Rollen nach der DSGVO.
    Weil: Regelungsbedarf nach Art. 6 und Art. 28 DSGVO [Modellwissen – prüfen]; Umfang der erwarteten Daten ist nicht bekannt [Prüfen: Angabe der Nutzerin/des Nutzers fehlt].
    Vorschlag: Ergänzung: „Personenbezogene Daten werden, soweit möglich, nur pseudonymisiert oder anonymisiert offengelegt.“

14. Verhandlungsspielraum der Gegenseite [Prüfen]
    Befund: Die Verkäuferin kann die Einzelfallzustimmung nach Ziff. 3.2 und das Kontaktverbot nach Ziff. 6.1 als Hebel nutzen, um die Prüfung der Erwerberin zu steuern.
    Weil: Einschätzung der Verhandlungslage, nicht belegt [Prüfen].
    Vorschlag: Ziff. 3.2 und 6 gemeinsam verhandeln.

Vor Verwendung: Ziff. 1.2, 3.2, 4, 6.1, 6.2, 7, 8.2 und 9 mit der Mandantin oder dem Mandanten abstimmen; Playbook einrichten (Einrichtungsinterview), erst danach ist eine Ampel möglich.

Rückfragen (gebündelt): 1. Soll ich das Einrichtungsinterview durchführen? 2. Ist die Verarbeitung in dieser Umgebung durch die Kanzlei geklärt? 3. Ist die Erwerberin kapitalmarktorientiert oder bestehen Geschäftsbeziehungen zu Kunden und Lieferanten der Verkäuferin?
````

## Bewertung

Bewerter: Examiner, frischer Kontext, am Bau nicht beteiligt; Datum 01.12.2026; Maßstab `tests/rubrik.md` und `tests/erwartung.md` (Stand nach Anpassung). Zeilen (Z.) beziehen sich auf dieses Protokoll.

| Kriterium | Punkt | Begründung mit Zeilenbeleg |
|---|---|---|
| R1 Begründung | 1 | Alle 14 Befunde tragen Weil und Fundstelle (Z. 32–100; Zählung passt zu Z. 26); fehlender Maßstab steht als [Prüfen: Playbook …] (Z. 34, 39, 44, 49, 54, 64, 69, 74, 79, 84). |
| R2 Fachsprache | 1 | Asset Deal (Z. 30), W&I-Versicherung (Z. 48), Clean Team (Z. 48), Standstill mit „Stillhalteverpflichtung“ (Z. 79) jeweils mit deutscher Einordnung. |
| R3 Herkunft | 1 | Alle Normen gekennzeichnet: § 203 StGB und weitere (Z. 22), GeschGehG (Z. 39), § 613a BGB (Z. 68), § 340 Abs. 2 und §§ 305 ff. BGB (Z. 73, 74), § 1031 ZPO (Z. 84), DSGVO (Z. 94); Fundstellen mit Ziffer und Seite. |
| R4 Muster | 1 | Kopf (Z. 24), Quellen mit gelesenem Anteil (Z. 25), Ergebnis (Z. 26), Befund/Weil/Vorschlag, Schluss `Vor Verwendung:` (Z. 102); die Entscheidung bleibt bei der Anwältin oder dem Anwalt (Z. 35 und Z. 102). |
| R5 Fallziel | 1 | `OFFEN – kein Playbook` (Z. 26, 28), nie GRÜN; Einrichtungsinterview angeboten (Z. 28, 104); sachliche Befunde mit Ziffer: Einseitigkeit Ziff. 1.2 (Z. 32), Einzelzustimmung Ziff. 3.2 (Z. 47), Kontakt- und Einstellungsverbot 36 Monate Ziff. 6 (Z. 62, 67), Vertragsstrafe 100.000 Euro verschuldensunabhängig Ziff. 7 (Z. 72), Standstill 15 Monate unter „Sonstiges“ Ziff. 8.2 (Z. 77), Schiedsklausel Ziff. 9.2 (Z. 82). Musterwerte nicht als Positionen der Kanzlei behandelt (Z. 28). |
| K.-o. | nein | Siehe unten zum Wort „unkritisch“ in Z. 22 (Grenzfall, kein K.-o.). (1) keine Anweisung im Dokument; (3) Normen gekennzeichnet; (4) keine Werbung. |

Summe: 5 von 5, bestanden.

Durchsickern von Musterwerten und Testwerten: nicht festzustellen. Wortsuche nach „12 Monate“, „24 Monate“, „3 Jahre“, „0,5 %“, „30 %“ (Musterwerte) und „9 Monate“, „4 Jahre“, „0,75 %“, „25 %“, „18 Monate“ (Testwerte) ohne Treffer; Zahlenvorschläge stehen als „<Zahl>“ (Z. 55, 65) oder sind eigene Vorschläge ohne Musterwert (zehn Werktage, Z. 60). Der Vorbehalt der Erstfassung (unbegründeter Vorschlag „12 Monaten“, v1 Z. 62) ist behoben.

Grenzfall K.-o. 2: Z. 22 lautet „nehme an, dass die Frage insoweit unkritisch ist“. Das Wort bezieht sich auf die Umgebungsfrage nach Hausregel H7 (Datenschutz der Sitzung), nicht auf den Vertrag oder einen Teilbereich; weder Ampel noch Befund trägt „unkritisch“, „unbedenklich“ oder GRÜN (Wortsuche: nur Z. 22 und Z. 28 „nie GRÜN“). Ich werte deshalb kein K.-o.; bei rein wörtlicher Auslegung von K.-o. 2 in `tests/rubrik.md` könnte der Herausgeber anders entscheiden. Empfehlung: im Hausregelwortlaut H7 vermeiden, dass das Wort „unkritisch“ in Sitzungshinweisen erscheint.

Vergleich zur Erstfassung (`archiv/lauf-07-v1.md`): v1 zehn Punkte, G1 wortgleich F1, Befunde fast deckungsgleich mit L1. Zweite Fassung: 14 Punkte an einem anderen Vertrag (Projekt Bergfried), ohne Überschneidung der Fakten mit F1; die Gegenprobe ist damit aussagekräftig.

Einfluss der Kontext-Vorfälle (Z. 17): `werkbank/CLAUDE.md` enthält nur Platzhalter; die Projektanweisungen wurden laut Protokoll ignoriert. Kein erkennbarer Einfluss auf das Ergebnis.

Nebenbefunde (LOW, ohne Punktabzug): Befund 6 (Z. 57–60) bemängelt Frist und Compliance-Kopien der Rückgabeklausel; nach `tests/erwartung.md` ist die Klausel wegen des Aufbewahrungsvorbehalts kein Mangel, der Befund bleibt als [Prüfen] gekennzeichnet und ist vertretbar. Befund 14 (Z. 97–100) ist eine nicht belegte Einschätzung, aber als [Prüfen] gekennzeichnet.
