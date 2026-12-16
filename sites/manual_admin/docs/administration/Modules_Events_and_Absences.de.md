# Modul Termine und Absenzen {: #module_events_and_absences}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Aktivierung.

Mit dem Modul "Termine und Absenzen" erfassen Kurse ihre Termine sowie die Anwesenheit und die Absenzen der Teilnehmenden. Nach einer Neuinstallation ist das Modul ausgeschaltet; nutzbar ist es, sobald es in der System-Administration aktiviert ist. Systemadministrator:innen finden die Konfiguration unter:<br>
`Administration > Module > Termine und Absenzen`

Nach der Aktivierung stehen zusätzliche Einstellungen für die systemweite Konfiguration zur Verfügung. Läuft Ihr OpenOlat nicht bei frentix, schalten Systemadministrator:innen das Modul dort selbst ein.

## Steckbrief

Name | Termine und Absenzen
---------|----------
Verfügbar seit | Release 12.0 (OO-2636)
Voreinstellung | ausgeschaltet
Steuert | Termine und Absenzen in Kursen ([Termine und Absenzen](../../manual_user/learningresources/Events_and_absences.de.md)), die kursübergreifende [Absenzenverwaltung](../../manual_user/area_modules/Absence_Management.de.md) und für Teilnehmende das persönliche Werkzeug [Absenzen](../../manual_user/personal_menu/Absences.de.md)
Spezialität / Hinweis | Auf Instanzen, die frentix betreibt, kann die Voreinstellung abweichen.


