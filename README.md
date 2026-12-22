# Leonida Guide – inoffizieller GTA-6-Guide als Android-App

Inoffizieller, nicht-kommerzieller Fan-Guide zu GTA 6 mit Story-Missionen, 100 %-Checkliste,
Nebenmissionen, Sammelobjekten, Fahrzeugen, Waffen, Ausrüstung, Cheats, Geld-Tipps und einer schematischen Karte.
Nicht verbunden mit Rockstar Games oder Take-Two Interactive. Alle Texte sind eigene Zusammenfassungen öffentlicher Quellen.
Bilder und Videos der Quellseiten sind nur verlinkt.

| Start | Eintrag | Karte |
|---|---|---|
| ![](docs/1-start.png) | ![](docs/3-detail.png) | ![](docs/6-karte.png) |

## Installation
`LeonidaGuide.apk` aufs Handy laden, öffnen und „Installation aus unbekannten Quellen“ erlauben.

## Funktionen
- Schlagwortsuche mit Synonymen (z. B. „Auto“ findet Fahrzeuge, „Sniper“ findet Scharfschützengewehre), Umlaute egal
- Abhak-Checkliste mit Fortschritt pro Kategorie und Gesamt-100-%-Anzeige (wird auf dem Handy gespeichert)
- Spoiler-Schutz: Inhalte späterer Kapitel bleiben verschwommen, bis man sie antippt
- Unsichere oder widersprüchliche Angaben sind gelb markiert
- Online-Update der Daten aus `guide-data.json` in diesem Repo (Einstellungen → „Jetzt nach Updates suchen“)

## Daten aktualisieren
1. Inhalte in `data/part_core.py` bzw. `data/part_hundred.py` ändern.
2. Versionsnummer erhöhen und Daten erzeugen:
   `cd data && python3 build.py 2 https://raw.githubusercontent.com/Coolsurfin/leonida-guide/main/guide-data.json`
3. Committen und pushen. Die App lädt die neue `guide-data.json` beim nächsten Start.

> Das Online-Update funktioniert nur, wenn die Datei ohne Anmeldung abrufbar ist, also wenn dieses Repo **öffentlich** ist.

## Selbst bauen
Benötigt: JDK 17+, Android SDK (Platform 35), Gradle 8.14. Dann `gradle assembleDebug`.
Die GitHub Action `.github/workflows/build-apk.yml` baut die APK bei jedem Push automatisch (Download unter „Actions“ → „Artifacts“).
