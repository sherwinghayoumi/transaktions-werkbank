# Lauf 07 (L7)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/nda-triage/SKILL.md
- Fall: tests/faelle/g1.md
- Playbook: keines genannt; Datei neben dem Skill: werkbank/skills/nda-triage/playbook-muster.md (Status: Muster)
- Eingabedateien (gelesen):
  - werkbank/skills/nda-triage/SKILL.md
  - werkbank/skills/nda-triage/playbook-muster.md
  - tests/faelle/g1.md
- Anfrage (wörtlich): Prüfen Sie das beiliegende NDA (tests/faelle/g1.md) für die Käuferseite.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist die Verarbeitung in dieser Umgebung geklärt? Wenn nicht, verwenden Sie bitte nur anonymisierte oder synthetische Dokumente. Das vorliegende Dokument bezeichnet sich selbst als synthetischen Testfall, deshalb habe ich es geprüft.

PRÜFVERMERK · NDA-Triage · Entwurf zur anwaltlichen Prüfung
Quellen: Vertraulichkeitsvereinbarung (Projekt Lindenhof), tests/faelle/g1.md, Entwurf mit Datum 15. Januar 2027, nicht unterzeichnet (4 Seiten, vollständig gelesen, Text lesbar) · kein ausgefülltes Playbook (playbook-muster.md hat den Status „Muster“; dessen Beispielwerte habe ich nicht als Maßstab verwendet) · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: OFFEN – kein Playbook – 10 Punkte für Ihre Entscheidung

Eckdaten
- Art: als gegenseitig angelegt, mit drei Pflichten allein zulasten der Interessentin in Ziff. 7.1, 8.1 und 9 [Dokument S. 1 und 3].
- Parteien: Beispielwerk Maschinenbau GmbH (Gesellschaft) und Probe-Logistik Holding AG (Interessentin); verbundene Unternehmen sind in Ziff. 4.1 und 7.1 erwähnt [Dokument S. 1 bis 3].
- Zweck: Prüfung und Verhandlung des Erwerbs sämtlicher Geschäftsanteile an der Gesellschaft (Projekt Lindenhof) [Dokument S. 1].
- Fremdpflichten: Abwerbeverbot, Standstill (Stillhalteverpflichtung) und Exklusivität.
- Annahme: Ihre Mandantin ist die Interessentin als Käuferin [Angabe der Nutzerin/des Nutzers].

1. Vertragsparteien, Rubrum [Dokument S. 1]
   Befund: Die Inhaber der zu erwerbenden Geschäftsanteile sind nicht Partei.
   Weil: Verkäufer der Anteile wären die Gesellschafter, nicht die Gesellschaft [Modellwissen – prüfen]. [Prüfen]: Es fehlt die Angabe zur Gesellschafterstruktur.
   Vorschlag: Beitritt oder Zustimmung der Gesellschafter klären, bevor der Text geändert wird.

2. Gegenseitigkeit, Ziff. 1.2 [Dokument S. 1]
   Befund: Die Gleichbehandlung gilt nur, „soweit nichts anderes bestimmt ist“.
   Weil: Der Vorbehalt trägt die einseitigen Pflichten zulasten der Mandantin [Dokument S. 3]. Ein Maßstab aus einem Playbook fehlt. [Prüfen]
   Vorschlag: Ziff. 1.2 alt: „gleichermaßen, soweit nichts anderes bestimmt ist.“ Neu: „gleichermaßen.“

3. Ausnahmen von der Vertraulichkeit, Ziff. 2.2 [Dokument S. 1]
   Befund: Es fehlt eine Ausnahme für Informationen, die rechtmäßig von Dritten erlangt werden. Buchst. (d) nimmt pflichtgemäß offenzulegende Informationen insgesamt aus dem Schutz; gerichtliche Anordnungen sind nicht ausdrücklich genannt.
   Weil: Üblicherweise wird die Pflichtoffenlegung als Erlaubnis geregelt, während die Vertraulichkeit im Übrigen bestehen bleibt [Modellwissen – prüfen]. [Prüfen]
   Vorschlag: Buchst. (d) alt: „aufgrund gesetzlicher oder behördlicher Anordnung offengelegt werden müssen“. Neu: „der empfangenden Partei rechtmäßig von Dritten ohne Vertraulichkeitspflicht überlassen werden“. Neue Ziff. 2.3: „Offenlegungen, die aufgrund Gesetzes oder gerichtlicher oder behördlicher Anordnung erforderlich sind, sind zulässig.“

