# View folders {: #folder_view}

In a folder with many files and subfolders, you keep track when you know what the buttons above the file list show. This page explains how you switch between the folder and files view, how you recognise where you are, how you display the list, find files and recognise locked files. An overview of all buttons is given on the page [Folder concept](index.md).


## Choose the folder or files view [:octicons-tag-16:{ title="from Release 19.0 (OO-7490)" }](https://track.frentix.com/issue/OO-7490){:target="_blank"} {: #view}

At the top left of the folder, the buttons "Folder" and "Files" switch between two views:

- **Folder** shows what is in the open folder: subfolders and files. Click a subfolder to open it.
- **Files** shows all files of the folder at once, from the top level and from all subfolders, without the folder structure. This way you find a file without knowing which subfolder it is in.

OpenOlat shows the button "Files" only in folders whose subfolders it can search all at once. If a folder combines several storage locations on one level, for example "Personal files" or "Courses" in the File Hub, the button is missing, and you open the subfolders one by one in the folder view. In the storage folder of a course, OpenOlat shows the button.

In the files view, the tabs "From me" and "For me" narrow down the display: "From me" shows the files you uploaded or created yourself, "For me" the files of everyone else. "All" removes the restriction again. To [move or copy](Folder_Files.md#bulk_actions) several files at once, use the folder view.

=== "Folder view"

    ![Marked button Folder, the list shows subfolders and files with type, size and file status, course element Folder in the course](../assets/folder_concept_view_folder_v2_en.png){ class="shadow lightbox" title="Course element Folder in the course · 2026.11.03" }

=== "Files view"

    ![Marked button Files and marked filter tabs All, From me and For me, the list shows all files of the subfolders without folder structure, course element Folder in the course](../assets/folder_concept_view_files_v2_en.png){ class="shadow lightbox" title="Course element Folder in the course · 2026.11.03" }

In the folder view, the [bread-crumb navigation](../../learningresources/Design_possibilities_of_courses_and_course_elements.md#tab-layout) below the buttons shows which folder you are in. Click a folder name in the bread-crumb navigation to go directly to that level.


## Tile or table view {: #display}

How much you see about each file, you choose on the right above the list with two icons. To the left of them is the sort button. Its left part shows how the list is sorted, for example by "Title", and a click on it reverses the direction. Its right part opens the menu with all sort criteria, see [Working with tables](../Table_Concept.md#sorting). The left icon with the four squares opens the tile view (on hover "List view"). It is preset and shows each file as a tile with a preview image or icon. The 3-dot menu of a tile is below the preview image, to the right of the title. The tile view shows no checkboxes for selecting; for [mass actions](Folder_Files.md#bulk_actions), switch to the table view. The right icon opens the table view (on hover "Table view"). It shows the entries in columns, for example with type, size and "File status". Which columns appear, you choose in the table view using the gear. OpenOlat remembers your choice.


## Search [:octicons-tag-16:{ title="from Release 19.0 (OO-7552)" }](https://track.frentix.com/issue/OO-7552){:target="_blank"} {: #search}

The search function in folders searches for

* file names,
* description and
* creator

in the current folder and its subfolders. It is not a full-text search, i.e. no search within Word files, for example.


## File status [:octicons-tag-16:{ title="from Release 19.0 (OO-7492)" }](https://track.frentix.com/issue/OO-7492){:target="_blank"} {: #status}

Whether someone is currently editing a file or whether it is locked, you see in the table view in the column "File status". If the column is not visible, show it in the table view using the gear.

If someone is currently editing a file, it has the status "Currently being edited".

You set the status "Locked" in the [metadata](Folder_Files.md#metadata). You open the metadata in the 3-dot menu at the end of a line with "Metadata". Anyone who may upload and edit files in the folder can edit them. Anyone who may only read in the folder sees them in a read-only view.

A newly uploaded file first has the label "New". This way you find it again immediately, for example to move or copy it. Only the person who uploaded the file sees the label. It disappears as soon as this person has left the folder once.


## Further information {: #further_information}

**Mentioned on this page**<br>
[Folder concept >](index.md)<br>
[Files in folders >](Folder_Files.md)<br>
[Design possibilities of courses and course elements >](../../learningresources/Design_possibilities_of_courses_and_course_elements.md)<br>
[Working with tables >](../Table_Concept.md)

**Further reading**<br>
[Trash >](Folder_Trash.md)<br>
[Folder types >](Folder_Types.md)<br>
[Search in the File Hub >](../Search_in_FileHub.md)<br>
[General information on the search >](../Search_General/index.md)

[To the top of the page ^](#folder_view)
