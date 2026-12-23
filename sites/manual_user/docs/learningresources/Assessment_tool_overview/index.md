# Assessment tool - overview {: #assessment_tool_overview}

The assessment tool is the central place for the assessments of a course. Course owners, coaches and members with the right ["Assessment tool"](../Members_management.md#right_assessment_tool) see all assessable course elements of the course here and assess the participants.

You open the assessment tool under `Course > Administration > Assessment tool`. The overview appears first: it shows how the course is doing and which assessments and actions are pending. This way you quickly see what needs to be done. From the overview you get to the assessments of the individual course elements and persons.

![Start page of the assessment tool that shows at a glance how the course is doing, which exam is coming up and what still needs to be assessed or released](../assets/assessment_tool_overview_v1_en.png){ class="shadow lightbox" title="Overview of the assessment tool · 2026.11.27" }

At the top right, after "Participants:", are switches for the persons the overview counts. At the start only the switch "Member" is switched on: the overview counts the members of the course. Course owners, learning resource managers and administrators add with "Non-member" the persons who have assessment data in the course but are not or no longer members, for example former participants. If the course has entries from the [participant view](../General_Information/index.md#role_change), the switch "From participant view" also appears. Coaches only count the entries they created themselves in the participant view.

If the course has no assessable course element, the hint "No assessments can be carried out since there are no assessable course elements in this course." appears below the title. Then add an assessable course element in the course editor, for example a course element "Test" or "Assessment".

The following sections first describe the areas of the overview, then the further entries in the menu on the left and the buttons at the top right.

## Profile

Name | Assessment tool
---------|----------
Available since | Release 7.1 or earlier

## "Overview" of the assessment tool

The overview shows the figures of the course on the left, what needs to be done on the right, and the notifications at the bottom. On the left are the areas "Participants" and "Assessment inspections", on the right from top to bottom "Assessment mode", "Assigned reviews", "Open reviews", "Reviews to release" and "Ratings to apply". Which areas appear depends on the course and on your role. The following sections describe the areas in this order and state for each when it appears.

If reviews are pending, the four areas "Assigned reviews", "Open reviews", "Reviews to release" and "Ratings to apply" show a link with the number at the top and below it a table with course element and participant. The link opens the matching list under [Orders](#orders), which you also reach directly via the menu entry "Orders" on the left. In the table, a course element opens the list of its participants, a name opens the assessment of this person. For several persons, their number appears instead of a name; you then select the person from a list.

With the arrow at the bottom of the area ("Show less") you collapse the tables of the areas "Participants" and "Assessment inspections"; the upper part with the figures stays in place. Another click ("Show more") expands them again. OpenOlat remembers for each course how you have set the areas.

### "Participants"

This area shows how many participants, groups and curriculum elements the course has. It exists in every course.

If [passing](../Course_Settings_Assessment/index.md#evaluation_passed_failed) is configured for the entire course, the area shows how many persons have "Passed" and "Not passed" the course and for how many it is "Undefined". If no passing is configured, the area shows in a learning path course instead for how many persons the assessment is completed ("assessed") and for how many it is not ("not done yet"). In a conventional course without passing, this information is omitted. If points are activated in the course, you also see the distribution of points.

The table below counts the "members" and, depending on the switch at the top, also the "non-members" and the persons "from participant view". The column "Visited" shows how many of them have already opened the course. If the course has groups or curriculum elements, a table follows for each with the status of each group and each element. A click on a number or a name opens the list of the persons concerned.

![Area Participants of the overview: how many participants and groups the course has, how many have passed, how the scores are distributed and how each group is doing](../assets/assessment_tool_overview_participants_v1_en.png){ class="shadow lightbox" title="Area Participants in the overview of the assessment tool · 2026.11.30" }

### "Assessment inspections" {: #overview_inspections}

In this area you see who currently has an [assessment inspection](../Assessment_inspection.md), who can start it now and who has a scheduled inspection. This way you keep track of the inspections of the course directly in the overview.

At the top, each status with at least one inspection has a link with the number, in the order scheduled, ready and in-progress inspections. A click opens the menu entry "Assessment inspection" in the menu on the left with the inspections of this status. Below them follows one table for each of these statuses with course element, participant, start and the planned duration of the inspection, in reverse order:

* **In progress:** The person has started their inspection. The column with the duration is called "View" here. With the icon "Cancel" at the end of the row you cancel the inspection.
* **Ready:** The inspection period has begun, the person can start the inspection now, until the inspection period ends. The column with the duration is called "Duration of inspection".
* **Scheduled:** The inspection period begins later. The column with the duration is also called "Duration of inspection".

![Area Assessment inspections: who is currently in an inspection (In progress), who can start one now (Ready) and who has a scheduled inspection (Scheduled)](../assets/assessment_tool_overview_inspections_v1_en.png){ class="shadow lightbox" title="Area Assessment inspections in the overview of the assessment tool · 2026.12.02" }

The area exists if system administrators have switched on the assessment inspection in the system administration under `Administration > e-Assessment > Assessment management` and the course has at least one configuration for the assessment inspection: `Course > Administration > Assessment management > Segment "Configuration assessment inspection"`. If no inspection is pending, the expanded area shows the hint "There are no assessment inspections at this time".

### "Assessment mode"

If an exam in [assessment mode](../Assessment_mode.md) is planned for the course or an exam is currently running, the assessment tool shows it in this area. The area exists if the course has such an exam and system administrators have enabled the assessment mode in the system administration: `Administration > e-Assessment > Assessment management > Segment "Assessment management configuration"`, switch "Enable assessment mode". A finished exam remains in the area with the status "End" until the day on which its planned end including follow-up time falls is over, even if you close the assessment tool and open it again. "Inactive since" next to the status shows this planned end, not the time at which the exam was actually finished.

![Banner with status In progress and button "Finish exam", below it the area Assessment mode with the line "1 of at most 6 participants are currently taking the exam." and the same button](../assets/assessment_tool_overview_exam_running_v1_en.png){ class="shadow lightbox" title="Area Assessment mode with a running exam · 2026.12.02" }

From the day of the exam or from the prep time, a line next to the exam shows how many of the persons the exam applies to have already been in OpenOlat, for example "1 of at most 2 participants are waiting for assessment start." What the two numbers count and when the line appears is described in the section [How many participants have already been in OpenOlat](../Assessment_mode.md#participant_count).

If the exam has a manual start, the area shows the button "Start exam" from the day of the exam and, after the start, the button "Finish exam". Coaches only see these buttons with the right ["Assessment tool"](../Members_management.md#right_assessment_tool) or if they are selected as teachers in the event of the exam. Who sees the buttons is described in the section [Who can start and finish an exam manually](../Assessment_mode.md#start_stop_rights).

![Area Assessment mode with a scheduled exam with manual start, the line "1 of at most 6 participants are waiting for assessment start." and the button "Start exam"](../assets/assessment_tool_overview_exam_start_v1_en.png){ class="shadow lightbox" title="Area Assessment mode before the start · 2026.12.02" }

### "Assigned reviews" [:octicons-tag-16:{ title="from Release 17.2.1 (OO-6698)" }](https://track.frentix.com/issue/OO-6698) {: #overview_assigned_reviews}

If participants are assigned to you personally in a task, you see here where an assessment by you is pending for these persons. The area only counts assessments in the status "To review", that is assessments still waiting for you, for example after a submission, and only from tasks in which the person is assigned to you. The area "Open reviews" below, in contrast, shows all open reviews you see in the assessment tool, including those of persons assigned to other coaches. The link with the number opens the segment "Open reviews" under "Orders" with the filter "Assigned to me".

The area exists as soon as at least one task in the course has switched on the assignment of coaches to participants. Only the course element "Task" offers the assignment: `Course > Administration > Course editor > "Title of the task" > Tab "Workflow"`, section "Coaching", option "Activate assignment". The page [Set up a task](../Course_Element_Task/Task_Setup.md#workflow_coaching) describes how to set up the option and assign the persons. In the task itself, "Assigned to me" shows the same persons, see [Supervise a task](../Course_Element_Task/Task_Coaching.md#coach_overview). If the assignment is switched on, the area also appears when nothing is assigned to you. It then shows a hint that there are no assigned reviews.

![Right column of the overview: Assigned reviews shows what is assigned to you personally; Ratings to apply below shows where a grade still has to be applied](../assets/assessment_tool_overview_reviews_v1_en.png){ class="shadow lightbox" title="Assigned reviews and ratings to apply in the overview · 2026.12.02" }

### "Open reviews"

Here you see at a glance in which course elements reviews are open and for whom. A review is open in the status "To review", for example after a task has been submitted. For each course element, the name of the person appears or, for several persons, their number. A click on the name opens the review.

![2 open reviews, per course element with the name of the person](../assets/open_reviews.jpg){ class="shadow lightbox" title="Area Open reviews" }

The overview only shows the open reviews; completed reviews do not appear here. The area exists in every course. If there is nothing to review, it shows "There are no open reviews at this time." The link with the number opens the segment "Open reviews" under "Orders".

### "Reviews to release"

If there are reviews in the course that are not yet visible to the participants, they appear here. These are completed assessments that have not been released yet: only after the release does the person see their assessment. The link with the number opens the segment "Reviews to release" under "Orders", where you release the reviews.

![One review in a test that the participant does not see yet](../assets/review_to_release.jpg){ class="shadow lightbox" title="Area Reviews to release" }

Course owners, learning resource managers and administrators always see the area, as do [principals, course planners and master coaches](../../basic_concepts/Roles/index.md). Everyone else sees it as long as coaches may release assessments: `Course > Administration > Settings > Tab "Assessment"`, section [User rights](../Course_Settings_Assessment/index.md#section_assessment_rights), under "Coaches can" the option "release assessment". The option is switched on by default. The section "User rights" only exists in learning path courses; in conventional courses the option is always switched on. If the option is switched off, they see the hint "Reviews can be released only by the owner." in this place.

### "Ratings to apply" {: #overview_ratings_to_apply}

Here you see who is still missing a grade: the person already has points in a course element with a [rating scale](../Assessment_translate_points_in_grades.md), but the grade is applied by hand and has not been awarded yet. Applying means here: you assign the person the grade that OpenOlat has calculated from their points. The link with the number opens the segment "Open levels/gradings" under "Orders", where you award the grade with "Apply". The image under [Assigned reviews](#overview_assigned_reviews) shows the area at the bottom of the right column.

The area exists if three conditions are met:

* **Module switched on:** System administrators have switched on the module [Levels/Grading](../../../manual_admin/administration/Assessment_translate_points_in_grades_admin.md), in the system administration under `Administration > e-Assessment > Levels/Grading`.
* **Grade by hand:** The course has at least one course element with points and a rating scale whose grade coaches assign by hand. You define this in the course editor in the tab "Assessment" of the course element (for tests in the tab "Test configuration"): field "Assignment", value "Manually by coach". The page [Levels/Grading](../Assessment_translate_points_in_grades.md) describes how to set up the rating scale.
* **Right to apply:** Course owners, learning resource managers and administrators always have it. Principals, course planners and master coaches also always see the area. Everyone else sees the area as long as coaches may assign grades: `Course > Administration > Settings > Tab "Assessment"`, section [User rights](../Course_Settings_Assessment/index.md#section_assessment_rights), under "Coaches can" the option "assign Levels/Grading". The option is switched on by default, and always in conventional courses.

Once every grade has been awarded, the area shows the hint "There are no ratings to apply at this time."

### "Notifications"

Here you subscribe to e-mail notifications. The bell next to a row opens the subscriptions, where you switch on the notification with the switch "Subscribe". "New test results" reports new results from all assessable course elements, for example also from tasks. The row exists if the course has assessable course elements, for course owners, coaches, learning resource managers, administrators, principals and members with the right "Assessment tool". "New certificates" is visible to everyone who opens the assessment tool, in every course. The row reports newly issued certificates as soon as the course issues certificates.

![Area Notifications in the overview of the assessment tool: the bell next to "New test results" opens the subscriptions, where you switch on e-mail notifications with "Subscribe"](../assets/assessment_tool_notifications_v1_en.png){ class="shadow lightbox" title="Notifications in the assessment tool · 2026.11.27" }

## Orders {: #orders}

Under "Orders" the assessment tool collects all assessments that still need to be done in the course. This way you work through the pending assessments without opening each course element individually. You find "Orders" in the menu on the left directly below "Overview". Three segments divide them:

* **Open reviews:** assessments in the status "To review": the person has, for example, submitted a task, and your assessment is still pending. With "Assess" you open the assessment of the person.
* **Open levels/gradings:** course elements with a [rating scale](../Assessment_translate_points_in_grades.md) where the grade is applied by hand and is still missing. With "Apply" you award the grade.
* **Reviews to release:** completed assessments that have not been released yet. Only after the release does the person see their assessment. With "Release" you make selected assessments visible to the participants.

In the segment "Open reviews" the filter "Assigned to me" shows only the persons assigned to you as a coach, for example in a task with the option "Assignment coaches/participants" switched on. In every segment you write to the selected persons with "E-Mail". Across courses, the area "Coaching" in the main navigation shows the same segments under [Assessment orders](../../area_modules/Coaching_Assessment_Orders.md).

![Menu entry Orders and the segments Open reviews, Open levels/gradings and Reviews to release; the list of open reviews is open, with the link Assess](../assets/assessment_tool_overview_orders_v1_en.png){ class="shadow lightbox" title="Area Orders of the assessment tool · 2026.11.09" }

## Assessment inspection [:octicons-tag-16:{ title="from Release 18.2 (OO-7425)" }](https://track.frentix.com/issue/OO-7425)

You see this entry in the menu on the left if an assessment inspection is configured for the course, under `Course > Administration > Assessment management > Segment "Configuration assessment inspection"`. It requires that the assessment inspection is switched on in the system administration under `Administration > e-Assessment > Assessment management`.

Coaches add participants here and define which exam the inspection applies to and when the inspection is possible. If required, they assign an access code and send an info e-mail.

![The menu entry "Assessment inspections" opens the list of inspections in the course, with inspection period, duration of inspection and status Scheduled, plus the button "Add members"](../assets/assessment_tool_overview_inspection_v1_en.png){ class="shadow lightbox" title="Assessment inspection in the assessment tool · 2026.11.30" }

You can find more information on the page [Assessment management: assessment inspection](../Assessment_inspection.md).

## Overview of the assessment elements of the course

The menu on the left of the assessment tool lists all assessable course elements. If you select a course element there, two buttons appear side by side above its view: the segments "Overview" and "Participants". The active segment is highlighted, and a click on the other one switches the view below.

![On the left the menu with Overview, Orders and the course elements, on the right the active segment Participants of the selected test with the list of participants](../assets/assessing_tests_participants_buttons_v1_en.png){ class="shadow lightbox" title="Segment Participants of a test in the assessment tool" }

The segment "Overview" shows information similar to the overview of the assessment tool, but for the single course element, for example the distribution of points, the number of assessments and passing.

### Segment Participants {: #segment_participants}

In the segment "Participants" you assess: you select a person, enter points and feedback and release the assessment. The table shows the processing status of all participants of the course element.<br>
For tasks, you also download all submitted documents in the segment "Participants".

The top course element appears in the menu on the left with the title of the course, above the other course elements. It also counts as an assessable course element and corresponds to a ["Structure"](../Course_Element_Structure.md) course element.<br>
A click on a person at the top course element shows the processing status of all assessable course elements of this person. From there you also open their [evidence of achievement](../../personal_menu/Evidence_of_Achievements.md), the summary of their assessments in the course.

In this view you download the person's processing status as a PDF file: the button "Export PDF" at the top right creates the file anew each time, and its name starts with "Efficiency_statement". OpenOlat shows the button only if system administrators have set up the [PDF service](../../../manual_admin/administration/External_Tools_-_Administration/index.md#pdf_generator) in the system administration: `Administration > External tools > PDF generator`.

If a [certificate](../Course_Settings_Assessment_Certificate.md#certificate_issuer) is switched on in the course, the same view shows the section "Certificates" with the certificates of the person. There you issue a new certificate with the button "Create certificate". The button is available if the option "Manually by coach" is selected in the field "Generate PDF certificate": `Course > Administration > Settings > Tab "Assessment"`, section "Certificate". If the PDF file of an issued certificate is missing, only system administrators regenerate it, in the system administration under `Administration > e-Assessment > Certificates > Segment "Maintenance"`. The [administration manual](../../../manual_admin/administration/e-Assessment_Certificates.md#tab_maintenance) describes how.

If a [point calculation](../Course_Settings_Assessment/index.md#section_assessment_settings) is set up on the top course element, the top level shows the total points of the course. With the icon "Download" above the table you download the table with the total points of all participants as an Excel file.

!!! tip "Tip"

    With the filters you show only certain participants in the table. Via the gear icon you choose the columns you need.

How you assess is described on the pages ["Assessment of course elements"](../Assessment_of_course_modules.md) and ["Assessing learners"](../Assessment_of_learners.md).

!!! info "Important"

    If an assessment inspection is activated for participants, the course element concerned also has the segment "Assessment inspection".

The segment "Participants" is described in detail on the page ["Assessment tool: Participants"](../Assessment_tool_tab_Users.md).

## Reset data [:octicons-tag-16:{ title="from Release 17.2.4 (OO-6792)" }](https://track.frentix.com/issue/OO-6792) {: #course_reset}

With the button "Reset data" at the top right of the assessment tool you reset the data of participants. A wizard guides you through the selection: the entire course or individual course elements, all or selected participants.

[Find out more >](../Assessment_tool_reset_data.md)

## Bulk assessment [:octicons-tag-16:{ title="from Release 9.2 (OO-852)" }](https://track.frentix.com/issue/OO-852) {: #mass_assessment}

If you have to assess many participants at once, for example after an exam on paper, use the bulk assessment. You submit points, status, comments and return files for several participants in one step instead of opening each person individually.

The button "Bulk assessment" at the top right of the assessment tool opens the page "Planned bulk assessments". It lists the bulk assessments that are scheduled and still pending. With "Start new bulk assessment" you open the wizard. In the wizard you select the course element, upload the data and define whether OpenOlat executes the assessment "Immediately" or "Later, scheduled by date". The course elements "Assessment", "Task", "Group task" and "Video task" are available if they provide for points, passed, a comment or return files.

In the step "Assessment values" you paste the values line by line, separated by tab or comma, for example copied from Excel. Return files are files that participants receive back as a correction in a task. You upload them as a ZIP archive with one subfolder per person.

The button "Bulk assessment" is visible to all persons who open the assessment tool. Excepted are persons who open the course only in the role [Principal](../../basic_concepts/Roles/index.md#org), that is read-only, without being a member or administering the course.

![First step "Select course element" with the assessable course elements of the course and the link "Select"](../assets/assessment_tool_overview_bulk_assessment_wizard_v1_en.png){ class="shadow lightbox" title="Bulk assessment wizard · 2026.11.30" }

The guide ["How and where can I do a bulk assessment?"](../../../manual_how-to/bulk_assessment/bulk_assessment.md) describes the bulk assessment step by step.

## Further information {: #further_information}

**Further reading**<br>
[Assessment Management: Overview >](../Assessment_Management/index.md)<br>
[Members management >](../Members_management.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)<br>
[Course editor: Overview >](../Course_Editor/index.md)<br>
[Assessing performance: Overview >](../Assess/index.md)

[To the top of the page ^](#assessment_tool_overview)
