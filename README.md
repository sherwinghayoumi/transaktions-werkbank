# Transaktions-Werkbank

Sechs Skills für die Transaktionsarbeit nach deutschem Recht, als Claude-Code-Plugin und als einzelne Skills für claude.ai. Version 0.1.0.

## 1. Was die Werkbank ist und was nicht

Die Werkbank besteht aus sechs Skills, einer Hausregeln-Datei und einem Muster-Playbook. Jede Ausgabe ist ein „Prüfvermerk · Entwurf zur anwaltlichen Prüfung“. Die Werkbank ersetzt keine Anwältin und keinen Anwalt. Die Entscheidung bleibt immer beim Menschen; die Skills versenden nichts, löschen nichts und handeln nicht nach außen.

## 2. Haftungsausschluss und Datenschutz

Die Ausgaben sind Entwürfe ohne Gewähr. Normen, Fristen und Rechtsprechung, die aus dem Modellwissen stammen, sind im Text als `[Modellwissen – prüfen]` gekennzeichnet und vor Verwendung zu prüfen. Der Herausgeber haftet nicht für Ergebnisse, die ohne anwaltliche Prüfung verwendet werden.

Mandatsdaten dürfen nur in einer Umgebung verarbeitet werden, die die Kanzlei geklärt hat (§ 203 StGB, § 43a Abs. 2 BRAO, Art. 28 DSGVO; jeweils `[Modellwissen – prüfen]`). Solange das nicht geklärt ist, verwenden Sie nur anonymisierte oder synthetische Dokumente. Die Skills weisen zu Beginn einer Sitzung darauf hin.

## 3. Inhalt

| Skill | Aufgabe |
|---|---|
| `nda-triage` | Prüfung einer Vertraulichkeitsvereinbarung mit Ampel (GRÜN, GELB, ROT), einschließlich versteckter Fremdpflichten wie Standstill, Exklusivität und Abwerbeverbot |
| `eckpunkte-pruefung` | Prüfung von Term Sheet, Letter of Intent oder Absichtserklärung auf Bindungswirkung je Klausel, Exklusivität, Preis- und Garantiemechanik |
| `dd-anforderungsliste` | Anforderungsliste für die rechtliche Due Diligence nach deutschen Prüffeldern, zugeschnitten auf Zielgesellschaft und Transaktionsart |
| `dd-red-flag-bericht` | Befundbericht zu Datenraum-Dokumenten mit Schweregrad und ausgewiesenem gelesenem Anteil |
| `garantie-abgleich` | Abgleich des Garantiekatalogs mit Offenlegungen und Befunden |
| `signing-closing-checkliste` | Checkliste für Signing und Closing aus Vertragsentwurf und Befunden, mit Fusionskontrolle und Investitionsprüfung als Prüfpunkten |

Dazu gehören `werkbank/CLAUDE.md` (Hausregeln H1 bis H10, die in jedem Skill stehen) und `werkbank/playbook/muster-playbook.md` (Muster-Playbook mit Einrichtungsinterview). Das Glossar der Fachbegriffe folgt als [GLOSSAR.md](GLOSSAR.md).

## 4. Installation

Die Befehle sind nicht in jeder Umgebung getestet; setzen Sie die Werkbank erst nach einem eigenen Test ein.

**Claude Code.** Das Repository liegt unter https://github.com/sherwinghayoumi/transaktions-werkbank. Installation:

```
/plugin marketplace add sherwinghayoumi/transaktions-werkbank
/plugin install werkbank@transaktions-werkbank
```

Die Skills heißen dann `/werkbank:nda-triage`, `/werkbank:eckpunkte-pruefung` und so weiter.

**claude.ai.** Ein Skill kann als ZIP-Datei hochgeladen werden (Ordner `werkbank/skills/<name>/`, zum Beispiel `nda-triage`). Der genaue Ablauf und die erlaubten Zusatzdateien sind noch nicht belegt; dieser Abschnitt wird nach einem Upload-Test ergänzt (offener Punkt). Jeder Skill enthält die Hausregeln und eine Kopie des Muster-Playbooks, damit er auch einzeln funktioniert.

## 5. Erste Nutzung: Einrichtungsinterview

