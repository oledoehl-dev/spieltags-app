SC Freiburg Spieltags-App V0.8 – Testversion

Vor jedem Wechsel: in der alten App Alle Daten sichern (JSON). Die ZIP vollständig entpacken. Nicht nur index.html kopieren. Daten sind an Browserprofil und Adresse (Origin) gebunden. Neue Adresse oder Installation kann einen separaten Speicher haben. JSON dort importieren und Archiv prüfen. Keine echten Jugendspielerdaten auf öffentlichen Testsystemen verwenden.

Windows: Python 3 installieren, Start-Windows.bat starten, Edge oder Chrome öffnen: http://localhost:8000/index.html. Im Browser-Menü Apps / Diese Website als App installieren (Edge) bzw. Installieren (Chrome). Offline-App bereit abwarten. Server beenden, App erneut öffnen und Testspiel durchführen. Immer dieselbe Adresse und denselben Port verwenden.

Mobil: Für echte PWA-Installation ist eine vertrauenswürdige HTTPS-Adresse nötig. Die gesamten Dateien aus diesem Ordner (index.html, sw.js, manifest.webmanifest, beide PNG-Icons) auf einem statischen HTTPS-Webserver bereitstellen, idealerweise vereinsintern. Keine Daten werden von der App an den Server übertragen; Hosting ist nicht Bestandteil dieses Pakets. HTTP über WLAN-IP ist nur für normalen Browser-Test geeignet, nicht für Service Worker. Selbstsignierte Zertifikate ohne Vertrauen reichen nicht.
iPad/iPhone: HTTPS-Adresse in Safari öffnen, Teilen > Zum Home-Bildschirm > Hinzufügen (ggf. Als Web-App öffnen aktivieren). Vom Home-Bildschirm starten, Offline-App bereit abwarten, JSON importieren, Flugmodus testen.
Android: HTTPS-Adresse in Chrome öffnen, Menü > App installieren / Zum Startbildschirm hinzufügen. Starten, Offline-App bereit abwarten, JSON importieren, Flugmodus testen.

Speicher schützen: Browser um dauerhafte Speicherung bitten; Bewilligung ist nicht garantiert. Regelmäßig JSON extern sichern. Kein Cloud-Sync, keine Verschlüsselung, kein garantierter Schutz gegen Browserdatenlöschung. Nur eine App-Instanz gleichzeitig verwenden. Netzwerkstatus ist Browserindikator, kein Server-Verbindungstest.

Updates: neue Dateien am gleichen HTTPS-Pfad bzw. localhost-Port bereitstellen, Service Worker muss eine neue Cache-Version erhalten. Update prüfen, erst nach Spielabschluss und bei geschlossenen Dialogen installieren. JSON-Download vor Aktivierung extern kontrollieren. Alte Caches bleiben als technische Reserve erhalten, kein automatisches Rollback. Keine Garantie gegen Datenverlust durch Betriebssystem oder Browser. Nicht mitten im Spiel aktualisieren. Bei Wechsel von V0.7.1 per Datei auf localhost unbedingt JSON übertragen.

Gerätetest: Flugmodus, App schließen und neu öffnen, laufende Uhr und Chancen prüfen, Pause und Neustart prüfen, Spiel abschließen, Excel exportieren, JSON sichern und in separatem Testprofil wiederherstellen. Systemzeit während Spiel nicht ändern. Uhrsprungerkennung und verbindliche Mehrtab-Sperre fehlen noch. App ist noch nicht produktiv freigegeben.
