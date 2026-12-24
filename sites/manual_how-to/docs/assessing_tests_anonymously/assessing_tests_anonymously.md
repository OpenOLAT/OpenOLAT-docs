# How do I correct a test anonymously in OpenOlat? {: #assessing_tests_anonymously}

??? abstract "Objectives and content of this instruction"

    This guide shows owners of a test how to set up an anonymous correction. It shows coaches and correctors how to correct a test anonymously.


??? abstract "Target group"

    [x] Authors [x] Coaches  [ ] Participants

    [ ] Beginners [x] Advanced users  [x] Experts


??? abstract "Expected previous knowledge"

    * [How do I proceed when I create a test? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)
    * You are familiar with the assessment tool in OpenOlat.
    * As a coach, you have already corrected tests in OpenOlat.


---

## Why anonymous correction? {: #case_study}

As an author or course owner, you have added a "Test" course element to your course. You want correctors to be unable to see the names of the test takers during the correction, in order to ensure the most unbiased assessment possible.

OpenOlat offers two ways to do this. Which one applies depends on the "Correction" setting of the course element Test:

* "Manual by correctors": The correctors from the correction workflow of the test learning resource correct their grading assignments in Coaching. Whether they see the names is defined by the owners of the test with the "Anonymous" option in the correction workflow.
* "Manual by course coach/owner": Coaches and owners of the course correct in the correction tool of the course element. Whether the correction tool shows names is defined by system administrators for the whole OpenOlat instance.


