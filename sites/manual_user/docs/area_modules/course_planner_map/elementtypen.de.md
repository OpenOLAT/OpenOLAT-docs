# Strukturregeln festlegen (Elementtypen) {: #element_types}

!!! warning "Konzeptstudie: mögliche neue Darstellung"
    Diese Seite ist Teil eines Versuchs, wie der visuelle Einstieg in den Course Planner künftig aussehen könnte. Die Inhalte sind bewusst verkürzt. Verbindlich ist die reguläre Handbuchseite [Course Planner](../../Course_Planner/).

Bevor das erste Bildungsprodukt entsteht, legen Systemadministrator:innen in der System-Administration die Spielregeln fest: Aus welchen Bestandteilen soll ein Lehrgang bestehen, was darf/soll zuoberst stehen, was worin liegen? In OpenOlat heissen diese Regeln "Elementtypen"; sie geben allen späteren Strukturen einen verlässlichen Rahmen.

## Wie setze ich das um?

Öffnen Sie in den Moduleinstellungen des Course Planners das Segment "Elementtypen":

1. Klicken Sie auf einen der beiden Buttons:
    * "Typ für Durchführung erstellen" für die oberste Ebene eines Produkts, z. B. Lehrgang
    * "Typ für Element erstellen" für eine Ebene darunter, z. B. Semester oder Modul
2. Geben Sie Titel und Kennzeichen ein.
3. Legen Sie unter "Unterelemente" fest, ob der Typ weitere Elemente enthalten kann.
4. Wählen Sie unter "Inhalt" eine der Optionen "Kein Inhalt", "Einzelkurs" oder "Kurs-Bundle" (mehrere Kurse).
5. Schalten Sie ein, was Kursplaner:innen bei Elementen dieses Typs brauchen: "Absenzmanagement" (Absenzen der Teilnehmer:innen), "Stundenplan" (Termine aller zugeordneten Kurse) und "Fortschritt" (Lernfortschritt in Lernpfadkursen).

## Vorbedingungen

Der Course Planner muss aktiviert sein. Für das "Absenzmanagement" muss das Modul "Termine und Absenzen" aktiv sein.

## Wo finde ich die Einstellung?

In der System-Administration unter `Administration > Module > Course Planner > Segment "Elementtypen"`

## Zusammenhänge

Elementtypen bestimmen, welche Elemente ein Produkt enthalten darf und ihre Hierarchie (z. B. Lehrgang > Semester > Modul > Kurs). Pro Typ lassen sich Automatisierungsregeln als Vorlage hinterlegen, die einzelne Elemente übernehmen oder überschreiben.

## Weiterführende Informationen {: #further_information}

[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Course Planner: Anwendungsmap >](../course_planner_map/index.de.md)<br>
[Modul Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Course Planner: Produkte >](../Course_Planner_Products.de.md)<br>
[Course Planner: Durchführungen >](../Course_Planner_Implementations/index.de.md)

[Zum Seitenanfang ^](#element_types)