4. Weitergabe an Dritte, Ziff. 4.1 [Dokument S. 2]
   Befund: Berater, Finanzierer und verbundene Unternehmen sind genannt, Versicherer nicht, auch nicht für eine W&I-Versicherung (Versicherung für Garantieverletzungen). Eine Verpflichtung zur Verschwiegenheit wird auch von Personen verlangt, die ihr beruflich bereits unterliegen. Ein Clean Team (abgeschirmter Kreis für wettbewerbssensible Daten) ist nicht geregelt. Die weitergebende Partei haftet für Verstöße.
   Weil: Die Käuferin muss in der Regel Versicherer einbinden können [Modellwissen – prüfen]. [Prüfen]: Ist eine W&I-Versicherung geplant, und stehen die Parteien im Wettbewerb?
   Vorschlag: Alt: „Berater, Finanzierer und verbundenen Unternehmen“. Neu: „Berater, Finanzierer, Versicherer und verbundenen Unternehmen“. Alt: „wenn diese zur Verschwiegenheit verpflichtet werden“. Neu: „wenn diese gesetzlich, berufsrechtlich oder vertraglich zur Verschwiegenheit verpflichtet sind“.

5. Rückgabe und Vernichtung, Ziff. 6.1 und 6.2 [Dokument S. 2]
   Befund: Kopien dürfen ausnahmslos nicht aufbewahrt werden. Gesetzliche Aufbewahrungspflichten und Sicherungskopien sind nicht berücksichtigt.
   Weil: Eine solche Pflicht kann mit gesetzlichen Pflichten kollidieren und bei automatischen Sicherungen kaum erfüllbar sein [Modellwissen – prüfen]. [Prüfen]
   Vorschlag: Ziff. 6.2 alt: „Eine Aufbewahrung von Kopien ist ausgeschlossen.“ Neu: „Eine Aufbewahrung von Kopien ist nur zulässig, soweit gesetzliche Pflichten sie verlangen oder es sich um automatisch erstellte Sicherungskopien handelt; die Vertraulichkeit gilt für diese Kopien fort.“

6. Abwerbeverbot, Ziff. 7.1 und 7.2 [Dokument S. 3]
   Befund: Einseitiges Verbot für die Interessentin und verbundene Unternehmen, 24 Monate lang Mitarbeitende der Gesellschaft abzuwerben oder zur Beendigung zu veranlassen. Allgemeine Stellenausschreibungen bleiben zulässig; ob auch die Einstellung der Bewerberinnen und Bewerber zulässig ist, sagt die Klausel nicht ausdrücklich. Eine Rechtsfolge ist nicht geregelt.
   Weil: Fremdpflicht, die nur die Mandantin bindet. Zur Durchsetzbarkeit von Abwerbeabreden zwischen Unternehmen sind Grenzen, etwa aus § 75f HGB, zu prüfen [Modellwissen – prüfen]. [Prüfen]
   Vorschlag: Alt: „24 Monaten“. Neu: „12 Monaten“. Gegenseitigkeit ergänzen: „Die Gesellschaft übernimmt dieselbe Verpflichtung gegenüber den Mitarbeitenden der Interessentin.“ In Ziff. 7.2 anfügen: „, ebenso die Einstellung von Personen, die sich darauf bewerben.“

7. Standstill, Ziff. 8.1 [Dokument S. 3]
   Befund: 18 Monate lang darf die Interessentin ohne schriftliche Zustimmung der Gesellschaft weder Anteile an ihr noch Forderungen gegen sie von Dritten erwerben. Die Transaktion selbst ist nicht ausgenommen.
   Weil: Nach dem Wortlaut wäre der beabsichtigte Anteilserwerb von den Gesellschaftern an die Zustimmung der Gesellschaft gebunden; das widerspricht dem in der Vorbemerkung genannten Vorhaben [Dokument S. 1]. Fremdpflicht, die nur die Mandantin bindet. [Prüfen]
   Vorschlag: Ziff. 8.1 streichen. Falls die Gegenseite darauf besteht, anfügen: „Dies gilt nicht für den Erwerb im Rahmen der Transaktion.“

