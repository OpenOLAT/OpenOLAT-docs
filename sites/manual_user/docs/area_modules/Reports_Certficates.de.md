# Coaching - Reports: Zertifikate {: #certificate_reports}

Diese Seite beschreibt den Aufbau der Excel-Dateien, die mit der [Reportvorlage "Zertifikate"](../area_modules/Coaching_Reports/index.de.md) erzeugt werden. Jede Datei enthält das Arbeitsblatt "Einzelkurse" und zuletzt das Arbeitsblatt "Zusatzinformationen" mit dem gewählten Zeitraum. Ist das Modul Course Planner aktiv, steht dazwischen das Arbeitsblatt "Produkte". Die Datei enthält die Zertifikate, deren Ausstellungsdatum im gewählten Zeitraum liegt. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

## Arbeitsblatt "Einzelkurse" [:octicons-tag-16:{ title="ab Release 20.0 (OO-8371)" }](https://track.frentix.com/issue/OO-8371) {: #individual_courses}

| Spalte           | Quelle     | Beschreibung                               |
|------------------|------------|--------------------------------------------|
| Zertifikats-ID   | Zertifikat | Eindeutige Nummer des Zertifikats          |
| Kurs             | Kurs       | Titel des Kurses                           |
| Kennzeichen      | Kurs       | Kennzeichen des Kurses                     |
| Benutzerdaten    | Person     | Konfigurierbar in der System-Administration unter `Administration > Customizing > Benutzer:innen-Attribute`, Kontext "Certificates report"; standardmässig Nachname, Vorname und E-Mail-Adresse |
| Start des Kurses | Kurs       | Datum des ersten Besuchs im Kurs           |
| Erfolgsstatus    | Kurs       | "Bestanden", "Nicht bestanden" oder "Undefiniert" |
| Ausgestellt am   | Zertifikat | Ausstellungsdatum des Zertifikats          |
| Gültig bis       | Zertifikat | Ablaufdatum des Zertifikats; leer, wenn keine Gültigkeitsdauer konfiguriert ist |

## Arbeitsblatt "Produkte" [:octicons-tag-16:{ title="ab Release 20.0 (OO-8371)" }](https://track.frentix.com/issue/OO-8371) {: #products}

Das Arbeitsblatt "Produkte" listet die Zertifikate der Kurse, die einem Element im Course Planner zugeordnet sind. Es enthält zusätzlich zu allen Spalten des Arbeitsblatts "Einzelkurse" folgende Spalten am Zeilenanfang:

| Spalte      | Quelle         | Beschreibung                  |
|-------------|----------------|-------------------------------|
| Element     | Course Planner | Titel des Elements           |
| Kennzeichen | Course Planner | Kennzeichen des Elements      |
| Elementtyp  | Course Planner | Titel des Elementtyps         |

Ist ein Kurs mehreren Elementen zugeordnet, werden die Werte in der Zelle mit einem senkrechten Strich getrennt aufgeführt.

[Zum Seitenanfang ^](#certificate_reports)

---

## Weiterführende Informationen {: #further_information}

[Coaching - Reports >](../area_modules/Coaching_Reports/index.de.md)

[Zum Seitenanfang ^](#certificate_reports)
