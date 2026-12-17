# Ressourcenordner {: #resource_folder}

Mit einem Ressourcenordner legen Sie Dateien an einer Stelle ab und nutzen sie in mehreren Kursen, zusätzlich zu den Dateien des einzelnen Kurses. Ressourcenordner sind in OpenOlat Lernressourcen, die Sie im Autorenbereich erstellen und eigenständig oder verknüpft mit Kursen verwenden.

## Steckbrief

Name | Ressourcenordner
---------|----------
Icon | :o_icon_o_FileResource-SHAREDFOLDER_icon:
Verfügbar seit | Release 7.1 oder früher
Zweck | Dateien zentral ablegen und in mehreren Kursen nutzen
Im Kurs | `Kurs > Administration > Einstellungen > Optionen`, ein Ressourcenordner je Kurs

## Ressourcenordner im Kurs verwenden

Ein Ressourcenordner kommt über die Kurseinstellungen in den Kurs. Seine Dateien, zum Beispiel Inhalte, Informationen und Grafiken, zeigen Sie danach in Kursbausteinen wie "Ordner" oder "HTML-Seite".

Als Kursbesitzer:in verbinden Sie den Ressourcenordner in den Kurseinstellungen mit dem Kurs: Klicken Sie unter `Kurs > Administration > Einstellungen > Optionen` auf "Ressourcenordner auswählen". Es öffnet sich der Dialog "Ressourcenordner auswählen". Er zeigt zuerst die Ansicht "Meine Ressourcenordner" mit allen Ressourcenordnern, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Ressourcenordners und dann auf "Auswählen". Welche Ressourcenordner die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource). Danach steht der Titel des Ressourcenordners unter "Gewählter Ressourcenordner", und mit "Speichern" übernehmen Sie die Wahl. Pro Kurs verknüpfen Sie einen Ressourcenordner.

Mit dem Häkchen "Schreibgeschützt" legen Sie fest, ob die Dateien des Ressourcenordners im Kurs nur gelesen oder auch geändert werden können. Sobald Sie einen Ressourcenordner wählen, ist das Häkchen gesetzt. Das Häkchen entfernen Personen, die den Ressourcenordner verwalten: seine Besitzer:innen, Lernressourcenverwalter:innen und Administrator:innen.

![Kurseinstellungen, Tab "Optionen": Der gewählte Ressourcenordner steht unter "Gewählter Ressourcenordner", mit "Schreibgeschützt" legen Sie fest, ob die Dateien im Kurs nur lesbar sind](assets/resource_folder_select_v3_de.png){ class="shadow lightbox" title="Tab Optionen in den Kurseinstellungen · 2026.12.17" }

- **Schreibgeschützt**: Im Kurs lesen Sie die Dateien des Ressourcenordners nur. So bleiben die Dateien für alle verknüpften Kurse gleich.
- **Ohne Schreibschutz**: Kursbesitzer:innen ändern und löschen Dateien oder fügen neue hinzu, unter `Kurs > Administration > Dateien` im Ordner "_sharedfolder". Diese Anpassungen gelten direkt im Ressourcenordner und damit in allen verknüpften Kursen, auch wenn die betreffenden Personen keine Besitzer:innen des Ressourcenordners sind.

Überlegen Sie daher sorgfältig, ob Sie den Schreibschutz aufheben.

### Dateien des Ressourcenordners im Kurs {: #files_in_course}

Ist ein Ressourcenordner mit dem Kurs verbunden, erscheint er unter `Kurs > Administration > Dateien` als Ordner "_sharedfolder" mit allen Dateien des Ressourcenordners.

![Ordner "_sharedfolder" unter den Ablageorten, neben dem Ablageordner und den übrigen Ordnern des Kurses](assets/sharedfolder_20.png){ class="shadow lightbox" title="Seite Dateien eines Kurses" }

![Dateiliste im Ordner "_sharedfolder" mit den Dateien des Ressourcenordners](assets/sharedfolder_20_b.png){ class="shadow lightbox" title="Ordner _sharedfolder auf der Seite Dateien eines Kurses" }

### Zugriff auf die Dateien

Ist der Ressourcenordner mit dem Kurs verbunden, nutzen Sie seine Dateien in den Kursbausteinen wie die Dateien des Ablageordners. Mit dem Kursbaustein [Ordner](Course_Element_Folder.de.md) zeigen Sie Teilnehmenden einen Ordner aus dem Ressourcenordner direkt im Kurs.

So nutzen Sie zentrale Dateien zum Beispiel für ein einheitliches Kurslayout, stellen Dokumente über den Kursbaustein "Dokument" bereit oder binden Bilder in den Kursbaustein "HTML-Seite" ein. Überall, wo Sie im Kurs Dateien aus dem Ablageordner wählen, steht daneben auch der Ordner "_sharedfolder" mit den Dateien des verknüpften Ressourcenordners bereit.

Im Kursbaustein [Seite](Course_Element_Page.de.md) kommen Bilder aus dem [Media Center](../personal_menu/Media_Center.de.md): Mit `Inhalt hinzufügen > Bild` wählen Sie ein Bild aus Ihrem Media Center oder laden mit "Bild hinzufügen" ein neues hoch. Ein Bild aus dem Ressourcenordner nutzen Sie dort, indem Sie die Datei hochladen. OpenOlat legt sie dabei im Media Center ab, und sie steht Ihnen danach auch für weitere Seiten bereit.

## Kursunabhängige Nutzung

Um den Ressourcenordner eigenständig zu verwenden, wählen Sie unter `Ressourcenordner > Administration > Einstellungen > Freigabe` den Verwendungszweck "Eigenständig" und richten ein Angebot ein, zum Beispiel ein Angebot für Gäste oder eine Buchung mit Zugangscode. Zusätzlich setzen Sie den Ressourcenordner auf den Status "Veröffentlicht". Bei einer Verbindung mit einem Kurs ist das nicht nötig.

Mehr dazu auf der Seite [Zugangskonfiguration / Freigabe](../learningresources/Access_configuration.de.md).

!!! note "Hinweis"

    Eine weitere Möglichkeit der unabhängigen Nutzung bietet [WebDAV](../basic_concepts/Using_WebDAV.de.md). In der WebDAV-Ansicht erscheinen neben Kursen und Gruppen im Ordner "sharedfolders" auch die Ressourcenordner: zum Bearbeiten jene, bei denen Sie Besitzer:in oder Betreuer:in sind, schreibgeschützt jene, bei denen Sie Teilnehmer:in sind.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Kursbaustein "Ordner" >](Course_Element_Folder.de.md)<br>
[Kursbaustein "Seite" >](Course_Element_Page.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../personal_menu/Media_Center.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)<br>
[Einsatz von WebDAV >](../basic_concepts/Using_WebDAV.de.md)

**Weiterführend**<br>
[Kurseinstellungen - Tab Optionen >](Course_Settings_Options.de.md)<br>
[Wie kann ich dieselben Dateien in mehreren Kursen einsetzen? >](../../manual_how-to/multiple_use/multiple_use.de.md)<br>
[Ablageordner >](Storage_folder.de.md)

[Zum Seitenanfang ^](#resource_folder)