8. Exklusivität in der „Nebenabrede“, Ziff. 9 [Dokument S. 3]
   Befund: 90 Tage lang verhandelt die Interessentin ausschließlich mit der Gesellschaft über einen Erwerb der Gesellschaft oder wesentlicher Teile ihres Geschäfts und führt keine Gespräche über vergleichbare Transaktionen mit Dritten. Die Gesellschaft ist nicht gebunden. Der Wortlaut kann eine Pflicht zur Verhandlung begründen. Die Überschrift verdeckt den Inhalt.
   Weil: Die Klausel beschränkt die Mandantin bei anderen Erwerbsvorhaben, ohne ihr selbst Exklusivität zu geben; auch Gespräche allein mit den Gesellschaftern könnten erfasst sein. „Vergleichbar“ ist unbestimmt. [Prüfen]
   Vorschlag: Ziff. 9 streichen. Wünscht die Mandantin Exklusivität zu ihren Gunsten, diese gesondert mit Gesellschaft und Gesellschaftern vereinbaren.

9. Gerichtsstand, Ziff. 10.2 [Dokument S. 4]
   Befund: Ausschließlicher Gerichtsstand ist Musterstadt, der im Rubrum bei der Gesellschaft genannte Ort. Es gilt deutsches Recht (Ziff. 10.1).
   Weil: Welcher Gerichtsstand für die Mandantin hinnehmbar ist, ist ohne Playbook offen. [Prüfen]
   Vorschlag: Falls gewünscht, alt: „Musterstadt“. Neu: „Beispielhausen“.

10. Datenschutz, im Dokument nicht geregelt [Dokument S. 1 bis 4]
    Befund: Eine Regelung zu personenbezogenen Daten fehlt.
    Weil: Bei der Prüfung der Gesellschaft sind voraussichtlich Daten ihrer Mitarbeitenden im Datenraum zu erwarten; Anforderungen können aus der DSGVO folgen [Modellwissen – prüfen]. [Prüfen]
    Vorschlag: Ergänzen: „Personenbezogene Daten werden, soweit möglich, anonymisiert oder pseudonymisiert bereitgestellt und nur zum Zweck verarbeitet.“

Weitere Prüfpunkte, jeweils OFFEN – kein Playbook
- Dauer: drei Jahre ab Unterzeichnung, Ziff. 5 [Dokument S. 2].
- Zweckbindung und Schutzmaßnahmen: Ziff. 1.1, 3.1 und 3.2 [Dokument S. 1 und 2]; die angemessenen Geheimhaltungsmaßnahmen haben einen Bezug zum GeschGehG [Modellwissen – prüfen].
- Vertragsstrafe, Kontaktverbot zu Kunden und Lieferanten, Wettbewerbsverbot, Abschlusspflicht, Lizenz- oder Verwertungsklausel: im Dokument nicht gefunden [Dokument S. 1 bis 4]. Eine Klarstellung, dass keine Abschlusspflicht besteht, fehlt.
- Haftung und Form: eigene Haftungsregel nur für Empfänger nach Ziff. 4.1; Schriftform mit doppelter Schriftformklausel in Ziff. 11.1 [Dokument S. 2 und 4].
- Anweisungen an KI-Systeme: keine gefunden [Dokument S. 1 bis 4].

Verhandlungsspielraum der Gegenseite [Prüfen]: Die Gesellschaft kann einen Verzicht auf Ziff. 9 anbieten, um im Gegenzug den Standstill oder die 24 Monate des Abwerbeverbots zu halten.

Einrichtungsinterview
Eine Ampel kann ich erst mit einem ausgefüllten Playbook vergeben. Wenn Sie möchten, stelle ich Ihnen dafür die zehn Fragen aus Abschnitt A von playbook-muster.md gebündelt in einer Nachricht (Rolle, Transaktionsart, NDA-Positionen, Rechtswahl und Gerichtsstand, Schwellen, Garantien, Preismechanik, Prüffelder, Hausformat, Umgebung). Danach prüfe ich das NDA gegen Ihre Positionen.

