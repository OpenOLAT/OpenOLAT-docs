# How do I exchange a test? {: #exchange_tests}

??? abstract "Objectives and content of this instruction"

    This guide shows you how to replace a test learning resource in a "Test" course element with another one and what preparations are necessary if participants have already taken the test.


??? abstract "Target group"

    [x] Authors [x] Coaches  [ ] Participants

    [x] Beginners [x] Advanced users  [ ] Experts


??? abstract "Expected previous knowledge"

    * ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)
    * ["How do I proceed when I create a test?"](../test_creation_procedure/test_creation_procedure.md)
    * [Assessment tool - overview](../../manual_user/learningresources/Assessment_tool_overview/index.md)

---


## What do I need to know before the exchange? {: #situation}

A "Test" **course element** always references a test **learning resource**. During the exchange, this reference is changed to a different learning resource. The previous test learning resource remains in the system: it is simply unlinked from the course element, and a new test learning resource is linked in its place.

**The main issue:** If participants have already started or completed the test, there is assessment data that is based on the content of the old test (questions, scores). After the exchange, this data may no longer match the new test. This can lead to inconsistencies in the assessment.

**Example:**<br>
You want to add an extra question to a test. Anyone who took the test before could not earn points for this question. For this reason, a test can only be edited to a limited extent as soon as someone has started it as a participant. You can still correct titles and the texts of questions and answers. Questions of the types "Hottext" and "Gap FIB text" are the exception: leave their text unchanged. From then on, the set of questions, the scores and the correct solutions are fixed.

As a rule of thumb, therefore:

