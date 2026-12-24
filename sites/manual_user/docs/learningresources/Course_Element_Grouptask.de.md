# Kursbaustein "Gruppenaufgabe" {: #course_element_group_tasks}


## Steckbrief

Name | Gruppenaufgabe
---------|----------
Icon | :o_icon_o_gta_icon:
Verfügbar seit | Release 10.3 (OO-991)
Funktionsgruppe | [Wissensüberprüfung](Course_Elements/Assessment/index.de.md)
Verwendungszweck | Abbildung komplexer Aufgabenworkflows mit konfigurierbaren Teilschritten wie Abgabe von Lösungsdokumenten, Feedback und Überarbeitungsschlaufe, Bereitstellung der Musterlösung und Bewertung
Bewertbar | ja
Spezialität / Hinweis | dem Kursbaustein Aufgabe ähnlich



Mit dem Kursbaustein Gruppenaufgabe bearbeitet eine Gruppe eine Aufgabe gemeinsam und gibt gemeinsam ab. Der Kursbaustein funktioniert grösstenteils wie der Kursbaustein ["Aufgabe"](Course_Element_Task/index.de.md), die Details stehen dort. Die folgenden Abschnitte beschreiben, was bei der Gruppenaufgabe anders ist.

Im Kurs sehen Teilnehmende zuoberst, für welche ihrer Gruppen die Aufgabe gilt, und darunter die Schritte von der Zuweisung bis zur Bewertung. Mit "Gruppe öffnen" wechseln sie in ihre Gruppe und stimmen sich dort ab.

