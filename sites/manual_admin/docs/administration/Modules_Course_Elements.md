# Module Course elements {: #course_elements}

## Profile

Name | Course elements
---------|----------
Available since | Release 18.2 (OO-7031)
Controls | Start values of new course elements "Task", "Group task", "Structure", "Participant folder", "Test" and "Survey", for example in the tab "Workflow" when [setting up a task](../../manual_user/learningresources/Course_Element_Task/Task_Setup.md#workflow)

## What is the "Course elements" module for? {: #purpose}

For the course elements "Task", "Group task", "Structure", "Participant folder", "Test" and "Survey", you define here the values with which they start when authors newly insert them into a course. This way authors start with the settings that are usual in your organisation. Existing course elements keep their values.

The list in the system administration under `Administration > Modules > Course elements` shows the course elements with their functional group. The column "Enabled" only shows whether a course element is switched on. If a course element has adjustable defaults, the column "Info" opens its manual page, and the column "Settings" contains the link "Edit". In each set of defaults, "Reset all values to default" restores the values set by default.

![Path to the list via the entries Modules and Course elements, in the list the five rows with the link Edit are highlighted: Participant folder, Structure, Survey, Task and Test](assets/modules_course_elements_list_v1_en.png){ class="shadow lightbox" title="Course elements module in the system administration · 2026.12.22" }

## Course elements "Task" and "Group task" {: #course_element_task}

Whoever inserts a new course element "Task" or "Group task" finds the values you define here in the tab "Workflow". The group task has no row of its own in the list, it takes over the defaults of the task. You open the defaults in the row "Task" with "Edit".

Under "Workflow steps" you use "Obligation" to define whether the course element is "mandatory" or "optional". The tab "Workflow" shows the field "Obligation" only in conventional courses. Below, you switch on the steps of the workflow: "Task assignment", "Submission", "Return and feedback", "Revision", "Sample solution" and "Grading". "Revision" is only available if "Return and feedback" is switched on. At least one step must be switched on. Under "Documents configuration" you define whether "Coaches can add and edit documents" applies. Under "Coaching" you switch on "Assignment coaches/participants" with "Activate assignment". This default only takes effect in the task.

By default, "Obligation" is set to "mandatory", and all steps are switched on. The two options for coaches are switched off. The page [Set up a task, tab "Workflow"](../../manual_user/learningresources/Course_Element_Task/Task_Setup.md#workflow) describes the settings in detail.

## Course element "Structure" [:octicons-tag-16:{ title="from Release 21.2 (OO-9874)" }](https://track.frentix.com/issue/OO-9874){:target="_blank"} {: #course_element_structure}

The course element "Structure" (in short structure element) divides a course into chapters. When participants open a chapter, they first see an overview of its contents, a custom HTML page or directly the first course element. You define here which of these presentations is preselected in new structure elements. This way new courses in your organisation show their chapters consistently, for example always with an overview, and authors do not have to set this in every single chapter.

The default applies to every structure element that authors newly insert, and to the course root node (the topmost entry in the course editor) of every newly created course. Existing structure elements as well as copied courses and course elements keep their values. Course owners then choose the presentation for each structure element individually under `Course > Administration > Course editor` in the tab "Overview", see [Course Element "Structure", tab "Overview"](../../manual_user/learningresources/Course_Element_Structure.md#overview).

![The default affects new structure elements and new courses, existing elements and copies remain unchanged](assets/modules_course_elements_structure_defaults_v1_en.svg){ class="shadow lightbox" title="Effect of the default for the course element Structure · 2026.12.22" }

As a system administrator, you open the defaults under `Administration > Modules > Course elements` in the row "Structure" with "Edit". Under "Presentation" you choose at "As" between "Automatic overview", "Automatic overview incl. preview", "Custom HTML page" and "No overview, activate first visible course element". For the two automatic overviews, you also use "Layout" to define whether they appear "Single-column" or "Two-column".

![At "As", "Automatic overview" is selected, below it "Layout" appears with "Single-column" and "Two-column"](assets/modules_course_elements_structure_v1_en.png){ class="shadow lightbox" title="Defaults for the course element Structure in the administration · 2026.12.22" }

By default, "No overview, activate first visible course element" is selected: A new structure element directly opens the first course element. For the automatic overviews, "Layout" is set to "Two-column".

The default "Custom HTML page" is suitable if the chapters of your courses are to start with a page you design yourself. For this, authors select or create an individual HTML page in each new structure element and on the course root node of a new course. If this is not wanted in everyday work, they switch to a different presentation in one additional step in the tab "Overview": The presentation can be changed at any time and does not have to follow the default.

## Course element "Participant folder" {: #course_element_participant_folder}

Whoever inserts a new course element "Participant folder" finds the values you define here in the tab "Folder settings". You open the defaults in the row "Participant folder" with "Edit".

Under "Drop Box and Return Box configuration" you find "Enable Coach Return Box", "Enable Participant Drop Box", "Enable overwrite/delete of uploaded documents" and "Limit number of uploadable documents" with the number in the field "Limit". At least one of the two boxes must be switched on.

By default, both boxes are switched on, and overwriting and deleting documents is allowed. The number of documents is not limited. The page [Course Element "Participant folder"](../../manual_user/learningresources/Course_Element_Participant_Folder.md) describes the settings in detail.

## Course element "Test" {: #course_element_test}

Whoever inserts a new course element "Test" finds the values you define here in the tab "Test configuration" in the section "Report". You open the defaults in the row "Test" with "Edit".

The options are "Show performance summary on test homepage", "Show assessment on test homepage" with "No" or "Always", and "Show results after test has been submitted". Under "Overview results" you select which parts the results show: "Test summary", "Section summary", "Question summary", "Answer, submitted by participant" and "Solution".

By default, only "Show performance summary on test homepage" is switched on. "Show assessment on test homepage" is set to "No", and nothing is selected under "Overview results". The page [Set up a test, section Report](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md#section_report) describes the settings in detail.

## Course element "Survey" [:octicons-tag-16:{ title="from Release 18.2 (OO-7529)" }](https://track.frentix.com/issue/OO-7529){:target="_blank"} {: #course_element_survey}

Whoever inserts a new course element "Survey" finds the roles you define here preselected in the tab "Survey" under "User rights". This way the default fits your organisation, for example if participants should usually see the results of surveys. You open the defaults in the row "Survey" with "Edit".

Under "Participation by" you select which roles take part in the survey, under "Results visible for" which roles see the results. The options are "Owner", "Coach", "Participant" and "Guest" in each case. By default, the participants take part, and the owners and coaches see the results. With "Reset all values to default" you restore these initial values.

Course owners then change the user rights in each course element individually, see [Course Element "Survey", Tab "Survey"](../../manual_user/learningresources/Course_Element_Survey.md#survey).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Set up a task >](../../manual_user/learningresources/Course_Element_Task/Task_Setup.md)<br>
[Course Element "Structure" >](../../manual_user/learningresources/Course_Element_Structure.md)<br>
[Course Element "Participant folder" >](../../manual_user/learningresources/Course_Element_Participant_Folder.md)<br>
[Set up a test >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md)<br>
[Course Element "Survey" >](../../manual_user/learningresources/Course_Element_Survey.md)

**Further reading**<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#course_elements)
