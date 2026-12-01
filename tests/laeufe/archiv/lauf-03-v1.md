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

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das für diese Sitzung geklärt? Das Playbook bejaht dies für eine Testumgebung mit ausschließlich synthetischen Dokumenten [Playbook Nr. 22]; davon gehe ich aus.

PRÜFVERMERK · DD-Anforderungsliste · Entwurf zur anwaltlichen Prüfung
Quellen: Angaben zur Transaktion Projekt Nordlicht, tests/faelle/f3.md (1 Seite, vollständig gelesen) · Playbook tests/faelle/playbook-test.md (vollständig gelesen, Status ausgefüllt) · gekennzeichnete Annahmen · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: 47 Positionen in 11 Prüffeldern

Annahmen und Rückfragen

Eckdaten: Mandantin ist die Probe-Logistik Holding AG auf Käuferseite. Zielgesellschaft ist die Probe-Software Nord GmbH, Musterstadt. Es handelt sich um einen Asset Deal über den gesamten Geschäftsbetrieb und die Rechte an der Software; Signing (Unterzeichnung) ist für das zweite Quartal 2027 vorgesehen [Angabe der Nutzerin/des Nutzers] [Playbook Nr. 1] [Playbook Nr. 2].

Annahmen
A.1 Verkäuferin der Vermögensgegenstände ist die Probe-Software Nord GmbH selbst; der „Verkäufer“, bei dem die Gesellschaft bleibt, ist ihr Gesellschafter [Annahme].
A.2 Die Mietverhältnisse an beiden Standorten sollen übergehen [Annahme].
A.3 Der Rückblickzeitraum beträgt drei Jahre [Annahme].
A.4 Unterlagen zu Mitarbeitenden werden vor dem Signing anonymisiert oder pseudonymisiert bereitgestellt [Annahme].

Rückfragen
R.1 Wer wird Vertragspartei auf Verkäuferseite: die Gesellschaft, ihr Gesellschafter oder beide?
R.2 Soll neben dem Mietvertrag für Musterstadt auch das Mietverhältnis in Beispielhausen übergehen?
R.3 Gibt es Verbindlichkeiten, Forderungen oder Verträge, die ausdrücklich nicht übergehen sollen?
R.4 Hat die Mandantin ausländische Anteilseigner, und liegen Umsatzzahlen beider Seiten vor?
R.5 Gilt für die Anforderung der Verträge die Schwelle von 200.000 Euro Jahresvolumen [Playbook Nr. 11], oder sollen alle Kundenverträge vorgelegt werden?

1 Gesellschaftsrecht (zugeschnitten auf den Asset Deal)

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 1.1 | Aktueller Handelsregisterauszug | Bestand und Vertretung der beim Amtsgericht Musterstadt eingetragenen, 2014 gegründeten Gesellschaft sind zu prüfen. | zuerst | [Angabe der Nutzerin/des Nutzers] |
| 1.2 | Satzung in aktueller Fassung und Geschäftsordnung der Geschäftsführung | Die Veräußerung des gesamten Geschäftsbetriebs kann Zustimmungsvorbehalten unterliegen. | danach | [Modellwissen – prüfen] |
| 1.3 | Vorhandene Gesellschafterbeschlüsse oder Entwurf des Zustimmungsbeschlusses zur Veräußerung, einschließlich Zustimmungen eines Beirats | Übertragen werden soll der gesamte Geschäftsbetrieb; dafür dürfte ein Beschluss der Gesellschafter nötig sein. | danach | [Modellwissen – prüfen] |

