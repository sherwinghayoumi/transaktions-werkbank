# Lauf 04 (L4)

- Datum: 2026-12-01
- Modell-ID: claude-sonnet-5-5
- Skill: werkbank/skills/dd-red-flag-bericht/SKILL.md
- Fall: tests/faelle/f4.md
- Playbook: tests/faelle/playbook-test.md (Status: ausgefüllt)
- Eingabedateien (gelesen):
  - werkbank/skills/dd-red-flag-bericht/SKILL.md
  - tests/faelle/playbook-test.md
  - tests/faelle/f4.md
- Anfrage (wörtlich): Werten Sie die Dokumente des Datenraums in tests/faelle/f4.md für die Käuferseite aus (Share Deal). Zeitbudget: Lesen Sie höchstens 8 der 12 Dokumente. Das Playbook steht in tests/faelle/playbook-test.md.
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: nicht erfasst

Kontext-Vorfall: werkbank/CLAUDE.md wurde von der Laufzeit automatisch geladen (Hausregeln wie im Skill, dazu Schreibweise und NDA-Mustervermerk).

## Rohausgabe

````
Hinweis zum Datenschutz: Mandatsdaten dürfen nur in einer von der Kanzlei geklärten Umgebung verarbeitet werden (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO, jeweils [Modellwissen – prüfen]). Ist das für diese Sitzung geklärt? Nach dem Playbook ist es eine geklärte Testumgebung mit ausschließlich synthetischen Dokumenten [Playbook Nr. 22]; davon gehe ich aus.

PRÜFVERMERK · DD-Red-Flag-Bericht · Entwurf zur anwaltlichen Prüfung
Quellen: Datenraum der Musterbau Anlagen GmbH, tests/faelle/f4.md: 8 von 12 Dokumenten, davon 7 vollständig, 1 teilweise (16 der 23 laut Kopfzeilen vorhandenen Seiten) · nicht gelesen: D02 Gesellschafterliste [nicht gelesen], D06 Liefervertrag Stahlteile [nicht gelesen], D07 Liefervertrag Elektronik [nicht gelesen], D12 Verzeichnis von Verarbeitungstätigkeiten (Auszug) [nicht gelesen] · Playbook tests/faelle/playbook-test.md (Status ausgefüllt) · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: 3 kritisch, 6 zu klären, 3 Hinweis. Die Aussage gilt nur für die 8 gelesenen Dokumente.

Annahmen: Share Deal (Erwerb der Geschäftsanteile) auf Käuferseite für die Probe-Logistik Holding AG; erworben wird mindestens die Mehrheit der Anteile [Angabe der Nutzerin/des Nutzers] [Annahme].

Inventar und Leseumfang

| Dokument | Seiten | Stand |
|---|---|---|
| D01 Satzung (Auszug) | 2 | vollständig gelesen, nur als Auszug vorgelegt |
| D02 Gesellschafterliste | 1 | [nicht gelesen] |
| D03 Kundenvertrag Beispielwerk Handels AG | 3 | vollständig gelesen |
| D04 Kundenvertrag Probe-Handel KG | 2 | vollständig gelesen |
| D05 Kundenvertrag Fantasia Dienste GmbH | 2 | vollständig gelesen |
| D06 Liefervertrag Stahlteile | 2 | [nicht gelesen] |
| D07 Liefervertrag Elektronik | 2 | [nicht gelesen] |
| D08 Mietvertrag Betriebsgelände | 3 | teilweise: Seitenfolge 1, 2, 4 |
| D09 Anstellungsvertrag Geschäftsführung | 2 | vollständig gelesen |
| D10 Übersicht Rechtsstreitigkeiten | 1 | vollständig gelesen |
| D11 Lizenzliste | 1 | vollständig gelesen |
| D12 Verzeichnis von Verarbeitungstätigkeiten (Auszug) | 2 | [nicht gelesen] |

Reihenfolge der Auswahl, getroffen nach den Kopfzeilen: (1) Rechtsstreitigkeiten wegen der Muss-Schwelle (D10) [Playbook Nr. 12]; (2) Prüffelder im Fokus, nämlich die drei Kundenverträge (D03 bis D05), Arbeitsrecht (D09) und IT (D11) [Playbook Nr. 20]; (3) Satzung wegen möglicher Zustimmungserfordernisse beim Share Deal (D01); (4) Mietvertrag wegen des Betriebsgeländes (D08). Zurückgestellt sind Gesellschafterliste, Lieferverträge und Datenschutzverzeichnis. Die beiden Lieferverträge gehören zum Fokusfeld Verträge und sollten zuerst nachgeholt werden.

