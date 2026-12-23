# Modul Kursbausteine {: #course_elements}

## Steckbrief

Name | Kursbausteine
---------|----------
Verfügbar seit | Release 18.2 (OO-7031)
Steuert | Startwerte neuer Kursbausteine "Aufgabe", "Gruppenaufgabe", "Struktur", "Teilnehmer:innen Ordner", "Test" und "Umfrage", etwa im Tab "Workflow" beim [Einrichten einer Aufgabe](../../manual_user/learningresources/Course_Element_Task/Task_Setup.de.md#workflow)

## Wozu dient das Modul "Kursbausteine"? {: #purpose}

Für die Kursbausteine "Aufgabe", "Gruppenaufgabe", "Struktur", "Teilnehmer:innen Ordner", "Test" und "Umfrage" legen Sie hier fest, mit welchen Werten sie starten, wenn Autor:innen sie neu in einen Kurs einfügen. So beginnen Autor:innen mit den Einstellungen, die in Ihrer Organisation üblich sind. Bestehende Kursbausteine behalten ihre Werte.

Die Liste in der System-Administration unter `Administration > Module > Kursbausteine` zeigt die Kursbausteine mit ihrer Funktionsgruppe. Die Spalte "Aktiviert" zeigt nur an, ob ein Kursbaustein eingeschaltet ist. Hat ein Kursbaustein einstellbare Vorgaben, öffnet die Spalte "Info" seine Handbuchseite, und in der Spalte "Einstellungen" steht der Link "Bearbeiten". In jeder Vorgabe stellt "Alle Werte auf Standard zurücksetzen" die Standardwerte wieder her.

![Weg zur Liste über die Einträge Module und Kursbausteine, in der Liste hervorgehoben die fünf Zeilen mit dem Link Bearbeiten: Aufgabe, Struktur, Teilnehmer:innen Ordner, Test und Umfrage](assets/modules_course_elements_list_v1_de.png){ class="shadow lightbox" title="Modul Kursbausteine in der System-Administration · 2026.12.22" }

## Kursbausteine "Aufgabe" und "Gruppenaufgabe" {: #course_element_task}

Wer einen Kursbaustein "Aufgabe" oder "Gruppenaufgabe" neu einfügt, findet im Tab "Workflow" die Werte vor, die Sie hier festlegen. Die Gruppenaufgabe hat in der Liste keine eigene Zeile, sie übernimmt die Vorgaben der Aufgabe. Sie öffnen die Vorgaben in der Zeile "Aufgabe" mit "Bearbeiten".

Unter "Abschnitte" legen Sie mit "Pflicht" fest, ob der Kursbaustein "obligatorisch" oder "freiwillig" ist. Das Feld "Pflicht" zeigt der Tab "Workflow" nur in herkömmlichen Kursen. Darunter schalten Sie die Abschnitte des Workflows ein: "Aufgabenstellung", "Abgabe", "Rückgabe und Feedback", "Überarbeitung", "Musterlösungen" und "Bewertung". "Überarbeitung" steht nur zur Wahl, wenn "Rückgabe und Feedback" eingeschaltet ist. Mindestens ein Abschnitt muss eingeschaltet sein. Unter "Dokumente Konfiguration" legen Sie fest, ob "Betreuer:innen können Dokumente hinzufügen und bearbeiten" gilt. Unter "Betreuung" schalten Sie "Zuweisung Betreuende/Teilnehmende" mit "Zuweisung aktivieren" ein. Diese Vorgabe wirkt nur in der Aufgabe.

Standardmässig steht "Pflicht" auf "obligatorisch", und alle Abschnitte sind eingeschaltet. Die beiden Optionen für Betreuer:innen sind ausgeschaltet. Die Einstellungen im Einzelnen beschreibt [Aufgabe einrichten, Tab "Workflow"](../../manual_user/learningresources/Course_Element_Task/Task_Setup.de.md#workflow).

## Kursbaustein "Struktur" [:octicons-tag-16:{ title="ab Release 21.2 (OO-9874)" }](https://track.frentix.com/issue/OO-9874){:target="_blank"} {: #course_element_structure}

Der Kursbaustein "Struktur" (kurz Strukturbaustein) gliedert einen Kurs in Kapitel. Öffnen Teilnehmende ein Kapitel, sehen sie zuerst eine Übersicht seiner Inhalte, eine eigene HTML-Seite oder direkt den ersten Kursbaustein. Welche dieser Darstellungen in neuen Strukturbausteinen vorgewählt ist, legen Sie hier fest. So zeigen neue Kurse Ihrer Organisation ihre Kapitel einheitlich, zum Beispiel immer mit einer Übersicht, und Autor:innen stellen das nicht in jedem Kapitel einzeln ein.

Die Vorgabe gilt für jeden Strukturbaustein, den Autor:innen neu einfügen, und für den Kurshauptknoten (den obersten Eintrag im Kurseditor) jedes neu erstellten Kurses. Bestehende Strukturbausteine sowie kopierte Kurse und Kursbausteine behalten ihre Werte. Kursbesitzer:innen wählen die Darstellung danach für jeden Strukturbaustein einzeln unter `Kurs > Administration > Kurseditor` im Tab "Übersicht", siehe [Kursbaustein "Struktur", Tab "Übersicht"](../../manual_user/learningresources/Course_Element_Structure.de.md#overview).

![Die Vorgabe wirkt auf neue Strukturbausteine und neue Kurse, Bestehendes und Kopien bleiben unverändert](assets/modules_course_elements_structure_defaults_v1_de.svg){ class="shadow lightbox" title="Wirkung der Vorgabe für den Kursbaustein Struktur · 2026.12.22" }

Als Systemadministrator:in öffnen Sie die Vorgaben unter `Administration > Module > Kursbausteine` in der Zeile "Struktur" mit "Bearbeiten". Unter "Darstellung" wählen Sie bei "Als" zwischen "Automatische Übersicht", "Automatische Übersicht mit Vorschau", "Eigene HTML-Seite" und "Keine Übersicht, erster sichtbarer Kursbaustein aktivieren". Bei den beiden automatischen Übersichten legen Sie mit "Layout" zusätzlich fest, ob sie "Einspaltig" oder "Zweispaltig" erscheinen.

![Bei "Als" ist "Automatische Übersicht" gewählt, darunter erscheint "Layout" mit "Einspaltig" und "Zweispaltig"](assets/modules_course_elements_structure_v1_de.png){ class="shadow lightbox" title="Vorgaben für den Kursbaustein Struktur in der Administration · 2026.12.22" }

Standardmässig ist "Keine Übersicht, erster sichtbarer Kursbaustein aktivieren" gewählt: Ein neuer Strukturbaustein öffnet direkt den ersten Kursbaustein. Für die automatischen Übersichten steht "Layout" auf "Zweispaltig".

Die Vorgabe "Eigene HTML-Seite" eignet sich, wenn die Kapitel Ihrer Kurse mit einer selbst gestalteten Seite beginnen sollen. Autor:innen wählen oder erstellen dafür in jedem neuen Strukturbaustein und am Kurshauptknoten eines neuen Kurses eine individuelle HTML-Seite. Ist das im Alltag nicht gewünscht, stellen sie in einem zusätzlichen Schritt im Tab "Übersicht" auf eine andere Darstellung um: Die Darstellung lässt sich jederzeit ändern und muss nicht der Vorgabe folgen.

## Kursbaustein "Teilnehmer:innen Ordner" {: #course_element_participant_folder}

Wer einen Kursbaustein "Teilnehmer:innen Ordner" neu einfügt, findet im Tab "Ordner Einstellungen" die Werte vor, die Sie hier festlegen. Sie öffnen die Vorgaben in der Zeile "Teilnehmer:innen Ordner" mit "Bearbeiten".

Unter "Konfiguration des Abgabe- und Rückgabeordners" stehen "Betreuer:innen Rückgabeordner aktivieren", "Teilnehmer:innen Abgabeordner aktivieren", "Löschen und Überschreiben von Dokumenten erlauben" und "Anzahl der einstellbaren Dokumente einschränken" mit der Zahl im Feld "Limite". Mindestens einer der beiden Ordner muss eingeschaltet sein.

Standardmässig sind beide Ordner eingeschaltet, und Löschen und Überschreiben ist erlaubt. Die Anzahl der Dokumente ist nicht eingeschränkt. Die Einstellungen im Einzelnen beschreibt [Kursbaustein "Teilnehmer:innen Ordner"](../../manual_user/learningresources/Course_Element_Participant_Folder.de.md).

## Kursbaustein "Test" {: #course_element_test}

Wer einen Kursbaustein "Test" neu einfügt, findet im Tab "Test-Konfiguration" im Abschnitt "Report" die Werte vor, die Sie hier festlegen. Sie öffnen die Vorgaben in der Zeile "Test" mit "Bearbeiten".

Zur Wahl stehen "Leistungsübersicht auf Test-Startseite anzeigen", "Resultate auf Test-Startseite anzeigen" mit "Nein" oder "Immer" und "Resultate nach Abgabe des Tests anzeigen". Unter "Übersicht Resultate" wählen Sie, welche Teile die Resultate zeigen: "Testzusammenfassung", "Sektionszusammenfassung", "Fragezusammenfassung", "Antwort, von Teilnehmer:in abgegeben" und "Lösung".

Standardmässig ist nur "Leistungsübersicht auf Test-Startseite anzeigen" eingeschaltet. "Resultate auf Test-Startseite anzeigen" steht auf "Nein", und unter "Übersicht Resultate" ist nichts gewählt. Die Einstellungen im Einzelnen beschreibt [Test einrichten, Abschnitt Report](../../manual_user/learningresources/Course_Element_Test/Test_Setup.de.md#section_report).

## Kursbaustein "Umfrage" [:octicons-tag-16:{ title="ab Release 18.2 (OO-7529)" }](https://track.frentix.com/issue/OO-7529){:target="_blank"} {: #course_element_survey}

Wer einen Kursbaustein "Umfrage" neu einfügt, findet im Tab "Umfrage" unter "Berechtigungen" die Rollen vorgewählt, die Sie hier festlegen. So passt die Vorgabe zu Ihrer Organisation, etwa wenn Teilnehmende die Resultate von Umfragen in der Regel sehen sollen. Sie öffnen die Vorgaben in der Zeile "Umfrage" mit "Bearbeiten".

Unter "Teilnahme durch" wählen Sie, welche Rollen an der Umfrage teilnehmen, unter "Resultate sichtbar für", welche Rollen die Resultate sehen. Zur Wahl stehen jeweils "Besitzer:innen", "Betreuer:innen", "Teilnehmer:innen" und "Gast". Standardmässig nehmen die Teilnehmer:innen teil, und die Resultate sehen die Besitzer:innen und Betreuer:innen. Mit "Alle Werte auf Standard zurücksetzen" stellen Sie diese Ausgangswerte wieder her.

Kursbesitzer:innen ändern die Berechtigungen danach in jedem Kursbaustein einzeln, siehe [Kursbaustein "Umfrage", Tab "Umfrage"](../../manual_user/learningresources/Course_Element_Survey.de.md#survey).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Aufgabe einrichten >](../../manual_user/learningresources/Course_Element_Task/Task_Setup.de.md)<br>
[Kursbaustein "Struktur" >](../../manual_user/learningresources/Course_Element_Structure.de.md)<br>
[Kursbaustein "Teilnehmer:innen Ordner" >](../../manual_user/learningresources/Course_Element_Participant_Folder.de.md)<br>
[Test einrichten >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.de.md)<br>
[Kursbaustein "Umfrage" >](../../manual_user/learningresources/Course_Element_Survey.de.md)

**Weiterführend**<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#course_elements)
