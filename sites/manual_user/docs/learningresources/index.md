# Learning resources {: #learning_resources}

In OpenOlat, you create courses, tests, wikis, forms and other content as [learning resources](General_Functions_Concept.md) in the [authoring area](../area_modules/Authoring/index.md). A learning resource has metadata such as title and description, has owners and goes through a life cycle from creation to deletion. You embed most learning resources in a course via a [course element](Course_Elements/index.md), an element of the course structure, the glossary and the resource folder via the course settings.

The [table](#create_menu) below shows which learning resource suits your project. Most types are in the "Create" menu:

![Expanded Create menu with the learning resource types that can be created directly, from Course to PowerPoint, each entry with its icon, next to it the button Import file](assets/learning_resources_v2_en.png){ class="shadow lightbox" title="Create menu in the authoring area · 2026.11.10" }

---

## All learning resources at a glance {: #create_menu}

You add a new learning resource in the authoring area in one of three ways:

* **Create**: You select the types from Course to PowerPoint in the "Create" menu. The table lists them in the order of the menu.<br>`Authoring > Create`
* <a id="further_learningresources"></a>**Import file**: You upload SCORM 1.2, video, audio and other files, the last four rows of the table, as a file. In the same way, you import learning resources that were exported from OpenOlat, see [Import learning resources](../area_modules/authoring_new_course.md#import-learning-resources).<br>`Authoring > Import file`
* **Embed via URL**: You embed videos, blogs and podcasts that are on the internet via their address. To do this, click the arrow next to "Import file" and select "Embed via URL".

| Learning resource | Purpose |
|---|---|
| <a id="course"></a>:o_icon_o_CourseModule_icon: [Course](General_Information/index.md) | Combines course elements in a structure, as an online-only course or to accompany face-to-face events. |
| :o_icon_o_CourseModuleTemplate_icon: [Course from template](Creating_Course.md#course_from_template) | Creates a new course as a copy of a prepared course, the template. |
| <a id="test"></a>:o_icon_o_FileResource-IMSQTI21_icon: [Test](Test/index.md) | Tests knowledge in examinations or for practice; in the course with the course elements "Test", "Self-test" and "Practice". |
| <a id="form"></a>:o_icon_o_FileResource-FORM_icon: [Form](Form/index.md) | Collects answers for surveys and self-assessments or serves as an assessment grid (rubric); in the course with the course elements "Form" and "Survey", as a rubric with "Assessment" and "Task". |
| <a id="resource_folder"></a>:o_icon_o_FileResource-SHAREDFOLDER_icon: [Resource folder](Resource_Folder.md) | Provides the same files in several courses; in the course under `Course > Administration > Settings > Options`. |
| <a id="blog"></a>:o_icon_o_FileResource-BLOG_icon: [Blog](Blog/index.md) | Publishes entries in chronological order, for example as an online journal; in the course with the course element "Blog" or in the toolbar, the bar with the course tools at the top of the course. |
| <a id="podcast"></a>:o_icon_o_FileResource-PODCAST_icon: [Podcast](Podcast/index.md) | Provides audio and video files as episodes; in the course with the course element "Podcast". |
| :o_icon_o_FileResource-IMSCP_icon: [CP learning content](#cp-content) | Shows learning content in the standard format IMS Content Packaging, which other learning platforms also read; in the course with the course element "CP learning content". |
| <a id="wiki"></a>:o_icon_o_FileResource-WIKI_icon: [Wiki](Wiki.md) | Lets several people write and revise pages together, for example as a knowledge base; in the course with the course element "Wiki" or in the toolbar. |
| :o_icon_o_BinderTemplate_icon: [Portfolio 2.0 template](#portfolio) | Specifies the assignments of a binder in which participants collect their work; in the course with the course element "Portfolio task". |
| <a id="glossary"></a>:o_icon_o_FileResource-GLOSSARY_icon: [Glossary](Glossary/index.md) | Collects terms with definitions and shows them directly in the learning content; selected in the course under `Course > Administration > Settings > Options` and switched on in the "Toolbar" tab. |
| :o_icon_o_FileResource-DOC_icon: [Word](#files) | Creates a Word document directly in OpenOlat, with a document editor switched on; in the course with the course element "Document". |
| :o_icon_o_FileResource-XLS_icon: [Excel](#files) | Creates an Excel spreadsheet directly in OpenOlat, with a document editor switched on; in the course with the course element "Document". |
| :o_icon_o_FileResource-PPT_icon: [PowerPoint](#files) | Creates a PowerPoint presentation directly in OpenOlat, with a document editor switched on; in the course with the course element "Document". |
| :o_icon_o_FileResource-SCORMCP_icon: [SCORM 1.2](#scorm) | Brings a learning package in the standard format SCORM 1.2 into OpenOlat via "Import file"; in the course with the course element "SCORM 1.2". |
| :o_icon_o_FileResource-VIDEO_icon: [Video](Learning_resource_Video.md) | Brings a video in the MP4 format into OpenOlat via "Import file"; in the course with the course elements "Video" and "Video task". |
| :o_icon_o_FileResource-SOUND_icon: [Audio](#audio) | Brings an audio file such as MP3 or WAV into OpenOlat via "Import file"; in the course with the course element "Document". |
| :o_icon_o_FileResource-FILE_icon: [Other files](#files) | Brings PDFs, images, movies and other files into OpenOlat via "Import file"; in the course PDFs and images with the course element "Document". |

The "Type" column in the authoring area shows each learning resource with its icon. If you point to the icon with the mouse, OpenOlat shows the name of the type. This is how you distinguish CP learning content and SCORM 1.2, which both have the icon of an archive. The graduation cap stands for a glossary. In this column, a template has the icon of a course, and you recognise it by the value "Template" in the "Usage" column. You show this column via the cogwheel "Displayed columns".

You see the buttons "Create" and "Import file" with the [role](../basic_concepts/Roles/index.md) author, learning resource manager or administrator. Some entries only appear in the "Create" menu once the system administration has switched on the function for them:

* **Wiki**: the [Wiki module](../../manual_admin/administration/Modules_Wiki.md#wiki).
* **Portfolio 2.0 template**: the module [ePortfolio 2.0](../../manual_admin/administration/eAssessment_ePortfolio.md).
* **Word, Excel and PowerPoint**: a [document editor](../../manual_admin/administration/External_Tools_-_Administration/index.md#dokumenteneditoren) such as ONLYOFFICE or Microsoft Office that is enabled for your role.

If an entry is missing for you, contact your organisation.

[To the top of the page ^](#learning_resources)

---

## Individual learning resources in detail {: #single_learningresources}

For CP learning content, Portfolio 2.0 template, SCORM 1.2, audio and files, you read here what they contain and how you use them; the other entries of the table lead to a page of their own.

### CP learning content {: #cp-content}

:o_icon_o_FileResource-IMSCP_icon:

CP learning content consists of pages with their own navigation and can be used in OpenOlat and in other learning platforms. CP stands for Content Packaging, a standardized e-learning format of the [IMS resp. 1EdTech Consortium](http://www.imsglobal.org/ "IMS resp. 1EdTech Consortium"). OpenOlat supports IMS CP 1.1.

How to set up CP learning content and edit its pages is described on the page [Create CP learning content](CP_Editor.md). You embed it in a course with the [course element "CP learning content"](Course_Element_CP_Learning_Content.md).

[To the top of the page ^](#learning_resources)

---

### Portfolio 2.0 template [:octicons-tag-16:{ title="from Release 11.0 (OO-2304)" }](https://track.frentix.com/issue/OO-2304) {: #portfolio}

:o_icon_o_BinderTemplate_icon:

If all participants are to work on a binder with the same assignments, you specify the assignments in a Portfolio 2.0 template. How to set up a template is described on the page [Portfolio template: Creation](Portfolio_template_Creation.md).

You embed the template in a course with the [course element "Portfolio task"](Course_Element_Portfolio_Task.md). There, the participants collect their binder with "Collect portfolio task" and work on it.

[To the top of the page ^](#learning_resources)

---

### SCORM 1.2 {: #scorm}

:o_icon_o_FileResource-SCORMCP_icon:

You can use a SCORM package that you have bought or created with an authoring tool in OpenOlat and in other learning platforms. SCORM stands for "Sharable Content Object Reference Model", a standardized e-learning format of the ["Advanced Distributed Learning Initiative" (ADL)](http://www.adlnet.gov/). OpenOlat supports version 1.2.

You upload the package via "Import file". You embed it in a course with the [course element "SCORM 1.2"](Course_Element_SCORM_Learning_Content.md). How to replace a package with a new version later is described on the page [SCORM 1.2: Administration](SCORM_Administration.md).

[To the top of the page ^](#learning_resources)

---

### Audio {: #audio}

:o_icon_o_FileResource-SOUND_icon:

You upload an audio file, for example a recording in the MP3 or WAV format, via "Import file". You embed it in a course with the [course element "Document"](Course_Element_Document.md), and the participants listen to it directly in the course.

Where you record audio directly in OpenOlat is shown on the page [Audio recording](Audio_Recording.md).

[To the top of the page ^](#learning_resources)

---

### Office documents and other files {: #files}

:o_icon_o_FileResource-DOC_icon: :o_icon_o_FileResource-XLS_icon: :o_icon_o_FileResource-PPT_icon: :o_icon_o_FileResource-FILE_icon:

You upload existing Word, Excel and PowerPoint files via "Import file", as well as PDF files, images, movies in formats such as AVI or MPEG and other files. You create new Office documents directly in OpenOlat if the system administration has switched on a [document editor](../../manual_admin/administration/External_Tools_-_Administration/index.md#dokumenteneditoren). An imported video in the MP4 format becomes the learning resource [Video](Learning_resource_Video.md).

You embed Office documents, PDF files and images in a course with the [course element "Document"](Course_Element_Document.md). You give participants movies and other files to download in the [course element "Folder"](Course_Element_Folder.md), where you upload the file directly.

!!! note "Note"

    You create diagram files (draw.io) in the [Media Center](../basic_concepts/Media_Center_Concept/index.md), in a course or in the ["Projects"](../area_modules/Project_Overview/index.md) area.

[To the top of the page ^](#learning_resources)

---

## Further information {: #further_information}

**Further reading**<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Detailed View of Learning Resources >](Detailed_View_of_Learning_Resources.md)<br>
[Access configuration >](Access_configuration.md)

[To the top of the page ^](#learning_resources)
