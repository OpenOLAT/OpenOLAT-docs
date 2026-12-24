# Kursbaustein "Dokument" {: #document}

## Steckbrief

Name | Dokument
---------|----------
Icon | :o_icon_o_filetype_file:
Verfügbar seit | Release 15.3
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Bereitstellung verschiedener Dokumente, auch zur gemeinsamen Bearbeitung
Bewertbar | nein
Spezialität / Hinweis | Für Office-Dokumente sind entsprechende Lizenzen zur Bearbeitung erforderlich


Mit dem Kursbaustein "Dokument" binden Sie eine Datei in den Kurs ein, etwa eine PDF-Datei, ein Bild oder ein Office-Dokument. Die Teilnehmenden sehen den Inhalt direkt im Kurs. Als Besitzer:in des Kurses richten Sie den Kursbaustein im Kurseditor ein: `Kurs > Administration > Kurseditor`.

![Teilnehmende lesen ein PDF direkt im Kurs und laden es bei Bedarf mit "Herunterladen" auf ihr Gerät](assets/course_element_document_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Dokument aus Sicht der Teilnehmenden · 2026.12.24" }

Der Kursbaustein "Dokument" zeigt genau eine Datei. Mehrere Dateien zum Herunterladen stellen Sie mit dem [Kursbaustein "Ordner"](Course_Element_Folder.de.md) bereit. Texte, Bilder und Videos, die Sie direkt in OpenOlat zusammenstellen, gehören in den [Kursbaustein "Seite"](Course_Element_Page.de.md).

### Für welche Dateitypen ist der Kursbaustein gedacht? [:octicons-tag-16:{ title="ab Release 15.3 (OO-4801)" }](https://track.frentix.com/issue/OO-4801){:target="_blank"}

Der Kursbaustein eignet sich für PDF-Dateien und für Bilder im Format JPG oder PNG. Office-Dokumente (Word, Excel, PowerPoint) und draw.io Diagramme [:octicons-tag-16:{ title="ab Release 18.1 (OO-7090)" }](https://track.frentix.com/issue/OO-7090){:target="_blank"} binden Sie ein, sobald die passenden Editoren aktiviert sind. Das übernehmen Systemadministrator:innen, siehe [Dokumenteneditoren](../../manual_admin/administration/External_Tools_Document_Editors.de.md) und [draw.io](../../manual_admin/administration/External_Tools_draw_io.de.md) im Administrationshandbuch.

OpenOlat zeigt PDF-Dateien in einem integrierten PDF-Viewer (pdf.js) an [:octicons-tag-16:{ title="ab Release 18.1 (OO-6996)" }](https://track.frentix.com/issue/OO-6996){:target="_blank"}. Grosse PDF-Dateien lädt er stufenweise, sofern die Datei das unterstützt. Teilnehmende markieren im PDF-Viewer Text, fügen Notizen ein und zeichnen, jede Person für sich. Die Datei im Kurs bleibt das Original. Wer das Dokument herunterladen darf, sichert eine Kopie mit den eigenen Anmerkungen über das Speichern-Symbol in der Werkzeugleiste des PDF-Viewers.

!!! info "Wichtig"

    Für Video-Dateien gibt es den [Kursbaustein "Video"](../learningresources/Course_Element_Video.de.md), für HTML-Dateien den [Kursbaustein "HTML-Seite"](../learningresources/Course_Element_HTML_Page.de.md). Laden Sie im Kursbaustein "Dokument" eine solche Datei hoch oder wählen Sie sie aus dem Ablageordner, bindet OpenOlat sie nicht ein und verweist mit einer Meldung auf den passenden Kursbaustein.

### Wie kommen die Dateien in den Kursbaustein?

Sie richten den Kursbaustein im Kurseditor im Tab "Dokument" ein. Eine Datei kommt auf drei Wegen in den Kursbaustein: Sie laden sie hoch, Sie verknüpfen eine bestehende Datei, oder Sie erstellen eine neue.

![Drei Wege, einen Inhalt hinzuzufügen: Datei hochladen, aus Ablageordner oder Lernressourcenverwaltung verknüpfen, oder neu erstellen](assets/course_element_document_add_v1_de.png){ class="shadow lightbox" title="Kurseditor, Dokument, Tab Dokument · 2026.12.24" }


### Datei hochladen {: #upload_file}

Sie laden eine Datei auf einem von zwei Wegen hoch:

* **Vom eigenen Computer**: Im Bereich "Von lokalem Computer übertragen" klicken Sie auf "Datei auswählen" oder ziehen die Datei per Drag & Drop in das Feld.
* **Als Lernressource**: Unter "Bestehendes Dokument auswählen" klicken Sie auf "Aus Lernressourcenverwaltung" und dann auf "Datei importieren". Die Datei wird damit zur Lernressource, und der Kursbaustein zeigt sie an.

### Datei verknüpfen {: #link_file}

Unter "Bestehendes Dokument auswählen" wählen Sie eine Datei, die schon vorhanden ist:

* **Aus Ablageordner**: eine Datei, die im Ablageordner des Kurses liegt.
* **Aus Lernressourcenverwaltung**: eine Datei, die als Lernressource hochgeladen ist, zum Beispiel ein PDF oder die Lernressource [Audio](Audio/index.de.md).

### Datei erstellen {: #create_file}

Für eine neue Datei klicken Sie auf "Dokument erstellen" und wählen im Dialog "Neues Dokument erstellen" das Format.

![Dateiformat Word, Excel oder PowerPoint wählbar, Pflichtfeld Dateiname, dazu Beschreibung, Lizenz und Lizenzgeber](assets/course_element_document_create_v1_de.png){ class="shadow lightbox" title="Dialog Neues Dokument erstellen · 2026.12.24" }

Alternativ erstellen Sie die Datei als Lernressource: Klicken Sie auf "Aus Lernressourcenverwaltung" und dann auf "Erstellen".

Haben Systemadministrator:innen draw.io in der System-Administration aktiviert, erstellen Sie im Kursbaustein auch draw.io Diagramme für die Teilnehmenden. Klicken Sie dafür auf "Dokument erstellen", dann auf "Mehr Formate anzeigen", und wählen Sie "Diagramm" oder "Whiteboard".

Mehrere Personen können ein draw.io Diagramm gleichzeitig öffnen und bearbeiten [:octicons-tag-16:{ title="ab Release 18.1 (OO-7091)" }](https://track.frentix.com/issue/OO-7091){:target="_blank"}. Die Änderungen erscheinen in Echtzeit bei allen. Damit eignet sich der Kursbaustein "Dokument" mit draw.io für Gruppenarbeiten.

!!! info "Wichtig"

    Arbeiten viele Personen gleichzeitig am Diagramm, kann die Synchronisation kurz aussetzen. Laden Sie das Dokument dann neu, um die Verbindung wiederherzustellen.

### Höhe der Vorschau konfigurieren [:octicons-tag-16:{ title="ab Release 15.4 (OO-5116)" }](https://track.frentix.com/issue/OO-5116){:target="_blank"}

Im Tab "Dokument" des Kurseditors legen Sie im Feld "Höhe Anzeigefläche" fest, wie hoch die Vorschau des Dokuments ist. Standardmässig ist "Automatisch" eingestellt: Das Dokument nutzt den verfügbaren Platz auf der Seite. Bei manchen Formaten, etwa PowerPoint, entstehen dabei schwarze Ränder. Mit einer festen Höhe passen Sie die Darstellung gezielt an.

### Dokument-Anzeige im Lightbox-Modus [:octicons-tag-16:{ title="ab Release 18.1 (OO-6957)" }](https://track.frentix.com/issue/OO-6957){:target="_blank"}

Öffnen Sie ein Dokument, ein Bild oder ein Video zur Ansicht, zeigt OpenOlat es im Lightbox-Modus an: als Fenster über der aktuellen Seite, ohne ein neues Browserfenster zu öffnen. Zum Bearbeiten öffnet sich das Dokument in einem separaten Fenster.

### Änderungen vornehmen

Ein eingebundenes Dokument können Sie später bearbeiten, seine Metadaten ändern oder es ganz austauschen. Im Tab "Dokument" öffnet der Button "Bearbeiten" dafür ein Menü. Welche Einträge es zeigt, hängt vom Dateityp und vom Speicherort ab:

* **Metadaten bearbeiten**: für Dateien im Ablageordner des Kurses. Der Dialog "Metadaten" zeigt im Feld "Geändert durch" auch, wer das Dokument zuletzt bearbeitet hat.
* **Dokument bearbeiten**: für Dateitypen, für die ein Dokumenteneditor verfügbar ist, etwa Word.
* **Anderes Dokument wählen**: für jedes Dokument.
* **In Lernressourcenverwaltung speichern**: für Dateien im Ablageordner, zum Beispiel PDF-Dateien. OpenOlat legt daraus eine Lernressource an, die Sie auch in anderen Kursen einsetzen. Der Kursbaustein zeigt danach die Lernressource.
* **Als Kopie in Kursablageordner speichern**: für Dokumente aus der Lernressourcenverwaltung. Der Kursbaustein zeigt danach die Kopie im Ablageordner.

![Bei einer PDF-Datei im Ablageordner ändern Sie über das Menü "Bearbeiten" die Metadaten, wählen ein anderes Dokument oder speichern die Datei als Lernressource](assets/course_element_document_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Dokument, Tab Dokument · 2026.12.24" }

### Dokument entfernen

Ein Dokument lässt sich im Kursbaustein nicht löschen, nur austauschen. Ein anderes Dokument wählen Sie im Kurseditor im Tab "Dokument": `Bearbeiten > Anderes Dokument wählen`. Soll im Kurs gar kein Dokument mehr erscheinen, löschen Sie den ganzen Kursbaustein in `Kurs > Administration > Kurseditor` und publizieren Sie den Kurs, siehe [Löschen, Verschieben und Kopieren von Kursbausteinen](Deleting_Moving_and_Copying_Course_Elements.de.md).

Beim Austauschen und beim Löschen des Kursbausteins bleibt die Datei selbst erhalten. Wollen Sie auch die Datei löschen, lesen Sie vorher im Tab "Dokument" unter dem Dokument die Angabe "Speicherort" ab:

* **Ablageordner**: Hier liegen hochgeladene, neu erstellte und aus dem Ablageordner gewählte Dateien. Sie löschen die Datei in `Kurs > Administration > Dateien > Ablageordner`, siehe [Ablageordner](Storage_folder.de.md).
* **Lernressourcenverwaltung**: Die Datei ist eine eigene Lernressource. Sie löschen sie wie jede Lernressource, siehe [Löschen (eines Kurses/einer Lernressource)](Course_Delete.de.md).

!!! info "Wichtig"

    Löschen Sie die Datei erst, wenn kein Kursbaustein sie mehr anzeigt. Sonst sehen die Teilnehmenden im Kursbaustein den Hinweis "Kein Dokument".


### Berechtigungen konfigurieren

Wer das Dokument herunterladen und bearbeiten darf, legen Sie im Tab "Dokument" im Abschnitt "Berechtigungen" fest. Der Abschnitt erscheint, sobald ein Dokument eingebunden ist. Sie setzen je Rolle ein Häkchen, zur Wahl stehen "Besitzer:innen", "Betreuer:innen", "Teilnehmer:innen" und "Gast":

* **Herunterladen**: Standardmässig dürfen es alle Rollen.
* **Bearbeiten**: Die Zeile erscheint, wenn für das Dokument ein Dokumenteneditor verfügbar ist, etwa bei Word. Standardmässig dürfen es die Besitzer:innen.

Soll nur eine bestimmte Gruppe das Dokument bearbeiten oder ein Recht nur für eine bestimmte Zeit gelten, schalten Sie bei diesem Recht "Erweiterte Konfiguration anzeigen" ein. Mit "Rollen hinzufügen", "Benutzer:innen hinzufügen" und "Gruppen hinzufügen" bestimmen Sie, wer das Recht erhält. "Gruppen hinzufügen" erscheint, sobald der Kurs eine Gruppe hat. In der Tabelle begrenzen Sie das Recht mit "Beginn" und "Ende" und entfernen mit "Löschen" jede Rolle, die es verlieren soll. Ein Bild der Tabelle zeigt die Seite [Blog im Kursbaustein konfigurieren](Blog_Configuration.de.md#moderator). Schalten Sie die erweiterte Konfiguration wieder aus, löscht OpenOlat nach einer Rückfrage die Personen, Gruppen und Zeitangaben.

!!! info "Wichtig"

    Ist das Herunterladen für eine Rolle nicht erlaubt, deaktiviert OpenOlat für diese Rolle auch das Drucken: Die Drucken-Schaltfläche und der Menüeintrag im PDF-Viewer erscheinen nicht [:octicons-tag-16:{ title="ab Release 20.3.4 (OO-9530)" }](https://track.frentix.com/issue/OO-9530){:target="_blank"}.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Kursbaustein "Ordner" >](Course_Element_Folder.de.md)<br>
[Kursbaustein "Seite" >](Course_Element_Page.de.md)<br>
[Externe Werkzeuge: Dokumenteneditoren >](../../manual_admin/administration/External_Tools_Document_Editors.de.md)<br>
[Externe Werkzeuge: draw.io >](../../manual_admin/administration/External_Tools_draw_io.de.md)<br>
[Kursbaustein "Video" >](../learningresources/Course_Element_Video.de.md)<br>
[Kursbaustein "HTML-Seite" >](../learningresources/Course_Element_HTML_Page.de.md)<br>
[Audio >](Audio/index.de.md)<br>
[Löschen, Verschieben und Kopieren von Kursbausteinen >](Deleting_Moving_and_Copying_Course_Elements.de.md)<br>
[Ablageordner >](Storage_folder.de.md)<br>
[Löschen (eines Kurses/einer Lernressource) >](Course_Delete.de.md)<br>
[Blog im Kursbaustein konfigurieren >](Blog_Configuration.de.md)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Office-Dokumente und weitere Dateien >](Learning_resource_Files.de.md)

[Zum Seitenanfang ^](#document)
