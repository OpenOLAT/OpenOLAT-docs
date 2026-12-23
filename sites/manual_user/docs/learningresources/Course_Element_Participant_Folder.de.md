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

Teilnehmende sehen ihre eigenen beiden Ordner, Betreuer:innen die Ordner ihrer Teilnehmenden.

Betreuer:innen öffnen die Ordner im Kurs beim Kursbaustein oder im [Bewertungswerkzeug](Assessment_tool_overview/index.de.md). Soll die Abgabe mit Punkten bewertet werden, nehmen Sie den Kursbaustein ["Aufgabe"](Course_Element_Task/index.de.md).

## Tab "Ordner Einstellungen" {: #tab-folder-settings}

Im Tab "Ordner Einstellungen" im Kurseditor können Konfigurationen zum Abgabe- und Rückgabeordner vorgenommen werden. Standardmässig sind beide Ordner aktiviert und das Löschen und Überschreiben von Dateien ist den Teilnehmenden gestattet.

![Tab "Ordner Einstellungen": Abgabe- und Rückgabeordner aktivieren, Löschen und Überschreiben erlauben, Zeitfenster und Dokumentenzahl einschränken](assets/course_element_participant_folder_settings_v1_de.png){ class="shadow lightbox" title="Tab Ordner Einstellungen im Kurseditor" }

Ist der Teilnehmer:innen Abgabeordner aktiviert, können die Teilnehmenden Dateien hochladen oder direkt in OpenOlat erstellen. Haben Systemadministrator:innen in der System-Administration weitere Dokumenteneditoren aktiviert, ist auch die Erstellung von weiteren Dateiformaten wie Word, Excel oder PowerPoint Dateien möglich.

Für den Teilnehmer:innen Abgabeordner können auch weitere Konfigurationen vorgenommen werden. So können das Löschen und Überschreiben deaktiviert werden. Dies bedeutet, dass die Teilnehmenden keine Dokumente mehr löschen können, sobald sie diese hochgeladen bzw. erstellt haben. Alle Dokumente bleiben zwingend im Abgabeordner. Weiter kann ein Zeitfenster für die Abgabe festgelegt werden. Die Abgabe ist nur in diesem Zeitraum möglich. Ausserhalb des Zeitraumes können Dokumente nur heruntergeladen werden.

Zudem kann die Anzahl Dokumente, welche abgegeben werden können, eingeschränkt werden. Sobald diese Zahl erreicht ist, stehen keine Schreibwerkzeuge mehr zur Verfügung. Das heisst, die Dokumente können nicht mehr verschoben, kopiert, gezippt oder entzippt werden. Sie können jedoch weiterhin gelöscht werden. Falls gewünscht kann auch nur der Abgabe- oder nur der Rückgabeordner aktiviert werden.


!!! warning "Achtung"

    Für den Teilnehmer:innen Ordner existiert wie für alle Upload Bereiche eine Speicherbegrenzung. Die von der/dem Administrator:in eingestellten Begrenzungen für den Upload der Datei und die Begrenzung des gesamten Ordners werden angezeigt, wenn man versucht, eine Datei hochzuladen.

Eine ähnliche Konfiguration der Abgabe von Dateien und Dateirückgabe durch Betreuer:innen kann auch mit dem Kursbaustein ["Aufgabe"](Course_Element_Task/index.de.md) umgesetzt werden, nur dass die Möglichkeiten des Aufgabenbausteins deutlich umfassender und komplexer sind.

## Tab "Template Einstellungen"

Im Tab "Template Einstellungen" können sowohl für den Abgabe- als auch den Rückgabeordner Unterordner angelegt und so eine durchgehende Ordner-Struktur für alle Teilnehmenden angelegt werden. Zum Beispiel könnte ein Rückgabeordner einen Unterordner für inhaltliche Feedbacks und einen für ergänzende Dateien umfassen, oder ein Abgabeordner könnte eine gewisse gewünschte Struktur für die Abgaben widerspiegeln.

![Tab "Template Einstellungen" mit Unterordnern für Abgabe- und Rückgabeordner](assets/course_element_participant_folder_template_v1_de.png){ class="shadow lightbox" title="Tab Template Einstellungen im Kurseditor" }

!!! warning "Achtung"

    Die hier angelegten Unterordner können später nicht umbenannt werden. Lediglich ein Löschen und Neuanlegen ist möglich. Versucht jemand im Kurs, diese Unterordner umzubenennen, entstehen Kopien der Unterordner mit dem neuen Namen.

## Tab "Badges"
Wurde von dem/der Kursbesitzer:in unter `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"` die Vergabe von Badges aktiviert, wird im Kurseditor zu diesem Kursbaustein der Tab "Badges" angezeigt und es kann ein spezifischer Badge für diesen Kursbaustein erstellt werden.

## Weiterführende Informationen {: #further_information}

[Kommunikation und Kollaboration >](Course_Elements/Communication_and_Collaboration/index.de.md)<br>
[Kursbaustein "Aufgabe" >](Course_Element_Task/index.de.md)

[Zum Seitenanfang ^](#participant_folder)
