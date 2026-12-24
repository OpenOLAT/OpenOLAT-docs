# Supervise topic broker {: #topic_broker_coaching}

From the start of the selection period, course owners and coaches accompany the selection in the course view: they see who has already made a choice and correct selections and enrollments if necessary. If the enrollment is set to "Manually", course owners trigger the assignment of the topics after the selection period. If you select the course element, three buttons appear side by side above its view: the segments "Participants", "Topics" and "Activity log". The active segment is highlighted, and a click on another one switches the view below. You find the segments under:<br>
`Course > Course element "Topic broker"`

The course owners define what coaches may edit there in the section ["User rights"](Topic_Broker_Setup.md#topic_broker_config_rights), under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`. Only course owners start the assignment manually, see [Manual enrollment](#topic_broker_assignment_manually).

## Capture topics {: #topic_broker_coaching_capture_topics}

Course owners record the selectable topics in the course editor under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics"`. With the right ["Edit topic"](Topic_Broker_Setup.md#topic_broker_edit_topic), you as a coach also record topics. To do so, select the course element and the segment "Topics" in the course view. With "Add topic" you create a topic. You import several topics and their files using the small arrow next to it with "Import topics", see [Import topics](Topic_Broker_Setup.md#topic_broker_import_topics).

![Record topics as coach: Add topic creates one, the arrow next to it opens Import topics for several](../assets/course_element_topic_broker_topics_coach_v3_en.png){ class="shadow lightbox" title="Segment Topics in the course view · 2026.12.23" }


[To the top of the page ^](#topic_broker_coaching)


## View of topic requests {: #topic_broker_coaching_view_topic_requests}

In the segment "Participants", you as a coach see who has already submitted their topic requests, who is on the waiting list or who is already enrolled. The waiting list contains all selected topics in which a person is not yet enrolled, so the column "Waiting list" already shows a number during the selection. Until the enrollment, a selected topic has the status "Prioritized" and the tag "Prio 1", "Prio 2" and so on: the number is the priority the person gave the topic. Click on the + in front of one of the names to open the detail view.

![Status filters and list with Boost, Enrolled, Waiting list, Prioritized and the tags Prio 1 and Prio 2 per person](../assets/course_element_topic_broker_participant_list1_v3_en.png){ class="shadow lightbox" title="Segment Participants in the course view · 2026.12.16" }


!!! tip "Tip"

    If coaches have been given the right "Edit participants", they can intervene at any time and override a selection made or make a selection for the person if there is no selection.
    With "Select topic" in the detail view they also add another topic for the person.

    Only use this option in exceptional cases.


[To the top of the page ^](#topic_broker_coaching)


## Topic assignment (final enrollment pending) {: #topic_broker_coaching_topic_assignment}

In the segment "Participants", the status to the right of the title shows the phase of the topic broker:

* "Not started"
* "Selection in progress"
* "Final enrollment pending"
* "Enrollment done"

With the end of the selection period, the phase "Selection in progress" is over, even if not all participants have made their choice yet. The status changes to "Final enrollment pending".

In this phase, OpenOlat assigns participants and topics to each other, based on the topic and priority requests and with a fair algorithm ([description of the algorithm as PDF](../assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)). As soon as the enrollments are fixed, the status changes to "Enrollment done".

Enrollment here means: OpenOlat enrolls each person in the topics that the algorithm assigns to them. Course owners define who starts this step in the field ["Trigger enrollment after the deadline"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment), under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`.

* **"Automatically"**: OpenOlat starts the assignment shortly after the end of the selection period by itself and enrolls the participants, see [Automatic enrollment](#topic_broker_assignment_automatically).
* **"Manually"**: Course owners start the assignment with "Initiate enrollment process" and adopt the result with "Accept enrollments". Until then, the status remains "Final enrollment pending", see [Manual enrollment](#topic_broker_assignment_manually).

[To the top of the page ^](#topic_broker_coaching)


## Automatic enrollment {: #topic_broker_assignment_automatically}

If course owners have selected the option "Automatically" in the field ["Trigger enrollment after the deadline"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment), the assignment algorithm starts by itself shortly after the selection period has closed. (How long the process runs depends, for example, on the number of topics and participants.)

The assignment algorithm runs only once. OpenOlat enrolls the participants based on the assignment result found.

Coaches with the right "Edit participants" can correct and amend the enrollments manually afterwards (see [Correct the enrollments of a person](#topic_broker_adjustment)).

After an automatic assignment, all participants who have made a selection receive an e-mail with their enrollments, even if they are not enrolled in all requested topics. Those who have made no selection receive no e-mail.

[To the top of the page ^](#topic_broker_coaching)


## Manual enrollment {: #topic_broker_assignment_manually}

If the field ["Trigger enrollment after the deadline"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment) is set to "Manually", course owners start the assignment themselves after the end of the selection period, in the segment "Participants" with the button "Initiate enrollment process". It already appears while the selection is in progress and can be clicked as soon as the selection period has ended.

![Start the assignment: with the status Final enrollment pending, Initiate enrollment process can be clicked](../assets/course_element_topic_broker_enrollment_start_v3_en.png){ class="shadow lightbox" title="Segment Participants in the course view · 2026.12.23" }

The button opens the page "Enrollment process" with the result of the first run.

You can calculate the assignment several times. The results can differ from one another because the algorithm includes a random component. Each run already shows the best of many calculated results. With "Run again" you calculate another run. The runs are listed in a dropdown, each with the number of enrollments (E) and topics (T). "E: 5/6", for example, means 5 of 6 enrollments. "T: 1/3" means that 1 of 3 topics reaches the minimum number of participants. In the dropdown, select the run that is to apply to the final enrollment.

![Compare runs: number of enrollments and topics for each run, below it the result in detail](../assets/course_element_topic_broker_choose_a_run_v3_en.png){ class="shadow lightbox" title="Enrollment process page · 2026.12.23" }

With one of the two buttons at the end of the page, OpenOlat enrolls the participants according to the selected run:

- "Accept enrollments" then informs the participants who have made a selection by e-mail about their enrollments.
- "Accept enrollments without notification" enrolls them, you inform the participants yourself.

In both cases, you confirm the step again in the dialog "Accept enrollments" with the checkbox "Accept enrollments" and the button "Accept". Afterwards, the personal calendar of the participants shows the dates of their assigned topics instead of the provisional entries with "BLOCKER:" before the title, see [Topics in the personal calendar](Topic_Broker_Participants.md#topic_broker_participant_calendar).

![Final check before enrolling: number of enrollments, note about the e-mail and checkbox for confirmation](../assets/course_element_topic_broker_confirm_assignment_v3_en.png){ class="shadow lightbox" title="Accept enrollments dialog · 2026.12.23" }

!!! tip "Tip"

    If there are still people on the waiting list of a requested topic or without selection after clicking "Accept", you can assign them manually (see [Correct the enrollments of a person](#topic_broker_adjustment)).<br>
    This is necessary, for example, for a person who has remained without a selected topic by the end of the selection period, because the algorithm only assigns persons with a selection.


[To the top of the page ^](#topic_broker_coaching)


## Adapt strategy [:octicons-tag-16:{ title="from Release 20.1 (OO-8540)" }](https://track.frentix.com/issue/OO-8540) {: #topic_broker_adapt_strategy}

OpenOlat assigns the topics according to an optimization strategy. Depending on the strategy, as many people as possible get a place, as many as possible get their first priority, or as many topics as possible get enough participants. For automatic enrollment, the strategy from the field ["Optimization strategy"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment) in the tab "Configuration" applies. In the manual enrollment process, course owners choose the strategy for each run. To do so, use the link "Adjust strategy" on the page "Enrollment process" on the right-hand side of the optimization strategy details.

![Check the current optimization strategy with its weighting and change it with the link Adjust strategy](../assets/course_element_topic_broker_strategy1_v2_en.png){ class="shadow lightbox" title="Enrollment process page · 2026.12.23" }

The following strategies are then available:

* Maximum number of enrollments (High enrollment rate with minimal waiting list)
* Maximum priority consideration (High degree of fulfillment of participants' priorities)
* Maximum number of topics (High percentage of topics covered thanks to enough participants)
* Custom (Define your own weighting and fine-tuning for priorities)

With "Apply and run" OpenOlat calculates a new run with the selected strategy.

![Choose the aim of the assignment: many enrollments, fulfilled priorities, many topics or your own weighting](../assets/course_element_topic_broker_strategy2_v2_en.png){ class="shadow lightbox" title="Adjust strategy dialog · 2026.12.23" }

With the strategy "Custom", you use sliders to define how much enrollments, priorities and topics count. If participants may select at least three topics, you also set how much lower priorities still count: "Constant" gives all priorities the same weight, with "Linear" and "Logarithmic" the weight decreases with each priority. After the "Break point", a priority of your choice, the "Function after break point" applies.

![Define your own weighting with sliders for enrollments, priorities and topics, and fine-tune the priorities](../assets/course_element_topic_broker_strategy3_v2_en.png){ class="shadow lightbox" title="Adjust strategy dialog, strategy Custom · 2026.12.23" }

[To the top of the page ^](#topic_broker_coaching)



## Prefer individual persons with a boost {: #topic_broker_boost}

With the field "Boost", course owners and coaches with the right "Edit participants" can add a weighting for each individual person and thus take corrective action. You select the boost in the segment "Participants" in the detail view of a person, which you open with the plus in front of the name. The field can be changed until the enrollment process has started. The enrollment algorithm gives preference to participants with a boost.

![Give a person preference in the assignment: in the expanded detail view, the field Boost is set to 1x bonus](../assets/course_element_topic_broker_boost_v3_en.png){ class="shadow lightbox" title="Segment Participants in the course view · 2026.12.23" }

[To the top of the page ^](#topic_broker_coaching)


## Correct the enrollments of a person {: #topic_broker_adjustment}

If a person remains without a topic or an assignment does not fit, course owners and coaches with the right ["Edit participants"](Topic_Broker_Setup.md#topic_broker_edit_participants) correct the selection of this person. This is possible in the phase "Final enrollment pending" and also after the enrollment is done.

To do so, select the course element and, in the segment "Participants", click the plus icon in front of a name in the list. The detail view with the choice and the priorities of this person opens.

If the person has not yet selected a suitable topic, add it for them with "Select topic". Using the three dots at the end of the row of a topic, you change the assignment:

- "Enroll" enrolls the person in this topic.
- "Withdraw enrollment" cancels their enrollment. The topic stays in their selection.
- "Reset selection" removes the topic from their selection and cancels an existing enrollment.

OpenOlat updates the personal calendar of the person immediately after each of these changes, even before the enrollment is done (see [Topics in the personal calendar](Topic_Broker_Participants.md#topic_broker_participant_calendar)).

![Correct the assignment of a person: a topic on the waiting list offers Enroll and Reset selection](../assets/course_element_topic_broker_enrollment_manually_v3_en.png){ class="shadow lightbox" title="Segment Participants in the course view · 2026.12.23" }


[To the top of the page ^](#topic_broker_coaching)


## Export of topic requests and prioritizations {: #topic_broker_export}

To evaluate the requests and priorities of all persons, download the ZIP file "topicbroker.zip" in the segment "Topics" with the button "Export data". It contains all topics, requests and priorities as an Excel file (for the content see [Export topics](Topic_Broker_Setup.md#topic_broker_export_topics)).

Course owners see the button in the course view and in the course editor (tab "Topics"), coaches in the course view.

![Download requests and priorities as a coach with the button Export data](../assets/course_element_topic_broker_topic_export_coach_v3_en.png){ class="shadow lightbox" title="Segment Topics in the course view · 2026.12.23" }


[To the top of the page ^](#topic_broker_coaching)


## Correct the enrollments of a topic {: #topic_broker_adjust_enrollment}

Even in the phase "Enrollment done", course owners and coaches with the right "Edit participants" can still correct enrollments.

To do so, select the course element and the segment "Topics" in the course view. Open a topic by clicking the "+" in front of its identifier and click "Edit enrollments".

![Correct completed enrollments: in the open topic, Edit enrollments opens the dialog](../assets/course_element_topic_broker_modify_enrollment1_v3_en.png){ class="shadow lightbox" title="Segment Topics in the course view · 2026.12.23" }

In the dialog "Edit enrollments", you cancel an enrollment with "Withdraw" in the row of the person concerned, including one created automatically. OpenOlat then removes the entries of this topic from the personal calendar of the person. Under "Waiting list", you enroll a person in the topic with "Enroll".

![Cancel the enrollment of a person with Withdraw, enroll a person from the waiting list with Enroll](../assets/course_element_topic_broker_modify_enrollment2_v2_en.png){ class="shadow lightbox" title="Edit enrollments dialog · 2026.12.23" }


[To the top of the page ^](#topic_broker_coaching)

---

## Activity log [:octicons-tag-16:{ title="from Release 20.1 (OO-7901)" }](https://track.frentix.com/issue/OO-7901) {: #topic_broker_activitylog}

If a person asks why they are in a topic or who changed a setting, course owners and coaches find the answer in the segment "Activity log". It shows when and by whom the configuration, topics, selections and enrollments were changed, with the original and the new value. You also open the activity log of an individual person or topic using the three dots at the end of the row in the segment "Participants" or "Topics".

![Trace who changed what and when, with the original value and the new value for each entry](../assets/course_element_topic_broker_activitylog_v2_en.png){ class="shadow lightbox" title="Segment Activity log in the course view · 2026.12.23" }


[To the top of the page ^](#topic_broker_coaching)


## Further information {: #further_information}

[Course element "Topic broker" >](index.md)<br>
[Set up topic broker >](Topic_Broker_Setup.md)<br>
[Select topics (participants) >](Topic_Broker_Participants.md)

[To the top of the page ^](#topic_broker_coaching)