[Zum Seitenanfang ^](#module_events_and_absences)

---

## Tab Konfiguration

![Schalter für das Modul und Absenzen-Option auf oberster Ebene, darunter Konfiguration auf Kursebene mit den Optionen Schreibgeschützt und Überschreibbar.](assets/modules_events_and_absences_config_course_level_v3_de.png){ class="shadow lightbox" title="Tab Konfiguration auf der Seite Termine / Absenzen" }

Die obersten zwei Optionen gelten für das ganze System. Sie stehen ausserhalb der Sektion "Konfiguration auf Kursebene".

**Modul "Termin- und Absenzenverwaltung"**: Der Schalter für das ganze Modul. Steht er auf "aus", sind alle weiteren Optionen dieses Tabs ausgeblendet und Kurse können die Termin- und Absenzenverwaltung nicht einschalten.

**Absenzen / Abmeldungen / Dispensen einschalten**: Bewirkt, dass Betreuende unter `Coaching > Termine` das Tab "Meldungen" angezeigt bekommen.

### Konfiguration auf Kursebene [:octicons-tag-16:{ title="ab Release 20.3.8 / 21.0.2 (OO-9676)" }](https://track.frentix.com/issue/OO-9676)

Diese Sektion setzt die Vorgabewerte für alle Kurse. Die Option "Standardkonfiguration" bestimmt, ob Kursbesitzende diese Werte pro Kurs ändern dürfen.

#### Standardkonfiguration {: #default_configuration }

Zur Auswahl stehen zwei Optionen.<br>
**Schreibgeschützt**: "Die Konfiguration ist schreibgeschützt und kann nicht geändert werden." Kurse übernehmen die hier gesetzten Vorgabewerte und können sie nicht ändern.<br>
**Überschreibbar**: "Die Konfiguration kann in den Kurseinstellungen überschrieben werden." Kursbesitzende dürfen die Vorgabewerte pro Kurs anpassen unter `Kurs > Administration > Einstellungen > Durchführung`.<br>
Die Auswahl gilt nur für die nachfolgenden Optionen dieser Sektion. Ausgenommen sind "Safe Exam Browser - Art der Benutzung" und "Herunterladbare Konfigurationsdatei": Diese beiden Einstellungen gelten für alle Kurse, auch bei "Überschreibbar". Die Werte der "Globalen Konfiguration" sind davon nicht betroffen und gelten immer systemweit.

#### Anwesenheitskontrolle einschalten {: #roll_call_enabled }

Nur mit dieser Option lässt sich eine Anwesenheitskontrolle durchführen. Dozierende sehen dann die Teilnehmenden und die Kontrollkästchen.

#### Berechnung der Anwesenheitsquote {: #attendance_rate_calculation }

Wenn diese Option eingeschaltet ist, wird die Anwesenheitsquote in Prozent berechnet.

#### Absenzenquote global in % {: #global_absence_rate }

Trotz der Beschriftung "Absenzenquote" tragen Sie hier die geforderte Anwesenheit ein, nicht die erlaubte Absenz: Der Wert gibt an, wie viel Prozent Anwesenheit eine Person mindestens braucht, um die Bedingungen eines Kurses zu erfüllen. Voreingestellt sind 80 Prozent.

#### Kalender der Dozent:innen synchronisieren {: #teacher_calendar_sync }

Dozierende sind Betreuer:innen des Kurses, die Kursbesitzende einem Termin zuweisen ([Dozent:innen verwalten](../../manual_user/learningresources/Events_and_absences.de.md#manage_teachers)). Mit dieser Option bekommen sie Einträge in ihrem persönlichen Kalender (nicht im Kurskalender) für diejenigen Termine, bei welchen sie als Dozierende zugewiesen sind.

#### Kurskalender synchronisieren {: #course_calendar_sync }

Mit dieser Option zeigt der Kurskalender die erfassten Termine direkt an, für alle Teilnehmenden, Dozierenden und Kursbesitzer:innen.

#### Termin kann als Prüfung markiert werden {: #event_as_exam }

Das Hilfe-Symbol neben der Option zeigt den Text "Wenn diese Option aktiviert ist, kann der Termin als 'Prüfung' markiert werden. Ein markierter Termin wird im Prüfungsmodus durchgeführt, optional mit SEB."<br>
Die Option ist der Vorgabewert für alle Kurse. Sie gilt in jedem Kurs, der unter `Kurs > Administration > Einstellungen > Durchführung` die Standardkonfiguration nicht überschreibt. Steht sie auf aus, fehlt in diesen Kursen der Eintrag "Als Prüfung markieren" im 3-Punkte-Menü der Termine: für Kursbesitzer:innen in der Kurs-Administration und für Betreuer:innen in der Kurs-Toolbar. Ein Hinweis auf die Ursache erscheint im Kurs nicht. Weitere Gründe für einen fehlenden Eintrag beschreibt das Benutzerhandbuch: [Wenn "Als Prüfung markieren" fehlt](../../manual_user/learningresources/Toolbar_Events.de.md#mark_as_exam_missing)<br>
Die Option selbst erscheint nur, wenn der Prüfungsmodus systemweit eingeschaltet ist. Den Schalter "Prüfungsmodus einschalten" finden Sie in der System-Administration unter:<br>
`Administration > e-Assessment > Prüfungsverwaltung`<br>
Die nachfolgenden Felder "Vorlaufzeit", "Nachlaufzeit", "Erlaubte IP-Adressen", "Safe Exam Browser - Art der Benutzung" und "Herunterladbare Konfigurationsdatei" erscheinen, wenn "Standardkonfiguration" auf "Überschreibbar" steht oder wenn "Termin kann als Prüfung markiert werden" eingeschaltet ist. Sie sind nur dann alle ausgeblendet, wenn "Standardkonfiguration" auf "Schreibgeschützt" steht und die Option ausgeschaltet ist.<br>
Die Felder setzen die Vorgabewerte für den Prüfungsmodus, der entsteht, wenn ein Termin als Prüfung markiert wird. "Vorlaufzeit" und "Nachlaufzeit" sind die Minuten, während derer OpenOlat vor Beginn und nach Ende der Prüfung für die Teilnehmenden gesperrt ist. "Erlaubte IP-Adressen" beschränkt den Zugang zur Prüfung auf die eingetragenen Adressen. Die Felder im Prüfungsmodus beschreibt das Benutzerhandbuch: [Prüfungsmodus aus einem Termin](../../manual_user/learningresources/Assessment_mode.de.md#exam_from_event)

#### Safe Exam Browser - Art der Benutzung {: #seb_type_of_use }

Legt fest, woher Prüfungsmodi aus Terminen die Einstellungen des Safe Exam Browser beziehen: aus einer Konfigurationsvorlage oder aus manuell erfassten Keys. Die gewählte Art gilt für alle Kurse. Kurse können sie nicht überschreiben, auch nicht bei "Überschreibbar". Wirksam wird die Art im Dialog, der beim Markieren eines Termins als Prüfung erscheint.<br>
**Aus Vorlage (empfohlen)**: Im Dialog steht nach dem Einschalten von "Safe Exam Browser verwenden" das Feld "Konfiguration" mit den aktiven Vorlagen. Die [Konfigurationsvorlagen](e-Assessment_AssessmentMgmt.de.md#tab_seb) pflegen Systemadministrator:innen in der System-Administration unter `Administration > e-Assessment > Prüfungsverwaltung`, Tab "Safe-Exam-Browser-Konfiguration".<br>
**Mit manuellen Keys**: Im Dialog steht das schreibgeschützte Feld "Safe Exam Browser Keys". Den systemweiten Vorgabewert erfassen Sie direkt unter dieser Einstellung im Feld "Safe Exam Browser Key". Kursweit lässt er sich überschreiben im Feld ["Safe Exam Browser Key"](../../manual_user/learningresources/Course_Settings_Execution.de.md#seb_key) unter `Kurs > Administration > Einstellungen > Durchführung`.

!!! note "Hinweis: Wirkung im Kurs"

    Ob eine Prüfung den Safe Exam Browser verlangt, bestimmt diese Einstellung nicht. Das entscheidet im Kurs, wer den Termin als Prüfung markiert, mit dem Schalter "Safe Exam Browser verwenden" im Dialog der Prüfung. Bei "Aus Vorlage (empfohlen)" wählt die Person dort zusätzlich im Feld "Konfiguration" eine der aktiven Vorlagen; die als Standard markierte Vorlage ist vorausgewählt.

    Prüfungsmodi, die nicht aus einem Termin entstehen, sind von dieser Einstellung unabhängig. Dort wird die Art pro Prüfungsmodus im Feld "SEB-Konfiguration" gewählt:<br>
    `Kurs > Administration > Prüfungsverwaltung`

    Kursbesitzende schalten die Termin- und Absenzenverwaltung im Kurs ein: [Konfiguration Termin- und Absenzenverwaltung im Kurs](../../manual_user/learningresources/Course_Settings_Execution.de.md#config_event_and_absence_management). Wo der Eintrag "Als Prüfung markieren" steht, wer ihn nutzen kann und warum er fehlen kann, beschreibt das Benutzerhandbuch: [Toolbar: Termine, Termin als Prüfung markieren](../../manual_user/learningresources/Toolbar_Events.de.md#mark_event_as_exam)

#### Herunterladbare Konfigurationsdatei {: #seb_downloadable_config }

Diese Option erscheint bei der Art "Aus Vorlage (empfohlen)". Sie legt für alle Prüfungen aus Terminen fest, ob Teilnehmende die Konfigurationsdatei des Safe Exam Browser herunterladen können. Im Dialog der Prüfung lässt sich der Wert nicht ändern. Die Datei ist wichtig, wenn die Teilnehmenden für die Prüfung eigene Geräte verwenden (BYOD).


### Globale Konfiguration

![Systemweite Vorgaben zu Fristen, entschuldigten Absenzen und Rekursen, die kein Kurs überschreiben kann.](assets/modules_events_and_absences_global_config_v1_de.png){ class="shadow lightbox" title="Sektion Globale Konfiguration im Tab Konfiguration" }

Diese Werte gelten für alle Kurse. Kurse können sie nicht überschreiben.

#### Tageserfassung Absenzen {: #daily_absence_recording }

Legt fest, ab wann Dozierende Absenzen erfassen dürfen. "Nein, erst ab Startzeit des Termins" gibt den Termin erst zu seiner Startzeit frei. "Ja, Absenzerfassung für alle Termine des aktuellen Tages erlauben" gibt alle Termine des laufenden Tages frei.

#### Termine partiell durchgeführt zulassen {: #partially_done }

Beim Abschliessen eines Termins kann unter "Effektive Einheiten" die Anzahl Einheiten ausgewählt werden, welche tatsächlich durchgeführt worden sind. Die Anwesenheitsquote wird dadurch auch nur partiell berechnet.

#### Terminstatus {: #event_status }

Wenn diese Option gewählt wird, können ganze Termine abgesagt werden. Ein abgesagter Termin zählt dann nicht zur Anwesenheitsquote.

#### Default Anzahl von geplanten Einheiten {: #default_planned_lectures }

Die Anzahl Einheiten, die ein neuer Termin voreingestellt erhält. 12 ist die maximale Anzahl von Einheiten pro Tag.

#### Erinnerungsfunktion einschalten {: #reminder_enabled }

Hiermit wird die Erinnerungsfunktion aktiviert. Anschliessend sind die Erinnerungs- und die Sperrfrist zu definieren.

#### Erinnerungsfrist {: #reminder_period }

Hier wird die Erinnerungsfrist in Anzahl Tagen eingetragen. Nachdem diese Anzahl Tage erreicht worden ist, wird die Dozent:in daran erinnert, die Anwesenheitskontrolle durchzuführen. Ein Tag entspricht 24 Stunden und die Zählung beginnt beim eingetragenen Ende des Termins.

#### Sperrfrist {: #auto_close_period }

Wiederum wird die Anzahl Tage eingetragen. Nachdem diese Frist abgelaufen ist, wird der Status des Termins automatisch auf erledigt gesetzt. Die bereits eingetragene Anwesenheitskontrolle wird gespeichert. Falls nichts eingetragen ist, werden alle Teilnehmenden als anwesend gespeichert. Die Sperrfristzählung beginnt am Folgetag, nachdem der Termin die Endzeit erreicht hat und läuft bis am Ende des Tages.

#### Entschuldigte Absenzen {: #authorized_absences }

Diese Option erlaubt Absenzen zu entschuldigen. Wenn diese Option nicht aktiviert ist, gelten alle Absenzen als unentschuldigt.

#### Entschuldigte Absenzen als anwesend zählen {: #authorized_absences_as_attendance }

Mit dieser Option zählen entschuldigte Absenzen und Dispense für die Berechnung der Anwesenheitsquote als anwesend.

#### Dispense als anwesend zählen {: #dispensations_as_attendance }

Mit dieser Option zählen Dispense für die Berechnung der Anwesenheitsquote als anwesend. Die Option erscheint nur, solange "Entschuldigte Absenzen als anwesend zählen" ausgeschaltet ist.

#### Absenzen standardmässig als entschuldigt zählen {: #absences_default_authorized }

Grundsätzlich gelten eingetragene Absenzen als unentschuldigt. Diese Option setzt alle eingetragenen Absenzen automatisch auf entschuldigt. Falls dies nicht zutrifft, muss die Absenz manuell auf unentschuldigt gesetzt werden.

#### Kursbesitzer:innen dürfen alle Kurse in Elementen sehen {: #owner_view_all_courses }

Betrifft die Terminliste eines Elements im Course Planner. Ein Element ist ein Baustein in der Struktur eines Produkts, etwa ein Semester, ein Modul oder eine Durchführung; in die Elemente sind die Kurse eingehängt. Die Option wirkt auf Elementbesitzer:innen, auch wenn die Beschriftung Kursbesitzer:innen nennt. Ist sie ausgeschaltet, sehen Elementbesitzer:innen dort nur die Kurse, an denen sie selbst beteiligt sind. Ist sie eingeschaltet, sehen sie alle Kurse des Elements mit Terminen. Kursplaner:innen, Administrator:innen, Principals und Produktbesitzer:innen sehen immer alle Kurse.

#### Rekursmöglichkeit gewähren {: #appeal_enabled }

Ist diese Option eingeschaltet, bekommen die Teilnehmenden die Möglichkeit, für eine eingetragene Absenz Rekurs einzureichen. Dies kann beispielsweise notwendig sein, wenn eine Absenz im Nachhinein als entschuldigt anerkannt wird oder wenn die Dozent:in eine Absenz falsch eingetragen hat.

#### Rekursfrist {: #appeal_period }

Die Rekursfrist beginnt, sobald der Termin erledigt ist. Entweder hat die Dozent:in den Termin manuell auf erledigt gesetzt oder die Sperrfrist ist abgelaufen und der Termin wurde automatisch auf erledigt gesetzt. Die Zählung der Tage beginnt am Folgetag, nachdem der Status des Termins auf erledigt gesetzt worden ist. Anschliessend werden ganze Tage gezählt, Rekursfristschluss ist jeweils am Ende des Tages.

#### Anzeige in Kursen {: #display_in_courses }

Legt fest, welche Termine Dozierende im Kurs sehen: "Termine aller Dozent:innen" oder "Nur meine Termine".


[Zum Seitenanfang ^](#module_events_and_absences)

---


## Tab Berechtigungen

In diesem Tab legen Sie fest, was Dozierende, Klassenlehrpersonen und Teilnehmende bei Terminen und Absenzen tun dürfen. Diese Rechte werden systemweit vergeben. Ein kursspezifisches Recht für Termine und Absenzen gibt es nicht.

Klassenlehrpersonen haben im Course Planner die Rolle Klassenlehrer:in. Sie betreuen die Teilnehmenden einer Durchführung über alle Kurse der Durchführung hinweg, auch wenn sie in den einzelnen Kursen nicht als Betreuer:innen eingetragen sind. Diese Teilnehmenden sind die "von ihnen betreuten Personen" in den Rechten unten. Die Rolle wird beim Element im Course Planner vergeben: [Rollen und Rechte im Course Planner](../../manual_user/area_modules/Course_Planner/index.de.md#roles_rights).

??? info "Was Betreuende dürfen"

    Betreuende finden keinen Eintrag in der Kurs-Administration, sondern das Werkzeug "Termine" in der Kurs-Toolbar. Sie erfassen dort Anwesenheiten und Absenzen und können ihre Termine ebenfalls als Prüfung markieren. Diese Sicht beschreibt das Benutzerhandbuch: [Toolbar: Termine, Aufruf als Betreuer:in](../../manual_user/learningresources/Toolbar_Events.de.md#call_as_coach)

    Ob Dozierende Absenzen entschuldigen, Meldungen erfassen oder Rekurse einsehen und bewilligen dürfen, legt dieser Tab fest.

    Im Kurs steuern Besitzende, wer einem Termin als Dozent:in zugewiesen ist: [Dozent:innen verwalten](../../manual_user/learningresources/Events_and_absences.de.md#manage_teachers). Betreuende sehen ihre eigenen Termine; die Einstellung "Anzeige in Kursen" in der Globalen Konfiguration legt fest, ob zusätzlich die Termine der anderen Dozierenden angezeigt werden können.

![Drei Rechteblöcke für Dozierende, Klassenlehrpersonen und Teilnehmende, alle systemweit vergeben.](assets/modules_events_and_absences_tab_permissions_v1_de.png){ class="shadow lightbox" title="Tab Berechtigungen auf der Seite Termine / Absenzen" }

### Dozent:innen / Klassenlehrer:innen Berechtigungen

Unter diesem Titel stehen alle drei Rechteblöcke, auch das Recht der Teilnehmenden ganz unten. Einige Rechte erscheinen erst, wenn die zugehörige Option der Globalen Konfiguration eingeschaltet ist: die Rechte zum Entschuldigen mit ["Entschuldigte Absenzen"](#authorized_absences), die Rechte zu Rekursen und "Teilnehmer:innen dürfen sich abmelden" mit ["Rekursmöglichkeit gewähren"](#appeal_enabled).

#### Dozent:innen dürfen Absenzen entschuldigen {: #teacher_authorize_absence }

Dozierende können eine erfasste Absenz als entschuldigt kennzeichnen.

#### Dozent:innen dürfen Rekurse einsehen {: #teacher_see_appeal }

Dozierende sehen die Rekurse zu ihren eigenen Terminen.

#### Dozent:innen dürfen Rekurse bewilligen {: #teacher_authorize_appeal }

Dozierende können einen Rekurs annehmen oder ablehnen.

#### Dozent:innen dürfen Meldungen erfassen {: #teacher_record_notice }

Dozierende können Abmeldungen, Dispensen und Absenzen ohne Abmeldung erfassen.

#### Klassenlehrer:innen dürfen Absenzen einsehen {: #mastercoach_see_absence }

Klassenlehrpersonen sehen die Absenzen der von ihnen betreuten Personen.

#### Klassenlehrer:innen dürfen Meldungen erfassen {: #mastercoach_record_notice }

Klassenlehrpersonen können Abmeldungen, Dispensen und Absenzen ohne Abmeldung erfassen.

#### Klassenlehrer:innen dürfen Absenzen entschuldigen {: #mastercoach_authorize_absence }

Klassenlehrpersonen können eine erfasste Absenz als entschuldigt kennzeichnen.

#### Klassenlehrer:innen dürfen Rekurse einsehen {: #mastercoach_see_appeal }

Klassenlehrpersonen sehen die Rekurse der von ihnen betreuten Personen.

#### Klassenlehrer:innen dürfen Rekurse bewilligen {: #mastercoach_authorize_appeal }

Klassenlehrpersonen können einen Rekurs annehmen oder ablehnen.

#### Klassenlehrer:innen dürfen Termine wiederöffnen {: #mastercoach_reopen_events }

Klassenlehrpersonen können einen abgeschlossenen Termin erneut öffnen, um die Anwesenheitskontrolle zu korrigieren.

#### Teilnehmer:innen dürfen sich abmelden {: #participant_notice }

Teilnehmende können sich selbst von einem Termin abmelden.



[Zum Seitenanfang ^](#module_events_and_absences)

---


## Tab Begründungen Termine

Termine können automatisch oder manuell beendet werden. Wird ein Termin z.B. früher beendet, soll dafür ein Grund angegeben werden. Beim Abschliessen oder Absagen eines Termins wird der Grund im Feld "Begründung" aus einer Liste ausgewählt.

Die zur Auswahl stehenden Begriffe und Beschreibungen für diese Begründungen können hier durch Systemadministrator:innen definiert werden.

Werden hier keine Begründungen hinterlegt, erscheint die Begründungsauswahl beim Schliessen des Termins nicht.


[Zum Seitenanfang ^](#module_events_and_absences)

---


## Tab Begründungen Absenzen [:octicons-tag-16:{ title="ab Release 14.1 (OO-4155)" }](https://track.frentix.com/issue/OO-4155)

Im Kurs erfassen Besitzer:innen und Betreuer:innen Absenzen. Für die Begründung der Absenzen kann dabei aus verschiedenen Begriffen ausgewählt werden, wie z.B. "Krankheit", "Unfall", "Dozent:in krank", u.ä.

Diese dort angebotene Auswahl an Begriffen und Beschreibungen kann hier definiert werden.

[Zum Seitenanfang ^](#module_events_and_absences)

---


## Tab Report

Hier können Reports für bestimmte Zeiträume angezeigt werden. Es kann nach dem Status der Termine vorselektiert werden:

- Offen
- Erledigt
- Autoerledigt
- Wiedergeöffnet

Alle Reports können auch als Excel-Datei heruntergeladen werden.

[Zum Seitenanfang ^](#module_events_and_absences)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Termine und Absenzen >](../../manual_user/learningresources/Events_and_absences.de.md)<br>
[Absenzenverwaltung >](../../manual_user/area_modules/Absence_Management.de.md)<br>
[Persönliche Werkzeuge: Absenzen >](../../manual_user/personal_menu/Absences.de.md)<br>
[Toolbar: Termine >](../../manual_user/learningresources/Toolbar_Events.de.md)<br>
[e-Assessment Administration: Prüfungsverwaltung >](e-Assessment_AssessmentMgmt.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../../manual_user/learningresources/Course_Settings_Execution.de.md)

**Weiterführend**<br>
[Wie richte ich als Systemadministrator:in den Safe Exam Browser (SEB) systemweit ein? >](../../manual_how-to/SEB_Admin/SEB_Admin.de.md)<br>
[Modul Räume >](Modules_Rooms.de.md)<br>
[Modul Course Planner >](Modules_Course_Planner.de.md)

[Zum Seitenanfang ^](#module_events_and_absences)
