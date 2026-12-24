# Video aufnehmen {: #video_recording}

## Voraussetzungen

* Wenn in OpenOlat Videos aufgenommen werden sollen, muss zunächst eine Kamera verfügbar sein. Sie muss grundsätzlich auf dem Gerät aktiviert worden sein.

* Damit die Kamera auch in OpenOlat für Aufnahmen genutzt werden kann, muss sie für OpenOlat frei gegeben sein.

* *Nur macOS:* In anderen Browsern als Safari muss die allgemeine Erlaubnis zur Verwendung des Mikrofons und der Kamera erteilt werden. Stellen Sie diese Berechtigungen auf dem Mac für die Browser ein, die Sie für OpenOlat verwenden:<br>
  `System Settings > Privacy & Security > Microphone` und<br>
  `System Settings > Privacy & Security > Camera`

* Auf der Gegenseite muss in OpenOlat die **Möglichkeit zu Videoaufnahmen** durch Systemadministrator:innen in der System-Administration aktiviert worden sein:<br>
`Administration > Module > Audio/Video-Aufnahme`

* Die Einstellungen für das **Transcoding** der Aufnahmen (Einstellungen zu Dateigrösse und Bildqualität) werden ebenfalls in der System-Administration gemacht unter:<br>
`Administration > Module > Audio/Video-Aufnahme`


## Wo können in OpenOlat Videos aufgenommen werden?

### Aufnahme im Media Center

Öffnen Sie das **persönliche Menü** durch Klick auf das kleine Bild oder Dreieck rechts oben.
Öffnen Sie darin dann das Media Center.

Unter den Möglichkeiten zum Hinzufügen neuer Mediendateien befindet sich auch **"Video aufzeichnen"**.

![Eintrag Video aufzeichnen im Menü des Buttons Mediendatei hinzufügen, im Media Center](assets/video_recording_mediacenter_v1_de.png){ class=" shadow lightbox" title="Button Mediendatei hinzufügen im Media Center" }


### Aufnahme im Kursbaustein Seite

Im Kursbaustein Seite kann innerhalb eines Layout-Elements auch ein Video eingefügt werden.

![Inhaltstyp Video in der Auswahl Inhalt hinzufügen eines Layout-Elements, im Kursbaustein Seite](assets/video_recording_page_v1_de.png){ class=" shadow lightbox" title="Inhalt hinzufügen im Kursbaustein Seite" }

Hat man sich dafür entschieden, erscheint ein Popup zur Auswahl eines vorhandenen Videos. Im Popup befindet sich zusätzlich ein Button zur Aufnahme eines eigenen Videos.

![Buttons Video aufnehmen und Video hinzufügen im Dialog Video auswählen, im Kursbaustein Seite](assets/video_recording_page_add_v1_de.png){ class=" shadow lightbox" title="Dialog Video auswählen im Kursbaustein Seite" }


### Aufnahme im Kursbaustein HTML-Seite

Der in OpenOlat verwendete HTML-Editor (Tiny) wird auch für das Einfügen und Aufzeichnen von Videos verwendet. Die Option zum Aufzeichnen eines Videos befindet sich unter den Werkzeugen, die auch zum Einfügen bereits vorhandener Medien verwendet werden.

![Symbol zum Einfügen von Medien in der Werkzeugleiste des HTML-Editors, im Kursbaustein HTML-Seite](assets/video_recording_html_editor_v1_de.png){ class=" shadow lightbox" title="Werkzeugleiste des HTML-Editors" }


!!! note "Hinweis"

    Im HTML-Editor sind Videoaufnahmen zwar prinzipiell möglich, an manchen Stellen werden bei Aufruf des Editors aber aus verschiedenen Gründen nicht alle Bearbeitungsmöglichkeiten angeboten. Es kann also sein, dass beim Aufruf des HTML-Editors die Option zum Aufzeichnen eines Videos angeboten wird, bei einem Aufruf von anderer Stelle aus nicht.



### Aufnahme im Kursbaustein Aufgabe

Die Möglichkeit zu Videoaufnahmen in einer Aufgabe ist in den Workflow eingebettet. Sie finden die Recording-Funktion im Arbeitsschritt, wo das Video als Aufgabenstellung oder Musterlösung eingefügt werden soll.

![Eintrag Video aufnehmen im Menü des Buttons Aufgabe erstellen, Tab Aufgabenstellung des Kursbausteins Aufgabe im Kurseditor](assets/video_recording_task_create_task_v1_de.png){ class=" shadow lightbox" title="Tab Aufgabenstellung im Kurseditor" }

![Eintrag Video aufnehmen im Menü des Buttons Musterlösung erstellen, Tab Musterlösung des Kursbausteins Aufgabe im Kurseditor](assets/video_recording_task_create_solution_v1_de.png){ class=" shadow lightbox" title="Tab Musterlösung im Kurseditor" }

Für Videoaufnahmen, die im Kursbaustein "Aufgabe" aufgezeichnet werden, besteht aktuell keine Möglichkeit zur Speicherung und Verlinkung im Media Center.


### Aufnahme im Kursbaustein Gruppenaufgabe

Die Videoaufnahme im Kursbaustein "Gruppenaufgabe" funktioniert wie im Kursbaustein "Aufgabe".



## Wo werden die Videoaufnahmen gespeichert?