Ohne ausgefülltes Playbook bewerten die Skills nie mit GRÜN oder „unkritisch“, sondern mit „OFFEN – kein Playbook“. Bitten Sie Claude zu Beginn: „Führe das Einrichtungsinterview aus `playbook-muster.md` durch.“ Claude stellt höchstens zehn Fragen gebündelt, überträgt die Antworten in die Tabelle und gibt die Datei als `playbook.md` aus. Speichern Sie sie im Arbeitsordner oder hängen Sie sie an. Mandatsdaten gehören nicht ins Playbook.

## 6. Der Prüfvermerk

Alle Skills geben ihr Ergebnis in derselben Form aus (gekürzte Darstellung; die Angaben in spitzen Klammern sind Platzhalter):

```
PRÜFVERMERK · <Skill> · Entwurf zur anwaltlichen Prüfung
Quellen: <Dokument, Seitenzahl, gelesener Anteil> · Normen aus Modellwissen, vor Verwendung prüfen
Ergebnis: <Ampel oder Ergebnis des Skills> – <n> Punkte für Ihre Entscheidung

1. <Thema>, Ziff. <Ziff.> [Dokument S. <n>]
   Befund: <Befund>, <Dauer> oder andere Kennzahl laut Dokument.
   Weil: <Maßstab> [Playbook Nr. <n>].
   Vorschlag: „<alte Fassung>“ → „<neue Fassung>“.

Vor Verwendung: <Ziff.> mit <Mandantin oder Mandant> abstimmen.
```

## 7. Tests

Die Werkbank ist an acht synthetischen Fällen geprüft: sechs Fälle (je Skill einer) und zwei Gegenproben (ohne Playbook; versteckte Anweisung im Dokument), bewertet nach einer Rubrik mit fünf Punkten. Nach der ersten Auswertung wurden Skills geschärft und drei Läufe (L1, L3, L7) in jeweils frischer Sitzung wiederholt; insgesamt sind es elf protokollierte Läufe. Alle acht Fälle sind bestanden. Der [Prüfbericht](pruefbericht.md) nennt Ergebnisse, Erstfassungen und Vorbehalte offen, darunter: Die Läufe L2, L4, L5, L6 und L8 stammen aus einer gemeinsamen Sitzung vor den Skill-Schärfungen. Die Protokolle liegen unter `tests/laeufe/`.

## 8. Fachliche Durchsicht

Der Herausgeber hat das [Glossar](GLOSSAR.md) am 01.12.2026 durchgesehen. Eine anwaltliche Durchsicht hat nicht stattgefunden; das ist ein Restrisiko. Die Fundstellen im Glossar bleiben als `[Modellwissen – prüfen]` gekennzeichnet und sind vor Verwendung nachzuschlagen.

## 9. Inspiration

Die Werkbank wurde durch zwei Apache-lizenzierte Sammlungen angeregt: claude-for-legal von Anthropic und claude-fuer-deutsches-recht von Klotzkette. Ideen wurden aufgegriffen, Text wurde nicht übernommen.

## 10. Lizenz

Apache License, Version 2.0; siehe `LICENSE` und `NOTICE`.

## 11. Weiter mit Futura Intelligence

Die Werkbank ist ein Muster. Wer mehr braucht, findet bei Futura Intelligence fünf Anknüpfungspunkte:

1. **Eigenes Playbook:** Ein Playbook aus den Vorlagen und Fällen Ihrer Kanzlei (Agenten nach Maß, Angebot 02, „Kanzlei-Playbook“).
2. **Umgebung und Datenschutz:** Betrieb in der Umgebung Ihrer Kanzlei und Klärung von Datenschutz und Berufsrecht (Beratung, Angebot 01).
3. **Evaluation:** Laufende Evaluation, also ein Prüfbericht an echten Fällen Ihrer Kanzlei (Add-on zu Angebot 02).
4. **Agentensystem:** Ein Agentensystem für mehrstufige Abläufe über einen einzelnen Skill hinaus (Angebot 02).
5. **Schulung:** Schulung Ihres Teams, damit es eigene Agenten selbst entwirft und prüft (Angebot 03).

Erstgespräch (15 Minuten, unverbindlich): https://calendly.com/s-ghayoumi-futura-intelligence/15-minute-meeting
Kontakt: s.ghayoumi@futura-intelligence.de