![Die Gruppe sieht zuoberst, für welche Gruppe die Aufgabe gilt; ein Mitglied wählt die Aufgabe für alle aus, danach folgen Abgabe, Rückgabe und Bewertung](assets/course_element_grouptask_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Gruppenaufgabe aus Sicht der Teilnehmenden · 2026.12.24" }

## Tab Workflow {: #workflow}
Im Kurseditor legen Sie im Tab "Workflow" fest, wer die Gruppenaufgabe bearbeitet und aus welchen Schritten sie besteht.

Im Bereich "Aufgabentyp" bestimmen Sie die Gruppen. Mit "Gruppe auswählen" wählen Sie eine oder mehrere Gruppen des Kurses. Mit "Lernbereich auswählen" wählen Sie mehrere Gruppen auf einmal, denn ein [Lernbereich](Learning_Areas.de.md) fasst Gruppen eines Kurses zusammen.

Die Mitglieder der gewählten Gruppen bearbeiten die Aufgabe. Andere Teilnehmende sehen im Kursbaustein den Hinweis "Reserviert für die Teilnehmer:innen der Aufgabe".

Im Bereich "Abschnitte" schalten Sie die Schritte der Aufgabe ein und legen die Fristen fest. Die Einstellungen beschreibt die Seite [Aufgabe einrichten](Course_Element_Task/Task_Setup.de.md#workflow).

![Im Bereich Aufgabentyp wählen Sie die Gruppen oder Lernbereiche, hier ist die Gruppe Team Infoabend gewählt; darunter folgen die Abschnitte des Workflows](assets/course_element_grouptask_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Gruppenaufgabe, Tab Workflow · 2026.12.24" }

Gibt es im Kurs noch keine Gruppe, heisst der Button "Gruppe erstellen". Gibt es noch keinen Lernbereich, heisst er wie im Bild "Lernbereich erstellen".

Der Kursbaustein erscheint im Kurs, sobald mindestens eine Gruppe oder ein Lernbereich gewählt ist. Vorher meldet der Kurseditor "Sie haben noch keine Gruppe gewählt".

!!! info "Wichtig"

    Betreuer:innen einer Gruppe betreuen automatisch deren Gruppenaufgabe, Kursbesitzer:innen sehen alle Gruppen der Gruppenaufgabe.

Änderungen im Tab "Workflow" wirken auf alle Gruppen, auch auf Gruppen, die schon begonnen haben:

* **Schritt ausschalten**: Schalten Sie zum Beispiel die Aufgabenstellung aus, blendet OpenOlat auch die bereits gewählten Aufgaben aus. Schalten Sie den Schritt wieder ein, sind die gewählten Aufgaben wieder zugänglich.
* **Aufgabenstellung nachträglich einschalten**: Gruppen, die schon bei einem späteren Schritt sind, arbeiten ohne Aufgabenwahl weiter.

## Tab Aufgabenstellung {: #tab_task}
Bei der Gruppenaufgabe wählt jede Gruppe _eine_ Aufgabe. Sobald ein Gruppenmitglied im Schritt "Zuweisung Aufgabenstellung" eine Aufgabe gewählt hat, gilt sie für die ganze Gruppe, unabhängig davon, wer aus der Gruppe gewählt hat.

## Tab Abgabe {: #tab_submission}

Ist die Option "E-Mail-Bestätigung" aktiviert, erhalten alle Teilnehmenden der Gruppe eine Bestätigung per E-Mail, unabhängig davon, wer die Dateien erstellt, hochgeladen oder abgegeben hat.

## Tab Bewertung {: #tab_assessment}

Im Tab "Bewertung" des Kurseditors legen Sie fest, ob die Gruppen Punkte, eine Einstufung oder Note und den Status "Bestanden" oder "Nicht bestanden" erhalten.

Sind für die Gruppenaufgabe bereits Bewertungen vorhanden, zeigt OpenOlat im Tab "Bewertung" die Einstellungen unter "Konfiguration Bewertung" schreibgeschützt an. Bearbeitbar bleibt der Bereich "Bewertungsformular". Mit "Bearbeitungsmodus aktivieren" machen Sie die Einstellungen wieder bearbeitbar, siehe [Schreibschutz der Bewertungskonfiguration](Course_Elements/index.de.md#assessment_config_read_only). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

## Bewertung in der Kursansicht durchführen {: #assess_course_view}

Punkte und Feedback gelten für die ganze Gruppe und lassen sich für einzelne Gruppenmitglieder anpassen.

Die Gruppen bewerten Sie im Kurs bei geschlossenem Editor. Öffnen Sie dort den Kursbaustein, stehen über seiner Ansicht mehrere Schaltflächen nebeneinander, darunter immer die Segmente "Übersicht" und "Teilnehmer:innen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Das Segment "Teilnehmer:innen" zeigt die zugeordneten _Gruppen_, die Sie auswählen und bewerten. Beim Bewerten legen Sie mit der Option "Für die ganze Gruppe" fest, ob die Bewertung für alle Gruppenmitglieder gilt oder nur für ein einzelnes Mitglied.

Die Liste im Segment "Teilnehmer:innen" zeigt je Gruppe die Spalten "Schritt" und "Abgabedatum", bei eingeschalteter Aufgabenstellung zusätzlich "Aufgabe". Sobald für die Aufgabe eine Frist gilt, verlängern Sie die Fristen einer einzelnen Gruppe mit "Verlängern" in der Spalte "Fristen". Markieren Sie Gruppen in der Tabelle, um sie gemeinsam mit "Verlängern", "Resultate exportieren" oder "E-Mail" zu bearbeiten. Welche dieser Buttons erscheinen, hängt von der Konfiguration ab. Was die Spalten zeigen und wie Sie Zuweisung und Abgabe kontrollieren, beschreibt die Seite [Aufgabe betreuen](Course_Element_Task/Task_Coaching.de.md#coach_overview).

### Spalte "Gruppe" im Resultat-Export [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9601)" }](https://track.frentix.com/issue/OO-9601) {: #results_export}

Der Excel-Report aus "Resultate exportieren" führt bei der Gruppenaufgabe zusätzlich die Spalte "Gruppe" mit dem Namen der Gruppe, welche die Lösung abgegeben hat. Damit bleibt im Report nachvollziehbar, welche Abgabe zu welcher Gruppe gehört. Die übrigen Spalten sind unter [Excel-Report der Resultate](Assessing_tasks_and_group_tasks.de.md#results_export) beschrieben.

## Tab Erinnerungen & To-dos {: #tab_reminders_todo}
Bei der Gruppenaufgabe erstellt OpenOlat keine To-dos, auch wenn sich die Option in diesem Tab aktivieren lässt.

## Gruppenaufgabe aus Sicht der Teilnehmenden {: #group_task_user_perspective}

Alle Entscheidungen und Abgaben im Workflow gelten für die ganze Gruppe. Stimmen Sie sich deshalb in der Gruppe ab, _bevor_ jemand endgültig abgibt, und achten Sie gemeinsam auf die Fristen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensüberprüfung >](Course_Elements/Assessment/index.de.md)<br>
[Kursbaustein "Aufgabe" >](Course_Element_Task/index.de.md)<br>
[Lernbereiche >](Learning_Areas.de.md)<br>
[Aufgabe einrichten >](Course_Element_Task/Task_Setup.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Aufgabe betreuen >](Course_Element_Task/Task_Coaching.de.md)<br>
[Aufgaben und Gruppenaufgaben bewerten >](Assessing_tasks_and_group_tasks.de.md)

**Weiterführend**<br>
[Gruppen erstellen >](../groups/Create_Groups.de.md)<br>
[Gruppenadministration >](../groups/Group_Administration/index.de.md)

[Zum Seitenanfang ^](#course_element_group_tasks)