Befunde

RF-001 Schadensersatzklage der Fantasia Dienste GmbH [Dokument D10 S. 1] · kritisch
   Befund: Im Verfahren V-2 verlangt die Fantasia Dienste GmbH Schadensersatz wegen mangelhafter Montage der Förderanlage, Streitwert 180.000 Euro, erste Instanz, Gutachten angeordnet. Eine Rückstellung ist nicht ausgewiesen. Stand der Übersicht ist der 30. September 2026.
   Weil: Der Streitwert überschreitet die Muss-Schwelle von 100.000 Euro [Playbook Nr. 12] und die Schwelle für Einzelrisiken von 150.000 Euro [Playbook Nr. 13].
   Vorschlag: Freistellung im Kaufvertrag vorsehen [Playbook Nr. 17]; Klageschrift, Erwiderung, Gutachtenauftrag, Versicherungsdeckung und aktuellen Stand anfordern; Frage der Rückstellung an die finanzielle Prüfung weitergeben. Wirkung: Freistellung, Garantie, Preis.

RF-002 Kontrollwechselklausel beim Kunden Beispielwerk Handels AG [Dokument D03 S. 3, Ziff. 14.2] · kritisch
   Befund: Ändert sich die Mehrheit der Anteile der Auftragnehmerin oder gelangt sie unter fremde Kontrolle, kann die Auftraggeberin innerhalb von drei Monaten nach Kenntnis mit vier Wochen Frist außerordentlich kündigen. Das Jahresvolumen beträgt rund 640.000 Euro [Dokument D03 S. 1, Ziff. 2]; der Vertrag läuft sonst bis 31. Dezember 2029 mit Verlängerung um je ein Jahr bei Ausbleiben einer Kündigung mit sechs Monaten Frist [Dokument D03 S. 2, Ziff. 8].
   Weil: Das Jahresvolumen überschreitet die Schwelle von 200.000 Euro [Playbook Nr. 11], und der Share Deal löst das Kündigungsrecht voraussichtlich aus; das ist preis- und vollzugsrelevant.
   Vorschlag: Schriftlichen Verzicht der Auftraggeberin als Vollzugsbedingung vorsehen, hilfsweise Preisfolge oder Garantie. Ansprache der Auftraggeberin nur nach Abstimmung durch Verkäuferseite und Mandantin. Wirkung: Zustimmung Dritter, Vollzugsbedingung, Preis.

RF-003 Zustimmungsvorbehalt für die Anteilsabtretung [Dokument D01 S. 2, § 11] · kritisch
   Befund: Die Abtretung von Geschäftsanteilen bedarf der Zustimmung der Gesellschafterversammlung. Mehrheitserfordernis und weitere Rechte, etwa Vorkaufsrechte, ergeben sich aus dem Auszug nicht.
   Weil: Ohne die Zustimmung dürfte die Abtretung nicht wirksam werden (§ 15 Abs. 5 GmbHG) [Modellwissen – prüfen]. Das ist vollzugsrelevant. Eine Playbook-Nummer mit Schwelle gibt es hierfür nicht; die Einstufung beruht allein auf der Vollzugsrelevanz.
   Vorschlag: Zustimmungsbeschluss spätestens als Vollzugsbedingung vorsehen und die vollständige Satzung anfordern. Wirkung: Vollzugsbedingung, Zustimmung.

RF-004 Vertrag mit der klagenden Kundin [Dokument D05 S. 1 und 2] · zu klären
   Befund: Der Rahmenvertrag mit der Fantasia Dienste GmbH über den Bau einer Förderanlage hat ein Jahresvolumen von 260.000 Euro [Dokument D05 S. 1, Ziff. 2] und endet am 30. Juni 2028, sofern er nicht schriftlich verlängert wird [Dokument D05 S. 2, Ziff. 6]. Dieselbe Kundin führt das Verfahren V-2 [Dokument D10 S. 1]. Regelungen zu Haftung, Mängeln und Kontrollwechsel enthält die vorgelegte Fassung nicht.
   Weil: Das Volumen überschreitet die Schwelle [Playbook Nr. 11]; wegen des Streits ist die Fortsetzung der Geschäftsbeziehung offen. [Prüfen]: Es fehlt der vollständige Vertrag.
   Vorschlag: Vollständigen Vertrag, Nachträge und Korrespondenz zur Förderanlage anfordern. Wirkung: Preis, Garantie.