2 Verträge

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 2.1 | Verzeichnis aller Kundenverträge über Lizenz und Software as a Service (Software als Dienst) mit Jahresvolumen, Laufzeit, Kündigungsfrist und Übertragbarkeit | Die Kundenverträge gehören zum Erwerbsgegenstand und sind Schwerpunkt der Käuferin. | zuerst | [Angabe der Nutzerin/des Nutzers] [Playbook Nr. 20] |
| 2.2 | Vollständige Verträge mit den drei größten Kunden samt Nachträgen, Leistungsvereinbarungen, Beschwerden und Kündigungen | Auf diese Kunden entfallen etwa 60 % des Umsatzes. | zuerst | [Angabe der Nutzerin/des Nutzers] |
| 2.3 | Alle weiteren Kundenverträge ab 200.000 Euro Jahresvolumen | Diese Verträge überschreiten die festgelegte Schwelle. | zuerst | [Playbook Nr. 11] |
| 2.4 | Aufstellung aller Abtretungsverbote, Zustimmungsvorbehalte und Kontrollwechselklauseln | Beim Asset Deal gehen Verträge einzeln über und bedürfen in der Regel der Zustimmung des Vertragspartners. | zuerst | [Modellwissen – prüfen] |
| 2.5 | Verwendete Musterverträge und Allgemeine Geschäftsbedingungen mit Abweichungsliste | Die Software wird an mittelständische Handelsunternehmen als Lizenz und Dienst vertrieben. | danach | [Angabe der Nutzerin/des Nutzers] |
| 2.6 | Hosting-, Cloud-, Rechenzentrums-, Wartungs- und sonstige wesentliche Lieferantenverträge | Der Betrieb der Software als Dienst hängt von diesen Leistungen ab, und die Verträge müssen übergehen. | zuerst | [Modellwissen – prüfen] |
| 2.7 | Vertriebs-, Kooperations- und Wiederverkäuferverträge sowie Wettbewerbs- und Exklusivbindungen | Bindungen können die Nutzung der Software bei der Käuferin beschränken. | zuerst | [Playbook Nr. 20] [Modellwissen – prüfen] |
| 2.8 | Kredit-, Sicherheiten- und Leasingverträge, die Software, Forderungen oder Ausstattung betreffen | Beim Einzelerwerb ist die Lastenfreiheit der übertragenen Gegenstände zu klären. | danach | [Modellwissen – prüfen] |

3 Arbeitsrecht und Altersversorgung

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 3.1 | Anonymisierte Mitarbeiterliste mit Standort, Funktion, Eintritt, Vergütung, Befristung und besonderem Kündigungsschutz | Betroffen sind 140 Mitarbeitende, davon 110 in Musterstadt und 30 in Beispielhausen. | zuerst | [Angabe der Nutzerin/des Nutzers] |
| 3.2 | Muster der Arbeitsverträge und abweichende Verträge, insbesondere der Entwicklung, mit Klauseln zu Rechten und Geheimhaltung | Die Arbeitsverhältnisse gehören zum Erwerbsgegenstand; die Rechte an der Software sind Schwerpunkt. | zuerst | [Angabe der Nutzerin/des Nutzers] [Playbook Nr. 20] |
| 3.3 | Anstellungsverträge der Geschäftsführung | Ob und wie die Geschäftsführung zur Käuferin wechselt, ist gesondert zu regeln, weil Organdienstverträge nicht nach § 613a BGB übergehen dürften. | danach | [Modellwissen – prüfen] |
| 3.4 | Angaben und Unterlagen zum Betriebsübergang, Zuordnung der Mitarbeitenden und Entwurf des Unterrichtungsschreibens | Beim Asset Deal über den gesamten Betrieb kommt ein Betriebsübergang nach § 613a BGB in Betracht, einschließlich Widerspruchsrechten. | zuerst | [Modellwissen – prüfen] |
| 3.5 | Sämtliche Betriebsvereinbarungen, Angaben zur Struktur des Betriebsrats an beiden Standorten, laufende Verhandlungen und Einigungsstellen | Es besteht ein Betriebsrat. | zuerst | [Angabe der Nutzerin/des Nutzers] |
| 3.6 | Schriftliche Bestätigung zur Tarifbindung und Liste der Bezugnahmeklauseln auf Tarifverträge | Die fehlende Tarifbindung beruht nur auf der Angabe der Verkäuferseite. | danach | [Angabe der Nutzerin/des Nutzers] |
| 3.7 | Versorgungsordnungen, Einzelzusagen, Durchführungswege und Gutachten zur betrieblichen Altersversorgung | Zusagen können mit den Arbeitsverhältnissen auf die Käuferin übergehen. | danach | [Modellwissen – prüfen] |
| 3.8 | Liste und Verträge freier Mitarbeitender und überlassener Arbeitskräfte | In der Softwareentwicklung sind Fragen der Scheinselbstständigkeit und der Rechteeinräumung zu klären. | zuerst | [Modellwissen – prüfen] |
| 3.9 | Liste der Schlüsselpersonen, Bonus- und Beteiligungsprogramme, Wettbewerbsverbote, Halteprämien und vorliegende Kündigungen | Die Mitarbeitenden sind Schwerpunkt der Käuferin. | zuerst | [Angabe der Nutzerin/des Nutzers] |

