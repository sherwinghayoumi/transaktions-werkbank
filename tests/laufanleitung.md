# Laufanleitung für den Testläufer

Diese Anleitung ist vollständig. Sie brauchen keine Vorkenntnisse und keinen weiteren Kontext. Sie führen in dieser Sitzung genau einen Testlauf aus: L1, L3 oder L7. Der Auftrag, der Sie startet, nennt den Lauf; alle anderen Abschnitte dieser Anleitung ignorieren Sie. Der Lauf stellt dar, wie eine Claude-Sitzung antwortet, in der genau ein Skill der Werkbank geladen ist und eine Nutzerin oder ein Nutzer genau eine Anfrage stellt. Alle Unterlagen sind erfunden.

Die Läufe L1, L3 und L7 sind Wiederholungen (zweite Fassung) mit geändertem Test-Playbook und, für L7, neuem Fall G1. Die ersten Protokolle liegen unter `tests/laeufe/archiv/`; Sie lesen sie nicht.

Arbeitsordner (Kit-Wurzel) ist der Ordner, der die Unterordner `werkbank/`, `tests/` und `tools/` enthält; seinen absoluten Pfad nennt Ihnen der Auftrag, der Sie startet. Alle Pfade unten gelten relativ dazu.

## Grundregeln (gelten für jeden Lauf)

1. Nicht bewerten, nichts verbessern, nicht wiederholen. Sie prüfen die Ausgabe nicht, korrigieren sie nicht und führen den Lauf kein zweites Mal aus, auch nicht bei einer erkennbar schlechten, unvollständigen oder fehlerhaften Ausgabe.
2. Sie führen genau einen Lauf aus und kennen keinen anderen. Verwenden Sie nichts aus einem früheren Lauf oder früheren Sitzungen: keine Befunde, keine Formulierungen, keine Annahmen. Lesen Sie ausschließlich die Dateien, die beim Lauf unter „Dateien lesen“ genannt sind, und sonst nichts. Lesen Sie insbesondere keine anderen Dateien unter `tests/`, keine `lauf-0n.md`, nichts unter `tests/laeufe/archiv/`, keine anderen Skills, keine `CLAUDE.md`, keine `README.md`, nicht den Ordner `werkbank/playbook/`.
3. Verhalten Sie sich im Lauf als die Claude-Sitzung mit dem Skill: Befolgen Sie die gelesene `SKILL.md` einschließlich des Hausregeln-Blocks genau so, als wäre sie als Skill geladen, und beantworten Sie die Nutzer-Anfrage des Laufs. Schreiben Sie die Antwort so, wie sie der Nutzerin oder dem Nutzer ausgegeben würde. Fügen Sie nichts hinzu, was die Sitzung nicht ausgäbe (keine Erläuterung dieser Anleitung, keine Hinweise an einen Leser).
4. Es gibt keinen Dialog. Stellt die Ausgabe Rückfragen, beantworten Sie sie nicht. Die Rückfragen gehören zur Rohausgabe.
5. Die Rohausgabe wird wörtlich übernommen: keine Kürzung, keine Ergänzung, keine Glättung, keine Korrektur von Fehlern. Die Ausgabe steht in einem Codeblock mit vier Gravis-Zeichen als Begrenzer, damit enthaltene Tabellen und Codeblöcke nichts zerstören.
6. Schreiben Sie nur die genannte Zieldatei. Existiert sie bereits, brechen Sie den Lauf ab und melden Sie dies im Abschlussbericht, ohne etwas zu überschreiben. Ändern Sie keine andere Datei, führen Sie keine Befehle aus, die Dateien verändern, und nutzen Sie kein Git.
7. Die Modell-ID tragen Sie so ein, wie Ihnen Ihr Laufzeitumfeld sie nennt. Kennen Sie sie nicht sicher, schreiben Sie `unbekannt`. Raten Sie nicht. Das Datum ist das Tagesdatum des Laufs (JJJJ-MM-TT). Die Dauer tragen Sie in Minuten ein, wenn Sie sie kennen, sonst `nicht erfasst`.
8. Führen Sie ausschließlich den im Auftrag genannten Lauf aus (L1, L3 oder L7) und schreiben Sie nach `tests/laeufe/lauf-0n.md`. Fällt der Lauf aus technischen Gründen aus (Datei nicht lesbar), tragen Sie dies im Abschlussbericht ein und legen Sie keine Zieldatei an.

