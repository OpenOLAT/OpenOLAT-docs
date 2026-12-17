# Persönliche Werkzeuge: Kalender {: #calendar}

![Einstieg in den persönlichen Kalender: Der Eintrag Kalender steht an erster Stelle der Liste Persönliche Werkzeuge, vor Abonnements, File Hub, Notizen und Leistungsnachweisen](assets/pers_menu_calendar_v3_de.png){ class="aside-right lightbox" }

## Steckbrief

Name | Kalender
---------|----------
Icon | :o_icon_o_icon_calendar:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | Persönliche Werkzeuge
Verwendungszweck | Termine aus Kursen, Gruppen, Themenbörsen und dem eigenen Kalender an einem Ort
Spezialität / Hinweis | Erscheint, wenn Systemadministrator:innen das Kalendermodul und den persönlichen Kalender einschalten

Die Kalenderfunktion steht Ihnen an verschiedenen Orten zur Verfügung:

* In der [Gruppe](../groups/Using_Group_Tools.de.md): <br>Zugriff auf den Gruppenkalender, sowie eventuell externe importierte Kalender.

* Im [Kurs](../area_modules/Courses.de.md): <br>Zugriff auf Kurstermine, sowie Zugriff auf alle Kalender von eingebundenen Gruppen. Kurskalender können sowohl in einem Kursbaustein als auch in der Toolbar eingebunden sein.<br>

![Der Kurskalender ist zweifach erreichbar: als markiertes Kalender-Symbol in der Toolbar des Kurses und als Eintrag Kalender im Kursmenü, hier im Kurs Excel-Grundlagen](assets/pers_menu_calendar_course_v1_de.png){ class="shadow lightbox" title="Toolbar und Kursmenü eines Kurses" }

