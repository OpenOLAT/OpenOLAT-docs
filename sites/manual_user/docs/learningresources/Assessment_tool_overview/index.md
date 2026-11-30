# Assessment tool - overview {: #assessment_tool_overview}

The assessment tool is the central place for the assessments of a course. Course owners, coaches and members with the right ["Assessment tool"](../Members_management.md#right_assessment_tool) see all assessable course elements of the course here and assess the participants.

You open the assessment tool under `Course > Administration > Assessment tool`. The overview appears first: it shows how the course is doing and which assessments and actions are pending. This way you quickly see what needs to be done. From the overview you get to the assessments of the individual course elements and persons.

![Start page of the assessment tool that shows at a glance how the course is doing, which exam is coming up and what still needs to be assessed or released](../assets/assessment_tool_overview_v1_en.png){ class="shadow lightbox" title="Overview of the assessment tool · 2026.11.27" }

The following sections first describe the areas of the overview, then the further entries in the menu on the left and the buttons at the top right.

## Profile

Name | Assessment tool
---------|----------
Available since | Release 7.1 or earlier

## "Overview" of the assessment tool

### "Open reviews" (Overview)

Here you see at a glance for whom reviews are open and how many course elements still need to be reviewed for the respective person. If only one course element is open, it is listed directly. A click on the course element opens the review.

![2 open reviews, per course element with the name of the person](../assets/open_reviews.jpg){ class="shadow lightbox" title="Area Open reviews" }

The overview only shows the open reviews; completed reviews do not appear here.

### "Reviews to release" (Overview)

If there are reviews in the course that are not yet visible to the participants, they appear here.

![One review in a test that the participant does not see yet](../assets/review_to_release.jpg){ class="shadow lightbox" title="Area Reviews to release" }

### "Participants" (Overview)

This area shows how many participants, groups and curriculum elements the course has.

If "passed" is configured for the entire course, the area shows how many course members have passed and not passed the course. If points are activated in the course, you also see the distribution of points.

![Area Participants of the overview: how many participants and groups the course has, how many have passed, how the scores are distributed and how each group is doing](../assets/assessment_tool_overview_participants_v1_en.png){ class="shadow lightbox" title="Area Participants in the overview of the assessment tool · 2026.11.30" }

### "Assessment mode" (Overview)

If an exam in [assessment mode](../Assessment_mode.md) is planned for the course or an exam is currently running, the assessment tool shows it in this area. The area exists as long as the course has an exam that has not yet ended, and if system administrators have enabled the assessment mode in the system administration: `Administration > e-Assessment > Assessment management > Segment "Assessment management configuration"`, switch "Enable assessment mode".

![Running exam with the button "Prüfung beenden" in the banner and in the area, below two scheduled exams with start and end](../assets/Pruefng1_Bewertungswerkzeug1.jpg){ class="shadow lightbox" title="Area Assessment mode" }

From the day of the exam or from the prep time, a line next to the exam shows how many of the persons the exam applies to are already in OpenOlat, for example "1 of at most 2 participants are waiting for assessment start." What the two numbers count and when the line appears is described in the section [How many participants are already there](../Assessment_mode.md#participant_count).

If the exam has a manual start, the area shows the button "Start exam" from the day of the exam and, after the start, the button "Finish exam". Coaches only see these buttons with an additional right. Who sees the buttons is described in the section [Who can start and finish an exam manually](../Assessment_mode.md#start_stop_rights).

![Scheduled exam with manual start, one of two persons is waiting, below the button "Start exam"](../assets/start_exam.jpg){ class="shadow lightbox" title="Area Assessment mode before the start" }

### "Notifications"

Here coaches subscribe to e-mail notifications with the "Subscribe" switch: "New test results" reports new results in assessable course elements, "New certificates" newly issued certificates, provided certificates are activated in the course.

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

With the button "Reset data" at the top right you reset the data of participants. A wizard guides you through the selection: the entire course or individual course elements, all or selected participants.

[Find out more >](../Assessment_tool_reset_data.md)

## Bulk assessment [:octicons-tag-16:{ title="from Release 9.2 (OO-852)" }](https://track.frentix.com/issue/OO-852) {: #mass_assessment}

If you have to assess many participants at once, for example after an exam on paper, use the bulk assessment. You submit points, status, comments and return files for several participants in one step instead of opening each person individually.

You open the bulk assessment with the button "Bulk assessment" at the top right of the assessment tool. The page "Planned bulk assessments" lists the bulk assessments that are still to be executed. With "Start new bulk assessment" you open the wizard. In the wizard you select the course element, upload the data and define whether OpenOlat executes the assessment "Immediately" or "Later, scheduled by date". The course elements "Assessment", "Task", "Group task" and "Video task" are available if they provide for points, passed, a comment or return files.

In the step "Assessment values" you paste the values line by line, separated by tab or comma, for example copied from Excel. Return files are files that participants receive back as a correction in a task. You upload them as a ZIP archive with one subfolder per person.

The button is visible to all persons who open the assessment tool. Excepted are persons who open the course only in the role [Principal](../../basic_concepts/Roles/index.md#org), that is read-only, without being a member or administering the course.

![First step "Select course element" with the assessable course elements of the course and the link "Select"](../assets/assessment_tool_overview_bulk_assessment_wizard_v1_en.png){ class="shadow lightbox" title="Bulk assessment wizard · 2026.11.30" }

The guide ["How and where can I do a bulk assessment?"](../../../manual_how-to/bulk_assessment/bulk_assessment.md) describes the bulk assessment step by step.

## Further information {: #further_information}

**Further reading**<br>
[Assessment Management: Overview >](../Assessment_Management/index.md)<br>
[Members management >](../Members_management.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)

[To the top of the page ^](#assessment_tool_overview)
