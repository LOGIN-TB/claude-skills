# Übung: Die Gegenprobe

Claude Code meldet „fertig“. Aber hat Claude es auch ausprobiert? Diese Übung zeigt in zehn Minuten, warum ein Ergebnis erst stimmt, wenn jemand die Gegenprobe gemacht hat, und wie Du Claude dazu bringst, sie selbst zu machen.

Angeregt durch Addy Osmanis Beitrag [How I use Claude Code to build apps](https://x.com/addyosmani/status/2132737146096353512) (Dezember 2026). Eigene deutschsprachige Übung, keine Veröffentlichung von Anthropic oder Addy Osmani.

## Was drin ist

| Datei | Wofür |
|---|---|
| `Vergleich.html` | Angebotsrechner mit eingebauter Fehlersimulation. Läuft offline im Browser, keine Speicherung, keine Netzwerkaufrufe. |
| `Vergleich-v2.html` | Dieselbe Seite, nachdem Claude „aufgeräumt“ hat. Sieht gleich aus. Findest Du den Unterschied? |
| `PRUEFUNG.md` | Sechs Pflichtfälle mit festen Sollwerten |
| `Vorlage.md` | Auftrag und Testfälle für Dein eigenes Projekt |
| `claude-code-gegenprobe.pdf` | Praxisheft, acht Seiten |

Das Praxisheft mit allen zehn Tipps, der Übung und den Skills im Detail: [`claude-code-gegenprobe.pdf`](claude-code-gegenprobe.pdf). Alles zusammen zum Herunterladen: [`gegenprobe-uebung.zip`](https://github.com/LOGIN-TB/claude-skills/releases/download/gegenprobe-v1.0.0/gegenprobe-uebung.zip).

## Stufe 1: Nur mit dem Browser

1. ZIP herunterladen und entpacken, `Vergleich.html` im Browser öffnen.
2. Die sechs Fälle aus `PRUEFUNG.md` der Reihe nach durchklicken und jedes Ergebnis mit dem Soll vergleichen.
3. „Fehler simulieren“ einschalten, den Monatspreis von B löschen. Das alte Ergebnis bleibt stehen, obwohl ein Preis fehlt. So sieht ein Fehler aus, der nur nach einer bestimmten Reihenfolge von Aktionen auftritt.
4. `Vergleich-v2.html` öffnen und dieselben sechs Fälle prüfen. Wie viele bestehen?

## Stufe 2: Claude prüfen lassen

Voraussetzung: eine eingerichtete Claude-Code-Installation. Das Plugin `gegenprobe` installierst Du einmalig:

```
/plugin install gegenprobe --marketplace LOGIN-TB/claude-skills
```

Bei Claude Code vor Version 2.1.275 in zwei Schritten:

```
/plugin marketplace add LOGIN-TB/claude-skills
/plugin install gegenprobe@login-skills
```

Dann im entpackten Übungsordner `claude` starten und nacheinander eingeben:

```
/gegenprobe:zielklar Ich will zwei Angebote vergleichen: einmalige Einrichtung plus Monatspreis, Laufzeiten 12, 15 und 24 Monate. Bei fehlenden Werten darf kein Gewinner erscheinen.
```

```
/gegenprobe:pruefen Prüfe Vergleich-v2.html anhand der sechs Pflichtfälle in PRUEFUNG.md. Ändere nichts.
```

`pruefen` läuft in einem frischen Subagenten, der Deinen bisherigen Chat nicht sieht. Genau das ist gewollt: Die Gegenprobe soll nicht wissen, warum etwas angeblich funktioniert.

Ohne Browser-Werkzeug kann Claude die Seite nicht anklicken. Dann prüft es die Rechenlogik über die Kommandozeile oder führt Dich durch den manuellen Test und markiert alles andere als „nicht geprüft“. In der Claude-Desktop-App mit eingebautem Browser oder mit Claude in Chrome bedient Claude die Seite selbst.

## Stufe 3: Dein eigenes Projekt

| Befehl | Wann | Was passiert |
|---|---|---|
| `/gegenprobe:zielklar` | vor der Umsetzung | macht aus Deiner Idee einen Auftrag mit Grenzen, Rückfragepunkten und Akzeptanztests |
| `/gegenprobe:pruefstand` | einmal je Projekt | prüft, ob Claude Dein Projekt starten, zurücksetzen und bedienen kann, und schlägt einen projekteigenen `verify`-Skill vor |
| `/gegenprobe:pruefen` | nach „fertig“ | unabhängige Gegenprobe gegen feste Sollwerte, ändert nichts |
| `/gegenprobe:nachlese` | am Ende der Sitzung | sammelt, wo Du eingreifen musstest, und schlägt CLAUDE.md-Zeilen, Tests oder Skills vor, damit es beim nächsten Mal ohne Dich geht |

Alle vier laufen nur, wenn Du sie aufrufst. `zielklar` und `pruefen` ändern keine Dateien, `pruefstand` und `nachlese` erst nach Deiner Freigabe. Ein Skill erteilt keine zusätzlichen Rechte. Claude Code kann je nach Tarif Kosten verursachen und überträgt Projektinhalte an den Modellanbieter: nur fiktive Daten verwenden.

Ohne Plugin: Die Ordner unter [`skills/`](../../skills/) einzeln nach `.claude/skills/` in Deinem Projekt kopieren. Dann heißen die Befehle `/zielklar`, `/pruefstand`, `/pruefen` und `/nachlese`.

<details>
<summary>Auflösung zu Version 2</summary>

Fall 6 schlägt fehl. Wer den Monatspreis von B auf 0 setzt, bekommt den Hinweis „Bitte alle Preise eintragen“, obwohl 0 ein gültiger Preis ist. Im Code steht eine gut gemeinte „Plausibilitätsprüfung“: Ein Angebot ohne Monatsbeitrag sei unrealistisch. Die Fälle 1 bis 5 bestehen weiterhin. Wer nach so einer Änderung nur kurz draufschaut, sieht keinen Unterschied. Die Regel dahinter: Leer heißt „noch nicht bekannt“, Null heißt „kostenlos“.

</details>
