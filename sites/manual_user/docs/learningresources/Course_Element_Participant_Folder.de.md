# Kursbaustein "Teilnehmer:innen Ordner" {: #participant_folder}

## Steckbrief

Name | Teilnehmer:innen Ordner
---------|----------
Icon | :o_icon_o_pf_icon:
Verfügbar seit | aktualisiert in Release 18.0
Funktionsgruppe | [Kommunikation und Kollaboration](Course_Elements/Communication_and_Collaboration/index.de.md)
Verwendungszweck | Dateiaustausch zwischen Teilnehmenden und Betreuenden (je Teilnehmer:in ein Abgabeordner und ein Rückgabeordner)
Bewertbar | nein
Spezialität / Hinweis |


Mit dem Kursbaustein "Teilnehmer:innen Ordner" tauschen Teilnehmende und Betreuer:innen Dateien aus. Jede teilnehmende Person hat dafür zwei eigene Ordner:

* **Teilnehmer:innen Abgabeordner:** Hier gibt die Person Dateien an ihre Betreuer:innen ab.
* **Betreuer:innen Rückgabeordner:** Hier legen die Betreuer:innen Dateien für die Person ab. Mit "Dokument an mehrere verteilen" geben sie eine Datei gleichzeitig an alle ausgewählten Teilnehmenden zurück.

Teilnehmende sehen ihre eigenen beiden Ordner, Betreuer:innen die Ordner ihrer Teilnehmenden. Gilt für die Abgabe eine Frist oder eine Höchstzahl Dokumente, stehen beide Angaben über den Ordnern.

![Eine teilnehmende Person sieht ihren Rückgabeordner und ihren Abgabeordner, darüber die erlaubte Anzahl Dokumente und das Ende der Abgabe](assets/course_element_participant_folder_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Teilnehmer:innen Ordner in der Kursansicht · 2026.12.24" }

Betreuer:innen öffnen die Ordner im Kurs beim Kursbaustein oder im [Bewertungswerkzeug](Assessment_tool_overview/index.de.md). Soll die Abgabe mit Punkten bewertet werden, nehmen Sie den Kursbaustein ["Aufgabe"](Course_Element_Task/index.de.md).

## Tab "Ordner Einstellungen" {: #tab-folder-settings}

Im Tab "Ordner Einstellungen" im Kurseditor legen Sie fest, welche der beiden Ordner es gibt und welche Regeln für die Abgabe gelten. Standardmässig sind beide Ordner aktiviert, und Teilnehmende dürfen ihre Dokumente löschen und überschreiben. Brauchen Sie nur die Abgabe oder nur die Rückgabe, entfernen Sie das Häkchen beim anderen Ordner. Mindestens ein Ordner bleibt aktiviert.

Ist "Teilnehmer:innen Abgabeordner aktivieren" angehakt, stehen drei Regeln für die Abgabe zur Wahl:

* **Löschen und Überschreiben von Dokumenten erlauben**: Entfernen Sie das Häkchen, wenn jede Abgabe erhalten bleiben soll. Teilnehmende können ein abgegebenes Dokument dann weder löschen noch überschreiben.
* **Zeitfenster für Abgabe festlegen**: Teilnehmende geben ihre Dokumente nur in diesem Zeitraum ab. Tragen Sie bei "von" und "bis" Datum und Uhrzeit ein, beide Angaben sind Pflicht. Ausserhalb des Zeitfensters können Teilnehmende ihre Dokumente nur ansehen und herunterladen.
* **Anzahl der einstellbaren Dokumente einschränken**: Tragen Sie ein, wie viele Dokumente jede Person höchstens abgibt. Dokumente in Unterordnern zählen mit. Ist die Zahl erreicht, kann die Person keine weiteren Dokumente hochladen, erstellen oder kopieren. Ist das Löschen erlaubt, schafft das Löschen eines Dokuments wieder Platz.

Mit "Speichern" übernehmen Sie die Einstellungen. Für Teilnehmende gelten sie, sobald Sie den Kurs [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).

![Abgabe- und Rückgabeordner sind aktiviert, die Abgabe ist auf ein Zeitfenster und auf drei Dokumente beschränkt](assets/course_element_participant_folder_config_v1_de.png){ class="shadow lightbox" title="Tab Ordner Einstellungen im Kurseditor · 2026.12.24" }

Teilnehmende laden ihre Dokumente hoch oder erstellen sie direkt in OpenOlat. Word-, Excel- und PowerPoint-Dateien erstellen sie dort, wenn Systemadministrator:innen in der System-Administration einen Dokumenteneditor eingeschaltet haben: `Administration > Externe Werkzeuge > Dokumenteneditoren`.

!!! warning "Achtung"

    Der Speicherplatz im Teilnehmer:innen Ordner ist begrenzt. Wie viel davon belegt ist, steht unterhalb der Ordner. Wie gross eine einzelne Datei sein darf, sehen Teilnehmende beim Hochladen.

Soll die Abgabe mehrere Schritte haben, etwa Aufgabenstellung, Feedback und Überarbeitung mit Frist, nehmen Sie den Kursbaustein ["Aufgabe"](Course_Element_Task/index.de.md).

## Tab "Template Einstellungen"

Im Tab "Template Einstellungen" können sowohl für den Abgabe- als auch den Rückgabeordner Unterordner angelegt und so eine durchgehende Ordner-Struktur für alle Teilnehmenden angelegt werden. Zum Beispiel könnte ein Rückgabeordner einen Unterordner für inhaltliche Feedbacks und einen für ergänzende Dateien umfassen, oder ein Abgabeordner könnte eine gewisse gewünschte Struktur für die Abgaben widerspiegeln.

![Der Rückgabeordner enthält die Unterordner "Feedback" und "Ergänzende Dateien", der Abgabeordner die Unterordner "Entwurf" und "Endfassung"](assets/course_element_participant_folder_template_v2_de.png){ class="shadow lightbox" title="Tab Template Einstellungen im Kurseditor · 2026.12.24" }

!!! warning "Achtung"

    Die hier angelegten Unterordner können später nicht umbenannt werden. Lediglich ein Löschen und Neuanlegen ist möglich. Versucht jemand im Kurs, diese Unterordner umzubenennen, entstehen Kopien der Unterordner mit dem neuen Namen.

## Tab "Badges"
Wurde von dem/der Kursbesitzer:in unter `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"` die Vergabe von Badges aktiviert, wird im Kurseditor zu diesem Kursbaustein der Tab "Badges" angezeigt und es kann ein spezifischer Badge für diesen Kursbaustein erstellt werden.

## Weiterführende Informationen {: #further_information}

[Kommunikation und Kollaboration >](Course_Elements/Communication_and_Collaboration/index.de.md)<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)<br>
[Kursbaustein "Aufgabe" >](Course_Element_Task/index.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Kursbaustein "Ordner" >](Course_Element_Folder.de.md)<br>
[Wie kann ich Abgabemöglichkeiten für Dokumente einrichten? >](../../manual_how-to/document_upload/document_upload.de.md)

[Zum Seitenanfang ^](#participant_folder)
