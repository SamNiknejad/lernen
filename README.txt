LERNPFAD – LEBEN IN DEUTSCHLAND / NIEDERSACHSEN

1. Schnellstart: lernapp.html in Chrome, Firefox oder Safari öffnen.
   Beim ersten Start lädt die App den BAMF-Datensatz aus dem Internet.
   Die 310 Fragen und Lösungen sind in acht Lernpaketen organisiert.
   Wortlaut und Antwortreihenfolge können von lebenindeutschlandtest.eu abweichen.
   Die Datenquelle ist https://github.com/YehorAltshuler/bamf-lid-dataset
   Fragenbilder werden bei diesem Modus online geladen.

2. Exakter Originalkatalog (optional): Python 3 installieren und im entpackten
   Ordner den Befehl ausführen:
      python original_import.py
   Auf manchen Systemen heißt der Befehl python3.
   Der Import liest die 11 Katalogseiten der gewünschten Website, überprüft die
   Anzahl und die Lösungsmarkierungen und erstellt lernapp-original.html und
   originalfragen.json. Die fertige HTML-Datei enthält auch die Bilder.
   Dieser Import ist in der Erstellungsumgebung nicht gegen die Live-Seite
   ausführbar gewesen. Falls die Website ihre Struktur ändert oder Zugriffe
   blockiert, bricht das Skript mit einer Meldung ab.
   Alternativ kann originalfragen.json über Einstellungen importiert werden.

3. Fortschritt: Die App speichert nach jeder Antwort lokal im Browser.
   Öffne immer dieselbe HTML-Datei im selben Browser. Kein privater Modus.
   Unter Einstellungen kannst du deinen Lernstand exportieren/importieren.
   Browserdaten löschen oder Gerätewechsel kann den Fortschritt entfernen.
   Auf iOS unterstützen Dateivorschauen nicht immer JavaScript oder localStorage.
   Für zuverlässige mobile Nutzung die HTML-Datei auf einem statischen Webserver
   bereitstellen (z.B. GitHub Pages) und die URL im Browser öffnen.

4. Pakete: 7 x 40 Fragen + 1 x 30 Fragen (20 allgemeine + 10 Niedersachsen).
   Fehler werden am Ende jeder Runde wiederholt. Erst wenn alle Fragen eines
   Pakets richtig beantwortet wurden, ist das nächste Paket freigeschaltet.

Nicht amtliche Lernapp. Fragenquelle: BAMF bzw. lebenindeutschlandtest.eu.
