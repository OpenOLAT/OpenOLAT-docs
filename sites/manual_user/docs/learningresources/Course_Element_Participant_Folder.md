#  Course Element "Participant folder" {: #participant_folder}

## Profile

Name | Participant folder
---------|----------
Icon | :o_icon_o_pf_icon:
Available since | updated in release 18.0
Functional group | [Communication and collaboration](Course_Elements/Communication_and_Collaboration/index.md)
Purpose | File exchange between participants and coaches (per participant a drop box and a return box)
Assessable | no
Specialty / Note |



With the course element "Participant folder", participants and coaches exchange files. Each participant has two folders of their own for this:

* **Participant drop box:** Here the person submits files to their coaches.
* **Coach return box:** Here the coaches place files for the person. With "Bulk upload", they return a file to all selected participants at once.

Participants see their own two folders, coaches the folders of their participants.

Coaches open the folders in the course at the course element or in the [assessment tool](Assessment_tool_overview/index.md). If the submission is to be assessed with a score, use the course element ["Task"](Course_Element_Task/index.md).

## Tab "Folder settings" {: #tab-folder-settings}

In the course editor, the "Folder settings" tab is used to configure the drop box and the return box. By default, both folders are activated, and participants are permitted to delete and overwrite files.

!["Folder settings" tab: activate the drop box and return box, allow deleting and overwriting, limit the time frame and number of documents](assets/course_element_participant_folder_settings_v1_de.png){ class="shadow lightbox" title="Folder settings tab in the course editor" }

If the participant drop box is activated, participants can upload files or create them directly in OpenOlat. If system administrators have activated further document editors in the system administration, it is also possible to create further file formats such as Word, Excel or PowerPoint files.

Further configurations can also be made for the participant drop box. For example, deleting and overwriting can be deactivated. This means that participants can no longer delete documents once they have uploaded or created them. All documents then stay in the drop box. A time frame can also be defined for submission. Submission is only possible within this time frame. Outside this time frame, documents can only be downloaded.

In addition, the number of documents that can be submitted can be limited. Once this number is reached, no writing tools are available any more. This means that documents can no longer be moved, copied, zipped or unzipped. However, they can still be deleted. If desired, only the drop box or only the return box can be activated.


!!! warning "Attention"

    As for all upload areas, there is a storage limit for the participant folder. The limits set by the administrator for the file upload and for the entire folder are displayed when you try to upload a file.

A similar configuration for submitting and returning files via coaches can also be implemented with the course element ["Task"](Course_Element_Task/index.md), except that the possibilities of the task element are considerably more comprehensive and complex.

## Tab "Template settings"

In the "Template settings" tab, subfolders can be created for both the drop box and the return box, creating a consistent folder structure for all participants. For example, a return box could include a subfolder for content feedback and one for supplementary files, or a drop box could reflect a certain desired structure for the submissions.

!["Template settings" tab with subfolders for the drop box and return box](assets/course_element_participant_folder_template_v1_de.png){ class="shadow lightbox" title="Template settings tab in the course editor" }

!!! warning "Attention"

    The subfolders created here cannot be renamed later. Only deleting and recreating them is possible. If someone tries to rename these subfolders in the course, copies of the subfolders with the new name are created.

## Tab "Badges"
If the owner has activated the awarding of badges under `Course > Administration > Settings > Tab "Assessment" > Section "Badges"`, the "Badges" tab is displayed in the course editor for this course element, and a specific badge can be created for this course element.

## Further information {: #further_information}

[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[Course element "Task" >](Course_Element_Task/index.md)

[To the top of the page ^](#participant_folder)
