# Course Element "Topic broker" {: #topic_broker}

## Profile {: #profile}

Name | Topic broker
---------|----------
Icon | :o_icon_o_icon_topicbroker:
Available since | Release 19
Functional group | [Administration and organisation](../Course_Elements/Administration_and_Organisation/index.md)
Purpose | Fair distribution of topics among the participants according to their priorities
Assessable | no
Specialty / Note | In the topic broker, the participants rank their topic requests by priorities, and OpenOlat creates the assignments from them after the selection period has ended. In the course element ["Topic assignment"](../Course_Element_Topic_Assignment.md), participants can also select several topics depending on the configuration, and in the course element ["Enrollment"](../Course_Element_Enrolment.md) several groups if "Allow multiple enrollments" is checked. There, however, they enroll themselves with their choice, without priorities.

With the course element "Topic broker" you distribute topics fairly among the participants of a course. The topic broker works in two steps:<br>
1. Step: All participants select the topics they would like to work on and set their priority.<br>
2. Step: OpenOlat assigns the topics to the participants.

Because OpenOlat assigns the topics only after the selection period has ended, all participants have the same chance until then, regardless of when they submit their wishes.

In the course view, participants see at the top the procedure, the selection period and how many topics they select and receive in the end. Under "Topics offered", they add a topic to the list "My topics" with "Add". The order in this list determines the priority.

![Participants see the procedure and the selection period, below them their still empty priorities 1 to 3 and the topics offered, which they select with "Add"](../assets/course_element_topic_broker_view_v1_en.png){ class="shadow lightbox" title="Course element Topic broker in the course view · 2026.12.24" }

This page explains how the topic broker works. The work itself is described on a separate page for each role: [Set up topic broker](Topic_Broker_Setup.md) for course owners, [Supervise topic broker](Topic_Broker_Coaching.md) for coaches and course owners, [Select topics (participants)](Topic_Broker_Participants.md) for participants.


## Functionality {: #topic_broker_functionality}

* The participants of the course make their choice in the topic broker. Coaches accompany the selection.
* One or more topics are available for selection.
* The participants rank their chosen topics by priority.
* For each topic you define how many people it receives at least and at most, and optionally restrict it to groups.
* You define how many topics each person selects and for how many they are enrolled.
* The choice of topics is limited to the selection period.
* After the selection period, OpenOlat calculates from the priorities who receives which topics. The calculation starts automatically or through the course owners; starting it manually is recommended.
* If a topic takes place at fixed times, you enter a period or individual dates. Examples of various use cases can be found under [Schedule of a topic](Topic_Broker_Setup.md#topic_broker_execution).

[To the top of the page ^](#topic_broker)


## The algorithm for topic assignment [:octicons-tag-16:{ title="from Release 19.0 (OO-7555)" }](https://track.frentix.com/issue/OO-7555) {: #topic_broker_algorithm}

If a selection and allocation process works on a "first-come, first-served basis", then this is unfair. This is familiar from the allocation of tickets for football matches and concerts. Users with a better internet connection will be given preference, as will users who have time to log in immediately at the time of publication.

The problem is known as the "stable matching" problem. Details on the implementation in OpenOlat can be found here: [OpenOlat_Project_Broker_Matching_Algorithm.pdf](../assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)

The assignment of topics in the course element "Topic broker" therefore takes place in 2 steps:

- Choice of topics and indication of personal priorities (first choice, second choice, etc.).
- After the selection period has ended, OpenOlat assigns the topics. If more people request a topic with first priority than there are places available, the fair algorithm distributes the places based on the second priority.


![Four phases from Not started to Enrollment done, in the third phase the algorithm assigns the topics](../assets/course_element_topic_broker_periods_v2_en.svg){ class="shadow lightbox" title="Phases of the topic broker · 2026.12.17" }


!!! info "Important"

    OpenOlat distributes the topics among the participants who have selected topics by the end of the selection period. Anyone who joins the course afterwards only receives a topic manually, see [Correct the enrollments of a person](Topic_Broker_Coaching.md#topic_broker_adjustment). For courses that new participants join continuously, the course elements ["Topic assignment"](../Course_Element_Topic_Assignment.md) and ["Enrollment"](../Course_Element_Enrolment.md) are therefore suitable, where participants enroll themselves with their choice.

[To the top of the page ^](#topic_broker)


## Who can record eligible topics? {: #topic_broker_eligible_topics}

* By default, the course owners record the topics.

* Course owners grant coaches the right "Edit topic" in the section "User rights" under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`. The coaches then record topics in the course view under: `Course > Course element "Topic broker" > Segment "Topics"`.

* In the same place, course owners also grant coaches the right "Edit participants" (assign topic, adjust priorities, enroll or remove participants).

* Topics can also be imported from an Excel spreadsheet, see [Import topics](Topic_Broker_Setup.md#topic_broker_import_topics).


[To the top of the page ^](#topic_broker)

---

## Set up topic broker {: #overview_setup}

For course owners: In the course editor you define when and how many topics the participants select, which custom fields describe a topic and which topics are available, with their execution. You also export and import topics there.

[Set up topic broker >](Topic_Broker_Setup.md)


## Supervise topic broker {: #overview_coaching}

For coaches and course owners: In the course view you accompany the selection and correct selections and enrollments if necessary. If the enrollment is set to "Manually", course owners trigger the assignment of the topics after the selection period.

[Supervise topic broker >](Topic_Broker_Coaching.md)


## Select topics (participants) {: #overview_participants}

For participants: You select and prioritize topics, see after the assignment which topics you are enrolled in, and find the dates of your topics in the personal calendar.

[Select topics (participants) >](Topic_Broker_Participants.md)


---

## Further information {: #further_information}

[Administration and organisation >](../Course_Elements/Administration_and_Organisation/index.md)<br>
[Course element "Topic assignment" >](../Course_Element_Topic_Assignment.md)<br>
[Course element "Enrollment" >](../Course_Element_Enrolment.md)<br>
[User tools >](../../personal_menu/Personal_Tools/index.md)<br>
[User tools: Calendar >](../../personal_menu/Calendar.md)<br>
[Course element "Selection" >](../Course_Element_Selection.md)<br>
[Import templates >](../../basic_concepts/Import_Templates.md)

[To the top of the page ^](#topic_broker)

