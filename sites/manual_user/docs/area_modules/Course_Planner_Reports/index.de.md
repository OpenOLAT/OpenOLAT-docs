# Course Planner: Reports [:octicons-tag-16:{ title="ab Release 20.3 (OO-9209)" }](https://track.frentix.com/issue/OO-9209) {: #reports}

Der Course Planner bietet im Bereich "Reports" vorgefertigte Auswertungen zu den Buchungsaufträgen Ihrer Produkte und Durchführungen. Die erzeugten Excel-Dateien eignen sich zum Beispiel für die Übergabe an eine externe Rechnungsstellung oder für die interne Auswertung.

Sie öffnen den Bereich auf der Einstiegsseite des Course Planners über den Button "Reports" in der Gruppe "Steuerung":<br>
`Course Planner > Reports`

![Der Button Reports in der Gruppe Steuerung der Einstiegsseite des Course Planners öffnet die Reportvorlagen](../assets/course_planner_reports1_v4_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }

Folgende Rollen können Reports erstellen:

- Administrator:in
- Kursplaner:in
- Produktbesitzer:in (für die eigenen Produkte)
- Principal

!!! info "Wichtig"
    Die Reports beziehen sich jeweils auf die Organisation der ausführenden Person.

Unter "Reportvorlagen" steht die Vorlage "Buchungsaufträge" zur Verfügung. So erzeugen Sie einen Report:

1. Öffnen Sie `Course Planner > Reports`.
2. Klicken Sie in der Tabelle "Reportvorlagen" auf den Namen "Buchungsaufträge" oder auf das Symbol "Report generieren" in der Spalte "Ausführen". Der Dialog mit den Parametern öffnet sich.
3. Wählen Sie den Zeitraum, wie im Abschnitt [Parameter wählen](#parameters) beschrieben, und klicken Sie auf "Report ausführen". [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
4. OpenOlat erzeugt den Report als Excel-Datei mit den aktuellen Daten im Hintergrund und listet ihn im Bereich "Generierter Report" auf.
5. Klicken Sie beim erzeugten Report auf "Herunterladen".

![In der Tabelle Reportvorlagen ist die Spalte Ausführen hervorgehoben; ihr Symbol öffnet für die Vorlage Buchungsaufträge den Dialog mit den Parametern](../assets/course_planner_reports2_v2_de.png){ class="shadow lightbox" title="Bereich Reports des Course Planners · 2026.12.15" }

Die erstellten Excel-Dateien stehen im Bereich "Generierter Report", nach Monaten gegliedert. Jede Datei steht 10 Tage zum Herunterladen bereit, die verbleibenden Tage stehen bei der Datei. Mit "Info", "Kopieren nach", "Löschen" und "Herunterladen" bearbeiten Sie die Datei.

--8<-- "sites/manual_user/snippets/reports_title_info.de.md"

![Der Bereich Generierter Report mit einer Excel-Datei, ihrer verbleibenden Aufbewahrung und den Aktionen Info, Kopieren nach, Löschen und Herunterladen, hervorgehoben](../assets/course_planner_reports3_v2_de.png){ class="shadow lightbox" title="Bereich Reports des Course Planners · 2026.12.15" }

!!! note "Hinweis"
    Haben Sie bereits eine Durchführung gewählt, können Sie auch dort nach dem gleichen Vorgehen Reports erstellen. Sie finden sie dort unter dem [Tab Reports](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md#tab_reports). Die Reports beziehen sich dort dann nur auf die gewählte Durchführung. Auch jedes geöffnete [Produkt](../../../manual_user/area_modules/Course_Planner_Products.de.md) enthält einen Tab "Reports"; die Reports beziehen sich dort nur auf das gewählte Produkt und seine Durchführungen.

Die Reports lassen sich auch über die REST-API starten: von den Rollen oben mit ihren eigenen Rechten und von Konten externer Systeme, die Systemadministrator:innen dafür freigeben. Ein solches Konto erhält die Daten aller Produkte und Zertifikatsprogramme des gesamten Systems. Ein Report, den ein externes System so erzeugt, steht nur diesem System zur Verfügung; der Bereich "Generierter Report" zeigt die Reports, die in der Oberfläche erzeugt wurden. Mehr dazu: [Modul Course Planner, Segment "Reports über REST"](../../../manual_admin/administration/Modules_Course_Planner.de.md#tab_reports_rest) [:octicons-tag-16:{ title="ab Release 21.2 (OO-10065)" }](https://track.frentix.com/issue/OO-10065){:target="_blank"}

[Zum Seitenanfang ^](#reports)

---

## Parameter wählen [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"} {: #parameters}

Im Dialog mit den Parametern legen Sie fest, welche Buchungen der Report umfasst. Unter "Buchungsdatum" wählen Sie auf einer von drei Karten den Zeitraum, in dem das Auftragsdatum der Buchungen liegt. Vorgewählt sind "Relativ zu heute" und "Letzte 4 Wochen".

--8<-- "sites/manual_user/snippets/reports_period.de.md"

--8<-- "sites/manual_user/snippets/reports_changed_since.de.md"

Was die Spalte "Letzte Änderung" enthält, beschreibt [Reports: Buchungsaufträge](../Reports_BookingOrders.de.md#columns).

??? note "Sie suchen einen Report für einen festen Zeitraum?"
    Den Zeitraum wählen Sie in der Vorlage "Buchungsaufträge" im Dialog mit den Parametern. So erhalten Sie diese Reports:

    | Report | Parameter |
    |--------|-----------|
    | Alle Buchungsaufträge | "Alle" |
    | Alle Buchungsaufträge - dieses Geschäftsjahr | "Bestimmter Zeitraum" > "Geschäftsjahr" > "Aktuelles Jahr" |
    | Alle Buchungsaufträge - letztes Geschäftsjahr | "Bestimmter Zeitraum" > "Geschäftsjahr" > "Letztes Jahr" |
    | Neue Buchungsaufträge - letzte 7 Tage | "Relativ zu heute" > "Letzte 7 Tage" |
    | Neue Buchungsaufträge - letzte 4 Wochen | "Relativ zu heute" > "Letzte 4 Wochen" |
    | Neue Buchungsaufträge - letzte 12 Monate | "Relativ zu heute" > "Letzte 12 Monate" |

[Zum Seitenanfang ^](#reports)

---

## Inhalt des Buchungsberichts [:octicons-tag-16:{ title="ab Release 20.3.2 (OO-9476)" }](https://track.frentix.com/issue/OO-9476) {: #inhalt_buchungsbericht}

Der Report Buchungsaufträge enthält die Buchungsaufträge aller Angebotsarten, im Arbeitsblatt "Alle" und je Angebotsart in einem eigenen Arbeitsblatt. Welche Arbeitsblätter und Spalten die Datei hat, was das Arbeitsblatt "Zusatzinformationen" festhält und wie die Zeilen sortiert sind, beschreibt die Seite [Reports: Buchungsaufträge](../Reports_BookingOrders.de.md#file_structure).

[Zum Seitenanfang ^](#reports)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Durchführungen: Reports >](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md)<br>
[Course Planner: Produkte >](../../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Modul Zeitabschnitte (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Time_Period.de.md)<br>
[Reports: Buchungsaufträge >](../../../manual_user/area_modules/Reports_BookingOrders.de.md)

**Weiterführend**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Course Planner: Übersicht >](../../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Termine >](../../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)

[Zum Seitenanfang ^](#reports)
