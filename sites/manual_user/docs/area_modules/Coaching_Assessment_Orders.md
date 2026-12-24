# Coaching - Assessment Orders {: #assessment_orders}

Here you see which work you still have to assess, grade or release. You open the list under `Coaching > Assessment orders`.

![The button Assessment orders in the group Oversight on the Coaching entry page leads to the open reviews, levels/gradings and grading assignments](assets/coaching_assessment_orders1_v2_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

The video [Coaching: navigation and the way to your assessments](../../manual_how-to/video_guides/video_guides.md#coaching_navigation) shows the way there.

As a course owner you see the assessments of all participants of the course, as a coach those of the people you coach.

The "Assessment orders" button is seen by owners and coaches of a course or another learning resource and by correctors of a test. The section [Who sees which button?](Coaching/Who_Sees_What.md#visibility) shows the exact conditions of all buttons.

Several buttons appear side by side above the list: the segments "Open reviews", "Open levels/gradings" and "Reviews to release". People who are entered as correctors of a test see the segment "Grading assignments". The active segment is highlighted, and a click on another one switches the list below.

In the segment "Open reviews", each row is a piece of work that is waiting for an assessment. "Assess" opens the assessment form.

![Per open review Last name, First name, Coach, Course name, Course element, Last user update and the link Assess](assets/coaching_assessment_orders_open_assessments_v2_en.png){ class="shadow lightbox" title="Segment Open reviews under Assessment orders · 2026.12.09" }

---

### Assessment, correction and levels/grading {: #assessment_terms}

Three terms appear on this page. They refer to different things:

* **Assessment**: the result of a person at an assessable course element, that is status, points, "Passed" and, if applicable, the grade. A test also has an assessment. You edit it in the [assessment form](../learningresources/The_assessment_form.md) or in the [assessment tool](../learningresources/Assessment_tool_overview/index.md) of the course.
* **Correction**: reviewing a submission by hand where OpenOlat does not evaluate it itself, for example with essay questions in a test. The correction is a step on the way to the assessment: in a test, the correcting person awards the points, and the assessment results from them. Coaches correct a test in the [correction tool](../learningresources/Assessing_tests.md), correctors via "Grade" in their grading assignment.
* **Levels/Grading**: the conversion of the points into a grade according to a rating scale. Without levels/grading, the assessment consists of points and, if applicable, "Passed". With [Levels/Grading](../learningresources/Assessment_translate_points_in_grades.md), the grade is added, and the rating system determines whether the score counts as passed.

[To the top of the page ^](#assessment_orders)

---

### Creating assessment orders {: #create_assessment_orders}

Course owners set the course element to manual assessment, the links below the image lead to the settings. As soon as a participant then completes their work, OpenOlat creates the assessment order and shows it in the matching segment. Coaches and correctors work on the open orders from all their courses under `Coaching > Assessment orders`.

Coaches without ownership reach the course editor if they have been granted the "Course editor" right in the [Rights area of the members management](../learningresources/Members_management.md#section_rights).

The first three segments show the assessment of a person at different points of its process: to be assessed, grade to be assigned, to be released. The fourth segment shows the grading assignments. They are created for tests that have a [correction workflow](../learningresources/Test_correction_workflow.md): the owners of the test enter correctors there, and OpenOlat assigns the test submissions to them.

The image shows which setting fills which segment:

![Four settings lead to the four segments, plus two further ways to an order](assets/coaching_assessment_orders_create_v1_en.svg){ class="shadow lightbox" title="Where the assessment orders come from" }

The pages on which owners make the respective setting:

* **Open reviews**: [Set up a test](../learningresources/Course_Element_Test/Test_Setup.md#section_correction), [Course Element "Task"](../learningresources/Course_Element_Task/index.md), [Course Element "Assessment"](../learningresources/Course_Element_Assessment.md)
* **Open levels/gradings**: [Levels/Grading](../learningresources/Assessment_translate_points_in_grades.md)
* **Reviews to release**: [Set up a test](../learningresources/Course_Element_Test/Test_Setup.md#section_correction), [Course settings, section Assessment rights](../learningresources/Course_Settings_Assessment/index.md#section_assessment_rights)
* **Grading assignments**: [Test: Correction workflow](../learningresources/Test_correction_workflow.md)

The prerequisite is an assessable course element that is set to manual assessment. If the correction of a test is set to "Automatic", OpenOlat evaluates the test itself and releases the result immediately. If the assignment of levels/grading is set to "Automatically on score change", OpenOlat sets the grade itself.

Two actions bring an order back into the list or to a specific person:

* **Reopen assessment**: With the button "Reopen assessment" in the [assessment form](../learningresources/The_assessment_form.md) the status returns to "To review". The row then appears again in the segment "Open reviews".
* **Assignment coaches/participants**: In the [Course Element "Task"](../learningresources/Course_Element_Task/Task_Setup.md#coach_assignment_table) course owners assign a coach to each participant. That person is notified and finds their orders in the segment "Open reviews" via the filter "Assigned to me".

[To the top of the page ^](#assessment_orders)

---

### Open reviews [:octicons-tag-16:{ title="from Release 16.1 (OO-5851)" }](https://track.frentix.com/issue/OO-5851) {: #tab_open_assessments}

Here you have access to all course elements that still need to be assessed. These can be sorted according to the columns and then selected and assessed individually. Clicking on the "Assess" link takes you to the corresponding assessment form.

Each row shows "Last name", "First name", "Coach", "Course name", "Course element" and "Last user update", i.e. the time when the participant last worked on the course element themselves. People who may see administrative user attributes also see the column "Username".

A row appears as soon as the assessment entry of the participant is in the status "To review". This status is created by the manual correction of a [test](../learningresources/Course_Element_Test/Test_Setup.md#section_correction), by the steps "Review", "Correction", "Peer review" and "Grading" in the course element [Task](../learningresources/Course_Element_Task/index.md), and by the switch "Set status To review if accessible" in the course element [Assessment](../learningresources/Course_Element_Assessment.md). Coaches see these steps in the column "Step" when they open the task in the course.

With the filter "Assigned to me" you limit the list to the orders that are assigned to you personally.

[To the top of the page ^](#assessment_orders)

---

### Open levels/gradings [:octicons-tag-16:{ title="from Release 16.2 (OO-6009)" }](https://track.frentix.com/issue/OO-6009) {: #tab_open_classifications_scores}

Here you find all course elements that have already been assessed but for which the manual assignment to a rating scale or rating system has not yet been completed.

A row appears if "Levels/Grading" is switched on at the course element and the "Assignment" is set to "Manually by coach", the points are set and the grade is still pending. Course owners set both in the course editor at the course element, for a test in the tab "Test configuration", otherwise in the tab "Assessment". In addition, the module [Levels/Grading](../learningresources/Assessment_translate_points_in_grades.md) and a stored rating scale are required.

Coaches without ownership see the row and assign the grade as long as the option "assign Levels/Grading" is switched on. The option is switched on by default. In learning path courses, course owners switch it off or on under `Course > Administration > Settings > Tab "Assessment"` in the [section Assessment rights](../learningresources/Course_Settings_Assessment/index.md#section_assessment_rights). Conventional courses do not have this section; there, coaches can always assign the grade.

[To the top of the page ^](#assessment_orders)

---

### Reviews to release {: #tab_assessments_to_be_released}

Here you find all finalized assessments that are waiting to be released. Once released, the participants see their assessment.

In this segment, you can also release several assessments at once: select the rows and click "Release" above the list.

When an assessment appears here depends on the course element:

* **Test**: The field "Release assessment" in the [section Correction](../learningresources/Course_Element_Test/Test_Setup.md#section_correction) controls whether OpenOlat releases the assessment itself once the correction is completed.
* **All other manually assessed course elements**: Here, the course option "release assessment" decides.

Coaches without ownership see the assessments of a course in this segment and release them as long as the course option "release assessment" is switched on. This is the default. In learning path courses, course owners switch the option off or on in the [section Assessment rights](../learningresources/Course_Settings_Assessment/index.md#section_assessment_rights). In conventional courses, coaches can always release assessments.

[To the top of the page ^](#assessment_orders)

---


### Grading assignments [:octicons-tag-16:{ title="from Release 15.0 (OO-4442)" }](https://track.frentix.com/issue/OO-4442) {: #tab_grading_assignments}

This segment only appears if you have been entered as a corrector for a test. You see an overview of the tests in the different courses that you still have to check and correct manually. Depending on the setting in the learning resource "Test", the assessment is anonymous or not.

![Filters for Taxonomy, Course, Test, Corrector, State, Grading period, Score and Passed, below them the list with Deadline, Course, Course element and the Grade link](assets/coaching_assessment_orders_grading_assignments_v1_en.png){ class="shadow lightbox" title="Segment Grading assignments under Assessment orders" }

In the example, the correction is set to anonymous. That is why the "First name" and "Last name" columns only show a dash. The owners of the test make this setting in the learning resource under `Test > Administration > Correction workflow > Segment "Configuration"`.

The "Grade" link takes you directly to the test to be corrected, where you make the manual assessments. You can adjust the score of automatically corrected questions. If needed, you explain the adjustment in a comment. You complete the assignment in the list of questions with "Save results as completed".

The status of a question, the tabs, the columns and the action "Adjust score" are described on the page [Assessing tests](../learningresources/Assessing_tests.md#adjust_score). [:octicons-tag-16:{ title="from Release 21.1 (OO-9599)" }](https://track.frentix.com/issue/OO-9599)

Where your assignments appear depends on your other roles:

* **You are also coach or owner of a learning resource**: The assignments appear in the segment "Grading assignments" next to the other segments.
* **You only do corrections**: The list appears under the heading "My grading assignments" directly below the title "Assessment orders".
* **You manage the correction workflow yourself**, as owner of a test learning resource with correction workflow, as learning resource manager or as administrator. The assignments appear under `Coaching > Order management` in the segment [Grading assignments](Coaching_Order_Management.md#tab_grading_assignments).

### Who sets up a grading assignment {: #create_grading_assignment}

A grading assignment is created in five steps. Three roles set it up, the submission of a participant triggers it. It reaches the corrector as soon as all five steps have taken place.

![Five steps from the module to the grading assignment, plus the assignment in the order management](assets/coaching_assessment_orders_grading_chain_v2_en.svg){ class="shadow lightbox" title="Who sets up a grading assignment · 2026.11.05" }

1. System administrators switch on the correction workflow in the system administration: `Administration > e-Assessment > Test`.
2. Owners of the test switch on the correction workflow in the learning resource Test: `Test > Administration > Correction workflow > Segment "Configuration"`.
3. Owners of the test enter the correcting people in the segment "Correctors". Their role in OpenOlat does not matter.
4. Course owners set the correction at the course element Test to "Manual by correctors". This option becomes available as soon as step 2 is set. More about this on the page [Set up a test](../learningresources/Course_Element_Test/Test_Setup.md#section_correction).
5. A participant completes the test.

If no corrector is available at that moment, the assignment carries the status "Unassigned" and waits in the [Order management](Coaching_Order_Management.md). There, owners of the test, learning resource managers or administrators assign it to a person. The assignment then appears in that person's list.

For essay questions, you download a person's answer as a PDF with the "Download as PDF" button at the top right. The PDF contains information about the course, course element and test in the header. With anonymous correction, the "Participant identifier" appears instead of the personal details. You download all answers to a question at once in the [correction tool of the course](../learningresources/Assessing_tests.md).

!!! tip "Prerequisite"

    The download requires the [PDF service](../../manual_admin/administration/External_Tools_PDF_Generator.md) to be switched on in the system administration.

The management of all correctors and their assignments, on the other hand, is done in the [Order management](Coaching_Order_Management.md).

[To the top of the page ^](#assessment_orders)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](Coaching/Who_Sees_What.md)<br>
[Short video guides >](../../manual_how-to/video_guides/video_guides.md)<br>
[The assessment form >](../../manual_user/learningresources/The_assessment_form.md)<br>
[Assessment tool - Overview >](../learningresources/Assessment_tool_overview/index.md)<br>
[Assessing tests >](../../manual_user/learningresources/Assessing_tests.md)<br>
[Levels/Grading >](../../manual_user/learningresources/Assessment_translate_points_in_grades.md)<br>
[Set up a test >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md)<br>
[Course Element "Task" >](../../manual_user/learningresources/Course_Element_Task/index.md)<br>
[Course Element "Assessment" >](../../manual_user/learningresources/Course_Element_Assessment.md)<br>
[Course Settings - Tab Assessment >](../learningresources/Course_Settings_Assessment/index.md)<br>
[Test: Correction workflow >](../../manual_user/learningresources/Test_correction_workflow.md)<br>
[Coaching: Order management >](../../manual_user/area_modules/Coaching_Order_Management.md)<br>
[External tools: PDF generator >](../../manual_admin/administration/External_Tools_PDF_Generator.md)

**Further reading**<br>
[Coaching: People >](Coaching_People/index.md)<br>
[Coaching: Courses >](../../manual_user/area_modules/Coaching_Courses.md)<br>
[Coaching: Educational products >](../../manual_user/area_modules/Coaching_Educational_Products.md)<br>
[Coaching: Events / Absences >](../../manual_user/area_modules/Coaching_Events_Absences.md)<br>
[Coaching: Reports >](../../manual_user/area_modules/Coaching_Reports/index.md)<br>
[Coaching: Groups >](../../manual_user/area_modules/Coaching_Groups.md)<br>
[Roles >](../basic_concepts/Roles/index.md)

[To the top of the page ^](#assessment_orders)