[To the top of the page ^](#assessing_tests_anonymously)

---


## Setting up anonymous correction in OpenOlat {: #configuration}

If correctors are to correct a test anonymously, the owners of the test set up the correction workflow in the test learning resource. The "Anonymous" option under "Identity of examinees" applies to all grading assignments of this test. All settings of the correction workflow are described on the page [Test: Correction workflow](../../manual_user/learningresources/Test_correction_workflow.md).

The prerequisite is that system administrators have switched on the correction workflow for the instance: `Administration > e-Assessment > Test > Segment "Correction workflow"`. This is the default.

### Step 1: Open the test learning resource {: #step-1}

Select the relevant test learning resource. There are two ways to do this:

- You can select the test learning resource directly in the authoring area.<br>
- Or, in the course editor, select the course element Test and open the test learning resource in the "Test configuration" tab by clicking "Edit learning resource".

### Step 2: Open the correction workflow {: #step-2}

Open the correction workflow in the test learning resource:<br>
`Test > Administration > Correction workflow`


### Step 3: Switch on the correction workflow {: #step-3}

Three buttons appear side by side at the top: the segments "Configuration", "Correctors" and "Assignments". The active segment is highlighted, and a click on another one switches the view below.

In the segment "Configuration", switch on the "Correction workflow" checkbox.


### Step 4: Define anonymous correction and deadlines {: #step-4}

Once the correction workflow is switched on, the further fields appear. Under "Identity of examinees", select "Anonymous" or "Reveal examinees name during grading". With "Anonymous", the names stay hidden from the correctors.

![Option Anonymous under Identity of examinees highlighted, below it notification, grading period and two reminders](assets/assessing_tests_anonymously_workflow_tab_config2_v2_en.png){ class="shadow lightbox" title="Segment Configuration in the correction workflow · 2026.10.02" }

Under "Notify about new grading assignments", you define when the correctors learn about new assignments: "Immediately after test submission" or "Once a day at night". The fields "Grading period", "1 reminder after" and "2 reminder after" count in working days from Monday to Friday. The grading period starts when the assignment is created. Enter the smallest number for the first reminder, a larger one for the second reminder and the largest one for the grading period, for example 5, 8 and 10.

If you enter a grading period, "Notification subject" and "Notification body" are mandatory fields. If you enter a reminder, its fields "Reminder subject" and "Reminder body" are mandatory as well. With "Choose language template", you insert prepared texts in a language of your choice.


### Step 5: Save the configuration {: #step-5}

Save the configuration with "Save".

### Step 6: Enter the correctors {: #step-6}

In the segment "Correctors", you add the people who are to correct this test learning resource with "Add corrector". A wizard guides you through search, confirmation and notification. You can enter people with any role in OpenOlat.

At the end of each row, the "More actions" icon opens a menu with "Show assignments", "Send e-mail", "Download report", "Set absence leave", "Deactivate" and "Remove". For a deactivated person, the menu shows "Activate" instead of "Deactivate" and "Set absence leave".

![Button Add corrector and the open More actions menu of a corrector with six entries](assets/assessing_tests_anonymously_workflow_tab_correctors1_v2_en.png){ class="shadow lightbox" title="Segment Correctors in the correction workflow · 2026.10.02" }

### Step 7: Set the correction at the course element {: #step-7}

Check the "Correction" setting of the course element Test in the course:<br>
`Course > Administration > Course editor > Select course element Test > Tab "Test configuration" > Section "Correction"`

![There are three options under Correction, for anonymous correction select the bottom one, Manual by correctors](../../manual_user/learningresources/assets/course_element_test_correction_v2_en.png){ class="shadow lightbox" title="Section Correction in the Test configuration tab · 2026.10.02" }

Select the bottom option "Manual by correctors". With this option, OpenOlat creates a grading assignment after each completed test, and the correction runs through these assignments. If another option is selected, the course editor points this out with a warning.

### Step 8: Follow the state of the grading assignments {: #step-8}

In the segment "Assignments" of the test learning resource, you see the processing status of the grading assignments of all correctors. The filters narrow down the list, for example by "Corrector", "Status / Deadline" or "Grading period". By default, the "Status / Deadline" filter shows the assignments with "Unassigned" and "Open". The "Deadline" column shows the remaining days. If no grading period is entered, it shows the state of the assignment, for example "Assigned". With "Report", you download the state of the grading assignments as an Excel file.

If the "Anonymous" option is set for the test, the list names only the correctors.

![Filter Status / Deadline with Unassigned and Open and the Deadline column highlighted, the rows name the corrector](assets/assessing_tests_anonymously_workflow_tab_assignments_v2_en.png){ class="shadow lightbox" title="Segment Assignments in the correction workflow · 2026.10.02" }

[To the top of the page ^](#assessing_tests_anonymously)

---


## Anonymous correction in the correction tool {: #correction}

If the correction of the course element Test is set to "Manual by course coach/owner", or if the test contains questions that a person has to correct, coaches and owners of the course correct the tests themselves. They work in the course, in the course element Test, with the correction tool. With "Manual by correctors", the course element shows no "Correction tool" button, and the correction runs through the [grading assignments](#correction_by_correctors).

Whether the correction tool shows the names of the participants is defined by system administrators in the system administration for the whole OpenOlat instance: `Administration > e-Assessment > Test > Segment "Correction"`, field "Correction tool" with the option "Anonymous". The anonymous display is preset. The "Anonymous" option in the correction workflow of the test learning resource has no effect here. Find out more: [e-Assessment Administration: Test](../../manual_admin/administration/e-Assessment_Test.md#tab_correction)

You open the correction tool in the course element:<br>
`Course > Course element Test > Segment "Participants" > Button "Correction tool"`

![Course element Test in the navigation of the course, segment Participants and button Correction tool highlighted](assets/assessing_tests_anonymously_correction_tool1_v2_en.png){ class="shadow lightbox" title="Segment Participants in the course element Test · 2026.10.02" }

Alternatively, you can also access the correction tool via the assessment tool:<br>
`Course > Administration > Assessment tool > Course element Test > Segment "Participants" > Button "Correction tool"`

![Course element Test in the navigation of the assessment tool, segment Participants and button Correction tool highlighted](assets/assessing_tests_anonymously_correction_tool2_v2_en.png){ class="shadow lightbox" title="Course element Test in the assessment tool · 2026.10.02" }

If assessments have already been finalized, the button first opens the dialog "Reopen closed assessments". With "Reopen assessment" you reopen the finalized assessments for a new correction, with "See correction read only" you see the correction without changing anything.

In the correction tool, you choose with the toggle how you correct:

1. **Questions**: You select a specific question and correct that question for all participants.
2. **Participants**: You select a person and correct all of that person's questions one by one before moving on to the next person. After the selection, OpenOlat first shows the list of questions of this person.

![Toggle Questions and Participants highlighted, the list of questions shows an open correction for the essay question](assets/assessing_tests_anonymously_correction_tool_process1_v2_en.png){ class="shadow lightbox" title="Questions view in the correction tool · 2026.10.02" }

In the opened question, you switch between the questions with "Back" and the selection list of questions. With "Back to overview", you return to the list. Below, you award the points in the assessment form.

![Toggle set to Participants, above it Back, selection list of questions and Back to overview highlighted, below it the assessment form of the question](assets/assessing_tests_anonymously_correction_tool_process2_v2_en.png){ class="shadow lightbox" title="Single question in the correction tool · 2026.10.02" }

If the anonymous display is switched on, you see no names in the correction tool. Instead, the "Participant identifier" column shows an identifier of six letters in the format ABC-DEF. OpenOlat assigns the identifier per person and course element, and it stays the same. This allows you to recognize the same person across different questions without knowing their name.

![Participant identifier column with four identifiers in the format ABC-DEF instead of names](assets/assessing_tests_anonymously_correction_tool_process3_v2_en.png){ class="shadow lightbox" title="Participants view in the correction tool · 2026.10.02" }


!!! note "Note"

    For information on **cross-course** correction, see also [Coaching >](../../manual_user/area_modules/Coaching/index.md)


[To the top of the page ^](#assessing_tests_anonymously)

---


## Correction by correctors {: #correction_by_correctors}

If you are entered as a corrector in the correction workflow of a test, you find the tests you are to correct as grading assignments in Coaching. If the "Anonymous" option is set for the test, you correct without seeing the names of the assessed persons.

You open your assignments under:<br>
`Coaching > Assessment orders > Segment "Grading assignments"`

With "Grade", you open an assignment. With the "Anonymous" option, the columns "Username", "First name" and "Last name" of the assessed person show a dash.

![Segment Grading assignments and link Grade highlighted, the columns Username, First name and Last name show only a dash](assets/assessing_tests_anonymously_corrector_assignments_v1_en.png){ class="shadow lightbox" title="Segment Grading assignments under Assessment orders · 2026.10.02" }

If you are only a corrector, the list "My grading assignments" appears directly below the title "Assessment orders".

After you click "Grade", OpenOlat shows the questions of the assessed person. Instead of the name, the title shows the identifier in the format ABC-DEF, for example `Participant: DCK-URY`. Click a question to open the answer and the assessment form. With "Save results as completed", you complete the entire assignment at the end.

![Title with the identifier DCK-URY, the question Gewaltenteilung and the button Save results as completed highlighted](assets/assessing_tests_anonymously_corrector_overview_v1_en.png){ class="shadow lightbox" title="Questions of a grading assignment · 2026.10.02" }

In the question, you enter the "Score" and add a "Comment" or "Assessment documents" if needed. With "Save", you stay in the question, with "Save and next" you move to the next question, with "Save and back to overview" you return to the list of questions. "Save and next" only appears if another question follows.

![Field Score and the buttons Save and Save and back to overview highlighted](assets/assessing_tests_anonymously_corrector_grading_v1_en.png){ class="shadow lightbox" title="Assessment form in the grading assignment · 2026.10.02" }

The assignment is only completed in the list of questions: With "Save results as completed" and the confirmation in the following dialog, OpenOlat sets the grading assignment to done.

Find out more about grading assignments in Coaching: [Coaching - Assessment Orders](../../manual_user/area_modules/Coaching_Assessment_Orders.md#tab_grading_assignments)

[To the top of the page ^](#assessing_tests_anonymously)

---


## Checklist {: #checklist}

- [x] Has the correction workflow been enabled in the test learning resource?
- [x] Has a decision been made as to whether the correctors should know the participants' names?<br>
    `Test > Administration > Correction workflow > Segment "Configuration"`
- [x] Has a grading period been set?<br>
    `Test > Administration > Correction workflow > Segment "Configuration"`
- [x] Have the various notifications to the correctors been configured?<br>
    `Test > Administration > Correction workflow > Segment "Configuration"`
- [x] Have all correctors been selected and added?<br>
    `Test > Administration > Correction workflow > Segment "Correctors"`
- [x] Is the correction of the course element Test set to "Manual by correctors"?<br>
    `Course > Administration > Course editor > Select course element Test > Tab "Test configuration" > Section "Correction"`

[To the top of the page ^](#assessing_tests_anonymously)

---


## Further information {: #further_information}

[How do I proceed when I create a test? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)<br>
[Test: Correction workflow >](../../manual_user/learningresources/Test_correction_workflow.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.md)<br>
[Coaching - Overview >](../../manual_user/area_modules/Coaching/index.md)<br>
[Coaching - Assessment Orders >](../../manual_user/area_modules/Coaching_Assessment_Orders.md)<br>
[How do I assess a test? >](../../manual_how-to/assessing_tests/assessing_tests.md)<br>
[Assessment tool >](../../manual_user/learningresources/Assessment_tool_overview/index.md)

[To the top of the page ^](#assessing_tests_anonymously)
