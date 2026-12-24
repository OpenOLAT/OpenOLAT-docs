# Projekte: Dateien {: #files}

Generell können Dateien für ein Projekt hochgeladen, erstellt oder aus anderen OpenOlat-Bereichen hinzugefügt werden. Dies erfolgt jeweils entweder über den "Schnellzugriff" oder im Bereich "Dateien". Dabei sind die Möglichkeiten im Bereich "Dateien" umfangreicher.

Im Abschnitt "Schnellzugriff" werden generell die sechs zuletzt verwendeten Dateien *und* Notizen angezeigt. Diese können einfach mit Klick auf das Dokument geöffnet bzw. heruntergeladen und gegebenenfalls weiterbearbeitet werden.

Im Abschnitt "Dateien" werden die sechs zuletzt hinzugefügten Dateien angezeigt und können ebenfalls direkt geöffnet bzw. heruntergeladen und gegebenenfalls weiterbearbeitet werden.


## Dateien hochladen {: #upload}

Am schnellsten laden Sie eine Datei direkt im [Cockpit](Project_Cockpit.de.md) des Projekts hoch: Öffnen Sie im Abschnitt "Schnellzugriff" das Pulldown neben dem Button "Notiz erstellen" und wählen Sie "Datei hochladen".

![Eintrag Datei hochladen im aufgeklappten Pulldown neben dem Button Notiz erstellen](assets/Projekte_a.jpg){ class="shadow lightbox" title="Schnellzugriff im Cockpit eines Projekts" }

