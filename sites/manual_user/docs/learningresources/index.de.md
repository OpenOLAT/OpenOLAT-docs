# Lernressourcen {: #learning_resources}

Kurse, Tests, Wikis, Formulare und weitere Inhalte legen Sie in OpenOlat als [Lernressourcen](General_Functions_Concept.de.md) im [Autorenbereich](../area_modules/Authoring/index.de.md) an. Eine Lernressource ist ein solches Inhaltsobjekt mit Metadaten, Besitzer:innen und einem Lebenszyklus. Die meisten Lernressourcen binden Sie über einen [Kursbaustein](Course_Elements/index.de.md) in einen Kurs ein, Glossar und Ressourcenordner über die Kurseinstellungen. Viele Typen erstellen Sie direkt im Menü "Erstellen" des Autorenbereichs, [weitere Lernressourcen](#further_learningresources) laden Sie über "Datei importieren" hoch.

Suchen Sie die passende Lernressource für Ihr Vorhaben, nennen Ihnen die Tabellen unten jeden Typ mit seinem Symbol, seinem Zweck in einem Satz und, wo es ihn gibt, dem Kursbaustein oder der Einstellung, die ihn in den Kurs bringt. Mit demselben Symbol erscheint die Lernressource im Autorenbereich in der Spalte "Typ". Zeigen Sie mit der Maus auf das Symbol, nennt OpenOlat den Namen des Typs.

![Aufgeklapptes Menü Erstellen mit den direkt erstellbaren Lernressourcen-Typen von Kurs bis PowerPoint, jeder Eintrag mit seinem Symbol, daneben der Button Datei importieren](assets/learning_resources_v2_de.png){ class="shadow lightbox" title="Menü Erstellen im Autorenbereich · 2026.11.10" }

---

## Lernressourcen im Menü "Erstellen" {: #create_menu}

Diese Lernressourcen legen Sie direkt im Autorenbereich an:<br>
`Autorenbereich > Erstellen`

Das Menü "Erstellen" sehen Sie mit der [Rolle](../basic_concepts/Roles/index.de.md) Autor:in, Lernressourcenverwalter:in oder Administrator:in. Den Eintrag "Wiki" zeigt es, wenn die System-Administration das [Modul Wiki](../../manual_admin/administration/Modules/index.de.md#wiki) eingeschaltet hat, den Eintrag "Portfolio 2.0 Vorlage", wenn das Modul [ePortfolio 2.0](../../manual_admin/administration/eAssessment_ePortfolio.de.md) eingeschaltet ist. Word, Excel und PowerPoint stehen im Menü, wenn die System-Administration einen [Dokumenteneditor](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#dokumenteneditoren) eingeschaltet, dort die Bearbeitung zugelassen und die Verwendung des Editors nicht auf Rollen eingeschränkt hat, die Sie nicht haben. Fehlt Ihnen ein Eintrag, wenden Sie sich an Ihre Organisation.

Die Tabellen folgen der Reihenfolge des Menüs "Erstellen". Die Oberfläche trennt die Einträge mit Linien in Gruppen, zeigt aber keine Gruppentitel; die fetten Titel unten sagen, wozu eine Gruppe dient.

**Kurse anlegen**

| Lernressource | Wozu |
|---|---|
| <a id="course"></a>:o_icon_o_CourseModule_icon: [Kurs](General_Information/index.de.md) | Fasst Kursbausteine in einer Struktur zusammen, als reiner Online-Kurs oder als Begleitung von Präsenzveranstaltungen. |
| :o_icon_o_CourseModuleTemplate_icon: [Kurs aus Template](Creating_Course.de.md#course_from_template) | Legt einen neuen Kurs als Kopie eines Templates an; das Template bleibt unverändert. Das Template-Symbol steht nur im Menü "Erstellen": In der Spalte "Typ" tragen Kurs und Template dasselbe Kurssymbol, ein Template erkennen Sie in der Spalte "Verwendungszweck" am Wert "Template". |

**Wissen prüfen**

| Lernressource | Wozu |
|---|---|
| <a id="test"></a>:o_icon_o_FileResource-IMSQTI21_icon: [Test](Test/index.de.md) | Prüft Wissen in Prüfungen oder zum Üben, im Standardformat IMS QTI 2.1; im Kurs für Prüfungen mit dem Kursbaustein "Test", zum Üben mit "Selbsttest" oder "Übung". |

**Befragen und Dateien teilen**

| Lernressource | Wozu |
|---|---|
| <a id="form"></a>:o_icon_o_FileResource-FORM_icon: [Formular](Form/index.de.md) | Sammelt Antworten für Umfragen, Selbsteinschätzungen oder eine Rubrik-Bewertung; im Kurs mit den Kursbausteinen "Formular" und "Umfrage". |
| <a id="resource_folder"></a>:o_icon_o_FileResource-SHAREDFOLDER_icon: [Ressourcenordner](Resource_Folder.de.md) | Stellt dieselben Dateien in mehreren Kursen bereit; eingebunden unter `Kurs > Administration > Einstellungen > Tab "Optionen"`. |

**Inhalte veröffentlichen und gemeinsam schreiben**

| Lernressource | Wozu |
|---|---|
| <a id="blog"></a>:o_icon_o_FileResource-BLOG_icon: [Blog](Blog/index.de.md) | Veröffentlicht Einträge in zeitlicher Folge, etwa als Online-Journal; im Kurs mit dem Kursbaustein "Blog", in dem standardmässig auch Teilnehmende Einträge schreiben, oder in der Toolbar, der Werkzeugleiste oben im Kurs. Einen externen Blog binden Sie über "Per URL einbinden" neben "Datei importieren" als Lernressource ein. |
| <a id="podcast"></a>:o_icon_o_FileResource-PODCAST_icon: [Podcast](Podcast/index.de.md) | Stellt Audio- und Videodateien als Episoden bereit; im Kurs mit dem Kursbaustein "Podcast". Einen externen Podcast binden Sie über "Per URL einbinden" neben "Datei importieren" als Lernressource ein. |
| :o_icon_o_FileResource-IMSCP_icon: [CP-Lerninhalt](#cp-content) | Lerninhalt im Standardformat IMS Content Packaging, auch in anderen Lernplattformen nutzbar; im Kurs mit dem Kursbaustein "CP-Lerninhalt". |
| <a id="wiki"></a>:o_icon_o_FileResource-WIKI_icon: [Wiki](Wiki.de.md) | Lässt mehrere Personen gemeinsam Seiten schreiben und überarbeiten, etwa als Wissensbasis; im Kurs mit dem Kursbaustein "Wiki" oder in der Toolbar. |

**Lernen begleiten**

| Lernressource | Wozu |
|---|---|
| :o_icon_o_BinderTemplate_icon: [Portfolio 2.0 Vorlage](#portfolio) | Enthält die Aufgaben einer Mappe, die Teilnehmende im Kurs bearbeiten; im Kurs mit dem Kursbaustein "Portfolioaufgabe". |
| <a id="glossary"></a>:o_icon_o_FileResource-GLOSSARY_icon: [Glossar](Glossary/index.de.md) | Sammelt Begriffe mit Definitionen und zeigt sie direkt im Lerninhalt; eingebunden in den Kurseinstellungen, Tabs "Optionen" und "Toolbar". Im Autorenbereich trägt das Glossar das Symbol eines Doktorhuts. |

**Office-Dokumente** (nur mit eingeschaltetem Dokumenteneditor)

| Lernressource | Wozu |
|---|---|
| :o_icon_o_FileResource-DOC_icon: :o_icon_o_FileResource-XLS_icon: :o_icon_o_FileResource-PPT_icon: [Word, Excel, PowerPoint](#files) | Erstellt ein Office-Dokument direkt in OpenOlat als Lernressource. |

[Zum Seitenanfang ^](#learning_resources)

---

### CP-Lerninhalt {: #cp-content}

:o_icon_o_FileResource-IMSCP_icon:

Ein Content-Packaging (kurz CP) ist ein Lerninhalt in einem standardisierten E-Learning-Format. Die Spezifikation dieses Datenformats stammt wie bei Tests vom [IMS bzw. 1EdTech Consortium](https://de.wikipedia.org/wiki/IMS_Content_Packaging "IMS bzw. 1EdTech Consortium"). OpenOlat unterstützt IMS CP 1.1. Einen CP-Lerninhalt verwenden Sie in OpenOlat-Kursen und ebenso in anderen LMS (Learning-Management-Systemen). In einen Kurs binden Sie ihn mit dem Kursbaustein "CP-Lerninhalt" ein. Wie Sie einen CP-Lerninhalt erstellen, beschreibt das Kapitel ["CP-Lerninhalt erstellen"](../learningresources/CP_Editor.de.md).

Im Autorenbereich zeigt OpenOlat CP-Lerninhalte mit dem Symbol eines Archivs. Dasselbe Symbol tragen [SCORM-Lerninhalte](#scorm). Welcher der beiden Typen es ist, zeigt der Name: Zeigen Sie in der Spalte "Typ" mit der Maus auf das Symbol, nennt OpenOlat "CP-Lerninhalt" oder "SCORM 1.2".

[Zum Seitenanfang ^](#learning_resources)

---

### Portfolio 2.0 Vorlage [:octicons-tag-16:{ title="ab Release 11.0 (OO-2304)" }](https://track.frentix.com/issue/OO-2304) {: #portfolio}

:o_icon_o_BinderTemplate_icon:

Eine Portfolio 2.0 Vorlage enthält die Aufgaben für ein Portfolio-Assessment. Mit ihr gestalten Lehrende eine strukturierte Mappe. In einen Kurs binden Sie die Vorlage mit dem Kursbaustein "Portfolioaufgabe" ein. Dort holen die Teilnehmenden ihre Mappe mit "Portfolioaufgabe abholen" ab und bearbeiten sie. Wie Sie eine Vorlage erstellen, beschreibt die Seite [Portfoliovorlage: Erstellung](Portfolio_template_Creation.de.md).

[Zum Seitenanfang ^](#learning_resources)

---

## Weitere Lernressourcen {: #further_learningresources}

Suchen Sie SCORM, ein Video oder eine PDF-Datei im Menü "Erstellen" vergeblich, bringen Sie die Datei über "Datei importieren" im Autorenbereich in OpenOlat:<br>
`Autorenbereich > Datei importieren`

Die folgenden Lernressourcen bringen Sie auf diesem Weg in OpenOlat, ein Video auch über "Per URL einbinden" im Menü neben "Datei importieren". Ebenso importieren Sie exportierte Lernressourcen der Typen aus dem Menü "Erstellen". Die Schritte beschreibt der Abschnitt [Lernressourcen importieren](../area_modules/authoring_new_course.de.md#lernressourcen-importieren).

| Lernressource | Wozu |
|---|---|
| :o_icon_o_FileResource-SCORMCP_icon: [SCORM 1.2](#scorm) | Lerninhalt im Standardformat SCORM 1.2, als Paket importiert; im Kurs mit dem Kursbaustein "SCORM 1.2". |
| :o_icon_o_FileResource-VIDEO_icon: [Video](Learning_resource_Video.de.md) | Video im Format MP4, über "Datei importieren" oder "Per URL einbinden"; im Kurs mit den Kursbausteinen "Video" und "Videoaufgabe". |
| :o_icon_o_FileResource-SOUND_icon: [Audio](#audio) | Audiodatei als Lernressource. |
| :o_icon_o_FileResource-FILE_icon: [Weitere Dateien](#files) | PDF, Bild, Film in Formaten wie AVI oder MPEG, Animation und andere Dateien als Lernressource. |

[Zum Seitenanfang ^](#learning_resources)

---

### SCORM 1.2 {: #scorm}

:o_icon_o_FileResource-SCORMCP_icon:

OpenOlat unterstützt das standardisierte E-Learning-Format SCORM in der Version 1.2. SCORM steht für "Sharable Content Object Reference Model" und ist ein Referenzmodell für austauschbare elektronische Lerninhalte der ["Advanced Distributed Learning Initiative" (ADL)](http://www.adlnet.gov/). SCORM-Lerninhalte verwenden Sie in OpenOlat-Kursen und ebenso in anderen LMS.

Einen SCORM-Lerninhalt bringen Sie als Paket über "Datei importieren" in OpenOlat und binden ihn mit dem Kursbaustein "SCORM 1.2" in einen Kurs ein. Im Autorenbereich trägt er dasselbe Symbol wie ein [CP-Lerninhalt](#cp-content).

[Zum Seitenanfang ^](#learning_resources)

---

### Audio {: #audio}

:o_icon_o_FileResource-SOUND_icon:

Audiodateien bringen Sie über "Datei importieren" als Lernressource in OpenOlat. An einigen Stellen nehmen Sie Audio auch direkt in OpenOlat auf, siehe [Audio aufnehmen](../learningresources/Audio_Recording.de.md).

[Zum Seitenanfang ^](#learning_resources)

---

### Lernressourcen vom Typ Datei und andere Dateien {: #files}

Über "Datei importieren" bringen Sie weitere Dateitypen als Lernressource in OpenOlat, etwa PDF-, PowerPoint-, Excel- und Word-Dateien sowie Bilder, Musik und Animationen.

Hat die System-Administration einen [Dokumenteneditor](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#dokumenteneditoren) eingeschaltet, erstellen Sie Word-, Excel- oder PowerPoint-Dateien auch direkt in OpenOlat als Lernressource. Welche Dateitypen Sie erstellen können, zeigt das Menü "Erstellen".


!!! info "Wichtig"

    Das Menü "Erstellen" bietet als Dateitypen höchstens Word, Excel und PowerPoint an. Diagramm-Dateien (draw.io) erstellen Sie zum Beispiel im [Media Center](../basic_concepts/Media_Center_Concept/index.de.md), in einem Kurs oder im Bereich ["Projekte"](../area_modules/Project_Overview/index.de.md).


[Zum Seitenanfang ^](#learning_resources)

---

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Detailansicht einer Lernressource >](Detailed_View_of_Learning_Resources.de.md)<br>
[Zugangskonfiguration / Freigabe >](Access_configuration.de.md)

[Zum Seitenanfang ^](#learning_resources)
