# Course Planner: Termine [:octicons-tag-16:{ title="ab Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #events}


![Der Weg zu den Terminen: der Eintrag Course Planner in der Hauptnavigation und der Button Termine, beide hervorgehoben](assets/course_planner_events_access_v4_de.png){ class="shadow lightbox" title="Startseite des Course Planners" }

## Um welche Termine geht es im Course Planner? {: #type_of_events}

Im Course Planner sehen und planen Sie die Termine Ihrer Durchführungen, zum Beispiel die Kurstage eines Moduls. Termine aus anderen Bereichen, etwa aus Projekten, erscheinen hier nicht.

[zum Seitenanfang ^](#events)

---


## Wo sehe ich Termine? {: #display_events}

### Auswahl aktueller Termine [:octicons-tag-16:{ title="ab Release 20.0 (OO-8067)" }](https://track.frentix.com/issue/OO-8067){:target="_blank"}

Die Termine der laufenden Woche sehen Sie auf der Startseite des Course Planners im Widget "Termine".

![Eintrag Course Planner in der Hauptnavigation und Widget Termine mit Wochenleiste und den Terminen des gewählten Tages, beide hervorgehoben](assets/course_planner_events_display1_v4_de.png){ class="shadow lightbox" title="Startseite des Course Planners" }



### Liste aller Termine {: #event_list}

Die komplette Übersicht über alle Termine im Course Planner erhalten Sie im Bereich "Termine":<br>
`Course Planner > Termine`

Mit den Buttons für den Zeitraum, den Tabs und den Filtern grenzen Sie die Liste ein. Wie die Liste aussieht, zeigen die Bilder unter [Ansichten](#views).




### Termine einer bestimmten Durchführung {: #events_of_an_implementation}

Die anstehenden Termine einer Durchführung sehen Sie auch in ihrem Tab "Übersicht":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Übersicht`

Das Widget "Termine" zeigt die laufende Woche. Steht bis Ende der Woche kein Termin mehr an, zeigt es "Keine Termine bis Ende der Woche". Mit "Nächster Termin" springen Sie dann zur Woche mit dem nächsten Termin.

![Das Widget Termine zeigt in der Wochenleiste den nächsten Termin der Durchführung](assets/course_planner_events_display4_v3_de.png){ class="shadow lightbox" title="Tab Übersicht einer Durchführung · 2026.10.08" }

Alle Termine einer Durchführung stehen in ihrem Tab "Termine":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Termine`

Im Course Planner heisst jeder Teil eines Produkts Element: die Durchführung selbst und alles, was darunter liegt, zum Beispiel ein Modul. Kann Ihre Durchführung weitere Elemente enthalten, stehen über der Liste die Buttons "Alle Ebenen" und "Diese Ebene":

* **Alle Ebenen** zeigt die Termine der Durchführung und aller ihrer Elemente. So sehen Sie auch die Termine der Module.
* **Diese Ebene** zeigt nur die Termine, die direkt zur geöffneten Durchführung gehören.

Zu welchem Element ein Termin gehört, zeigt die Spalte "Element". Sie blenden sie über das Zahnrad rechts über der Liste ein. Fehlen die beiden Buttons, kann Ihre Durchführung keine weiteren Elemente enthalten; das legt ihr Typ fest. Mit den Tabs und Filtern grenzen Sie die Liste weiter ein.

![Mit Alle Ebenen zeigt die Terminliste auch die Termine der Module, die Spalte Element nennt das Modul](assets/course_planner_events_display5_v3_de.png){ class="shadow lightbox" title="Tab Termine einer Durchführung · 2026.10.08" }

### Ansichten {: #views}

Die Termine sehen Sie als Zeitansicht oder als Tabelle. Mit den beiden Symbolen rechts über der Liste wechseln Sie die Ansicht: links die Zeitansicht, rechts die Tabellenansicht.

#### Zeitansicht

![Umschalter zur Zeitansicht hervorgehoben, darunter die bevorstehenden Termine als Zeitachse nach Tagen](assets/course_planner_events_display7_v2_de.png){ class="shadow lightbox" title="Zeitansicht im Bereich Termine" }

#### Tabellenansicht

![Umschalter zur Tabellenansicht hervorgehoben, darunter die Termine als Tabelle mit Datum, Zeit, Titel, Element und Status](assets/course_planner_events_display6_v2_de.png){ class="shadow lightbox" title="Tabellenansicht im Bereich Termine" }

### Für wen ein Termin gilt [:octicons-tag-16:{ title="ab Release 21.0 (OO-9544)" }](https://track.frentix.com/issue/OO-9544){:target="_blank"} {: #event_elements}

In der Terminliste zeigt die Spalte "Element", zu welchem Element ein Termin gehört, etwa zur Durchführung oder zu einem ihrer Module. Ein Klick auf den Namen öffnet dieses Element, auch wenn es nicht zur gerade geöffneten Durchführung oder zum gerade geöffneten Produkt gehört.

Wird ein Kurs in mehreren Durchführungen oder Modulen genutzt, kann ein Termin dieses Kurses für Teilnehmende aus mehreren Elementen gelten. Für wen ein Termin gilt, sehen Sie in seiner Detailansicht: Klicken Sie auf das + am Anfang der Zeile. Zuunterst steht eine Tabelle mit einer Zeile pro Element:

* **Für Teilnehmer:innen von** nennt das Element, aus dem die Teilnehmenden kommen. Die Spalte "Teilnehmer:innen" zeigt ihre Anzahl.
* **Standardelement** zeigt beim Standardelement des Kurses das Label "Standard". Dasselbe Label sehen Sie im Kurs in der [Mitgliederverwaltung im Bereich Course Planner](../learningresources/Members_management.de.md#section_course_planner).
* **Status** zeigt "Eingeschlossen", wenn die Teilnehmenden dieses Elements zum Termin gehören, und "Ausgeschlossen", wenn sie davon ausgenommen sind.

Sollen die Teilnehmenden eines Elements nicht an diesem Termin teilnehmen, öffnen Sie das 3-Punkte-Menü am Ende ihrer Zeile und wählen "Teilnehmer ausschliessen". Mit "Teilnehmer wieder einschliessen" im selben Menü nehmen Sie sie wieder auf; die Spalte "Status" zeigt den neuen Stand. Beide Einträge sehen Sie nur, wenn Sie den Termin bearbeiten dürfen. Mit "Produkt öffnen" öffnen Sie das Element in einem neuen Fenster.

Über der Tabelle zeigt die Detailansicht "Datum", "Zeit", "Einheit", "Ort", "Teilnehmer:innen", "Präsenz" und "Dozenten" des Termins sowie unter "Kurs" den zugehörigen Kurs.

![Unten in der Detailansicht die Tabelle Für Teilnehmer:innen von, im 3-Punkte-Menü Produkt öffnen und Teilnehmer ausschliessen](assets/course_planner_events_event_elements_v2_de.png){ class="shadow lightbox" title="Detailansicht eines Termins · 2026.10.08" }


[zum Seitenanfang ^](#events)


---


## Wie erstelle ich neue Termine? {: #create_events}

Einen neuen Termin legen Sie mit "Termin hinzufügen" im Tab "Termine" der Durchführung an:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Termine`

Auch im Tab Termine eines Produkts steht "Termin hinzufügen" zur Verfügung, sobald das Produkt mindestens eine Durchführung hat. Im ersten Schritt des Assistenten, "Element auswählen", wählen Sie die Durchführung oder das Element, zu dem der Termin gehört:<br>
`Course Planner > Produkte > "Ihr Produkt" > Tab Termine`

Im Bereich "Termine" des Course Planners ist "Termin hinzufügen" ausgegraut, weil dort weder eine Durchführung noch ein Produkt gewählt ist.

Viele Termine auf einmal übernehmen Sie im Tab Termine einer Durchführung aus einer Excel-Datei: Klicken Sie auf den kleinen Pfeil neben dem Button "Termin hinzufügen" und wählen Sie "Termine importieren".

Erstellen Sie mit "Termin hinzufügen" einen Termin für einen Kurs, schaltet OpenOlat im Kurs die Termin- und Absenzenverwaltung ein, falls sie noch ausgeschaltet ist. Der Termin steht danach auch im Kurs zur Verfügung, ohne dass jemand die Kurseinstellungen anpassen muss. Importierte Termine schalten sie nicht ein, weder aus "Termine importieren" noch aus dem [Import-Assistenten des Course Planners](Course_Planner_Import_Export/index.de.md#import_wizard). Mehr dazu unter [Kurseinstellungen - Tab Durchführung](../learningresources/Course_Settings_Execution.de.md#lecture_enabled). [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9711)" }](https://track.frentix.com/issue/OO-9711){:target="_blank"}

![Der Button Termin hinzufügen mit dem aufgeklappten Eintrag Termine importieren](assets/course_planner_events_create_v2_de.png){ class="shadow lightbox" title="Tab Termine einer Durchführung · 2026.10.07" }

!!! tip "Damit ein Termin auch im Kalender erscheint"

    Ein Termin wird nur dann im Kurskalender eingetragen, wenn die Durchführung mit einem Kurs verknüpft ist und für diesen Kurs die Kalendersynchronisation eingeschaltet ist. Ist kein Kurs verknüpft, bleibt der Termin im Course Planner sichtbar, erscheint aber in keinem Kalender. Die Synchronisation schalten Sie im Kurs ein unter<br>
    `Kurs > Administration > Einstellungen > Tab Durchführung > Kurs Kalender synchronisieren`<br>
    Mehr dazu unter [Kurseinstellungen, Tab Durchführung](../learningresources/Course_Settings_Execution.de.md#course_calendar_sync).

[zum Seitenanfang ^](#events)


---

## Wie belege ich Räume für einen Termin? [:octicons-tag-16:{ title="ab Release 21.0 (OO-9526)" }](https://track.frentix.com/issue/OO-9526){:target="_blank"} {: #room_booking}

Ist das Modul "Räume" aktiviert, können Sie einem Termin einen oder mehrere Räume zuweisen. Das Feld "Räume" steht im Dialog zum Erstellen oder Bearbeiten eines Termins zur Verfügung, den Sie hier öffnen:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Termine`

Die Raumauswahl berücksichtigt den Zeitraum des Termins und zeigt, welche Räume "Verfügbar" und welche "Besetzt" sind. Zu jedem Raum sehen Sie das Gebäude und die Anzahl Plätze; reicht die Kapazität für die Teilnehmerzahl nicht aus, weist OpenOlat darauf hin. Mit dem Button "Durchsuchen" neben dem Feld öffnen Sie eine Auswahl mit Tabellen- und Kalenderansicht, in der Sie nach Verfügbarkeit filtern und zu besetzten Räumen den früheren oder späteren freien Zeitraum sehen. In der Kalenderansicht dieser Auswahl öffnet ein Klick auf einen Eintrag das Fenster "Buchung" mit Raum, Termin, Datum und Zeit der bestehenden Buchung. [:octicons-tag-16:{ title="ab Release 21.0.3 (OO-9715)" }](https://track.frentix.com/issue/OO-9715){:target="_blank"}

In der Detailansicht eines Termins erscheint der gebuchte Raum unter dem Label "Raum" als Raumkarte mit Kennzeichen, Gebäude und Standort; sind mehrere Räume gebucht, lautet das Label "Räume".

Ist ein Raum im Zeitraum des Termins doppelt gebucht, steht die Warnung "Der Raum "..." ist in diesem Zeitraum doppelt gebucht!" unterhalb der Raumkarte; die Karte erhält dazu einen gelben Rand. [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"} Die Warnungen zu fehlenden Plätzen und zu inaktiven Räumen sehen Sie in der [Raumplanung](Course_Planner_Rooms.de.md#warnings).

![Zwei gebuchte Räume als Raumkarten mit Gebäude und Adresse, einer mit der Warnung zur Doppelbuchung](assets/course_planner_events_room_booking_v2_de.png){ class="shadow lightbox" title="Detailansicht eines Termins · 2026.10.09" }

!!! note "Rolle Systemadministrator:in erforderlich"
    Räume und Gebäude verwalten Systemadministrator:innen in der System-Administration unter `Administration > Module > Räume`. Brauchen Sie neue Räume oder sollen Angaben zu einem Raum angepasst werden, wenden Sie sich an Ihre Systemadministrator:innen.

[zum Seitenanfang ^](#events)


---

## Termine kopieren [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"} {: #copy_events}

Wiederholt sich ein Termin der Durchführung, kopieren Sie ihn, statt ihn neu zu erfassen. Kopiert wird wie im Kurs im Tab "Termine":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Termine`

Einen einzelnen Termin kopieren Sie mit "Kopieren" im 3-Punkte-Menü seiner Zeile, mehrere Termine mit Häkchen und dem Button "Kopieren" über der Liste. Was die Kopie übernimmt und wie sich die beiden Wege unterscheiden, beschreibt [Einen oder mehrere Termine kopieren](../learningresources/Events_and_absences.de.md#copy_events).

Ist das Modul "Räume" aktiviert, übernimmt die Kopie die Räume des Ausgangstermins, die Sie selbst buchen können. Es sind dieselben Räume, die Ihnen die Raumauswahl im Feld "Räume" anbietet: aktive Räume in Gebäuden, die allen offenstehen, und in Gebäuden mit [Organisationseinschränkung](../../manual_admin/administration/Modules_Rooms.de.md#building_org_restriction), die für eine Organisation freigegeben sind, der Sie angehören. So bucht eine Kopie nur Räume, die noch vergeben werden und für die Sie eine Freigabe haben. Kopieren Systemadministrator:innen, übernimmt die Kopie die aktiven Räume aller Gebäude, auch der Gebäude mit Organisationseinschränkung. [:octicons-tag-16:{ title="ab Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"}

Fehlt in der Kopie ein Raum, hat das einen dieser Gründe:

- Der Raum ist inaktiv und kann nicht mehr gebucht werden.
- Die Organisationseinschränkung seines Gebäudes enthält keine Organisation, der Sie angehören.

OpenOlat lässt einen solchen Raum stillschweigend weg. Beim Kopieren eines einzelnen Termins sehen Sie die übernommenen Räume im Dialog "Termin bearbeiten" im Feld "Räume"; sie sind dort vorausgewählt und werden mit "Speichern" gebucht. Beim Kopieren mehrerer Termine bucht OpenOlat die Räume sofort, und Sie prüfen sie in der Detailansicht jeder Kopie. Für einen fehlenden Raum weisen Sie im Feld "Räume" einen anderen zu, bei einer bereits angelegten Kopie mit "Bearbeiten"; die Raumauswahl bietet Ihnen nur Räume an, die Sie buchen können.

![Der Dialog Termin bearbeiten einer Kopie im Course Planner mit dem vom Ausgangstermin übernommenen Raum im Feld Räume](assets/course_planner_events_copy_event_rooms_v1_de.png){ class="shadow lightbox" title="Dialog Termin bearbeiten einer Kopie · 2026.10.21" }

!!! warning "Raum doppelt belegt, bis Sie die Kopie umdatieren"

    Die Kopie liegt auf demselben Datum und zur selben Zeit wie der Ausgangstermin. Bis Sie sie umdatieren, belegt sie die übernommenen Räume ein zweites Mal. In der Raumauswahl steht der Raum deshalb unter "Besetzt", und die Detailansicht der Kopie zeigt die Warnung zur Doppelbuchung. Ändern Sie beim Kopieren eines einzelnen Termins Datum und Zeit, bevor Sie speichern. Kopierte Termine einer Mehrfachauswahl datieren Sie danach einzeln mit "Bearbeiten" um.

Nach dem Kopieren mehrerer Termine gilt jede Kopie zunächst für niemanden: In ihrer Detailansicht zeigt die Tabelle zuunterst in der Spalte "Status" den Wert "Ausgeschlossen". Mit "Teilnehmer wieder einschliessen" im 3-Punkte-Menü der Zeile nehmen Sie die Teilnehmenden auf, siehe [Für wen ein Termin gilt](#event_elements).

[zum Seitenanfang ^](#events)


---

## Download der Termine als Excel-Liste  {: #download_events}

Die Termine, die die Liste gerade zeigt, laden Sie mit dem Download-Button rechts über der Liste als Excel-Datei herunter.

![Der Download-Button rechts über der Terminliste hervorgehoben](assets/course_planner_events_download_v2_de.png){ class="shadow lightbox" title="Bereich Termine im Course Planner · 2026.10.07" }


[zum Seitenanfang ^](#events)


---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Mitgliederverwaltung >](../../manual_user/learningresources/Members_management.de.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../../manual_user/learningresources/Course_Settings_Execution.de.md)<br>
[Course Planner: Raumverwaltung >](../../manual_user/area_modules/Course_Planner_Rooms.de.md)<br>
[Termine und Absenzen >](../../manual_user/learningresources/Events_and_absences.de.md)<br>
[Modul Räume >](../../manual_admin/administration/Modules_Rooms.de.md)

**Weiterführend**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Produkte >](../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Course Planner: Durchführungen >](../../manual_user/area_modules/Course_Planner_Implementations.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)

[zum Seitenanfang ^](#events)

