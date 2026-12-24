# Kursbaustein "Dateidiskussion" {: #file_dialog}


## Steckbrief

Name | Dateidiskussion
---------|----------
Icon | ![Dateidiskussion Icon](assets/file_dialog_icon.png){ class=size24  }
Verfügbar seit | Neuauflage mit Release 18.0
Funktionsgruppe | [Kommunikation und Kollaboration](Course_Elements/Communication_and_Collaboration/index.de.md)
Verwendungszweck | Kombination aus Forum und Ordner zur Diskussion von Dokumenten
Bewertbar | nein
Spezialität / Hinweis |


## Funktionsprinzip / Verwendung

Mit dem Kursbaustein "Dateidiskussion" diskutieren Teilnehmende und Betreuer:innen ein Dokument direkt bei der Datei. Zu jeder Datei eröffnen sie ein oder mehrere Diskussionsthemen und antworten auf Beiträge wie in einem Forum.

Der Baustein eignet sich, wenn Lernende sich mit einem konkreten Dokument auseinandersetzen sollen: etwa einem Artikel, einer Grafik, einem Vorlesungsskript oder einem Konzeptpapier. Möchten Sie Dateien nur bereitstellen, verwenden Sie den Kursbaustein ["Ordner"](Course_Element_Folder.de.md). Für eine Diskussion ohne Datei eignet sich der Kursbaustein ["Forum"](Course_Element_Forum.de.md).

Im Kurs hat jede Datei eine eigene Karte. Sie zeigt, wie viele Themen und Beiträge es zur Datei gibt, was davon neu ist und wann die letzte Aktivität war. Ein Klick auf die Karte öffnet die Datei mit ihren Diskussionsthemen. Mit den beiden Icons oberhalb der Karten wechseln Sie zwischen Karten und Tabelle.

