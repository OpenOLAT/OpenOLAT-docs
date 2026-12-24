# Course Element "Folder" {: #folder}

## Profile

Name | Folder
---------|----------
Icon | :o_icon_o_bc_icon:
Available since | New edition with release 19.0 (OO-7490)
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Provision of files for download (e.g. material for the course)
Assessable | no
Specialty / Note | A similar course element is the course element "Participant folder".


With the course element "Folder" you provide the participants of your course with files to download, for example slides or scripts. If you also give the participants the right to upload, you collect files from all course members in the same folder.

If you only want to show a single file directly in the course, use the [course element "Document"](Course_Element_Document.md). You put together texts, images and videos with the [course element "Page"](Course_Element_Page.md). If each participant is to get a folder of their own to exchange files with the coaches, the [course element "Participant folder"](Course_Element_Participant_Folder.md) is suitable.

In the course, participants see the files as tiles or as a table. They can search, sort and download the files and use the bell to subscribe to news about the folder.

![Participants find the files provided in one place in the course, search and sort them](assets/course_element_folder_view_v1_en.png){ class="shadow lightbox" title="Course element Folder as seen by participants · 2026.12.24" }

---


## Configuration in the course editor {: #config}

### Tab learning path {: #tab_learning_path}

=== "Learning path tab with fixed times"

    ![Release date and Due date with fixed date and time fields, completion criterion Visit course element](assets/course_element_folder_tab_learning_path_v1_en.png){ class="shadow lightbox" title="Learning path tab with fixed times in the course editor · 2026.11.03" }


=== "Learning path tab with relative times"

    ![Relative dates enabled, Release date and Due date set as days after First course launch](assets/course_element_folder_tab_learning_path_relativ_v1_en.png){ class="shadow lightbox" title="Learning path tab with relative times in the course editor · 2026.11.03" }


#### Execution {: #execution}

With "Execution" you define the role the folder plays in the learning path. If it is "Mandatory", participants must open it at least once for it to be considered "completed". A folder set to "Optional" does not count towards the calculation of learning progress. A folder set to "Excluded" does not appear in the course menu, unless you switch on the exceptions and define which course members still see it.

#### Relative dates {: #relative_date}

With "Relative dates" you choose how you specify "Release date" and "Due date". Without relative dates, you enter fixed dates if needed. With relative dates, you choose a reference point instead of fixed dates, for example a number of days after the first course launch of the participants.

#### Release date {: #release_date}

Before the release date, participants see the folder but cannot open it. From the specified date, they open it and work in it. Without an entry, the folder is accessible without time restriction, provided you have access to the course.

#### Due date {: #due_date}

Participants can open and edit the folder up to the specified date. Without an entry, the folder remains permanently available from the release date, provided you have access to the course.

#### Learning time {: #learning_time}

Here you enter how many minutes, by your estimate, participants need for the course element. The entry is independent of how much time participants actually spend. The estimated time can be included in the calculation of learning progress.

#### Completion criterion {: #completion_criterion}

Here you determine how the course element is marked as "completed" in the course menu. The options are "Visit course element" and "Confirmation by participant".

---


### Tab folder configuration {: #tab_folder_config}

In the tab "Folder configuration" you select the file destination, upload files and assign user rights.

![Folder configuration tab with the sections Select folder, Transfer files and User rights; button Open folder, full access enabled for coaches](assets/course_element_folder_tab_folder_config_v2_en.png){ class="shadow lightbox" title="Folder configuration tab in the course editor · 2026.11.03" }

#### Select folder {: #select_folder}