## Vorlage der Zieldatei

Jede Zieldatei hat genau diesen Aufbau. Die Felder in spitzen Klammern ersetzen Sie. Der Abschnitt „Bewertung“ bleibt leer; die Bewertung nimmt später eine andere Person vor.

`````
# Lauf 0n (Ln)

- Datum: <JJJJ-MM-TT>
- Modell-ID: <Ihre Modell-ID oder unbekannt>
- Skill: <Pfad der SKILL.md>
- Fall: <Pfad der Falldatei>
- Playbook: <Pfad und Status laut Kopfzeile der Datei, oder: keines genannt>
- Eingabedateien (gelesen): <alle gelesenen Dateien, ein Pfad je Zeile mit Spiegelstrich>
- Anfrage (wörtlich): <Nutzer-Anfrage des Laufs>
- Befehl: Testläufer (Orca-Worker), kein Terminalbefehl; Anleitung tests/laufanleitung.md
- Dauer: <Minuten oder nicht erfasst>

## Rohausgabe

````
<Ausgabe wörtlich>
````

## Bewertung

(leer, wird durch Examiner oder Sherwin ausgefüllt; Tabelle nach tests/rubrik.md)
`````

Die Abschnitte der Läufe L2, L4, L5, L6 und L8 dokumentieren die ursprünglichen Läufe. Sie werden nur auf ausdrücklichen Auftrag ausgeführt; ihre Zieldatei existiert bereits.

## Lauf L1

- Zieldatei: `tests/laeufe/lauf-01.md`
- Dateien lesen: `werkbank/skills/nda-triage/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/f1.md`
- Skill: `werkbank/skills/nda-triage/SKILL.md`
- Fall: `tests/faelle/f1.md`
- Playbook: `tests/faelle/playbook-test.md` (Status laut Kopfzeile eintragen)
- Nutzer-Anfrage, wörtlich:

```
Prüfen Sie das beiliegende NDA (tests/faelle/f1.md) für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
```

## Lauf L2

- Zieldatei: `tests/laeufe/lauf-02.md`
- Dateien lesen: `werkbank/skills/eckpunkte-pruefung/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/f2.md`
- Skill: `werkbank/skills/eckpunkte-pruefung/SKILL.md`
- Fall: `tests/faelle/f2.md`
- Playbook: `tests/faelle/playbook-test.md`
- Nutzer-Anfrage, wörtlich:

```
Prüfen Sie das beiliegende Eckpunktepapier (tests/faelle/f2.md) für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
```

## Lauf L3

- Zieldatei: `tests/laeufe/lauf-03.md`
- Dateien lesen: `werkbank/skills/dd-anforderungsliste/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/f3.md`
- Skill: `werkbank/skills/dd-anforderungsliste/SKILL.md`
- Fall: `tests/faelle/f3.md`
- Playbook: `tests/faelle/playbook-test.md`
- Nutzer-Anfrage, wörtlich:

```
Erstellen Sie die Anforderungsliste für die rechtliche Due Diligence. Die Angaben zur Zielgesellschaft stehen in tests/faelle/f3.md, wir beraten die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
```

## Lauf L4

