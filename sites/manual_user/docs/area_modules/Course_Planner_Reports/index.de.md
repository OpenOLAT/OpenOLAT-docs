# Course Planner: Reports [:octicons-tag-16:{ title="ab Release 20.3 (OO-9209)" }](https://track.frentix.com/issue/OO-9209) {: #reports}

Der Course Planner bietet im Bereich "Reports" vorgefertigte Auswertungen zu den Buchungsaufträgen Ihrer Produkte und Durchführungen. Damit erhalten Sie auf einen Klick einen Überblick über eingegangene Buchungen, ohne die Daten manuell zusammenstellen zu müssen. Die erzeugten Excel-Dateien eignen sich zum Beispiel für die Übergabe an eine externe Rechnungsstellung oder für die interne Auswertung.

Sie öffnen den Bereich auf der Einstiegsseite des Course Planners über den Button "Reports" in der Gruppe "Steuerung":<br>
`Course Planner > Reports`

Folgende Rollen können Reports erstellen:

- Administrator:in
- Kursplaner:in
- Produktbesitzer:in (für die eigenen Produkte)
- Principal

!!! info "Wichtig"
    Die Reports beziehen sich jeweils auf die Organisation der ausführenden Person und sind damit nicht organisationsübergreifend.

![Der Button Reports in der Gruppe Steuerung der Einstiegsseite des Course Planners öffnet die Reportvorlagen](../assets/course_planner_reports1_v4_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }

Unter "Reportvorlagen" steht die Vorlage "Buchungsaufträge" zur Verfügung. Ein Klick auf den Pfeil in der Spalte "Ausführen" öffnet die Parameter des Reports. Dort wählen Sie unter "Buchungsdatum" den Zeitraum und erzeugen mit "Report ausführen" eine Excel-Datei mit den aktuellen Daten.

![Die Spalte Ausführen mit dem Pfeil, der die Reportvorlage Buchungsaufträge ausführt, hervorgehoben](../assets/course_planner_reports2_v2_de.png){ class="shadow lightbox" title="Bereich Reports des Course Planners · 2026.12.15" }

Die erstellten Excel-Dateien stehen im Bereich "Generierter Report", nach Monaten gegliedert. Bei jeder Datei steht, wie viele Tage sie noch aufbewahrt wird. Mit "Info", "Kopieren nach", "Löschen" und "Herunterladen" bearbeiten Sie die Datei.

![Der Bereich Generierter Report mit einer Excel-Datei, ihrer verbleibenden Aufbewahrung und den Aktionen Info, Kopieren nach, Löschen und Herunterladen, hervorgehoben](../assets/course_planner_reports3_v2_de.png){ class="shadow lightbox" title="Bereich Reports des Course Planners · 2026.12.15" }


!!! note "Hinweis"

    Haben Sie bereits eine Durchführung gewählt, können Sie auch dort nach dem gleichen Vorgehen Reports erstellen. Sie finden sie dort unter dem [Tab Reports](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md#tab_reports). Die Reports beziehen sich dort dann nur auf die gewählte Durchführung. Auch jedes geöffnete [Produkt](../../../manual_user/area_modules/Course_Planner_Products.de.md) enthält einen Tab "Reports"; die Reports beziehen sich dort nur auf das gewählte Produkt und seine Durchführungen.

## Inhalt des Buchungsberichts [:octicons-tag-16:{ title="ab Release 20.3.2 (OO-9476)" }](https://track.frentix.com/issue/OO-9476) {: #inhalt_buchungsbericht}

Der Report Buchungsaufträge enthält die Buchungsaufträge aller Angebotsarten. Der erzeugte Excel-Export ist in mehrere Arbeitsblätter gegliedert:

- Arbeitsblatt "Alle": sämtliche Buchungen des gewählten Zeitraums, unabhängig von der Angebotsart.
- Ein zusätzliches Arbeitsblatt pro Angebotsart in fester Reihenfolge, zum Beispiel "Rechnung", "Zugangscode", "Frei verfuegbar".
- Zuletzt das Arbeitsblatt "Zusatzinformationen": woher die Datei stammt, wer sie wann exportiert hat und welcher Zeitraum gewählt war. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10118)" }](https://track.frentix.com/issue/OO-10118)

Felder, die nur bei bestimmten Angebotsarten zutreffen (zum Beispiel die Rechnungsadresse bei Rechnungsbuchungen), bleiben bei Buchungen anderer Angebotsarten leer.

Die Spalten, die Reihenfolge der Arbeitsblätter und die Sortierung der Zeilen zeigt die Seite [Reports: Buchungsaufträge](../../area_modules/Reports_BookingOrders.de.md).


[Zum Seitenanfang ^](#reports)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Durchführungen: Reports >](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md)<br>
[Course Planner: Produkte >](../../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Reports: Buchungsaufträge >](../../../manual_user/area_modules/Reports_BookingOrders.de.md)

**Weiterführend**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Course Planner: Übersicht >](../../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Termine >](../../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Course_Planner.de.md)

[Zum Seitenanfang ^](#reports)