**Innerhalb eines Kursbausteins aufgenommene Videos** werden auch bei diesem Kursbaustein gespeichert.
Im Autorenbereich, im Ablageordner und im Media Center sind sie nicht aufgeführt. Eine Ausnahme ist der Kursbaustein Seite: Seine Aufnahmen finden Sie im Media Center.

![Die aufgenommene mp4-Datei steht in der Aufgabenliste in der Spalte Datei, neben den hochgeladenen Aufgaben](assets/video_recording_task_storage_v2_de.png){ class="shadow lightbox" title="Segment Verwalten im Kursbaustein Aufgabe · 2026.12.24" }

Wird dagegen die **Videoaufnahme im Media Center** gestartet, wird das Video auch im Media Center gespeichert.


## In welchem Format und welcher Qualität werden Aufnahmen gespeichert?

In OpenOlat gemachte Video-Aufnahmen werden immer als **mp4-Dateien** gespeichert. Dies ist dadurch begründet, dass nur das mp4-Format von allen Browsern unterstützt wird.

Für reine Audios ist es das m4a-Format.

In welcher **Bildgrösse** ein Video aufgenommen wird, ist in erster Linie abhängig von Browser und Kamera. Die Grösse wird im Aufnahmefenster links oben angezeigt.

Um den Speicherverbrauch durch Videos der Teilnehmer:innen etwas zu steuern, kann z.B. im Kursbaustein "Aufgabe" die **Auflösung** für die Videoaufnahmen nur durch die Kursbesitzer:innen eingestellt werden. Die Teilnehmer:innen machen dann alle Aufnahmen in dieser Standardqualität.

!!! tip "Empfehlung"

    Verwenden Sie wenn möglich eine mittlere Auflösung.<br>
    Eine grosse Auflösung erzeugt wesentlich grössere Dateien und verbraucht entsprechend Speicherplatz.
    Bei einer kleinen Auflösung ist zwar die Dateigrösse optimiert, jedoch kann die Qualität des Bildes ungenügend werden. Berücksichtigen Sie in jedem Fall das aufgenommene Motiv. Wenn Details scharf abgebildet werden müssen, ist eine höhere Auflösung berechtigt. Bei grossen einheitlichen Flächen im Bild reduziert eine geringe Auflösung die Qualität so gut wie nicht.


![Auswahl der Aufnahmequalität mit den Stufen Lower, Standard und Higher quality, Aufnahmefenster Record video mit der Bildgrösse 640 x 480 links oben](assets/video_recording_quality_v1_en.png){ class=" shadow lightbox" title="Aufnahmefenster Record video" }

Nachdem ein Video aufgenommen wurde, passt es OpenOlat in Bildgrösse, Auflösung und Qualität den voreingestellten Standards an. Dieses **Transcoding** wird automatisch von OpenOlat ausgeführt und die Videos werden dann gemäss den Voreinstellungen gespeichert. Das gewährleistet, dass die Videos bei der Anzeige in einem passenden Seitenverhältnis angezeigt werden und die Dateigrösse für die Speicherung optimiert wird.


## Wie viel Speicherplatz steht für meine Videos zur Verfügung?

Bsp.: Media Center<br>
In der linken unteren Ecke sehen Sie den verfügbaren Speicherplatz (für das gesamte Media Center) und wieviel davon bereits belegt ist. Der verfügbare Platz kann von den Administrator:innen bestimmt werden.

![Anzeige 0 B von 102.4 MB belegt in der linken unteren Ecke, im Media Center](assets/video_recording_space_v1_de.png){ class=" shadow lightbox" title="Linke untere Ecke im Media Center" }


## Wie lassen sich Videoaufnahmen exportieren?


### Download aus dem Kursbaustein Aufgabe und Gruppenaufgabe

Videoaufnahmen aus der Aufgabenstellung und aus der Musterlösung laden Sie direkt im Kursbaustein herunter. Öffnen Sie dazu im Segment "Verwalten" das 3-Punkte-Menü am Ende der Zeile und wählen Sie "Datei herunterladen".

![Eintrag Datei herunterladen im 3-Punkte-Menü einer Aufgabenzeile](assets/video_recording_task_download_v2_de.png){ class="shadow lightbox" title="Segment Verwalten im Kursbaustein Aufgabe · 2026.12.24" }


### Download aus dem Media Center

Wählen und öffnen Sie im Media Center das gewünschte Video. Unter dem Button mit den 3 Punkten finden Sie die Option zum Herunterladen.

![Eintrag Herunterladen im Drei-Punkte-Menü der Detailansicht eines Videos, im Media Center](assets/video_recording_mediacenter_download_v1_de.png){ class=" shadow lightbox" title="Detailansicht eines Videos im Media Center" }

!!! info "Wichtig"

    Ein Video, das innerhalb eines Kursbausteins aufgenommen wurde, wird **nicht** im Ablageordner des Kurses abgelegt.


## Weiterführende Informationen {: #further_information}

[Video: Übersicht >](Video/index.de.md)<br>
[Media Center: Konzept >](Media_Center_Concept/index.de.md)<br>
[Aufgabe einrichten >](../learningresources/Course_Element_Task/Task_Setup.de.md)<br>
[Modul Audio/Video-Aufnahme >](../../manual_admin/administration/Modules_Audio_Video_Recording.de.md)

[Zum Seitenanfang ^](#video_recording)
