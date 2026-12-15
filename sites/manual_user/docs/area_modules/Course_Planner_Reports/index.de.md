# Course Planner: Reports [:octicons-tag-16:{ title="ab Release 20.3 (OO-9209)" }](https://track.frentix.com/issue/OO-9209) {: #reports}

Der Course Planner bietet im Bereich "Reports" vorgefertigte Auswertungen zu den Buchungsaufträgen Ihrer Produkte und Durchführungen. Die erzeugten Excel-Dateien eignen sich zum Beispiel für die Übergabe an eine externe Rechnungsstellung oder für die interne Auswertung.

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

Unter "Reportvorlagen" steht die Vorlage "Buchungsaufträge" zur Verfügung. So erzeugen Sie einen Report:

1. Öffnen Sie `Course Planner > Reports`.
2. Klicken Sie in der Tabelle "Reportvorlagen" auf den Namen "Buchungsaufträge" oder auf das Symbol "Report generieren" in der Spalte "Ausführen". Der Dialog mit den Parametern öffnet sich.
3. Wählen Sie den Zeitraum, wie im Abschnitt [Parameter wählen](#parameters) beschrieben, und klicken Sie auf "Report ausführen". [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
4. OpenOlat erzeugt den Report als Excel-Datei mit den aktuellen Daten im Hintergrund und listet ihn im Bereich "Generierter Report" auf.
5. Klicken Sie beim erzeugten Report auf "Herunterladen".

![In der Tabelle Reportvorlagen ist die Spalte Ausführen hervorgehoben; ihr Symbol öffnet für die Vorlage Buchungsaufträge den Dialog mit den Parametern](../assets/course_planner_reports2_v2_de.png){ class="shadow lightbox" title="Bereich Reports des Course Planners · 2026.12.15" }

Die erstellten Excel-Dateien stehen im Bereich "Generierter Report", nach Monaten gegliedert. Jede Datei steht 10 Tage zum Herunterladen bereit, die verbleibenden Tage stehen bei der Datei. Mit "Info", "Kopieren nach", "Löschen" und "Herunterladen" bearbeiten Sie die Datei. Der Titel jedes Reports nennt den gewählten Zeitraum, etwa "Buchungsaufträge - Letzte 4 Wochen", mit "Nur Änderungen seit" zusätzlich "geändert seit" und das Datum. Ein Klick auf "Info" öffnet die Metadaten des Reports. Dort zeigt die Zeile "Parameter" die gewählten Parameter, bei einem begrenzten Zeitraum mit Von- und Bis-Datum. Das Arbeitsblatt "Zusatzinformationen" der Excel-Datei hält den Zeitraum ebenfalls fest. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

![Der Bereich Generierter Report mit einer Excel-Datei, ihrer verbleibenden Aufbewahrung und den Aktionen Info, Kopieren nach, Löschen und Herunterladen, hervorgehoben](../assets/course_planner_reports3_v2_de.png){ class="shadow lightbox" title="Bereich Reports des Course Planners · 2026.12.15" }

!!! note "Hinweis"
    Haben Sie bereits eine Durchführung gewählt, können Sie auch dort nach dem gleichen Vorgehen Reports erstellen. Sie finden sie dort unter dem [Tab Reports](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md#tab_reports). Die Reports beziehen sich dort dann nur auf die gewählte Durchführung. Auch jedes geöffnete [Produkt](../../../manual_user/area_modules/Course_Planner_Products.de.md) enthält einen Tab "Reports"; die Reports beziehen sich dort nur auf das gewählte Produkt und seine Durchführungen.

[Zum Seitenanfang ^](#reports)

---

## Parameter wählen [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"} {: #parameters}

Im Dialog mit den Parametern legen Sie fest, welche Buchungen der Report umfasst. Unter "Buchungsdatum" wählen Sie den Zeitraum, in dem das Auftragsdatum der Buchungen liegt. Vorgewählt sind "Relativ zu heute" und "Letzte 4 Wochen".

| Karte | Zeitraum des Reports |
|-------|----------------------|
| Relativ zu heute | Die letzten Tage, Wochen oder Monate bis heute: "Letzte 7 Tage", "Letzte 4 Wochen", "Letzte 6 Monate", "Letzte 12 Monate" oder "Letzte 24 Monate". |
| Bestimmter Zeitraum | Unter "Zeitraum" wählen Sie "Benutzerdefiniert" mit eigenem Von- und Bis-Datum, "Zeitabschnitt" mit einem der angelegten Zeitabschnitte, etwa einem Semester, oder "Geschäftsjahr" mit "Aktuelles Jahr", "Letztes Jahr" oder "Letzte 2 Jahre". "Aktuelles Jahr" umfasst das ganze laufende Geschäftsjahr, "Letztes Jahr" das Geschäftsjahr davor, "Letzte 2 Jahre" die zwei Geschäftsjahre davor ohne das laufende. Bei Zeitabschnitt und Geschäftsjahr zeigt "Von / Bis" die Daten an, die der Report verwendet. |
| Alle | Alle Buchungen, unabhängig vom Buchungsdatum. |

Die Auswahl "Zeitabschnitt" erscheint nur, wenn das [Modul Zeitabschnitte](../../../manual_admin/administration/Modules_Time_Period.de.md) eingeschaltet ist und mindestens ein Zeitabschnitt angelegt ist.

!!! info "Kontakt"
    Das Geschäftsjahr beginnt am 1. Januar, sofern für Ihre OpenOlat-Instanz kein anderer Beginn eingerichtet ist. Der Beginn ist Teil der Serverkonfiguration und gilt nach einer Änderung erst ab dem nächsten Neustart. Für eine Änderung wenden Sie sich an Ihre Organisation.

![Ein Klick auf eine Reportvorlage öffnet den Dialog mit den drei Karten für den Zeitraum; der erzeugte Report nennt die Parameter im Titel, unter Info und im Arbeitsblatt Zusatzinformationen](../assets/reports_parameters_v1_de.svg){ class="lightbox" title="Vom Klick zum Report · 2026.12.15" }

Unter "Weitere Einschränkungen" wählen Sie bei "Nur Änderungen seit" ein Datum. Damit holen Sie etwa für die Rechnungsstellung nur die Buchungen, die seit dem letzten Export dazugekommen sind oder sich geändert haben. Der Report enthält dann nur Buchungen, die an diesem Datum oder danach erstellt, geändert oder storniert wurden. Als Änderung zählt auch eine geänderte Rechnungsadresse oder eine Änderung an den Benutzerdaten der Person; massgebend ist die Spalte "Letzte Änderung", siehe [Reports: Buchungsaufträge](../Reports_BookingOrders.de.md#columns). Das Datum darf nicht in der Zukunft liegen.

![Der Dialog mit den Parametern des Buchungsreports: gewählt ist Bestimmter Zeitraum mit Geschäftsjahr, darunter Weitere Einschränkungen mit dem Feld Nur Änderungen seit](../assets/course_planner_reports_parameters_v1_de.png){ class="shadow lightbox" title="Dialog mit den Parametern des Buchungsreports · 2026.12.15" }

Der Filter "Nur Änderungen seit" gilt zusätzlich zum Zeitraum: Eine Buchung erscheint nur, wenn ihr Auftragsdatum im Zeitraum liegt und sie seit dem Datum geändert wurde. Brauchen Sie alle Änderungen seit einem Datum, gleich wann gebucht wurde, wählen Sie die Karte "Alle".

![Mit Letzte 4 Wochen und Nur Änderungen seit steht nur die im Zeitraum gebuchte und danach geänderte Buchung im Report, eine ältere, kürzlich stornierte Buchung nur mit Alle](../assets/reports_parameters_changed_since_v1_de.svg){ class="lightbox" title="Zeitraum und Nur Änderungen seit · 2026.12.15" }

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
[Modul Zeitabschnitte (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Time_Period.de.md)<br>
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
