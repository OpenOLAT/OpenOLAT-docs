# Office documents and other files {: #files}

If you need the same document in several courses, for example a script as a PDF, a Word template or a diagram, store it as a learning resource of its own. You provide the file once and embed it in every course in which you need it. If you edit the learning resource later in OpenOlat, all these courses show the new version. For several files that belong together, a [resource folder](Resource_Folder.md) is suitable.

## Profile

Name | Word, Excel, PowerPoint, PDF, Image and Movie
---------|----------
Icon | :o_icon_o_FileResource-DOC_icon: :o_icon_o_FileResource-XLS_icon: :o_icon_o_FileResource-PPT_icon: :o_icon_o_FileResource-FILE_icon:
Available since | Release 7.1 or earlier
Purpose | Provide a document once and use it in several courses
In the course | Course element "Document" for Office documents, PDF files and images
Specialty / Note | You create and edit Office documents directly in OpenOlat if a document editor is switched on

## Import, create or embed a document {: #topics}

Topic | Purpose
---------|----------
[Import a file](../area_modules/authoring_new_course.md#import-learning-resources) | Upload an existing file as a learning resource: `Authoring > Import file`.
[Create an Office document](#office_documents) | Add an empty Word, Excel or PowerPoint document as a learning resource: `Authoring > Create`.
[Embed in a course](Course_Element_Document.md#link_file) | In the course editor, in the "Document" tab of the course element "Document", click "From learning resource repository" and select the learning resource. The participants open it directly in the course.

You manage the title, access and owners in the "Administration" menu of the learning resource. The menu items are described on the page [Detailed View of Learning Resources](Detailed_View_of_Learning_Resources.md).

[To the top of the page ^](#files)

## Which files become which learning resource? {: #file_formats}

During the import, OpenOlat recognises the type of the learning resource by the file extension and shows it in the "Import file" dialog:

Type | File formats
---------|----------
Word | DOC and DOCX
Excel | XLS and XLSX
PowerPoint | PPT, PPTX, PPS and PPSX
PDF | PDF
Image | JPG, PNG, GIF, TIFF, BMP and other image formats
Movie | AVI, MPG, MPEG and other movie formats

It is best to upload a movie for the course in the MP4 format. It becomes the learning resource [Video](Learning_resource_Video.md): the participants play it directly in the course, and you supplement it with quiz questions.

You give participants movies in other formats and all other files to download in the [course element "Folder"](Course_Element_Folder.md). You upload the file directly there.

You draw diagrams with the draw.io tool in the [Media Center](../basic_concepts/Media_Center_Concept/index.md), your personal collection of media files, in a course or in the ["Projects"](../area_modules/Project_Overview/index.md) area.

[To the top of the page ^](#files)

## Create and edit Office documents directly in OpenOlat [:octicons-tag-16:{ title="from Release 14.0 (OO-3940)" }](https://track.frentix.com/issue/OO-3940) {: #office_documents}

With a document editor, you write a Word, Excel or PowerPoint document directly in the browser. A document editor is a tool such as ONLYOFFICE or Microsoft Office that is connected to OpenOlat. System administrators switch it on in the system administration and enable it for roles: `Administration > External tools > Document editors`, see [Document editors](../../manual_admin/administration/External_Tools_-_Administration/index.md#dokumenteneditoren).

* **Create**: In the authoring area, select the entry "Word", "Excel" or "PowerPoint" in the "Create" menu and enter a title.
* **Edit**: Open the learning resource and select `"Title of the learning resource" > Administration > Edit content`. With a document editor switched on, the entry is shown to owners of the learning resource, learning resource managers and administrators.

If coaches or participants are also to edit the document in the course, give them the right to do so in the [course element "Document"](Course_Element_Document.md) in the "Permissions" section.

If the entries "Word", "Excel" and "PowerPoint" or the entry "Edit content" are missing for you, contact your organisation.

[To the top of the page ^](#files)

## Further information {: #further_information}

**Mentioned on this page**<br>
[Resource folder >](Resource_Folder.md)<br>
[Authoring - Create courses and learning resources >](../area_modules/authoring_new_course.md)<br>
[Course Element "Document" >](Course_Element_Document.md)<br>
[Detailed View of Learning Resources >](Detailed_View_of_Learning_Resources.md)<br>
[Learning resource: Video >](Learning_resource_Video.md)<br>
[Course Element "Folder" >](Course_Element_Folder.md)<br>
[Media Center Concept >](../basic_concepts/Media_Center_Concept/index.md)<br>
[Projects: Overview >](../area_modules/Project_Overview/index.md)<br>
[External Tools: Overview >](../../manual_admin/administration/External_Tools_-_Administration/index.md)

**Further reading**<br>
[Learning resources >](index.md)<br>
[Audio >](Audio/index.md)

[To the top of the page ^](#files)
