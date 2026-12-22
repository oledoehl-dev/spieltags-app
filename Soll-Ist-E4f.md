# E4e – Prüfmatrix (rekonstruiert, keine Originalnummerierung)
Originalwortlaut der 34 Beschlüsse konnte nicht abgerufen werden. Die folgende Arbeitsmatrix ist keine formelle Einzelabnahme. B = konkreter Testnachweis für den genannten Teilaspekt; T = teilweise; O = offen.

| Nr. | Prüfaspekt | Status | Nachweis |
|---|---|---|---|
|1|Sieben Statistikbereiche|T|Statistiktests.js, keine vollständige Einzelprüfung|
|2|Neuberechnung aus Rohdaten|T|Statistiktests.js|
|3|Mannschaftszeit Perspektiven|B|GroupTestsE4b.js: 10800 Sekunden extern|
|4|M/P|B|GroupTestsE4d.js: 75%|
|5|M/Q|B|GroupTestsE4d.js: 75%|
|6|Historisch fehlendes Q|B|GroupTestsE11.js: null|
|7|Spielerwechsel|B|GroupTestsE11.js: 2700 Sekunden|
|8|Überschneidungen|T|GroupTestsE4.js; Gerätezeit offen|
|9|Vergleich individueller Quoten|T|GroupTestsE4d.js|
|10|Gastspieler Q=P|B|GroupTestsE11.js: 900 Sekunden|
|11|Historischer Statuswechsel|B|GroupTestsE4e.js: Gast und Kader je 900 s Q; M 450/900 s|
|12|Nominierungen|B|GroupTestsE4d.js: B=2|
|13|Einsätze|B|GroupTestsE4d.js: E=2|
|14|Starts|B|GroupTestsE4d.js: S=2|
|15|Positionszeiten|B|GroupTestsE2.js: IV 1200, ZM 300|
|16|Positionshierarchie|T|Statistiktests.js|
|17|Eindeutige Torbeteiligung|B|GroupTestsE2.js: extended 100|
|18|Doppelpass|B|GroupTestsE4d.js: T=1, PA=1, CE=2|
|19|Summieren vor Division|B|GroupTestsE4d.js: M=1350, P=1800|
|20|Gewichtete PM-Referenz|B|GroupTestsE4d.js: rel=-8/3|
|21|Offensiv/defensiv|B|GroupTestsE2.js: rel=off+def|
|22|On-Off|B|GroupTestsE4d.js: -16, norm90 -24|
|23|Chancen nur vollständig|B|GroupTestsE2.js|
|24|Gleiche Vergleichsstichprobe|B|GroupTestsE4d.js: 450 Sekunden|
|25|Chancenabdeckung je Teilmannschaft|T|GroupTestsE4e.js: Export Rot 100 %, Weiß 0 %; App-Anzeige offen|
|26|Interne Spielidentität|B|GroupTestsE4b.js|
|27|Mannschaft extern als Standard|B|GroupTestsE4b.js: 12 Spiele|
|28|Spieler intern einbezogen|T|Kein neuer unabhängiger Sollwert|
|29|Extern/Intern/Alle|B|GroupTestsE4b.js: 12/2/14 Perspektiven|
|30|Historische Teilmannschafts-ID|T|GroupTestsD1.js, GroupTestsE11.js|
|31|Transparente Bezugsgrößen|T|Excel-Übertragung geprüft|
|32|Sekunden und Rundung|T|Nullanzeige korrigiert, keine vollständige Prüfung|
|33|App/Excel|T|VerifyE4c.py: 3724 numerische Zellen, keine Formelneuberechnung|
|34|Keine Ratings, Handbuchbezug|O|Originalabgleich fehlt|

Neue Quellcodekorrektur: mins(null) zeigt Gedankenstrich statt 0. Neue Sollwerttests und Filtertests in GroupTestsE4d.js. Keine Praxisfreigabe. Weitere Filterkombinationen, historische Statuswechsel und Gerätezeit bleiben offen.

E4e: Positionssummen und kombinierte Teilmannschafts-/Einzelspielfilter zusätzlich geprüft. Gerätezeit, vollständiger Originalabgleich und Praxisfreigabe weiterhin offen.

## E4f – verbindliche Grundlage
Die rekonstruierte Matrix wurde vom Nutzer akzeptiert. Originalabgleich entfällt. App zeigt Chancenabdeckung je Teilmannschaft; Exportinformationen verwenden Mannschaftsperspektiven als Nenner. Zeitwarnung ausdrücklich als mögliche Überschneidung gekennzeichnet. 38 Regressionstestskripte und 3724 numerische Zellvergleiche bestanden. Neue UI nicht im Browser geprüft. Punkte mit T/O bleiben bis zum konkreten Nachweis offen; keine vollständige Freigabe.
