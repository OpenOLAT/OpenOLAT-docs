# How and where can I do a bulk assessment? {: #bulk_assessment}

??? abstract "Objectives and content of this instruction"

    As a coach, you usually evaluate individual performances and individual participants.
    Sometimes, however, you increase your efficiency by using the bulk assessment. This guide shows you how to do it.

??? abstract "Target group"

    [ ] Authors [x] Coaches  [ ] Participants

    [ ] Beginners [x] Advanced users  [x] Experts


??? abstract "Expected previous knowledge"

    * Experience with the assessment tool

---

## What is a bulk assessment? {: #what-is-a-bulk-assessment}

With a bulk assessment you may assess several participants with the [assessment tool](../../manual_user/learningresources/Assessment_tool_overview/index.md) at a time of your choice at once.

Bulk assessments can be done for the [assessable course elements](../../manual_user/learningresources/Course_Elements/index.md)

* course element "Task",
* course element "Group task",
* course element "Assessment" and
* course element "Video task".

For course elements "Task" and "Assessment" you may also do a bulk assessment for groups used in these elements.

## Who can do a bulk assessment? {: #who-can-do-a-bulk-assessment}

A bulk assessment can be performed by all persons who are otherwise authorized to assess. These are primarily the coaches of a course.

!!! note "Note"

    Depending on the configuration of a course element, different options are available.

    If the option "Assessment" is not activated in the course element, no bulk assessment can be carried out.

    The course element must be configured so that at least one of the following options is activated:

    * Score
    * Passed
    * Comment
    * Files



## Where do you start a bulk assessment? {: #where-do-you-start-a-bulk-assessment}

You start the bulk assessment in the assessment tool of the course:<br>
`Course > Administration > Assessment tool`

There are two ways:

