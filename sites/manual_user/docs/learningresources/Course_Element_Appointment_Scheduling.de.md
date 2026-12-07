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



Mit dem Kursbaustein Terminplanung lassen sich<br> 
a) **Einschreibungen für feste Termine** und<br> 
b) **Terminfindungen**<br> 
organisieren.

Mehrere einzeln wählbare **Termine** werden zusammengestellt zu einem **Anlass**. 

![Kursbaustein Terminplanung in der Kursansicht: Anlass "Vorbereitungsmeeting" mit wählbarem Termin, Datum, Uhrzeit und Button "Eintragen"](assets/course_element_appointment_scheduling1_v1_de.png){ class="shadow lightbox" title="Kursbaustein Terminplanung in der Kursansicht" }


Autor:innen können unter anderem festlegen, ob mehrere Termine auswählbar sind, ob die Teilnehmendenzahl begrenzt wird, ob sichtbar ist, wer sich eingetragen hat, und ob ein in der OpenOlat-Instanz installiertes virtuelles Klassenzimmer (z. B. BigBlueButton oder Teams) zugeordnet werden soll.

[Zum Seitenanfang ^](#appointment_scheduling)

---

## Einrichtung im Kurseditor [:octicons-tag-16:{ title="ab Release 15.3 (OO-4918)" }](https://track.frentix.com/issue/OO-4918){:target="_blank"} {: #editor}

Wurde im Kurseditor der Kursbaustein hinzugefügt, werden im Tab "Konfiguration" die Berechtigungen für bestimmte Personengruppen festgelegt.

![Tab "Konfiguration" des Kursbausteins im Kurseditor: Checkboxen für Organisatoren, Benachrichtigung, Kommentar-Erlaubnis sowie Rechte "Anlass bearbeiten" und "Termine bearbeiten"](assets/course_element_appointment_scheduling_editor_v1_de.png){ class="shadow lightbox" title="Tab Konfiguration im Kurseditor" }

**Organisatoren**<br>
Es kann definiert werden, ob Kurs-Besitzer:innen und/oder Kurs-Betreuer:innen als Organisator:innen der Termine gelten.

**Benachrichtigung an Organisatoren**<br>
Ist diese Option ausgewählt, werden E-Mail-Benachrichtigungen an die Organisator:innen gesendet, wenn ein Termin ausgewählt wurde. :octicons-tag-16:{ title="ab Release 20.1 (OO-8499)" }

**Kommentar**<br>
Als Kursbesitzer:in entscheiden Sie hier, ob Teilnehmende ihre Terminwahl kommentieren dürfen. :octicons-tag-16:{ title="ab Release 20.1 (OO-8500)" }

**Anlass bearbeiten**<br>
Wer diese Berechtigung erhält, kann einen Anlass bearbeiten. (Ein Anlass ist eine Zusammenstellung mehrerer Termine.)
Das Recht kann per Checkbox den Betreuer:innen des aktuellen Kurses generell gegeben werden oder über die erweiterte Konfiguration auch mit einer zeitlichen Eingrenzung. Zudem kann das Recht über die erweiterte Konfiguration auch an ganz bestimmte Einzelpersonen vergeben werden.

**Termine bearbeiten**<br>
Wer diese Berechtigung erhält, kann einen Termin bearbeiten. Das Recht kann per Checkbox den Betreuer:innen des aktuellen Kurses generell gegeben werden oder über die erweiterte Konfiguration auch mit einer zeitlichen Eingrenzung. Zudem kann das Recht über die erweiterte Konfiguration auch an ganz bestimmte Einzelpersonen vergeben werden.


!!! tip "Tipp"

    Soll für die Teilnehmer:innen die Terminwahl nur innerhalb eines bestimmten Zeitfensters möglich sein, müssen die Zeitangaben im Kurseditor im Tab "Lernpfad" entsprechend angegeben werden bzw. bei herkömmlichen Kursen die Sichtbarkeit oder der Zugang passend konfiguriert werden.

[Zum Seitenanfang ^](#appointment_scheduling)

---


## Einrichtung in der Kursansicht [:octicons-tag-16:{ title="ab Release 15.3 (OO-4918)" }](https://track.frentix.com/issue/OO-4918){:target="_blank"} {: #course_run}

Die wählbaren Termine konfigurieren und richten Sie im Kurs bei geschlossenem Kurseditor ein.
Zunächst wird ein **Anlass** erstellt. Dies ist eine Zusammenstellung mehrerer einzeln wählbarer **Termine**. 

Über den Button "Anlass erstellen" wird zunächst eine neue Terminbuchung oder Terminfindung angelegt, die Basiskonfiguration vorgenommen und die ersten Termine eingetragen. Mit "Termin hinzufügen" können später weitere Termine ergänzt werden. Bereits angelegte Termine lassen sich über das Drei-Punkte-Menü jederzeit wieder bearbeiten.

[Zum Seitenanfang ^](#appointment_scheduling)

---


### Anlass konfigurieren [:octicons-tag-16:{ title="ab Release 20.1 (OO-8501)" }](https://track.frentix.com/issue/OO-8501){:target="_blank"} {: #config_occassion}

Klicken Sie als erstes auf **"Anlass erstellen".** 

Es erscheint das Konfigurationsmenü und Sie können folgende Aspekte festlegen: 

![Felder für Titel, Beschreibung, Typ, Konfiguration, Organisator:in, Ort, Teilnehmerbegrenzung, Einschreibefrist, Terminart und Online-Termin](assets/Terminplanung_Anlass_erstellen_20.jpg){ class="shadow lightbox" title="Dialog Anlass erstellen in der Kursansicht" }


**Titel**<br>
Geben Sie hier die Bezeichnung des Termins an, z.B. "Abstimmung Abschlussmeeting", "Kick-Off-Meeting" usw. Die Eingabe ist notwendig (Pflichtfeld).

**Beschreibung**<br>
Erläutern Sie die Terminwahl näher. Worum geht es?

**Typ**<br>
Entscheiden Sie ob es sich um eine *Terminfindung* für einen gemeinsamen Termin oder um die Einschreibung für einen oder mehrere Termine aus einer Auswahl, z.B. Labortermine handelt (= *Terminbuchung*).

**Konfiguration**<br>
Entscheiden Sie ob die Teilnehmenden nur einen oder mehrere Termine auswählen dürfen und ob die Namen der Teilnehmenden für andere Teilnehmende sichtbar sein sollen. Beim Typ "Terminbuchung" kann ergänzend noch definiert werden ob die Organisator:innen den Termin noch bestätigen müssen. 

**Organisator:in**<br>
Definieren Sie hier, wer als Organisator:in der Terminplanung für die User angezeigt wird.

**Ort**<br>
Geben Sie hier den Veranstaltungsort ein.

**Max. Teilnehmer:innen**<br>
Sie können die Mitgliederzahl für einen Termin begrenzen (nur bei "Terminbuchung").

**Einschreibefrist**<br>
Mit dem Schalter "Einschreibefrist" legen Sie fest, ob eine Frist gilt. Ist der Schalter aktiviert, geben Sie im Zeitfeld an, wie lange vor Beginn des Termins die Einschreibung endet (Format "1d 1h 1m", also z.B. "1d" für einen Tag). Die Einschreibefrist lässt sich auch nachträglich beim Bearbeiten eines bestehenden Termins ein- und ausschalten oder ändern. :octicons-tag-16:{ title="ab Release 20.3.1 (OO-9387)" }

**Terminart**<br>
Sie können Termine basierend auf der Dauer, basierend auf einem Start- und Enddatum oder wiederkehrend nach bestimmten Wochentagen anlegen. Die Auswahl erleichtert Ihnen die Erstellung von weiteren Terminen.

**Termine:**<br>
Hier werden die konkreten Wahltermine eingetragen. Je nach gewählter Terminart stehen unterschiedliche Eingabefelder zur Verfügung.

* Termine mit Terminart "Dauer"<br>
Durch Klick auf das "+ Zeichen" werden neue Termine hinzugefügt. Durch Klick auf das "-Zeichen" werden Termine wieder gelöscht. Wird "Dauer" gewählt, werden beim Hinzufügen von weiteren Terminen die Termine am gleichen Tag vorkonfiguriert und die Uhrzeiten entsprechend der Dauer angepasst.

* Termine mit Terminart "Start/Ende"<br>
Es können mehrere Termine mit frei gewähltem Datum und unterschiedlichen Start- und Endzeitpunkten erstellt werden.
Wird Start/Ende gewählt bleiben die gewählten Uhrzeiten erhalten und man braucht bei neuen Einträgen nur das Datum anzupassen.

* Termine mit Terminart "Wiederkehrend"<br>
Für wiederkehrende Termine wird eine Angabe des ersten und letzten Termins der Serie verlangt, sowie Uhrzeit und Wochentag der regelmässigen Wiederholungen.

**Online Termin**<br>
Sollen die Wahltermine mit einem Virtuellen Klassenzimmer wie BigBlueButton oder Teams verbunden werden, kann das hier direkt vorausgewählt und die Räume entsprechend konfiguriert werden. Welche Systeme zur Verfügung stehen ist abhängig von der jeweiligen OpenOlat Installation.
Mit der Option "Andere Anbieter" verknüpfen Sie einen Termin mit einem weiteren Meeting-System, z.B. Zoom. Geben Sie dazu den Namen des Anbieters und die Meeting-URL ein. Zusätzlich geben Sie an, ob die Sitzung aufgezeichnet wird; die Teilnehmenden bestätigen die Aufzeichnung vor dem Beitritt in einem Einverständnisdialog. :octicons-tag-16:{ title="ab Release 19.0.4 (OO-7733)" }
Wählen Sie "Nein", wenn keine entsprechende Verknüpfung vorgesehen ist. 

!!! note "Hinweis"

    Wird BigBlueButton oder Teams aktiviert, wird beim Ort automatisch "online" angezeigt.  


Ein erstellter "Anlass" kann später mit Klick auf das Zahnrad bearbeitet, dupliziert oder gelöscht werden. Auch kann der Teilnehmerkreis für den Anlass auf bestimmte Gruppen eingeschränkt werden. Ein Export der Teilnehmenden für einen Anlass ist ebenfalls möglich.

![Zahnrad-Menü eines Anlasses mit den Aktionen "Anlass bearbeiten", "Teilnehmer:innenkreis", "Teilnehmer:innen exportieren", "Anlass duplizieren" und "Löschen"](assets/Anlasse_bearbeiten_20.jpg){ class="shadow lightbox" title="Kursbaustein Terminplanung in der Kursansicht" }

[Zum Seitenanfang ^](#appointment_scheduling)

---

### Termine anlegen {: #create_appointment}

Schon bei der Erstellung eines Anlasses können der oder die zugehörigen Termine gleich mit angelegt werden. (Siehe [oben ^](#config_occassion))

Als Kursbesitzer:in oder Betreuer:in sehen Sie im Kurs nach Wahl des Kursbausteins aber auch den Button "Termin hinzufügen". Wählen Sie auch dort eine der 3 Terminarten.

![Aufgeklappter Button "Termin hinzufügen" in der Terminübersicht eines Anlasses: Zur Wahl stehen Termine mit Start/Dauer, Termine mit Start/Ende und wiederkehrende Termine](assets/course_element_appointment_scheduling_create_appointment_v1_de.png){ class="shadow lightbox" title="Terminübersicht eines Anlasses" }

[Zum Seitenanfang ^](#appointment_scheduling)

---


### Termine organisieren {: #config_appointment}

![Anlass-Kachel "Terminbuchung" mit Link "Termine anzeigen" und Hinweisbox zur Anzahl Termine](assets/Terminplanung_Termine_anzeigen_20.jpg){ class="shadow lightbox" title="Kursbaustein Terminplanung in der Kursansicht" }

Die konkreten für einen "Anlass" definierten Termine können über den Link "Termine anzeigen" im Überblick näher betrachtet und von den Kursbesitzer:innen bzw. Betreuer:innen auch einzeln editiert werden. 

Sie können hier Teilnehmende hinzufügen, löschen, umbuchen, die Beschreibung anpassen, Termine ändern oder bei der Terminplanung Termine bestätigen.

Wird die letzte teilnehmende Person aus einem bestätigten Termin entfernt oder umgebucht, hebt OpenOlat die Bestätigung dieses Termins automatisch auf. :octicons-tag-16:{ title="ab Release 19.0.7 (OO-8100)" }

![Terminliste einer Terminfindung: Je Termin stehen der Button "Bestätigen" und das Drei-Punkte-Menü mit "Termin bearbeiten", "Benutzer:in hinzufügen" und "Löschen" zur Verfügung](assets/Termine_bearbeiten_20.jpg){ class="shadow lightbox" title="Terminliste einer Terminfindung" }

[Zum Seitenanfang ^](#appointment_scheduling)

---

## Teilnehmenden-Perspektive [:octicons-tag-16:{ title="ab Release 20.1 (OO-8715)" }](https://track.frentix.com/issue/OO-8715){:target="_blank"} {: #participant}

Mit Klick auf den Kursbaustein werden den Teilnehmenden die vorbereiteten Terminfindungen bzw. möglichen Terminbuchungen angezeigt. Umfasst der Kursbaustein mehrere Anlässe, erscheint zunächst eine Übersichtsseite. 

![Übersichtsseite des Kursbausteins aus Teilnehmendensicht: Die Anlässe "Terminbuchung" und "Terminfindung" erscheinen als Kacheln mit dem Link "Termine auswählen" und der Anzahl freier Termine](assets/Terminplanung_TN.png){ class="shadow lightbox" title="Kursbaustein Terminplanung aus Teilnehmendensicht" }

Anschliessend können die Termine ausgewählt werden. Gibt es nur einen Anlass wird die konkrete Auswahl direkt angezeigt. 

Über den Button "Eintragen" kann ein Termin gewählt werden. Je nach Konfiguration kann auch noch ein Kommentar hinzugefügt oder mehrere Termine ausgewählt werden. Auch ein Austragen ist möglich.  

![Terminauswahl aus Teilnehmendensicht: Jeder Termin zeigt die freien Plätze und den Button "Eintragen" oder "Austragen"; bei gesetzter Einschreibefrist steht das Enddatum "Eintragen bis" am Termin](assets/Terminplanung_TN_wahl_20.png){ class="shadow lightbox" title="Terminauswahl in der Kursansicht" }

Über die Filteroption "Ausgebucht" können sich Teilnehmende auch anzeigen lassen, wer den Termin ausgewählt hat (sofern aktiviert) und untereinander Kontakt aufnehmen um Termine zu tauschen. 

[Zum Seitenanfang ^](#appointment_scheduling)

---

## E-Mail-Benachrichtigungen {: #emails}

Der Kursbaustein Terminplanung informiert die Teilnehmenden automatisch per E-Mail. Eine E-Mail wird versendet, wenn:

- sich eine Person in einen bestätigten Termin einträgt,
- ein Termin bestätigt oder seine Bestätigung aufgehoben wird,
- ein bestätigter Termin gelöscht wird,
- Teilnehmende aus einem bestätigten Termin entfernt oder auf einen anderen Termin umgebucht werden.

Dieser Mailversand ist fester Bestandteil des Kursbausteins. Er lässt sich nicht deaktivieren: weder pro Aktion noch in der Konfiguration des Kursbausteins oder in der System-Administration.

E-Mails an die Organisator:innen sind dagegen steuerbar: Sie werden nur versendet, wenn im Kurseditor die Option "Benachrichtigung an Organisatoren" aktiviert ist (siehe [Einrichtung im Kurseditor](#editor)).

[Zum Seitenanfang ^](#appointment_scheduling)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "Einschreibung" >](Course_Element_Enrolment.de.md)<br>
[Kursbaustein "Kalender" >](Course_Element_Calendar.de.md)<br>
[Virtuelle Klassenzimmer >](../basic_concepts/Virtual_classrooms.de.md)

[Zum Seitenanfang ^](#appointment_scheduling)