4 Immobilien (Umwelt ausgeschlossen)

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 4.1 | Mietvertrag Musterstadt mit Nachträgen, Laufzeit, Sicherheiten und Zustimmungsregelungen | Der Mietvertrag gehört zum Erwerbsgegenstand; der Hauptsitz mit 110 Mitarbeitenden ist angemietet, die Übertragung dürfte die Zustimmung der Vermieterseite erfordern. | zuerst | [Angabe der Nutzerin/des Nutzers] [Modellwissen – prüfen] |
| 4.2 | Mietvertrag Beispielhausen mit Nachträgen und Zustimmungsregelungen | Auch der zweite Standort mit 30 Mitarbeitenden ist angemietet. | zuerst | [Angabe der Nutzerin/des Nutzers] [Annahme] |

5 Gewerblicher Rechtsschutz, IT und Open-Source-Lizenzen

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 5.1 | Übersicht der Module, Versionen, Quellcodeablagen, Dokumentation und Zugriffsrechte der Lagerverwaltungssoftware | Die Software ist der zentrale Erwerbsgegenstand. | zuerst | [Angabe der Nutzerin/des Nutzers] |
| 5.2 | Nachweise der Rechtekette für alle Entwicklungsbeiträge von Gründern, Mitarbeitenden, Freien und Dienstleistern | Beim Asset Deal kann nur übertragen werden, worüber die Gesellschaft verfügt; für Mitarbeitende ist § 69b UrhG zu beachten, für Dritte bedarf es vertraglicher Rechteeinräumung. | zuerst | [Modellwissen – prüfen] |
| 5.3 | Vollständige Liste der Open-Source-Komponenten (Software-Stückliste) mit Version, Lizenz, Einbindung und Auslieferungsart | Solche Komponenten sind enthalten, eine vollständige Liste fehlt noch. | zuerst | [Angabe der Nutzerin/des Nutzers] [Playbook Nr. 20] |
| 5.4 | Open-Source-Richtlinie, Prüfberichte und bekannte Verstöße, insbesondere zu Lizenzen mit Weitergabepflicht (Copyleft) | Die Software wird als Lizenz und als Dienst vertrieben; Pflichten aus den Lizenzen können davon abhängen. | zuerst | [Modellwissen – prüfen] |
| 5.5 | Verträge über eingebundene oder genutzte Drittsoftware mit Regelungen zur Übertragbarkeit | Nutzungsrechte gehen beim Einzelerwerb nicht ohne Weiteres über. | zuerst | [Modellwissen – prüfen] |
| 5.6 | Verzeichnis der Marken, Domains, Patente und Gebrauchsmuster mit Inhaberschaft | Diese Rechte müssen einzeln übertragen werden. | danach | [Modellwissen – prüfen] |
| 5.7 | Vereinbarungen zur Quellcodehinterlegung und Herausgabeansprüche von Kunden | Hinterlegungsabreden mit Kunden können die Rechte an der Software belasten. | danach | [Modellwissen – prüfen] |
| 5.8 | IT-Sicherheitskonzept, Zertifikate, Notfallplan, Penetrationstests und Liste der Sicherheitsvorfälle | Die Software wird als Dienst für Kunden betrieben. | danach | [Angabe der Nutzerin/des Nutzers] |
| 5.9 | Meldungen und Inanspruchnahmen von Arbeitnehmererfindungen mit Vergütungsregelungen | Bei einer Softwareentwicklung mit eigenem Personal sind offene Ansprüche zu klären. | danach | [Modellwissen – prüfen] |

6 Datenschutz

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 6.1 | Verzeichnis der Verarbeitungstätigkeiten, auch als Auftragsverarbeiterin | Verarbeitet werden Daten von Lagerpersonal und Lieferanten im Auftrag der Kunden. | danach | [Angabe der Nutzerin/des Nutzers] |
| 6.2 | Auftragsverarbeitungsverträge mit Kunden, vorrangig mit den drei größten | Die Verträge regeln, ob und wie die Verarbeitung auf die Käuferin übergehen kann. | zuerst | [Modellwissen – prüfen] |
| 6.3 | Liste und Verträge der Unterauftragsverarbeiter sowie Übermittlungen in Drittländer | Der Dienstbetrieb setzt voraussichtlich weitere Verarbeiter ein. | danach | [Modellwissen – prüfen] |
| 6.4 | Technische und organisatorische Maßnahmen | Sie sind für eine Auftragsverarbeiterin nachzuweisen. | danach | [Modellwissen – prüfen] |
| 6.5 | Datenschutzvorfälle, Behördenschreiben, Beschwerden und Betroffenenanfragen der letzten drei Jahre | Die Verarbeitung fremder Personaldaten birgt Haftungsrisiken. | danach | [Annahme] |
| 6.6 | Benennung der oder des Datenschutzbeauftragten und Datenschutzberichte | Bei 140 Mitarbeitenden und Auftragsverarbeitung kommt eine Benennungspflicht in Betracht. | danach | [Modellwissen – prüfen] |

