# Lernressourcen {: #learning_resources}

Kurse, Tests, Wikis, Formulare und weitere Inhalte legen Sie in OpenOlat als [Lernressourcen](General_Functions_Concept.de.md) im [Autorenbereich](../area_modules/Authoring/index.de.md) an. Eine Lernressource trägt Metadaten wie Titel und Beschreibung, hat Besitzer:innen und durchläuft einen Lebenszyklus vom Erstellen bis zum Löschen. Die meisten Lernressourcen binden Sie über einen [Kursbaustein](Course_Elements/index.de.md), ein Element der Kursstruktur, in einen Kurs ein, Glossar und Ressourcenordner über die Kurseinstellungen.

Welche Lernressource zu Ihrem Vorhaben passt, zeigt die [Tabelle](#create_menu) unten. Die meisten Typen stehen im Menü "Erstellen":

![Aufgeklapptes Menü Erstellen mit den direkt erstellbaren Lernressourcen-Typen von Kurs bis PowerPoint, jeder Eintrag mit seinem Symbol, daneben der Button Datei importieren](assets/learning_resources_v2_de.png){ class="shadow lightbox" title="Menü Erstellen im Autorenbereich · 2026.11.10" }

---

## Alle Lernressourcen im Überblick {: #create_menu}

Eine neue Lernressource legen Sie im Autorenbereich auf einem von drei Wegen an:

* **Erstellen**: Die Typen von Kurs bis PowerPoint wählen Sie im Menü "Erstellen". Die Tabelle nennt sie in der Reihenfolge des Menüs.<br>`Autorenbereich > Erstellen`
* <a id="further_learningresources"></a>**Datei importieren**: SCORM 1.2, Video, Audio und weitere Dateien, die letzten vier Zeilen der Tabelle, laden Sie als Datei hoch. Auf demselben Weg importieren Sie Lernressourcen, die aus OpenOlat exportiert wurden, siehe [Lernressourcen importieren](../area_modules/authoring_new_course.de.md#lernressourcen-importieren).<br>`Autorenbereich > Datei importieren`
* **Per URL einbinden**: Videos, Blogs und Podcasts, die im Internet liegen, binden Sie über ihre Adresse ein. Klicken Sie dafür auf den Pfeil neben "Datei importieren" und wählen Sie "Per URL einbinden".

| Lernressource | Wozu |
|---|---|
| <a id="course"></a>:o_icon_o_CourseModule_icon: [Kurs](General_Information/index.de.md) | Fasst Kursbausteine in einer Struktur zusammen, als reiner Online-Kurs oder als Begleitung von Präsenzveranstaltungen. |
| :o_icon_o_CourseModuleTemplate_icon: [Kurs aus Template](Creating_Course.de.md#course_from_template) | Legt einen neuen Kurs als Kopie eines vorbereiteten Kurses an, des Templates. |
| <a id="test"></a>:o_icon_o_FileResource-IMSQTI21_icon: [Test](Test/index.de.md) | Prüft Wissen in Prüfungen oder zum Üben; im Kurs mit den Kursbausteinen "Test", "Selbsttest" und "Übung". |
| <a id="form"></a>:o_icon_o_FileResource-FORM_icon: [Formular](Form/index.de.md) | Sammelt Antworten für Umfragen und Selbsteinschätzungen oder dient als Bewertungsraster (Rubrik); im Kurs mit den Kursbausteinen "Formular" und "Umfrage", als Rubrik mit "Bewertung" und "Aufgabe". |
| <a id="resource_folder"></a>:o_icon_o_FileResource-SHAREDFOLDER_icon: [Ressourcenordner](Resource_Folder.de.md) | Stellt dieselben Dateien in mehreren Kursen bereit; im Kurs unter `Kurs > Administration > Einstellungen > Optionen`. |
| <a id="blog"></a>:o_icon_o_FileResource-BLOG_icon: [Blog](Blog/index.de.md) | Veröffentlicht Einträge in zeitlicher Folge, etwa als Online-Journal; im Kurs mit dem Kursbaustein "Blog" oder in der Toolbar, der Werkzeugleiste oben im Kurs. |
| <a id="podcast"></a>:o_icon_o_FileResource-PODCAST_icon: [Podcast](Podcast/index.de.md) | Stellt Audio- und Videodateien als Episoden bereit; im Kurs mit dem Kursbaustein "Podcast". |
| :o_icon_o_FileResource-IMSCP_icon: [CP-Lerninhalt](#cp-content) | Zeigt Lerninhalt im Standardformat IMS Content Packaging, das auch andere Lernplattformen lesen; im Kurs mit dem Kursbaustein "CP-Lerninhalt". |
| <a id="wiki"></a>:o_icon_o_FileResource-WIKI_icon: [Wiki](Wiki.de.md) | Lässt mehrere Personen gemeinsam Seiten schreiben und überarbeiten, etwa als Wissensbasis; im Kurs mit dem Kursbaustein "Wiki" oder in der Toolbar. |
| :o_icon_o_BinderTemplate_icon: [Portfolio 2.0 Vorlage](#portfolio) | Gibt die Aufgaben einer Mappe vor, in der Teilnehmende ihre Arbeiten sammeln; im Kurs mit dem Kursbaustein "Portfolioaufgabe". |
| <a id="glossary"></a>:o_icon_o_FileResource-GLOSSARY_icon: [Glossar](Glossary/index.de.md) | Sammelt Begriffe mit Definitionen und zeigt sie direkt im Lerninhalt; im Kurs unter `Kurs > Administration > Einstellungen > Optionen` ausgewählt und im Tab "Toolbar" eingeschaltet. |
| :o_icon_o_FileResource-DOC_icon: [Word](#files) | Erstellt ein Word-Dokument direkt in OpenOlat, mit eingeschaltetem Dokumenteneditor; im Kurs mit dem Kursbaustein "Dokument". |
| :o_icon_o_FileResource-XLS_icon: [Excel](#files) | Erstellt eine Excel-Tabelle direkt in OpenOlat, mit eingeschaltetem Dokumenteneditor; im Kurs mit dem Kursbaustein "Dokument". |
| :o_icon_o_FileResource-PPT_icon: [PowerPoint](#files) | Erstellt eine PowerPoint-Präsentation direkt in OpenOlat, mit eingeschaltetem Dokumenteneditor; im Kurs mit dem Kursbaustein "Dokument". |
| :o_icon_o_FileResource-SCORMCP_icon: [SCORM 1.2](#scorm) | Bringt ein Lernpaket im Standardformat SCORM 1.2 über "Datei importieren" nach OpenOlat; im Kurs mit dem Kursbaustein "SCORM 1.2". |
| :o_icon_o_FileResource-VIDEO_icon: [Video](Learning_resource_Video.de.md) | Bringt ein Video im Format MP4 über "Datei importieren" nach OpenOlat; im Kurs mit den Kursbausteinen "Video" und "Videoaufgabe". |
| :o_icon_o_FileResource-SOUND_icon: [Audio](#audio) | Bringt eine Audiodatei wie MP3 oder WAV über "Datei importieren" nach OpenOlat; im Kurs mit dem Kursbaustein "Dokument". |
| :o_icon_o_FileResource-FILE_icon: [Weitere Dateien](#files) | Bringt PDF, Bilder, Filme und andere Dateien über "Datei importieren" nach OpenOlat; im Kurs PDF und Bilder mit dem Kursbaustein "Dokument". |

Die Spalte "Typ" im Autorenbereich zeigt jede Lernressource mit ihrem Symbol. Zeigen Sie mit der Maus auf das Symbol, nennt OpenOlat den Namen des Typs. So unterscheiden Sie CP-Lerninhalt und SCORM 1.2, die beide das Symbol eines Archivs tragen. Der Doktorhut steht für ein Glossar. Ein Template trägt in dieser Spalte das Symbol eines Kurses, Sie erkennen es am Wert "Template" in der Spalte "Verwendungszweck". Diese Spalte blenden Sie über das Zahnrad "Spalten auswählen" ein.

Die Buttons "Erstellen" und "Datei importieren" sehen Sie mit der [Rolle](../basic_concepts/Roles/index.de.md) Autor:in, Lernressourcenverwalter:in oder Administrator:in. Einige Einträge erscheinen im Menü "Erstellen" erst, wenn die System-Administration die Funktion dazu eingeschaltet hat:

* **Wiki**: das [Modul Wiki](../../manual_admin/administration/Modules_Wiki.de.md#wiki).
* **Portfolio 2.0 Vorlage**: das Modul [ePortfolio 2.0](../../manual_admin/administration/eAssessment_ePortfolio.de.md).
* **Word, Excel und PowerPoint**: einen [Dokumenteneditor](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#dokumenteneditoren) wie ONLYOFFICE oder Microsoft Office, der für Ihre Rolle freigegeben ist.

Fehlt Ihnen ein Eintrag, wenden Sie sich an Ihre Organisation.

[Zum Seitenanfang ^](#learning_resources)

---

## Einzelne Lernressourcen im Detail {: #single_learningresources}

Zu CP-Lerninhalt, Portfolio 2.0 Vorlage, SCORM 1.2, Audio und Dateien lesen Sie hier, was sie enthalten und wie Sie sie einsetzen; die übrigen Einträge der Tabelle führen auf eine eigene Seite.

### CP-Lerninhalt {: #cp-content}

:o_icon_o_FileResource-IMSCP_icon:

Ein CP-Lerninhalt besteht aus Seiten mit eigener Navigation und lässt sich in OpenOlat und in anderen Lernplattformen verwenden. CP steht für Content Packaging, ein standardisiertes E-Learning-Format des [IMS bzw. 1EdTech Consortium](https://de.wikipedia.org/wiki/IMS_Content_Packaging "IMS bzw. 1EdTech Consortium"). OpenOlat unterstützt IMS CP 1.1.

Wie Sie einen CP-Lerninhalt anlegen und seine Seiten bearbeiten, beschreibt die Seite [CP-Lerninhalt erstellen](CP_Editor.de.md). In einen Kurs binden Sie ihn mit dem [Kursbaustein "CP-Lerninhalt"](Course_Element_CP_Learning_Content.de.md) ein.

[Zum Seitenanfang ^](#learning_resources)

---

### Portfolio 2.0 Vorlage [:octicons-tag-16:{ title="ab Release 11.0 (OO-2304)" }](https://track.frentix.com/issue/OO-2304) {: #portfolio}

:o_icon_o_BinderTemplate_icon:

Sollen alle Teilnehmenden eine Mappe mit denselben Aufgaben bearbeiten, geben Sie die Aufgaben in einer Portfolio 2.0 Vorlage vor. Wie Sie eine Vorlage anlegen, beschreibt die Seite [Portfoliovorlage: Erstellung](Portfolio_template_Creation.de.md).

In einen Kurs binden Sie die Vorlage mit dem [Kursbaustein "Portfolioaufgabe"](Course_Element_Portfolio_Task.de.md) ein. Dort holen die Teilnehmenden ihre Mappe mit "Portfolioaufgabe abholen" ab und bearbeiten sie.

[Zum Seitenanfang ^](#learning_resources)

---

### SCORM 1.2 {: #scorm}

:o_icon_o_FileResource-SCORMCP_icon:

Ein SCORM-Paket, das Sie gekauft oder mit einem Autorenwerkzeug erstellt haben, setzen Sie in OpenOlat und in anderen Lernplattformen ein. SCORM steht für "Sharable Content Object Reference Model", ein standardisiertes E-Learning-Format der ["Advanced Distributed Learning Initiative" (ADL)](http://www.adlnet.gov/). OpenOlat unterstützt die Version 1.2.

Das Paket laden Sie über "Datei importieren" hoch. In einen Kurs binden Sie es mit dem [Kursbaustein "SCORM 1.2"](Course_Element_SCORM_Learning_Content.de.md) ein. Wie Sie ein Paket später durch eine neue Fassung ersetzen, beschreibt die Seite [SCORM 1.2: Administration](SCORM_Administration.de.md).

[Zum Seitenanfang ^](#learning_resources)

---

### Audio {: #audio}

:o_icon_o_FileResource-SOUND_icon:

Eine Audiodatei, etwa eine Aufnahme im Format MP3 oder WAV, laden Sie über "Datei importieren" hoch. In einen Kurs binden Sie sie mit dem [Kursbaustein "Dokument"](Course_Element_Document.de.md) ein, die Teilnehmenden hören sie direkt im Kurs.

Wo Sie Audio direkt in OpenOlat aufnehmen, zeigt die Seite [Audio aufnehmen](Audio_Recording.de.md).

[Zum Seitenanfang ^](#learning_resources)

---

### Office-Dokumente und weitere Dateien {: #files}

:o_icon_o_FileResource-DOC_icon: :o_icon_o_FileResource-XLS_icon: :o_icon_o_FileResource-PPT_icon: :o_icon_o_FileResource-FILE_icon:

Vorhandene Word-, Excel- und PowerPoint-Dateien laden Sie über "Datei importieren" hoch, ebenso PDF-Dateien, Bilder, Filme in Formaten wie AVI oder MPEG und andere Dateien. Neue Office-Dokumente erstellen Sie direkt in OpenOlat, wenn die System-Administration einen [Dokumenteneditor](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#dokumenteneditoren) eingeschaltet hat. Ein importiertes Video im Format MP4 wird zur Lernressource [Video](Learning_resource_Video.de.md).

In einen Kurs binden Sie Office-Dokumente, PDF-Dateien und Bilder mit dem [Kursbaustein "Dokument"](Course_Element_Document.de.md) ein. Filme und andere Dateien geben Sie den Teilnehmenden im [Kursbaustein "Ordner"](Course_Element_Folder.de.md) zum Herunterladen, dort laden Sie die Datei direkt hoch.

!!! note "Hinweis"

    Diagramm-Dateien (draw.io) erstellen Sie im [Media Center](../basic_concepts/Media_Center_Concept/index.de.md), in einem Kurs oder im Bereich ["Projekte"](../area_modules/Project_Overview/index.de.md).

[Zum Seitenanfang ^](#learning_resources)

---

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Detailansicht einer Lernressource >](Detailed_View_of_Learning_Resources.de.md)<br>
[Zugangskonfiguration / Freigabe >](Access_configuration.de.md)

[Zum Seitenanfang ^](#learning_resources)
