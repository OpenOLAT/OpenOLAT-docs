# Resource folder {: #resource_folder}

With a resource folder, you store files in one place and use them in several courses, in addition to the files of the individual course. In OpenOlat, resource folders are learning resources that you create in the authoring area and use standalone or linked to courses.

## Profile

Name | Resource folder
---------|----------
Icon | :o_icon_o_FileResource-SHAREDFOLDER_icon:
Available since | Release 7.1 or earlier
Purpose | Store files centrally and use them in several courses
In the course | `Course > Administration > Settings > Options`, one resource folder per course

## Using a resource folder in a course

A resource folder comes into the course via the course settings. You then show its files, for example content, information and graphics, in course elements such as "Folder" or "HTML page".

As a course owner, you link the resource folder to the course in the course settings: under `Course > Administration > Settings > Options`, click "Select resource folder". The dialog "Select resource folder" opens. It first shows the view "My resource folders" with all resource folders you own. Click the row of a resource folder and then "Select". Which resource folders the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource). The title of the resource folder then appears under "Selected resource folder", and with "Save" you apply the selection. You link one resource folder per course.

With the checkbox "Read only", you define whether the files of the resource folder can only be read in the course or also changed. As soon as you select a resource folder, the checkbox is set. Persons who manage the resource folder clear the checkbox: its owners, learning resource managers and administrators.

![Course settings, tab "Options": the selected resource folder appears under "Selected resource folder", and with "Read only" you define whether its files can only be read in the course](assets/resource_folder_select_v3_en.png){ class="shadow lightbox" title="Options tab in the course settings · 2026.12.17" }

- **Read only**: In the course, you only read the files of the resource folder. This way the files stay the same for all linked courses.
- **Without write protection**: Course owners change and delete files or add new ones, under `Course > Administration > Files` in the folder "_sharedfolder". These changes apply directly in the resource folder and therefore in all linked courses, even if the persons involved are not owners of the resource folder.

Therefore, consider carefully whether you remove the write protection.

### Files of the resource folder in the course {: #files_in_course}

If a resource folder is linked to the course, it appears under `Course > Administration > Files` as the folder "_sharedfolder" with all files of the resource folder.

![Files page of a course: under "Storage locations", the folder "_sharedfolder" next to the "Storage folder" holds the files of the linked resource folder](assets/resource_folder_sharedfolder_v1_en.png){ class="shadow lightbox" title="Files page of a course · 2026.11.18" }

![File list in the "_sharedfolder" folder: the files of the linked resource folder, ready for use in the course](assets/resource_folder_sharedfolder_files_v1_en.png){ class="shadow lightbox" title="Folder _sharedfolder on the Files page of a course · 2026.11.18" }

### Accessing the files

If the resource folder is linked to the course, you use its files in the course elements like the files of the storage folder. With the ["Folder" course element](Course_Element_Folder.md), you show participants a folder from the resource folder directly in the course.

For example, you use central files for a consistent course layout, provide documents via the "Document" course element or embed images in the "HTML page" course element. Wherever you select files from the storage folder in the course, the folder "_sharedfolder" with the files of the linked resource folder is also available next to it.

In the ["Page" course element](Course_Element_Page.md), images come from the [Media Center](../personal_menu/Media_Center.md): with `Add content > Image` you select an image from your Media Center or upload a new one with "Add image". To use an image from the resource folder there, upload the file. OpenOlat stores it in the Media Center, where it is then also available for further pages.

## Using it independently of a course

To use the resource folder standalone, select the usage "Standalone" under `Resource folder > Administration > Settings > Share` and set up an offer, for example an offer for guests or a booking with an access code. In addition, set the resource folder to the status "Published". This is not necessary when linked to a course.

For more information, see the page [Access configuration](../learningresources/Access_configuration.md).

!!! note "Note"

    Another way to use it independently is [WebDAV](../basic_concepts/Using_WebDAV.md). In the WebDAV view, in addition to courses and groups, the resource folders appear in the folder "sharedfolders": for editing those of which you are an owner or coach, read-only those of which you are a participant.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Course Element "Folder" >](Course_Element_Folder.md)<br>
[Course Element "Page" >](Course_Element_Page.md)<br>
[User tools: Media Center >](../personal_menu/Media_Center.md)<br>
[Access configuration >](../learningresources/Access_configuration.md)<br>
[Using WebDAV >](../basic_concepts/Using_WebDAV.md)

**Further reading**<br>
[Course Settings - Tab Options >](Course_Settings_Options.md)<br>
[How can I use the same files in several courses? >](../../manual_how-to/multiple_use/multiple_use.md)<br>
[Storage folder >](Storage_folder.md)

[To the top of the page ^](#resource_folder)
