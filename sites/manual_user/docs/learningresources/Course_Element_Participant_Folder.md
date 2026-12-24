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

Participants see their own two folders, coaches the folders of their participants. If a deadline or a maximum number of documents applies to the submission, both are shown above the folders.

![A participant sees their return box and their drop box, above them the permitted number of documents and the end of the submission](assets/course_element_participant_folder_view_v1_en.png){ class="shadow lightbox" title="Course element Participant folder in the course view · 2026.12.24" }

Coaches open the folders in the course at the course element or in the [assessment tool](Assessment_tool_overview/index.md). If the submission is to be assessed with a score, use the course element ["Task"](Course_Element_Task/index.md).

## Tab "Folder settings" {: #tab-folder-settings}

In the course editor, in the "Folder settings" tab, you define which of the two folders exist and which rules apply to the submission. By default, both folders are activated, and participants may delete and overwrite their documents. If you only need the submission or only the return, remove the checkmark from the other folder. At least one folder stays activated.

If "Enable Participant Drop Box" is checked, three rules are available for the submission:

* **Enable overwrite/delete of uploaded documents**: Remove the checkmark if every submission is to be kept. Participants can then neither delete nor overwrite a submitted document.
* **Limit upload to time interval**: Participants submit their documents only within this period. Enter the date and time for "from" and "until"; both are mandatory. Outside the period, participants can only view and download their documents.
* **Limit number of uploadable documents**: Enter how many documents each person submits at most. Documents in subfolders count as well. Once the number is reached, the person cannot upload, create or copy any further documents. If deleting is allowed, deleting a document makes room again.

With "Save" you apply the settings. They take effect for participants as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.

![Drop box and return box are activated, submission is limited to a time frame and to three documents](assets/course_element_participant_folder_config_v1_en.png){ class="shadow lightbox" title="Folder settings tab in the course editor · 2026.12.24" }

Participants upload their documents or create them directly in OpenOlat. They create Word, Excel and PowerPoint files there if system administrators have enabled a document editor in the system administration: `Administration > External tools > Document editors`.

!!! warning "Attention"

    The storage space in the participant folder is limited. How much of it is used is shown below the folders. Participants see how large a single file may be when they upload it.

If the submission is to have several steps, for example assignment, feedback and revision with a deadline, use the course element ["Task"](Course_Element_Task/index.md).

## Tab "Template settings"

In the "Template settings" tab, subfolders can be created for both the drop box and the return box, creating a consistent folder structure for all participants. For example, a return box could include a subfolder for content feedback and one for supplementary files, or a drop box could reflect a certain desired structure for the submissions.

![The return box contains the subfolders "Feedback" and "Supplementary files", the drop box the subfolders "Draft" and "Final version"](assets/course_element_participant_folder_template_v2_en.png){ class="shadow lightbox" title="Template settings tab in the course editor · 2026.12.24" }

!!! warning "Attention"

    The subfolders created here cannot be renamed later. Only deleting and recreating them is possible. If someone tries to rename these subfolders in the course, copies of the subfolders with the new name are created.

## Tab "Badges"
If the owner has activated the awarding of badges under `Course > Administration > Settings > Tab "Assessment" > Section "Badges"`, the "Badges" tab is displayed in the course editor for this course element, and a specific badge can be created for this course element.

## Further information {: #further_information}

[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)<br>
[Course element "Task" >](Course_Element_Task/index.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Course element "Folder" >](Course_Element_Folder.md)<br>
[How do I set up document submission options? >](../../manual_how-to/document_upload/document_upload.md)

[To the top of the page ^](#participant_folder)
