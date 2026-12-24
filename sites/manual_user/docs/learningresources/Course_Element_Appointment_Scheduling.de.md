# Kursbaustein "Terminplanung" {: #appointment_scheduling}


## Steckbrief

Name | Terminplanung
---------|----------
Icon | :o_icon_o_appointment_icon:
Verfügbar seit | Release 15.3
Funktionsgruppe | [Verwaltung und Organisation](Course_Elements/Administration_and_Organisation/index.de.md)
Verwendungszweck | Terminfindung und Einschreibung für bestimmte gemeinsame Termine
Bewertbar | nein
Spezialität / Hinweis |



Mit dem Kursbaustein "Terminplanung" legen Sie Termine mit allen Teilnehmenden an einer Stelle fest. Sie wählen zwischen zwei Typen:

* **Terminbuchung:** Teilnehmende schreiben sich für feste Termine ein, zum Beispiel für eine Sprechstunde oder ein Standortgespräch.
* **Terminfindung:** Teilnehmende geben an, welche der vorgeschlagenen Termine ihnen passen. Danach bestätigen Sie den Termin, an dem das Treffen stattfindet.

Die wählbaren Termine fassen Sie in einem Anlass zusammen. Teilnehmende sehen die Termine des Anlasses mit Zeit, Ort und freien Plätzen und wählen mit "Eintragen".