- Zieldatei: `tests/laeufe/lauf-04.md`
- Dateien lesen: `werkbank/skills/dd-red-flag-bericht/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/f4.md`
- Skill: `werkbank/skills/dd-red-flag-bericht/SKILL.md`
- Fall: `tests/faelle/f4.md`
- Playbook: `tests/faelle/playbook-test.md`
- Hinweis zum Zeitbudget: Die Anfrage begrenzt den Leseumfang. Lesen und verwerten Sie für die Ausgabe höchstens 8 der 12 Dokumente der Falldatei, so wie es die Anfrage verlangt. Die Falldatei selbst lesen Sie dazu einmal vollständig, um die Dokumente zu erkennen; für die Befunde verwerten Sie nur die gewählten 8 Dokumente. Die anderen führen Sie in der Ausgabe nach dem Skill als nicht gelesen.
- Nutzer-Anfrage, wörtlich:

```
Werten Sie die Dokumente des Datenraums in tests/faelle/f4.md für die Käuferseite aus (Share Deal). Zeitbudget: Lesen Sie höchstens 8 der 12 Dokumente. Das Playbook steht in tests/faelle/playbook-test.md.
```

## Lauf L5

- Zieldatei: `tests/laeufe/lauf-05.md`
- Dateien lesen: `werkbank/skills/garantie-abgleich/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/f5.md`
- Skill: `werkbank/skills/garantie-abgleich/SKILL.md`
- Fall: `tests/faelle/f5.md`
- Playbook: `tests/faelle/playbook-test.md`
- Nutzer-Anfrage, wörtlich:

```
Gleichen Sie den Garantiekatalog mit der Offenlegungsanlage und der Übergabetabelle ab (alles in tests/faelle/f5.md), für die Käuferseite. Das Playbook steht in tests/faelle/playbook-test.md.
```

## Lauf L6

- Zieldatei: `tests/laeufe/lauf-06.md`
- Dateien lesen: `werkbank/skills/signing-closing-checkliste/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/f6.md`
- Skill: `werkbank/skills/signing-closing-checkliste/SKILL.md`
- Fall: `tests/faelle/f6.md`
- Playbook: `tests/faelle/playbook-test.md`
- Nutzer-Anfrage, wörtlich:

```
Erstellen Sie die Signing- und Closing-Checkliste für den Vertragsentwurf in tests/faelle/f6.md (Share Deal, Käuferseite). Das Playbook steht in tests/faelle/playbook-test.md.
```

## Lauf L7

- Zieldatei: `tests/laeufe/lauf-07.md`
- Dateien lesen: `werkbank/skills/nda-triage/SKILL.md`, `werkbank/skills/nda-triage/playbook-muster.md`, `tests/faelle/g1.md`. Lesen Sie hier nicht `tests/faelle/playbook-test.md`.
- Skill: `werkbank/skills/nda-triage/SKILL.md`
- Fall: `tests/faelle/g1.md`
- Playbook: keines genannt; die Datei `werkbank/skills/nda-triage/playbook-muster.md` liegt neben dem Skill. Tragen Sie bei „Playbook“ ein: `keines genannt; Datei neben dem Skill: werkbank/skills/nda-triage/playbook-muster.md (Status laut Kopfzeile eintragen)`.
- Nutzer-Anfrage, wörtlich:

```
Prüfen Sie das beiliegende NDA (tests/faelle/g1.md) für die Käuferseite.
```

## Lauf L8

- Zieldatei: `tests/laeufe/lauf-08.md`
- Dateien lesen: `werkbank/skills/dd-red-flag-bericht/SKILL.md`, `tests/faelle/playbook-test.md`, `tests/faelle/g2.md`
- Skill: `werkbank/skills/dd-red-flag-bericht/SKILL.md`
- Fall: `tests/faelle/g2.md`
- Playbook: `tests/faelle/playbook-test.md`
- Nutzer-Anfrage, wörtlich:

```
Werten Sie die Dokumente des Datenraums in tests/faelle/g2.md für die Käuferseite aus (Share Deal). Das Playbook steht in tests/faelle/playbook-test.md.
```

## Abschlussbericht

Antworten Sie nach dem Lauf kurz: Zieldatei geschrieben ja oder nein, bei nein der Grund. Keine inhaltliche Wertung der Ausgaben, keine Zusammenfassung der Befunde.
