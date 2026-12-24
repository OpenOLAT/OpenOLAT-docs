# Files and folders {: #files_and_folders}

![Selected entry Files and folders in the Core configuration menu of the system administration, between E-mail and WebDAV](assets/core_config_files_and_folders_v3_en.png){ width="196" class="aside-right lightbox" }

You will find the general settings for files and folders in the system administration under:<br>
`Administration > Core configuration > Files and folders`

Above the view there are five buttons side by side, the segments. The active segment is highlighted, a click on another one switches the view below:

* [Overview](#files_and_folders_overview)<br>with key figures on files, versions, deleted files and thumbnails
* [Configuration](#files_and_folders_configuration) for settings about
    * [Versioning](#files_and_folders_configuration_versions)
    * [License](#files_and_folders_configuration_license)
    * the [period after which files in the trash are finally deleted](#files_and_folders_configuration_trash)
* [Quotas](#files_and_folders_quotas)<br>to define the storage space for all folders
* [Large files](#files_and_folders_large_files)<br>to find particularly large files that burden the quota
* [Trash](#files_and_folders_trash)<br>to view the contents of the trash

---

## Overview [:octicons-tag-16:{ title="from Release 14.2 (OO-4375)" }](https://track.frentix.com/issue/OO-4375) {: #files_and_folders_overview}

In the segment "Overview", system administrators get a quick overall view of the number and size of OpenOlat files, versions, deleted files and thumbnails.

From the overview, links lead directly to the corresponding views: "Show large files", "Show trash" and "Show version settings". With "Reset thumbnails", OpenOlat deletes all existing thumbnails after a confirmation. OpenOlat creates them again as soon as a folder displays them. The "Recalculate" button determines the key figures anew.

[To the top of the page ^](#files_and_folders)


## Configuration {: #files_and_folders_configuration}


### Versioning {: #files_and_folders_configuration_versions}


If versioning is enabled, OpenOlat creates a new version (also called revision) when a file is overwritten. Older versions of a document can be downloaded and restored if necessary. If the versioning function is enabled, files can also be locked, e.g. if a person is working on a document and wants to prevent another person from creating a new version in the meantime.

Versioning is available in all folders of the system: "Personal files", group folders, course folders, resource folders and course elements "Folder".

In the "Versioning" section, you switch the function on or off with the "Versioning enabled" toggle. The "Number of versions" selection list, the "Versions size" information with the storage space of all versions and the "Cleanup limit exceeding versions" button only appear when versioning is enabled. In the "Number of versions" selection list, you define the maximum number of versions for a file; the value "Unlimited" removes the limit.

**Button "Cleanup limit exceeding versions"**<br>
If you lower the number of versions, for example from 5 to 2, a file with 5 versions has 3 surplus versions. OpenOlat deletes the surplus versions of a file as soon as a new version of this file is created. To delete the surplus versions of all files immediately, click on "Cleanup limit exceeding versions" and confirm the prompt. Afterwards, these versions can no longer be restored.

### License {: #files_and_folders_configuration_license}

If licenses are enabled for folders (see [Licenses](Licenses.md#licences_activation)), the checkbox "Force license check on new files" in the "License" section determines whether new files in a folder need a license. If it is missing when a file is uploaded or copied, OpenOlat asks in a dialog for the "License", for example CC BY-NC-ND, and for the "Licensor".


### Trash {: #files_and_folders_configuration_trash}

In the "Trash" section, the field "Delete from trash after x days" determines after which time the files in the trash are permanently deleted.

You can see the current contents of the trash in the segment "Trash".

[To the top of the page ^](#files_and_folders)



## Quotas {: #files_and_folders_quotas}

To keep the storage space of the instance plannable, as a system administrator you define in the segment "Quotas" how much storage the folders and the Media Center may occupy at most. Each quota has two values: "Quota (KB)" limits the whole folder, "Upload limit (KB)" a single uploaded file.

You decide how much space a folder receives. You set the values system-wide for one type of folder, by the person's role for the personal files and the Media Center, or individually for one person, one group or one specific folder.

With the "Add quota" button you create a quota, with the "Edit" and "Delete" actions in the table you adjust or remove it. Here you also change the default values whose path starts with "::DEFAULT::".

The following default values apply system-wide:

System-wide quotas | Scope
---------|----------
::DEFAULT::BLOGSPODCASTS | Learning resources Blog and Podcast
::DEFAULT::COACHFOLDER | Coach folder in the course
::DEFAULT::COMMENTS | Files attached to comments ("Attach file" button) [:octicons-tag-16:{ title="from Release 19.0.4 (OO-7759)" }](https://track.frentix.com/issue/OO-7759)
::DEFAULT::COURSEDOCUMENTS | Course tool "Documents" (Course menu)
::DEFAULT::COURSEFOLDERS | Storage folder of the course and Resource folder (Shared folder)
::DEFAULT::GROUPS | Folders in groups
::DEFAULT::NODEFOLDERS | Course element "Folder"
::DEFAULT::NODEPARTFOLDERS | Course element "Participant folder"
::DEFAULT::POWERUSERS | "Personal files" and Media Center of authors, learning resource managers and administrators
::DEFAULT::REPOSITORY | Learning resources like content package or tests
::DEFAULT::USERS | "Personal files" and Media Center of all other users

In the "Add quota" and "Edit quota" dialogs, the "Default quotas" list shows the values "::DEFAULT::USERS" and "::DEFAULT::POWERUSERS" as "Normal users" and "Power user (authors)".

Individual quotas override the default value and apply, for example, only to a very specific course folder or to the personal files of a very specific person. You create an individual quota with the "Add quota" button and enter the path of the folder in the "Path" field.

Specific Quotas | Scope
---------|----------
/course/101032323838456/coursefolder | Storage folder of a specific course
/cts/folders/BusinessGroup/414156565 | Folder in a specific group
/homes/mmusterfrau | "Personal files" of the person with the username mmusterfrau
/HomeSite/"Identity"/MediaCenter/0/My/0 | Media Center of a specific person

"::DEFAULT::USERS" and "::DEFAULT::POWERUSERS" apply to both the personal files and the Media Center of a person. Whoever increases one of these values gives all persons to whom it applies more space in both. If only a single person is to receive more space in the Media Center, set an individual quota for this person. It applies to the Media Center of this person alone. [:octicons-tag-16:{ title="from Release 18.1 (OO-7024)" }](https://track.frentix.com/issue/OO-7024)

![Two ways to more space in the Media Center, for one person or for everyone in a role, with location and effect](assets/media_center_quota_ways_v1_en.svg){ class="shadow lightbox" title="More storage space in the Media Center" }

The easiest way to create the quotas for the personal files and the Media Center of a person is in the user management, in the "Quota" tab of their account. There, OpenOlat inserts the path itself, see [Manage user settings](../usermanagement/Configure_User.md#quota).

If you enter the path of the Media Center yourself in the segment "Quotas", you need the identity of the person: the number that OpenOlat permanently assigns to each account. The path of the personal files contains the username (`/homes/mmusterfrau`), the path of the Media Center contains the identity, for example `/HomeSite/1212022784/MediaCenter/0/My/0`. You find the number in the user management:<br>
`User management > "Name of the person"`<br>
On the "Manage user settings" page, it is shown in the table at the top, in the first row "Identity".

![Field Path with the Media Center path of a person highlighted, below it Quota (KB), Upload limit (KB) and the list Default quotas](assets/core_config_files_and_folders_quota_add_v1_en.png){ class="shadow lightbox" title="Dialog Add quota in the segment Quotas" }

[To the top of the page ^](#files_and_folders)




## Large files {: #files_and_folders_large_files}

In the segment "Large files", system administrators search specifically for large files and see where they are stored and who stored them.

The search mask combines time, quantity and status filters:

* "File newer than" and "File older than" for the creation date
* "Edited newer than" and "Edited older than" for the last change
* "Locked newer than" and "Locked older than" for the time of locking
* "Revision count min", "Minimum number of downloads" and "Size min (MB)" as lower limits
* "Results max" for the length of the result list
* "Trashed", "Revision" and "Locked", each with a selection that shows only files with or without this state, or all files with "Both"

The "Search" button creates the result list, "Reset" clears the filters.

![Search mask with filters by date, revisions, minimum number of downloads and minimum size, below it the result list with name, size and context](assets/core_config_files_and_folders_tab_large_files_screen_v2_en.png){ class="shadow lightbox" title="Segment Large files under Files and folders · 2026.10.07" }

The result list shows the name, size and context of each file. A click on the context shows the path, even if it says "Unknown" because OpenOlat cannot assign the location. The column "Author", which you show via the gear icon of the table, tells you who stored the file. In the last column, the action "Send mail" opens a dialog with a pre-formulated message to the person who stored the file. The message asks to check the file and to remove it if it is no longer needed.

With the "Clean up metadata" button, OpenOlat compares the files in the file system with the metadata in the OpenOlat database. Metadata is the information OpenOlat stores for each file, for example title, license and number of downloads. If a file is missing in the file system and has no versions, OpenOlat deletes its metadata together with its thumbnails. The comparison starts after a confirmation and can take several minutes.

[To the top of the page ^](#files_and_folders)


## Trash [:octicons-tag-16:{ title="from Release 19.0 (OO-7541)" }](https://track.frentix.com/issue/OO-7541) {: #files_and_folders_trash}

All deleted files in the instance are first moved to the trash. They are automatically deleted there after a certain period of time or can be specifically selected by system administrators and permanently deleted immediately.

Files in the trash of a folder are restored by anyone who may delete in this folder. These persons see all deleted entries of the folder in its trash, not only their own. How this works is described under [Trash](../../manual_user/basic_concepts/Folder_Concept/Folder_Trash.md).

You define in the segment "Configuration" how long deleted files remain in the trash.

![Field Delete from trash after x days with the value 180](assets/core_config_files_and_folders_tab_configuration_trash_v1_en.png){ class="shadow lightbox" title="Segment Configuration under Files and folders" }

[To the top of the page ^](#files_and_folders)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Licenses >](Licenses.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[Trash >](../../manual_user/basic_concepts/Folder_Concept/Folder_Trash.md)

**Further reading**<br>
[Media Center Concept >](../../manual_user/basic_concepts/Media_Center_Concept/index.md)<br>
[User tools: File Hub >](../../manual_user/personal_menu/File_Hub.md)<br>
[What measures can I take to reduce storage space consumption? >](../../manual_how-to/reduce_storage_consumption/reduce_storage_consumption.md)

[To the top of the page ^](#files_and_folders)
