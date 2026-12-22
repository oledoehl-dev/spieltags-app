# E4 – Soll-Ist-Matrix der dokumentierten Restanforderungen

| Soll | Ist | Nachweis / Grenze |
|---|---|---|
| Historische Bearbeitung interner Duelle | Teilweise | commitLog prüft Gegenperspektive; UI nicht getestet |
| Validierung zweier Perspektiven bei Import/Merge | Teilweise | validateInternal, GroupTestsE4; Einzelperspektiven bleiben zulässig |
| Pausen bei Überschneidungen | Implementiert | GroupTestsE4: 900 Sekunden, Pause ausgeschlossen |
| Abweichende Geräteuhren | Offen | Keine Synchronisationsgrundlage |
| Kennzeichnung vor Anpfiff | Offen | E3-Verknüpfung nach Abschluss |
| Verwaiste Perspektiven | Offen | Keine automatische Rekonstruktion |
| Warnungen im Merge und Export | Offen | Nicht ergänzt |
| Spieltagsübersicht intern/extern | Offen | Bisherige Perspektivenzählung |
| Historische Q-Sonderfälle | Offen | E1.1-Näherung unverändert |
| App-Excel-Zellwertvergleich | Offen | Bestehende Exportskripte bestanden, kein vollständiger Zellvergleich |
| 34 Originalentscheidungen einzeln | Offen | Originalwortlaut nicht vollständig abgeglichen |
| Regression | Bestanden | 34 bisherige Skripte und ein neues Skript |
| Browser/Praxis | Offen | Keine reale Geräteprüfung |
