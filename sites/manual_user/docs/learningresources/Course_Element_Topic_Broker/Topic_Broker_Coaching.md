# Supervise topic broker {: #topic_broker_coaching}

From the start of the selection period, course owners and coaches accompany the selection in the course view: they see who has already made a choice and correct selections and enrolments if necessary. If the enrollment is set to "Manually", course owners trigger the assignment of the topics after the selection period. You find the tabs "Participants", "Topics" and "Activity log" under:<br>
`Course > Course element "Topic broker"`

The course owners define what coaches may edit there in the section ["User rights"](Topic_Broker_Setup.md#topic_broker_config_rights), under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`. Only course owners start the assignment manually, see [Manual topic assignment/enrolment](#topic_broker_assignment_manually).

## Capture topics {: #topic_broker_coaching_capture_topics}

The selectable topics may already have been added and described by course owners, in the course editor under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics"`. If course owners have granted you the right "Edit topic", you as a coach also record topics. To do so, select the course element and the "Topics" tab in the course view. With "Add topic" you create a topic. Using the small arrow next to it and "Import topics" you import several topics and their files, you download the templates for this in the window "Import topics" (see [Import topics](Topic_Broker_Setup.md#topic_broker_import_topics)).

![View as coach, the course element Topic broker, the Topics tab and the entry Import topics are marked](../assets/course_element_topic_broker_topics_coach_v2_de.png){ class="shadow lightbox" title="Topics tab in the course view" }


[To the top of the page ^](#topic_broker_coaching)


## View of topic requests {: #topic_broker_coaching_view_topic_requests}

In the "Participants" tab, you as a coach see who has already submitted their topic requests, who is on the waiting list or who is already enrolled. Until the enrolment, a selected topic has the status "Prioritized" and the tag "Prio 1", "Prio 2" and so on: the number is the priority the person gave the topic. Click on the + in front of one of the names to open the detail view.

![Status filters and list with Boost, Enrolled, Waiting list, Prioritized and the tags Prio 1 and Prio 2 per person](../assets/course_element_topic_broker_participant_list1_v3_en.png){ class="shadow lightbox" title="Participants tab in the course view · 2026.12.16" }


!!! tip "Tip"

    If coaches have been given the right "Edit participants", they can intervene at any time and override a selection made or make a selection for the person if there is no selection.
    With "Select topic" in the detail view they also add another topic for the person.

    Only use this option in exceptional cases.


[To the top of the page ^](#topic_broker_coaching)


## Topic assignment (final enrolment pending) {: #topic_broker_coaching_topic_assignment}

In the "Participants" tab, the status to the right of the title shows the phase of the topic broker:

* "Not started"
* "Selection in progress"
* "Final enrollment pending"
* "Enrollment done"

With the end of the selection period, the phase "Selection in progress" is over, even if not all participants have made their choice yet. The status changes to "Final enrollment pending".

In this phase, OpenOlat assigns participants and topics to each other, based on the topic and priority requests and with a fair algorithm ([description of the algorithm as PDF](../assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)). As soon as the enrolments are fixed, the status changes to "Enrollment done".

Enrollment here means: OpenOlat enrolls each person in the topics that the algorithm assigns to them. Course owners define who starts this step in the field ["Trigger enrollment after the deadline"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment), under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`.

* **"Automatically"**: OpenOlat starts the assignment shortly after the end of the selection period by itself and enrolls the participants, see [Automatic topic assignment](#topic_broker_assignment_automatically).
* **"Manually"**: Course owners start the assignment with "Initiate enrollment process" and adopt the result with "Accept enrollments". Until then, the status remains "Final enrollment pending", see [Manual topic assignment/enrolment](#topic_broker_assignment_manually).

[To the top of the page ^](#topic_broker_coaching)


## Automatic topic assignment {: #topic_broker_assignment_automatically}

If course owners have selected the option "Automatically" in the field ["Trigger enrollment after the deadline"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment), the assignment algorithm starts by itself shortly after the selection period has closed. (How long the process runs depends, for example, on the number of topics and participants.)

The assignment algorithm runs only once. OpenOlat enrols the participants based on the assignment result found.

Coaches with the right "Edit participants" can correct and amend the enrolments manually afterwards (see [Correction of the enrolment](#topic_broker_adjustment)).

After an automatic assignment, all participants who have made a selection receive an e-mail with their enrolments, even if they are not enrolled in all requested topics. Those who have made no selection receive no e-mail.

[To the top of the page ^](#topic_broker_coaching)


## Manual topic assignment/enrolment {: #topic_broker_assignment_manually}

If course owners have selected the option "Manually" in the field ["Trigger enrollment after the deadline"](Topic_Broker_Setup.md#topic_broker_trigger_enrollment), the course owners start the assignment algorithm themselves. Only course owners see the button "Initiate enrollment process" in the "Participants" tab.

You decide yourself when to trigger the enrolment. The button opens the page "Enrollment process". During the assignment, the course element remains in the status "Final enrollment pending".

![View as owner, the status Final enrolment pending and the button Initiate enrolment process are marked](../assets/course_element_topic_broker_enrollment_start_v2_de.png){ class="shadow lightbox" title="Participants tab in the course view" }

When the assignment algorithm is triggered manually, several runs are possible. The results differ from one another because the algorithm includes a random component. Each run already shows the best of many calculated results. With "Run again" you calculate another run. The runs are listed in a dropdown, from which you select the run that is to apply to the final enrolment.

![Dropdown with the runs 1 and 2 next to the button Run again, below it the result statistics on enrolments, topics and participants](../assets/course_element_topic_broker_choose_a_run_v2_de.png){ class="shadow lightbox" title="Enrollment process page" }

Once you have decided on a run (an assignment result), OpenOlat enrols the participants according to this assignment:

- "Accept enrollments" then informs the participants who have made a selection by e-mail about their enrolments.
- "Accept enrollments without notification" enrols without sending an e-mail.

In both cases, you confirm the step again in the dialog "Accept enrollments" with the checkbox "Accept enrollments" and the button "Accept". Afterwards, the personal calendar of the participants shows the dates of their assigned topics instead of the provisional entries with "BLOCKER:" before the title, see [Topics in the personal calendar](Topic_Broker_Participants.md#topic_broker_participant_calendar).

![Warning with the number of enrolments and the note about the e-mail to the participants, below it the checkbox for confirmation](../assets/course_element_topic_broker_confirm_assignment_v2_de.png){ class="shadow lightbox" title="Accept enrollments dialog" }

!!! tip "Tip"

    If there are still people on the waiting list or without selection after clicking "Accept", you can assign them manually (see [Correction of the enrolment](#topic_broker_adjustment)).<br>
    This is necessary, for example, for a person who has remained without a selected topic by the end of the selection period, because the algorithm only assigns persons with a selection.


[To the top of the page ^](#topic_broker_coaching)


## Adapt strategy [:octicons-tag-16:{ title="from Release 20.1 (OO-8540)" }](https://track.frentix.com/issue/OO-8540) {: #topic_broker_adapt_strategy}

OpenOlat assigns the topics according to an optimization strategy. Depending on the strategy, as many people as possible get a place, as many as possible get their first priority, or as many topics as possible get enough participants. In the manual enrolment process, course owners choose the strategy themselves. To do so, use the link "Adjust strategy" on the page "Enrollment process" on the right-hand side of the optimization strategy details.

![Marked link Adjust strategy next to the optimization strategy Maximum number of enrolments](../assets/course_element_topic_broker_strategy1_v1_de.png){ class="shadow lightbox" title="Enrollment process page" }

The following strategies are then available:

* Maximum number of enrollments (High enrollment rate with minimal waiting list)
* Maximum priority consideration (High degree of fulfillment of participants' priorities)
* Maximum number of topics (High percentage of topics covered thanks to enough participants)
* Custom (Define your own weighting and fine-tuning for priorities)

With "Apply and run" OpenOlat calculates a new run with the selected strategy.

![Options Maximum number of enrolments, Maximum priority consideration, Maximum number of topics and Custom with the button Apply and run](../assets/course_element_topic_broker_strategy2_v1_de.png){ class="shadow lightbox" title="Adjust strategy dialog" }

![Strategy Custom with weighting sliders for enrolments, priorities and topics plus fine-tuning of the priority function](../assets/course_element_topic_broker_strategy3_v1_de.png){ class="shadow lightbox" title="Adjust strategy dialog, strategy Custom" }

[To the top of the page ^](#topic_broker_coaching)



## Influence topic assignment {: #topic_broker_boost}

With the field "Boost", course owners and coaches with the right "Edit participants" can add a weighting for each individual person and thus take corrective action. You select the boost in the "Participants" tab in the detail view of a person, which you open with the plus in front of the name. The field can be changed until the enrolment process has started. The enrolment algorithm gives preference to participants with a boost.

![Expanded detail view of a person with the dropdown Boost: None, 1x bonus, 2x bonus](../assets/course_element_topic_broker_boost_v2_de.png){ class="shadow lightbox" title="Participants tab in the course view" }

[To the top of the page ^](#topic_broker_coaching)


## Correction of topic assignment/enrolment by coaches {: #topic_broker_adjustment}

If a person remains without a topic or an assignment does not fit, course owners and coaches with the right ["Edit participants"](Topic_Broker_Setup.md#topic_broker_edit_participants) correct the selection of this person, for example in the phase "Final enrollment pending".

To do so, select the course element and click the plus icon in front of a name in the list in the "Participants" tab. The detail view with the choice and the priorities of this person opens.

Using the three dots at the end of the row of a topic, you enrol the person in this topic with "Enroll", withdraw an enrolment with "Withdraw enrollment" or remove the topic from their selection with "Reset selection". OpenOlat updates the personal calendar of the person immediately after each of these changes, even before the enrolment is done (see [Topics in the personal calendar](Topic_Broker_Participants.md#topic_broker_participant_calendar)).

![Detail view of a person with an open three-dot menu of a topic and the options Enroll and Remove](../assets/course_element_topic_broker_enrollment_manually_v2_de.png){ class="shadow lightbox" title="Participants tab in the course view" }


[To the top of the page ^](#topic_broker_coaching)


## Export of topic requests and prioritizations {: #topic_broker_export}

To evaluate the requests and priorities of all persons, download the ZIP file "topicbroker.zip" in the "Topics" tab with the button "Export data". It contains all topics, requests and priorities as an Excel file (for the content see [Export topics](Topic_Broker_Setup.md#topic_broker_export_topics)).

Course owners see the button in the course editor and in the course view, coaches in the course view.

![View as coach with the course element Topic broker, the Topics tab and the button Export data marked](../assets/course_element_topic_broker_topic_export_coach_v2_de.png){ class="shadow lightbox" title="Topics tab in the course view" }


[To the top of the page ^](#topic_broker_coaching)


## Adjust enrolment {: #topic_broker_adjust_enrollment}

Even in the phase "Enrollment done", course owners and coaches with the right "Edit participants" can still correct enrolments.

To do so, select the "Topics" tab and open a topic by clicking the "+" in the first column. Then click "Edit enrollments".

![Expanded topic in the status Enrollment done with the button Edit enrolments marked](../assets/course_element_topic_broker_modify_enrollment1_v2_de.png){ class="shadow lightbox" title="Topics tab in the course view" }

Every enrolment can be cancelled again, including one created automatically. To do so, click "Withdraw" in the dialog "Edit enrollments" in the row of the person concerned. OpenOlat then removes the entries of this topic from the personal calendar of the person.

![List of enrolled persons with the link Withdraw per row, below it the empty waiting list](../assets/course_element_topic_broker_modify_enrollment2_v1_de.png){ class="shadow lightbox" title="Edit enrollments dialog" }


[To the top of the page ^](#topic_broker_coaching)

---

## Activity log [:octicons-tag-16:{ title="from Release 20.1 (OO-7901)" }](https://track.frentix.com/issue/OO-7901) {: #topic_broker_activitylog}

If a person asks why they are in a topic or who changed a setting, course owners and coaches find the answer in the "Activity log" tab. It shows when and by whom the configuration, topics, selections and enrolments were changed, with the original and the new value. You also open the activity log of an individual person or topic using the three dots at the end of the row in the "Participants" or "Topics" tab.

![Log entries with date, context, object, activity, original and new value and the person who made the change](../assets/course_element_topic_broker_activitylog_v1_de.png){ class="shadow lightbox" title="Activity log tab in the course view" }


[To the top of the page ^](#topic_broker_coaching)


## Further information {: #further_information}

[Course element "Topic broker" >](index.md)<br>
[Set up topic broker >](Topic_Broker_Setup.md)<br>
[Select topics (participants) >](Topic_Broker_Participants.md)

[To the top of the page ^](#topic_broker_coaching)
