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

Um einen neuen Termin hinzuzufügen, klicken Sie in der Ansicht "Woche" oder "Tag" auf die Uhrzeit, zu der der Termin beginnt, in der Ansicht "Monat" auf den Tag. Es öffnet sich der Dialog "Termindetails". Ein Klick in der Ansicht "Monat" legt einen ganztägigen Termin an, das Feld "Ganztags" ist dann schon eingeschaltet.

![Die neun Angaben eines Termins von oben nach unten, von Kalender bis Links, darunter die Schaltflächen Speichern und Abbrechen](assets/pers_menu_calendar_details_v1_de.png){ class="shadow lightbox" title="Dialog Termindetails" }

1. Im Feld "Kalender" oben wählen Sie, in welchem Kalender Sie den Termin erstellen. Zur Wahl stehen die Kalender, in denen Sie Termine anlegen dürfen, etwa Ihr persönlicher Kalender, ein Gruppen- oder ein Kurskalender.

2. Zu den "Termindetails" gehört zwingend ein Titel.

3. Auch ein Start- und Enddatum ist eine Pflichtangabe. Mit dem Toggle-Button "Ganztags" blenden Sie die Uhrzeit-Felder aus und erstellen einen ganztägigen Termin.

4. Im Auswahlfeld "Wiederholung" legen Sie fest, ob sich der Termin wiederholt, siehe [Wiederholung (Serientermine)](#recurring_events).

5. Im Feld "Ort" halten Sie fest, wo der Termin stattfindet.

6. Mit dem Auswahlfeld "Farbe" geben Sie diesem Termin eine eigene Farbe. Welche Farben zur Wahl stehen, zeigt [Barrierefreiheit: Farben](../basic_concepts/Accessibility_Colors.de.md#color_chooser).

7. Im Feld "Beschreibung" ergänzen Sie weitere Angaben zum Termin.

8. Im Feld "Sichtbarkeit" legen Sie fest, wer den Termin mit welchen Angaben sieht, siehe [Sichtbarkeit](#visibility).

9. Im Abschnitt "Links" verknüpfen Sie den Termin über "Link hinzufügen" mit einer Webseite ("Externer Link") oder mit einem Dokument der Bibliothek ("Link zum Bibliotheksdokument", wenn Systemadministrator:innen die Bibliothek eingeschaltet haben).


Einen Termin bearbeiten oder löschen Sie nachträglich, indem Sie auf den Termin und anschliessend auf die Schaltfläche "Bearbeiten" klicken. Im Dialog "Termindetails" steht dann zusätzlich die Schaltfläche "Termin löschen".

In den Ansichten "Monat", "Woche" und "Tag" verschieben Sie einen Termin, indem Sie ihn mit der Maus auf einen anderen Tag oder eine andere Uhrzeit ziehen.


!!! info "Wichtig"

    In einem Kurskalender setzt OpenOlat beim neuen Termin im Abschnitt "Links" den "Link zum Kurs" selbst, in einem Gruppenkalender den "Link zur Gruppe".

    Einen Link zu einem Kursbaustein fügen Sie mit `Link hinzufügen > Link zum Kurselement` hinzu, "Kurselement" steht hier für Kursbaustein. Der Eintrag erscheint, wenn Sie im Feld "Kalender" einen Kurskalender wählen. Bei einem Gruppenkalender erscheint er, wenn Sie den Kalender in der Gruppe oder im Kurs öffnen und die Gruppe einem Kurs zugeordnet ist.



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
3. **Ausgewählte Kalender**<br> Gruppen-, Kurs- und importierte Kalender, die Sie in der [Kalenderliste](#list) in der Spalte "Anzeigen" eingeschaltet haben.

Welche Kalender Sie in einem anderen Kalenderprogramm sehen, wählen Sie getrennt von der Spalte "Anzeigen", siehe [OpenOlat-Kalender weitergeben](#share).

[Zum Seitenanfang ^](#calendar)

---


## Kalenderliste {: #list}

In der Kalenderliste bestimmen Sie, welche Kalender Sie gemeinsam sehen und in welcher Farbe. Sie öffnen sie mit dem Symbol "Einstellungen" :o_icon_o_icon_customize: in der Kopfzeile des Kalenders.

![Markiert ist das Zahnrad-Symbol in der Kopfzeile des Kalenders, zwischen dem Drucksymbol und dem Feedsymbol: Es öffnet die Kalenderliste](assets/pers_menu_calendar_list_open_v1_de.png){ class="shadow lightbox" title="Kopfzeile des Kalenders" }

In der Kalenderliste finden Sie alle Kalender, die im gerade geöffneten Kalender angezeigt werden können: persönliche, Gruppen-, Kurs- und importierte Kalender.

![Spalte Typ mit Symbol für persönlichen, externen, Kurs- und Gruppenkalender, daneben Farbe, Name, Kennzeichen und Anzeigen](assets/pers_menu_calendar_list_v1_de.png){ class="shadow lightbox" title="Kalenderliste" }

Die Spalte "Typ" zeigt mit einem Symbol, um welche Art Kalender es sich handelt: persönlicher Kalender, Gruppenkalender, Kurskalender oder importierter Kalender.

Zur besseren Unterscheidung wählen Sie für jeden Kalender in der Spalte "Farbe" eine Farbe aus der Farbauswahl. Zur Wahl stehen dieselben Farben wie bei einem Termin, siehe [Barrierefreiheit: Farben](../basic_concepts/Accessibility_Colors.de.md#color_chooser).

Bei Kurskalendern zeigt die Spalte "Kennzeichen" das Kennzeichen des Kurses.

Zu jedem dieser Kalender stellen Sie in der Spalte "Anzeigen" mit einem Toggle-Button ein, ob seine Termine im Kalender erscheinen. Mit den Schaltflächen "Alle anzeigen" und "Alle ausblenden" schalten Sie alle Kalender der Liste gemeinsam ein oder aus. [:octicons-tag-16:{ title="ab Release 18.1 (OO-7314)" }](https://track.frentix.com/issue/OO-7314)

Mit dem Feedsymbol :o_icon_o_icon_rss: in der Zeile eines Kalenders erhalten Sie die URL, mit der Sie diesen einen Kalender in einem anderen Kalenderprogramm einbinden, siehe [OpenOlat-Kalender weitergeben](#share).

Über die 3 Punkte :o_icon_o_icon_actions: am Ende einer Zeile importieren Sie Termine in diesen Kalender, mit "Datei importieren" aus einer Datei oder mit "Kalender via URL importieren" über eine URL. Mit "Kalender zurücksetzen" löschen Sie alle Termine des Kalenders endgültig, ausgenommen die [managed Termine](#managed). Diese drei Einträge erscheinen beim persönlichen Kalender und bei jedem Kurs- oder Gruppenkalender, in dem Sie Termine anlegen dürfen.

"Importierte Kalender löschen" erscheint in zwei Fällen: Bei einem importierten Kalender entfernt der Eintrag den ganzen Kalender aus der Liste. Bei einem anderen Kalender erscheint er, sobald Sie Termine in ihn importiert haben, und entfernt diese Termine wieder.

Hat ein Kalender einen [iCal Feed-Link](#share), machen Sie die URL mit "iCal Feed-Link löschen" ungültig. Klicken Sie danach wieder auf das Feedsymbol, erhalten Sie eine neue URL.

[Zum Seitenanfang ^](#calendar)

---


## Kalender zur Kalenderliste hinzufügen  {: #add_to_list}

OpenOlat fügt die Kalender Ihrer Kurse und Gruppen der Kalenderliste des persönlichen Kalenders standardmässig hinzu. Einen weiteren Kalender, etwa aus einem anderen Kalenderprogramm, importieren Sie in der Kalenderliste des persönlichen Kalenders mit den Schaltflächen oberhalb der Liste.

Mit der Schaltfläche "Datei importieren" importieren Sie eine Kalenderdatei (.ics).<br>
Mit Klick auf den kleinen Pfeil daneben erscheint der Eintrag "Kalender via URL importieren". Im Dialog dazu geben Sie dem Kalender einen Namen, tragen unter "Öffentliche Kalender-Adresse (URL im iCal-Format)" die URL ein und klicken auf "Speichern".

![Markiert ist die Schaltfläche Datei importieren oben rechts in der Kalenderliste, daneben das geöffnete Pfeilmenü mit dem Eintrag Kalender via URL importieren](assets/pers_menu_calendar_list_add_v1_de.png){ class="shadow lightbox" title="Kalenderliste, Schaltfläche Datei importieren" }

Ein Kalender, den Sie per URL importieren, muss über das öffentliche Internet erreichbar sein. Ist in der System-Administration der Schutz "SSRF-Mitigation" eingeschaltet, weist OpenOlat Adressen aus dem lokalen Netz ab, etwa einen Kalenderserver im Netz Ihrer Organisation. Beim Import als neuer Kalender erscheint dann die Meldung "Die Kalender-Datei konnte nicht geschrieben werden. Bitte versuchen Sie es später nochmals.", beim Import über die 3 Punkte in einen bestehenden Kalender die Meldung "Das Kalender-Dateiformat ist nicht korrekt. Bitte überprüfen Sie die URL." Dieselben Meldungen erscheinen auch bei einer falschen Adresse oder einem Netzwerkfehler. Eine Adresse aus dem lokalen Netz lässt sich nur über eine Ausnahme in der Serverkonfiguration freigeben, siehe [Sicherheit](../../manual_admin/administration/Login_Security.de.md#ssrf). Für eine Änderung wenden Sie sich an Ihre Organisation. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)


!!! info "Beachten Sie:"

    Ein Kalender, den Sie mit den Schaltflächen oberhalb der Liste importieren, erhält eine eigene Zeile in der Kalenderliste. Sie geben ihm eine eigene Farbe und schalten seine Termine in der Spalte "Anzeigen" ein oder aus.

    Mit "Datei importieren" oder "Kalender via URL importieren" unter den 3 Punkten am Ende einer Zeile übernehmen Sie die Termine in diesen bestehenden Kalender. Sie gehören danach zu ihm und erscheinen, wenn er in der Spalte "Anzeigen" eingeschaltet ist. Mit "Importierte Kalender löschen" unter den 3 Punkten entfernen Sie sie wieder.

    **Empfehlung:**<br> Importieren Sie einen Kalender mit den Schaltflächen oberhalb der Liste, wenn Sie seine Termine getrennt erkennen und ein- oder ausblenden möchten.



!!! tip "Tipp"

    Die Termine eines Kalenders erscheinen, sobald Sie ihn in der Kalenderliste in der Spalte "Anzeigen" einschalten. Wirkt Ihr Kalender leer, prüfen Sie zuerst diese Spalte.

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

Wenn Sie Ihre OpenOlat-Termine in einem anderen Kalenderprogramm sehen möchten, etwa im Google-Kalender, binden Sie die OpenOlat-Kalender über iCal ein, einen Standard für den Austausch von Terminen. Dafür kopieren Sie eine URL aus OpenOlat und fügen sie in Ihrem Kalenderprogramm ein. Das Feedsymbol :o_icon_o_icon_rss: liefert diese URL an zwei Orten:

* **In der Kopfzeile des Kalenders:** Das Fenster "Persönlicher aggregierter iCal Feed-Link" zeigt eine URL für mehrere Kalender auf einmal und die Zahl der Kalender, die sie enthält. Welche Kalender dazugehören, bestimmen Sie mit "Kalenderauswahl anpassen": In der Liste "Ausgewählte Kalender für iCal Feed-Link" schalten Sie jeden Kalender in der Spalte "Aggregiert" ein oder aus. Im Kurs- und im Gruppenkalender zeigt das Fenster zusätzlich den iCal Feed-Link dieses einen Kalenders.
* **In der Zeile eines Kalenders in der [Kalenderliste](#list):** Die URL enthält nur diesen einen Kalender.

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