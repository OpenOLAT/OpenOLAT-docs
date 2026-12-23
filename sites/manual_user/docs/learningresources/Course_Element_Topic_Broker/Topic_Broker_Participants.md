# Select topics (participants) {: #topic_broker_participant}

As a participant, open the course element "Topic broker" in your course. At the top, the section "Topic broker: Procedure and information" summarizes the rules: how many topics you select, for how many topics you will be enrolled and until when the selection period runs. Depending on the [phase](index.md#topic_broker_algorithm), from the selection to the enrollment, the course element shows the current status of the assignment.

## 1. Step: Select topics {: #topic_broker_participant_step1}

Under "Topics offered" you see all topics you can select. For a topic you would like to enroll in, click the button "Add". OpenOlat adds it to the list "My topics". Using the arrow next to "Add" you put the topic directly at the desired position, for example with "Add on top" or "Add as priority 2". With "Details" you read the full description of a topic.

If a topic takes place at fixed times, its card shows the schedule. For specific dates, it shows the number of dates with the first and the last one, for example "3 dates: First …, last …". Under "Details" you see the table "Dates" with all dates. This way you check before your choice whether you can attend all dates. Depending on the topics, the list "Topics offered" has the filter tabs "With fixed period" and "With specific dates", and the list "My topics" shows the column "Schedule". Once you have selected a topic, its card has the tag "Prio 1", "Prio 2" and so on, according to its priority in "My topics".

![Topic card with the tag Prio 1, the status Prioritized and the line 3 dates with the first and last date, next to it the buttons Details and Withdraw](../assets/course_element_topic_broker_participant_card_v1_en.png){ class="shadow lightbox" title="Course element Topic broker in the participant view · 2026.12.16" }

![Details of a topic with the schedule 3 specific dates and the table Dates with Date, Time and Location](../assets/course_element_topic_broker_participant_details_v1_en.png){ class="shadow lightbox" title="Topic details in the participant view · 2026.12.16" }

Depending on the settings of the course owners, you adjust the number of your enrollments during the selection period with "Edit number of enrollments" or withdraw an enrollment again after the enrollment.

![Topic cards under Topics offered with the opened arrow next to Add: Add on top, Add on bottom and Add as priority 1 to 3](../assets/course_element_topic_broker_topic_participant_choose_v2_en.png){ class="shadow lightbox" title="Course element Topic broker in the participant view · 2026.12.16" }

[To the top of the page ^](#topic_broker_participant)


## 2. Step: Prioritize topics {: #topic_broker_participant_step2}

If you have many topics to choose from, it is advisable to first include all possible topics in your selection. In a second step, you then rank this preselection by your priorities.

As long as the status is "Selection in progress", you change the order of the topics in the list "My topics" with the double arrows in the column "Position". The order determines the priority: the top topic has the tag "Prio 1", the second "Prio 2" and so on. Until the enrollment, the topics have the status "Prioritized". Topics beyond the permitted number, which is shown at the top in the section "Topic broker: Procedure and information", have the status "Over limit". The topics with the status "Prioritized" go into the enrollment. OpenOlat enters their dates provisionally in your personal calendar, see [Topics in the personal calendar](#topic_broker_participant_calendar).

![List My topics with the tags Prio 1 and Prio 2, the status Prioritized and the double arrows in the column Position, below them the free slot Prio 3](../assets/course_element_topic_broker_topic_participant_choose_priority_v2_en.png){ class="shadow lightbox" title="List My topics · 2026.12.16" }

[To the top of the page ^](#topic_broker_participant)


## 3. Step: Wait for assignment {: #topic_broker_participant_step3}

After the selection period has ended, the status changes to "Final enrollment pending". Now OpenOlat assigns the topics, automatically or triggered by the course owners. To make the assignment fair, an algorithm calculates it from the priorities of all participants.

As soon as the enrollment is done, you receive an e-mail with your enrollments, unless the course owners have completed the enrollment without notification.

![The selection is closed: status Final enrollment pending, the selected topics keep their priority](../assets/course_element_topic_broker_participant_v2_en.png){ class="shadow lightbox" title="Course element Topic broker in the participant view · 2026.12.23" }

[To the top of the page ^](#topic_broker_participant)


## 4. Step: Request enrollment(s) {: #topic_broker_participant_step4}

As soon as the status is "Enrollment done", you see in the list "My topics" for which topics you are enrolled: these topics have the status "Enrolled". The dates of these topics are in your personal calendar, see [Topics in the personal calendar](#topic_broker_participant_calendar).

![After the status Enrollment done, the list My topics shows the topics in which the person is enrolled](../assets/course_element_topic_broker_participant_enrolled_v2_en.png){ class="shadow lightbox" title="Course element Topic broker in the participant view · 2026.12.23" }

If the course owners allow withdrawing, you withdraw from a topic with "Withdraw" until the displayed withdraw deadline. OpenOlat then removes the entries of this topic from your personal calendar.


[To the top of the page ^](#topic_broker_participant)


## Topics in the personal calendar [:octicons-tag-16:{ title="from Release 21.2 (OO-10086)" }](https://track.frentix.com/issue/OO-10086){:target="_blank"} {: #topic_broker_participant_calendar}

While you choose, you do not yet know which topic you will get. So that you can keep the dates of all topics in question free, OpenOlat enters them provisionally in your personal calendar. After the enrollment, only the dates of the topics you received remain there. You open the calendar in the personal menu under "User tools", or with the calendar icon in the main navigation if you have moved the tool there (see [User tools](../../personal_menu/Personal_Tools/index.md)).

![Three phases: topics A and B appear as BLOCKER in the calendar, after enrollment the assigned topic A remains with the note Confirmed, topic C, which is over limit, gets no entry](../assets/course_element_topic_broker_calendar_flow_v2_en.svg){ class="shadow lightbox" title="Topics of the topic broker in the personal calendar · 2026.12.17" }

As long as the status is "Selection in progress" or "Final enrollment pending", the calendar shows an entry with "BLOCKER:" before the title of the topic for each topic in your list "My topics", up to the number of topics shown at the top in the section "Topic broker: Procedure and information". If you click an entry, OpenOlat shows the date, time and location, the note "Provisional reservation: the topic is prioritized in the personal topic selection. The reservation will be removed if no enrollment takes place." and the title of the course. Click the title to open the topic broker.

![Week view with two BLOCKER entries for prioritized topics; one entry is open with the location, the note Provisional reservation and the link to the course](../assets/course_element_topic_broker_calendar_blocker_v1_en.png){ class="shadow lightbox" title="Personal calendar, week view · 2026.12.16" }

As soon as enrollment is done, OpenOlat removes all BLOCKER entries. The dates of the topics with the status "Enrolled" are then in the calendar with the title of the topic and the note "Confirmed: the topic has been assigned and enrollment is complete.". If course owners or coaches enroll you in a topic before that, this topic gets the confirmed entry at once, and your other topics keep their BLOCKER entry. If you withdraw from a topic with "Withdraw", the entries of this topic disappear.

![Week view with the entries of two assigned workshops; one entry is open with the note Confirmed and the link to the course](../assets/course_element_topic_broker_calendar_confirmed_v1_en.png){ class="shadow lightbox" title="Personal calendar, week view · 2026.12.16" }

Which entries a topic gets depends on its [schedule](Topic_Broker_Setup.md#topic_broker_execution):

| Schedule of the topic | Entry in the calendar |
|---|---|
| "With specific dates" | one entry per date, with begin and end and, if entered, "Location" and "Description" |
| "With fixed period", "Begin and end date" | one all-day entry over the whole period |
| "With fixed period", "One-day" | one all-day entry on this day |
| "With fixed period" with "Dates within range" | only the individual dates |
| "With fixed period", "Anytime" (no fixed times) | no entry |

![Calendar week per schedule: specific dates with time and location, fixed period and One-day all-day, with dates within range only the dates, with Anytime no entry](../assets/course_element_topic_broker_calendar_execution_v1_en.svg){ class="shadow lightbox" title="Schedule of the topic and calendar entry · 2026.12.16" }

OpenOlat manages these entries, in the calendar they show a lock icon. They can only be moved, changed or removed via the topic broker: if your selection, your enrollment or the topic changes, OpenOlat updates the entries itself. If your participation in the course ends, the course owners delete the course element or move the course to the trash, OpenOlat removes the entries. If the course owners open the [selection period](Topic_Broker_Setup.md#topic_broker_selection_period) again after the enrollment, the status is "Selection in progress" again, and your selected topics without enrollment appear again as BLOCKER entries in the calendar.

Because the entries are in your personal calendar, you also see them in another calendar program, for example in Google Calendar or in Outlook, if you have integrated your personal calendar there via [iCal](../../personal_menu/Calendar.md#share).

The entries are created as soon as system administrators have switched on the calendar module and the personal calendar. If the [calendar](../../personal_menu/Calendar.md) is listed in your user tools, both are switched on.

[To the top of the page ^](#topic_broker_participant)


## Further information {: #further_information}

[Course element "Topic broker" >](index.md)<br>
[Set up topic broker >](Topic_Broker_Setup.md)<br>
[Supervise topic broker >](Topic_Broker_Coaching.md)<br>
[User tools: Calendar >](../../personal_menu/Calendar.md)

[To the top of the page ^](#topic_broker_participant)
