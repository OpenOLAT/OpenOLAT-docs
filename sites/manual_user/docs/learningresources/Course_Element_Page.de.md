# Kursbaustein "Seite" {: #course_element_page}

## Steckbrief

Name | Seite
---------|----------
Icon | :o_icon_o_page_icon:
Verfügbar seit | Release 18
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Darstellung verschiedener Inhalte in einem blockbasierten Layout
Bewertbar | nein
Spezialität / Hinweis | Den blockbasierten Content Editor gibt es neben dem Kursbaustein Seite auch in der Lernressource Formular und in den Einträgen einer Mappe im Portfolio 2.0.

## Beispiel

=== "Ansicht im Kurs"

    Mit dem Kursbaustein Seite stellen Sie Texte, Bilder, Tabellen, Videos und weitere Inhaltselemente auf einer Seite im Kurs zusammen. Layouts ordnen die Inhalte in Spalten und Zeilen an.

    ![Teilnehmende lesen die Beispielseite mit Titel, Text, Tabelle, Bild, Zitat und Code-Beispiel direkt im Kurs](assets/course_element_page_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Seite aus Sicht der Teilnehmenden · 2026.12.24" }




=== "Bearbeitungsmodus"

    Im Bearbeitungsmodus sehen Sie die Seite schon fast so, wie Teilnehmende sie sehen. Änderungen speichert OpenOlat automatisch.

    ![Dieselbe Beispielseite im Bearbeitungsmodus: Jedes Layout hat seine Werkzeugleiste, jeder Bereich den Link Inhalt hinzufügen, darunter Neues Layout einfügen und Importieren](assets/course_element_page_edit_mode_v2_de.png){ class="shadow lightbox" title="Kursbaustein Seite im Bearbeitungsmodus · 2026.11.10" }



## Seiteninhalt erstellen [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-6966)" }](https://track.frentix.com/issue/OO-6966){:target="_blank"}

Den Inhalt der Seite bauen Sie im Content Editor auf. Sie öffnen ihn im Kurseditor über den Tab "Seiteninhalt" des Kursbausteins:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Seite" > Tab "Seiteninhalt" > Seite editieren`

![Mit dem Button "Seite editieren" im Tab "Seiteninhalt" öffnen Sie den Content Editor, darunter steht die Berechtigung für Betreuer:innen](assets/course_element_page_tab_page_content_v2_de.png){ class="shadow lightbox" title="Kurseditor, Seite, Tab Seiteninhalt · 2026.12.24" }

Mit "Vorschau" im selben Tab prüfen Sie die Seite, bevor Sie den Kurs publizieren.

Im Content Editor gliedern Sie die Seite mit Layouts: Klicken Sie auf "Neues Layout einfügen" und wählen Sie eine der neun Layout-Vorlagen. Ein Layout teilt die Seite in Bereiche, zum Beispiel in drei Spalten. Weitere Layouts fügen Sie auf dieselbe Weise darunter ein.

![Neues Layout einfügen öffnet die Auswahl mit neun Layout-Vorlagen, daneben der Button Importieren](assets/course_element_page_tab_layout1_v2_de.png){ class="shadow lightbox" title="Content Editor des Kursbausteins Seite · 2026.11.10" }

Die Seite füllen Sie auf zwei Wegen: Sie fügen Inhaltselemente einzeln hinzu, oder Sie importieren bestehende Inhalte im Markdown- oder Word-Format in einem Schritt.

### Inhaltselemente einzeln hinzufügen {: #add_elements}

Jeder Bereich eines Layouts nimmt ein oder mehrere Inhaltselemente auf, zum Beispiel einen Titel, einen Text und ein Bild. Der Link "Inhalt hinzufügen" im Bereich öffnet den gleichnamigen Dialog. Er ordnet die Inhaltselemente in vier Gruppen: "Text", "Medien", "Wissen" sowie "Andere & Design" [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7830)" }](https://track.frentix.com/issue/OO-7830){:target="_blank"}.

![Dialog Inhalt hinzufügen mit den Inhaltselementen in den Gruppen Text, Medien, Wissen sowie Andere & Design und den Buttons Media Center und Importieren](assets/course_element_page_add_content_v1_de.png){ class="shadow lightbox" title="Dialog Inhalt hinzufügen im Kursbaustein Seite · 2026.11.10" }

Im Kursbaustein Seite stehen folgende Inhaltselemente zur Wahl, geordnet wie im Dialog.

Unter "Text":

* **Titel:** Überschrift in einer der vordefinierten Grössen von h1 (grösste) bis h6 (kleinste).
* **Text:** Fliesstext, den Sie mit einem kleinen HTML-Editor gestalten.
* **Tabelle:** Inhalte in Zeilen und Spalten. Die Anzahl Zeilen und Spalten legen Sie im Inspektor fest, dem Einstellungsbereich rechts neben der Seite, den das Zahnrad am markierten Inhaltselement öffnet.
* **Mathematische Formel:** Eine Formel, die Sie in einem [grafischen Formeleditor](../basic_concepts/Math_formula.de.md#insert_formula) zusammensetzen, ohne LaTeX beherrschen zu müssen.
* **Code-Beispiel:** Programmcode, den die Seite anzeigt, ohne ihn auszuführen. Im Inspektor wählen Sie unter "Sprache des Codes" eine von 28 Programmiersprachen oder "Automatisch" und "Klartext" [:octicons-tag-16:{ title="ab Release 18.2.0 (OO-7140)" }](https://track.frentix.com/issue/OO-7140){:target="_blank"}.<br>
  ![Code-Beispiel mit Zeilennummern, im Inspektor die Auswahl Sprache des Codes mit Python](assets/course_element_page_code_v2_de.png){ class="shadow lightbox" title="Content Editor des Kursbausteins Seite · 2026.11.10" }
* **Zitat:** Ein Zitat mit Quellenangabe. Im Media Center abgelegt, lässt es sich als eigenständiges Inhaltselement wiederverwenden.

Unter "Medien":

* **Bild:** Ein Bild aus dem Media Center oder ein neu hochgeladenes Bild.
* **Galerie:** Mehrere Bilder als Slideshow, in einem Raster oder mit kleinen Vorschaubildern [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7142)" }](https://track.frentix.com/issue/OO-7142){:target="_blank"}
* **Bildvergleich:** Zwei übereinander liegende Bilder, die ein Schieberegler ineinander überblendet [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7143)" }](https://track.frentix.com/issue/OO-7143){:target="_blank"}
* **Video:** Eine Videodatei aus dem Media Center, neu hochgeladen oder neu aufgenommen.
* **Audio:** Audio aus dem Media Center auswählen, neu aufnehmen oder als MP3- oder M4A-Datei hinzufügen [:octicons-tag-16:{ title="ab Release 18.1.1 (OO-7366)" }](https://track.frentix.com/issue/OO-7366){:target="_blank"}
* **Dokument:** Word-, PowerPoint- oder Excel-Dokumente laden Sie hoch. Hat die Administration einen Dokumenteneditor eingerichtet, erstellen Sie sie auch direkt mit "Dokument erstellen". PDF und andere Dateien laden Sie hoch oder übernehmen sie aus dem Media Center.
* **Diagramm:** Ein Diagramm, das Sie mit dem Zeichenwerkzeug draw.io neu erstellen oder aus Ihrem Media Center auswählen [:octicons-tag-16:{ title="ab Release 18.1.0 (OO-7092)" }](https://track.frentix.com/issue/OO-7092){:target="_blank"}

Unter "Wissen":

* **Quiz:** Bindet Quizfragen in die Seite ein, neu erstellt oder aus dem [Fragenpool](../area_modules/Question_Bank/index.de.md) importiert [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7145)" }](https://track.frentix.com/issue/OO-7145){:target="_blank"}. Hat die Administration die KI-Funktion "Essay-Bewertung" eingerichtet, erhalten Lernende bei Freitextfragen hier ein [KI-Feedback zu ihrer Antwort](../basic_concepts/Content_Editor/Editor_Quiz.de.md#ai_feedback) [:octicons-tag-16:{ title="ab Release 21.0 (OO-9497)" }](https://track.frentix.com/issue/OO-9497){:target="_blank"}

Unter "Andere & Design":

* **Separator:** Eine Linie, die Inhalte optisch voneinander trennt.
* **Inhaltsverzeichnis:** Listet die Titel der Seite als anklickbare Sprungmarken auf [:octicons-tag-16:{ title="ab Release 21.0 (OO-9411)" }](https://track.frentix.com/issue/OO-9411){:target="_blank"}
* **HTML-Textcode:** Text, den Sie mit dem grösseren HTML-Editor gestalten, mit mehr Optionen als im Inhaltselement "Text".

Unten im Dialog stehen zwei Buttons. "Media Center" übernimmt ein Element aus Ihrem Media Center auf die Seite; dort können Sie auch neue Elemente für das Media Center anlegen. "Importieren" übernimmt bestehende Inhalte an dieser Stelle, wie im nächsten Abschnitt beschrieben. Denselben Button gibt es auch am unteren Rand des Content Editors; dort landen die Inhalte am Seitenende.

### Bestehende Inhalte aus Markdown oder Word importieren [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9290)" }](https://track.frentix.com/issue/OO-9290){:target="_blank"} {: #markdown_import}

Liegen Inhalte schon im Markdown-Format oder als Word-Dokument (.docx) vor, importieren Sie sie direkt, statt die Seite Element für Element aufzubauen: als Datei-Upload oder als eingefügter Text, z.B. aus der Zwischenablage [:octicons-tag-16:{ title="Word-Import ab Release 21.0 (OO-9415)" }](https://track.frentix.com/issue/OO-9415){:target="_blank"}. OpenOlat wandelt die Inhalte automatisch in die passenden Inhaltselemente um (Titel, Text, Tabelle, Code-Beispiel, Bild usw.) und legt referenzierte Bilder im Media Center ab.

Damit lassen sich Inhalte aus externen Werkzeugen, einfachen Textdateien oder KI-Anwendungen ohne manuelles Nachformatieren als Seite im Kurs übernehmen.

[Details zum Import >](../basic_concepts/Content_Editor/Editor_Import.de.md#markdown)


## Seite editieren (Bearbeitungsmodus)

Eine bestehende Seite ändern Sie auch ohne Kurseditor, direkt im Kurs: Öffnen Sie den Kursbaustein und schalten Sie über der Seite den "Bearbeitungsmodus" ein. Den Schalter sehen Kursbesitzer:innen, dazu Betreuer:innen, wenn im Kurseditor im Tab "Seiteninhalt" unter "Berechtigungen" bei "Seite editieren" das Häkchen "Betreuer:innen" gesetzt ist. Mit "Erweiterte Konfiguration anzeigen" vergeben Sie dieses Recht auch an einzelne Rollen, Gruppen oder Benutzer:innen. Danach arbeiten Sie im selben Content Editor wie im Kurseditor. Bearbeiten lässt sich die Seite, solange der Kurs nicht den Status "Beendet" hat.

### Layout editieren

Passt die Anordnung der Bereiche nicht mehr, wechseln Sie die Layout-Vorlage, ohne die Inhalte neu anzulegen. Klicken Sie dazu in das Layout. OpenOlat zeigt einen Rahmen um das Layout und rechts oben seine Werkzeugleiste: Zahnrad ("Einstellungen bearbeiten"), "Duplizieren", 3 Punkte ("Mehr Aktionen") sowie die Pfeile "Nach unten verschieben" und "Nach oben verschieben".

Das Zahnrad öffnet den Inspektor "Layout", dort wählen Sie eine andere Layout-Vorlage. Solange der Inspektor offen ist, verdeckt er die Werkzeugleiste des Layouts. Mit dem X ("Inspektor schliessen") blenden Sie ihn wieder aus.

Vorhandene Inhaltselemente bleiben erhalten und lassen sich in die neuen Bereiche verschieben.

![Selektiertes Layout mit drei Bereichen, rechts der Inspektor Layout mit den Layout-Vorlagen, die gewählte ist markiert](assets/course_element_page_layout_edit_v2_de.png){ class="shadow lightbox" title="Inspektor eines Layouts im Kursbaustein Seite · 2026.11.10" }


### Inhaltselemente editieren

Um ein Inhaltselement zu ändern, zu kopieren oder zu verschieben, klicken Sie es an. Links oben am Element erscheint seine Werkzeugleiste mit vier Symbolen.

![Zahnrad, Duplizieren, 3 Punkte und Pfeilkreuz am selektierten Inhaltselement Titel, rechts der Inspektor des Titels](assets/course_element_page_contentelement_title_v2_de.png){ class="shadow lightbox" title="Werkzeugleiste eines Inhaltselements im Kursbaustein Seite · 2026.11.10" }

* **Zahnrad ("Einstellungen bearbeiten"):** blendet den [Inspektor](../basic_concepts/Content_Editor/Editor_Layout.de.md#inspector) mit den Einstellungen des Elements ein und aus.
* **Duplizieren:** kopiert das Element [:octicons-tag-16:{ title="ab Release 20.1.0 (OO-7709)" }](https://track.frentix.com/issue/OO-7709){:target="_blank"}.
* **3 Punkte ("Mehr Aktionen"):** öffnet ein Menü mit "Davor hinzufügen", "Danach hinzufügen", "Duplizieren" und "Löschen".
* **Pfeilkreuz ("Inhalt umziehen"):** verschiebt das Element per Drag & Drop an eine andere Stelle, auch in einen anderen Bereich oder ein anderes Layout.



## Ablage der Medien

Bilder, Videos, Dokumente und andere Medien, die Sie in eine Seite einfügen, legt OpenOlat im [Media Center](../personal_menu/Media_Center.de.md) ab, nicht wie beim [Kursbaustein "HTML-Seite"](../learningresources/Course_Element_HTML_Page.de.md) im [Ablageordner](../learningresources/Storage_folder.de.md) des Kurses. Im Media Center finden Sie alle eingefügten Medien wieder und regeln dort Verwaltung und Freigabe.

Medien laden Sie unter `Persönliches Menü > Media Center` hoch oder direkt im Content Editor, wenn Sie ein neues Inhaltselement anlegen.


## Unterschiede: Seite - HTML-Seite

Beide Kursbausteine bringen eigene Inhalte als Seite in den Kurs. Mit "Seite" stellen Sie Inhalte ohne HTML-Kenntnisse aus fertigen Elementen zusammen. "HTML-Seite" passt, wenn Sie eine bestehende HTML-Datei einbinden oder den Quelltext selbst gestalten wollen. Die Tabelle zeigt die Unterschiede im Einzelnen.

|                        | Seite                          | HTML-Seite                     |
| -----------------------| ------------------------------ | ------------------------------ |
| Erstellung des Inhalts | im Content Editor              | im HTML-Editor                 |
| Gestaltung             | Inhaltselemente in Layouts     | eine HTML-Datei                |
| Erstellungsaufwand     | geringer, da vorstrukturiert   | teilweise höher                 |
| Vorschau               | direkt im Editor und Button "Vorschau" im Tab "Seiteninhalt" | Button "Vorschau" im Tab "Seiteninhalt" |
| Medien                 | im Media Center               | im Ablageordner                |
| Bearbeitung durch Betreuer:innen möglich  | :material-check: | :material-check:      |
| Bearbeitungsrecht für Rollen, Gruppen oder einzelne Personen | :material-check: | :material-cancel:     |
| Integration pdf        | :material-check:               | :material-check:               |
| Integration Office-Dokumente | :material-check:         | :material-cancel:              |
| Integration draw.io Diagramme        | :material-check: | :material-cancel:     |



!!! tip "Tipp"

    Wollen Sie nur Office-Dokumente einbinden, brauchen Sie keine Seite: Der Kursbaustein ["Dokument"](Course_Element_Document.de.md) zeigt genau eine Datei direkt im Kurs, der Kursbaustein ["Ordner"](Course_Element_Folder.de.md) stellt mehrere Dateien zum Herunterladen bereit.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Mathematische Formel >](../basic_concepts/Math_formula.de.md)<br>
[Fragenpool: Übersicht >](../area_modules/Question_Bank/index.de.md)<br>
[Content Editor: Quiz und KI-Feedback >](../basic_concepts/Content_Editor/Editor_Quiz.de.md)<br>
[Content Editor: Importieren >](../basic_concepts/Content_Editor/Editor_Import.de.md)<br>
[Content Editor: Layout >](../basic_concepts/Content_Editor/Editor_Layout.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../personal_menu/Media_Center.de.md)<br>
[Kursbaustein "HTML-Seite" >](../learningresources/Course_Element_HTML_Page.de.md)<br>
[Ablageordner >](../learningresources/Storage_folder.de.md)<br>
[Kursbaustein "Dokument" >](Course_Element_Document.de.md)<br>
[Kursbaustein "Ordner" >](Course_Element_Folder.de.md)

**Weiterführend**<br>
[Content Editor >](../basic_concepts/Content_Editor/index.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "Portfolioaufgabe" >](../learningresources/Course_Element_Portfolio_Task.de.md)

[Zum Seitenanfang ^](#course_element_page)