With the field "File destination" you define *where* the files of the course element are stored. OpenOlat creates a folder for them automatically, or you specify a folder in the [storage folder](Storage_folder.md) of the course yourself.<br>
**Automatically generated folder:** This option is selected in a new course element and is suitable if you upload the files directly in the course element. OpenOlat creates a folder with the name of the course element. You find it in the storage folder of the course under "_courseelementdata". The folders there are nested in the same way as the course elements in the course menu: if the course element "Slides" is located under "Week 1" in the course menu, its files are stored under `_courseelementdata > Week 1 > Slides`. You open the storage folder via `Course > Administration > Files > Storage folder`.<br>
**Choose folder from course storage:** This is worthwhile if you have already uploaded the files to the storage folder in an orderly structure. With the button "Choose folder" you use an existing folder. With the button "Create folder" next to it, you create a new one in the storage folder: enter its name in the field "Path to create" and confirm with "Create folder".<br>
Via the button "Choose folder" you also reach a [resource folder](Resource_Folder.md). This is a learning resource that stores files for several courses in one place. As soon as it is linked to the course under `Course > Administration > Settings > Options`, it appears among the folders of the storage folder as "_sharedfolder".<br>
A quota, that is a storage limit, determines how much space the folder has. With "Automatically generated folder", the course element has a quota of its own; with "Choose folder from course storage", the files count towards the storage folder and fall under its quota. Only [administrators, system administrators and learning resource managers](../basic_concepts/Roles/index.md#org) of the organisation can change the quota. To do so, they open the action in the row of the course element or of the storage folder:<br>
`Course > Administration > Files > Show memory usage > Action "Edit quota"`<br>
Course owners without one of these roles see the current values there.

#### Transfer files {: #transfer_files}

As soon as the file destination is selected, click the button "Open folder" in the section "Transfer files". OpenOlat opens the folder of the course element in its own view. There you upload your files with the button "Upload files" at the top right. The arrow next to the button opens a menu: with "Create folder" you create a subfolder, with "Create document" a new file.<br>
![Marked menu at the arrow next to Upload files with Create folder, Add files, Create document, Create Word, Excel and PowerPoint as well as Record video and Record audio](assets/course_element_folder_upload_menu_v1_en.png){ class="shadow lightbox" title="View after clicking Open folder in the course editor · 2026.11.03" }<br>
You also edit the same files when the course editor is closed (see [View with closed course editor](#view_with_editor_closed)).

#### User rights {: #user_rights}

Under "User rights" you define who may upload and create files in the folder. Owners of the course always have this right. For coaches, "Full access" is checked by default. Participants open the files and download them. If you also tick "Full access" at "Participant", they upload their own files. They can then, however, also edit and delete all other files in the folder.<br>
For individual persons or groups, switch on "Show advanced configuration". With "Add users" you search for persons and confirm the selection. With "Add groups" you select from the groups of the course; the button appears as soon as the course has a group. Every person, group and role is then listed as a row in the table. With "Start date" and "End date" you limit the right in time there. If you switch the advanced configuration off again, OpenOlat deletes the persons, groups and time details after a confirmation prompt.

---


## View with closed course editor [:octicons-tag-16:{ title="from Release 19.0 (OO-7490)" }](https://track.frentix.com/issue/OO-7490) {: #view_with_editor_closed}

![File list with one selected file and the actions Download, Zip, Copy to, Move to, Send e-mail and Delete](assets/course_element_folder_view_editor_closed_v1_en.png){ class="shadow lightbox" title="Folder course element with closed course editor · 2026.11.03" }

Even with the course editor closed, you work directly with the files of the folder in the course. The following options are available to the owners of the course and to all persons with "Full access" (see [User rights](#user_rights)):


### Add files

**Upload files:** Select a file from your hard disk. Click on the small arrow next to "Upload files" to see further options (see image in the section [Transfer files](#transfer_files)):

* **Create folder:** Creates a new subfolder in the course element.

* **Add files:** Access the [File Hub](../personal_menu/File_Hub.md) and your folders and files. You can also access your [Media Center](../personal_menu/Media_Center.md) and upload files directly to the File Hub.

* **Create document:** Depending on the editors activated (e.g. Word, Excel, PowerPoint, diagrams, whiteboard, text, HTML, CSS, XML), you can create new documents here and add a description, license and other metadata to them.

* **Create Word, Create Excel, Create PowerPoint:** Creates an empty document in the selected format in the folder and opens it in the editor in a new window. The entries only appear if an editor is enabled for the format.

* **Record video:** Record a video with your webcam.

* **Record audio:** Record an audio file.

---


## Further options and adjustments to the course element {: #further_options}

Anyone who wants to be informed about new files in the folder subscribes to the changes in the folder. You adjust how the list is displayed by switching between the tile view and the table view. In the table view, you select the displayed columns and thus see more details than in the tile view. With the search you find files quickly. OpenOlat moves deleted files to the ["Trash"](../basic_concepts/Folder_Concept/Folder_Trash.md#paper_basket). With the buttons "Folder" and "Files" at the top left of the folder, you switch between the folder view and the files view, see [Choose the folder or files view](../basic_concepts/Folder_Concept/Folder_View.md#view).

In the 3-dot menu at the top right of the folder, you open the link for the [WebDAV connection](../basic_concepts/Using_WebDAV.md) with "WebDAV link". With "Update metadata", OpenOlat matches the metadata with the files that are in the folder.


### Metadata  {: #metadata}

With the [metadata](../basic_concepts/Folder_Concept/Folder_Files.md#metadata) you describe a file in more detail. You open it in the 3-dot menu of the file with "Metadata". Anyone who may upload and edit files in the folder, that is the owners of the course and all persons with "Full access", edits the metadata there. Anyone who may only read in the folder, for example participants without "Full access", sees it in a read-only view.

In addition to the description and the lock, the license information is particularly important. There you define a license for the document, for example one of the Creative Commons licenses, enter the licensor and add information about the publisher, the source or the publication date. In the table view, the folder shows the license in a separate column. A click on the license shows the stored information.

The field "Number of views" in the metadata shows how often a file was downloaded. What exactly counts is described under [Metadata](../basic_concepts/Folder_Concept/Folder_Files.md#metadata). The field "External link to this resource" shows the link that leads directly to the file. You copy it or pass it on as a QR code, see [Copy links and pass them on as a QR code](../basic_concepts/Navigation.md#url_field). Whether persons who are not members of the course can also open the file via the link depends on the access settings of the course.

### Edit files [:octicons-tag-16:{ title="from Release 14.0 (OO-3939)" }](https://track.frentix.com/issue/OO-3939) {: #edit_files}

If you have editing rights in the folder, a click on the file name opens the file directly for editing. You edit files in the formats txt, html, css and xml in every OpenOlat. For Office documents (docx, xlsx, pptx) and for draw.io diagrams and whiteboards (drawio, dwb), a person with access to the system administration enables the matching editor, see [Document editors](../../manual_admin/administration/External_Tools_Document_Editors.md) and [draw.io](../../manual_admin/administration/External_Tools_draw_io.md).

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[Course Element "Document" >](Course_Element_Document.md)<br>
[Course Element "Page" >](Course_Element_Page.md)<br>
[Course Element "Participant folder" >](Course_Element_Participant_Folder.md)<br>
[Storage folder >](Storage_folder.md)<br>
[Resource folder >](Resource_Folder.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)<br>
[User tools: File Hub >](../personal_menu/File_Hub.md)<br>
[User tools: Media Center >](../personal_menu/Media_Center.md)<br>
[Trash >](../basic_concepts/Folder_Concept/Folder_Trash.md)<br>
[View folders >](../basic_concepts/Folder_Concept/Folder_View.md)<br>
[Using WebDAV >](../basic_concepts/Using_WebDAV.md)<br>
[Files in folders >](../basic_concepts/Folder_Concept/Folder_Files.md)<br>
[Navigation >](../basic_concepts/Navigation.md)<br>
[External tools: Document editors >](../../manual_admin/administration/External_Tools_Document_Editors.md)<br>
[External tools: draw.io >](../../manual_admin/administration/External_Tools_draw_io.md)

**Further reading**<br>
[Folder concept >](../basic_concepts/Folder_Concept/index.md)<br>
[Learning path course - Course editor >](../learningresources/Learning_path_course_Course_editor.md)

**youtube**<br>
[Subscriptions](<https://www.youtube.com/embed/h9gOqt7TR7Q>)

[To the top of the page ^](#folder)
