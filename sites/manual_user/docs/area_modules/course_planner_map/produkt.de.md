# Produkt anlegen und strukturieren {: #product}

!!! warning "Konzeptstudie: mögliche neue Darstellung"
    Diese Seite ist Teil eines Versuchs, wie der visuelle Einstieg in den Course Planner künftig aussehen könnte. Die Inhalte sind bewusst verkürzt. Verbindlich ist die reguläre Handbuchseite [Course Planner](../../Course_Planner/).

Kursplaner:innen legen ein Produkt an und bauen darunter die Struktur aus Elementen auf, zum Beispiel Semester, Module und Kurse. Das Produkt beschreibt, was angeboten wird; eine Durchführung ist der konkrete Durchgang mit Zeitraum, Mitgliedern und Kursen. Jede Durchführung durchläuft die Status "Vorbereitung", "Provisorisch" und "Bestätigt" bis "Beendet" oder "Abgebrochen". Bei den Elementen innerhalb einer Durchführung steht statt "Provisorisch" und "Bestätigt" der Status "Aktiv" zur Wahl. Die Statusabläufe der Durchführung und ihrer Elemente heissen zusammen Durchführungs-Lebenszyklus. [:octicons-tag-16:{ title="ab Release 20.0 (OO-8092)" }](https://track.frentix.com/issue/OO-8092)

Der Durchführungs-Lebenszyklus setzt nur Status und löscht nichts. Darin unterscheidet er sich vom automatischen Kontolebenszyklus, vom Gruppen-Lebenszyklus und vom Kurs-Lebenszyklus: Diese drei führen Konten, Gruppen und Kurse nach Fristen bis zur Löschung, und Systemadministrator:innen stellen sie in der System-Administration unter `Administration > Lebenszyklen` ein. Die Status lassen sich von Hand setzen oder über die [Automatisierung](../Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation): Der [Elementtyp](../../../manual_admin/administration/Modules_Course_Planner.de.md#automation_rules) gibt die Regeln vor, die einzelne Durchführung kann sie überschreiben. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

## Wie setze ich das um?

Im Course Planner den Bereich "Produkte" öffnen und ein Produkt anlegen. Titel und Kennzeichen sind Pflichtfelder, bei eingeschaltetem Modul "Organisationen" auch die Organisation; optional "Absenzmanagement" und Beschreibung ergänzen.

## Vorbedingungen

Systemadministrator:innen haben den Course Planner in der System-Administration eingeschaltet: `Administration > Module > Course Planner`. Das Feld "Organisation" erscheint nur, wenn das Modul "Organisationen" eingeschaltet ist. Das Feld "Absenzmanagement" erscheint nur, wenn die System-Administration das Modul "Termine und Absenzen" eingeschaltet hat:<br>
`Administration > Module > Termine und Absenzen`

## Wo finde ich die Einstellung

`Course Planner > Produkte > Produkt erstellen`

## Zusammenhänge

Das Produkt ist die zentrale Kopiervorlage, auf der die Durchführungen basieren. Strukturierte Produkte bilden Kurse und Lernressourcen in einer Baumstruktur aus Elementen ab.

## Weiterführende Informationen {: #further_information}

[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Course Planner: Anwendungsmap >](../course_planner_map/index.de.md)<br>
[Durchführungen: Einstellungen - Automatisierung >](../Course_Planner_Implementations/Settings/Automation.de.md)<br>
[Course Planner: Produkte >](../Course_Planner_Products.de.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.de.md)<br>
[Modul Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Lebenszyklen: Übersicht >](../../../manual_admin/administration/Life_cycles_-_Administration/index.de.md)

[Zum Seitenanfang ^](#product)
