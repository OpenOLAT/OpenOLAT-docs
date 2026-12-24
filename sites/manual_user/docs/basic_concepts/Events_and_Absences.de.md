# Termine und Absenzen {: #events_and_absences}


## Welche Termine gibt es in OpenOlat? {: #event_types}

In OpenOlat gibt es grundsätzlich 2 Arten von Terminen:

- einfache Termine (Einträge in Kalendern)
- Termine mit Zusatzoptionen: Sie erscheinen in [Kursen](../learningresources/Events_and_absences.de.md), im [Course Planner](../area_modules/Course_Planner/index.de.md) und der [Absenzenverwaltung](../area_modules/Absence_Management.de.md).
Diese Termine können mit Online-Meetings verknüpft werden und es besteht die Möglichkeit zur Erfassung von Absenzen. Auch Dozent:innen können auf diese Termine gebucht werden. Als Dozent:in eines Termins tragen Sie Betreuer:innen des Kurses ein.<br>
Termine mit Zusatzoptionen können den Status "Geplant", "Am Laufen", "Erledigt" oder "Abgesagt" haben.<br>
Besteht keine Berechtigung, kann die Sicht auf Termine auch eingeschränkt sein.


|                           | einfache Termine | Termine mit Zusatzoptionen |
| ------------------------- |:-----------------:|:--------------------:|
|[Termine in Kursen](../learningresources/Events_and_absences.de.md#edit_events)|   |x|
|[Termine im Kursbaustein Terminplanung](../learningresources/Course_Element_Appointment_Scheduling.de.md)|   |x|
|[Termine im Course Planner](../area_modules/Course_Planner_Events.de.md)|   |x|
|[Termine in der Absenzenverwaltung](#access_absences)|   |x|
|[Terminplan in Projekten](../area_modules/Project_Schedule.de.md)| x |  | 
|[Termine in (Projekt-)To-dos](../area_modules/Project_Schedule.de.md)| x |  | 
|[Termine im persönlichen Menü](../personal_menu/Absences.de.md)| x | x | 
|[Termine in Kalendern](../personal_menu/Calendar.de.md#create_entry)| x |  | 
|[Termine in BigBlueButton](../../manual_admin/administration/BigBlueButton_module.de.md#tab_online-meetings)| x |  | 
|[Termine in Microsoft Teams](../learningresources/Course_Element_Microsoft_Teams.de.md#closed_editor_configuration)| x |  | 


[Zum Seitenanfang ^](#events_and_absences)

---

### Welche Termine (mit Zusatzoptionen) werden angezeigt? {: #event_conditions}

Fehlt ein Termin, obwohl er erfasst ist, finden Sie die Ursache mit dieser Liste. Die Reihenfolge ist die Prüfreihenfolge, von der übergeordneten Einstellung bis zur einzelnen Rolle. Die Sichtbarkeit von Terminen hängt davon ab,

- ob das Modul "Termine und Absenzen" in der System-Administration global aktiviert ist: `Administration > Module > Termine und Absenzen`
- ob im betroffenen Kurs die [Termin- und Absenzenverwaltung](../learningresources/Course_Settings_Execution.de.md#lecture_enabled) eingeschaltet ist: `Kurs > Administration > Einstellungen > Tab "Durchführung"`
- ob das Fokuselement "Termine" eingeblendet ist
- ob es tatsächlich relevante Termine gibt
- ob die eigene Rolle den Termin sehen darf

!!! tip "Ein Termin fehlt in den Terminlisten?"

    Prüfen Sie diese Ursachen, die häufigste zuerst:

    - **Termin- und Absenzenverwaltung im Kurs ausgeschaltet**: Der Termin erscheint in keiner Terminliste, weder im Kurs noch im Coaching noch in der Absenzenverwaltung. Im Course Planner bleibt er an der Durchführung sichtbar.
    - **Durchführung ohne Kurs**: Der Termin hängt an einer Durchführung, aber an keinem Kurs. Er erscheint dann nur im Course Planner.
    - **Modul ausgeschaltet**: Das Modul "Termine und Absenzen" ist in der System-Administration ausgeschaltet.
    - **Rolle ohne Sicht auf den Termin**: Die eigene Rolle darf den Termin nicht sehen.

[Zum Seitenanfang ^](#events_and_absences)

---

### Wo werden die Termine mit Zusatzoptionen angezeigt? {: #event_display}

Teilnehmer:innen sehen ihre Termine in der Toolbar des Kurses unter dem Icon "Termine". Sie sehen dort nur ihre eigenen Termine und können keine Absenzen erfassen.

Auf den Übersichtsseiten im [Coaching](../area_modules/Coaching/Widgets.de.md#widget_events) und im [Course Planner](../area_modules/Course_Planner_Dashboard.de.md#widget_events) zeigt das Widget "Termine" die Termine der laufenden Woche.

Welche Angaben eine Terminliste enthält, hängt vom Bereich ab:

- **Course Planner**: Die Liste dient der Planung. Absenzen erfassen Sie dort nicht.
- **Coaching**: Dozent:innen sehen die Termine, bei denen sie eingetragen sind, Klassenlehrer:innen die Termine ihrer Durchführungen. Dort erfassen sie auch die Absenzen.
- **Toolbar eines Kurses**: Teilnehmer:innen sehen nur ihre eigenen Termine mit den für sie relevanten Angaben.

[Zum Seitenanfang ^](#events_and_absences)

---

### Welchen Status können Termine in OpenOlat haben? {: #event_status}

Termine mit Zusatzoptionen (z.B. im Course Planner oder im Coaching) haben einen der folgenden Status-Werte:

- Geplant
- Am Laufen
- Erledigt
- Abgesagt

Der jeweils nächste anstehende Termin trägt statt "Geplant" das Label "Als Nächstes geplant".

In den Terminlisten steht der Status in der Spalte "Status".

[Zum Seitenanfang ^](#events_and_absences)

---


## Welche Absenzen können verwaltet werden? {: #administrated_absences}

!!! info "Allgemeiner Hinweis"

    In OpenOlat werden prinzipiell Absenzen (Abwesenheiten) erfasst, nicht Anwesenheiten.

    Welche der folgenden Möglichkeiten zur Verfügung stehen, legen Systemadministrator:innen in der System-Administration fest: `Administration > Module > Termine und Absenzen > Segment "Konfiguration"`. Mehr dazu im [Modul Termine und Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md). Sollte eine der beschriebenen Möglichkeiten bei Ihnen nicht zur Verfügung stehen, wenden Sie sich bitte an Ihre Systemadministrator:innen.


### Absenzen [:octicons-tag-16:{ title="ab Release 12.0 (OO-2637)" }](https://track.frentix.com/issue/OO-2637) {: #absences_categories}

In der Anwesenheitskontrolle steht jede teilnehmende Person mit einem dieser Werte:

- Anwesend
- Entschuldigte Abwesenheit
- Unentschuldigte Abwesenheit
- Dispensiert

Absenzen tragen Betreuer:innen von Hand in der Anwesenheitskontrolle eines Termins ein, zum Beispiel unter `Toolbar > Termine`. Das gilt auch für Termine mit BigBlueButton oder Microsoft Teams. Bleibt die Anwesenheitskontrolle bis zum Ablauf der [Sperrfrist](../../manual_admin/administration/Modules_Events_and_Absences.de.md#auto_close_period), einer festgelegten Anzahl Tage nach dem Termin, leer, schliesst OpenOlat den Termin automatisch ab und speichert alle Teilnehmenden ohne Abmeldung oder Dispens als anwesend.

Teilnehmer:innen finden ihre erfassten Absenzen im [persönlichen Menü](../personal_menu/Absences.de.md).

Aus den erfassten Absenzen berechnet OpenOlat die Anwesenheitsquote. Liegt sie unter der geforderten Quote, zum Beispiel 80 %, weist OpenOlat darauf hin.

### Abmeldungen [:octicons-tag-16:{ title="ab Release 14.1 (OO-4217)" }](https://track.frentix.com/issue/OO-4217) {: #abcenses_cancellations}

Es kann den Teilnehmer:innen erlaubt werden, dass sie sich im [persönlichen Menü](../personal_menu/Absences.de.md#tab_notices_dispensation) im Voraus abmelden.

### Entschuldigte Absenzen {: #excused_absences}

Eine entschuldigte Absenz ist eine Absenz mit anerkannter Begründung, zum Beispiel Krankheit. Wer Absenzen entschuldigen darf, setzt dafür in der Anwesenheitskontrolle das Häkchen "Entschuldigt" oder entschuldigt eine erfasste Absenz später mit "Absenz entschuldigen". Ohne anerkannte Begründung bleibt sie eine "Unentschuldigte Abwesenheit". Ob Dozent:innen und Klassenlehrer:innen Absenzen entschuldigen dürfen, legen Systemadministrator:innen fest.

Für die Anwesenheitsquote zählen entschuldigte Absenzen als abwesend. Systemadministrator:innen können einstellen, dass sie als anwesend zählen.

### Dispense {: #dispensations}

Eine Dispens befreit eine Person grundsätzlich von der Teilnahme an bestimmten Terminen. Sie wird als eigene Meldung erfasst: Absenzenverwalter:innen und, je nach Berechtigung, Dozent:innen und Klassenlehrer:innen legen sie mit "Neue Dispens erfassen" an, zum Beispiel unter:<br>
`Absenzenverwaltung > Segment "Meldungen"`<br>
In der Anwesenheitskontrolle ist die Person für diese Termine als dispensiert vermerkt.

Für die Anwesenheitsquote zählen Dispense als abwesend. Systemadministrator:innen können einstellen, dass sie als anwesend zählen.

### Rekurse {: #appeals}

Teilnehmer:innen haben die Möglichkeit, gegen eine von Betreuer:innen z.B. vermeintlich unentschuldigte Absenz Rekurs einzulegen. Auch die Rekurse werden in OpenOlat erfasst.

[Zum Seitenanfang ^](#events_and_absences)

---


## Wo finde ich die Absenzenverwaltung?  {: #access_absences}

Je nach Aufgabe und Rolle finden Sie die Absenzenverwaltung an sieben Stellen:

1. **Aktivierung und Konfiguration des Moduls** durch Systemadministrator:innen in der System-Administration unter:<br>
   `Administration > Module > Termine und Absenzen`<br>
   [Mehr dazu >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)


2. **Konfiguration in einem Kurs**<br>
    Kursbesitzer:innen konfigurieren die Termin- und Absenzenverwaltung für ihren Kurs in der Kurs-Administration:<br>
    `Kurs > Administration > Einstellungen > Tab "Durchführung" > Abschnitt "Konfiguration Termin- und Absenzenverwaltung im Kurs"`<br>
    [Mehr dazu >](../learningresources/Course_Settings_Execution.de.md#config_event_and_absence_management)


3. **Erfassung und Verwaltung in einem Kurs durch Kursbesitzer:innen**<br>
    Kursbesitzer:innen erfassen die Absenzen in der Anwesenheitskontrolle eines Termins unter:<br>
    `Toolbar > Termine`<br>
    Die Anwesenheit aller Teilnehmer:innen sehen sie in der Kurs-Administration im Überblick. Dort legen sie auch fest, welche Anwesenheitsquote eine einzelne Person erreichen muss:<br>
    `Kurs > Administration > Termine und Absenzen > Segment "Teilnehmer:innen"`<br>
    [Mehr dazu >](../learningresources/Events_and_absences.de.md)

4. **Erfassung und Verwaltung in einem Kurs durch Betreuer:innen**<br>
    Betreuer:innen erfassen und verwalten die Absenzen unter:<br>
    `Toolbar > Termine`<br>
    [Mehr dazu >](../learningresources/Toolbar_Events.de.md)

5. **Persönliche Absenzen**<br>
    Die persönlichen Absenzen finden Sie und alle Teilnehmer:innen jeweils im persönlichen Menü. Erlaubt es Ihre Organisation, melden Sie sich dort auch selbst von Terminen ab.<br>
    [Mehr dazu >](../personal_menu/Absences.de.md)


6. **Kursübergreifende Absenzenerfassung durch Betreuer:innen**<br>
    Die Möglichkeit zur Erfassung von Absenzen in verschiedenen Kursen finden Betreuer:innen unter:<br>
    `Coaching > Termine / Absenzen`<br>
    [Mehr dazu >](../area_modules/Coaching_Events_Absences.de.md)


7. **Kursübergreifende Absenzenverwaltung** durch Berechtigte mit der Rolle Absenzenverwalter:in.<br>
    Zur Verwaltung gehört z.B. die Bearbeitung von Dispensen und Rekursen. Diese Verwaltungsaufgabe geht über die einfache Erfassung hinaus und ist deshalb einer gesonderten Rolle zugeordnet. Berechtigte finden die Werkzeuge in der Hauptnavigation unter:<br>
   `Absenzenverwaltung`<br>
   [Mehr dazu >](../area_modules/Absence_Management.de.md)


[Zum Seitenanfang ^](#events_and_absences)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Termine und Absenzen >](../learningresources/Events_and_absences.de.md)<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Absenzenverwaltung >](../area_modules/Absence_Management.de.md)<br>
[Kursbaustein "Terminplanung" >](../learningresources/Course_Element_Appointment_Scheduling.de.md)<br>
[Course Planner: Termine >](../area_modules/Course_Planner_Events.de.md)<br>
[Projekte - Terminplan >](../area_modules/Project_Schedule.de.md)<br>
[Persönliche Werkzeuge: To-dos >](../personal_menu/To-Dos.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../personal_menu/Calendar.de.md)<br>
[Modul BigBlueButton >](../../manual_admin/administration/BigBlueButton_module.de.md)<br>
[Kursbaustein "Microsoft Teams" >](../learningresources/Course_Element_Microsoft_Teams.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../learningresources/Course_Settings_Execution.de.md)<br>
[Persönliche Werkzeuge: Absenzen >](../personal_menu/Absences.de.md)<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Toolbar: Termine >](../learningresources/Toolbar_Events.de.md)<br>
[Coaching - Widgets >](../area_modules/Coaching/Widgets.de.md)<br>
[Course Planner: Dashboard >](../area_modules/Course_Planner_Dashboard.de.md)<br>
[Coaching - Termine und Absenzen >](../area_modules/Coaching_Events_Absences.de.md)

**Weiterführend**<br>
[Coaching - Personen >](../area_modules/Coaching_People/index.de.md)

[Zum Seitenanfang ^](#events_and_absences)

---