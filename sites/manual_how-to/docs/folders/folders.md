# Which folders can I use to provide documents? {: #folders}


??? abstract "Goal and content of this guide"

    Do you want to store documents in OpenOlat, or have them stored? This page shows you which folder you can use for which purpose.

??? abstract "Target audience"

    [x] Authors [x] Coaches  [ ] Participants

    [x] Beginners [x] Advanced users  [ ] Experts


??? abstract "Expected prior knowledge"

    * ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)



OpenOlat does not have "the one" folder, but rather about a dozen folder types for different purposes, from course material through submissions to cross-course file maintenance. This overview organizes them **from the author's perspective**:

- what each folder type is used for,
- where you set it up,
- who has access to it,
- and how you work with files in it.

At the end of this article you will find [decision aids](#decision_aid) and possible [stumbling blocks](#stumbling_stones).

---


## Folder types by context

Each folder type belongs to a context:

- **Personal:** Personal folder (containing a private and a public subfolder).
- **Course:** Storage folder · Course element "Folder" · Participant folder · Folder in the "Task" element · Coach folder · Course archive.
- **Group:** Group folder (access is bound to group membership)
- **Cross-course:** Resource folder (shared folder): maintain once, up to date everywhere.
- **System-wide:** Document pool (with taxonomy and competence control)


---

## At a glance: which folder for what?

| Folder | Purpose | Where to set up / open | Visible to | Upload by participants | Cross-course |
|--------|---------|------------------------|------------|------------------------|--------------|
| **Course element "Folder"** | Provide files for download; optional bulk upload | Course editor, "Folder" element | all participants | optional | no |
| **Participant folder** | Submission & return of files per participant | Course editor, "Participant folder" element | each participant only their own folder, plus the coaches | yes | no |
| **Folder in the "Task" element** | Files in the task workflow (submission, return, solution …) | Course editor, "Task"/"Group task" element | only within the element | yes | no |
| **Coach folder** | Storage area accessible only to coaches/owners | `Course > Administration > Settings > Options` | only coaches & owners | no | no |
| **Storage folder** | Background storage of all files used in the course | `Course > Administration > Files` | only course owners (participants only indirectly) | no | no |
| **Resource folder** | Central files for multiple courses (shared folder) | Authoring + `Course > Administration > Settings > Options` | depending on course/sharing permission | no | yes |
| **Group folder** | Shared file exchange within a group | `Group > Administration > Tools`, activate "Folder" | all group members | yes | bound to the group |
| **Personal folder** | Individual file storage (private / public) | `Personal menu > File Hub` | only the person themselves | not applicable | person-specific |
| **Document pool** | Document management with taxonomy & competences | System administration `Administration > Modules > Document pool` + File Hub | competence-/permission-controlled | not applicable | system-wide |
| **Course archive** | Archived course/participant data (ZIP) | `File Hub > Course archive` | course owners | not applicable | no |

[To the top of the page ^](#folders)

---


## Access paths {: #access_path}

You reach the folders from various places. Consider which way is useful for the planned folder content and your participants.

Course-specific access path:

- via opening a course element
- via the course administration (as an author or coach)
- via an icon in the toolbar

Cross-context access path, depending on permission:

- via the File Hub
- via WebDAV


### Opening a folder in the course

In the course, select a "Folder", "Participant folder" or Task course element.

### Opening a folder in the author or coach role

The Coach folder is found in the course administration, which is shown only to course owners and coaches: `Course > Administration > Coach files`. The Storage folder of the course is likewise located in the course administration under "Files": `Course > Administration > Files`

### Opening via an icon in the toolbar

Authors can switch on the tool "Documents" in the toolbar of the course. It opens a folder with documents for the course via an icon.

### Opening via the personal menu

The personal folder (with the private and public subfolders) is found in the personal menu.


### File Hub {: #file_hub}

*Global file browser*

Central entry point in the personal menu that lists all folders you are authorized for: course, group, archive and personal folders, resource folders and the document pool.

- **Open:** `Personal menu > File Hub`; also `Course > Administration > Files`.
- **Characteristic:** Files are **copied** when transferred (unlike the linking Media Center).
- **Visibility:** Only authorized folders; permission is granted in the source in each case.
- **Convenience:** Multi-file upload via drag & drop.

### WebDAV {: #webdav}

*Network drive access*

Mounts OpenOlat folders as a network drive on your own computer. This is ideal for transferring entire folder structures or many files at once.

- **Folders:** `coursefolders`, `groupfolders`, `home`, `sharedfolders`.
- **Access:** WebDAV link + username/email + (WebDAV) password.
- **WebDAV-capable:** Personal files, group, storage and "Folder" element folders, resource folders.
- **Limits:** the quota of the folder, see [Storage space (quota)](#quota); file names max. 100 characters long; avoid umlauts in folder names; > 50 MB is tricky under Windows.

[To the top of the page ^](#folders)

---


## Controls that are the same in all folders

Folders look the same and work the same everywhere in OpenOlat. You will find these features in the Storage folder, in course and group folders, in the Course archive, in the Library, Projects and further areas.

- **Two views:** Hierarchical with folders or files only; plus tile and table view with selectable columns. The bread-crumb navigation shows the current level.
- **Search:** By file name, description and creator in the current folder including subfolders (no full-text search within files).
- **File status:** "Currently being edited", "Locked" (set in the metadata) and the label "New" right after upload.
- **Actions:** In the 3-dot menu per file, among others download, rename, zip, move, copy, open the metadata and delete.
- **Drag & drop + multi-upload:** Drag several files at once with the mouse onto the target area.
- **Bulk actions:** Select multiple entries via checkboxes and process them together.
- **Create within the folder:** Documents (OnlyOffice: Word/Excel/PowerPoint, diagrams, whiteboard, HTML …), subfolders, video and audio recordings.
- **Metadata & licenses:** Description, lock, license details (e.g. Creative Commons), "Number of views" (counts downloads, not the display in the browser) and "External link to this resource" per file. The metadata can be edited by anyone who may upload and edit files in the folder. What exactly "Number of views" counts is described under [Metadata](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.md#metadata).
- **Trash can:** Deleted items go to the trash can; system administrators set the automatic deletion period.
- **Quota / storage limit:** Limit per file and per folder, see [Storage space (quota)](#quota). Also applies to WebDAV upload.

[To the top of the page ^](#folders)

---


## Storage space (quota) {: #quota}

Every folder into which files are uploaded is subject to a quota (per file and per folder). It also applies to WebDAV upload.

The **trash can contents** also count towards the quota. If storage space runs out, empty the trash can first.

If that is not enough, have the **available storage space adjusted**, for an entire role or for an individual person. System administrators change the default values for roles (e.g. all authors get more storage space) in the system administration under `Administration > Core configuration > Files and folders > Segment "Quotas"`. Administrators, user managers and role managers set the quota of an individual person (e.g. a particular person needs to store many videos) in the user management. Who changes the quota of which folder is described in the instruction [What measures can I take to reduce storage space consumption?](../reduce_storage_consumption/reduce_storage_consumption.md)

Use **resource folders** for files that are used multiple times instead of copying them into each course. This saves storage space and keeps content consistent.

[To the top of the page ^](#folders)

---


## Which folders are there?

See also [Folder concept >](../../manual_user/basic_concepts/Folder_Concept/index.md)

### 1. Course element "Folder"

*Course · Knowledge transfer*

The classic way to provide material for download (slides, scripts). Optionally collaborative too, with upload rights for participants.

- **Location:** "Folder configuration" tab: automatically generated folder under `_courseelementdata` or a folder from the storage or resource folder.
- **Permissions:** Default: owners and coaches may upload; extendable to groups or individuals.
- **Visible:** Content for all participants.
- **Extras:** Create documents, metadata/licenses, subscription, WebDAV link in the 3-dot menu.

More on the [Folder course element >](../../manual_user/learningresources/Course_Element_Folder.md)


### 2. Participant folder course element

*Course · Communication & collaboration*

1:1 file exchange between participants and coaches via two subfolders: a drop box and a return box. Participants see their own folder, coaches the folders of their participants. If the submission is to be assessed with a score, use the [course element "Task"](../../manual_user/learningresources/Course_Element_Task/index.md).

- **Set up:** In the course editor, "Folder settings" tab.
- **Options:** Block deletion/overwriting, submission time window, maximum number of documents.
- **Structure:** "Template settings" tab: uniform subfolders for all participants.
- **Note:** Decide on the final names of the template subfolders when you create them. For a different name, delete the subfolder and create it again.

More on the [Participant folder course element >](../../manual_user/learningresources/Course_Element_Participant_Folder.md)


### 3. Folders in the "Task" course element

*Course · Task workflow*

Within the "Task" and "Group task" elements, several folders are available for the workflow: task description, submitted, returned and revised documents as well as the sample solution. They are accessible only within the element.

- **Set up:** In the course editor, "Task" / "Group task" element.
- **When:** For more complex submission processes than with the Participant folder.

More on the [Task course element >](../../manual_user/learningresources/Course_Element_Task/index.md)<br>
More on the [Group task course element >](../../manual_user/learningresources/Course_Element_Grouptask.md)


### 4. Coach folder

*Course · internal only*

A folder exclusively for coaches and owners, e.g. for internal materials that should not be accessible to participants.

- **Set up:** `Course > Administration > Settings > Options`, section "Coach settings".
- **Source:** Existing subfolder from the storage folder or new `_coachdocuments`.
- **Open:** `Course > Administration > Coach files` or via the File Hub.

More on the [Coach folder >](../../manual_user/learningresources/Course_Settings_Options.md#coach-settings)


### 5. Storage folder

*Course · foundation*

The central background storage of a course: this is where all files used in the course physically reside (HTML pages, graphics, materials of the folder elements). Participants access them only indirectly via published elements.

- **Open:** `Course > Administration > Files`
- **Auto folders:** `_courseelementdata`, `_sharedfolder`, `_documents`, `_coachdocuments`
- **Structure:** Subfolders can be created freely; structure them sensibly.
- **Note:** Quota per file and total, also applies to upload via WebDAV.

More on the [Storage folder >](../../manual_user/learningresources/Storage_folder.md)

### 6. Resource folder

*Cross-course · learning resource*

The only folder type that provides the same files across multiple courses. Maintain centrally once: changes take effect in all linked courses.

- **Create:** In the Authoring area as its own learning resource (with its own owners).
- **Embed:** `Course > Administration > Settings > Options`; max. 1 per course; appears as `_sharedfolder`.
- **Mode:** Read-only (only referenced) or without write protection. Without write protection, changes take effect across all courses.
- **Standalone:** Can also be used independently of a course via the "Sharing" tab.

More on the [Resource folder >](../../manual_user/learningresources/Resource_Folder.md)


### 7. Group folder

*Group · collaboration*

Shared folder for the members of a learning or working group to exchange documents, including subfolders. Access is strictly bound to group membership.

- **Activate:** Group coaches enable the "Folder" tool.
- **Access:** All group members; also via the File Hub, if a member.
- **Extras:** Subscribable; quota adjustable per group.

More on the [Group folder >](../../manual_user/groups/Using_Group_Tools.md)


### 8. Personal folder

*Personal · per person*

The individual file storage of each person, independent of courses. Divided into a private and a public subfolder (the latter viewable via the business card).

- **Open:** `Personal menu > File Hub`
- **Subfolders:** `private` (only me) · `public` (readable via the business card).

You can find the personal folder in the [personal menu >](../../manual_user/personal_menu/index.md) in the [File Hub >](../../manual_user/personal_menu/File_Hub.md).

### 9. Document pool

*System-wide · managed*

Not a pure file storage but a document management system: documents are tagged with taxonomy/metadata, and access can be bound to competences. Documents cannot be embedded directly into a course.

- **Visible:** In the File Hub as a folder; optionally as a [site](../../manual_user/area_modules/index.md) in the main navigation.
- **Access:** Competence-/permission-controlled; WebDAV possible.

More on the [Document pool >](../../manual_admin/administration/Modules_Document_pool.md)


### 10. Course archive

*Course · archive*

When archiving an entire course or individual elements, the data is stored as a ZIP in the "Course archive" folder. Contents can be displayed in the File Hub.

- **Open:** `File Hub > Course archive`
- **Content:** Participant data kept separately from the course, stored as a ZIP.

More on the [Course archiving >](../../manual_user/learningresources/Course_Archiving/index.md#where-can-i-find-course-archive-files)

[To the top of the page ^](#folders)

---


## Decision aid {: #decision_aid}

| I want to … | I use … |
|-------------|---------|
| Provide material for download | **→ Course element "Folder"** |
| Collect submissions and return them individually | **→ Participant folder course element** (if complex: "Task" course element) |
| Jointly maintain files used in multiple courses | **→ Resource folder** |
| As an author, manage all files used in a course | **→ Storage folder** |
| Store internal materials only for coaches | **→ Coach folder** |
| Exchange files jointly within a group | **→ Group folder** |
| Store my own files independently of a course | **→ Personal folder** |
| Upload large amounts / entire folder trees | **→ WebDAV** |
| Get an overview of all my folders in one place | **→ File Hub** |


[To the top of the page ^](#folders)

---


## Stumbling blocks {: #stumbling_stones}

* Subfolders within a folder element exist only there (within that course element). Keep this in mind when building similar structures.

* If further Folder course elements are inserted below a Folder course element in the course menu, these subfolders are not displayed within the parent folder. This is because the separate Folder course elements do not communicate with one another.

* There is no WebDAV access to subfolders within a Folder course element.

* The trash can contents also count towards the quota.

* Do not confuse the course element "Structure" with the course element "Folder".

[To the top of the page ^](#folders)

---

## Inserting files {: #insert_files}

Once the desired folders exist, you can do the following there:

- upload documents
- create documents directly in the folder
- transfer documents via WebDAV

Which people (OpenOlat roles) may upload or create documents in which folder depends on the respective configurations (permissions granted) by authors or administrators.

Which document formats can be created directly depends on which tools are installed, for example whether licenses for Microsoft Word and Excel are available for use in OpenOlat. If necessary, contact your system administrators.

Also remember that the size of individual files and the total storage of a folder are set by quotas.

[To the top of the page ^](#folders)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[Files in folders >](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.md)<br>
[What measures can I take to reduce storage space consumption? >](../reduce_storage_consumption/reduce_storage_consumption.md)<br>
[Folder concept >](../../manual_user/basic_concepts/Folder_Concept/index.md)<br>
[Course Element "Folder" >](../../manual_user/learningresources/Course_Element_Folder.md)<br>
[Course Element "Participant folder" >](../../manual_user/learningresources/Course_Element_Participant_Folder.md)<br>
[Course Element "Task" >](../../manual_user/learningresources/Course_Element_Task/index.md)<br>
[Course Element "Group task" >](../../manual_user/learningresources/Course_Element_Grouptask.md)<br>
[Course Settings - Tab Options >](../../manual_user/learningresources/Course_Settings_Options.md)<br>
[Storage folder >](../../manual_user/learningresources/Storage_folder.md)<br>
[Resource folder >](../../manual_user/learningresources/Resource_Folder.md)<br>
[Group tools >](../../manual_user/groups/Using_Group_Tools.md)<br>
[Personal menu >](../../manual_user/personal_menu/index.md)<br>
[User tools: File Hub >](../../manual_user/personal_menu/File_Hub.md)<br>
[Sites and modules >](../../manual_user/area_modules/index.md)<br>
[Module Document pool >](../../manual_admin/administration/Modules_Document_pool.md)<br>
[Course Administration: Archiving & Reporting >](../../manual_user/learningresources/Course_Archiving/index.md)

**Further reading**<br>
[File Hub Concept >](../../manual_user/basic_concepts/File_Hub_Concept.md)<br>
[Using WebDAV >](../../manual_user/basic_concepts/Using_WebDAV.md)<br>
[How can I transfer files using WebDAV? >](../webdav/webdav.md)

[To the top of the page ^](#folders)
