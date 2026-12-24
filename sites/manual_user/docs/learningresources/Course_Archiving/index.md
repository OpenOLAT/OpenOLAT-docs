# Course Administration: Archiving & Reporting {: #course_archiving}

[:octicons-tag-16:{ title="from Release 19.0 (OO-7504)" }](https://track.frentix.com/issue/OO-7504){:target="_blank"}

## What is the course archive?

**Why is a course archive needed?**<br>
If, for example, the results of participants have to be kept for 10 years for legal reasons, the course itself can be deleted while the participant data is kept separately in a course archive.

**What does an archive file include?**<br>
You can create course archive files in the course administration as well as in the authoring area. A course archive file is a ZIP file and mainly contains Excel files that list the results of the course participants in tabular form. If the archiving includes other files, such as submissions, they are stored in subfolders of the ZIP file.

**Complete archive - partial archive**<br>
Partial archives can also be created on request, e.g. if only the results of a particular course element are to be archived. (E.g. the final test and practice tests should not be included in the archive).

Such a course archive must be distinguished from the [“Export content”](../Export_Content.md) option in the course administration.

| `Course > Administration > Export content` | `Course > Administration > Archiving & Reporting > Course archiving` | `Course > Administration > Archiving & Reporting > Reports` |
| ------------------------------------- | ------------------------------------- | -------------------------------------|
| Archive course structure and archive | Archive participant results   | Report with statistical analysis for a specific course element |
| Empty course without participant data      | pure participant data for documentation (proof)| Report Excel contains more than the participant data in the Excel of the course archive |
| for transfer to another LMS        | not re-importable     | Report for certain modules, e.g. forum, as well as the memberships of the course |
| especially html and xml-files                | especially Excel-files                         |Course element-specific Excel files |

The menu item "Archiving & Reporting" is visible to the owners of the course as well as to administrators and learning resource managers of the organisation the course belongs to. You give other persons access with the right "Archive tool" in the ["Rights" section of the members management](../Members_management.md#right_archiving).

If you delete a course, OpenOlat automatically saves all course data (not the course elements) in your [personal files](../../personal_menu/File_Hub.md). This archive does not contain the file "Memberships". If you want to keep a record of who had which role in the course, create a complete archive before deleting or download the file under "Reports", see [Memberships](#memberships).

## Where can I find course archive files?

In the top button line of the authoring area, you will find an icon with 3 dots on the far right. A click on it opens a menu with the entry "Course archive". The page "Course archive" lists the archives of your courses, and you download them there. Each archive is only available for a certain period of time (default setting 10 days), after which OpenOlat deletes it.

![Finding the course archive: in the authoring area the open 3-dot menu on the far right of the top button row with the entry Course archive highlighted](../assets/course_archiving_open_v1_en.png){ class="shadow lightbox" title="Top button row in the authoring area · 2026.10.22" }


!!! info "Important"

    Which archives the page "Course archive" shows depends on your role:

    * **Authors** see the archives of the courses they own, even if another person created the archive. Archives that are only intended for administrative roles are missing from their list.
    * **Administrators and learning resource managers** see two buttons side by side above the list: the segments "Course archives" and "Course archive management". The active segment is highlighted, and a click on the other one switches the view below. "Course archives" shows the archives they have created themselves and the archives of the courses they own. ["Course archive management"](#course-archive-management) shows the archives of all courses.

You filter the list of course archives with "All archives", "Complete archives" and "Partial archives". Each archive created offers the buttons "Info", "Copy to", "Delete" and "Download". "Info" shows the metadata of the archive. With "Copy to", you place a copy of the ZIP file in a folder in the [File Hub](../../personal_menu/File_Hub.md).

![All your course archives at a glance: highlighted segments Course archives and Course archive management above the list of ZIP files with Info, Copy to, Delete and Download](../assets/course_archiving_all_v1_en.png){ class="shadow lightbox" title="Course archive page in the authoring area · 2026.10.23" }


## Create course archive

### Archive a single course

* Open the authoring area
* Select the desired course
* In the "Administration" menu of the course, click "Archiving & Reporting": `Course > Administration > Archiving & Reporting`.
* Then, select one of the two buttons "Create archive" in the "Course archiving" area.

![Finding Archiving & Reporting: in the open Administration menu of a course the entry Archiving & Reporting is highlighted](../assets/course_archiving_create_single_v2_en.png){ class="shadow lightbox" title="Administration menu of a course · 2026.10.22" }

![Starting an archive: on the left the highlighted menu entry Course archiving, on the right the highlighted Create archive buttons above and inside the empty archive list](../assets/course_archiving_create_single2_v2_en.png){ class="shadow lightbox" title="Course archiving under Archiving & Reporting · 2026.10.22" }


### Create a partial archive {: #partial_archive}

You need a partial archive if only part of the course data is to be kept, for example the results of a single course element. When you create an archive in the course administration under `Course > Administration > Archiving & Reporting > Course archiving` with "Create archive", a wizard guides you step by step through the archiving. It first asks for the archive type: "Complete archive" or "Partial archive". The steps that follow depend on the archive type:

* **Complete archive**: "Settings" and "Overview". The wizard shows the step "Settings" only to administrators and learning resource managers of the course's organisation, or if the course contains a test. Otherwise "Overview" follows directly.
* **Partial archive**: "Select course elements", "Settings", "Other objects" and "Overview". Here the wizard shows the step "Settings" only if you select a test as a course element.

![Choosing the archive type: wizard step Archive type with Complete archive selected next to Partial archive, at the top the steps Settings and Overview follow in this view](../assets/course_archiving_create_partial_v1_en.png){ class="shadow lightbox" title="Archive course dialog · 2026.10.22" }

For a partial archive, you first select the course elements. In the wizard step "Other objects", you define under "Other archive objects" what is added to the archive: "Memberships", "Log files", "Course results" and "Course chat". All four checkboxes are preselected. A complete archive always contains the file "Memberships", in the ZIP file as `course_memberships.xlsx`. What the file shows is described under [Memberships](#memberships).

!!! tip "Tip"

    If administrators or learning resource managers create a complete archive, they can decide in the wizard step "Settings" under "Log files of participants" whether participants appear "Anonymised" or "Personalised" in the log files. (Depending on data protection requirements.) Afterwards, only administrators and learning resource managers see archives with personalised log files. Course owners see them neither in the course nor in the authoring area under "Course archive".

### Archive multiple courses in the authoring area

* Open the authoring area
* Select all the courses you want to archive in the 1st column
* As soon as at least one course is selected, a button line appears above the list
* Select the “Archive course” button

![Archiving several courses at once: two selected courses in the first column, above them the button row with Archive course highlighted](../assets/course_archiving_create_multiple_v1_en.png){ class="shadow lightbox" title="Course list in the authoring area · 2026.10.22" }

!!! info "Important"

    If several archives are created with this bulk action, only complete archives can be created, not partial archives.

As in the course, each of these complete archives also contains the file "Memberships".

## Course archive management

Administrators and learning resource managers manage the archives of all courses on the page "Course archive" in the segment "Course archive management".

* You filter the list with the tabs "All", "Complete archives", "Partial archives", "Ongoing archiving" and "Only for administrative roles".
* Under the icon with the 3 dots at the end of a line, you find "Show metadata", "Download" and "Delete".

![Managing the archives of all authors: highlighted are the segment Course archive management, the filter tabs and the open 3-dot menu of a row with Show metadata, Download and Delete](../assets/course_archiving_management_v1_en.png){ class="shadow lightbox" title="Course archive management segment on the Course archive page · 2026.10.23" }


## What is archived from the individual elements?

### Surveys

You archive [surveys](../Course_Element_Survey.md) under "Course archiving": a complete archive contains all surveys of the course. For a [partial archive](#partial_archive), you select them in the step "Select course elements".

### Tests

You also archive [tests](../Course_Element_Test/index.md) under "Course archiving": a complete archive contains all tests of the course. For a [partial archive](#partial_archive), you select them in the step "Select course elements". Course elements "Self-test" are not included in the course archiving. In the ZIP file, each test is stored in a folder of its own.

Archived tests are saved on a personalized basis and contain all test results. Every Excel file with test results in the archive contains the sheet "Export information" with course, course element, time and the person who created the archive, see [Export tests](../Test_export.md#export_information). [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9812)" }](https://track.frentix.com/issue/OO-9812)

The archive contains test results as PDF files if, when [creating the archive](#partial_archive), you select "Customised" for "Course elements" in the wizard step "Settings" and "Advanced – with PDF" for the course element Test. The selection only appears if the [PDF service](../../../manual_admin/administration/External_Tools_PDF_Generator.md) is switched on in the system administration under `Administration > External tools > PDF generator`. The option "All PDF files in one folder" is only offered by the export in the course element Test via the button "Export results". More on this under [Archiving test results](../Course_Element_Test/Test_Results.md#archive) and [Export tests](../Test_export.md#pdf_files). [:octicons-tag-16:{ title="from Release 21.1 (OO-9600)" }](https://track.frentix.com/issue/OO-9600)

![Finding the export of test results: course element Test in the course menu, segment Participants and button Export results marked](../assets/test_export_results1_v2_en.png){ class="shadow lightbox" title="Participants segment in the course element Test · 2026.10.22" }


### Course results

The *final results* of all assessable course elements, such as [tests](../Course_Element_Test/index.md), [assessments](../Course_Element_Assessment.md), [portfolio tasks](../Course_Element_Portfolio_Task.md), [checklists](../Course_Element_Checklist.md), [tasks](../Course_Element_Task/index.md), etc., are archived here as a ZIP file for all course participants. The ZIP file can be downloaded and saved directly. In addition, OpenOlat stores it in the [personal files](../../personal_menu/File_Hub.md#personal_files) of the person who creates it, in the folder `private > archive > "Course title"`.

The ZIP file contains an xlsx file with information on the course participants and any documents submitted by the participants. These documents are bundled per course element and contain subfolders with the names of the participants who have submitted documents.

The xlsx file shows the final result for each person and each assessable course element: score, grade, "Passed", comments and number of attempts, as far as the course element records them. It does not contain the individual answers or form entries.

### Memberships [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9787)" }](https://track.frentix.com/issue/OO-9787) {: #memberships}

If you evaluate result exports of a course outside OpenOlat or settle the work of the coaches, you need an overview of who has which role in which group. The Excel file "Memberships" provides this overview for the whole course in one file: all participants, coaches and owners with their role in the course, in each group of the course and in each element of the [Course Planner](../../area_modules/Course_Planner/index.md) the course is linked to. You can filter it directly and combine it with other exports.

You download the file directly, with the button "Start" under:<br>
`Course > Administration > Archiving & Reporting > Reports > Memberships`

![Download the file Memberships: in the expanded Reports menu the entry Memberships is highlighted, on the right the hint text and the highlighted Start button](../assets/course_archiving_reports_memberships_v1_en.png){ class="shadow lightbox" title="Archiving & Reporting of a course · 2026.10.22" }

The file name consists of the course title, the word "Memberships" and the date and time of the download. The button "Start" only downloads this Excel file, no course archive file is created. Therefore no entry is added under "Course archive" in the author area. You get the memberships as part of a course archive file when you archive the course: every complete archive contains them as `course_memberships.xlsx`, and for a partial archive they can be selected as an archive object, see [Create a partial archive](#partial_archive).

**Structure of the file**<br>
The file has four sheets:

* **Participants**: all persons who are a participant in at least one place
* **Coaches**: all persons who are a coach in at least one place
* **Owners**: all persons who are an owner in at least one place
* **Export information**: URL of the course, OpenOlat Version, course title, course reference, export language, the time "Exported" and the person under "Exported by"

The sheets "Participants", "Coaches" and "Owners" have the same columns, in this order:

1. the details of the person, by default "Username", "First name" and "Last name"
2. "Course" for the role directly in the course
3. one column per group of the course, alphabetically by group name
4. one column per element of the Course Planner the course is linked to, alphabetically by name of the element

There are columns for groups only if the course has groups. There are columns for Course Planner elements only if the course is linked to such elements. The rows are sorted by last name and first name.

![Sheet Coaches, one row per person: the highlighted columns Course, two groups and one Course Planner element show the role, for example Group coach; the four sheets highlighted at the bottom](../assets/course_archiving_memberships_excel_v1_en.png){ class="shadow lightbox" title="Excel file Memberships · 2026.10.23" }

**How to read the file**<br>
On a sheet, each person appears exactly once, in one row. The cells show the role the person has in that place:

* in the column "Course": "Participant", "Coach" or "Owner"
* in the column of a group: "Group participant" or "Group coach"
* in the column of a Course Planner element: "CPL participant", "CPL coach" or "CPL owner"

An empty cell means that the person does not have the role of the sheet in that place. If a person has several roles, they appear on several sheets. For example, someone who is a participant in the course and also coaches group A appears on the sheet "Participants" with "Participant" in the column "Course" and on the sheet "Coaches" with "Group coach" in the column of group A.

Persons on the waiting list and deleted users are not included in the file.

Which details of the person appear as columns is defined by the system administration under `Administration > Customizing > User Properties`, tab "Contexts". The administration manual explains what a context is under [Customizing: User Properties](../../../manual_admin/administration/Customizing_User_Properties.md#user_properties_context).

The member list of the members management shows the same persons with one row per person. Its Excel export lists all groups and Course Planner elements of a person comma-separated in the column "Origin", without the role per group. More on this under [Excel export of the origin](../Members_management.md#origin_export).


### Task and group tasks [:octicons-tag-16:{ title="from Release 14.0 (OO-3945)" }](https://track.frentix.com/issue/OO-3945)

All [tasks](../Course_Element_Task/index.md) and [group tasks](../Course_Element_Grouptask.md) of the course are displayed. The desired tasks or group tasks to be archived can be selected and saved as a ZIP file.

The ZIP file then contains the individual selected tasks/group tasks, each in a separate folder. This folder then contains the results of the individual learners as well as the overall overview as an Excel file. The Excel file is only created if the step "Grading" is activated in the course element. It contains the sheet "Export information". There, "Exported by" shows the person who created the archive, see [Excel report of the results](../Assessing_tasks_and_group_tasks.md#results_export).


### Topic assignment

All [topics assigned](../Course_Element_Topic_Assignment.md) to the course are displayed. The desired elements to be archived can be selected and saved as a ZIP file. The individual selected elements are then stored in a separate folder in the ZIP file.


### Log files

The personalized log files of course owners and the pseudonymized log files of course participants can be saved here for a selected period of time. Depending on the scope, the creation may take some time. You will then find the log files as a ZIP file with an Excel table in your personal files, in the folder `private > archive > "Course title"`. Who may archive which log files and how to read the entries is described on the page [Log files: Record of Course Activities](../Record_of_Course_Activities.md).

### Forums

All [forums](../Course_Element_Forum.md) of the course are displayed. The desired forums to be archived can be selected and saved as a ZIP file. In the ZIP file, the individual selected forums are then each in a separate folder with a DOCX file containing all the forum posts.

In addition to archiving, a report in xlsx format can also be generated for the desired forums. Each posting is noted in the report as a line entry and contains information on the creation date, last change, number of words, number of characters, etc. [:octicons-tag-16:{ title="from Release 18.0 (OO-6908)" }](https://track.frentix.com/issue/OO-6908){:target="_blank"}

### File dialogs {: #file-discussion}

All [file dialogs](../Course_Element_File_Dialog.md) of the course are displayed. The desired elements to be archived can be selected and saved as a ZIP file.

### Participant folder [:octicons-tag-16:{ title="from Release 11.3 (OO-2455)" }](https://track.frentix.com/issue/OO-2455)

All ["Participants folder"](../Course_Element_Participant_Folder.md) course elements are displayed. The desired elements to be archived can be selected and saved as a ZIP file. The ZIP file then contains the individual elements, each with a folder for each participant with a submission and return folder.

### Wikis

All [wikis](../Course_Element_Wiki.md) in the course are listed. The desired wikis to be archived can be selected and saved as a ZIP file. The ZIP file then contains one folder for each wiki and a folder with metadata for each saved wiki.

In the wiki, all pages and all uploaded files are packed into a ZIP file.

### SCORM results

All [SCORM](../Course_Element_SCORM_Learning_Content.md) course elements of the course are listed. The desired SCORM course elements to be archived can be selected and the results saved as a ZIP file.

### Checklists

All [checklists](../Course_Element_Checklist.md) for the course are listed. The desired checklists to be archived can be selected and saved as a ZIP file. The ZIP file contains a folder for each checklist. Inside is an xlsx file containing the results of the people who completed the checklist.

### Forms

All [forms](../Course_Element_Form.md) of the course are listed. The desired forms can be selected and saved as a ZIP file. The ZIP file contains a folder for each form. This contains an xlsx file with the form responses of the people who have completed the form.

### Video task

All of the course elements integrated in the course [Video task](../Course_Element_Video_Task.md) are listed, regardless of the mode selected. The desired modules can be selected and the results saved as a ZIP file. The ZIP file contains an xlsx file with the results of the individual participants.

### Course chat

Here the chat history can be exported as an xlsx file and also deleted.

[To the top of the page ^](#course_archiving)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Export content >](../Export_Content.md)<br>
[Members management >](../Members_management.md)<br>
[User tools: File Hub >](../../personal_menu/File_Hub.md)<br>
[Course Element "Survey" >](../Course_Element_Survey.md)<br>
[Course Element "Test" >](../Course_Element_Test/index.md)<br>
[Evaluate and manage tests >](../Course_Element_Test/Test_Results.md)<br>
[External tools: PDF generator >](../../../manual_admin/administration/External_Tools_PDF_Generator.md)<br>
[Export tests >](../Test_export.md)<br>
[Course Element "Assessment" >](../Course_Element_Assessment.md)<br>
[Course Element "Portfolio task" >](../Course_Element_Portfolio_Task.md)<br>
[Course Element "Check list" >](../Course_Element_Checklist.md)<br>
[Course Element "Task" >](../Course_Element_Task/index.md)<br>
[Course Planner: Overview >](../../area_modules/Course_Planner/index.md)<br>
[Customizing: User Properties >](../../../manual_admin/administration/Customizing_User_Properties.md)<br>
[Course Element "Group task" >](../Course_Element_Grouptask.md)<br>
[Assessing tasks and group tasks >](../Assessing_tasks_and_group_tasks.md)<br>
[Course Element "Topic assignment" >](../Course_Element_Topic_Assignment.md)<br>
[Course Element "Forum" >](../Course_Element_Forum.md)<br>
[Course Element "File dialog" >](../Course_Element_File_Dialog.md)<br>
[Course Element "Participant folder" >](../Course_Element_Participant_Folder.md)<br>
[Course Element "Wiki" >](../Course_Element_Wiki.md)<br>
[Course Element "SCORM 1.2" >](../Course_Element_SCORM_Learning_Content.md)<br>
[Course Element "Form" >](../Course_Element_Form.md)<br>
[Course Element "Video task" >](../Course_Element_Video_Task.md)

**Further reading**<br>
[Log files: Record of Course Activities >](../Record_of_Course_Activities.md)<br>
[Delete (a course or learning resource) >](../Course_Delete.md)<br>
[Assessment tool - overview >](../Assessment_tool_overview/index.md)<br>
[Course editor: Overview >](../Course_Editor/index.md)

[To the top of the page ^](#course_archiving)
