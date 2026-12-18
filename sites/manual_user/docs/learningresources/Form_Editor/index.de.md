# Der Formulareditor {: #editor}

## Aufruf des Editors {: #open_editor}

Im Formulareditor erstellen und bearbeiten Sie eine Formular-Lernressource. Den Formulareditor öffnen Sie als Besitzer:in der Formular-Lernressource, als Lernressourcenverwalter:in oder als Administrator:in. Die folgenden drei Wege führen in den Editor.

<h3> Möglichkeit 1: Neues Formular im Autorenbereich erstellen</h3>

Für eine neue Formular-Lernressource öffnen Sie im Autorenbereich das Menü "Erstellen" und wählen "Formular":

`Autorenbereich > Erstellen > Formular`

![Menü Erstellen aufgeklappt, markiert sind der Button Erstellen und der Eintrag Formular unter Kurs, Kurs aus Template und Test, darunter Ressourcenordner und die übrigen Lernressourcentypen](../assets/form_open_editor1_v2_de.png){ class="shadow lightbox" title="Menü Erstellen im Autorenbereich · 2026.10.21" }

Geben Sie einen Titel ein und klicken Sie auf "Erstellen". OpenOlat öffnet danach die Einstellungen der neuen Formular-Lernressource. In den Formulareditor wechseln Sie über `Formular > Administration > Formulareditor`.

<h3> Möglichkeit 2: Bestehendes Formular im Autorenbereich öffnen</h3>

Eine bestehende Formular-Lernressource finden Sie in der Liste des Autorenbereichs, zum Beispiel mit dem Filter "Typ" über der Liste und dem Eintrag "Formular".

![Filter Typ aufgeklappt, der Eintrag Formular angehakt und der Button Übernehmen markiert](../assets/form_open_editor2_v1_de.png){ class="shadow lightbox" title="Suche im Autorenbereich" }

Klicken Sie im Suchergebnis am Ende der Zeile auf die 3 Punkte und wählen Sie im Menü den Eintrag "Formulareditor".

`Autorenbereich > Formular-Lernressource suchen > Menü unter den 3 Punkten > Formulareditor`


<h3> Möglichkeit 3: Formular in einem Kursbaustein wählen oder erstellen</h3>

Im Kurs binden Sie eine Formular-Lernressource über den Kursbaustein "Formular" ein. Fügen Sie den Kursbaustein im Kurseditor ein. Solange noch kein Formular gewählt ist, bietet der Tab "Formular" drei Buttons: Mit "Auswählen" binden Sie eine bestehende Formular-Lernressource aus dem Autorenbereich ein, mit "Erstellen" legen Sie eine neue an, und mit "Import" laden Sie eine aus einer Datei. Wie der Dialog "Formular auswählen" die Formulare ordnet, steht unter [Lernressource auswählen](../General_Configuration_of_Course_Elements.de.md#select_learning_resource).

`Kurs > Administration > Kurseditor > Kursbausteine einfügen > Formular > Tab "Formular"`

![Kursbaustein Formular noch ohne Formular: Im Tab Formular führen Auswählen, Erstellen und Import zum Formular, links im Kursmenü der neue Kursbaustein](../assets/form_open_editor3_v3_de.png){ class="shadow lightbox" title="Tab Formular eines Kursbausteins im Kurseditor · 2026.12.17" }

Ist ein Formular eingebunden, öffnet der Button "Lernressource bearbeiten" im Tab "Formular" die Formular-Lernressource in der Ansicht zum Ausfüllen. Den Button sehen Besitzer:innen der Formular-Lernressource, Lernressourcenverwalter:innen und Administrator:innen. In der geöffneten Formular-Lernressource wählen Sie im Menü "Administration" den Eintrag "Formulareditor": `Formular > Administration > Formulareditor`. Beim [Kursbaustein "Umfrage"](../Course_Element_Survey.de.md) finden Sie den Button im Tab "Umfrage".

Den geöffneten Formulareditor erkennen Sie an der schraffierten Kopfzeile, der Werkzeugleiste mit "Administration" und "[Frageregeln](../Form_Question_Rules.de.md)" unter der Krümelnavigation. Die Schraffur zeigt, dass Sie das Formular bearbeiten. Dieselbe Kennzeichnung tragen der Kurseditor, der Testeditor und der Editor eines CP-Lerninhalts. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9789)" }](https://track.frentix.com/issue/OO-9789){:target="_blank"}

!!! tip "Tipp"

    Eine Formular-Lernressource lässt sich sehr unterschiedlich einsetzen. Berücksichtigen Sie die spätere Verwendung deshalb schon beim Titel, zum Beispiel mit einem passenden Kürzel am Anfang. So finden Sie das Formular später schneller und ordnen es leichter zu.

