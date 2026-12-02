# Learning resources {: #learning_resources}

In OpenOlat, you create courses, tests, wikis, forms and other content as [learning resources](General_Functions_Concept.md) in the [authoring area](../area_modules/Authoring/index.md). A learning resource is such a content object with metadata, owners and a life cycle. You embed most learning resources in a course via a [course element](Course_Elements/index.md), the glossary and the resource folder via the course settings. You create many types directly in the "Create" menu of the authoring area, and you upload [further learning resources](#further_learningresources) via "Import file".

If you are looking for the right learning resource for your project, the tables below show each type with its icon, its purpose in one sentence and, where there is one, the course element or setting that brings it into the course. The learning resource appears with the same icon in the "Type" column of the authoring area. If you point to the icon with the mouse, OpenOlat shows the name of the type.

![Expanded Create menu with the learning resource types that can be created directly, from Course to PowerPoint, each entry with its icon, next to it the button Import file](assets/learning_resources_v2_en.png){ class="shadow lightbox" title="Create menu in the authoring area · 2026.11.10" }

---

## Learning resources in the "Create" menu {: #create_menu}

You create these learning resources directly in the authoring area:<br>
`Authoring > Create`

You see the "Create" menu with the [role](../basic_concepts/Roles/index.md) author, learning resource manager or administrator. It shows the entry "Wiki" if the system administration has switched on the [Wiki module](../../manual_admin/administration/Modules/index.md#wiki), and the entry "Portfolio 2.0 template" if the module [ePortfolio 2.0](../../manual_admin/administration/eAssessment_ePortfolio.md) is switched on. Word, Excel and PowerPoint appear in the menu if the system administration has switched on a [document editor](../../manual_admin/administration/External_Tools_-_Administration/index.md#dokumenteneditoren), allowed editing there and not restricted the use of the editor to roles you do not have. If an entry is missing for you, contact your organisation.

The tables follow the order of the "Create" menu. The user interface separates the entries into groups with lines but shows no group titles; the bold titles below say what a group is for.

**Setting up courses**

| Learning resource | Purpose |
|---|---|
| <a id="course"></a>:o_icon_o_CourseModule_icon: [Course](General_Information/index.md) | Combines course elements in a structure, as an online-only course or to accompany face-to-face events. |
| :o_icon_o_CourseModuleTemplate_icon: [Course from template](Creating_Course.md#course_from_template) | Creates a new course as a copy of a template; the template remains unchanged. The template icon appears only in the "Create" menu: in the "Type" column, course and template have the same course icon, and you recognise a template by the value "Template" in the "Usage" column. |

**Testing knowledge**

| Learning resource | Purpose |
|---|---|
| <a id="test"></a>:o_icon_o_FileResource-IMSQTI21_icon: [Test](Test/index.md) | Tests knowledge in examinations or for practice, in the standard format IMS QTI 2.1; in the course for examinations with the course element "Test", for practice with "Self-test" or "Practice". |

**Surveying and sharing files**

| Learning resource | Purpose |
|---|---|
| <a id="form"></a>:o_icon_o_FileResource-FORM_icon: [Form](Form/index.md) | Collects answers for surveys, self-assessments or a rubric assessment; in the course with the course elements "Form" and "Survey". |
| <a id="resource_folder"></a>:o_icon_o_FileResource-SHAREDFOLDER_icon: [Resource folder](Resource_Folder.md) | Provides the same files in several courses; embedded under `Course > Administration > Settings > Tab "Options"`. |

**Publishing content and writing together**

| Learning resource | Purpose |
|---|---|
| <a id="blog"></a>:o_icon_o_FileResource-BLOG_icon: [Blog](Blog/index.md) | Publishes entries in chronological order, for example as an online journal; in the course with the course element "Blog", in which participants also write entries by default, or in the toolbar, the bar with the course tools at the top of the course. You embed an external blog as a learning resource via "Embed via URL" next to "Import file". |
| <a id="podcast"></a>:o_icon_o_FileResource-PODCAST_icon: [Podcast](Podcast/index.md) | Provides audio and video files as episodes; in the course with the course element "Podcast". You embed an external podcast as a learning resource via "Embed via URL" next to "Import file". |
| :o_icon_o_FileResource-IMSCP_icon: [CP learning content](#cp-content) | Learning content in the standard format IMS Content Packaging, also usable in other learning platforms; in the course with the course element "CP learning content". |
| <a id="wiki"></a>:o_icon_o_FileResource-WIKI_icon: [Wiki](Wiki.md) | Lets several people write and revise pages together, for example as a knowledge base; in the course with the course element "Wiki" or in the toolbar. |

**Accompanying learning**

| Learning resource | Purpose |
|---|---|
| :o_icon_o_BinderTemplate_icon: [Portfolio 2.0 template](#portfolio) | Contains the assignments of a binder that participants work on in the course; in the course with the course element "Portfolio task". |
| <a id="glossary"></a>:o_icon_o_FileResource-GLOSSARY_icon: [Glossary](Glossary/index.md) | Collects terms with definitions and shows them directly in the learning content; embedded in the course settings, tabs "Options" and "Toolbar". In the authoring area, the glossary has the icon of a graduation cap. |

**Office documents** (only with a document editor switched on)

| Learning resource | Purpose |
|---|---|
| :o_icon_o_FileResource-DOC_icon: :o_icon_o_FileResource-XLS_icon: :o_icon_o_FileResource-PPT_icon: [Word, Excel, PowerPoint](#files) | Creates an Office document directly in OpenOlat as a learning resource. |

[To the top of the page ^](#learning_resources)

---

### CP Learning Content {: #cp-content}

:o_icon_o_FileResource-IMSCP_icon:

A Content Packaging (abbr.: CP) is learning content in a standardized e-learning format. As with tests, the specification of this data format comes from [IMS resp. 1EdTech Consortium](http://www.imsglobal.org/ "IMS resp. 1EdTech Consortium"). OpenOlat supports IMS CP 1.1. You use CP learning content in OpenOlat courses and also in other LMS (learning management systems). You embed it in a course with the course element "CP learning content". How to create CP learning content is described in the chapter ["Create CP learning content"](../learningresources/CP_Editor.md).

In the authoring area, OpenOlat shows CP learning content with the icon of an archive. [SCORM learning content](#scorm) has the same icon. The name tells you which of the two types it is: if you point to the icon in the "Type" column with the mouse, OpenOlat shows "CP learning content" or "SCORM 1.2".

[To the top of the page ^](#learning_resources)

---

### Portfolio 2.0 Template [:octicons-tag-16:{ title="from Release 11.0 (OO-2304)" }](https://track.frentix.com/issue/OO-2304) {: #portfolio}

:o_icon_o_BinderTemplate_icon:

A Portfolio 2.0 template contains the assignments for a portfolio assessment. With it, lecturers design a structured binder. You embed the template in a course with the course element "Portfolio task". There, the participants collect their binder with "Collect portfolio task" and work on it. How to create a template is described on the page [Portfolio template: Creation](Portfolio_template_Creation.md).

[To the top of the page ^](#learning_resources)

---

## Further learning resources {: #further_learningresources}

If you look in vain for SCORM, a video or a PDF file in the "Create" menu, bring the file into OpenOlat via "Import file" in the authoring area:<br>
`Authoring > Import file`

You bring the following learning resources into OpenOlat this way, a video also via "Embed via URL" in the menu next to "Import file". You also import exported learning resources of the types from the "Create" menu. The steps are described in the section [Import learning resources](../area_modules/authoring_new_course.md#import-learning-resources).

| Learning resource | Purpose |
|---|---|
| :o_icon_o_FileResource-SCORMCP_icon: [SCORM 1.2](#scorm) | Learning content in the standard format SCORM 1.2, imported as a package; in the course with the course element "SCORM 1.2". |
| :o_icon_o_FileResource-VIDEO_icon: [Video](Learning_resource_Video.md) | Video in the MP4 format, via "Import file" or "Embed via URL"; in the course with the course elements "Video" and "Video task". |
| :o_icon_o_FileResource-SOUND_icon: [Audio](#audio) | Audio file as a learning resource. |
| :o_icon_o_FileResource-FILE_icon: [Other files](#files) | PDF, image, movie in formats such as AVI or MPEG, animation and other files as a learning resource. |

[To the top of the page ^](#learning_resources)

---

### SCORM 1.2 {: #scorm}

:o_icon_o_FileResource-SCORMCP_icon:

OpenOlat supports the standardized e-learning format SCORM in version 1.2. SCORM stands for "Sharable Content Object Reference Model" and is a reference model for exchangeable electronic learning content of the ["Advanced Distributed Learning Initiative" (ADL)](http://www.adlnet.gov/). You use SCORM learning content in OpenOlat courses and also in other LMS.

You bring SCORM learning content into OpenOlat as a package via "Import file" and embed it in a course with the course element "SCORM 1.2". In the authoring area, it has the same icon as [CP learning content](#cp-content).

[To the top of the page ^](#learning_resources)

---

### Audio {: #audio}

:o_icon_o_FileResource-SOUND_icon:

You bring audio files into OpenOlat as a learning resource via "Import file". In some places, you also record audio directly in OpenOlat, see [Audio recording](../learningresources/Audio_Recording.md).

[To the top of the page ^](#learning_resources)

---

### Learning resources of the type file and other files {: #files}

Via "Import file", you bring further file types into OpenOlat as a learning resource, for example PDF, PowerPoint, Excel and Word files as well as images, music and animations.

If the system administration has switched on a [document editor](../../manual_admin/administration/External_Tools_-_Administration/index.md#dokumenteneditoren), you also create Word, Excel or PowerPoint files directly in OpenOlat as a learning resource. The "Create" menu shows which file types you can create.


!!! info "Important"

    The "Create" menu offers at most the file types Word, Excel and PowerPoint. You create diagram files (draw.io), for example, in the [Media Center](../basic_concepts/Media_Center_Concept/index.md), in a course or in the ["Projects"](../area_modules/Project_Overview/index.md) area.


[To the top of the page ^](#learning_resources)

---

## Further information {: #further_information}

**Further reading**<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Detailed View of Learning Resources >](Detailed_View_of_Learning_Resources.md)<br>
[Access configuration >](Access_configuration.md)

[To the top of the page ^](#learning_resources)
