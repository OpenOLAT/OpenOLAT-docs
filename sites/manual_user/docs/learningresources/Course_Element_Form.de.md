# Kursbaustein "Formular" {: #course_element_form}


## Steckbrief

Name | Formular
---------|----------
Icon | :o_icon_o_icon_form:
Verfügbar seit | Release 15.5 (OO-5338)
Funktionsgruppe | [Wissensüberprüfung](Course_Elements/Assessment/index.de.md)
Verwendungszweck | Kursbaustein zur Integration der Lernressource "Formular"
Bewertbar | nein
Spezialität / Hinweis |



Mit dem Kursbaustein "Formular" fügen Sie einem Kurs die Lernressource Formular hinzu. Teilnehmende füllen das Formular standardmässig einmal aus (siehe [Mehrfaches Ausfüllen des Formulars](#multiple_execution)). OpenOlat ordnet die Antworten dem Namen der Person zu.

Im Tab "Formular" legen Sie bei Bedarf einen Abgabetermin für das Ausfüllen fest und ergänzen ihn mit einer [Kurs-Erinnerung](../learningresources/Course_Reminders.de.md). Ist die [E-Mail-Bestätigung](#confirmation_email) für sie eingeschaltet, erhalten Teilnehmende bei der Abgabe eine Bestätigungsmail mit Datum und Zeitpunkt der Abgabe und ihr ausgefülltes Formular als PDF im Anhang.

Betreuende sehen im Kurs in der Übersichtstabelle, welche Teilnehmenden das Formular schon ausgefüllt haben. Betreuer:innen können ein abgegebenes Formular wieder öffnen, damit die teilnehmende Person es weiter bearbeitet, oder es ganz zurücksetzen. Ein Klick auf eine teilnehmende Person zeigt ihr ausgefülltes Formular. Die Formulardaten aller Teilnehmenden stehen als Excel-Export zur Verfügung.

Der Kursbaustein eignet sich, wenn Teilnehmende bestimmte Formulare verpflichtend ausfüllen, zum Beispiel vor einem Laborpraktikum oder als Bestätigung, dass sie eine Leistung eigenständig erbracht haben.

## Formulare einbinden [:octicons-tag-16:{ title="ab Release 15.5 (OO-5338)" }](https://track.frentix.com/issue/OO-5338){:target="_blank"}

Wie Sie Formulare erstellen und in Kurse einbinden, erfahren Sie im [How-to-Bereich](../../manual_how-to/create_a_form/create_a_form.de.md).

Nachdem Sie den Kursbaustein Formular dem Kurs hinzugefügt haben, stehen Ihnen im Kurseditor folgende Tabs zur Verfügung:

![Markiert sind die Tabs Titel und Beschreibung, Layout, Lernpfad, Formular und Erinnerungen: Sie enthalten alle Einstellungen des Kursbausteins Formular](assets/course_element_form_tabs_v1_de.png){ class="shadow lightbox" title="Kursbaustein Formular im Kurseditor · 2026.11.03" }

In den Tabs "Titel und Beschreibung" und "Layout" hinterlegen Sie allgemeine Beschreibungen und Informationen zum Kursbaustein und legen seine Darstellung fest. Im [Tab Lernpfad](../learningresources/Learning_path_course_Course_editor.de.md) legen Sie die Einstellungen fest, die nur für Lernpfadkurse gelten. Herkömmliche Kurse haben stattdessen die Tabs "Sichtbarkeit" und "Zugang". Dort legen Sie fest, wer diesen Kursbaustein sehen und nutzen kann.

### Tab "Formular"

Den Kursbaustein konfigurieren Sie im Tab "Formular": `Kurs > Administration > Kurseditor > Kursbaustein "Formular" > Tab "Formular"`. Im ersten Schritt wählen Sie ein bestehendes Formular aus oder legen ein neues an. Solange kein Formular gewählt ist, bietet der Tab drei Wege an:

* **Auswählen**: Sie verbinden den Kursbaustein mit einem Formular, das bereits als Lernressource besteht.
* **Erstellen**: Sie legen eine neue Lernressource "Formular" an, die OpenOlat gleich mit dem Kursbaustein verbindet.
* **Import**: Sie importieren ein Formular, das als Datei vorliegt.

![Solange kein Formular gewählt ist, bietet der Tab Formular die Buttons Auswählen, Erstellen und Import an](assets/course_element_form_empty_state_v2_de.png){ class="shadow lightbox" title="Tab Formular im Kurseditor · 2026.12.17" }

Mit "Auswählen" öffnet sich der Dialog "Formular auswählen". Er zeigt zuerst die Ansicht "Meine Formulare" mit allen Formularen, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Formulars und dann auf "Auswählen", um das Formular dem Kurs hinzuzufügen. Welche Formulare die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).

![Ein Klick auf die Zeile wählt das Formular, Auswählen fügt es dem Kurs hinzu; die Ansichten oben zeigen auch Formulare, die für Sie freigegeben sind](assets/course_element_form_select_dialog_v2_de.png){ class="shadow lightbox" title="Dialog Formular auswählen · 2026.12.17" }

Ein neu erstelltes Formular ist leer. Elemente, Fragen und Textfelder fügen Sie im [Formulareditor](Form_Editor/index.de.md) hinzu.

Erstellen Sie ein Formular im Kurseditor, legt OpenOlat automatisch eine neue Lernressource "Formular" an. Sie finden sie auch im [Autorenbereich](../area_modules/Authoring/index.de.md) unter "Meine Einträge" und können sie in weiteren Kursen und Kursbausteinen einbinden.

Ist ein Formular gewählt, zeigt der Tab seinen Titel und die Zahl der "Antworten in diesem Kurs". Daran sehen Sie, ob das Formular in diesem Kurs schon benutzt wird. Mit "Vorschau" sehen Sie das Formular so, wie Teilnehmende es ausfüllen. Mit dem Button "Lernressource bearbeiten" öffnen Sie die Lernressource "Formular" und gestalten das Formular im Formulareditor. Den Button sehen Besitzer:innen des Formulars, Lernressourcenverwalter:innen und Administrator:innen. Mit "Ersetzen" wählen Sie ein anderes Formular, über den Pfeil daneben importieren Sie eines mit "Import".

![Markiert sind Mehrfaches Ausfüllen des Formulars, Relatives Datum, Teilnahme bis und E-Mail-Bestätigung, darüber das zugeordnete Formular mit Vorschau, Ersetzen und Lernressource bearbeiten](assets/course_element_form_tab_form_v2_de.png){ class="shadow lightbox" title="Tab Formular im Kurseditor · 2026.11.03" }

!!! warning "Achtung"

    Sobald mindestens eine Person das Formular im Kurs geöffnet hat, lässt es sich nicht mehr ersetzen. Der Tab bietet dann nur noch "Vorschau" und "Lernressource bearbeiten" an, und im Formulareditor ändern Sie nur noch Texte. Öffnet jemand das Formular, während Sie den Tab bearbeiten, meldet OpenOlat beim Ersetzen "Das Formular kann nicht mehr geändert werden." Brauchen Sie ein anderes Formular, legen Sie einen neuen Kursbaustein "Formular" an und binden das gewünschte Formular dort ein. Löschen Besitzer:innen in der Ansicht ausserhalb des Kurseditors mit "Alle Daten zurücksetzen" alle Formulareinträge, lässt sich das Formular wieder ersetzen, bis es erneut jemand öffnet.

#### Mehrfaches Ausfüllen des Formulars {: #multiple_execution}

In manchen Fällen füllen Teilnehmende ein Formular nur einmal aus, zum Beispiel für das Feedback zu einem Kurs. In anderen Fällen soll dieselbe Person ein Formular mehrfach ausfüllen, zum Beispiel für mehrere Bestellungen. Dafür schalten Sie "Mehrfaches Ausfüllen des Formulars" ein.

#### Teilnahme bis ... {: #completion_deadline}

Unter "Teilnahme bis ..." legen Sie fest, bis wann Teilnehmende das Formular ausfüllen können. Sie wählen ein festes oder ein relatives Datum, zum Beispiel x Tage nach dem ersten Kursbesuch. Sobald ein Enddatum gesetzt ist, steht auch der Tab "[Erinnerungen](../learningresources/Course_Reminders.de.md)" zur Verfügung. Damit erinnern Sie die Teilnehmenden zum Beispiel wenige Tage vor dem Abgabetermin per E-Mail an das Ausfüllen des Formulars.

#### E-Mail-Bestätigung {: #confirmation_email}

Unter "E-Mail-Bestätigung" wählen Sie, wer nach einer Abgabe eine Bestätigung per E-Mail erhält: "Besitzer:innen", "Betreuer:innen", "Teilnehmer:innen" und "Externe E-Mail-Adressen". Teilnehmende erhalten ihr ausgefülltes Formular als PDF im Anhang, die übrigen Empfänger:innen nach jeder Abgabe das jeweils ausgefüllte Formular, ebenfalls als PDF.

## Ansicht: Besitzer:in und Betreuer:in

Ausserhalb des Kurseditors sehen Besitzer:innen und Betreuer:innen im Kursbaustein eine Übersicht der Teilnehmenden mit ihrem Status, zum Beispiel "Nicht gestartet". Mit den Filtern grenzen Sie die Übersicht ein, zum Beispiel auf alle Personen, die das Formular noch nicht gestartet haben. Ein Klick auf eine Person zeigt ihr ausgefülltes Formular.

Mit dem Button "Daten exportieren" oben rechts exportieren Sie die ausgefüllten Formulare. Der Export erzeugt ein Archiv: eine Excel-Datei mit allen Formulardaten und je abgegebenem Formular eine PDF-Datei. Hat eine Person das Formular mehrfach ausgefüllt, erscheint jede Abgabe als separater Eintrag mit einer eigenen PDF-Datei. Markieren Sie einzelne Personen in der Tabelle, erscheint zusätzlich ein Button "Daten exportieren", der nur die Formulare der markierten Personen exportiert. Für eine einzelne Person steht im Mehr-Menü am Ende der Zeile die Aktion "Formular als PDF" bereit. [:octicons-tag-16:{ title="ab Release 20.2.1 (OO-9048)" }](https://track.frentix.com/issue/OO-9048){:target="_blank"}

Ein abgegebenes Formular geben Sie mit "Wieder öffnen" im Mehr-Menü der Zeile erneut zur Bearbeitung frei. "Daten zurücksetzen" im selben Menü löscht die Formulardaten dieser Person. Mit "Alle Daten zurücksetzen" im Mehr-Menü oben rechts löschen Besitzer:innen alle Formulareinträge auf einmal.

![Markiert sind Daten exportieren und das Mehr-Menü oben rechts, Daten exportieren für ausgewählte Personen und das Mehr-Menü einer Zeile mit Formular als PDF, Wieder öffnen und Daten zurücksetzen](assets/course_element_form_participant_list_v1_de.png){ class="shadow lightbox" title="Teilnehmerliste des Kursbausteins Formular · 2026.11.03" }

Nach "Daten zurücksetzen" steht die Person mit dem Status "Nicht gestartet" in der Übersicht. Damit eine Person aus der Liste verschwindet, entfernen Sie sie in der [Mitgliederverwaltung](../learningresources/Members_management.de.md) des Kurses als Teilnehmer:in.

Hat die Formularabgabe einen [Abgabetermin](#completion_deadline), stehen für Besitzer:innen über der Ansicht zwei Schaltflächen nebeneinander, die Segmente "Teilnehmer:innen" und "Erinnerungen". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Im Segment "Erinnerungen" erstellen Besitzer:innen neue [Erinnerungen](../learningresources/Course_Reminders.de.md) und sehen, welche schon versandt sind.

## Ansicht: Teilnehmende

Teilnehmende sehen das Formular direkt, wenn sie den Kursbaustein öffnen, und füllen es dort aus. Mit "Zwischenspeichern" sichern sie ihre Angaben, bevor sie fertig sind.

![Formular mit Auswahlfrage und Textfeld, darunter die Buttons Speichern und abschliessen und Zwischenspeichern: Teilnehmende füllen das Formular direkt im Kurs aus](assets/course_element_form_participant_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Formular in der Kursansicht · 2026.11.06" }

Mit "Speichern und abschliessen" geben Teilnehmende das fertig ausgefüllte Formular ab. Danach können sie es nur noch ansehen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensüberprüfung >](Course_Elements/Assessment/index.de.md)<br>
[Erinnerungen >](../learningresources/Course_Reminders.de.md)<br>
[Wie erstelle ich eine Formular-Lernressource? >](../../manual_how-to/create_a_form/create_a_form.de.md)<br>
[Lernpfadkurs - Kurseditor >](../learningresources/Learning_path_course_Course_editor.de.md)<br>
[Der Formulareditor >](Form_Editor/index.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)

**Weiterführend**<br>
[Kursbaustein "Umfrage" >](../learningresources/Course_Element_Survey.de.md)<br>
[Formulare in Kursen >](../learningresources/Forms_in_Courses.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](Course_Archiving/index.de.md)

[Zum Seitenanfang ^](#course_element_form)