[Zum Seitenanfang ^](#editor)

---

## Erstellen einer Formular-Lernressource {: #create}

Ein neues Formular enthält bereits ein Layout mit einer Spalte. Dort fügen Sie direkt die ersten Inhaltselemente ein. Weitere Layouts fügen Sie über den Button "Neues Layout einfügen" hinzu. [:octicons-tag-16:{ title="ab Release 20.2 (OO-9019)" }](https://track.frentix.com/issue/OO-9019)

![Neues Formular im Formulareditor mit dem vorgegebenen einspaltigen Layout, markiert sind der Eintrag Formulareditor in der Krümelnavigation und der Button Neues Layout einfügen](../assets/form_edit_new_layout_v2_de.png){ class="shadow lightbox" title="Formulareditor · 2026.09.28" }

---

### Layout hinzufügen {: #insert_layout}

Ein Formular ist in Layouts gegliedert, welche die Seitenstruktur wiedergeben.

Ein Layout ist ein übergeordneter Block, der den Inhalt in Spalten und Zeilen gliedert. In jede Spalte und Zeile fügen Sie beliebig viele Inhaltselemente ein.

Ein weiteres Layout fügen Sie mit dem Button "Neues Layout einfügen" hinzu. Folgende Layoutvorlagen stehen zur Wahl:

![Neun Layoutvorlagen mit einer bis drei Spalten und Zeilen in verschiedenen Kombinationen](../assets/form_layoutblock_template_V1.jpg){ class="shadow lightbox" title="Layoutvorlagen im Formulareditor" }

[Zum Seitenanfang ^](#editor)

---

### Layout bearbeiten {: #edit_layout}

Die Einstellungen eines Layouts legen Sie im Inspektor fest, einem Fenster, das sich zum markierten Layout oder Inhaltselement öffnet. Wählen Sie dafür das Layout und klicken Sie auf das Zahnrad :material-cog: rechts oben am Markierungsrahmen.

Die Icons rechts daneben duplizieren, löschen oder verschieben das Layout.

![Zahnrad am Layout markiert, der Inspektor mit den Tabs Layout, Name und Stil bietet neun Layoutvorlagen zur Auswahl](../assets/form_layout_inspector_v2_de.png){ class="shadow lightbox" title="Inspektor eines Layouts im Formulareditor · 2026.10.21" }


!!! info "Kann ich ein bestehendes Layout noch ändern?"

    Ja. Wählen Sie im Inspektor eine Layoutvorlage mit weniger Spalten, verschiebt OpenOlat die Inhaltselemente der wegfallenden Spalten in die letzte verbleibende Spalte. Löschen Sie ein Layout mit Inhalt, fragt OpenOlat im Dialog "Layout löschen", ob Sie den Inhalt mitlöschen ("Alles löschen") oder in das Layout darüber verschieben ("Nur das Layout löschen und den Inhalt verschieben"). Beim ersten Layout wandert der Inhalt in das Layout darunter.

[Zum Seitenanfang ^](#editor)

---

### Inhaltselemente hinzufügen {: #insert_content_element}

Jeder Bereich eines Layouts hat einen eigenen Button "Inhalt hinzufügen". Das neue Inhaltselement erscheint in dem Bereich, in dem Sie den Button klicken. Ein Bereich nimmt beliebig viele Inhaltselemente auf.

![Layout mit drei Bereichen, die schon Titel, Text und Fragen enthalten, markiert ist in jedem Bereich der Button Inhalt hinzufügen](../assets/form_content_add_v2_de.png){ class="shadow lightbox" title="Layout mit drei Bereichen im Formulareditor · 2026.10.21" }


[Zum Seitenanfang ^](#editor)

---

### Verfügbare Inhaltselemente {: #content_elements}

Der Dialog "Inhalt hinzufügen" ordnet die Inhaltselemente in die Gruppen Text, Fragetypen, Organisatorisch, Medien sowie Andere & Design.

![Inhaltselemente in den Gruppen Text, Fragetypen, Organisatorisch, Medien sowie Andere & Design](../assets/form_content_types_v2_de.png){ class="shadow lightbox" title="Dialog Inhalt hinzufügen im Formulareditor · 2026.10.21" }

Was die einzelnen Inhaltselemente können und wie Sie sie einstellen, beschreibt die Seite [Formular-Elemente](../Form_Elements/index.de.md).

[Zum Seitenanfang ^](#editor)

---

### Inhaltselemente bearbeiten {: #edit_content_element}

Die Einstellungen eines Inhaltselements legen Sie wie beim Layout im Inspektor fest. Auf grösseren Bildschirmen öffnet er sich rechts neben dem ausgewählten Inhaltselement. Mit dem Zahnrad :material-cog: blenden Sie ihn ein und aus.

An seiner Titelzeile lässt sich der Inspektor verschieben. Wählen Sie ein anderes Inhaltselement, springt er an seine Ausgangsposition zurück.

![Inspektor eines Textelements rechts neben dem Block, im Tab Stil die Auswahl Spalten und der Schalter Hinweis-Box](../assets/form_content_inspector_v2_de.png){ class="shadow lightbox" title="Inspektor eines Textelements · 2026.10.21" }

Welche Optionen der Inspektor zeigt, hängt vom Inhaltselement ab.

**Beispiel Inspektor zum Titel, Tab "Stil"**

Hier können Sie für den Titel eine vordefinierte Schriftgrösse wählen.

![Auswahlliste Grösse mit dem Wert h3 für die Schriftgrösse des Titels](../assets/form_content_title_style_v2_de.png){ class="shadow lightbox" title="Inspektor eines Titels, Tab Stil · 2026.10.21" }

**Beispiel Inspektor zum Titel, Tab "Layout"**

Hier wählen Sie unter "Abstand", wie viel Raum das Inhaltselement zu seinen Nachbarn hält, vergleichbar einem leeren Rahmen um das Inhaltselement.

![Auswahlliste Abstand mit Standard, Kein Abstand, S bis XL und Benutzerdefiniert](../assets/form_content_title_layout_v2_de.png){ class="shadow lightbox" title="Inspektor eines Titels, Tab Layout · 2026.10.21" }


[Zum Seitenanfang ^](#editor)

---

### Inhaltselemente verschieben {: #move_content_element}

Wählen Sie ein Inhaltselement aus, erscheinen links oben einige Icons, darunter ein Doppelkreuz. Am Doppelkreuz ziehen Sie das Inhaltselement mit gedrückter Maustaste an eine andere Stelle im Layout, auch in einen anderen Bereich.

![Doppelkreuz in der Symbolleiste über dem ausgewählten Textelement markiert](../assets/form_content_move_v2_de.png){ class="shadow lightbox" title="Ausgewähltes Inhaltselement im Formulareditor · 2026.10.21" }

[Zum Seitenanfang ^](#editor)

---

## Formular konfigurieren {: #config}

Einstellungen für die Formular-Lernressource als Ganzes, etwa Titel, Beschreibung oder Freigabe, legen Sie in den Einstellungen der Lernressource fest. Dorthin führt das Menü "Administration" in der Werkzeugleiste des Formulareditors:<br>
`Formular > Administration > Einstellungen`

![Menü Administration im Formulareditor aufgeklappt, der Eintrag Einstellungen markiert, darunter der Eintrag Formulareditor](../assets/form_config_v2_de.png){ class="shadow lightbox" title="Menü Administration im Formulareditor · 2026.09.28" }

Im selben Menü öffnet der Eintrag "Formulareditor" jederzeit wieder den Editor: `Formular > Administration > Formulareditor`. Wie dieser Eintrag bei anderen Lernressourcen heisst, steht unter [Eintrag zum Editor](../Detailed_View_of_Learning_Resources.de.md#editor_entry). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9780)" }](https://track.frentix.com/issue/OO-9780){:target="_blank"}

Die Einstellungen sind wie bei anderen Lernressourcen in Tabs gegliedert, unter anderem:

* Tab "Metadaten", zum Beispiel Titel, Kennzeichen und Lizenz
* Tab "Info", zum Beispiel Titelbild, Beschreibung und Hauptsprache
* Tab "Freigabe", zum Beispiel der [Verwendungszweck](../Course_Settings_Share/index.de.md#section_usage) "Einbindung" oder "Eigenständig" und was andere Autor:innen mit dem Formular tun dürfen

!!! info "Wichtig"

    Für ein Formular in Ihren eigenen Kursen genügen die Einstellungen, mit denen OpenOlat es anlegt. Den Tab "Freigabe" richten Sie ein, wenn andere Autor:innen das Formular in ihren Kursen einbinden sollen oder wenn Sie es als eigenständige Lernressource mit eigener Mitgliederverwaltung verwenden.


[Zum Seitenanfang ^](#editor)

---

## Tipps zur Nutzung des Formulareditors {: #hints}

Drei Hinweise erleichtern den Aufbau eines Formulars:

* Im Inhaltselement "Rubrik" erfassen Sie Fragen und Antworten zusammen. Bei den übrigen Fragetypen schreiben Sie die Frage in ein Inhaltselement "Text" und ergänzen die Antworten mit dem passenden Fragetyp.
* Mit [Frageregeln](../Form_Question_Rules.de.md) bauen Sie Verzweigungen in ein Formular ein: Ein Layout erscheint nur, wenn eine bestimmte Antwort gewählt wurde.
* Geben Sie den Layouts, Einzelauswahlen und Mehrfachauswahlen, die Sie in Frageregeln verwenden, im Inspektor einen Namen. So erkennen Sie sie beim Erstellen der Regeln wieder.

[Zum Seitenanfang ^](#editor)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbausteine im Kurseditor >](../General_Configuration_of_Course_Elements.de.md)<br>
[Kursbaustein "Umfrage" >](../Course_Element_Survey.de.md)<br>
[Frageregeln in Formularen >](../Form_Question_Rules.de.md)<br>
[Formular-Elemente >](../Form_Elements/index.de.md)<br>
[Detailansicht einer Lernressource >](../Detailed_View_of_Learning_Resources.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../Course_Settings_Share/index.de.md)

**Weiterführend**<br>
[Wie erstelle ich eine Formular-Lernressource? >](../../../manual_how-to/create_a_form/create_a_form.de.md)<br>
[Das Formular-Element Rubrik >](../Form_Element_Rubric.de.md)<br>
[Drei Schritte zu Ihrem Formular >](../../forms/Three_Steps_to_your_Form.de.md)

[Zum Seitenanfang ^](#editor)