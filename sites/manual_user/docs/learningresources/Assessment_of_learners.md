# Assessment of learners {: #assessment_of_learners}

In the assessment tool, you assess the participants of a course. Two ways lead to the assessment form: If you start from a person, you assess all their course elements one after the other. If you start from a course element, you assess all persons in this course element one after the other.

Course owners, coaches and members with the right ["Assessment tool"](Members_management.md#right_assessment_tool) open the assessment tool under `Course > Administration > Assessment tool`.

## This is how you assess all assessable course elements of a person {: #assess_all_course_element}

1. In the left column, click on the name of the course, above the course elements. On the right, two buttons appear side by side: the segments "Overview" and "Participants". The active segment is highlighted, and a click on the other one switches the view below. Select the segment "Participants".

    ![Course name in the left column, segment Participants and the names of the participants are marked: a name opens the overview of this person](assets/assessment_of_learners_course_participants_v1_en.png){ class="shadow lightbox" title="Assessment tool, course, segment Participants · 2026.11.10" }

2. The list shows the current assessment status of all participants. Click on the name of the person you want to assess.

3. The overview of the person shows their assessment status in all assessable course elements.

    ![Overview of a person with all assessable course elements, release, passed and status, marked is the column Select, which opens the assessment form](assets/assessment_of_learners_person_overview_v1_en.png){ class="shadow lightbox" title="Assessment tool, overview of a person · 2026.11.10" }

    In the row of the course element you want to assess, click on "Select".

4. The [assessment form](The_assessment_form.md) of the course element opens. Which fields and buttons it shows depends on the type of the course element and on its settings.

    ![Assessment form of the task with status, release, passed, the comment fields and the buttons Intermediate save and Finalize assessment and release](assets/assessment_of_learners_assessment_form_v1_en.png){ class="shadow lightbox" title="Assessment tool, assessment form of a course element · 2026.11.10" }

    Save your entries with "Intermediate save" or finalize the assessment before you move on.

5. With "Next" in the top right corner, you move to the next assessable course element of this person, with "Previous" to the previous one. The menu between them carries the name of the current course element. It opens the course structure, in which you select another assessable course element directly.

    ![Previous and Next in the top right corner, between them the menu with the current course element: navigation to the next assessable course element](assets/assessment_of_learners_next_v1_en.png){ class="shadow lightbox" title="Assessment tool, assessment form, navigation in the top right corner · 2026.11.10" }

## This is how you assess the solutions of a particular course element {: #assess_solutions}

1. Select the desired course element in the left column and click on the segment "Participants".

    ![Course element Task in the left navigation, segment Participants and the names of the participants are marked: list of all participants to be assessed for this course element](assets/assessment_of_learners_element_participants_v1_en.png){ class="shadow lightbox" title="Assessment tool, course element, segment Participants · 2026.11.10" }

    The list again shows all participants you assess, this time only for the selected course element.

2. Click on the name of the person you want to assess. The matching [assessment form](The_assessment_form.md) opens.

    ![Assessment form of the task with status, release, passed, the comment fields and the buttons Intermediate save and Finalize assessment and release](assets/assessment_of_learners_assessment_form_v1_en.png){ class="shadow lightbox" title="Assessment tool, assessment form of a course element · 2026.11.10" }

    Which fields and buttons it shows depends on the type of the course element and on its settings.

3. Save your entries or finalize the assessment. With the arrows in the top right corner, you move to the next or previous person in this course element, if needed.

## Bulk assessment [:octicons-tag-16:{ title="from Release 9.2 (OO-852)" }](https://track.frentix.com/issue/OO-852) {: #bulk_assessment}

If you want to assess all or very many participants at once, use the bulk assessment. You then assess all persons in one step instead of each one individually. The bulk assessment is available for the course elements ["Task", "Group task"](Assessing_tasks_and_group_tasks.md), ["Assessment"](Assessment_of_course_modules.md) and ["Video task"](Course_Element_Video_Task.md), provided they use points, "Passed" or comments.

This is how you proceed:

1. In the assessment tool, click on "Bulk assessment" in the top right corner and in the overview on "Start new bulk assessment".
2. Select the course element.
3. Create the assessments in a spreadsheet program and paste them into the bulk assessment field with copy and paste. In each row, an identifier denotes the person, for example the username or the registration number.
4. If an identifier matches several participants, select the account that receives the assessment in the step "Validation".

The how-to [How and where can I do a bulk assessment?](../../manual_how-to/bulk_assessment/bulk_assessment.md) describes each step in detail.

In the course elements "Assessment" and "Task", "Start new bulk assessment" is also located directly above the list of participants. The course element is then already selected.

![You start a bulk assessment at the top right of the assessment tool or in the course element Task directly above the participant list](../../manual_how-to/bulk_assessment/assets/bulk_assessment_ce_task_v2_en.png){ class="shadow lightbox" title="Assessment tool, course element Task, segment Participants · 2026.12.23" }

In the "Task", this button appears if one of these switches is on in the course editor in the [tab "Workflow"](Course_Element_Task/Task_Setup.md#workflow):

* "Feedback" with the type "By coaches"
* "Grading"

## Filter options {: #filter_options}

With filters, you narrow down the list of participants to the persons you want to assess right now. The filters are located above the table in the list of the course and in the list of each course element, for example "Status", "Passed" and, as soon as the course has groups, "Groups". In this way, you show for example only the members of a certain group or all persons who have not yet passed the course or course element.

The tabs above the filters are quicker. Each tab shows a ready-made selection, "All" shows every person. Which further tabs appear depends on the course and the course element:

* "Passed" and "Not passed": if the assessment uses "Passed".
* "To review" and "To release": in course elements in which you award points or "Passed" yourself. "To review" shows the persons with the status "To review", "To release" the finished assessments that you have not yet released, that is, not yet made visible to the participants.
* "Relevant" and "Excluded": In the [learning path course](Learning_path_course_Course_editor.md#tab_learning_path), you set for each course element whether it is "Mandatory", "Optional" or "Excluded". "Relevant" shows the persons for whom it is mandatory or optional, "Excluded" the others. In conventional courses, "Relevant" appears for course owners and as soon as entries "From participant view" exist. The tab then shows only the members of the course.
* "Assigned to me": in the course elements "Task" and "Group task", if the [assignment coaches/participants](Course_Element_Task/Task_Setup.md#workflow_coaching) is switched on there. The tab shows the persons you coach.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Members management >](Members_management.md)<br>
[The assessment form >](The_assessment_form.md)<br>
[Assessing tasks and group tasks >](Assessing_tasks_and_group_tasks.md)<br>
[Assessment of course modules >](Assessment_of_course_modules.md)<br>
[Course Element "Video task" >](Course_Element_Video_Task.md)<br>
[Set up a task >](Course_Element_Task/Task_Setup.md)<br>
[How and where can I do a bulk assessment? >](../../manual_how-to/bulk_assessment/bulk_assessment.md)<br>
[Learning path course - Course editor >](Learning_path_course_Course_editor.md)

**Further**<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)<br>
[Assessment tool: Participants >](Assessment_tool_tab_Users.md)<br>
[Assessing tests >](Assessing_tests.md)

[To the top of the page ^](#assessment_of_learners)