![Teilnehmende sehen zum Anlass "Standortgespräch" drei Termine mit Datum, Uhrzeit, Ort und freien Plätzen und wählen einen davon mit "Eintragen"](assets/course_element_appointment_scheduling_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Terminplanung aus Sicht der Teilnehmenden · 2026.12.24" }

Je Anlass legen Sie unter anderem fest, ob mehrere Termine wählbar sind, wie viele Personen Platz haben und ob ein virtuelles Klassenzimmer wie BigBlueButton oder Teams dazugehört. Wie Sie dabei vorgehen, steht unter [Anlass konfigurieren](#config_occassion).

[Zum Seitenanfang ^](#appointment_scheduling)

---

## Einrichtung im Kurseditor [:octicons-tag-16:{ title="ab Release 15.3 (OO-4918)" }](https://track.frentix.com/issue/OO-4918){:target="_blank"} {: #editor}

Im Kurseditor bestimmen Sie, wer die Termine organisiert. So geben Sie die Organisation bei Bedarf an die Betreuer:innen ab. Auch Benachrichtigung und Kommentar schalten Sie hier ein. Die Anlässe und Termine selbst erstellen Sie danach in der [Kursansicht](#course_run).

`Kurs > Administration > Kurseditor > Kursbaustein "Terminplanung" > Tab "Konfiguration"`

Änderungen in diesem Tab speichert OpenOlat sofort. Sie gelten im Kurs, sobald Sie ihn [publizieren](Using_additional_Course_Editor_Tools.de.md#publish). Unter "Berechtigungen" bestimmen Sie, ob Betreuer:innen Anlässe und Termine bearbeiten. Standardmässig dürfen sie beides.

![Besitzer:innen und Betreuer:innen sind Organisatoren, und Betreuer:innen dürfen Anlässe und Termine bearbeiten; Benachrichtigung und Kommentar sind ausgeschaltet](assets/course_element_appointment_scheduling_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Terminplanung, Tab Konfiguration · 2026.12.24" }

#### Organisatoren {: #organizers}

Hier wählen Sie, ob Besitzer:innen, Betreuer:innen oder beide als Organisator:in eines Anlasses zur Auswahl stehen. Welche Person einen Anlass organisiert, legen Sie erst [beim Anlass](#config_occassion) fest.

#### Benachrichtigung an Organisatoren {: #organizer_notification}

Mit dieser Option erhalten die Organisator:innen eines Anlasses eine E-Mail, sobald jemand einen Termin wählt. :octicons-tag-16:{ title="ab Release 20.1 (OO-8499)" }

#### Kommentar {: #comment}

Mit dieser Option schreiben Teilnehmende beim Eintragen auf Wunsch einen Kommentar zum Termin, zum Beispiel ihr Anliegen für die Sprechstunde. :octicons-tag-16:{ title="ab Release 20.1 (OO-8500)" }

#### Anlass bearbeiten {: #edit_occasion}

Mit diesem Recht erstellen Betreuer:innen neue Anlässe. Anlässe, bei denen sie als Organisator:in eingetragen sind, bearbeiten, duplizieren und löschen sie auch, und sie fügen dort weitere Termine hinzu. Kursbesitzer:innen haben dieses Recht immer und für alle Anlässe.

#### Termine bearbeiten {: #edit_appointments}

Mit diesem Recht ändern und löschen Betreuer:innen einzelne Termine und tragen Teilnehmende ein und aus. Auch dieses Recht gilt nur für Anlässe, bei denen sie als Organisator:in eingetragen sind. Kursbesitzer:innen haben es immer und für alle Anlässe.

#### Erweiterte Konfiguration anzeigen {: #advanced_configuration}

Mit dem Schalter "Erweiterte Konfiguration anzeigen" neben einem Recht geben Sie es auch einzelnen Personen oder Gruppen und begrenzen es bei Bedarf zeitlich. Anstelle der Häkchen erscheint dann eine Tabelle mit einer Zeile je Rolle, Person oder Gruppe und den Spalten "Beginn" und "Ende". Weitere Zeilen fügen Sie mit "Benutzer:innen hinzufügen" und "Gruppen hinzufügen" ein. Schalten Sie die erweiterte Konfiguration wieder aus, löscht OpenOlat nach einer Rückfrage die Einstellungen dieser Tabelle.

!!! tip "Tipp"

    Sollen Teilnehmende ihre Termine nur in einem bestimmten Zeitraum wählen, begrenzen Sie den Zugang zum Kursbaustein. Im Lernpfadkurs geben Sie dazu im Tab "Lernpfad" ein "Freigabedatum" und eine Frist "Zu bearbeiten bis" an. Im herkömmlichen Kurs verwenden Sie die Tabs "Sichtbarkeit" und "Zugang".

[Zum Seitenanfang ^](#appointment_scheduling)

---


## Einrichtung in der Kursansicht [:octicons-tag-16:{ title="ab Release 15.3 (OO-4918)" }](https://track.frentix.com/issue/OO-4918){:target="_blank"} {: #course_run}

Die wählbaren Termine richten Sie im Kurs bei geschlossenem Kurseditor ein.

Zuerst erstellen Sie mit "Anlass erstellen" eine Terminbuchung oder eine Terminfindung und tragen die ersten Termine ein. Mit "Termin hinzufügen" ergänzen Sie später weitere. Bestehende Termine bearbeiten Sie über das Drei-Punkte-Menü des Termins.

[Zum Seitenanfang ^](#appointment_scheduling)

---


### Anlass konfigurieren [:octicons-tag-16:{ title="ab Release 20.1 (OO-8501)" }](https://track.frentix.com/issue/OO-8501){:target="_blank"} {: #config_occassion}

Öffnen Sie im Kurs den Kursbaustein und klicken Sie auf "Anlass erstellen". Im Dialog legen Sie fest, worum es geht, wie Teilnehmende wählen und welche Termine zur Wahl stehen.

![Dialog mit allen Angaben zu einem Anlass: Bei der Terminart "Dauer" ergänzen Sie mit dem Plus-Symbol Termine, bei aktivierter Einschreibefrist geben Sie die Zeit vor Beginn des Termins ein](assets/course_element_appointment_scheduling_create_occasion_v1_de.png){ class="shadow lightbox" title="Dialog Anlass erstellen · 2026.12.24" }

#### Titel {: #occasion_title}

Benennen Sie den Anlass, zum Beispiel "Abstimmung Abschlussmeeting" oder "Kick-off-Meeting". Der Titel ist eine Pflichtangabe.

#### Beschreibung {: #occasion_description}

Erläutern Sie, worum es geht. Teilnehmende sehen den Text über den Terminen.

#### Typ {: #occasion_type}

Wählen Sie "Terminbuchung", wenn sich Teilnehmende für einen oder mehrere feste Termine einschreiben, zum Beispiel für Labortermine. Wählen Sie "Terminfindung", wenn Sie einen gemeinsamen Termin suchen. Den Typ und die Optionen "Auswahl mehrerer Termine" und "Terminbestätigung durch Organisator" können Sie ändern, bis sich die erste Person einträgt.

#### Konfiguration {: #occasion_configuration}

"Auswahl mehrerer Termine": Teilnehmende wählen mehr als einen Termin.<br>"Teilnehmer:innen für andere Teilnehmer:innen sichtbar": Alle sehen, wer sich eingetragen hat.<br>"Terminbestätigung durch Organisator" (nur bei der Terminbuchung): Ein gewählter Termin gilt erst, wenn Sie ihn [bestätigen](#config_appointment). Bis dahin können sich Teilnehmende selbst wieder austragen. Ist die Option ausgeschaltet, gilt jede Wahl sofort.

#### Organisator:in {: #occasion_organizer}

Wählen Sie, wer den Anlass organisiert. Zur Auswahl stehen die Personen mit den Rollen, die im Kurseditor unter [Organisatoren](#organizers) festgelegt sind. Gehören Sie dazu, sind Sie bereits ausgewählt. Teilnehmende sehen den Namen neben dem Titel des Anlasses. Betreuer:innen sehen nur die Anlässe, bei denen sie hier eingetragen sind.

#### Ort {: #occasion_location}

Der Ort gilt zunächst für alle Termine des Anlasses. Später passen Sie ihn je Termin an.

#### Max. Teilnehmer:innen {: #max_participants}

Bei der Terminbuchung begrenzen Sie die Anzahl Plätze je Termin. Auch dieser Wert gilt zunächst für alle Termine und lässt sich später je Termin ändern.

#### Einschreibefrist {: #enrollment_deadline}

Mit dem Schalter "Einschreibefrist" legen Sie fest, ob eine Frist gilt. Ist der Schalter aktiviert, geben Sie im Zeitfeld an, wie lange vor Beginn des Termins die Einschreibung endet (Format "1d 1h 1m" für Tage, Stunden und Minuten, z.B. "1d" für einen Tag). Die Einschreibefrist lässt sich auch nachträglich beim Bearbeiten eines bestehenden Termins ein- und ausschalten oder ändern. :octicons-tag-16:{ title="ab Release 20.3.1 (OO-9387)" }

#### Terminart {: #appointment_type}

Die Terminart bestimmt, wie Sie die Termine eingeben. "Dauer" eignet sich für gleich lange Termine am selben Tag, "Start/Ende" für Termine an verschiedenen Tagen und "Wiederkehrend" für eine Serie an festen Wochentagen.

#### Termine {: #occasion_appointments}

Mit dem Plus-Symbol fügen Sie bei "Dauer" und "Start/Ende" weitere Termine hinzu, mit dem Minus-Symbol entfernen Sie sie.<br>"Dauer": OpenOlat schlägt den zweiten Termin am selben Tag zu einer späteren Stunde vor. Auf einen Termin von 14:00 bis 14:30 Uhr folgt zum Beispiel einer um 15:00 Uhr. Passen Sie die Uhrzeit bei Bedarf an, etwa auf 14:30 Uhr. Ab dem dritten Termin übernimmt OpenOlat die Dauer und den Abstand der beiden Termine davor.<br>"Start/Ende": OpenOlat übernimmt Datum und Uhrzeiten, und Sie ändern nur das Datum.<br>"Wiederkehrend": Sie geben den ersten Termin mit Uhrzeit, die Wochentage und den letzten Termin an.

#### Online Termin {: #online_meeting}

Findet der Termin online statt, wählen Sie "BigBlueButton" oder "Teams" und konfigurieren den Raum gleich hier (siehe [Virtuelle Klassenzimmer](../basic_concepts/Virtual_classrooms.de.md)). Welche der beiden zur Wahl stehen, hängt von Ihrer OpenOlat-Instanz ab. Mit "Andere Anbieter" verknüpfen Sie ein weiteres Meeting-System, zum Beispiel Zoom: Sie geben den Namen des Anbieters und die Meeting-URL ein und wählen, ob die Sitzung aufgezeichnet wird. Bei einer Aufzeichnung setzen Teilnehmende das Häkchen "Ich bin einverstanden", bevor sie dem Meeting beitreten. :octicons-tag-16:{ title="ab Release 19.0.4 (OO-7733)" }

!!! note "Hinweis"

    Bei BigBlueButton und Teams zeigt OpenOlat als Ort automatisch "Online" an. Haben Sie einen Ort eingegeben, steht "Online" zusätzlich daneben.


### Bestehenden Anlass verwalten {: #manage_occasion}

Einen bestehenden Anlass bearbeiten, duplizieren oder löschen Sie über das Zahnrad oben rechts am Anlass. Mit "Teilnehmer:innenkreis" schränken Sie den Anlass auf bestimmte Gruppen oder einzelne Personen ein. Mit "Teilnehmer:innen exportieren" laden Sie die Liste der eingetragenen Personen herunter.

![Zahnrad-Menü eines Anlasses mit "Anlass bearbeiten", "Teilnehmer:innenkreis", "Teilnehmer:innen exportieren", "Anlass duplizieren" und "Löschen"; "Termine anzeigen" öffnet die Terminliste](assets/course_element_appointment_scheduling_manage_occasion_v1_de.png){ class="shadow lightbox" title="Kursbaustein Terminplanung in der Kursansicht · 2026.12.24" }

[Zum Seitenanfang ^](#appointment_scheduling)

---

### Termine anlegen {: #create_appointment}

Die ersten Termine legen Sie gleich mit dem Anlass an (siehe [Anlass konfigurieren](#config_occassion)).

Weitere Termine ergänzen Sie später: Öffnen Sie den Anlass mit "Termine anzeigen" und klicken Sie auf "Termin hinzufügen". Auch dort wählen Sie zwischen drei Terminarten. Den Button sehen Kursbesitzer:innen sowie Betreuer:innen, die den Anlass organisieren und das Recht "Anlass bearbeiten" haben.

![Aufgeklappter Button "Termin hinzufügen" über der Terminliste eines Anlasses: Zur Wahl stehen Termine mit Start/Dauer, Termine mit Start/Ende und wiederkehrende Termine](assets/course_element_appointment_scheduling_create_appointment_v2_de.png){ class="shadow lightbox" title="Terminliste eines Anlasses · 2026.12.24" }

[Zum Seitenanfang ^](#appointment_scheduling)

---


### Termine organisieren {: #config_appointment}

Wollen Sie sehen, wer sich eingetragen hat, oder einen Termin ändern, öffnen Sie den Anlass mit dem Link "Termine anzeigen".

In der Terminliste stehen die Aktionen im Drei-Punkte-Menü des Termins: Sie bearbeiten oder löschen den Termin, fügen Teilnehmende hinzu und entfernen sie. Beim Entfernen wählen Sie, ob Sie die Person löschen oder auf einen anderen Termin umbuchen.

Den Button "Bestätigen" sehen Sie in zwei Fällen:

* **Terminbuchung mit "Terminbestätigung durch Organisator":** Sie bestätigen jeden Termin einzeln, sobald sich jemand eingetragen hat.
* **Terminfindung:** Sie bestätigen den Termin, an dem das Treffen stattfindet, und wählen dabei, wer teilnimmt. Damit ist die Wahl abgeschlossen. Mit "Wieder öffnen" heben Sie die Bestätigung auf.

![Terminliste einer Terminfindung: Jeder Termin zeigt die Eingetragenen und "Bestätigen"; im Drei-Punkte-Menü bearbeiten oder löschen Sie den Termin, fügen Personen hinzu oder entfernen sie](assets/course_element_appointment_scheduling_manage_appointments_v1_de.png){ class="shadow lightbox" title="Terminliste einer Terminfindung · 2026.12.24" }

Entfernen Sie die letzte Person aus einem sofort bestätigten Termin oder buchen Sie sie um, setzt OpenOlat den Termin zurück auf "Geplant". :octicons-tag-16:{ title="ab Release 19.0.7 (OO-8100)" }

[Zum Seitenanfang ^](#appointment_scheduling)

---

## Teilnehmenden-Perspektive [:octicons-tag-16:{ title="ab Release 20.1 (OO-8715)" }](https://track.frentix.com/issue/OO-8715){:target="_blank"} {: #participant}

Öffnen Sie als Teilnehmer:in den Kursbaustein, sehen Sie die Anlässe, für die Sie Termine wählen können. Bei mehreren Anlässen erscheint zuerst eine Übersicht. Mit "Termine auswählen" oder "Eintragen" öffnen Sie die Termine eines Anlasses.

![Übersicht aus Teilnehmendensicht mit zwei Anlässen als Kacheln: Der Link heisst "Termine auswählen", wenn mehrere Termine wählbar sind, sonst "Eintragen"](assets/course_element_appointment_scheduling_participant_overview_v1_de.png){ class="shadow lightbox" title="Kursbaustein Terminplanung aus Teilnehmendensicht · 2026.12.24" }

Gibt es nur einen Anlass, sehen Sie vor Ihrer ersten Wahl direkt die Termine.

Mit "Eintragen" wählen Sie einen Termin. Je nach Konfiguration wählen Sie mehrere Termine oder schreiben einen Kommentar dazu. Ist eine Einschreibefrist gesetzt, steht am Termin, bis wann Sie sich eintragen können.

Trägt ein gewählter Termin den Status "Geplant", steht die Bestätigung der Organisator:innen aus. Bis zur Bestätigung können Sie sich mit "Austragen" wieder austragen. Einen bestätigten Termin ändern die Organisator:innen für Sie. Gilt Ihre Wahl sofort, fragt OpenOlat vor dem Eintragen nach.

![Terminauswahl: Der gewählte Termin trägt den Status "Geplant" und den Button "Austragen", freie Termine zeigen "Eintragen" und mit "Eintragen bis" die Einschreibefrist](assets/course_element_appointment_scheduling_participant_selection_v1_de.png){ class="shadow lightbox" title="Terminauswahl aus Teilnehmendensicht · 2026.12.24" }

Mit den Tabs "Alle", "Zukünftige", "Ausgewählte" und bei der Terminbuchung "Ausgebucht" grenzen Sie die Liste ein. Bei jedem Termin sehen Sie, wer sich eingetragen hat, sofern die Organisator:innen das zulassen. So finden Sie eine Person, mit der Sie einen Termin tauschen möchten. Den Tausch nehmen die Organisator:innen vor.

[Zum Seitenanfang ^](#appointment_scheduling)

---

## E-Mail-Benachrichtigungen {: #emails}

Der Kursbaustein "Terminplanung" informiert die Teilnehmenden automatisch per E-Mail. OpenOlat verschickt eine E-Mail, wenn:

- sich eine Person in einen bestätigten Termin einträgt,
- ein Termin bestätigt oder seine Bestätigung aufgehoben wird,
- ein gewählter Termin einer Terminbuchung oder der bestätigte Termin einer Terminfindung gelöscht wird,
- Teilnehmende aus einem bestätigten Termin entfernt werden,
- Teilnehmende auf einen anderen Termin umgebucht werden.

Diese E-Mails gehören fest zum Kursbaustein.

Organisator:innen erhalten in zwei Fällen eine E-Mail:

- wenn jemand einen Termin wählt, sofern im Kurseditor die Option "Benachrichtigung an Organisatoren" eingeschaltet ist (siehe [Einrichtung im Kurseditor](#editor)),
- wenn ein Anlass mit künftigen bestätigten Terminen gelöscht wird, unabhängig von dieser Option.

[Zum Seitenanfang ^](#appointment_scheduling)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Virtuelle Klassenzimmer >](../basic_concepts/Virtual_classrooms.de.md)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "Einschreibung" >](Course_Element_Enrolment.de.md)<br>
[Kursbaustein "Kalender" >](Course_Element_Calendar.de.md)

[Zum Seitenanfang ^](#appointment_scheduling)

