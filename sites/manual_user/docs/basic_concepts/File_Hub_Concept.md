# File Hub Concept {: #file_hub_concept}



## What is the File Hub? [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #what}

If you need files from different courses and groups, you do not have to visit every folder separately. The File Hub is a global file browser in which all folders are listed that you have access to (course folders, group folders, archive folders, etc.).

![Six tiles of the storage locations below a search field](assets/file_hub_pers_menu_storage_locations_v3_de.png){ class="shadow lightbox" title="Start page of the File Hub" }


## Features of the File Hub [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #features}

* **Multi-file upload** via drag & drop
* If files are transferred to another location in the File Hub, they are copied in each case. <br>
(In contrast to the [Media Center](../personal_menu/Media_Center.md), where e.g. logos, terms and conditions, etc. are centrally managed, updated and made available to all authors. This is why the files are linked there.)
* Only folders to which the person currently logged in has access permissions are displayed in the File Hub.


## Structure [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #structure}

The File Hub arranges the storage locations in four branches: courses, groups, personal files and the document pool.

![Four branches of the File Hub: courses, groups, personal folder and document pool as an internal pool](assets/file_hub_concept_overview_v3_de.png){ class="shadow lightbox" title="Structure of the File Hub" }



## How do I open the File Hub? [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #open_file_hub}

### The File Hub in the personal menu [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #in_personal_menu}

The folders and files are displayed in the File Hub according to individual, personal permissions. This is why the File Hub is one of the user tools. You open it in the personal menu under:<br>
`Personal menu > User tools > File Hub`

![Arrow pointing to the profile picture at the top right, which opens the personal menu](assets/file_hub_pers_menu_open_v1_de.png){ class="shadow lightbox" title="Main navigation in the Courses site" }

![Entry File Hub highlighted under User tools, behind it the start page of the File Hub](assets/file_hub_pers_menu_marked_v3_de.png){ class="shadow lightbox" title="Opened personal menu" }



### The File Hub in other contexts [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #in_other_contexts}

The File Hub is displayed in many other places whenever a file is to be selected.<br>
To display the contents of a folder, you can find the File Hub, for example, in the course administration under `Course > Administration > Files`.



## Sources [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #sources}

### Document pool [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #document_pool}

The [Document pool](../../manual_admin/administration/Modules_Document_pool.md) is a document management system within OpenOlat.

* The documents contained therein can be provided with a taxonomy.
* Access to the document pool can be linked to competences.
* It can be shown as a [site](../area_modules/index.md) in the main navigation at the top. There it is visible to administrators, principals and people with a competence in the taxonomy of the document pool.
* However, the documents from the document pool cannot be integrated into a course.

In contrast to the File Hub, the document pool is a sub-area, a "partial container". It can be used, for example, to manage teaching materials that can be accessed depending on the assigned competence.

In contrast, the File Hub shows all folders and files that you have access to, including those in the [Document pool](../../manual_admin/administration/Modules_Document_pool.md).


### Groups {: #groups}

The [Group tools](../groups/Using_Group_Tools.md) also include folders that are only available to members of a specific group.
The group folders can also be accessed via File Hub, provided you have the necessary authorization (group membership).


### Course archive {: #course_archive}

In [course archives](../learningresources/Course_Archiving/index.md), participant data is stored separately from courses in zip files. The files and subfolders contained therein can be displayed in the File Hub.


### Courses [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #courses}

The files used in a course are located in a folder belonging to the course, the [storage folder](../learningresources/Storage_folder.md).<br>
Access can be found under `Course > Administration > Files`.

The [storage folder](../learningresources/Storage_folder.md) is course-specific. In order to also be able to use files that are used several times in different courses, a [resource folder](../learningresources/Resource_Folder.md) can also be included in the course.


### Personal files [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #personal_files}

Only folders to which the person logged in has access authorization are displayed in the File Hub. Therefore, for example, the [personal files](../personal_menu/File_Hub.md#personal_files) can also be accessed via File Hub. (The files there can only be viewed by the person who is currently logged in.)


### Resource folder {: #resource_folder}

[Resource folders](../learningresources/Resource_Folder.md) serve as containers for files that are used multiple times across courses.

* They are considered learning resources and are therefore listed in the authoring area. They can also be created and edited there: `Authoring > Create`
* Resource folders can be maintained centrally in the authoring area. Resource folders have their own owners. (They can therefore also be maintained by someone other than the course owner who integrates the resource folder into a course.)
* The same resource folder can be included in different courses. If files are changed in the resource folder, they are changed in all courses.
* One resource folder can be integrated per course.
* Subfolders are possible within the resource folder.



## Setting up the access conditions [:octicons-tag-16:{ title="from Release 19.0 (OO-7485)" }](https://track.frentix.com/issue/OO-7485){:target="_blank"} {: #access_conditions}

As mentioned above, the File Hub only displays folders and files for which access permission has been granted. You grant the access permissions in the respective sources.

Example group folder<br>
The File Hub automatically recognizes whether you are a member of a group and which group folders are displayed in the File Hub. Anyone wishing to gain access to a group folder via File Hub must be a member of the relevant group (see Group management).

Example storage folder<br>
Files from the course elements of a course are stored in the storage folder of a course. By default, the "Files" menu option in the course administration is only displayed to course owners who can edit the course as authors. Accordingly, only storage folders for which you are the course owner or which have been shared by other course owners in the course settings are displayed in the File Hub.


## Further information {: #further_information}

**Mentioned on this page**<br>
[User tools: Media Center](../personal_menu/Media_Center.md)<br>
[Module Document pool](../../manual_admin/administration/Modules_Document_pool.md)<br>
[Sites and modules](../area_modules/index.md)<br>
[Group tools](../groups/Using_Group_Tools.md)<br>
[Course Administration: Archiving & Reporting](../learningresources/Course_Archiving/index.md)<br>
[Storage folder](../learningresources/Storage_folder.md)<br>
[Resource folder](../learningresources/Resource_Folder.md)<br>
[User tools: File Hub](../personal_menu/File_Hub.md)

**Further reading**<br>
[Folder concept](Folder_Concept/index.md)<br>
[Which folders can I use to provide documents?](../../manual_how-to/folders/folders.md)

[To the top of the page ^](#file_hub_concept)