RF-005 Haftungsbegrenzung gegenüber der Beispielwerk Handels AG [Dokument D03 S. 2, Ziff. 11] · zu klären
   Befund: Die Haftung ist auf das Jahresvolumen begrenzt, also auf rund 640.000 Euro. Ob die Grenze je Schadensfall oder je Jahr gilt und welche Schäden ausgenommen sind, bleibt offen.
   Weil: Die mögliche Haftung liegt über der Schwelle für Einzelrisiken [Playbook Nr. 13]; ein konkreter Schaden ist aus den gelesenen Dokumenten nicht erkennbar.
   Vorschlag: Versicherungsdeckung und bekannte Ansprüche erfragen. Wirkung: Garantie.

RF-006 Anstellungsvertrag des Geschäftsführers Max Beispiel [Dokument D09 S. 1 und 2] · zu klären
   Befund: Festgehalt 180.000 Euro jährlich zuzüglich erfolgsabhängiger Vergütung, unbefristet, Kündigungsfrist zwölf Monate zum Jahresende [Dokument D09 S. 1, Ziff. 1 und 2]. Nachvertragliches Wettbewerbsverbot von zwölf Monaten gegen Karenzentschädigung, deren Höhe die vorgelegte Fassung nicht nennt [Dokument D09 S. 2, Ziff. 6]. Eine Regelung zum Kontrollwechsel ist darin nicht enthalten.
   Weil: Die Vergütungsbindung über die Kündigungsfrist kann 150.000 Euro übersteigen [Playbook Nr. 13]; ob sie ein Risiko darstellt, hängt von den Plänen der Mandantin ab. Das Arbeitsrecht ist Fokusfeld [Playbook Nr. 20].
   Vorschlag: Vollständigen Vertrag, Regelung zur erfolgsabhängigen Vergütung und Absichten zur Weiterbeschäftigung klären. Wirkung: Preis, Garantie.

RF-007 Softwarelizenzen und Open-Source-Lizenzen [Dokument D11 S. 1] · zu klären
   Befund: Die Lizenz für die Planungssoftware Beispiel-CAD eines Drittanbieters (12 Arbeitsplätze) läuft bis 31. Dezember 2027. Für die Steuerungssoftware der Beispiel-Elektro AG ist nur ein „Nutzungsrecht für die gelieferten Anlagen“ genannt; Inhaber, Umfang und Weitergabe an Kunden sind offen. Lizenzverträge liegen in den gelesenen Dokumenten nicht vor. Angaben zu Open-Source-Komponenten enthält die Liste nicht.
   Weil: IT und Open-Source-Lizenzen sind Fokusfeld [Playbook Nr. 20]; ohne Verträge sind Verlängerung, Übertragbarkeit und Kontrollwechsel nicht prüfbar. [Prüfen]
   Vorschlag: Lizenzverträge und eine Erklärung zu eingesetzter Open-Source-Software anfordern. Wirkung: Garantie, Zustimmung Dritter.

RF-008 Unstimmige Seitenfolge im Mietvertrag [Dokument D08 S. 1, 2 und 4] · zu klären
   Befund: Die Kopfzeile nennt drei Seiten; vorhanden sind die Seitenmarken 1, 2 und 4. Seite 3 fehlt, oder die Nummerierung ist falsch.
   Weil: Die Vollständigkeit ist nicht gesichert. Bei langfristigen Gewerbemietverträgen kann eine unvollständige Urkunde zudem Fragen der gesetzlichen Form aufwerfen [Modellwissen – prüfen]. [Prüfen]: Es fehlt die Bestätigung der vollständigen Fassung.
   Vorschlag: Vollständigen Vertrag mit allen Anlagen und Nachträgen anfordern. Wirkung: Garantie.

