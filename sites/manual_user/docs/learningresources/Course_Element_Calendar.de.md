# Kursbaustein "Kalender" {: #cal}


## Steckbrief

Name | Kalender
---------|----------
Icon | :o_icon_o_cal_icon:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | [Verwaltung und Organisation](Course_Elements/Administration_and_Organisation/index.de.md)
Verwendungszweck | Einbettung des Kurskalenders in die Kursstruktur (Kursmenü)
Bewertbar | nein
Spezialität / Hinweis |



Mit dem Kursbaustein "Kalender" zeigen Sie den [Kurskalender](Course_Settings_Toolbar.de.md#calendar) direkt in der Kursstruktur an, zum Beispiel an der Stelle, an der die Teilnehmenden die Unterlagen einer Woche finden. Sie können den Kursbaustein auch mehrmals einfügen. Jeder Kursbaustein "Kalender" zeigt denselben Kurskalender.

![Teilnehmende sehen die Termine des Kurses in der Monatsansicht und wechseln bei Bedarf zu Woche, Tag oder Jahr](assets/course_element_calendar_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Kalender aus Sicht der Teilnehmenden · 2026.12.24" }

In vielen Kursen, besonders in [Lernpfadkursen](Learning_path_course/index.de.md), ist der Kalender in der Toolbar die einfachere Wahl. Sie schalten ihn mit der Checkbox "Kurskalender" ein:<br>
`Kurs > Administration > Einstellungen > Tab "Toolbar"`<br>
[Mehr zum Kalender in der Toolbar >](Course_Settings_Toolbar.de.md#calendar)

!!! info "Wichtig"

    Fehlt der Kursbaustein "Kalender" im Kurseditor, wenden Sie sich an Ihre Organisation. Systemadministrator:innen schalten ihn in der System-Administration mit der Checkbox "Kursbaustein einschalten" ein: `Administration > Core-Konfiguration > Kalender`.

Welches Datum der Kalender beim Öffnen zeigt und wer Termine bearbeitet, legen Sie im Kurseditor fest:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Kalender" > Tab "Kalender-Konfiguration"`

Unter "Angezeigtes Datum" wählen Sie zwischen "Aktuelles Datum" und "Datum fest wählen": Der Kalender öffnet dann beim heutigen Datum oder bei dem Datum, das Sie festlegen.

Unter "Termine bearbeiten" legen Sie mit Häkchen fest, ob neben den Besitzer:innen auch Betreuer:innen und Teilnehmende Termine erstellen und bearbeiten dürfen. Standardmässig haben die Betreuer:innen dieses Recht, Teilnehmende lesen die Termine. Änderungen in diesem Tab speichert OpenOlat sofort. Teilnehmende sehen sie, sobald Sie den Kurs [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).

![Mit "Datum fest wählen" und dem 11.01.27 öffnet der Kalender im Januar 2027; Termine bearbeiten neben den Besitzer:innen nur die Betreuer:innen](assets/course_element_calendar_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Kalender, Tab Kalender-Konfiguration · 2026.12.24" }

Mit dem Schalter "Erweiterte Konfiguration anzeigen" geben Sie das Recht auch einzelnen Personen oder Gruppen und begrenzen es bei Bedarf zeitlich, etwa auf ein Semester. Anstelle der Häkchen erscheint dann eine Tabelle mit einer Zeile je Rolle, Person oder Gruppe und den Spalten "Beginn" und "Ende". Weitere Zeilen fügen Sie mit "Benutzer:innen hinzufügen" und "Gruppen hinzufügen" ein. Schalten Sie die erweiterte Konfiguration wieder aus, löscht OpenOlat nach einer Rückfrage die Einstellungen dieser Tabelle.

Den Kurskalender sehen die Mitglieder des Kurses automatisch auch in ihrem [persönlichen Kalender](../personal_menu/Calendar.de.md).

Die Einstellung "Termine bearbeiten" gilt für diesen Kursbaustein. Im Kalender der Toolbar bearbeiten Betreuer:innen Termine, wenn die Option "Betreuer:innen dürfen den Kalender bearbeiten" eingeschaltet ist: `Kurs > Administration > Einstellungen > Tab "Toolbar"`. Beide Wege zeigen dieselben Termine, die Rechte legen Sie je Weg fest. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9968)" }](https://track.frentix.com/issue/OO-9968)

Als Übersicht über eine Semesterwoche dient der Kalender, wenn Sie das Datum fest wählen und die Termine mit Kursbausteinen verknüpfen. Wie das geht, zeigt die Seite [Toolbar](Course_Settings_Toolbar.de.md#calendar).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../personal_menu/Calendar.de.md)

**Weiterführend**<br>
[Kurseinstellungen >](Course_Settings/index.de.md)<br>
[Kursbaustein "Terminplanung" >](../learningresources/Course_Element_Appointment_Scheduling.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)

[Zum Seitenanfang ^](#cal)
