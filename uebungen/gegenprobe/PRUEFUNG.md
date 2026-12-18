# Abnahme: Vergleich.html und Vergleich-v2.html

Nur fiktive Daten. Die Einrichtung wird einmal je Angebot fällig. Monatspreis mal Laufzeit addieren. Euro und Cent, keine weiteren Kosten. Fehlend ist nicht null. Preise können auch mit Dezimalkomma eingegeben werden. Die Sollwerte bleiben unverändert. Die Pflichtfälle gelten für beide Dateien.

## Pflichtfälle im Normalbetrieb, ohne Fehlersimulation

A: 600 Euro Einrichtung, 40 Euro monatlich. B: 0 Euro Einrichtung, 80 Euro monatlich.

1. „Beispiel zurücksetzen“: 12 Monate. A 1.080 €, B 960 €. B ist um 120 € günstiger.
2. 15 Monate anklicken. A und B je 1.200 €. Kein Sieger.
3. 24 Monate anklicken. A 1.560 €, B 1.920 €. A ist um 360 € günstiger.
4. Bei 24 Monaten den Monatspreis von B komplett löschen. Beide Summen verschwinden. Kein Gewinner, Hinweis zur Eingabe.
5. 80 erneut eintragen. Anzeige wie in Schritt 3, ohne Neuladen.
6. Den Monatspreis von B auf 0 setzen. B kostet tatsächlich 0 € und ist um 1.560 € günstiger.

## Getrennte Demonstration (nur Vergleich.html)

Zurücksetzen, „Fehler simulieren“ einschalten. Monatspreis B löschen. Jetzt bleibt absichtlich B als Sieger stehen. Simulation bei leerem Feld ausschalten: sofort Eingabehinweis und keine Summen. Final zurücksetzen. Die Übung zeigt, warum ein altes Ergebnis nach einer Eingabeänderung gefährlich ist.
