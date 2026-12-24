# Projects: Files {: #files}

In general, files for a project can be uploaded, created or added from other OpenOlat areas. This is done either via the "Quick start" or in the "Files" area. The options in the "Files" area are more extensive.

The "Quick start" section generally displays the six most recently used files *and* notes. These can simply be opened or downloaded by clicking on the document and edited further if necessary.

The six most recently added files are displayed in the "Files" section and can also be opened or downloaded directly and edited further if necessary.


## Upload files {: #upload}

The quickest way to upload a file is directly in the [cockpit](Project_Cockpit.md) of the project: In the "Quick start" section, open the pulldown next to the "Create note" button and select "Upload file".

![Entry Upload file in the expanded pulldown next to the button Create note](assets/Projekte_a.jpg){ class="shadow lightbox" title="Quick start in the cockpit of a project" }

In the ["Files" area](#list), the "Upload file" button is available for this.

In the "Upload file" dialog, change the filename if necessary and click on "Upload". Each filename can only occur once in the project: If it is already taken, enter a different one in the "Filename" field. If OpenOlat reports a deleted file with this name, you can also free up the name again: [Reuse the filename of a deleted file](#filename_in_use).

You can open many files directly in OpenOlat after uploading them. What opens depends on the format:

- docx, pptx and xlsx open in the document editor that your organisation has set up, for example in OnlyOffice.
- PDF files open in the integrated PDF viewer.
- Images open in the browser.
- HTML files open in the HTML editor in a new browser window if you have write access. With read-only access, you see a preview on top of the current page (lightbox). This preview requires a [content domain](../basic_concepts/Content_Domain.md) (separate address for content). [See the details in the folder concept >](../basic_concepts/Folder_Concept/Folder_Files.md#open_html) [:octicons-tag-16:{ title="from Release 21.0 (OO-7554)" }](https://track.frentix.com/issue/OO-7554){:target="_blank"}
- OpenOlat offers files that require special software for download, for example the Mac formats Pages and Keynote.


!!! info "Technical info about the files"

    * You can upload files of any size and any format.

    * The total volume per project and for all projects is unlimited.

    * There is one version of each file in the project, the one saved last. If you also need older versions, save them under filenames of their own.

[To the top of the page ^](#files)

---


## Create files {: #create}

Files can also be created quickly in the Quick start. The following document formats are available:

![Dialog Create document with the field Filename and the selection of the document type, opened via Create document in the pulldown of the Quick start](assets/projekte_dateien_dokument_erstellen_v1_de.png){ class="shadow lightbox" title="Dialog Create document" }

* .docx (Word, licence required)
* .xlsx (Excel, licence required)
* .pptx (PowerPoint, licence required)
* .drawio (Diagram)
* .dwb (Whiteboard)
* .txt (Unformatted text)
* .html (HTML document)
* .css (Cascading Style Sheet)
* .xml (Extensible Markup Language)


!!! info "Create office documents"

    Whether Microsoft file formats can be created depends on whether licences are available. Contact your system administrators for this.

    Without licences, the options for creating docx, pptx and xlsx formats are not displayed. (However, displaying and editing existing documents with OnlyOffice is usually possible.)

[To the top of the page ^](#files)

---


## Video and audio recording {: #audio_video}

You record a video or an audio recording directly in the project, without preparing a file first: In the ["Files" area](#list), open the pulldown next to the "Upload file" button and select "Record video" or "Record audio". Then allow access to your webcam or microphone. Each of the two entries only appears if the system administration has enabled this type of recording in the [Audio/video recording module](../../manual_admin/administration/Modules_Audio_Video_Recording.md).

![Framed entries Record video and Record audio in the expanded pulldown next to the button Upload file](assets/Projekt_Audio_aunehmen.jpg){ class="shadow lightbox" title="Files area of a project" }

Newly recorded videos are saved as mp4 files, audio as m4a files. The files are then available to all project members in the "Files" area.

[To the top of the page ^](#files)

---


## Show list of files {: #list}

All files of a project can be found in the "Files" area of the project. There are several ways to get there:

a) Quick start button "Files"

b) Click on the title in the section "Files"

c) Click on "Show all files" in the section

![Three marked ways to the Files area in the cockpit: Quick start button Files, title of the section Files and link Show all files](assets/Projekte_Dateien_abc.jpg){ class="shadow lightbox" title="Cockpit of a project" }

On the overview page of all files, you change the display with the two buttons at the top right: "List view" shows cards, "Table view" shows a table.

![Marked toggle buttons for card view and table view at the top right above the files in the Files area](assets/projekte_dateien_kartenansicht_v1_de.png){ class="shadow lightbox" title="Card view in the Files area" }

You will find more options under the 3 dots at the end of each list entry.

![3-dot menu at the end of the line of a file in the table view with the options for opening, editing, downloading and deleting](assets/projekte_dateien_liste_v1_de.png){ class="shadow lightbox" title="Table view in the Files area" }

To expand the filter buttons, click on the small arrow in the centre above the list.


[To the top of the page ^](#files)

---


## Add files {: #add}

Files located elsewhere in OpenOlat can also be added in the "Files" area. This gives you access to all elements of the File Hub and the Media Center.

![Button Add files in the Files area of a project, which opens the file selection dialog with File Hub and Media Center](assets/Projekt_Dateien_hinzufuegen.jpg){ class="shadow lightbox" title="Button Add files in the Files area" }

[To the top of the page ^](#files)

---


## Edit files together {: #edit}

The integration of document editors enables collaborative work.

* All project members whose role is allowed to edit objects in the project can edit the existing files. The [role overview in the member management](Project_Member_Management.md#roles) shows which roles these are.
* Even **simultaneous editing** (e.g. of a Word file during an online meeting) is possible if the corresponding licences for the document editor are available.

If necessary, contact your system administrators.

[To the top of the page ^](#files)

---


## Delete files {: #delete}

If you no longer need a file, remove it from the file list: In the ["Files" area](#list), click on the 3 dots of the file, select "Delete" and confirm. The file then stays in the "Deleted" tab indefinitely until someone restores it or deletes it permanently.

![Entry Delete in the expanded 3-dot menu at the end of the line of a file](assets/project_files_delete_v1_de.png){ class="shadow lightbox" title="3-dot menu of a file in the Files area" }

Which files you can delete depends on your [role in the project](Project_Member_Management.md#roles): Owners, leaders and the project office can delete any file. Anyone who has created a file themselves can also delete that file.

If you want to delete several files at once (bulk action), switch to the table view with the button at the top right above the list. There you will find a checkbox at the beginning of each line.

![Framed column with the checkboxes at the beginning of the lines and framed button for the table view at the top right above the list](assets/project_files_delete_several_v1_de.png){ class="shadow lightbox" title="Table view in the Files area of a project" }

Select the desired files and click on the "Delete" button, which then appears above the list.

### Restore or permanently delete deleted files [:octicons-tag-16:{ title="from Release 18.2.2 (OO-7558)" }](https://track.frentix.com/issue/OO-7558){:target="_blank"} {: #restore}

If you have deleted a file by mistake, you can retrieve it from the "Deleted" tab at any time. You will find the tab under:<br>
`Projects > My projects > "Project title" > Files > Tab "Deleted"`

Click on the 3 dots of the file and select what is to happen to it:

- **Restore**: The file is back in the file list. For this you need the role of owner, leader or project office in the project.
- **Delete permanently**: After your confirmation, OpenOlat removes the file irrevocably from the project. This can be done by the same roles and by the person who created the file.

If you want to permanently delete several files at once, select them in the table view and click on "Delete permanently" above the list. The dialog lists all selected files for which you have permission. OpenOlat deletes these as soon as you confirm.

### Reuse the filename of a deleted file {: #filename_in_use}

You upload a file, and OpenOlat reports: "A deleted file with the name … already exists." [:octicons-tag-16:{ title="from Release 21.1.6 / 21.2.2 (OO-10223)" }](https://track.frentix.com/issue/OO-10223){:target="_blank"} The name is taken because the deleted file is still in the project. It is now only visible in the "Deleted" tab. The filename only becomes available again once the file has been permanently deleted.

You have three options:

- **Choose a different filename**: Give the new file a different name in the "Filename" field. This way you can upload it immediately and decide about the deleted file later.
- **Permanently delete the deleted file**: You then upload the new file with the desired filename.
- **Restore the deleted file**: You continue working with the existing file.

If the deleted file has a title, the list shows this title instead of the filename. You can then find the file by entering the complete filename in the "Filename" filter.

The same message appears when you create a document or record a video or audio. It also appears when you change the filename of a file (3-dot menu, entry "Metadata").

If you do not have permission to restore or permanently delete files, contact the owners, the leaders or the project office of the project.

[To the top of the page ^](#files)

---


## Further information {: #further_information}

[Projects - Cockpit >](Project_Cockpit.md)<br>
[Content domain >](../basic_concepts/Content_Domain.md)<br>
[Files in folders >](../basic_concepts/Folder_Concept/Folder_Files.md)<br>
[Projects: Member Management >](Project_Member_Management.md)<br>
[Projects: Overview >](Project_Overview/index.md)

[To the top of the page ^](#files)