* **Nobody has started the test yet:** You can exchange the test directly, see [Step 3](#exchange_resource).
* **Participants have already started the test:** First check the [existing test data](#check_existing_data) and decide whether everyone has to [take the new test again](#reset_data). With the controlled replacement, OpenOlat archives the previous data.

[To the top of the page ^](#exchange_tests)

---


## Where do I make the exchange? {: #exchange}

The exchange takes place in the **course editor**. To do this, you need the **course owner** role or the appropriate permission to edit the course.

To open the course editor, go to:<br>
`Course > Administration > Course editor > Course element "Test" > Tab "Test configuration"`

!!! tip "Requirement"

    The new test learning resource must already exist in the system, either created by you or shared by someone else. Alternatively, you import it as a test file during the exchange. You cannot create a new test learning resource during the exchange.


[To the top of the page ^](#exchange_tests)

---


## Step 1: Check existing test data {: #check_existing_data}

Before replacing the test, you should use the **assessment tool** to get an overview of the existing test data.

1. Open the assessment tool via `Course > Administration > Assessment tool`.
2. In the left sidebar, select the test course element whose test you want to replace.
3. Select the segment "Participants". The segments are the buttons that appear side by side above the view of the course element, among them "Overview" and "Participants". The active segment is highlighted, and a click on another one switches the view below.
4. Check the table to see if any participants have already started or completed the test, and how many (columns **"Attempts"** and **"Status"**). The status "To review" means that the person has submitted the test.

![The Attempts and Status columns show for each person whether the test is not started, started or already submitted for correction](assets/exchange_tests_check_data_v1_de.png){ class="shadow lightbox" title="Participants of a test in the assessment tool" }

!!! info "Important"

    If **all** participants have the status **"Not started"** and the "Attempts" column is empty, proceed directly to [step 3](#exchange_resource). If at least one person has started the test, first decide in [step 2](#reset_data) whether to reset the data.


[To the top of the page ^](#exchange_tests)

---


## Step 2: Should all participants have to take the new test again? {: #reset_data}

Even if only one person has "clicked through" the test "just to try it out", the test learning resource is already considered "used" and can only be edited to a limited extent. OpenOlat cannot tell whether the test attempt was serious or not.

In such a case, reset the participants' data. The participants then start the test over and no longer see earlier attempts and results. The test learning resource is still considered used, however, and can only be edited to a limited extent.

To do this, use the **Reset data** button. You can select the "Test" course element directly in the course or in the assessment tool:<br>
`(Assessment tool >) Select course element "Test" > Segment "Participants" > Select participants > Button "Reset data"`

Among others, course owners and persons who have been assigned the "Assessment tool" right in the course may reset data. Coaches without this right do not see the button.

You can also reset only the tests of certain individuals.

* To do this, select one (or more, or all) of the names in the list.
* Once at least one name is selected, a "Reset data" button appears above the list, along with other options.
* This then resets only the data of the selected participants.

![After all participants are selected, the Reset data button appears above the list](assets/exchange_tests_reset_data_v1_de.png){ class="shadow lightbox" title="Segment Participants in the Test course element" }

Depending on the course element, OpenOlat resets the following data:

* Progress
* Number of attempts
* Test runs
* Points and success status
* Release assessment
* Reminders

!!! warning "Attention"

    Resetting test data is **irreversible**. When resetting, a corresponding archive file with the relevant data is created and downloaded afterwards. The archive is also available as a download in the participant's evidence of achievement record.

For more information, see the user manual under:<br>
[Assessment tool - reset data >](../../manual_user/learningresources/Assessment_tool_reset_data.md)

[To the top of the page ^](#exchange_tests)

---

## Step 3: Exchange learning resources {: #exchange_resource}

1. Open the course editor and select the relevant "Test" course element.
2. Select the "Test configuration" tab. If the test learning resource is already in use, OpenOlat displays the note "The learning resource is already used for the assessment. Editing is limited."
3. Click the "Replace" button and select an existing test learning resource. Via the arrow next to "Replace", you import a test file instead.

![Note about the learning resource already in use and the Replace button with the arrow for the import](assets/exchange_tests_exchange1_v1_de.png){ class="shadow lightbox" title="Test configuration tab in the course editor" }

If the course element cannot be published, OpenOlat refuses the replacement with the message "Before the test resource can be replaced, the course element must be publishable."

If the course element has already been published, OpenOlat opens the "Replace test" dialog. It shows the current and the new test side by side and offers two options under "Replacement options":

* **Controlled replacement**
* **Replace only**

![Replacement options with their impact, comparison of the properties of both tests and confirmation before replacing](assets/exchange_tests_exchange2_v1_de.png){ class="shadow lightbox" title="Replace test dialog" }


|                   | Controlled replacement |  Replace only  |
| ----------------- | ------------------------ | ------------------------ |
| **Ongoing and suspended test runs:** | are collected and marked as invalid | are collected and marked as invalid |
| **Finished test runs:** | are marked as invalid | remain valid |
| **Existing assessments:** | are deleted | remain unchanged |
| **Publication:** | To avoid inconsistent test data, the course element is published immediately | To avoid inconsistent test data, the course element is published immediately   |

With a controlled replacement, OpenOlat first creates an archive file with the data of the course element and downloads it.

Under "Properties of the test resources", the dialog compares the two tests, for example the question types and the achievable points. It marks differences in the "Message" column.

Finally, activate the checkbox "I understand the impact and would like to replace the test." and click "Replace and publish".

[To the top of the page ^](#exchange_tests)

---

## Publish course {: #publish}

After working in the course editor, you normally publish a course yourself and then exit the editor. Until then, you can discard the changes you have made.

When you exchange the test via the "Replace test" dialog, OpenOlat publishes the course element immediately with the "Replace and publish" button, so that no data inconsistencies arise. A separate "Publish" step is not necessary in this case.

If the course element has never been published, OpenOlat replaces the test learning resource without this dialog. Then publish the course as usual.

[To the top of the page ^](#exchange_tests)

---

## Checklist {: #checklist}

- [x] Is it absolutely necessary to replace the test learning resource?
- [x] Could the course be copied, with the option "Copy" for the test? (Only this creates an unused test learning resource. With "Reuse", the copy uses the same test.)
- [x] Has the new test learning resource already been created in the authoring area?
- [x] Have participants already taken the previous test? Is data available?
- [x] Is it possible to reset the test data?
- [x] Should existing test data be completely deleted?
- [x] Has an archive of the data collected so far been created?
- [x] Was the archive file saved in a suitable location?
- [x] Should the course participants be informed about the new version of the test?

[To the top of the page ^](#exchange_tests)

---


## Further information {: #further_information}

["How do I create my first OpenOlat course?" >](../my_first_course/my_first_course.md)<br>
["How do I proceed when I create a test?" >](../test_creation_procedure/test_creation_procedure.md)<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)<br>
[Assessment tool - reset data >](../../manual_user/learningresources/Assessment_tool_reset_data.md)<br>
[Creating Tests >](../../manual_user/learningresources/Test/index.md)<br>
[Course Element "Test" >](../../manual_user/learningresources/Course_Element_Test/index.md)<br>
["How do I prepare an online exam?" >](../exam_preparation/exam_preparation.md)

[To the top of the page ^](#exchange_tests)