* The button "Bulk assessment" at the top right opens the overview of bulk assessments. With the button "Start new bulk assessment", the [wizard](#how-do-i-proceed-after-the-start) begins at step 1, in which you choose the course element.
* For the course elements "Task" and "Assessment", you can also start directly: select the course element on the left, then the segment "Participants" and there the button "Start new bulk assessment". The course element is then already chosen, and the wizard begins at step 2. For the task, the button appears if the step "Feedback" by coaches or the step "Grading" is switched on.

The segments are the buttons "Overview" and "Participants" that appear side by side above the view of the course element. The active segment is highlighted, and a click on the other one switches the view below.


### Start the bulk assessment in the course element "Task" {: #the-bulk-assessment-for-course-element-task-is-started-by}

`Course > Administration > Assessment tool > "Task" > Participants`<br>
Click the button "Start new bulk assessment". The button "Bulk assessment" at the top right first takes you to the overview of bulk assessments, and you choose the course element in the wizard.

![The segment Participants of the course element Task offers two starting points: Start new bulk assessment above the list and Bulk assessment at the top right](assets/bulk_assessment_ce_task_v2_en.png){ class="shadow lightbox" title="Assessment tool, course element Task, segment Participants · 2026.12.23" }


### Start the bulk assessment in the course element "Group task" {: #the-bulk-assessment-for-course-element-group-task-is-started-by}

`Course > Administration > Assessment tool > "Group task" > Participants`<br>
Click the button "Bulk assessment" at the top right and then "Start new bulk assessment" in the overview. You choose the course element in the wizard.

![In the segment Participants of the course element Group task, the button Bulk assessment at the top right leads to the start](assets/bulk_assessment_ce_grouptask_v2_en.png){ class="shadow lightbox" title="Assessment tool, course element Group task, segment Participants · 2026.12.23" }


### Start the bulk assessment in the course element "Assessment" {: #the-bulk-assessment-for-course-element-assessment-is-started-by}

`Course > Administration > Assessment tool > "Assessment" > Participants`<br>
Click the button "Start new bulk assessment". The button "Bulk assessment" at the top right first takes you to the overview of bulk assessments, and you choose the course element in the wizard.

![The segment Participants of the course element Assessment offers two starting points: Start new bulk assessment above the list and Bulk assessment at the top right](assets/bulk_assessment_ce_assessment_v2_en.png){ class="shadow lightbox" title="Assessment tool, course element Assessment, segment Participants · 2026.12.23" }


### Assess several course elements or a group {: #the-bulk-assessment-of-an-entire-course-or-of-a-certain-group}

A bulk assessment applies to a single course element. Start a separate bulk assessment for each further course element. For a group, enter only the data of the group members in [step 2](#step-2-prepare-and-insert-assessment-data).


## How do I proceed after the start? {: #how-do-i-proceed-after-the-start}

After the start, a wizard with five steps guides you through the bulk assessment.


## Step 1: Select course element {: #step-1-choose-your-course-element}

Only the assessable course elements from the selected course are displayed in a list. Select the desired course element.

![List of the assessable course elements Task, Group task and Assessment, each with a link Select](assets/bulk_assessment_wizard1_v1_en.png){ class="shadow lightbox" title="Step 1 of the wizard Bulk assessment" }


## Step 2: Prepare and insert assessment data {: #step-2-prepare-and-insert-assessment-data}

In the second step, you insert the assessment data and define how OpenOlat takes them over:

* **separated by**: "Tab" or "Comma"
* **Status**: Set to status "Assessed", Set to status "To review" or "Do not change status"
* **Release assessment**: "Released", "Not released" or "Do not change". The field appears if you may edit the release of the assessment.
* **Submission**: "Accept submission" or "Do not change", only for the course elements "Task" and "Group task"
* **Return files (ZIP Archive with subfolder per user)**: only if the course element provides return files

![Empty data field, separator Tab or Comma, options for Status, Release assessment and Submission as well as the upload of the return files as ZIP](assets/bulk_assessment_wizard2_v1_en.png){ class="shadow lightbox" title="Step 2 of the wizard Bulk assessment" }

!!! info "Note on course element task"

    For the course element task, you can additionally select whether the submission was accepted and upload zipped return files. If no such course element is included, "Submission" and "Return files" are not applicable.

## Step 2a: Prepare assessment data {: #step-2a-prepare-assessment-data}

For the bulk assessment, you need a list with one row per person. The easiest way is to create it in a spreadsheet program such as Excel. Each row contains:

* the identifier, that is, the detail by which OpenOlat recognizes the person
* the score
* whether the person has passed
* a comment, if needed

![One row per person with identifier, score, passed as y or n and comment](assets/bulk_assessment_excel_v1_en.png){ class="shadow lightbox" title="Assessment data in an Excel table" }

You are free to choose the column titles in your table. In the example, the identifier is in the column "User name".

### Choose the identifier {: #identifier}

You can use one of these details as the identifier:

* Username
* E-mail address
* Institution identifier (registration number)
* First name and last name, separated by a space

OpenOlat treats upper and lower case letters the same.

Choose an identifier that uniquely identifies each person, ideally the username. OpenOlat then assigns each row to the right account without asking. First name and last name, an institution identifier or an e-mail address can match several accounts. In this case, [you select the account yourself in step 4](#several_accounts).

### Enter the score and "Passed" {: #enter_values}

* **Score with decimal places**: Write it with a period or a comma. If you separate the fields of a row with a comma, for example when entering data manually, use the period.
* **Passed**: `y`, `yes`, `passed`, `true`, `1` or `bestanden`
* **Not passed**: `n`, `no`, `failed`, `false`, `0` or `nicht bestanden`

## Step 2b: Insert Assessment data {: #step-2b-insert-assessment-data}

Upload here the assessment data created outside OpenOlat by "copy+paste" into the free field. If you have exported the empty table before, there should be no syntax problems. For "separated by", select the option "Tab" if you are transferring data from an Excel file.

Alternatively, you can enter the data manually.

### Example, copied from Excel: {: #example-copied-from-excel}

![Rows pasted from Excel with first name, last name, email address and numerical values, separated by tab](assets/bulk_assessment_wizard2b_v1_en.png){ class="shadow lightbox" title="Step 2 with inserted assessment data" }

### Example, manual input: {: #example-manual-input}

`micki,5,y,excellent`| The person with the username "micki" gets a score of 5, a "passed" status and a comment added.
---|---
`micki,,y,excellent`| If the score is not needed, leave the field blank. However, the placeholder must still be inserted.
`micki,4,y,""`| To reset comments, you can use "", as this example shows.

!!! note "Note on manual data entry"

    If you enter the data manually, you must select the option "Comma" for "separated by" to take over the data correctly.

!!! note "Note on bulk assessment of <b>course element task</b>"

    Create a folder for each participant who receives a return file. Place the individual feedback for each person there. Zip the folders and upload the ZIP file in this step under "Return files".


## Step 3: Column mapping {: #step-3-column-assignment}

In step <b>Column mapping</b> you can assign which columns of your externally created assessment (of your inserted data from Excel) stand for which field. Only the fields that the course element assesses appear: "Identifier" always, "Score", "Passed" and "Comment" depending on the configuration. Set a column that is not to be taken over to "Ignore".<br>
For example:

 * Identifier => Column 3
 * Score => Column 7
 * Passed => Column 8
 * Comment => Ignore

![Identifier set to Column 3, Passed to Column 8 and Comment to Column 9, below the preview of the inserted columns](assets/bulk_assessment_wizard3_v1_en.png){ class="shadow lightbox" title="Step 3 of the wizard Bulk assessment" }

!!! tip "Tip"

    The easiest way is to first activate the desired table columns in the assessment overview and then download the empty or only partially filled table. This way you get an optimal table template, which you only have to fill in accordingly.


## Step 4: Validation {: #step-4-validation}

Before OpenOlat takes over the assessments, you see here which row belongs to which person and where there is a problem. This lets you correct errors before a person receives a wrong assessment or none at all.

The step has up to four sections. The last three only appear if there are matching rows:

* **Configuration of course element**: what the course element assesses, for example score, "Passed" and comment. OpenOlat takes over these details from your list.
* **Validation of data successful**: rows that OpenOlat assigns to exactly one person in the course. These persons are assessed.
* **Several accounts found**: rows whose identifier matches at least two accounts in the course. Here you select the account.
* **Validation of data failed**: rows with an error. OpenOlat skips them. The column "Error" states the reason:
    * "Not found": The identifier is misspelled, or the account is missing in OpenOlat.
    * "Not participant": The account exists, but its participation in the course is missing.
    * "Duplicate": The same identifier or the same person is already in an earlier row.

To correct a failed row, click "Back" until the step "Assessment values" appears.

### Several accounts found: select the account {: #several_accounts}

If two students in the course have the same registration number, both accounts are candidates for the points. This is why you select yourself which account receives the assessment. If only one of the matching accounts participates in the course, OpenOlat assigns the row to this account without asking.

![The number of matching accounts in the course decides whether OpenOlat assigns a row or you select](assets/bulk_assessment_assignment_v1_en.svg){ class="shadow lightbox" title="Assignment of a row in the step Validation · 2026.12.23" }

This is how you select the account:

1. Compare the accounts with the same identifier. You recognize the right account by the username and the e-mail address and, for different persons, also by the name.
2. For each identifier, tick the account that is to receive the assessment. OpenOlat ignores a row without a ticked account.
3. Click "Next".

![In the section Several accounts found, two accounts differ only in username and e-mail, the account to be assessed is ticked](assets/bulk_assessment_several_accounts_v1_en.png){ class="shadow lightbox" title="Step 4 of the wizard Bulk assessment · 2026.12.23" }

!!! note "Username and e-mail are missing in the selection?"

    Only roles that are enabled for this see the two columns. If the accounts have the same name, a unique identifier leads to the right person:

    1. Ask the person for the username.
    2. Click "Back" until the step "Assessment values" appears.
    3. In the row, replace the identifier with the username. OpenOlat then assigns the row without a selection.

    If you need the columns regularly, contact the system administrators of your instance. They enable your role under `Administration > Modules > Privacy` at "Administrative user properties", see [Module Privacy](../../manual_admin/administration/Modules_Privacy.md#settings).

If a message appears after you click "Next", adjust the selection:

Message | Meaning and next step
---|---
"Select at least one account." | The section "Validation of data successful" is missing, and no account is ticked yet. Tick at least one account.
"Select only one account per identifier." | Several accounts are ticked for the same identifier. Leave only one of them ticked.
"A selected account is already assessed by another entry." | The account already receives an assessment through another row. For this identifier, tick a different account or none.

### Change the selected account of a planned bulk assessment {: #change_planned}

You can edit a bulk assessment that you schedule for later in step 5 until it is executed:

1. In the assessment tool, click "Bulk assessment" at the top right.
2. Under "Planned bulk assessments", click "Edit" in the row of the bulk assessment.

The wizard starts at the step "Assessment values". Your data is filled in, and in the step "Validation" the account you selected is ticked.


## Step 5: Schedule {: #step-5-schedule}

Here you can define whether the bulk assessment takes place "Immediately" or "Later, scheduled by date".

![Execution selectable as Immediately or Later, scheduled by date](assets/bulk_assessment_wizard5_v1_en.png){ class="shadow lightbox" title="Step 5 of the wizard Bulk assessment" }


## Result {: #result}

After performing the steps of the wizard, the changes made appear in the assessment table.


## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)<br>
[Course elements at a glance >](../../manual_user/learningresources/Course_Elements/index.md)<br>
[Module Privacy >](../../manual_admin/administration/Modules_Privacy.md)

**Further reading**<br>
[Assessment of course modules >](../../manual_user/learningresources/Assessment_of_course_modules.md)<br>
[Assessing tasks and group tasks >](../../manual_user/learningresources/Assessing_tasks_and_group_tasks.md)<br>
[Course Element "Assessment" >](../../manual_user/learningresources/Course_Element_Assessment.md)<br>
[Course Element "Video task" >](../../manual_user/learningresources/Course_Element_Video_Task.md)

[To the top of the page ^](#bulk_assessment)
