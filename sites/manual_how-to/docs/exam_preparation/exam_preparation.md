# How do I prepare an online exam? {: #exam_preparation}


??? abstract "Aim and content of these instructions"

    You have already created a course using a test course module and now want to administer an exam.<br>
    To help you prepare for any potential issues, the following list shows you where and how you can take precautions.



??? abstract "Target group"

    [x] Authors [x] Coaches [ ] Participants

    [x] Beginners [x] Advanced users  [ ] Experts


??? abstract "Expected previous knowledge"

    * ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)
    * ["How do I proceed when I create a test?"](../test_creation_procedure/test_creation_procedure.md)


---

## Initial situation {: #initial_situation}

You have already

- created a course (see ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)),
- inserted a "Test" course element into this course (see ["5. Adding course elements"](../my_first_course/my_first_course.md#add_course_elements)),
- completed a test learning resource with all questions and inserted it into the course element
(see ["6. Configuring course elements and adding learning resources"](../my_first_course/my_first_course.md#configure_course_elements)).

Now it is a matter of planning and conducting an exam with this course/test. To make sure you are prepared for potential problems, the following list shows you where a stumbling block might lie and how you can take precautions.

[Go to the top of the page ^](#exam_preparation)

---

## How do I configure my exam? {: #config_exam}

You define the settings (configuration) of an exam in various places and on various levels.

![Four nested levels, each with its own configuration: course, course element, learning resource and question](assets/exam_preparation_overview_v1_de.png){ class="shadow lightbox" title="Levels of the exam configuration" }

**Course** level<br>
On this level you define, for example, when the overall course counts as "passed".<br>
`Course > Administration > Settings`

**Course element** level<br>
The "Test" course element is used for exams. Within a course there can be several test course elements, e.g. an entry test, tests per topic area, and a final test. Each test course element can be configured differently, e.g. whether OpenOlat assesses automatically or a person by hand.<br>
`Course > Administration > Course editor > "Course element"`, there in the various tabs

**Learning resource** level<br>
A test learning resource can be used in various course elements. All settings (e.g. the number of permitted attempts) are then carried over into the respective course element, but can be overridden there.<br>
`Authoring > "Test learning resource" > Administration > Settings`

**Question** level<br>
On the level of a question you define, for example, feedback.<br>
`Authoring > "Test learning resource" > Administration > Test editor > "Question"`, there in the various tabs

[Go to the top of the page ^](#exam_preparation)

---


## How do participants register for the exam? {: #exam_registration}

If participants register themselves for the exam or for one of several exam dates, combine the course element "Enrollment" with the assessment mode. With the registration, the person becomes a participant of a group, and the assessment mode applies to exactly this group.

1. Insert the course element [Enrollment](../../manual_user/learningresources/Course_Element_Enrolment.md) in the course: `Course > Administration > Course editor > Insert course elements`.
2. In the tab "Configuration", under "Learning groups", create one group per exam date with "Create".
3. For each group, limit the places with "Maximum number of participants", if needed with "Waiting list": `Group > Administration > Description`.
4. Publish the course. The participants register in the course element with "Enroll".
5. In the [assessment mode](../../manual_user/learningresources/Assessment_mode.md), in the tab "Access" under "Participants", select the option "Group participants only" and, with "Select groups", the group of the date: `Course > Administration > Assessment management > Tab "Configuration assessment mode"`.

If several exam dates take place at the same time, create a separate assessment mode for each group.

[Go to the top of the page ^](#exam_preparation)

---


## Can I run through the exam once as a trial? {: #test_run}

As an author, you understandably want to first call up a completed test yourself as a trial or have someone check it. However, this leads to a problem:

As soon as a test has been filled in and completed once by exam participants, results are saved. If the test is subsequently expanded, e.g. by one question, these participants will have worked on and completed a different version. They may not have passed the test according to the new, expanded version, but were never able to see and answer the additionally added questions. Tests changed after the fact would constitute forgery of documents, which is why OpenOlat does not allow any editing of tests once they have been used.

As long as you as an author switch to the participant view and do not save any results, the test counts as "unused".<br>
However, if you have your test filled in as a trial "under real conditions" or by selected people, the test learning resource counts as "used" and can no longer be modified. You should be aware of this.

If you nevertheless want to do a trial run with your test, your way out is to create a copy of the test learning resource and test with that copy. This way the actual test remains "unused" and you can continue to modify the learning resource.

You can find more information on how to proceed here:<br>
[How do I exchange a test? >](../../manual_how-to/exchange_tests/exchange_tests.md)<br>

[Go to the top of the page ^](#exam_preparation)

---

## How is the exam started and ended? {: #start_end_exam}

The start and the duration of the exam are determined by the entries in the configuration of the [assessment mode](../../manual_user/learningresources/Assessment_mode.md).

An assessment mode can be activated and deactivated automatically or manually. This is preset by the authors.
For an automatic start and end, a corresponding time window must be set up under:<br>
`Course > Administration > Assessment management > Tab "Configuration assessment mode"`

If a person is to start the exam by hand, for example the supervisor in the exam room, choose the option "Manual" under "Start / End mode". From the day of the exam, this person starts the exam with the button "Start exam" in the assessment tool or with the button "Start" in the assessment management:<br>
`Course > Administration > Assessment tool`<br>
`Course > Administration > Assessment management > Tab "Configuration assessment mode"`<br>
After the start, the same place shows the button "Finish exam" or "Finish". After the click, the status of the assessment mode switches to "End".

Coaches only see these buttons with an additional right. Who sees the buttons and which right the supervisor needs is described in the section [Who can start and finish an exam manually](../../manual_user/learningresources/Assessment_mode.md#start_stop_rights).

[Go to the top of the page ^](#exam_preparation)

---

## How do the times of an exam fit together? {: #exam_times}

When you plan an online exam, you set four time specifications at different places in OpenOlat. Each one controls a different part of the process, and when they are coordinated, they prevent an exam from ending too early.

![Timeline of the exam times: with extra time, the test and the assessment mode end later for one person](assets/exam_preparation_times_timeline_v1_en.svg){ class="shadow lightbox" title="The times of an exam at a glance" }

- **Assessment mode**: Start and end define how long participants can only reach the exam in OpenOlat. The prep time locks OpenOlat before the start, the follow-up time keeps it locked after the end. If the assessment mode ends automatically, OpenOlat does not complete ongoing tests. When the assessment mode is ended manually, OpenOlat pulls the ongoing tests, as long as the preselected option "Automatically pull tests for completed exams" stays set in the "End the exam" dialog.<br>
`Course > Administration > Assessment management > Tab "Configuration assessment mode"`
- **Test period**: During this period, participants can start the test. At the "Until" time, OpenOlat ends the test, even if the time limit has not yet run out.<br>
`Course > Administration > Course editor > Course element "Test" > Tab "Test configuration" > "Set assessment period"`
- **Time limit**: This is the maximum duration of a test run. It is set in the test learning resource and can be overridden in the course element.
- **Extension and disadvantage compensation**: Both give a single person more time. For this person, the test and the assessment mode end later by the same amount of time, even after the "Until" time of the test period. If you have granted both, the minutes add up. A disadvantage compensation applies to every test run of the person, an extension only to the ongoing test run.<br>
`Course > Administration > Assessment tool > Course element "Test" > Tab "Participants"`

!!! info "Important"

    If the test period ends before the assessment mode, OpenOlat ends the test at the "Until" time, although the assessment mode is still active. Therefore, coordinate the test period and the assessment mode.

[Go to the top of the page ^](#exam_preparation)

---

## What do I do if participants arrive late? {: #participants_too_late}

Your response to this situation depends on how you have planned and configured the exam.

- Was an automatic start and an automatic end of the exam set up?
- Are all participants late, or is it an individual person?

If **all** exam participants start later, the preset automatic end of the exam can possibly still be adjusted. In that case the same settings apply to all participants. With a manual, delayed start, the configured duration stays the same and the end shifts back accordingly.

If **individual participants** arrive late, it is at the discretion of the supervisor to grant an individual extension.

**Procedure, variant 1:**

- Open the assessment tool under `Course > Administration > Assessment tool`.
- There, select the test course element.
- As a coach, you will find all exam participants with their status displayed in the "Participants" tab.
- Select the checkbox in the first column for all affected people. As soon as at least one person is selected, additional buttons are displayed above the list.
- Select the "Prolong" button.
- Enter the extension time in minutes.

!!! info "Note on the extension time"

    The extension time can only be granted to people who have already started the test.<br>
    It applies equally to all selected people.

- For individual persons you will also find the option "Extend test time" under the 3 dots at the end of a row.

**Procedure, variant 2:**

You can also conduct the exam as planned and also allow an automatic end by OpenOlat. After the end, all unaffected people can leave the exam room. Afterwards, as a coach, you can manually reopen the closed exam for the individual persons concerned in the assessment tool and also end it manually after a certain time.

[Go to the top of the page ^](#exam_preparation)

---

## What do I do if technical problems occur? {: #technical_problems}

!!! info "Contact"

    If you have questions, contact your organisation. This also applies if it is clearly a problem in OpenOlat. For large numbers of participants, it is best to inform your organisation about the exam date before the exam.

If technical problems occur, it is important to know the exact cause. A distinction must be made between errors in the infrastructure (outside of OpenOlat) and problems that could occur in OpenOlat itself.

- **Power outage**<br>
The OpenOlat system itself is not affected by a power outage on the exam participants' devices, since it runs on other servers and is displayed in the browser. In OpenOlat, whatever was saved with the last save operation is secured. When called up again, the last saved state is available once more.

- **WLAN interruptions**<br>
In the event of network disruptions, the available exam time may have to be extended manually to compensate for the downtime. (Procedure as described under ["What do I do if participants arrive late?"](#participants_too_late).) In order to be able to assess possible disruptions beforehand, a so-called "stress test" can be carried out a few days in advance in the same room, during which, for example, insufficient WLAN bandwidth can be detected.

- **Access to the internet**<br>
If access to OpenOlat is interrupted for all exam participants, try to see whether other websites are also unreachable. If so, this possibly points to a disruption at the internet provider. In this case, contact your on-site technician for further clarification.

- **Problems in OpenOlat**<br>
You can retrieve information about the operating status of the frentix web servers at any time at [https://www.openolat.com/betriebsstatus/](https://www.openolat.com/betriebsstatus/).

[Go to the top of the page ^](#exam_preparation)

---

## What do I do if participants have questions / problems from home during a running exam? {: #communication}

To defuse this possible situation from the outset, it is best to communicate before the start of the exam what participants should do in such a case.<br>
As a coach, familiarize yourself with OpenOlat's options for [communication during an exam](../../manual_how-to/communication_during_exam/communication_during_exam.md).<br>
You may also be able to add a note on how to proceed in an emergency and instructions in the exam course itself.

[Go to the top of the page ^](#exam_preparation)

---

## What do I do if participants accidentally end a test too early and can no longer start it? {: #reset_trials}

If it was configured that only 1 attempt is possible, it can happen that participants can no longer start the test after an accidental (too early) end. In this case, proceed as follows:

- Open the assessment tool under `Course > Administration > Assessment tool`.
- There, select the test course element.
- As a coach, you will find all exam participants with their status displayed in the "Participants" tab.
- Click the 3 dots at the end of the row for the person concerned.
- There you will find the option "Reset number of attempts".

[Go to the top of the page ^](#exam_preparation)

---

## What do I do if the assessment mode is configured incorrectly? {: #wrong_config_assessment_mode}

An assessment mode is created and set up under<br>
`Course > Administration > Assessment management > Tab "Configuration assessment mode"`<br>
As long as the assessment mode has not yet been started, it can be edited there.
For an exam that is already running, subsequent editing of the assessment mode is no longer readily possible.

Recommendations:

- During a running exam, change nothing that affects all participants if at all possible.
- Before you change a running assessment mode for all exam participants, you may be able to check the effect of your change on a test account.
- If possible, you should rather end the exam cleanly, set it up correctly anew, and reset the attempt for those affected.<br>

Procedure:

1. End the exam<br> (With "Manual", with the button "Finish exam" in the assessment tool, by a person who may also start the exam, see [Who can start and finish an exam manually](../../manual_user/learningresources/Assessment_mode.md#start_stop_rights).)
2. Create a new, correct assessment mode with a manual start/end.<br> Attention: The button for starting ("Start" in assessment management, "Start exam" in the assessment tool) only appears on the day the assessment mode begins. For an immediate restart, enter a start time that is imminent and choose the option "Manual" under "Start / End mode".<br>


!!! tip "Tip"

    As preparation for an emergency, you can copy an assessment mode. Create a **copy** of the exam configuration **with a later start time**. This one is editable again and the settings can be set up anew there. However, you must not forget to delete this replacement assessment mode again once the regularly planned exam has been completed successfully.

!!! warning "Not recommended"

    The assessment mode is also ended when the entire course is ended or deleted. However, this is a side effect and not a clean approach.


[Go to the top of the page ^](#exam_preparation)

---

## What do I do if the test duration/period is configured incorrectly? {: #wrong_config_period}

First it must be clarified what can be understood by test duration/period:<br>
A) the entries in the course element<br>
B) the entry in the assessment mode

<h3>A) Entries in the Test course element</h3>

`Course > Administration > Course editor > "Course element" > Tab "Learning path"`<br>
Each course element in a learning path course can contain an entry regarding release. A time window can be specified within which the course element can be accessed. The entry "Due date" defines by when the course element can be opened. If a course element is open and is being worked on while the deadline expires, the element remains open and can continue to be worked on. OpenOlat does not end the access automatically.<br>
`Course > Administration > Course editor > Course element "Test" > Tab "Test configuration"`<br>
Here you will find a toggle button "Set assessment period". During this test period the test can be started. As soon as the "Until" time is reached, the test is automatically ended. This is the case even if the defined test time has not yet been used up.

Changes in the course editor in these tabs during a running exam should be avoided. As a rule, using the assessment mode is recommended. During an active assessment mode, other activities in OpenOlat are blocked. If only a release and access option in the course element is configured, other courses in OpenOlat can still be accessed.

<h3>B) Entry in the assessment mode</h3>

`Course > Administration > Assessment management > Tab "Configuration assessment mode"`

This entry refers to the phase in which the assessment mode is active. That is, the time span during which the exam participants can exclusively work on this exam in OpenOlat.

If an assessment mode has already been started, the duration can no longer be changed. With an automatic start, it is also ended automatically according to the set time. With a manual start, it is also ended manually, and you can determine the duration and end of the assessment mode yourself.

<h3>Extending the test time</h3>

In the case of an automatic ending of the assessment mode, the exam time can be extended for participants who have started the test.

- As a coach, select the test course element.
- Select the "Participants" tab.
- Select all the checkboxes in the first column for the participants who should receive an extension.
- As soon as at least one checkbox is marked, the "Prolong" button also appears above the list.
- Once you have clicked "Prolong", you can specify in the pop-up window by how many minutes the test time should be extended.

For individual persons, you will also find the option to extend the test time under the 3 dots at the end of a row in the participant list.

!!! info "Important"

    Please note that an extension can only be granted to people who have already started the test. (If a test is, for example, already being corrected, the working time can no longer be extended.)


As a further legitimate option for extending the test time, you can use the disadvantage compensation. You will also find the option "Add disadvantage compensation" under the 3 dots at the end of a row.

!!! info "Important"

    Extension and disadvantage compensation also extend the assessment mode for the person concerned. For all other participants, the assessment mode ends at the planned time.<br>
    If you end the exam manually, the "End the exam" dialog shows the participants with extension and with disadvantage compensation separately. OpenOlat only ends their exam if you explicitly select them there.

The graphic under ["How do the times of an exam fit together?"](#exam_times) shows how the times work together.

!!! note "Note"

    With a manual, delayed start, the configured duration stays the same and the end shifts back accordingly.


[Go to the top of the page ^](#exam_preparation)

---


## What do I do if test questions were faulty and an adjustment should be made afterwards? {: #questions_with_mistakes}

If an exam has already been worked on by some participants, the exam or a question itself can no longer be changed.

* If it is a simple error (e.g. a typo) that can easily still be communicated to all participants, informing all exam participants is a good option. Either verbally in the exam room or, for example, in the exam chat. (See [communication during an exam](../../manual_how-to/communication_during_exam/communication_during_exam.md)).

* If a question cannot be solved at all because of the error, the way out remains that all participants receive, for example, the full number of points intended for this question. For this, you assess the question by hand in the assessment tool. Inform the participants during the running exam and then grade the question as announced. It is advisable to supplement the awarding of the points with a corresponding comment giving the reason.<br>
(See ["This is how you assess the solutions starting from a specific course element"](../../manual_user/learningresources/Assessment_of_learners.md#assess_solutions)).

* Is the test so faulty that the test learning resource should be exchanged?<br>
In this case, note the instructions ["How do I exchange a test?"](../../manual_how-to/exchange_tests/exchange_tests.md).

[Go to the top of the page ^](#exam_preparation)

---

## What can I do about attempts at cheating? {: #fraud_attempts}

Attempts at cheating during an exam can never be 100% ruled out. For exams in a shared room, the supervisors therefore have a special responsibility.

If the exam material allows it, "open book exams" are often also conducted, in which the use of aids is generally permitted. The exam time is then, however, limited in such a way that there is no time for "just-in-time learning".

On the OpenOlat side, a declaration can be presented to the participants for confirmation at the beginning of an exam. In particular, the use of AI tools, for example, must be clearly regulated. It may be possible, for example, to make it a condition that the exam participants must agree to the monitoring and logging of all data traffic to and from their computer during the exam.

A declaration can be set up for individual courses in OpenOlat (in this case the course with the exam) under:<br>
`Course > Administration > Settings > Tab "Disclaimer"`<br>
See also [Course-specific terms of use >](../../manual_user/basic_concepts/Terms_Of_Use.md#terms_of_use_course)<br>

To block all other activities in OpenOlat after the start of a test, use an [assessment mode](../../manual_user/learningresources/Assessment_mode.md).

To also restrict all other activities on the exam participants' computer after the start of a test, use the [Safe Exam Browser (SEB)](../../manual_how-to/SEB/SEB.md).

In an assessment mode, you can also restrict access to specific IP addresses. This allows participation in the exam to be limited to the exclusive use of devices in an exam room.

[Go to the top of the page ^](#exam_preparation)

---

## What do I do if the test was accidentally started a second time, but the first attempt should be assessed? {: #asses_other_attempts}

It can happen that exam participants accidentally end a test that has not been fully completed and then start the test a second time. A restart is saved as a second attempt, in which everything can be started again from the beginning. The entries of the previous attempt are not carried over. However, all attempts are saved and can be viewed by coaches and course owners in the assessment tool.

- As a coach or course owner, select the course.
- Open the assessment tool under `Course > Administration > Assessment tool`.
- Select the relevant test course element.
- Select the "Participants" tab.
- Open the overview of the person concerned by clicking on a name.
- All test attempts of this person are displayed.
- Click the 3 dots at the end of the row for the second test attempt and select "Invalidate".
- In the dialog, select "Invalidate and transfer result". OpenOlat then carries the result of the first attempt over into the assessment.

[Go to the top of the page ^](#exam_preparation)

---

## How can I prepare the inspection of the exam results? {: #assesment_inspection}

In order to be able to create individual exam inspections for test participants after an exam, you must configure the [assessment inspection](../../manual_user/learningresources/Assessment_inspection.md) accordingly under:<br>
`Course > Administration > Assessment management > Tab "Configuration assessment inspection"`<br>
Here you can, for example, define the duration, the display of results, and restrictions.

Coaches can then schedule inspections for individual participants in the assessment tool according to these specifications.

[Go to the top of the page ^](#exam_preparation)

---


## Checklist {: #checklist}

- [x] Exam rules created? (What is allowed and not allowed)
- [x] Exam participants informed about the rules? (Terms of use of a course defined?)
- [x] Communication during the exam clarified beforehand? (e.g. use of the exam chat)
- [x] Procedure for starting and ending the exam clarified in advance? (Automatic? Manual? By whom, with which right?)
- [x] Instruction given on how to end the exam?
- [x] Mock exam conducted? With all exam participants?
- [x] Registration for the exam set up? (Course element "Enrollment", one group per exam date)
- [x] Assessment mode configured?
- [x] Safe Exam Browser configured?
- [x] For very large numbers of participants: your organisation informed in advance about the exam date?
- [x] Is an exam inspection planned/set up after the exam?

[Go to the top of the page ^](#exam_preparation)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[How do I proceed when I create a test? >](../test_creation_procedure/test_creation_procedure.md)<br>
[Course Element "Enrollment" >](../../manual_user/learningresources/Course_Element_Enrolment.md)<br>
[Assessment management: Assessment mode >](../../manual_user/learningresources/Assessment_mode.md)<br>
[How do I exchange a test? >](../../manual_how-to/exchange_tests/exchange_tests.md)<br>
[Operating status >](https://www.openolat.com/betriebsstatus/)<br>
[Communication during an exam >](../../manual_how-to/communication_during_exam/communication_during_exam.md)<br>
[Assessment of learners >](../../manual_user/learningresources/Assessment_of_learners.md)<br>
[Terms of Use >](../../manual_user/basic_concepts/Terms_Of_Use.md)<br>
[How do I prepare an exam with the Safe Exam Browser (SEB)? >](../../manual_how-to/SEB/SEB.md)<br>
[Assessment management: assessment inspection >](../../manual_user/learningresources/Assessment_inspection.md)

**Further reading**<br>
[Course Element "Test" >](../../manual_user/learningresources/Course_Element_Test/index.md)<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)

[Go to the top of the page ^](#exam_preparation)