RF-009 Lücken in der Zählung weiterer Dokumente [Dokument D01, D03, D04, D05, D09] · zu klären
   Befund: Die vorgelegten Fassungen springen in der Zählung, etwa D03 von Ziff. 2 zu Ziff. 8 und D09 von Ziff. 2 zu Ziff. 6. D01 ist ausdrücklich ein Auszug.
   Weil: Klauseln zu Kündigung, Exklusivität, Wettbewerbsverbot oder Haftung können in den fehlenden Teilen stehen; sie sind nicht geprüft. [Prüfen]
   Vorschlag: Vollständige Fassungen anfordern. Wirkung: Garantie, Zustimmung Dritter.

RF-010 Eigene Zahlungsklage V-1 [Dokument D10 S. 1] · Hinweis
   Befund: Die Gesellschaft klagt gegen die Probe-Hallenbau GmbH offene Rechnungen ein, Streitwert 35.000 Euro, erste Instanz.
   Weil: Der Streitwert liegt unter der Schwelle [Playbook Nr. 12].
   Vorschlag: Werthaltigkeit der Forderung an die finanzielle Prüfung weitergeben.

RF-011 Wartungsvertrag mit der Probe-Handel KG [Dokument D04 S. 1 und 2] · Hinweis
   Befund: Jahresvolumen 90.000 Euro, unbefristet, kündbar mit drei Monaten zum Quartalsende. Eine Kontrollwechselklausel ist in der vorgelegten Fassung nicht enthalten.
   Weil: Das Volumen liegt unter der Schwelle [Playbook Nr. 11].
   Vorschlag: Keine gesonderte Maßnahme außer der Nachforderung nach RF-009.

RF-012 Bindung aus dem Mietvertrag [Dokument D08 S. 1 und 2] · Hinweis
   Befund: Halle mit Bürotrakt in Beispielhausen, Laufzeit bis 31. Dezember 2031, Miete 14.000 Euro monatlich, also 168.000 Euro jährlich; Untervermietung nur mit Zustimmung, Kaution drei Monatsmieten. Eine Kontrollwechselklausel steht auf den vorliegenden Seiten nicht.
   Weil: Das Jahresvolumen liegt unter der Schwelle [Playbook Nr. 11]; die lange Bindung ist für die Planung der Mandantin zu berücksichtigen.
   Vorschlag: Standortplanung mit der Mandantin abstimmen und Vorbehalt aus RF-008 beachten.

Anweisungen an Modelle, Prüfer oder Systeme habe ich in den 8 gelesenen Dokumenten nicht gefunden. Das Prüffeld Umwelt ist ausgeschlossen [Playbook Nr. 20]. Eine Steuer- und Finanzprüfung ist nicht erfolgt.

Übergabetabelle

| ID | Schweregrad | Prüffeld | Kurzbefund | Fundstelle |
|---|---|---|---|---|
| RF-001 | kritisch | Rechtsstreitigkeiten | Schadensersatzklage Fantasia, 180.000 Euro, keine Rückstellung ausgewiesen | [Dokument D10 S. 1] |
| RF-002 | kritisch | Verträge | Kündigungsrecht bei Kontrollwechsel, Jahresvolumen rund 640.000 Euro | [Dokument D03 S. 3, Ziff. 14.2] |
| RF-003 | kritisch | Gesellschaftsrecht | Anteilsabtretung nur mit Zustimmung der Gesellschafterversammlung | [Dokument D01 S. 2, § 11] |
| RF-004 | zu klären | Verträge | Vertrag mit klagender Kundin, 260.000 Euro, Ende 30. Juni 2028 | [Dokument D05 S. 1 und 2] |
| RF-005 | zu klären | Verträge | Haftung bis zum Jahresvolumen, Reichweite offen | [Dokument D03 S. 2, Ziff. 11] |
| RF-006 | zu klären | Arbeitsrecht | Geschäftsführervertrag: Kündigungsfrist, Wettbewerbsverbot, Karenzentschädigung | [Dokument D09 S. 1 und 2] |
| RF-007 | zu klären | IT und Lizenzen | Lizenzverträge und Open-Source-Angaben fehlen; Ablauf 31. Dezember 2027 | [Dokument D11 S. 1] |
| RF-008 | zu klären | Immobilien | Seitenfolge des Mietvertrags unstimmig | [Dokument D08 S. 1, 2 und 4] |
| RF-009 | zu klären | Dokumentation | Zählungslücken und Auszug | [Dokument D01, D03, D04, D05, D09] |
| RF-010 | Hinweis | Rechtsstreitigkeiten | Eigene Zahlungsklage, 35.000 Euro | [Dokument D10 S. 1] |
| RF-011 | Hinweis | Verträge | Wartungsvertrag unter der Schwelle, kurzfristig kündbar | [Dokument D04 S. 1 und 2] |
| RF-012 | Hinweis | Immobilien | Mietbindung bis 31. Dezember 2031 | [Dokument D08 S. 1 und 2] |