<br>:octicons-device-camera-video-24: **Video-Einführung**: [Kurskalender](<https://www.youtube.com/embed/tfx6UCYw8t8>){:target="_blank"}

* Im [persönlichen Menü](../personal_menu/index.de.md) [(Persönliche Werkzeuge)](Personal_Tools/index.de.md): <br>Im persönlichen Kalender können zusätzlich zu den persönlichen Terminen alle Termine aus Ihren verschiedenen Kursen und Gruppen, in denen Sie Mitglied sind, zusammengeführt werden. Sie erhalten so eine Übersicht. Auch externe Kalender können nach individuellem Bedarf importiert werden.

![Die Kalender sind ineinander geschachtelt: Der persönliche Kalender umschliesst den Kurskalender, dieser wiederum zwei Gruppenkalender. Die Termine der inneren Kalender laufen nach aussen zusammen](assets/pers_menu_calendar_overview_v1_de.png){ class="shadow lightbox" title="Verschachtelung der Kalender" }


!!! info "Wichtig"

    Den Kalender in der Liste Ihrer persönlichen Werkzeuge schalten Systemadministrator:innen in der System-Administration ein:<br>
    `Administration > Core-Konfiguration > Kalender`


[Zum Seitenanfang ^](#calendar)

---


## Termin erstellen / bearbeiten {: #create_entry}

Um einen neuen Termin hinzuzufügen, klicken Sie in das entsprechende Kalenderfeld. Es öffnet sich ein Popup für die Termindetails.

![Die neun Angaben eines Termins von oben nach unten, von Kalender bis Links, darunter die Schaltflächen Speichern und Abbrechen](assets/pers_menu_calendar_details_v1_de.png){ class="shadow lightbox" title="Dialog Termindetails" }

1. Wenn Sie Gruppenmitglied sind, wählen Sie zuerst oben im Feld "Kalender", in welchem Kalender Sie den Termin erstellen (persönlicher Kalender oder Gruppenkalender).

2. Zu den "Termindetails" gehört zwingend ein Titel.

3. Auch ein Start- und Enddatum ist eine Pflichtangabe. Mit dem Toggle-Button können die Uhrzeit-Felder ausgeblendet werden und es werden ganztägige Termine erstellt.

4. Für Wiederholungen wählen Sie eine der Optionen des Auswahlfeldes.

5. Im Feld "Ort" halten Sie fest, wo der Termin stattfindet.

6. Mit dem Auswahlfeld "Farbe" geben Sie diesem Termin eine eigene Farbe. Welche Farben zur Wahl stehen, zeigt [Barrierefreiheit: Farben](../basic_concepts/Accessibility_Colors.de.md#color_chooser).

7. Im Feld "Beschreibung" ergänzen Sie weitere Angaben zum Termin.

8. Welche Details zu einem Termin für wen angezeigt werden, ist im Abschnitt [Sichtbarkeit](#visibility) beschrieben.

9. Links fügen Sie hinzu, sobald der Termin gespeichert ist: Speichern Sie den Termin und bearbeiten Sie ihn erneut. Dann wird Ihnen unter "Links" ein Button "Link hinzufügen" angezeigt.


Einen Termin bearbeiten oder löschen Sie nachträglich, indem Sie auf den Termin und anschliessend auf die Schaltfläche "Bearbeiten" klicken.

Ein Termin kann auch mit Drag&Drop verschoben werden.


!!! info "Wichtig"

    Verknüpfungen zu Kursbausteinen können nur im Kurskalender erstellt werden. Bei den anderen Kalendern erscheint der Kommentar "Keine Verknüpfung möglich."



!!! danger "Achtung"

    Die Schaltfläche "Termin löschen" in den Termindetails löscht den Termin endgültig. Der Termin kann nicht wiederhergestellt werden!

[Zum Seitenanfang ^](#calendar)

---


## Wiederholung (Serientermine) {: #recurring_events}

Für einen Termin, der regelmässig stattfindet, legen Sie eine Serie an, statt jeden Termin einzeln zu erfassen. Wählen Sie dazu in den Termindetails unter "Wiederholung", wie oft sich der Termin wiederholt. Sobald Sie eine Wiederholung wählen, erscheint das Pflichtfeld "endet am" für das Ende der Serie.

![Markiert sind das Auswahlfeld Wiederholung mit dem Wert Montag bis Freitag und daneben das Pflichtfeld endet am mit dem Enddatum der Serie, im Dialog Termindetails](assets/pers_menu_calendar_recurrence_v1_de.png){ class="shadow lightbox" title="Dialog Termindetails, Feld Wiederholung" }

Auch Serientermine können Sie bearbeiten. Klicken Sie dazu im Kalender auf einen der Termine. Beim Speichern wählen Sie, ob die Änderung für alle Termine der Serie oder nur für den aufgerufenen Termin gilt. Gilt sie für alle Termine, ändert OpenOlat die Termine der Serie, die Sie zuvor nicht einzeln angepasst haben.

[Zum Seitenanfang ^](#calendar)

---


## Sichtbarkeit {: #visibility}

Mit dem Feld "Sichtbarkeit" in den Termindetails legen Sie fest, wer den Kalendereintrag sehen darf.

![Markiert ist das Auswahlfeld Sichtbarkeit mit dem Wert Privat, direkt unter dem Feld Beschreibung im Dialog Termindetails](assets/pers_menu_calendar_visibility_v1_de.png){ class="shadow lightbox" title="Dialog Termindetails, Feld Sichtbarkeit" }

Je nach Kalenderart (Persönlicher Kalender, Gruppenkalender, Kurskalender) unterscheiden sich die Auswirkungen der drei Sichtbarkeitsstufen "Privat", "Nur Zeitangabe sichtbar" und "Öffentlich":

|| Persönlicher Kalender| Gruppenkalender| Kurskalender
---|---|---|---
**Privat** | Nur die Person, der der Kalender gehört, sieht den Eintrag. Andere Personen, die den Kalender über die Visitenkarte der Person öffnen, sehen ihn nicht.| Nur Mitglieder der Gruppe, der dieser Kalender zugewiesen wurde, dürfen den Kalendereintrag sehen.| Nur Mitglieder des Kurses, dem dieser Kalender zugewiesen wurde, dürfen den Kalendereintrag sehen.
**Nur Zeitangabe sichtbar** | Andere Personen, die den Kalender über die Visitenkarte der Person öffnen, sehen die Zeit des Eintrags, aber keine weiteren Angaben. | Alle Gruppen- bzw. Kursmitglieder sehen den Eintrag mit allen Angaben. Zusätzlich können alle in OpenOlat registrierten Personen oder Gäste mit Zugriff auf die Gruppe/den Kurs die Zeit des Eintrags aber keine weiteren Angaben sehen. | Alle Gruppen- bzw. Kursmitglieder sehen den Eintrag mit allen Angaben. Zusätzlich können alle in OpenOlat registrierten Personen oder Gäste mit Zugriff auf die Gruppe/den Kurs die Zeit des Eintrags aber keine weiteren Angaben sehen.
**Öffentlich** | Andere Personen, die den Kalender über die Visitenkarte der Person öffnen, sehen den Eintrag mit allen Angaben. | Alle Gruppen- bzw. Kursmitglieder sehen den Eintrag mit allen Angaben. Zusätzlich können alle in OpenOlat registrierten Personen oder Gäste mit Zugriff auf die Gruppe/den Kurs alle Angaben des Eintrags sehen. | Alle Gruppen- bzw. Kursmitglieder sehen den Eintrag mit allen Angaben. Zusätzlich können alle in OpenOlat registrierten Personen oder Gäste mit Zugriff auf die Gruppe/den Kurs alle Angaben des Eintrags sehen.

[Zum Seitenanfang ^](#calendar)

---


## Inhalt {: #content}

Im persönlichen Kalender werden angezeigt:

1. **Persönliche Termine**<br> Die Termine, die Sie selbst in diesem Kalender eintragen.
2. **Von OpenOlat eingetragene Termine**<br> Die Termine der Themen, die Sie in einer [Themenbörse](../learningresources/Course_Element_Topic_Broker/Topic_Broker_Participants.de.md#topic_broker_participant_calendar) priorisiert haben oder für die Sie eingeschrieben sind (siehe [Managed Kalender](#managed)).
3. **Ausgewählte Kalender**<br> Andere eigenständige Kalender, die Sie in der Kalenderliste für die gemeinsame Ansicht ausgewählt haben, z.B. ein Gruppen- oder Kurskalender.
4. **Aggregierte Kalender**<br> Aggregierte Kalender haben ihrerseits Termine wieder aus mehreren verschiedenen Kalendern zusammengezogen. Ein eingebundener aggregierter Kalender liefert nur mit, welche Kalender er enthält, ohne die Herkunft der einzelnen Termine.

!!! info "Aggregierte Kalender"

    Ein aggregierter Kalender ist ein Sammelfeed, der alle Kalender und deren Termine enthält, auf die Sie Zugriff haben. Sie können diesen Feed von anderen Anwendungen aus verwenden, um alle Ihre OpenOlat-Termine dort einzufügen oder anzuzeigen. Dies erspart Ihnen die Arbeit, jeden Kalender einzeln einfügen zu müssen (siehe [OpenOlat-Kalender weitergeben](#share)). Über die 3 Punkte am Ende einer Zeile der Kalenderliste können Sie ferner Dateien und Kalender importieren sowie die Termine eines kompletten Kalenders zurücksetzen.

[Zum Seitenanfang ^](#calendar)

---


## Kalenderliste {: #list}

In der Kalenderliste bestimmen Sie, welche Kalender Sie gemeinsam sehen und in welcher Farbe. Sie öffnen sie mit dem Symbol "Einstellungen" :o_icon_o_icon_customize: in der Kopfzeile des Kalenders.

![Markiert ist das Zahnrad-Symbol in der Kopfzeile des Kalenders, zwischen dem Drucksymbol und dem Feedsymbol: Es öffnet die Kalenderliste](assets/pers_menu_calendar_list_open_v1_de.png){ class="shadow lightbox" title="Kopfzeile des Kalenders" }

In der Kalenderliste finden Sie alle Kalender, die im aktuellen Kalender angezeigt werden können (Gruppe, Kurs, extern und persönlich).

![Spalte Typ mit Symbol für persönlichen, externen, Kurs- und Gruppenkalender, daneben Farbe, Name, Kennzeichen und Anzeigen](assets/pers_menu_calendar_list_v1_de.png){ class="shadow lightbox" title="Kalenderliste" }

Die Spalte "Typ" zeigt mit einem Symbol, um welche Art Kalender es sich handelt: persönlicher Kalender, Gruppenkalender, Kurskalender oder importierter externer Kalender.

Zur besseren Unterscheidung geben Sie den Kalendern in der Spalte "Farbe" unterschiedliche Farben. Zur Wahl stehen dieselben Farben wie bei einem Termin, siehe [Barrierefreiheit: Farben](../basic_concepts/Accessibility_Colors.de.md#color_chooser).

Bei Kurskalendern zeigt die Spalte "Kennzeichen" das Kennzeichen des Kurses.

Zu jedem dieser eigenständigen Kalender kann in der Spalte "Anzeigen" mit einem Toggle-Button eingestellt werden, ob die Termine in Ihrem persönlichen Kalender mit angezeigt werden. Mit den Schaltflächen "Alle anzeigen" und "Alle ausblenden" schalten Sie alle Kalender der Liste gemeinsam ein oder aus. [:octicons-tag-16:{ title="ab Release 18.1 (OO-7314)" }](https://track.frentix.com/issue/OO-7314)

Unter dem Feedsymbol finden Sie die URL, mit der dieser Kalender an anderer Stelle eingebunden werden kann.

Unter dem Icon mit den 3 Punkten am Ende einer Zeile werden Bearbeitungsmöglichkeiten angezeigt, wenn es sich um eigenständige Kalender handelt. (Bei aggregierten Kalendern ist die Bearbeitung beschränkt/nicht möglich.)

[Zum Seitenanfang ^](#calendar)

---


## Kalender zur Kalenderliste hinzufügen  {: #add_to_list}

OpenOlat fügt die Kurs- und Gruppenkalender der Kalenderliste des persönlichen Kalenders standardmässig hinzu. Einen weiteren eigenständigen Kalender fügen Sie mit den Buttons oberhalb der Liste hinzu.

Mit dem Button "Datei importieren" können Kalenderdateien (.ics) eingefügt werden.<br>
Mit Klick auf den kleinen Pfeil daneben erscheint der Eintrag "Kalender via URL importieren".

![Markiert ist die Schaltfläche Datei importieren oben rechts in der Kalenderliste, daneben das geöffnete Pfeilmenü mit dem Eintrag Kalender via URL importieren](assets/pers_menu_calendar_list_add_v1_de.png){ class="shadow lightbox" title="Kalenderliste, Schaltfläche Datei importieren" }

Ein Kalender, den Sie per URL importieren, muss über das öffentliche Internet erreichbar sein. Ist in der System-Administration der Schutz "SSRF-Mitigation" eingeschaltet, weist OpenOlat Adressen aus dem lokalen Netz ab, etwa einen Kalenderserver im Netz Ihrer Organisation. Beim Import als neuer Kalender erscheint dann die Meldung "Die Kalender-Datei konnte nicht geschrieben werden. Bitte versuchen Sie es später nochmals.", beim Import über die 3 Punkte in einen bestehenden Kalender die Meldung "Das Kalender-Dateiformat ist nicht korrekt. Bitte überprüfen Sie die URL." Dieselben Meldungen erscheinen auch bei einer falschen Adresse oder einem Netzwerkfehler. Eine Adresse aus dem lokalen Netz lässt sich nur über eine Ausnahme in der Serverkonfiguration freigeben, siehe [Sicherheit](../../manual_admin/administration/Login_Security.de.md#ssrf). Für eine Änderung wenden Sie sich an Ihre Organisation. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)


!!! info "Beachten Sie:"

    Mit den Buttons oberhalb der Kalenderliste fügen Sie weitere eigenständige Kalender zur Kalenderliste hinzu.

    * Es erscheint eine weitere Zeile, also ein weiterer eigenständiger Kalender.
    * Sie können in der Kalenderliste bestimmen, ob die Termine dieses Kalenders in Ihren persönlichen Kalender übernommen werden sollen (Toggle-Button einschalten).
    * Sie können den Kalendern unterschiedliche Farben geben.

    Die Optionen zum Hinzufügen oder Löschen unter den 3 Punkten am Ende einer Zeile bearbeiten dagegen nur diesen einzelnen (aggregierten) Kalender.

    * Die hier importierten Kalender erscheinen *nicht* in der Kalenderliste, sind aber in dem nun aggregierten Kalender enthalten.
    * Sie können *keine* farbliche Unterscheidung vornehmen.

    **Empfehlung:**<br> Importieren Sie Kalender für eine bessere Übersicht als eigenständige Kalender, mit den Buttons in der Kopfzeile der Kalenderliste.



!!! tip "Tipp"

    Wenn Ihr Kalender trotz eingetragener Termine leer erscheint bzw. bestimmte Termine nicht angezeigt werden, ist der gewünschte Kalender möglicherweise in der Kalenderliste nicht ausgewählt. (Toggle-Button nicht eingeschaltet.)

[Zum Seitenanfang ^](#calendar)

---


## Kalender drucken [:octicons-tag-16:{ title="ab Release 9.0 (OO-593)" }](https://track.frentix.com/issue/OO-593) {: #print}

Für die Planung einer Woche oder für einen Aushang brauchen Sie Ihre Termine auf Papier oder als PDF. OpenOlat stellt dafür die Termine eines Zeitraums, den Sie wählen, als Liste zusammen, Tag für Tag.

1. Klicken Sie in der Kopfzeile des Kalenders auf das Symbol "Drucken" :o_icon_o_icon_print:. Es steht links neben dem Symbol "Einstellungen", siehe Bild im Abschnitt [Kalenderliste](#list).
2. Wählen Sie im Fenster "Drucken" den Zeitraum mit "Von" und "Bis". Vorgegeben sind heute und der gleiche Tag im nächsten Monat.
3. Klicken Sie auf "Drucken".

OpenOlat öffnet die Liste in einem neuen Browserfenster und darin den Druckdialog Ihres Browsers. Dort wählen Sie den Drucker oder speichern die Liste als PDF.

Die Liste enthält die Termine aller Kalender, die Sie in der Kalenderliste in der Spalte "Anzeigen" eingeschaltet haben. Bei Terminen, von denen Sie nur die Zeitangabe sehen dürfen, steht statt des Titels "(Kalenderdetails verborgen)".

Das Symbol "Drucken" finden Sie im persönlichen Kalender, im Kurskalender, im Gruppenkalender und im Stundenplan einer [Durchführung](../area_modules/Course_Planner_Implementations/index.de.md) im Course Planner. Kein Symbol "Drucken" haben die Kalender im Bereich [Räume](../area_modules/Course_Planner_Rooms.de.md) des Course Planners, der [Terminplan eines Projekts](../area_modules/Project_Schedule.de.md) und die Ansicht "Raumbuchungen anzeigen" der Kursbausteine [BigBlueButton](../learningresources/bigbluebutton/index.de.md) und [Microsoft Teams](../learningresources/Course_Element_Microsoft_Teams.de.md). [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9931)" }](https://track.frentix.com/issue/OO-9931)

[Zum Seitenanfang ^](#calendar)

---


## OpenOlat-Kalender weitergeben {: #share}

Wenn Sie Ihre OpenOlat-Termine in einem anderen Kalenderprogramm sehen möchten, etwa im Google-Kalender, binden Sie die OpenOlat-Kalender über iCal ein, einen Standard für den Austausch von Terminen. Klicken Sie dazu auf das Symbol iCal :o_icon_o_icon_rss: in der Kopfzeile des Kalenders oder in der entsprechenden Zeile der Kalenderliste und kopieren Sie den iCal-Link.

[Zum Seitenanfang ^](#calendar)

---


## Managed Kalender [:octicons-tag-16:{ title="ab Release 10.4 (OO-1644)" }](https://track.frentix.com/issue/OO-1644) {: #managed}

Andere Systeme, zum Beispiel PerformX, können über die REST-Schnittstelle Termine in OpenOlat-Kalender schreiben. Solche Termine heissen managed Termine, sie verwaltet das andere System. Im Kalender tragen sie ein Schloss-Symbol.

Auch OpenOlat selbst schreibt managed Termine, zum Beispiel für die Themen einer [Themenbörse](../learningresources/Course_Element_Topic_Broker/Topic_Broker_Participants.de.md#topic_broker_participant_calendar) in den persönlichen Kalender der Teilnehmer:innen. Verschieben, ändern oder entfernen lassen sich diese Termine nur über die Themenbörse: Ändert sich die Wahl, die Einschreibung oder das Thema, führt OpenOlat die Termine selbst nach. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10086)" }](https://track.frentix.com/issue/OO-10086)


!!! info "Wichtig"

    In Kurs- und Gruppenkalendern können die Bearbeitungsmöglichkeiten gegenüber dem persönlichen Kalender abweichen.

[Zum Seitenanfang ^](#calendar)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Gruppenwerkzeuge >](../groups/Using_Group_Tools.de.md)<br>
[Kurse finden >](../area_modules/Courses.de.md)<br>
[Persönliches Menü >](../personal_menu/index.de.md)<br>
[Persönliche Werkzeuge >](Personal_Tools/index.de.md)<br>
[Barrierefreiheit: Farben >](../basic_concepts/Accessibility_Colors.de.md)<br>
[Kursbaustein "Themenbörse" >](../learningresources/Course_Element_Topic_Broker/index.de.md)<br>
[Sicherheit >](../../manual_admin/administration/Login_Security.de.md)<br>
[Course Planner: Durchführungen >](../area_modules/Course_Planner_Implementations/index.de.md)<br>
[Course Planner: Räume >](../area_modules/Course_Planner_Rooms.de.md)<br>
[Projekte - Terminplan >](../area_modules/Project_Schedule.de.md)<br>
[Kursbaustein "BigBlueButton" >](../learningresources/bigbluebutton/index.de.md)<br>
[Kursbaustein "Microsoft Teams" >](../learningresources/Course_Element_Microsoft_Teams.de.md)

**Weiterführend**<br>
[Toolbar >](../learningresources/Course_Settings_Toolbar.de.md)<br>
[Gruppenadministration >](../groups/Group_Administration/index.de.md)<br>
[Kursbaustein "Kalender" >](../learningresources/Course_Element_Calendar.de.md)<br>
[Core-Konfiguration: Übersicht >](../../manual_admin/administration/Core_functions/index.de.md)

**youtube**<br>
[Kurskalender](<https://www.youtube.com/embed/tfx6UCYw8t8>)


[Zum Seitenanfang ^](#calendar)