# How do I assess a test? {: #assessing_tests}

??? abstract "Objectives and content of this instruction"

    There is a test course element in the course, and the participants have taken the test.<br>
    How do you go about viewing, manually grading, commenting on, and finalizing the participants' test results? The following instructions will show you how.


??? abstract "Target group"

    [ ] Authors [x] Coaches  [ ] Participants

    [x] Beginners [x] Advanced users  [ ] Experts


??? abstract "Expected previous knowledge"

    * ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)
    * ["How do I proceed when creating a test?"](../test_creation_procedure/test_creation_procedure.md)
    * [Assessment tool >](../../manual_user/learningresources/Assessment_tool_overview/index.md)


---

## What does "assess a test" mean? {: #meaning}

It is possible to assess tests either automatically or manually in OpenOlat.

**Questions that can be assessed automatically** (e.g., single-choice, multiple-choice) can be assessed by the system immediately after submission.<br>
**Questions that require manual assessment** include, for example, open-ended text or drawing questions. These must be assessed by coaches. However, even questions that have already been automatically assessed can be reviewed.

As a coach, you can use the **assessment tool** to:

* View the test results of all participants
* Assess individual questions manually with points
* Manually override the total score and pass/fail status
* Leave comments for participants and other coaches
* Complete reviews individually or in a batch

By finalizing an assessment, you declare it finished. The person gets the status "Assessed". After that, the assessment can only be changed again after "Reopen assessment". Participants see the result only when the assessment is released, for example with "Finalize assessment and release".

