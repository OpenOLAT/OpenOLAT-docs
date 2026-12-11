# Course Planner: Räume [:octicons-tag-16:{ title="ab Release 21.0 (OO-9570)" }](https://track.frentix.com/issue/OO-9570){:target="_blank"} {: #course_planner_rooms}


## Wozu dient der Bereich "Räume" im Course Planner? {: #purpose}

Sie sehen auf einen Blick, welche Räume für die Termine Ihrer Durchführungen gebucht sind und wo sich Buchungen überschneiden.

Der Bereich "Räume" zeigt Ihnen die Raumplanung und die Räume, für die Ihre Organisation zuständig ist. Die Angaben stehen Ihnen im Course Planner zum Lesen zur Verfügung. Einen Zugang zur System-Administration brauchen Sie dafür nicht.

[Zum Seitenanfang ^](#course_planner_rooms)

---

## Wer hat Zugriff? [:octicons-tag-16:{ title="ab Release 21.0.3 (OO-9721)" }](https://track.frentix.com/issue/OO-9721){:target="_blank"} {: #access_roles}

Der Bereich "Räume" im Course Planner steht zwei Rollen zur Verfügung:

* Administrator:in
* Kursplaner:in

Alle übrigen Rollen sehen den Bereich nicht, auch Produktbesitzer:in, Elementbesitzer:in und Principal. Kursbesitzer:in, Klassenlehrer:in, Betreuer:in und Teilnehmer:in arbeiten an der Durchführung des Kurses, nicht an dessen organisatorischer Planung.

Beide Rollen lesen die Angaben. Räume und Gebäude legen Systemadministrator:innen in der System-Administration an und ändern sie dort: `Administration > Module > Räume`. Die vollständige Übersicht der Rechte finden Sie in der [Rechte-Matrix](../area_modules/Course_Planner/index.de.md#rights_matrix) des Course Planners.

[Zum Seitenanfang ^](#course_planner_rooms)

---

## Wo finde ich den Bereich "Räume"? {: #access}

Sie finden den Bereich "Räume" auf der Einstiegsseite des Course Planners in der Gruppe "Steuerung":<br>
`Course Planner > Räume` [:octicons-tag-16:{ title="ab Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039){:target="_blank"}

Bis Release 21.1 hiess der Button "Raumverwaltung" und stand im Bereich "Tools".

!!! tip "Voraussetzung"

    Der Bereich "Räume" steht nur zur Verfügung, wenn ein:e Systemadministrator:in das Modul "Räume" eingeschaltet hat. Steht der Bereich nicht zur Verfügung, wenden Sie sich bitte an Ihre:n Systemadministrator:in oder den Support Ihrer OpenOlat-Instanz.

[Zum Seitenanfang ^](#course_planner_rooms)

---

## Raumplanung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9525)" }](https://track.frentix.com/issue/OO-9525){:target="_blank"} {: #room_scheduling}

Unter "Raumplanung" sehen Sie jede Buchung, die aus den Terminen Ihrer Kurse entstanden ist.

Eine Buchung entsteht, sobald Sie einem Termin einen Raum zuweisen. Sie entsteht ebenso, wenn Sie Termine kopieren: beim Kopieren einzelner oder mehrerer Termine ([Termine kopieren](Course_Planner_Events.de.md#copy_events)) [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"}, beim Kopieren einer Durchführung mitsamt ihren Terminen ([Raumbuchungen beim Kopieren übernehmen](Course_Planner_Implementations/Copy.de.md#copy_rooms)) [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9710)" }](https://track.frentix.com/issue/OO-9710){:target="_blank"} und beim Kopieren eines Kurses mit seinen Terminen ([Termine und Raumbuchungen](../learningresources/Course_Copy_Wizard.de.md#events_rooms)) [:octicons-tag-16:{ title="ab Release 21.0 (OO-9459)" }](https://track.frentix.com/issue/OO-9459){:target="_blank"}. Jede Kopie übernimmt nur die Buchungen aktiver Räume; beim Kopieren von Terminen und Kursen übernimmt sie zudem nur Räume, die Sie selbst buchen können. [:octicons-tag-16:{ title="ab Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} Dasselbe gilt beim Kopieren einer Durchführung. [:octicons-tag-16:{ title="ab Release 21.1.5 / 21.2.1 (OO-10205)" }](https://track.frentix.com/issue/OO-10205){:target="_blank"}

Über der Tabelle wählen Sie den Zeitraum der Anzeige: "Heute und Bevorstehende", "Letzte 3 Monate" oder "Individuell" mit einer selbst gewählten Zeitspanne.

Mit den vordefinierten Tabs "Alle", "Heute", "Bevorstehend" und "Mit Warnungen" sowie den Filtern nach Gebäude und Raum grenzen Sie die Anzeige ein. Zusätzlich steht eine Volltextsuche zur Verfügung. Rechts über der Tabelle schalten Sie zwischen Tabelle und Kalender um; der Kalender bietet die Ansichten "Monat", "Woche", "Tag" und "Jahr". Der Umschalter erscheint, sobald die Anzeige mindestens eine Buchung enthält. Über "Im Course Planner öffnen" springen Sie von einer Buchung zum zugehörigen Termin im Course Planner; der Termin öffnet sich in einem neuen Browser-Tab. [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"}

![Die Raumbuchungen der letzten 3 Monate mit Datum, Von, Bis, Kennzeichen, Beschreibung, Gebäude, Termin, #Teilnehmer und #Plätze, Warnungen als Dreieck am Zeilenanfang](assets/course_planner_rooms_scheduling_table_v4_de.png){ class="shadow lightbox" title="Raumplanung im Bereich Räume · 2026.12.09" }

![Der Umschalter zwischen Tabelle und Kalender mit den Ansichten Monat, Woche, Tag und Jahr, darunter ein Ausschnitt der Monatsansicht](assets/course_planner_rooms_scheduling_calendar_v3_de.png){ class="shadow lightbox" title="Kalender der Raumplanung · 2026.10.30" }

### Details einer Buchung {: #booking_details}

Zu jeder Buchung sehen Sie, welcher Kurs, welche Dozent:innen und welche Räume dazugehören.

Jede Buchung steht in der Tabelle in einer eigenen Zeile; klappen Sie die Zeile dazu auf. Die Detailansicht zeigt den Titel und das Kennzeichen des Termins mit seinem Statusabzeichen, allfällige Warnungen hervorgehoben, die Fachbereiche sowie Datum, Zeit, "Teilnehmer:innen" mit ihrer Anzahl, Absenzen und "Präsenz", also ob die Anwesenheit obligatorisch ist. Ein Ort erscheint, wenn am Termin zusätzlich ein Ort als Text erfasst ist. Darunter stehen die "Dozent:innen" als Profilkarten, je nach Ihren Rechten mit Aktionen wie "Visitenkarte", "E-Mail" und "Chat". Gehört der Termin zu einem Kurs, folgt der Kurs als Kurskarte. Zuletzt stehen die gebuchten Räume als Raumkarten. Ist mehr als ein Raum gebucht, steht der Raum der aufgeklappten Zeile unter "Raum", die übrigen unter "Weitere Räume für diese Buchung".

![Die Angaben zu einem Termin ohne Kurs, die Dozent:innen und zwei Raumkarten, die erste unter Raum, die zweite unter Weitere Räume für diese Buchung](assets/course_planner_rooms_scheduling_details_v2_de.png){ class="shadow lightbox" title="Aufgeklappte Buchung in der Raumplanung · 2026.12.11" }

### Buchung im Kalender ansehen [:octicons-tag-16:{ title="ab Release 21.0.3 (OO-9715)" }](https://track.frentix.com/issue/OO-9715){:target="_blank"} {: #booking_callout}

Ein Klick auf eine Buchung im Kalender zeigt Ihnen, welcher Termin den Raum belegt.

Im Kalender steht jede Buchung als Kalendereintrag, beschriftet mit dem Kennzeichen des Raums und dem Titel des Termins, davor die Uhrzeit und die Dauer der Buchung, etwa "9:00, 1h". Seine Farbe ist die Farbe, die beim Gebäude festgelegt ist. Ein Klick auf den Kalendereintrag öffnet das Fenster "Buchung" mit dem Kennzeichen des Raums und, falls erfasst, seiner Beschreibung, dem Titel des Termins mit seinem Kennzeichen, dem Datum und der Uhrzeit. Über "Im Course Planner öffnen" gelangen Sie zum Termin im Course Planner.

![Das Fenster Buchung zeigt zur angeklickten Buchung den Raum, den Termin mit Kennzeichen, Datum und Uhrzeit sowie die Aktion Im Course Planner öffnen](assets/course_planner_rooms_scheduling_callout_v4_de.png){ width="354" class="shadow lightbox" title="Monatsansicht im Kalender der Raumplanung · 2026.10.30" }

Das Fenster steht in jeder Kalenderansicht des Bereichs "Räume" zur Verfügung: in der Raumplanung, in der Raumliste und im Kalender einer einzelnen Raumzeile. In der Tabellenansicht führt stattdessen die aufgeklappte Zeile zu den [Details einer Buchung](#booking_details).

### Warnungen {: #warnings}

Eine Warnung zeigt Ihnen, dass mit dem Raum einer Buchung etwas nicht stimmt. Es gibt drei Warnungen:

* "Der Raum "..." ist in diesem Zeitraum doppelt gebucht!": Zwei Buchungen desselben Raums überschneiden sich zeitlich.
* "Es gibt nicht genug Plätze!": Der Termin hat mehr Teilnehmer:innen, als alle für ihn gebuchten Räume zusammen Plätze haben.
* "Der Raum "..." ist inaktiv!": Der gebuchte Raum ist in der System-Administration inaktiv gesetzt.

Eine Buchung mit Warnung erkennen Sie am Warndreieck. In der Tabelle steht es am Zeilenanfang, und die Zeile ist farbig hinterlegt. Die Spalte zeigt im Kopf selbst ein Warndreieck; zeigen Sie mit der Maus darauf, erscheint ihr Name "Warnungen". Ein Klick auf das Warndreieck einer Zeile zeigt die Warnungen dieser Buchung. Im Kalender trägt der Kalendereintrag das Warndreieck vor der Uhrzeit, zusätzlich zur Farbe seines Gebäudes; welche Warnung es ist, zeigt die Tabelle. Der Tab "Mit Warnungen" über der Tabelle zeigt nur die Buchungen mit Warnung, auch im Kalender.

[Zum Seitenanfang ^](#course_planner_rooms)

---

## Räume {: #rooms}

Unter "Räume" sehen Sie, welche Räume Ihnen zur Verfügung stehen und wie stark sie belegt sind.

Die Liste führt die Räume, für die Ihre Organisation zuständig ist. Mit den vordefinierten Tabs "Alle" und "Relevant" sowie den Filtern nach Status (aktiv/inaktiv), Gebäude und Raum grenzen Sie die Anzeige ein. Zusätzlich steht eine Volltextsuche zur Verfügung. Auch hier schalten Sie rechts über der Tabelle auf den Kalender um.

Zu jedem Raum sehen Sie unter anderem das Gebäude, die "Belegung" (Auslastung des laufenden Monats) und die Spalte "Nächster Termin". Über das Symbol "Kalender" öffnen Sie die Belegung des Raums, über das Symbol "Details" eine Vorschau des Raums mit Standort und Karte. Über den Gebäude-Link gelangen Sie zum betreffenden Gebäude.

Auch im Kalender einer einzelnen Raumzeile öffnet ein Klick auf eine Buchung das [Fenster "Buchung"](#booking_callout).

![Die Räume mit Kennzeichen, Beschreibung, Status, #Plätze, Gebäude, Belegung und Nächster Termin, je mit Kalender- und Detailsymbol](assets/course_planner_rooms_list_v3_de.png){ class="shadow lightbox" title="Liste der Räume im Bereich Räume · 2026.12.09" }

!!! info "Gelöschte Räume in der System-Administration"

    Der Bereich "Räume" des Course Planners führt die aktiven und die inaktiven Räume. Gelöschte Räume erscheinen in der System-Administration unter:<br>
    `Administration > Module > Räume > Räume`<br>
    Dort führt der Tab "Gelöscht" die gelöschten Räume.

[Zum Seitenanfang ^](#course_planner_rooms)

---

## Räume und Gebäude verwalten [:octicons-tag-16:{ title="ab Release 21.0 (OO-9460)" }](https://track.frentix.com/issue/OO-9460){:target="_blank"} {: #admin_edit}

!!! info "Bearbeitung nur in der System-Administration"

    Räume und Gebäude legen Systemadministrator:innen in der System-Administration an, bearbeiten und löschen sie dort: `Administration > Module > Räume`. Dort finden Sie "Einstellungen", "Raumplanung", "Räume" und "Gebäude". [Räume verwalten (Administrationshandbuch) >](../../manual_admin/administration/Modules_Rooms.de.md)

[Zum Seitenanfang ^](#course_planner_rooms)

---

## Weiterführende Informationen {: #further_information}

[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Termine >](../area_modules/Course_Planner_Events.de.md)<br>
[Durchführungen: Element kopieren >](Course_Planner_Implementations/Copy.de.md)<br>
[Kopieren eines Kurses mit Wizard >](../learningresources/Course_Copy_Wizard.de.md)<br>
[Modul Räume (Administrationshandbuch) >](../../manual_admin/administration/Modules_Rooms.de.md)<br>
[Course Planner: Import / Export >](Course_Planner_Import_Export/index.de.md)

[Zum Seitenanfang ^](#course_planner_rooms)