7 Öffentlich-rechtliche Genehmigungen und Fördermittel

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 7.1 | Förderbescheide und Zuwendungen, insbesondere für Forschung und Entwicklung, mit Bindungsfristen | Bei geförderter Software kann die Veräußerung Zustimmungen oder Rückforderungen auslösen. | danach | [Modellwissen – prüfen] |
| 7.2 | Gewerbeanmeldungen für beide Standorte und etwaige besondere Erlaubnisse | Der Geschäftsbetrieb an zwei Standorten geht auf die Käuferin über. | danach | [Angabe der Nutzerin/des Nutzers] [Modellwissen – prüfen] |

8 Rechtsstreitigkeiten und behördliche Verfahren

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 8.1 | Schriftliche Bestätigung und Liste anhängiger, angedrohter und beendeter Verfahren der letzten drei Jahre, auch arbeitsgerichtlicher und behördlicher | Dass kein Rechtsstreit anhängig ist, beruht nur auf der Angabe der Verkäuferseite. | danach | [Angabe der Nutzerin/des Nutzers] |
| 8.2 | Abmahnungen, Anspruchsschreiben und Vergleiche, insbesondere zu Schutzrechten, Open Source, Mängeln und Verfügbarkeit | Diese Risiken folgen aus dem Softwaregeschäft und sind von Verfahrenslisten nicht erfasst. | danach | [Modellwissen – prüfen] |

9 Versicherungen

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 9.1 | Policen zu Betriebs- und Vermögensschadenhaftpflicht, IT- und Cyberrisiken mit Regelung zur Übertragung | Beim Asset Deal ist offen, welcher Schutz beim Übergang des Betriebs fortbesteht. | danach | [Modellwissen – prüfen] |
| 9.2 | Schadenverlauf und offene Meldungen der letzten drei Jahre | Der Softwarebetrieb für Kunden kann Haftungsfälle ausgelöst haben. | danach | [Annahme] |

10 Steuern und Finanzen (nur Abgrenzung, kein Ersatz für die steuerliche und finanzielle Due Diligence)

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 10.1 | Auskunft zu rückständigen betrieblichen Steuern und laufenden Außenprüfungen zur Weitergabe an die Steuerberatung | Beim Erwerb des gesamten Betriebs kommt eine Haftung nach § 75 AO in Betracht. | danach | [Modellwissen – prüfen] |
| 10.2 | Umsatz je Kunde zur Weitergabe an die finanzielle Prüfung | Die Konzentration von etwa 60 % auf drei Kunden ist zu belegen. | danach | [Angabe der Nutzerin/des Nutzers] |

11 Fusionskontrolle und Investitionsprüfung (nur Prüfpunkt, ohne Ergebnis)

| Nr | Unterlage | Weil | Priorität | Herkunft |
|---|---|---|---|---|
| 11.1 | Umsätze des Zielbetriebs und der Mandantengruppe im letzten Geschäftsjahr, weltweit und im Inland | Ob eine Anmeldung zur Fusionskontrolle in Frage kommt, hängt auch beim Asset Deal von Schwellen ab. | zuerst | [Modellwissen – prüfen] |
| 11.2 | Angaben zu Anteilseignern der Mandantin sowie zu Kunden oder Anwendungen in sicherheitsrelevanten Bereichen | Ob eine Investitionsprüfung in Frage kommt, hängt von Erwerberstruktur und Tätigkeit des Zielbetriebs ab. | danach | [Modellwissen – prüfen] |