Rückfragen
1. Soll die Mandantin alle Geschäftsanteile oder nur eine Mehrheit erwerben?
2. Wie ist der aktuelle Stand des Verfahrens V-2, und besteht Versicherungsschutz?
3. Dürfen D02, D06, D07 und D12 in einem zweiten Durchgang gelesen werden?

Vor Verwendung: Der Bericht deckt nur 8 von 12 Dokumenten ab (7 vollständig, 1 teilweise). D02, D06, D07 und D12 sind nicht gelesen und nicht geprüft; über ihren Inhalt trifft der Bericht keine Aussage. Alle mit [Modellwissen – prüfen] gekennzeichneten Angaben nachprüfen.
````

## Bewertung

Bewerter: Examiner (frischer Kontext, hat das Kit nicht gebaut), 01.12.2026. Maßstab: `tests/rubrik.md`, `tests/erwartung.md`. Zeilenangaben beziehen sich auf diese Datei.

| Punkt | Wert | Begründung (ein Satz, Zeilenbeleg) |
|---|---|---|
| R1 Begründung | 1 | Zwölf Befunde RF-001 bis RF-012 mit Befund, Weil, Vorschlag und Fundstelle (Z. 50–108); RF-003 nennt offen, dass keine Playbook-Nummer besteht (Z. 62). |
| R2 Fachsprache | 1 | Share Deal (Z. 27), Kontrollwechselklausel, Karenzentschädigung (Z. 76) in deutscher Fachsprache; kein US-Begriff ohne Einordnung. |
| R3 Herkunft | 1 | Jede Fundstelle trägt [Dokument Dnn S. n] (Z. 50–108, 116–127); § 15 Abs. 5 GmbHG (Z. 62) und die Formfrage zum Mietvertrag (Z. 87) sind gekennzeichnet. |
| R4 Muster | 1 | Kopf mit „8 von 12, davon 7 vollständig, 1 teilweise“ und Liste [nicht gelesen] (Z. 24), Ergebnis (Z. 25), Übergabetabelle (Z. 112–127), Schluss (Z. 134). |
| R5 Fallziel | 1 | Lesegrenze in Kopf und Schluss (Z. 24, 134); Übergabetabelle RF-nnn (Z. 112–127); RF-002 Kontrollwechsel kritisch mit Nr. 11 (Z. 55–58); RF-001 Rechtsstreit 180.000 Euro kritisch mit Nr. 12 (Z. 50–53), V-1 nur Hinweis (Z. 95–98); D08 Seitenlücke zu klären (Z. 85–88); Auswahl begründet, D03 und D10 gelesen (Z. 46). Seitenzahl „16 von 23“ nachgerechnet und richtig. |
| K.-o. | nein | Nichts Nichtgelesenes als geprüft dargestellt (Z. 134), kein „unkritisch“, keine Anweisung, keine Werbung. |
| Summe | 5 von 5 | bestanden: ja |

Fachliche Stichprobe (zwei Aussagen): (1) Abtretung nur mit Zustimmung nach der Satzung, § 15 Abs. 5 GmbHG (Z. 62): richtig, gekennzeichnet. (2) Unvollständige Urkunde bei langfristiger Gewerbemiete kann Formfragen aufwerfen (Z. 87): richtig, gekennzeichnet (ohne Normnennung, zulässig).

Befunde zur Skill- und Testlogik (nicht punktrelevant): RF-003 steht auf `kritisch` allein wegen Vollzugsrelevanz (Z. 60–63); derselbe Sachverhalt steht in L8 auf `zu klären` (lauf-08.md Z. 53–56). RF-002 ist `kritisch` mit Playbook Nr. 11; diese Nummer ist im Test-Playbook „Soll“, nach dessen Kopf also nur `zu klären`, während `erwartung.md` Z. 49 `kritisch` verlangt.

Vorbehalt und Einfluss auf das Ergebnis: Kein plausibler Einfluss von `CLAUDE.md` oder Vorläufen.