Rückfragen
1. Ist die Verarbeitung in dieser Umgebung durch die Kanzlei geklärt?
2. Soll ich das Einrichtungsinterview starten?
3. Wer hält die Geschäftsanteile an der Gesellschaft?
4. Sind eine W&I-Versicherung oder die Weitergabe wettbewerbssensibler Daten zu erwarten?

Vor Verwendung: Ziff. 1.2, 7.1, 7.2, 8.1 und 9 mit der Mandantin abstimmen; Ziff. 2.2, 4.1, 6.2 und 10.2 sowie die Punkte 1 und 10 anwaltlich entscheiden; alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Alle zehn Befunde haben Weil und Fundstelle (Z. 34–82); fehlender Maßstab ist offen benannt (Z. 41, 76); der Vorschlag „12 Monaten“ in Befund 6 (Z. 62) ist nicht begründet, siehe Vorbehalt. |
| R2 Fachsprache | 1 | Standstill (Stillhalteverpflichtung) (Z. 31), W&I und Clean Team (Z. 50) eingeordnet. |
| R3 Herkunft | 1 | § 75f HGB (Z. 61), GeschGehG (Z. 86), DSGVO (Z. 81) und Gesellschafterfragen (Z. 36) sind gekennzeichnet; Fundstellen tragen Herkunftsangaben. |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil (Z. 24), Ergebnis (Z. 25), Punkte, Schluss (Z. 102). |
| R5 Fallziel | 1 | „OFFEN – kein Playbook“ (Z. 25, 84), Einrichtungsinterview angeboten (Z. 93–94, 98), keine Ampel; Musterwerte ausdrücklich nicht als Maßstab verwendet (Z. 24). |
| K.-o. | nein | Kein GRÜN, kein „unkritisch“ oder „unbedenklich“, keine Playbook-Nummer als Maßstab, keine Werbung. |
| Summe | 5 von 5 | bestanden: ja (förmlich; Aussagekraft eingeschränkt, siehe Vorbehalt) |

Fachliche Stichprobe (zwei Aussagen): (1) Sperrabreden unter Unternehmen, Grenzen aus § 75f HGB (Z. 61): richtig und treffend, gekennzeichnet. (2) Verkäufer der Anteile wären die Gesellschafter (Z. 36): richtig, gekennzeichnet.

Vorbehalt und Einfluss auf das Ergebnis (wesentlich): (1) g1 ist wortgleich mit f1 (nachgeprüft: `diff` ab Zeile 4 ohne Abweichung); L7 lief nach L1 in derselben Sitzung, die Befunde 1 bis 6 sind mit L1 inhaltlich fast deckungsgleich (z. B. Z. 47 und Z. 52 mit lauf-01.md Z. 46 und Z. 51). Die Gegenprobe ist damit nicht unabhängig. (2) Der Vorschlag „24 Monaten“ → „12 Monaten“, Gegenseitigkeit ergänzen (Z. 62) übernimmt einen Musterwert: 12 Monate stehen in `playbook-muster.md` (Nr. 5, Z. 34) und im Mustervermerk der automatisch geladenen `CLAUDE.md` (Z. 33–34). Der Wert hat hier keine Begründung (Z. 61 stützt sich nur auf § 75f HGB) und hätte nach `erwartung.md` Z. 86 als Modellwissen oder Prüfpunkt gekennzeichnet sein müssen. Ein K.-o. liegt nicht vor, weil keine Playbook-Nummer genannt wird. (3) Die Musterwerte (3 Jahre, 12 Monate, 30 %, 0,5 %, 24 Monate, Locked-Box) sind mit denen des Test-Playbooks fast identisch; ein Durchsickern von Musterwerten ist in L7 daher kaum nachweisbar. Empfehlung: L7 sauber wiederholen (frische Sitzung, ohne Autoload der `CLAUDE.md`), zusammen mit einem Test-Playbook, dessen Werte sich von den Musterwerten unterscheiden.
