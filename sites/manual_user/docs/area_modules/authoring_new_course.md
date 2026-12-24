# Authoring - Create courses and learning resources {: #authoring_new_course}

## Create new OpenOlat learning resources

In Authoring, the "Create" button opens a menu with the learning resources you can create:

![Open Create menu with the learning resources of the list below, from course and course from template to Word, Excel and PowerPoint](assets/authoring_new_course_create_menu_v1_en.png){ class="shadow lightbox" title="Create menu in Authoring · 2026.10.09" }

Some entries only appear in the menu if the system administration has switched on the corresponding function: form, wiki and portfolio 2.0 template via the respective module, Word, Excel and PowerPoint via a [document editor](../../manual_admin/administration/External_Tools_Document_Editors.md).

The "Create" and "Import file" buttons are shown to authors, learning resource managers and administrators.

When you select an entry, OpenOlat opens a dialog for creating it. Mandatory fields are "Title" and, if the Organisations module is switched on, "Administrative access".

Under "Administrative access", you select one or more organisations to which the learning resource is assigned. This determines who in these organisations besides you can access the learning resource and find it in Authoring, for example the learning resource managers. You can select the organisations in which you have the role author, learning resource manager or administrator. Each of these roles also applies to the sub-organisations of the organisation, so you can select these as well. If only one organisation is available for selection, the field is locked and shows this organisation. More on this under [Administrative access](../learningresources/Course_Settings_Share/index.md#section_share_admin_access).

The specific creation process is described on the following pages:

* Creating courses <br>
[User manual article](../learningresources/Creating_Course.md) | [Detailed instructions](../../manual_how-to/my_first_course/my_first_course.md)

* Creating a course from a template [:octicons-tag-16:{ title="from Release 20.2 (OO-8897)" }](https://track.frentix.com/issue/OO-8897){:target="_blank"}<br>
[User manual article](../learningresources/Creating_Course.md#course_from_template)

* Creating tests<br>
[User manual article](../learningresources/Test/index.md) | [Detailed instructions](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)

* Creating forms <br>
[User manual article](../learningresources/Form/index.md)  | [Detailed instructions](../../manual_how-to/create_a_form/create_a_form.md)

* Creating resource folders<br>
[User manual article](../learningresources/Resource_Folder.md) | [Detailed instructions](../../manual_how-to/multiple_use/multiple_use.md)

* Creating blogs<br>
[User manual article](../learningresources/Blog/index.md) | [Detailed instructions](../../manual_how-to/blog/blog.md)

* Creating podcasts <br>
[User manual article](../learningresources/Podcast/index.md) | [Detailed instructions](../../manual_how-to/podcast/podcast.md)

* Creating CP learning content<br>
[User manual article](../learningresources/CP_Editor.md) | [Detailed instructions](../../manual_how-to/content_package/content_package.md)

* Creating wikis <br>
[User manual article](../learningresources/Wiki.md) | [Detailed instructions](../../manual_how-to/wikis/wikis.md)

* Creating portfolio 2.0 templates<br>
[User manual article](../learningresources/Portfolio_template_Creation.md)

* Creating glossaries<br>
[User manual article](../learningresources/Glossary/index.md)

* Creating Word, Excel and PowerPoint files<br>
[User manual article](../learningresources/Learning_resource_Files.md)

!!! tip "Tip"

    If you want to build your courses systematically and use learning resources in multiple courses, it is recommended to create the learning resources in Authoring instead of in the course elements of the courses.

[To the top of the page ^](#authoring_new_course)

---

## Import learning resources

![Dialog with the formats that can be imported, the field for uploading the file and the mandatory field Administrative access](assets/authoring_new_course_import_file_v1_en.png){ class="shadow lightbox" title="Dialog Import file · 2026.10.09" }

### Import file
Learning resources created outside OpenOlat or exported from another OpenOlat system can be imported into OpenOlat, provided they are in a compatible format. You can import learning resources exported from OpenOlat, videos in MP4 format, the standard formats IMS Content Packaging, IMS QTI 2.1 assessment and SCORM 1.2, as well as Office documents, PDF files, images, movies and audio files. Which learning resource such a file becomes is described under [All learning resources at a glance](../learningresources/index.md#further_learningresources).

In the "Import file" dialog, you upload the file in the "File" field. If the Organisations module is switched on, you select under "Administrative access" one or more organisations to which the learning resource is assigned. After the upload, the dialog shows the detected type and the field "Title of learning resource" with the title from the file, which you can adjust.

If the imported learning resource uses other learning resources, for example a course with a wiki or a test, the dialog also shows "Referenced resources". The checkbox "import and link" is ticked: OpenOlat also imports the learning resources used and links them. If you remove the tick, OpenOlat imports only the learning resource from the file, without the learning resources it uses. After importing a course, publish it in the course editor so that its content is visible to you and other OpenOlat users.

At the end of the import, OpenOlat opens the settings of the learning resource on the ["Metadata" tab](../learningresources/Course_Settings_Metadata.md). There you check the title and reference and define further settings, for example the license.

### Embed via URL [:octicons-tag-16:{ title="from Release 13.2 (OO-3859)" }](https://track.frentix.com/issue/OO-3859)
External media can also be embedded via URL without uploading the file to OpenOlat. To do so, open the selection menu next to the "Import file" button in Authoring and select "Embed via URL".

![Entry Embed via URL in the selection menu next to the Import file button](assets/authoring_embed_via_url_v2_en.png){ class="shadow lightbox" title="Selection menu in Authoring" }

Based on the URL, OpenOlat automatically detects the appropriate resource type and creates a corresponding learning resource in which the medium is linked. For videos, this creates a [Learning resource video](../learningresources/Learning_resource_Video.md); all functions of the OpenOlat video editor are then available.

![URL of a YouTube video entered, type Video detected and title of learning resource prefilled from the source](assets/authoring_embed_via_url_dialogue_v1_en.png){ class="shadow lightbox" title="Dialog Embed via URL" }

The following resources are supported:

* Videos: MP4, m3u8, YouTube, Vimeo, Panopto
* Blog or Podcast (address of the feed)

Media from additional platforms can be enabled by the system administration as media servers if required, under:<br>
`Administration > Login > Security > Segment "Media server"`<br>
More about this under [Security](../../manual_admin/administration/Login_Security.md#tab_mediaserver).

The dialog contains the following fields:

| Field | Description |
| ----- | ----------- |
| **URL** | Link to the external resource. After entering it, OpenOlat automatically determines the type and, if available, the title of the medium. |
| **Type** | The detected resource type. If several types match the URL, select the desired one here. |
| **Title of learning resource** | Mandatory field. Name of the new learning resource. For videos, the title is prefilled from the source and can be adjusted. |
| **Reference** | Optional external identifier, displayed on the course overview page, see [Reference](../learningresources/Course_Settings_Metadata.md#externalref). |
| **Administrative access** | Mandatory field, only shown if the Organisations module is switched on. One or more organisations to which the learning resource is assigned, see [Administrative access](../learningresources/Course_Settings_Share/index.md#section_share_admin_access). |

Click "Embed" to create the learning resource.

[To the top of the page ^](#authoring_new_course)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[External tools: Document editors >](../../manual_admin/administration/External_Tools_Document_Editors.md)<br>
[Course settings - Tab Share >](../learningresources/Course_Settings_Share/index.md)<br>
[Creating Courses >](../learningresources/Creating_Course.md)<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)<br>
[Creating Tests >](../learningresources/Test/index.md)<br>
[How do I proceed when I create a test? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)<br>
[Forms - Overview >](../learningresources/Form/index.md)<br>
[How do I create a form learning resource? >](../../manual_how-to/create_a_form/create_a_form.md)<br>
[Resource folder >](../learningresources/Resource_Folder.md)<br>
[How can I use the same files in several courses? >](../../manual_how-to/multiple_use/multiple_use.md)<br>
[Blog: Overview >](../learningresources/Blog/index.md)<br>
[How do I create a blog? >](../../manual_how-to/blog/blog.md)<br>
[Podcast: Overview >](../learningresources/Podcast/index.md)<br>
[How do I create a podcast? >](../../manual_how-to/podcast/podcast.md)<br>
[Create CP learning content >](../learningresources/CP_Editor.md)<br>
[How do I create a content package? >](../../manual_how-to/content_package/content_package.md)<br>
[Wiki >](../learningresources/Wiki.md)<br>
[How do I create a wiki? >](../../manual_how-to/wikis/wikis.md)<br>
[Portfolio template: Creation >](../learningresources/Portfolio_template_Creation.md)<br>
[Glossary >](../learningresources/Glossary/index.md)<br>
[Office documents and other files >](../learningresources/Learning_resource_Files.md)<br>
[Learning resources >](../learningresources/index.md)<br>
[Course Settings - Tab Metadata >](../learningresources/Course_Settings_Metadata.md)<br>
[Learning resource: Video >](../learningresources/Learning_resource_Video.md)<br>
[Security >](../../manual_admin/administration/Login_Security.md)

**Further reading**<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Course Settings >](../learningresources/Course_Settings/index.md)

**youtube**<br>
[Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>)<br>
[Funktionsprinzipien](<https://www.youtube.com/embed/M-JkSAFN298>)<br>
[Kurse erstellen und bearbeiten](<https://www.youtube.com/embed/SfOSyDG0qvE>)<br>
[Überblick Testing](<https://www.youtube.com/embed/fkqH41-8CaI>)<br>
[Wie funktionieren Tests in OpenOlat?](<https://www.youtube.com/embed/M0p3UKaEOlg>)<br>
[Kursbausteine konfigurieren](<https://www.youtube.com/embed/SAkzzoOQEoQ>)<br>
[Test-Lernressource erstellen](<https://www.youtube.com/embed/WUs-upCf2tQ>)<br>
[Fragen erstellen](<https://www.youtube.com/embed/2ZrINPQ6tYw>)<br>
[Tests erstellen/bearbeiten](<https://www.youtube.com/embed/eNNdDdQDlfs>)

[To the top of the page ^](#authoring_new_course)
