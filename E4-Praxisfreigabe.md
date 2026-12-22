# V0.9.4 E4 – gemeinsamer Praxisabnahmekandidat
Technischer Abschluss für Praxisabnahme, keine endgültige Produktivfreigabe.
Verbindliche Grundlage: Soll-Ist-E4Closure.md und vereinbartes Abschlussverfahren.

- 31: Q-Anzeige in Tabelle und Profil, Sollwert 30 min, QAnzeigeTest.js bestanden. Excel-Q bleibt in bestehender Spalte; doppelte Lexikondefinition entfernt.
- 33: 26 Varianten (13 Kennzahlen × 2 Mindestzeiten, 12 Spielerauswahlen), 1560 Zellvergleiche nach tatsächlicher Neuberechnung ohne Formelcache bestanden. Fehlende Chancenstichprobe nun Gedankenstrich statt Null. 3724 numerische Zellvergleiche bestanden. Native Microsoft-Excel-Bedienung bleibt Praxisprüfung.
- 34: Statistikhandbuch V1.0 Kapitel 1–14 gelesen; Referenz A und B01–B10 gegen tatsächliche App-Funktionen bestanden (HandbuchE4Test.js). Keine Ratings, Lexikon deskriptiv. Spätere Entscheidungen ersetzen ältere Vorschläge (Doppelpass, Teilmannschaften, Rundung). Historische Slots/Positionen bleiben gespeichert; separate Mapping-Versionsnummer nicht nachgewiesen, im Handbuch als offene Detailentscheidung O-01 geführt; keine neue Anforderung. B02/B10 prüfen Rechenlogik bzw. JSON-Roundtrip, nicht Browser-Neustart/Import-UI.
- 1 und 8: vereinbarungsgemäß Praxisprüfung, keine absolute Sicherheit bei unsynchronisierten Geräteuhren.
- 29 bisherige Punkte bleiben anerkannt. 32 technisch nachgewiesen, 2 Praxisprüfungen offen; keine Behauptung vollständiger Praxisfreigabe.
- Zwei Regressionstests A10/A11 prüfen exportierte Kennzahlenschlüssel ohne Q (Q ist bereits separate Exportspalte); Closure-Test verwendet Spaltenname statt festem Index. Keine weiteren Funktionen.
- Vor Installation JSON-Sicherung. Zwei getrennte Browserprofile bzw. Geräte verwenden.