Im [Bereich "Dateien"](#list) steht dafür der Button "Datei hochladen" bereit.

Im Dialog "Datei hochladen" passen Sie bei Bedarf den Dateinamen an und klicken auf "Hochladen". Jeder Dateiname kommt im Projekt nur einmal vor: Ist er schon vergeben, geben Sie im Feld "Dateiname" einen anderen ein. Meldet OpenOlat eine gelöschte Datei mit diesem Namen, können Sie den Namen auch wieder frei machen: [Dateiname einer gelöschten Datei wieder verwenden](#filename_in_use).

Viele Dateien öffnen Sie nach dem Hochladen direkt in OpenOlat. Was sich öffnet, hängt vom Format ab:

- docx, pptx und xlsx öffnen sich im Dokumenteneditor, den Ihre Organisation eingerichtet hat, zum Beispiel in OnlyOffice.
- PDF-Dateien öffnen sich im integrierten PDF-Viewer.
- Bilder öffnen sich im Browser.
- HTML-Dateien öffnen sich in einem neuen Browserfenster im HTML-Editor, wenn Sie Schreibrecht haben. Mit reinem Leserecht sehen Sie eine Vorschau über der aktuellen Seite (Lightbox). Diese Vorschau setzt eine [Inhaltsdomäne](../basic_concepts/Content_Domain.de.md) (separate Adresse für Inhalte) voraus. [Zu den Details im Ordnerkonzept >](../basic_concepts/Folder_Concept/Folder_Files.de.md#open_html) [:octicons-tag-16:{ title="ab Release 21.0 (OO-7554)" }](https://track.frentix.com/issue/OO-7554){:target="_blank"}
- Dateien, die eine spezielle Software benötigen, bietet OpenOlat zum Download an, zum Beispiel die Mac-Formate Pages und Keynote.


!!! info "Technische Info zu den Dateien"

    * Sie können Dateien jeder Grösse und jedes Formats hochladen.

    * Das Gesamtvolumen pro Projekt und für alle Projekte ist unbegrenzt.

    * Von jeder Datei gibt es im Projekt eine Fassung, die zuletzt gespeicherte. Brauchen Sie auch ältere Fassungen, speichern Sie diese unter eigenen Dateinamen.

[Zum Seitenanfang ^](#files)

---


## Dateien erstellen {: #create}

Ebenfalls im Schnellzugriff können auch rasch Dateien erstellt werden. Folgende Dokument-Formate stehen dabei zur Verfügung:

![Dialog Dokument erstellen mit dem Feld Dateiname und der Auswahl des Dokumenttyps, geöffnet über Dokument erstellen im Pulldown des Schnellzugriffs](assets/projekte_dateien_dokument_erstellen_v1_de.png){ class="shadow lightbox" title="Dialog Dokument erstellen" }

* .docx (Word, Lizenz erforderlich)
* .xlsx (Excel, Lizenz erforderlich)
* .pptx (PowerPoint, Lizenz erforderlich)
* .drawio (Diagramm)
* .dwb (Whiteboard)
* .txt (unformatierter Text)
* .html (HTML-Dokument)
* .css (Cascading Style Sheet)
* .xml (Extensible Markup Language)


!!! info "Erstellen von Office-Dokumenten"

    Ob Microsoft-Dateiformate erstellt werden können, hängt davon ab, ob Lizenzen verfügbar sind. Wenden Sie sich dafür an Ihre Systemadministrator:innen.

    Ohne Lizenzen werden die Optionen zum Erstellen der Formate docx, pptx und xlsx nicht angezeigt. (Eine Anzeige und Bearbeitung vorhandener Dokumente mit OnlyOffice ist jedoch in der Regel möglich.)

[Zum Seitenanfang ^](#files)

---


## Video- und Audio-Recording {: #audio_video}

Ein Video oder eine Audioaufnahme nehmen Sie direkt im Projekt auf, ohne vorher eine Datei vorzubereiten: Öffnen Sie im [Bereich "Dateien"](#list) das Pulldown neben dem Button "Datei hochladen" und wählen Sie "Video aufzeichnen" oder "Audio aufzeichnen". Erlauben Sie danach den Zugriff auf Ihre Webcam bzw. Ihr Mikrofon. Jeder der beiden Einträge erscheint nur, wenn die System-Administration diese Art der Aufnahme im [Modul Audio/Video-Aufnahme](../../manual_admin/administration/Modules_Audio_Video_Recording.de.md) eingeschaltet hat.

![Umrahmte Einträge Video aufzeichnen und Audio aufzeichnen im aufgeklappten Pulldown neben dem Button Datei hochladen](assets/Projekt_Audio_aunehmen.jpg){ class="shadow lightbox" title="Bereich Dateien eines Projekts" }

Neu aufgenommene Videos werden als mp4-Dateien gespeichert, Audios als m4a-Dateien. Die Dateien stehen dann im Bereich "Dateien" für alle Projektmitglieder zur Verfügung.

[Zum Seitenanfang ^](#files)

---


## Liste der Dateien anzeigen {: #list}

Alle Dateien eines Projektes finden Sie im Bereich "Dateien" des Projektes. Es gibt mehrere Wege, um hierhin zu gelangen:

a) Schnellzugriff-Button "Dateien"

b) Titel im Abschnitt "Dateien" anklicken

c) im Abschnitt "Alle Dateien anzeigen" klicken

![Drei markierte Wege zum Bereich Dateien im Cockpit: Schnellzugriff-Button Dateien, Titel des Abschnitts Dateien und Link Alle Dateien anzeigen](assets/Projekte_Dateien_abc.jpg){ class="shadow lightbox" title="Cockpit eines Projekts" }

Auf der Übersichtsseite aller Dateien wechseln Sie die Darstellung mit den beiden Buttons rechts oben: "Listenansicht" zeigt Karten, "Tabellenansicht" zeigt eine Tabelle.

![Markierte Umschalt-Buttons für Karten- und Tabellenansicht rechts oberhalb der Dateien im Bereich Dateien](assets/projekte_dateien_kartenansicht_v1_de.png){ class="shadow lightbox" title="Kartenansicht im Bereich Dateien" }

Unter den 3 Punkten am Ende jedes Listeneintrags finden Sie weitere Optionen.

![3-Punkte-Menü am Zeilenende einer Datei in der Tabellenansicht mit den Optionen zum Öffnen, Bearbeiten, Herunterladen und Löschen](assets/projekte_dateien_liste_v1_de.png){ class="shadow lightbox" title="Tabellenansicht im Bereich Dateien" }

Zum Ausklappen der Buttons zum Filtern klicken Sie auf den kleinen Pfeil in der Mitte oberhalb der Liste.


[Zum Seitenanfang ^](#files)

---


## Dateien hinzufügen {: #add}

Im Bereich "Dateien" können auch Dateien, die sich an anderen Stellen in OpenOlat befinden, hinzugefügt werden. Dabei hat man Zugriff auf alle Elemente des File-Hubs und des Media Centers.

![Button Dateien hinzufügen im Bereich Dateien eines Projekts, der den Dateiauswahl-Dialog mit File-Hub und Media Center öffnet](assets/Projekt_Dateien_hinzufuegen.jpg){ class="shadow lightbox" title="Button Dateien hinzufügen im Bereich Dateien" }

[Zum Seitenanfang ^](#files)

---


## Dateien gemeinsam bearbeiten {: #edit}

Die Integration von Dokumenten-Editoren ermöglicht kollaboratives Arbeiten.

* Die vorhandenen Dateien können alle Projektmitglieder bearbeiten, deren Rolle Objekte im Projekt bearbeiten darf. Welche Rollen das sind, zeigt die [Rollenübersicht der Mitgliederverwaltung](Project_Member_Management.de.md#roles).
* Auch ein **gleichzeitiges Bearbeiten** (z.B. einer Word-Datei während einer Online-Besprechung) ist möglich, wenn die entsprechenden Lizenzen für den Dokumenteneditor vorhanden sind.

Wenden Sie sich ggf. an Ihre Systemadministrator:innen.

[Zum Seitenanfang ^](#files)

---


## Dateien löschen {: #delete}

Brauchen Sie eine Datei nicht mehr, nehmen Sie sie aus der Dateiliste: Klicken Sie im [Bereich "Dateien"](#list) auf die 3 Punkte der Datei, wählen Sie "Löschen" und bestätigen Sie. Die Datei liegt danach unbefristet im Tab "Gelöschte", bis sie jemand wiederherstellt oder endgültig löscht.

![Eintrag Löschen im aufgeklappten 3-Punkte-Menü am Zeilenende einer Datei](assets/project_files_delete_v1_de.png){ class="shadow lightbox" title="3-Punkte-Menü einer Datei im Bereich Dateien" }

Welche Dateien Sie löschen können, hängt von Ihrer [Rolle im Projekt](Project_Member_Management.de.md#roles) ab: Besitzer:innen, Leiter:innen und das Projektbüro löschen jede Datei. Wer eine Datei selbst angelegt hat, kann diese Datei ebenfalls löschen.

Wollen Sie mehrere Dateien auf einmal löschen (Sammelaktion), wechseln Sie mit dem Button rechts oberhalb der Liste in die Tabellenansicht. Dort steht am Anfang jeder Zeile eine Checkbox.

![Umrahmte Spalte mit den Checkboxen am Zeilenanfang und umrahmter Button für die Tabellenansicht rechts oberhalb der Liste](assets/project_files_delete_several_v1_de.png){ class="shadow lightbox" title="Tabellenansicht im Bereich Dateien eines Projekts" }

Markieren Sie die gewünschten Dateien und klicken Sie auf den Button "Löschen", der dann oberhalb der Liste erscheint.

### Gelöschte Dateien wiederherstellen oder endgültig löschen [:octicons-tag-16:{ title="ab Release 18.2.2 (OO-7558)" }](https://track.frentix.com/issue/OO-7558){:target="_blank"} {: #restore}

Haben Sie eine Datei versehentlich gelöscht, holen Sie sie jederzeit aus dem Tab "Gelöschte" zurück. Sie finden ihn unter:<br>
`Projekte > Meine Projekte > "Projekttitel" > Dateien > Tab "Gelöschte"`

Klicken Sie bei der Datei auf die 3 Punkte und wählen Sie, was mit ihr geschieht:

- **Wiederherstellen**: Die Datei steht wieder in der Dateiliste. Dafür brauchen Sie im Projekt die Rolle Besitzer:in, Leiter:in oder Projektbüro.
- **Endgültig löschen**: OpenOlat entfernt die Datei nach Ihrer Bestätigung unwiderruflich aus dem Projekt. Das können dieselben Rollen und die Person, die die Datei angelegt hat.

Wollen Sie mehrere Dateien auf einmal endgültig löschen, markieren Sie diese in der Tabellenansicht und klicken Sie oberhalb der Liste auf "Endgültig löschen". Der Dialog listet alle markierten Dateien auf, für die Sie die Berechtigung haben. Diese löscht OpenOlat, sobald Sie bestätigen.

### Dateiname einer gelöschten Datei wieder verwenden {: #filename_in_use}

Sie laden eine Datei hoch, und OpenOlat meldet: "Es gibt bereits eine gelöschte Datei mit dem Namen …". [:octicons-tag-16:{ title="ab Release 21.1.6 / 21.2.2 (OO-10223)" }](https://track.frentix.com/issue/OO-10223){:target="_blank"} Der Name ist belegt, weil die gelöschte Datei weiterhin im Projekt liegt. Zu sehen ist sie nur noch im Tab "Gelöschte". Erst mit dem endgültigen Löschen wird der Dateiname frei.

Sie haben drei Möglichkeiten:

- **Anderen Dateinamen wählen**: Geben Sie der neuen Datei im Feld "Dateiname" einen anderen Namen. So laden Sie sie sofort hoch und entscheiden später über die gelöschte Datei.
- **Gelöschte Datei endgültig löschen**: Danach laden Sie die neue Datei mit dem gewünschten Dateinamen hoch.
- **Gelöschte Datei wiederherstellen**: Sie arbeiten mit der bisherigen Datei weiter.

Trägt die gelöschte Datei einen Titel, zeigt die Liste diesen anstelle des Dateinamens. Sie finden die Datei dann, indem Sie im Filter "Dateiname" den vollständigen Dateinamen eingeben.

Dieselbe Meldung erscheint, wenn Sie ein Dokument erstellen oder ein Video oder Audio aufzeichnen. Sie erscheint auch, wenn Sie den Dateinamen einer Datei ändern (3-Punkte-Menü, Eintrag "Metadaten").

Fehlt Ihnen die Berechtigung zum Wiederherstellen oder endgültigen Löschen, wenden Sie sich an die Besitzer:innen, die Leiter:innen oder das Projektbüro des Projekts.

[Zum Seitenanfang ^](#files)

---


## Weiterführende Informationen {: #further_information}

[Projekte - Cockpit >](Project_Cockpit.de.md)<br>
[Inhaltsdomäne >](../basic_concepts/Content_Domain.de.md)<br>
[Dateien in Ordner >](../basic_concepts/Folder_Concept/Folder_Files.de.md)<br>
[Projekte: Mitgliederverwaltung >](Project_Member_Management.de.md)<br>
[Projekte: Überblick >](Project_Overview/index.de.md)

[Zum Seitenanfang ^](#files)
