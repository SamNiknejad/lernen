# Lernpfad – Leben in Deutschland (Niedersachsen)

Mobile Lernwebsite mit 310 Fragen: 300 allgemeine Fragen und 10 Landesfragen für Niedersachsen. Unabhängiges Lernangebot, keine offizielle BAMF-Anwendung.

## Start und GitHub Pages

1. `index.html`, `import.py` und `README.md` in dein Repository hochladen. Für die Website allein genügt `index.html`.
2. Falls vorhanden, die alte `original_import.py` und die alte HTML-Datei sowie früher importierte Drittanbieter-Kataloge aus dem Repository entfernen. Bereits veröffentlichte Dateien können weiterhin in der Git-Historie stehen.
3. Unter **Settings → Pages → Build and deployment** `Deploy from a branch`, `main` und `/ (root)` auswählen und speichern.
4. Die von GitHub angezeigte Website-URL öffnen. Beim ersten Start ist eine Internetverbindung erforderlich. Die App lädt den Fragenkatalog selbständig.

## Lernfunktionen

- Sieben Pakete mit jeweils 40 Fragen; ein letztes Paket mit 30 Fragen (20 allgemeine + 10 Niedersachsen).
- Fortschrittsanzeige je Paket und insgesamt. Fehler werden in weiteren Runden wiederholt, bis alle Fragen richtig sind. Abgeschlossene Pakete sind grün.
- Lokale Speicherung nach jeder Antwort; Export, Import und Zurücksetzen des Lernstands.
- Der Lernstand bleibt beim Aktualisieren der App unter derselben Website-Adresse im selben Browser normalerweise erhalten, sofern er aus dem bisherigen GitHub-Katalog stammt. Kein geräteübergreifender Abgleich. Browserdaten können gelöscht werden.
- Bilder werden online geladen. Es handelt sich nicht um eine vollständig offline installierbare App.

## Datenquelle

Die App verwendet ausschließlich den öffentlichen [BAMF-LiD-Datensatz von YehorAltshuler](https://github.com/YehorAltshuler/bamf-lid-dataset). Sie lädt die [JSON-Datei](https://raw.githubusercontent.com/YehorAltshuler/bamf-lid-dataset/main/data/published/questions.json) und filtert die 310 relevanten Fragen nach stabilen IDs. Die Reihenfolge der vier Antworten und der Fragetext bleiben unverändert. Der Datensatz enthält laut Dokumentation insgesamt 460 Fragen. Das Schema und die Niedersachsen-Einträge wurden anhand der veröffentlichten Quelle geprüft. Ein automatischer Abgleich aller Texte mit dem amtlichen Katalog erfolgt nicht.

Die vorherige private Lernplattform ist keine Datenquelle mehr. Die App lädt keine eigenen Erklärungen dieser Plattform.

Amtliche Referenz: [Einbürgerungstestverordnung, Anlage 1](https://www.gesetze-im-internet.de/einbtestv/anlage_1.html).

## Optionaler manueller Import

Nicht für GitHub Pages erforderlich. Python 3 installieren, im Projektordner ausführen:

```sh
python import.py
```

Falls nötig `python3` statt `python` verwenden. Das Skript benötigt keine Zusatzpakete. Es lädt die JSON-Datei, prüft die Vollständigkeit, eindeutige IDs, Antwortschlüssel und Bildpfade und erzeugt `fragen-ni.json`. Diese Datei in der App über **Einstellungen → GitHub-Fragenkatalog / JSON importieren** auswählen. Auch die unveränderte vollständige `questions.json` lässt sich importieren.

Alternativ, wenn die Datei bereits lokal vorliegt:

```sh
python import.py --input questions.json
```

Die Bilder bleiben externe GitHub-Referenzen. Das Importprogramm wird nicht auf GitHub Pages ausgeführt; dort werden nur statische Dateien bereitgestellt.

## Hinweise zu Rechten und Datenschutz

- Der Datensatz ist öffentlich abrufbar; eine ausdrückliche Lizenz war im Repository bei der Prüfung nicht erkennbar. Öffentliche Abrufbarkeit ersetzt keine Nutzungserlaubnis. Vor öffentlicher Bereitstellung Rechte an der Datenbank und den Bildern klären. Keine Lizenz für fremde Inhalte wird durch diese README erteilt.
- Die App ist keine Rechtsberatung und keine amtliche Veröffentlichung. Die angegebene Quellenangabe ersetzt keine gegebenenfalls erforderliche Erlaubnis.
- Lernstände werden lokal im Browser gespeichert. Für Katalog und Bilder stellt der Browser Verbindungen zu GitHub her. Keine Anmeldung oder eigene Analyse-Software eingebaut. GitHub kann als Hostinganbieter technische Zugriffsdaten verarbeiten. Je nach Betrieb sind rechtliche Pflichtangaben zu ergänzen.
- Die HTML-Datei enthält `noindex, nofollow` als Hinweis für Suchmaschinen. Das ist kein Zugriffsschutz; eine GitHub-Pages-Website bleibt öffentlich erreichbar.
- Der Live-Download war in der Erstellungsumgebung nicht ausführbar. Die Datenvalidierung und Lernlogik wurden mit synthetischen Testdaten geprüft; bitte beim ersten Aufruf die tatsächliche Ladefunktion und Bilder kontrollieren.