[To the top of the page ^](#assessing_tests)

---

## How is an assessment order created and assigned? {: #assessment_order}

Whether an assessment order is created for a test depends on the setting "Correction" at the course element Test: does OpenOlat evaluate the test automatically, or does a person correct it by hand?<br>
For automatically evaluated tests, OpenOlat shows the result immediately. For manually corrected tests, OpenOlat creates an order. Course owners choose the variant under:<br> `Course > Administration > Course editor > Select course element Test > Tab "Test configuration" > Section "Correction"`

As a coach without ownership, you only change this setting if you have been granted the "Course editor" right in the course. You work on the order as soon as OpenOlat has created it.

OpenOlat creates the order as soon as a participant completes the test. Who receives it depends on the selected variant:

* **Manual by course coach/owner**: The order is listed for all coaches of the person and for the course owners, under `Coaching > Assessment orders > Segment "Open reviews"`.
* **Manual by correctors**: OpenOlat assigns the order to a person who is entered in the [correction workflow](../../manual_user/learningresources/Test_correction_workflow.md) of the learning resource Test. This variant is available as soon as the owners of the test have switched on the correction workflow in the learning resource Test. A person without membership in the course can also be a corrector. Correctors find the order as a grading assignment under `Coaching > Assessment orders > Segment "Grading assignments"`.

If no corrector is available at completion, the grading assignment waits with the status "Unassigned" under `Coaching > Order management > Segment "Grading assignments"`. There, owners of the test, learning resource managers or administrators assign it to a corrector, and it appears in that person's segment "Grading assignments".

The section [Creating assessment orders](../../manual_user/area_modules/Coaching_Assessment_Orders.md#create_assessment_orders) shows which setting fills which segment in the coaching.

[To the top of the page ^](#assessing_tests)

---


## How do I access my assessment orders (tests)? {: #access}

As a coach, you see the assessment orders of the people you coach, as a course owner the orders of all participants of the course. As a corrector, you see the grading assignments that are assigned to you.

Each test is assessed using an assessment form. There are three ways to access it:

### 1. Start directly in the course element {: #access_course_element}

As a coach or course owner, you see how far the participants are with the test when you click on a test course element. This is how you get to the assessment form of a person:

![Course element in the course menu, segment Participants and the row of the person to be assessed marked](assets/assessing_tests_access1a_v2_en.png){ class="shadow lightbox" title="Segment Participants in the course element Test · 2026.10.02" }

* **Course element**: Select the test course element in the course menu.
* **Segment "Participants"**: Select the segment "Participants" and click the name of a person in the list. The segments are the buttons that appear side by side above the view of the course element. The active segment is highlighted, and a click on another one, such as "Overview", switches the view below.
* **Assessment form**: You are taken to the assessment form of the entire test for this person.

![Icons Correct, View results and More actions at the test run, below it the assessment form](assets/assessing_tests_access1b_v2_en.png){ class="shadow lightbox" title="Assessment form of a person in the course element Test · 2026.10.02" }

Above the assessment form, OpenOlat lists all previous test runs of the person under "Test runs". Course owners also find the button "Reset data of test" below them.

In the **assessment form for the entire test**, you assess the entire test. You can:

* Assign points or overwrite points that have already been automatically assigned
* Assign "Passed" or "Not passed"
* Add comments for the participant
* Add assessment documents
* Leave comments for other coaches

With "Intermediate save" you save an interim state. You finalize the assessment with "Finalize assessment and release" or with "Finalize assessment", depending on whether it is to be released. If you are allowed to release assessments, you use the arrow next to "Intermediate save" and next to "Finalize assessment and release" to choose the variant with or without release.

The row of the current test run shows three icons:

* **Correct**: opens the questions of this test run. You grade each individual question in its **assessment form for the individual question**. This is the same view as in the [correction tool](#correction_tool) after selecting a person.
* **View results**: shows the results of the test run.
* **More actions**: opens a menu, among others with "Results as PDF", "Formatted Log", "Export log file" and "Invalidate". "Invalidate" declares the test run invalid. The log files let you trace the history of the test run.

If an assessment has been completed, the buttons shown change. You can then:

* edit the assessment again with "Reopen assessment"
* release the assessment with "Release" or withdraw the release with "Withdraw release", depending on whether it is released

[To the top of the page ^](#assessing_tests)

---

### 2. Get started by opening the assessment tool {: #access_assessment_tool}

The assessment tool can be accessed via<br>
`Course > Administration > Assessment tool`

The steps that follow are the same as when accessing the course element directly (see [the previous section](#access_course_element)). In the assessment tool, all assessable course elements of the entire course are displayed on the left. Select the relevant test course element, the segment "Participants" and there the name of a person.

At the end of each row, the icon "More actions" opens a menu. With "Show details / assess" you open the assessment form of the person, with "Correct" the correction of their test run. Depending on the status of the assessment, the menu offers further entries, such as "Finalize assessment", "Release", "Results as PDF" or "Reset number of attempts".

![More actions menu of a person with the marked entries Show details / assess and Correct](assets/assessing_tests_access2b_v2_en.png){ class="shadow lightbox" title="More actions menu in the segment Participants of the assessment tool · 2026.10.02" }

[To the top of the page ^](#assessing_tests)

---


### 3. Access through the Coaching site {: #access_coaching_tool}

If you see the **"Coaching" site in the main navigation**, you can also use it to assess the test course element.

The **Coaching** site displays pending assessment orders **across all courses**.
From the start page of the Coaching site, you can reach your assessment task in several ways: search for a specific person with the search field "Who do you want to coach?", open the people you coach with the tile "People", or display the pending orders with the tile "Assessment orders".

The steps that follow are then the same as when you start directly in the course element (see [the previous section](#access_course_element)).

Which setting fills which segment in the Coaching site is described in the section [Creating assessment orders](../../manual_user/area_modules/Coaching_Assessment_Orders.md#create_assessment_orders).

![Coaching site in the main navigation, search field and the tiles People and Assessment orders marked](assets/assessing_tests_access3a_v2_en.png){ class="shadow lightbox" title="Start page of the Coaching site · 2026.10.02" }

[To the top of the page ^](#assessing_tests)

---


## Automatic and manual assessment {: #automatic-manually}

Most question types can be graded automatically (e.g., single-choice, multiple-choice).
You accept the automatic assessment or override it with your own.

In addition, there are question types that must be graded manually because they cannot be evaluated automatically (e.g., the free-text input field).

A test is corrected automatically, by course coaches and owners, or by correctors. The course owners make this choice at the course element Test:<br>
`Course > Administration > Course editor > Course element Test > Tab "Test configuration" > Section "Correction"`

![Under Correction, you select whether OpenOlat, the course coaches and owners or correctors assess the test](../../manual_user/learningresources/assets/course_element_test_correction_v2_en.png){ class="shadow lightbox" title="Section Correction in the Test configuration tab · 2026.10.02" }

What the three variants do is described on the page [Set up a test](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md#section_correction).

[To the top of the page ^](#assessing_tests)

---


## The assessment form {: #assessment_form}

**For each question** on a test, there is an assessment form in OpenOlat for each course participant.

There is also an assessment form for the **entire test course element**. <br>
See [Start directly in the course element](#access_course_element)

There you can:

* Provide brief feedback (comments for participants)
* Give points
* Define "Passed"/"Not passed"
* Define sharing results with students
* Leave comments for other coaches
* Distribute assessment documents
* Complete an assessment

[To the top of the page ^](#assessing_tests)

---


## The correction tool {: #correction_tool}

In OpenOlat, a distinction is made between assessment tool and correction tool. The correction workflow is a third, separate thing:

* **Assessment tool**: Here coaches and course owners assess all assessable course elements of a course.
* **Correction tool**: A tool only for tests, in which coaches and course owners correct a test question by question. You open it in the assessment tool.
* **Correction workflow**: A function of the learning resource Test, which its owners switch on there. OpenOlat creates grading assignments and assigns them to correctors. Correctors are the people whom the owners enter in the correction workflow of the test. Unlike coaches, they do not need a membership in the course. If the correction "Manual by correctors" is set at the course element Test, the assessment tool does not show the button "Correction tool" for this test. The correction then runs only via the grading assignments.

The **assessment tool** can be used to assess various **assessable course elements**:

* Check list
* Assessment
* Portfolio task
* Course element "Structure", as well as the entire course
* Integrated external components such as SCORM
* Task and group task
* Tests
* Video task, only in the mode "Test: Identify situations"

For tests, the correction tool is also available, which allows you to grade tests question by question. You open it in the assessment tool:<br>
`Course > Administration > Assessment tool > Select course element > Segment "Participants" > Button "Correction tool"`

![Course element, segment Participants and button Correction tool above the list marked](assets/assessing_tests_correction_tool1_v2_en.png){ class="shadow lightbox" title="Segment Participants in the assessment tool · 2026.10.02" }

OpenOlat shows the button "Correction tool" if the correction "Manual by course coach/owner" is set at the course element, or if the test contains questions that must be corrected manually. With the variant "Manual by correctors", the button is missing: the correction then runs via the grading assignments.

If assessments have already been finalized, the button first opens the dialog "Reopen closed assessments". With "Reopen assessment" you reopen the finalized assessments for a new correction, with "See correction read only" you see the correction without changing anything.

It allows two ways of correcting:

1. **Select a specific question** and grade that question for all participants.
2. **Select a participant** and then grade all of that participant’s questions one by one before moving on to the next participant.

You choose the way with the switch "Questions" or "Participants". The question list shows for each question how many answers are corrected automatically or manually and how many are still to correct or to review. The tabs above the list filter it:

* **All**: all questions of the test
* **To be corrected**: questions that must be corrected manually and still have uncorrected answers
* **To review**: questions with answers that someone has marked with "Mark for review"
* **Manual**: questions that must be corrected manually
* **Adjusted**: automatically assessed questions whose points someone has changed with "Override score"

In the mode "Participants", the same tabs filter the list of persons. With the button "Save results as completed" below the list you finalize the assessments.

![Switch Questions and Participants and the tabs from All to Adjusted marked, below them the question list with an open correction for the essay question](assets/assessing_tests_correction_tool_process1_v3_en.png){ class="shadow lightbox" title="Question list in the correction tool · 2026.12.18" }

In the assessment form for the individual question, you assign the points, write a comment, upload an assessment document or set "Mark for review". For automatically assessed questions, you change the assigned points with "Override score".

![Answer to an essay question and below it its assessment form with the status To be corrected, score, comment and Mark for review](assets/assessing_tests_correction_tool_process2_v3_en.png){ class="shadow lightbox" title="Assessment form of a single question in the correction tool · 2026.12.18" }

Whether the correction tool shows the names of the participants or the "Participant identifier" instead is set by system administrators in the system administration: `Administration > e-Assessment > Test > Segment "Correction"`. The anonymous display with the participant identifier is preset. Find out more: [e-Assessment Administration: Test](../../manual_admin/administration/e-Assessment_Test.md#tab_correction)

The grading assignments offer a second way to an anonymous correction: in the correction workflow of the learning resource Test, the owners of the test select the option "Anonymous" under "Identity of examinees". The correctors then correct without seeing the names of the participants. You can learn more about this in the how-to guide [How do I correct a test anonymously in OpenOlat? >](../../manual_how-to/assessing_tests_anonymously/assessing_tests_anonymously.md)

[To the top of the page ^](#assessing_tests)

---


## Rating systems {: #rating_systems}

By default, every question in OpenOlat is assessed with points.

The points for each question are added to the total score of the course element.

If the option "Levels/Grading" is switched on at the course element, a rating scale converts the total score into

* Grades (details are configurable, e.g., 1-6 or 6-1)
* Rating terms (e.g., "very good", "good", etc., or A1, B1, etc., for language levels)
* Graphical rating (e.g., various emojis)

Which rating system applies is set by the course owners in the course editor. People who assess cannot change the setting.<br>
[Find out more >](../../manual_user/learningresources/Assessment_translate_points_in_grades.md)

[To the top of the page ^](#assessing_tests)

---


## Bulk actions: edit multiple participants at once {: #bulk_action}

The assessment tool offers **bulk actions** to set the status of multiple participants at once without having to open each person's profile individually.

* In the participant list, select the **checkboxes** for the desired participants in the first column. If you select the checkbox in the header row, all checkboxes in that column will be selected.
* Once at least one person has been selected, several buttons for bulk actions will appear above the table.
* Select one of the actions.

Which bulk actions appear depends on the configuration of the course element and on your rights. For a test, they are for example "Finalize assessment", "Release", "Withdraw release", "Test Statistics", "Export results", "Correction tool", "Grant assessment inspection", "E-Mail" and "Reset data".

![Bulk actions above the list marked, as soon as the checkboxes of two people are selected](assets/assessing_tests_bulk_actions_v2_en.png){ class="shadow lightbox" title="Bulk actions in the segment Participants of the assessment tool · 2026.10.02" }

[To the top of the page ^](#assessing_tests)

---


## Checklist {: #checklist}

- [x] Did all course participants take the test?
- [x] Has the latest permitted editing time already passed?
- [x] Is it clear who evaluates the test results?
- [x] Should someone who isn't enrolled in the course be the one to correct it?
- [x] Should grading assignments be issued?
- [x] Was the test configured to be graded automatically, or should it be graded manually?
- [x] Does the test consist solely of questions that can be graded automatically?

[To the top of the page ^](#assessing_tests)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[How do I proceed when I create a test? >](../test_creation_procedure/test_creation_procedure.md)<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)<br>
[Test: Correction workflow >](../../manual_user/learningresources/Test_correction_workflow.md)<br>
[Coaching - Assessment Orders >](../../manual_user/area_modules/Coaching_Assessment_Orders.md)<br>
[Set up a test >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.md)<br>
[How do I correct a test anonymously in OpenOlat? >](../../manual_how-to/assessing_tests_anonymously/assessing_tests_anonymously.md)<br>
[Levels/Grading >](../../manual_user/learningresources/Assessment_translate_points_in_grades.md)

**Further reading**<br>
[Assessment tool: Participants >](../../manual_user/learningresources/Assessment_tool_tab_Users.md)<br>
[Assessment of learners >](../../manual_user/learningresources/Assessment_of_learners.md)<br>
[Assessment of course modules >](../../manual_user/learningresources/Assessment_of_course_modules.md)<br>
[Creating Tests >](../../manual_user/learningresources/Test/index.md)<br>
[Tests at course level >](../../manual_user/learningresources/Tests_at_course_level.md)<br>
[Configure tests >](../../manual_user/learningresources/Configure_tests.md)<br>
[Assessing tests >](../../manual_user/learningresources/Assessing_tests.md)<br>
[The assessment form >](../../manual_user/learningresources/The_assessment_form.md)<br>
[Assessment tool - reset data >](../../manual_user/learningresources/Assessment_tool_reset_data.md)

**youtube**<br>
:octicons-device-camera-video-24: **Video introduction (German)**: [Overview Testing](<https://www.youtube.com/embed/fkqH41-8CaI>){:target="_blank"}<br>
:octicons-device-camera-video-24: **Video introduction (German)**: [How do tests work in OpenOlat?](<https://www.youtube.com/embed/M0p3UKaEOlg>){:target="_blank"}

[To the top of the page ^](#assessing_tests)