![Jede Datei hat eine eigene Karte: Teilnehmende sehen, wie viele Themen und Beiträge es dazu gibt und was neu ist](assets/course_element_file_dialog_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Dateidiskussion in der Kursansicht · 2026.12.24" }

Im Kurseditor fügen Sie den Baustein "Dateidiskussion" hinzu. Im Tab "Dateien" laden Sie die Dokumente hoch, im Tab "Konfiguration" legen Sie fest, wer Dateien hochladen, mitdiskutieren und moderieren darf.

## Dateidiskussion anlegen
Kursbesitzer:innen und weitere Personen mit Berechtigung können den Button "Dateidiskussion erstellen" anklicken. Der Button steht sowohl im Kurseditor als auch im Kurs bei geschlossenem Kurseditor zur Verfügung.

![Im Tab "Dateien" legen Sie mit "Dateidiskussion erstellen" für jedes Dokument eine eigene Diskussion an, die Tabelle darunter zeigt alle Dateien](assets/course_element_file_dialog_create_v1_de.png){ class="shadow lightbox" title="Tab Dateien im Kurseditor · 2026.12.24" }

Nach dem Klick auf "Dateidiskussion erstellen" laden Sie eine Datei als Diskussionsgrundlage hoch. Kursbesitzer:innen und Personen mit dem Recht "Kurseditor" wählen stattdessen auf Wunsch eine Datei aus dem Ablageordner des Kurses.

In den meisten Fällen ist es sinnvoll, dass von dem/der Besitzer:in oder dem/der Betreuer:in initial eine Datei als Diskussionsgrundlage bereitgestellt wird.

!!! note "Hinweis"

    Wird Ihnen kein Button "Dateidiskussion erstellen" angezeigt, verfügen Sie nicht über die Berechtigung. Siehe Abschnitt [Wer darf Dateien hochladen, mitdiskutieren und moderieren?](#uploading-files)


!!! tip "Tipp"

    Besteht kein zwingender inhaltlicher Zusammenhang zwischen den Dateien, empfiehlt sich die Verwendung mehrerer Kursbausteine vom Typ "Dateidiskussion", um die Diskussionsthemen zu separieren und übersichtlicher zu machen. Die Kursbausteine können im Menü evtl. bereits mit hilfreichen Titeln beschriftet und unterschieden werden.


## Dateien organisieren

### Wer darf Dateien hochladen, mitdiskutieren und moderieren? [:octicons-tag-16:{ title="ab Release 15.5 (OO-5256)" }](https://track.frentix.com/issue/OO-5256) {: #uploading-files}

Wer was darf, legen Sie im Kurseditor im Tab "Konfiguration" fest. Zu jedem der drei Rechte zeigen Häkchen, welche Kursrollen es haben. Standardmässig sind alle Häkchen gesetzt:

* **Moderator** (Betreuer:innen): auf Beiträge antworten, Beiträge anderer bearbeiten, löschen und verschieben, Diskussionen beenden oder verbergen.
* **Datei hochladen und Diskussionsthema erstellen** (Betreuer:innen, Teilnehmer:innen): neue Dateien und neue Diskussionsthemen anlegen.
* **Forumsbeiträge erstellen** (Betreuer:innen, Teilnehmer:innen): auf Beiträge antworten.

Sollen Teilnehmende nur antworten, entfernen Sie bei "Datei hochladen und Diskussionsthema erstellen" das Häkchen "Teilnehmer:innen". Dateien und Diskussionsthemen legen dann Betreuer:innen und Kursbesitzer:innen an. Kursbesitzer:innen haben immer alle Rechte. Geänderte Rechte gelten, sobald Sie den Kurs [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).

![Je Berechtigung legen Häkchen fest, welche Kursrollen moderieren, Dateien hochladen und Forumsbeiträge erstellen, rechts der Schalter für die erweiterte Konfiguration](assets/course_element_file_dialog_config_v2_de.png){ class="shadow lightbox" title="Tab Konfiguration im Kurseditor · 2026.12.24" }

Mit dem Schalter "Erweiterte Konfiguration anzeigen" geben Sie ein Recht auch einzelnen Personen oder Gruppen, oder Sie begrenzen es zeitlich, etwa den Upload bis zu einem Stichtag. Anstelle der Häkchen erscheint dann eine Tabelle mit einer Zeile je Rolle, Person oder Gruppe und den Spalten "Beginn" und "Ende". Schalten Sie die erweiterte Konfiguration wieder aus, löscht OpenOlat nach einer Rückfrage die Einstellungen dieser Tabelle.


### Welche Dateiformate sind möglich?

Hochgeladen werden können prinzipiell alle Dateiformate (Word, Excel, Bilder, Videos, Audio, usw.)

Zum Öffnen muss jedoch ein entsprechendes Werkzeug in OpenOlat vorhanden sein. Z.B. eine Lizenz für Microsoft Office oder ONLYOFFICE. Andere, spezielle Dateiformate (z.B. .log oder .psd) können ebenfalls hochgeladen, aber nicht in OpenOlat geöffnet werden. Der Button zum Öffnen wird dann gar nicht angezeigt.

!!! tip "Tipp für spezielle Dateiformate"

    Möchten sich z.B. Grafiken über eine Photoshop-Datei (.psd) austauschen, kann die Datei aus OpenOlat heruntergeladen werden und dann jeweils lokal mit passender Software geöffnet werden (ausserhalb OpenOlat).


### Wo liegen diese Dateien?

Die in den Kursbaustein Dateidiskussion hochgeladenen Dateien werden in einem Pfad innerhalb der Dateiablage von OpenOlat gespeichert, nicht im Ablageordner. Ein Zugriff auf diese Dateien ist also ausschliesslich über den Kursbaustein Dateidiskussion möglich.

## Diskussion führen

!!! note "Hinweis"

    Eine Diskussion kann erst beginnen, wenn eine Datei als Diskussionsgrundlage hochgeladen wurde.


### Wie wird ein Diskussionsthema eröffnet?

Öffnen Sie im Kursbaustein die Datei. Unterhalb der Datei steht die "Übersicht der Diskussionsthemen". Mit dem Button "Diskussionsthema eröffnen" beginnen Sie ein neues Thema. Zu jeder Datei können Sie mehrere Themen eröffnen.

![Die Übersicht der Diskussionsthemen zeigt je Thema die Zahl der Beiträge und was neu ist, darüber eröffnen Sie mit dem Button ein weiteres Thema](assets/course_element_file_dialog_topic_overview_v1_de.png){ class="shadow lightbox" title="Übersicht der Diskussionsthemen einer Datei · 2026.12.24" }

### Zu diskutierende Dateien öffnen oder herunterladen

Wenn Teilnehmende oder Betreuende den Kursbaustein Dateidiskussion anwählen, sehen sie zunächst alle schon angelegten Dateidiskussionen bzw. die Dateien, hinter denen sich jeweils eine eigene Dateidiskussion befindet. Durch Wahl eines Elements gelangen sie in die entsprechende Dateidiskussion.

### Wie wird ein Diskussionsbeitrag ergänzt?

Diskussionsteilnehmer:innen können Antworten mit oder ohne Zitat des vorherigen Beitrags verfassen. 
Wird ein Beitrag nachträglich bearbeitet, erscheint dies in der Kopfzeile; angezeigt wird jeweils der letzte Bearbeitungsschritt.
Beim Erstellen oder Bearbeiten eines Beitrags können zudem Dateien angehängt werden.

![Ein Beitrag zeigt in der Kopfzeile die letzte Bearbeitung, darunter die Buttons zum Antworten und die angehängte Datei](assets/course_element_file_dialog_post_v1_de.png){ class="shadow lightbox" title="Diskussionsbeitrag in der Kursansicht · 2026.12.24" }

!!! tip "Tipp"

    Sie können sich auch über das Glockensymbol ein Abonnement einrichten, um bei neuen Beiträgen informiert zu werden.

### Welche Aufgabe haben Moderator:innen?

Moderator:innen haben gewöhnlich drei Aufgaben:

* Sie setzen die Diskussion in Gang, zum Beispiel mit einer Datei als Diskussionsgrundlage.
* Sie beobachten und steuern die Diskussion inhaltlich.
* Sie greifen bei Bedarf ein.

Ein Diskussionsthema mit beleidigenden oder unpassenden Beiträgen blenden Sie aus: Öffnen Sie das Diskussionsthema und wählen Sie im 3-Punkte-Menü oberhalb der Beiträge "Diskussion verbergen". Das Menü sehen Sie im Bild unter [Ein Diskussionsthema beenden](#close_topic). Bearbeiten Moderator:innen einen Beitrag, steht die Änderung in der Kopfzeile des Beitrags.

!!! note "Hinweis"

    Wer moderiert, legen Sie im Kurseditor im Tab "Konfiguration" fest: alle Betreuer:innen oder einzelne Personen (siehe [Wer darf Dateien hochladen, mitdiskutieren und moderieren?](#uploading-files)).


### Beiträge durchsuchen, Darstellung der Diskussion

Oberhalb der Beiträge einer Dateidiskussion ermöglichen verschiedene Buttons eine Änderung der Darstellung der Beiträge. Zum Beispiel können die Diskussionsbeiträge verschachtelt (Antworten jeweils eingerückt) dargestellt werden. Oder Sie können sich nur die neusten Beiträge anzeigen lassen. Das erleichtert das Durchsuchen umfangreicher Diskussionen.

![Mit den fünf Buttons oberhalb der Beiträge wechseln Sie die Darstellung, hier sind die Antworten eingerückt](assets/course_element_file_dialog_display_v1_de.png){ class="shadow lightbox" title="Darstellung der Beiträge in der Kursansicht · 2026.12.24" }


### Verschieben von Beiträgen

Moderator:innen und Kursbesitzer:innen können Diskussionsbeiträge an eine andere Stelle verschieben. Das Ziel kann auch in einem anderen Kursbaustein oder in einem anderen Kurs liegen.

Sie verschieben einen einzelnen Beitrag, einen Teil eines Diskussionsthemas mit allen Antworten darunter oder ein ganzes Diskussionsthema.

Den Assistenten zum Verschieben öffnen Sie im Menü des Beitrags mit "Verschieben in anderes Forum".

![Das 3-Punkte-Menü unter dem Beitrag enthält "Verschieben in anderes Forum"](assets/course_element_file_dialog_move_menu_v1_de.png){ class="shadow lightbox" title="Menü eines Beitrags in der Kursansicht · 2026.12.24" }

Im Assistenten wählen Sie nacheinander den Kurs, das Forum und das Diskussionsthema am Ziel. Der Assistent nennt das Diskussionsthema "Diskussionsfaden".

![Im ersten Schritt des Assistenten wählen Sie, ob das Ziel im gleichen oder in einem anderen Kurs liegt](assets/course_element_file_dialog_move_wizard_v1_de.png){ class="shadow lightbox" title="Assistent Diskussionsfaden verschieben · 2026.12.24" }

Im Schritt "Mail versenden" entscheiden Sie, ob die betroffenen Diskussionsteilnehmer:innen eine Mail über das Verschieben ihrer Beiträge erhalten.


!!! note "Hinweis"

    Weil es sich bei der Dateidiskussion um eine spezielle Form eines Forums handelt, können Beiträge und Diskussionsthemen auch in einen Kursbaustein vom Typ "Forum" verschoben werden. 


### Löschen

Sie löschen einen einzelnen Beitrag oder die gesamte Diskussion zu einer Datei:

* **Löschen eines einzelnen Beitrags**: Den eigenen Beitrag löschen Sie, solange niemand darauf geantwortet hat. Moderator:innen und Kursbesitzer:innen löschen jeden Beitrag. Die Antworten auf den Beitrag löscht OpenOlat dabei mit, das Diskussionsthema endet also an dieser Stelle.

* **Löschen der gesamten Diskussion zu einer Datei**:		
Öffnen Sie die Datei und wählen Sie im 3-Punkte-Menü oben rechts "Löschen". Das Menü sehen Moderator:innen, Kursbesitzer:innen und die Person, die die Datei hochgeladen hat. Zeigt der Kursbaustein die Dateien als Tabelle, löschen Moderator:innen und Kursbesitzer:innen auch über das 3-Punkte-Menü am Ende der Zeile.

![Das 3-Punkte-Menü oben rechts bei der Datei enthält "Löschen" für die gesamte Diskussion](assets/course_element_file_dialog_delete_menu_v1_de.png){ class="shadow lightbox" title="Menü einer Datei in der Kursansicht · 2026.12.24" }


## Diskussion beenden und archivieren

Sie beenden ein einzelnes Diskussionsthema von Hand oder schliessen mit einer Frist alle Diskussionsthemen des Kursbausteins ab. Die Beiträge sichern Sie als ZIP-Datei.

### Ein Diskussionsthema beenden {: #close_topic}

Moderator:innen und Kursbesitzer:innen beenden ein Diskussionsthema so:

1. Öffnen Sie im Kursbaustein die Datei und klicken Sie unter "Übersicht der Diskussionsthemen" auf das Diskussionsthema.
2. Öffnen Sie oberhalb der Beiträge das 3-Punkte-Menü neben dem Button "Diskussionsthema archivieren".
3. Wählen Sie "Diskussion beenden".

![Das 3-Punkte-Menü neben "Diskussionsthema archivieren" enthält "Diskussion beenden", "Diskussion verbergen" und "Thread priorisieren (sticky)"](assets/course_element_file_dialog_close_topic_v1_de.png){ class="shadow lightbox" title="Menü eines Diskussionsthemas in der Kursansicht · 2026.12.24" }

In der "Übersicht der Diskussionsthemen" trägt das beendete Diskussionsthema am Anfang der Zeile ein rotes Verbotszeichen mit dem Hinweis "Status: Geschlossen". Alle können die Beiträge weiterhin lesen. Antworten, Bearbeiten und Löschen sind gesperrt, auch für Moderator:innen. Mit "Diskussion öffnen" im selben Menü heben Sie die Sperre wieder auf. Zur selben Datei können Sie jederzeit weitere Diskussionsthemen eröffnen.

### Alle Diskussionsthemen mit einer Frist abschliessen {: #deadline}

Soll die Diskussion zu einem bestimmten Zeitpunkt enden, begrenzen Sie die Rechte im Kurseditor im Tab "Konfiguration". Zwei Rechte sind dafür wichtig:

* **Forumsbeiträge erstellen**: das Recht, auf Beiträge zu antworten. Es heisst so, weil OpenOlat die Diskussion zu jeder Datei als Forum führt.
* **Datei hochladen und Diskussionsthema erstellen**: das Recht, neue Dateien und neue Diskussionsthemen anzulegen.

Gehen Sie bei beiden Rechten gleich vor: Schalten Sie neben dem Recht den Schalter "Erweiterte Konfiguration anzeigen" ein. Anstelle der Häkchen erscheint eine Tabelle. Tragen Sie dort in der Spalte "Ende" Datum und Uhrzeit ein. Jede Rolle hat eine eigene Zeile, Teilnehmende und Betreuer:innen können also unterschiedliche Fristen haben.

Nach Ablauf der Frist gilt je nach Rolle:

* **Teilnehmende** lesen die Beiträge weiterhin. Eigene Beiträge bearbeiten und löschen sie, solange niemand darauf geantwortet hat.
* **Moderator:innen** antworten weiterhin und bearbeiten und löschen alle Beiträge. Betreuer:innen haben das Recht "Moderator" standardmässig. Soll die Frist auch für sie gelten, tragen Sie das Ende ebenso beim Recht "Moderator" ein.
* **Kursbesitzer:innen** behalten alle Rechte.

### Diskussionen als ZIP-Datei archivieren {: #archive}

Mit einer ZIP-Datei bewahren Sie die Beiträge ausserhalb des Kurses auf. Je nach Umfang gibt es drei Wege, alle liefern eine ZIP-Datei:

* **Ein Diskussionsthema**: Öffnen Sie das Diskussionsthema und klicken Sie oberhalb der Beiträge auf "Diskussionsthema archivieren".
* **Alle Diskussionsthemen einer Datei**: Öffnen Sie die Datei. Wählen Sie im 3-Punkte-Menü über der Tabelle der Diskussionsthemen "Als Word-Datei exportieren".
* **Alle Dateien des Kursbausteins**: Erstellen Sie als Kursbesitzer:in ein [Teilarchiv](Course_Archiving/index.de.md#partial_archive) des Kurses und wählen Sie im Schritt "Kursbausteine auswählen" die Dateidiskussion.

Die ersten beiden Wege stehen allen offen, die den Kursbaustein öffnen können, ausgenommen Gästen. Ihr Browser lädt dabei die Datei "Forum.zip" herunter. Sie enthält die Beiträge als Word-Datei "Forum.docx" und die Anhänge im Ordner "attachments"; angehängte Bilder stehen direkt in der Word-Datei.

Das Teilarchiv enthält für jede Datei der Dateidiskussion einen Ordner mit der Datei selbst und ihren Beiträgen in der Word-Datei "Dialogs.docx".

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kommunikation und Kollaboration >](Course_Elements/Communication_and_Collaboration/index.de.md)<br>
[Kursbaustein "Ordner" >](Course_Element_Folder.de.md)<br>
[Kursbaustein "Forum" >](Course_Element_Forum.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](Course_Archiving/index.de.md)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Ablageordner >](Storage_folder.de.md)

[Zum Seitenanfang ^](#file_dialog)
