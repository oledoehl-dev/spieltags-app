# E4e – Prüfmatrix (rekonstruiert, keine Originalnummerierung)
Originalwortlaut der 34 Beschlüsse konnte nicht abgerufen werden. Die folgende Arbeitsmatrix ist keine formelle Einzelabnahme. B = konkreter Testnachweis für den genannten Teilaspekt; T = teilweise; O = offen.

| Nr. | Prüfaspekt | Status | Nachweis |
|---|---|---|---|
|1|Sieben Statistikbereiche|T|GroupTestsE4final.js / Sieben Exportansichten vorhanden; drei App-Reiter geprüft, nicht alle Inhalte|
|2|Neuberechnung aus Rohdaten|B|GroupTestsE4final.js / Tor rückgängig: Torzahl sinkt um 1, T=0, M=450 s|
|3|Mannschaftszeit Perspektiven|B|GroupTestsE4b.js: 10800 Sekunden extern|
|4|M/P|B|GroupTestsE4d.js: 75%|
|5|M/Q|B|GroupTestsE4d.js: 75%|
|6|Historisch fehlendes Q|B|GroupTestsE11.js: null|
|7|Spielerwechsel|B|GroupTestsE11.js: 2700 Sekunden|
|8|Überschneidungen|T|GroupTestsE4final.js / Fehlende Wandzeit ergibt keine Intervalle; E4/E4b Pausen und Grenzfälle; Gerätezeit nicht verifiziert|
|9|Vergleich individueller Quoten|T|GroupTestsE4final.js / Individuelle M/P 75 % und 100 %; Abweichung vom Mittel nicht unabhängig geprüft|
|10|Gastspieler Q=P|B|GroupTestsE11.js: 900 Sekunden|
|11|Historischer Statuswechsel|B|GroupTestsE4e.js: Gast und Kader je 900 s Q; M 450/900 s|
|12|Nominierungen|B|GroupTestsE4d.js: B=2|
|13|Einsätze|B|GroupTestsE4d.js: E=2|
|14|Starts|B|GroupTestsE4d.js: S=2|
|15|Positionszeiten|B|GroupTestsE2.js: IV 1200, ZM 300|
|16|Positionshierarchie|T|GroupTestsE4final.js / IV/ZM/ST/TW korrekt gruppiert; tatsächliche Slotzuordnung nicht vollständig geprüft|
|17|Eindeutige Torbeteiligung|B|GroupTestsE2.js: extended 100|
|18|Doppelpass|B|GroupTestsE4d.js: T=1, PA=1, CE=2|
|19|Summieren vor Division|B|GroupTestsE4d.js: M=1350, P=1800|
|20|Gewichtete PM-Referenz|B|GroupTestsE4d.js: rel=-8/3|
|21|Offensiv/defensiv|B|GroupTestsE2.js: rel=off+def|
|22|On-Off|B|GroupTestsE4d.js: -16, norm90 -24|
|23|Chancen nur vollständig|B|GroupTestsE2.js|
|24|Gleiche Vergleichsstichprobe|B|GroupTestsE4d.js: 450 Sekunden|
|25|Chancenabdeckung je Teilmannschaft|B|GroupTestsE4final.js / App-HTML Rot 1/1, Weiß 0/1; Export E4e 100/0 %|
|26|Interne Spielidentität|B|GroupTestsE4b.js|
|27|Mannschaft extern als Standard|B|GroupTestsE4b.js: 12 Spiele|
|28|Spieler intern einbezogen|B|GroupTestsE4final.js / M alle 1350 s, extern 900 s, intern 450 s|
|29|Extern/Intern/Alle|B|GroupTestsE4b.js: 12/2/14 Perspektiven|
|30|Historische Teilmannschafts-ID|B|GroupTestsE4final.js / Umbenennung: Filter historische ID r bleibt wirksam|
|31|Transparente Bezugsgrößen|T|GroupTestsE4final.js / Lexikon M/P/share und historischer Hinweis vorhanden; nicht alle Bezugsgrößen geprüft|
|32|Sekunden und Rundung|B|GroupTestsE4final.js / 749 s→12, 750 s→13, 3×740 s→37, null→Gedankenstrich|
|33|App/Excel|T|GroupTestsE4final.js / 3724 numerische Zellen in 4 Tabellen × 3 Auswahlen; keine vollständige Formelprüfung|
|34|Keine Ratings, Handbuchbezug|T|GroupTestsE4final.js / Lexikon >50 Einträge, Hinweis keine individuelle Leistungsbewertung; vollständiger Handbuchabgleich offen|

Neue Quellcodekorrektur: mins(null) zeigt Gedankenstrich statt 0. Neue Sollwerttests und Filtertests in GroupTestsE4d.js. Keine Praxisfreigabe. Weitere Filterkombinationen, historische Statuswechsel und Gerätezeit bleiben offen.

E4e: Positionssummen und kombinierte Teilmannschafts-/Einzelspielfilter zusätzlich geprüft. Gerätezeit, vollständiger Originalabgleich und Praxisfreigabe weiterhin offen.

## E4f – verbindliche Grundlage
Die rekonstruierte Matrix wurde vom Nutzer akzeptiert. Originalabgleich entfällt. App zeigt Chancenabdeckung je Teilmannschaft; Exportinformationen verwenden Mannschaftsperspektiven als Nenner. Zeitwarnung ausdrücklich als mögliche Überschneidung gekennzeichnet. 38 Regressionstestskripte und 3724 numerische Zellvergleiche bestanden. Neue UI nicht im Browser geprüft. Punkte mit T/O bleiben bis zum konkreten Nachweis offen; keine vollständige Freigabe.

## Abschlussprüfung
38 Regressionen und neues Skript bestanden, 3724 Zellwerte bestanden. 27 B, 7 T. Kein Quellcode geändert. Keine technische Vollfreigabe.

## Ergänzende Abschlussprüfung
Punkt 9: B – unabhängiger Sollwert 75 − 625/9 Prozentpunkte, Roh-Export bestätigt.
Punkt 16: B – Fehler 3-5-2 (fünfter Mittelfeldslot undefiniert) korrigiert, 45 Formationen auf Slotanzahl, gültige Positionen und TW-Anzahl geprüft. Historische bereits gespeicherte Zuordnungen bleiben unverändert.
Punkt 1: T – drei Ansichten mit konkreten Inhalten geprüft, nicht alle Inhalte.
Punkt 8: T – synthetische Pausen, Grenzberührung und Überlappung sowie Unsicherheitshinweis geprüft; keine echte Gerätezeitsynchronisierung.
Punkt 31: T – M/P/Q und PM-Stichprobe unabhängig bestätigt; Q nicht direkt in App angezeigt.
Punkt 33: T – 3724 numerische Zellen bestätigt, interaktive Excel-Formeln nicht vollständig ausgewertet.
Punkt 34: T – Handbuch gelesen; dort Mapping-Version historisch vorgesehen, nicht vollständig nachgewiesen; ältere Vorschläge zur Torbeteiligung durch spätere Beschlüsse überholt. Kein vollständiger Handbuchabgleich.
Keine technische Vollfreigabe.