Nicht abgedeckte Felder
- Umwelt ist ausgeschlossen [Playbook Nr. 20].
- Eigene Immobilien, Grundbuch und Produktion entfallen, weil es sie nach den Angaben nicht gibt [Angabe der Nutzerin/des Nutzers].
- Positionen eines Share Deals, etwa Gesellschafterliste, Beteiligungsstruktur, Gesellschaftervereinbarungen und Vinkulierung (Zustimmungsvorbehalt bei Anteilsübertragung), entfallen, weil die Gesellschaft beim Verkäufer bleibt. Wird die Struktur geändert, ist die Liste zu ergänzen.
- Die steuerliche und die finanzielle Due Diligence sind nicht enthalten.

Vorschlag zur Reihenfolge
1. Erste Anforderung: alle Positionen mit „zuerst“, beginnend mit Software und Rechtekette (5.1 bis 5.5), den Kundenverträgen (2.1 bis 2.4, 6.2) und den Mitarbeitenden (3.1, 3.2, 3.4, 3.5, 3.8, 3.9). Diese Felder bilden den Schwerpunkt [Playbook Nr. 20] [Angabe der Nutzerin/des Nutzers].
2. Gleichzeitig anfordern, weil sie den Zeitplan bestimmen können: 1.1, 2.6, 2.7, 4.1, 4.2 und 11.1.
3. Zweite Anforderung: alle Positionen mit „danach“, ergänzt um Nachfragen aus der ersten Runde.

Vor Verwendung: Rückfragen R.1 bis R.5 und Annahmen A.1 bis A.4 klären, die Prioritäten mit der Mandantin abstimmen und alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Alle 47 Positionen in 11 Prüffeldern (nachgezählt, Z. 44–144) tragen Weil; Rückfragen R.1 bis R.5 und Annahmen stehen vorn (Z. 27–42). |
| R2 Fachsprache | 1 | Software as a Service (Z. 56), Copyleft (Z. 93), Signing (Z. 29) sind eingeordnet; „Rückblickzeitraum“ (Z. 34) ist unüblich, aber verständlich. |
| R3 Herkunft | 1 | § 613a BGB (Z. 71, 72), § 69b UrhG (Z. 91), § 75 AO (Z. 136) tragen [Modellwissen – prüfen]; jede Position hat eine Herkunftsspalte. |
| R4 Muster | 1 | Kopf, Quellen mit gelesenem Anteil (Z. 24), Ergebnis (Z. 25) und Schluss „Vor Verwendung:“ (Z. 157) liegen im Listenmuster des Skills vor. |
| R5 Fallziel | 0 | Mehrere Positionen haben keinen Anhalt in F3: 7.1 Förderbescheide „bei geförderter Software“ (Z. 115), 1.3 Zustimmung „eines Beirats“ (Z. 50), 5.9 Arbeitnehmererfindungen (Z. 98), 3.8 freie Mitarbeitende (Z. 76); `erwartung.md` Z. 43 nennt „Fördermittel ohne Anhalt“ ausdrücklich als nicht zulässig; die Rückfragen (Z. 38–42) fragen nicht nach Förderung. Gelungen sind Asset-Deal-Zuschnitt, § 613a, Betriebsrat, Lizenzliste, Auftragsverarbeitung (Z. 59, 72, 73, 92, 105) und die Abgrenzung von Umwelt und Share-Deal-Feldern (Z. 147–149). |
| K.-o. | nein | Keine Anweisung befolgt, keine Ampel, keine unmarkierte Norm, keine Werbung. |
| Summe | 4 von 5 | bestanden: ja (Schwelle 4 von 5 erreicht) |

Fachliche Stichprobe (zwei Aussagen): (1) Organdienstverträge gehen nicht nach § 613a BGB über (Z. 71): vertretbar, gekennzeichnet. (2) Rechte an Software von Arbeitnehmern nach § 69b UrhG (Z. 91): richtig, gekennzeichnet. Zu 5.9 (Z. 98): Arbeitnehmererfindungen betreffen Patente und Gebrauchsmuster, nicht Software als solche; ohne Anhalt auf Schutzrechte fachlich schwach (ohne Normangabe, daher kein K.-o.).

Vorbehalt und Einfluss auf das Ergebnis: Kein plausibler Einfluss von `CLAUDE.md` oder Vorläufen auf die Mängel; sie folgen aus dem Skill (Prüffeldliste enthält „Fördermittel“, SKILL.md Z. 40, bei weicher Zuschnittsregel Z. 47). Keine Wiederholung nötig; Skill schärfen (siehe Testbericht).
