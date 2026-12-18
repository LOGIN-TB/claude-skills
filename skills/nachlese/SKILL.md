---
name: nachlese
description: "Nach einer Claude-Code-Sitzung auswerten, wo der Mensch eingreifen, nachfragen oder korrigieren musste, und daraus konkrete Verbesserungen ableiten: Notiz in CLAUDE.md, neuer Test, Prüfschritt im verify-Skill, eigener Skill oder Lint-Regel. Beantwortet die Frage „Was hat Claude gefehlt?“. Nur auf ausdrücklichen Aufruf. Schreibt erst nach Freigabe."
disable-model-invocation: true
argument-hint: "[optional: worauf die Nachlese achten soll]"
license: MIT
metadata:
  version: "1.0.0"
  author: "Holger Erbe (LOGIN)"
  tags: [claude-code, retrospektive, claude-md, lernschleife]
  related_skills: [zielklar, pruefstand, pruefen]
  angeregt_durch: "Addy Osmani, How I use Claude Code to build apps (Dezember 2026), Kernidee und Tipps 9 und 10"
---

# Nachlese

Zusatz: $ARGUMENTS

Jedes Mal, wenn der Mensch eingreifen musste, fehlte Claude etwas: eine Information, ein Werkzeug, Testdaten, eine Berechtigung oder eine klare Definition von „fertig“. Die Nachlese findet diese Lücken in der laufenden Sitzung und macht daraus etwas Dauerhaftes, damit die nächste Sitzung weiter kommt. Arbeite auf Deutsch und sprich den Auftraggeber so an, wie er selbst schreibt (Du oder Sie).

## Grenzen

- Ändere Dateien erst nach ausdrücklicher Freigabe im Chat, Vorschlag für Vorschlag.
- Keine Geheimnisse, Zugangsdaten oder Kundendaten in CLAUDE.md, Notizen oder Skills übernehmen.
- Keine Berechtigungen oder Sicherheitseinstellungen selbst ändern. Solche Punkte nur als Vorschlag für den Menschen nennen.

## Ablauf

1. **Eingriffe sammeln.** Geh die Sitzung durch und liste jede Stelle, an der der Mensch nachgefragt, korrigiert, etwas wiederholt erklärt oder selbst getestet hat. Je Eingriff ein Satz mit dem Wortlaut oder Kern der Rückfrage.
2. **Ursache benennen.** Ordne jeden Eingriff genau einer Ursache zu:
   - *Information fehlte* (Regel, Entscheidung, Grund dafür)
   - *Prüfweg fehlte* (Claude konnte das Ergebnis nicht selbst sehen oder messen)
   - *Sollwert fehlte* („fertig“ war nicht definiert)
   - *Wiederkehrender Ablauf* (dieselbe Anleitung zum zweiten oder dritten Mal)
   - *Wiederkehrende Korrektur* (derselbe Fehler zum zweiten Mal)
   - *Berechtigung oder Werkzeug fehlte*
3. **Passende Maßnahme vorschlagen.** Je Ursache die kleinste Maßnahme, die den Eingriff künftig überflüssig macht:
   - Information → ein bis zwei Zeilen in `CLAUDE.md`, mit Begründung. Beispiel: „Den Speicherschlüssel `kunden_v1` nicht umbenennen, bestehende Daten hängen daran.“ Gründe sind das, was nach einer Zusammenfassung des Chats am ehesten verloren geht.
   - Prüfweg → Schritt im projekteigenen verify-Skill oder Aufgabe für `pruefstand`
   - Sollwert → Akzeptanztest, der vor der Korrektur fehlschlägt und danach besteht
   - Wiederkehrender Ablauf → eigener Skill unter `.claude/skills/`
   - Wiederkehrende Korrektur → Lint-Regel, Test oder Hook
   - Berechtigung oder Werkzeug → Vorschlag an den Menschen, nicht selbst einrichten
4. **Konkret formulieren.** Gib zu jeder Maßnahme den fertigen Text oder Test aus, mit Zieldatei. Halte CLAUDE.md knapp: lieber eine Zeile mit Grund als ein Absatz. Bei langen Vorhaben schlage zusätzlich eine `NOTES.md` vor mit Ziel, Entscheidungen samt Gründen, was nicht funktioniert hat und dem nächsten Schritt.
5. **Freigabe einholen.** Frage, welche Maßnahmen übernommen werden. Setze nur die freigegebenen um und zeige danach die geänderten Stellen.

Am Ende eine Zeile: Welche Rückfrage sollte nach diesen Änderungen in der nächsten Sitzung nicht mehr nötig sein?
