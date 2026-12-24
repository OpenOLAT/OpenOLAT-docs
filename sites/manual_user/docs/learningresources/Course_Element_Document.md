# Course Element "Document" {: #document}

## Profile

Name | Document
---------|----------
Icon | :o_icon_o_filetype_file:
Available since | Release 15.3
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Provision of various documents, also for joint editing
Assessable | no
Specialty / Note | For Office documents, appropriate licenses are required for editing


With the course element "Document" you embed a file in the course, for example a PDF file, an image or an Office document. Participants see the content directly in the course. As an owner of the course, you set up the course element in the course editor: `Course > Administration > Course editor`.

![Participants read a PDF directly in the course and load it onto their device with "Download" if needed](assets/course_element_document_view_v1_en.png){ class="shadow lightbox" title="Course element Document as seen by participants · 2026.12.24" }

The course element "Document" shows exactly one file. You provide several files for download with the [course element "Folder"](Course_Element_Folder.md). Texts, images and videos that you put together directly in OpenOlat belong in the [course element "Page"](Course_Element_Page.md).

### For which file types is the course element intended? [:octicons-tag-16:{ title="from Release 15.3 (OO-4801)" }](https://track.frentix.com/issue/OO-4801){:target="_blank"}

The course element is suited for PDF files and for images in JPG or PNG format. You can embed Office documents (Word, Excel, PowerPoint) and draw.io diagrams [:octicons-tag-16:{ title="from Release 18.1 (OO-7090)" }](https://track.frentix.com/issue/OO-7090){:target="_blank"} as soon as the corresponding editors are activated. System administrators do this, see [Document editors](../../manual_admin/administration/External_Tools_Document_Editors.md) and [draw.io](../../manual_admin/administration/External_Tools_draw_io.md) in the administration manual.

OpenOlat displays PDF files in an integrated PDF viewer (pdf.js) [:octicons-tag-16:{ title="from Release 18.1 (OO-6996)" }](https://track.frentix.com/issue/OO-6996){:target="_blank"}. It loads large PDF files progressively if the file supports this. In the PDF viewer, participants highlight text, add notes and draw, each person for themselves. The file in the course remains the original. Anyone who may download the document saves a copy with their own annotations via the save icon in the toolbar of the PDF viewer.

!!! info "Important"

    For video files there is the [course element "Video"](../learningresources/Course_Element_Video.md), for HTML files the [course element "HTML page"](../learningresources/Course_Element_HTML_Page.md). If you upload such a file in the course element "Document" or select it from the storage folder, OpenOlat does not embed it and points you to the matching course element with a message.

### How do files get into the course element?

You set up the course element in the course editor in the "Document" tab. A file gets into the course element in three ways: you upload it, you link an existing file, or you create a new one.

![Three ways to add content: upload a file, link it from the storage folder or learning resource repository, or create it new](assets/course_element_document_add_v1_en.png){ class="shadow lightbox" title="Course editor, Document, tab Document · 2026.12.24" }


### Upload a file {: #upload_file}

You upload a file in one of two ways:

* **From your own computer**: In the area "Upload from local computer", click "Choose file" or drag and drop the file into the field.
* **As a learning resource**: Under "Select existing document", click "From learning resource repository" and then "Import file". The file becomes a learning resource, and the course element displays it.

### Link a file {: #link_file}

Under "Select existing document", you select a file that already exists:

* **From storage folder**: a file that is stored in the storage folder of the course.
* **From learning resource repository**: a file that is uploaded as a learning resource, for example a PDF or the learning resource [Audio](Audio/index.md).

### Create a file {: #create_file}

For a new file, click "Create document" and select the format in the dialog "Create new document".

![File format Word, Excel or PowerPoint selectable, required field File name, plus description, license and licensor](assets/course_element_document_create_v1_en.png){ class="shadow lightbox" title="Dialog Create new document · 2026.12.24" }

Alternatively, you create the file as a learning resource: click "From learning resource repository" and then "Create".

If system administrators have activated draw.io in the system administration, you can also create draw.io diagrams for participants in the course element. To do this, click "Create document", then "Show more formats", and select "Diagram" or "Whiteboard".

Several people can open and edit a draw.io diagram at the same time [:octicons-tag-16:{ title="from Release 18.1 (OO-7091)" }](https://track.frentix.com/issue/OO-7091){:target="_blank"}. The changes appear for everyone in real time. This makes the course element "Document" with draw.io suitable for group work.

!!! info "Important"

    If many people work on the diagram at the same time, synchronization may pause briefly. Reload the document to restore the connection.

### Configure preview height [:octicons-tag-16:{ title="from Release 15.4 (OO-5116)" }](https://track.frentix.com/issue/OO-5116){:target="_blank"}

In the "Document" tab of the course editor, you set in the field "Display height" how high the preview of the document is. By default, "Automatic" is selected: the document uses the available space on the page. For some formats, for example PowerPoint, this results in black borders. With a fixed height you adjust the display precisely.

### Document display in Lightbox mode [:octicons-tag-16:{ title="from Release 18.1 (OO-6957)" }](https://track.frentix.com/issue/OO-6957){:target="_blank"}

If you open a document, an image or a video for viewing, OpenOlat displays it in Lightbox mode: as a window over the current page, without opening a new browser window. For editing, the document opens in a separate window.

### Make changes

You can later edit an embedded document, change its metadata or replace it completely. In the "Document" tab, the button "Edit" opens a menu for this. Which entries it shows depends on the file type and the storage location:

* **Edit metadata**: for files in the storage folder of the course. In the field "Modified by", the dialog "Metadata" also shows who last edited the document.
* **Edit document**: for file types for which a document editor is available, for example Word.
* **Select other document**: for every document.
* **Save to learning resource repository**: for files in the storage folder, for example PDF files. OpenOlat creates a learning resource from the file, which you can also use in other courses. The course element then shows the learning resource.
* **Copy to course storage folder**: for documents from the learning resource repository. The course element then shows the copy in the storage folder.

![For a PDF file in the storage folder, you use the menu "Edit" to change the metadata, select another document or save the file as a learning resource](assets/course_element_document_config_v1_en.png){ class="shadow lightbox" title="Course editor, document, tab Document · 2026.12.24" }

### Remove a document

A document cannot be deleted in the course element, only replaced. You select another document in the course editor in the "Document" tab: `Edit > Select other document`. If the course should no longer show any document, delete the whole course element in `Course > Administration > Course editor` and publish the course, see [Deleting, Moving and Copying Course Elements](Deleting_Moving_and_Copying_Course_Elements.md).

When you replace the document or delete the course element, the file itself is kept. If you also want to delete the file, first read the "Storage location" below the document in the "Document" tab:

* **Storage folder**: Uploaded files, newly created files and files selected from the storage folder are stored here. You delete the file in `Course > Administration > Files > Storage folder`, see [Storage folder](Storage_folder.md).
* **Learning resource repository**: The file is a learning resource of its own. You delete it like any learning resource, see [Delete (a course or learning resource)](Course_Delete.md).

!!! info "Important"

    Delete the file only when no course element shows it any more. Otherwise participants see the message "No document" in the course element.


### Configure permissions

You define who may download and edit the document in the "Document" tab in the section "User rights". The section appears as soon as a document is embedded. You set a check mark for each role, the available roles are "Owner", "Coaches", "Participant" and "Guest":

* **Download**: By default, all roles may do this.
* **Edit**: The row appears if a document editor is available for the document, for example for Word. By default, the owners may do this.

If only a certain group is to edit the document or a right is to apply only for a certain time, switch on "Show advanced configuration" for this right. With "Add roles", "Add users" and "Add groups" you define who receives the right. "Add groups" appears as soon as the course has a group. In the table, you limit the right with "Start date" and "End date" and use "Delete" to remove every role that is to lose it. The page [Configure a blog in the course element](Blog_Configuration.md#moderator) contains an image of the table. If you switch the advanced configuration off again, OpenOlat deletes the persons, groups and dates after a confirmation prompt.

!!! info "Important"

    If downloading is not permitted for a role, OpenOlat also disables printing for that role: the Print button and the menu entry in the PDF viewer do not appear [:octicons-tag-16:{ title="from Release 20.3.4 (OO-9530)" }](https://track.frentix.com/issue/OO-9530){:target="_blank"}.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[Course Element "Folder" >](Course_Element_Folder.md)<br>
[Course Element "Page" >](Course_Element_Page.md)<br>
[External tools: Document editors >](../../manual_admin/administration/External_Tools_Document_Editors.md)<br>
[External tools: draw.io >](../../manual_admin/administration/External_Tools_draw_io.md)<br>
[Course Element "Video" >](../learningresources/Course_Element_Video.md)<br>
[Course Element "HTML page" >](../learningresources/Course_Element_HTML_Page.md)<br>
[Audio >](Audio/index.md)<br>
[Deleting, Moving and Copying Course Elements >](Deleting_Moving_and_Copying_Course_Elements.md)<br>
[Storage folder >](Storage_folder.md)<br>
[Delete (a course or learning resource) >](Course_Delete.md)<br>
[Configure a blog in the course element >](Blog_Configuration.md)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Office documents and other files >](Learning_resource_Files.md)

[To the top of the page ^](#document)
