# Course Element "Topic broker" {: #topic_broker}

## Profile {: #profile}

Name | Topic broker
---------|----------
Icon | :o_icon_o_icon_topicbroker:
Available since | Release 19
Functional group | [Administration and organisation](Course_Elements/Administration_and_Organisation/index.md)
Purpose | Fair distribution of topics among the participants according to their priorities
Assessable | no
Specialty / Note | In the topic broker, the participants rank their topic requests by priorities, and OpenOlat creates the assignments from them after the selection period has ended. In the course element ["Topic assignment"](Course_Element_Topic_Assignment.md), participants can also select several topics depending on the configuration, and in the course element ["Enrollment"](Course_Element_Enrolment.md) several groups if "Allow multiple enrollments" is checked. There, however, they enrol themselves with their choice, without priorities.

With the course element "Topic broker" you distribute topics fairly among the participants of a course. The topic broker works in two steps:<br>
1. Step: All participants select the topics they would like to work on and set their priority.<br>
2. Step: OpenOlat assigns the topics to the participants.

Because OpenOlat assigns the topics only after the selection period has ended, the assignment does not depend on who submitted their wishes first.


## Functionality {: #topic_broker_functionality}

* The participants of the course make their choice in the topic broker. Coaches accompany the selection.
* One or more topics are available for selection.
* The participants rank their chosen topics by priority.
* For each topic you define how many people it receives at least and at most, and optionally restrict it to groups.
* You define how many topics each person selects and for how many they are enrolled.
* The choice of topics is limited to the selection period.
* After the selection period, OpenOlat calculates from the priorities who receives which topics. The calculation starts automatically or through the course owners; starting it manually is recommended.
* If a topic takes place at fixed times, you enter a period or individual dates. Examples of various use cases can be found under [Schedule of a topic](#topic_broker_execution).

[To the top of the page ^](#topic_broker)


## The algorithm for topic assignment [:octicons-tag-16:{ title="from Release 19.0 (OO-7555)" }](https://track.frentix.com/issue/OO-7555) {: #topic_broker_algorithm}

If a selection and allocation process works on a "first-come, first-served basis", then this is unfair. This is familiar from the allocation of tickets for football matches and concerts. Users with a better internet connection will be given preference, as will users who have time to log in immediately at the time of publication.

The problem is known as the "stable matching" problem. Details on the implementation in OpenOlat can be found here: [OpenOlat_Project_Broker_Matching_Algorithm.pdf](assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)

The assignment of topics in the course element "Topic broker" therefore takes place in 2 steps:

- Choice of topics and indication of personal priorities (first choice, second choice, etc.).
- After the selection period has ended, OpenOlat assigns the topics. If more people request a topic with first priority than there are places available, the fair algorithm distributes the places based on the second priority.


![Four phases from Not started to Enrollment done, in the third phase the algorithm assigns the topics](assets/course_element_topic_broker_periods_v2_en.svg){ class="shadow lightbox" title="Phases of the topic broker · 2026.12.17" }


!!! info "Important"

    OpenOlat distributes the topics among the participants who have selected topics by the end of the selection period. Anyone who joins the course afterwards only receives a topic manually, see [Correction of the enrolment](#topic_broker_adjustment). For courses that new participants join continuously, the course elements ["Topic assignment"](Course_Element_Topic_Assignment.md) and ["Enrollment"](Course_Element_Enrolment.md) are therefore suitable, where participants enrol themselves with their choice.

[To the top of the page ^](#topic_broker)


## Who can record eligible topics? {: #topic_broker_eligible_topics}

* By default, the course owners record the topics.

* Course owners grant coaches the right "Edit topic" in the section "User rights" under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`. The coaches then record topics in the course view under: `Course > Course element "Topic broker" > Tab "Topics"`.

* In the same place, course owners also grant coaches the right "Edit participants" (assign topic, adjust priorities, enrol or remove participants).

* Topics can also be imported from an Excel spreadsheet, see [Import topics](#topic_broker_import_topics).


[To the top of the page ^](#topic_broker)

---

## Set up topic broker (course owner perspective) {: #topic_broker_setup}

Before the participants make their choice, you define the rules of the topic broker, the custom fields and the topics in the course editor. You find the tabs "Configuration", "Custom fields" and "Topics" under:<br>
`Course > Administration > Course editor > Course element "Topic broker"`


### "Configuration" Tab {: #topic_broker_setup_tab_config}

In the "Configuration" tab you define when and how many topics the participants select, how OpenOlat enrols them afterwards and who may edit topics and participants besides the course owners. The form is divided into the sections "Topic selection", "Enrollment" and "User rights".

![Configuration tab of the topic broker with the sections Topic selection, Enrollment and User rights, so that you set selection, enrollment and rights in one place](assets/course_element_topic_broker_config_v1_en.png){ class="shadow lightbox" title="Course editor, course element Topic broker, Configuration tab · 2026.12.16" }


#### Topic selection {: #topic_broker_config_topic_selection}

In the "Topic selection" section you define when and how many topics the participants select.

##### Relative dates {: #topic_broker_relative_dates}

The toggle only appears if the course has an execution period with a start date. When it is switched on, you define the start of the selection period relative to "Course start" and enter the number of days it lasts in the field "Duration of selection period".

##### Selection period {: #topic_broker_selection_period}

The selection period is the time frame within which the participants must submit their topic requests. After the selection period has ended, the enrolment follows, automatically or manually, depending on the setting in the field "Trigger enrollment after the deadline".

!!! info "Important"

    Course owners can change the selection period even if OpenOlat has already enrolled the participants. In this case, the status changes back to "Selection in progress". Existing enrolments remain unchanged, but the participants can adjust them again.

##### Selections/Priorities per participant {: #topic_broker_selections_per_participant}

The participants rank the selected topics by their priorities. In this field you specify how many topics count at most. Further topics in a person's list have the status "Over limit". The topics up to this number go into the enrolment.<br>
"Selection period" and "Selections/Priorities per participant" are mandatory fields.

#### Enrollment {: #topic_broker_config_enrollment}

In the "Enrollment" section you define for how many topics OpenOlat enrols each person and how the enrolment is triggered.

##### Enrollments per participant {: #topic_broker_enrollments_per_participant}

Here you define for how many topics a participant is ultimately enrolled, regardless of the number of priorities. This information is binding.

##### Participants can {: #topic_broker_participants_can}

- **Reduce their number of enrollments**: During the selection period, participants can reduce the number from "Enrollments per participant" for themselves, e.g. if they do not want to work on several topics.
- **Withdraw their enrollments**: Participants can withdraw from a topic again after the enrolment.

##### Withdraw deadline {: #topic_broker_withdraw_deadline}

The field appears if "Withdraw their enrollments" is checked. Here you enter the date until which participants can withdraw an enrolment. With "Relative dates" switched on, you enter instead how many days after the selection period withdrawing remains possible.

##### Enrollment method {: #topic_broker_enrollment_method}

The method ["Fair selection"](#topic_broker_algorithm) is available.

##### Criteria {: #topic_broker_criteria}

If topics take place at fixed times, for example as an in-person session, a person should only receive topics they can all attend. To achieve this, check "Execution periods of the topics must not overlap". During the enrolment, OpenOlat then compares whole days from begin to end for topics "With fixed period" and each date with its time for topics "With specific dates". Topics "With fixed period" with the option "Anytime" fit with any other topic. How you define the period and the dates of a topic is described under [Schedule of a topic](#topic_broker_execution).<br>
If topics selected by a person overlap, OpenOlat shows them the note "The execution periods of n topics overlap. When enrolling, a maximum of one of the topics will be considered." in the list "My topics".

##### Trigger enrollment after the deadline {: #topic_broker_trigger_enrollment}

After the selection period has ended, there are two ways to trigger the distribution of the participants: "Manually" by the course owners (see [Manual enrolment](#topic_broker_assignment_manually)) or "Automatically" by OpenOlat after the end of the selection period.<br>
If you select "Automatically", the field "Optimization strategy" appears. There you define the principle by which OpenOlat distributes the participants automatically:<br>
**Maximum number of enrollments**: High enrollment rate with minimal waiting list<br>
**Maximum priority consideration**: High degree of fulfillment of participants' priorities<br>
**Maximum number of topics**: High percentage of topics covered thanks to enough participants


#### User rights {: #topic_broker_config_rights}

If necessary, coaches can also be given the right to edit topics and/or participants in addition to the course owners.

##### Edit topic {: #topic_broker_edit_topic}

By default, the right to edit the topics is reserved for the course owners. With the checkbox "Coach", the coaches also receive this right.<br>
With the toggle "Show advanced configuration" on the right-hand side, you grant the right specifically to roles, individual persons or groups, optionally with a start and end date.

##### Edit participants {: #topic_broker_edit_participants}

By default, only course owners may edit the topic selection of participants and thereby override it. With the checkbox "Coach", the coaches also receive this right. Coaches without this right can only view the selection and the priorities of a person: the plus symbol in front of a name opens the detail view of this person, under: `Course > Course element "Topic broker" > Tab "Participants"`.<br>
With the toggle "Show advanced configuration" on the right-hand side, you also grant this right specifically to roles, individual persons or groups, optionally with a begin and an end.

!!! info "Important"

    Override a topic selection only in exceptional cases. The [algorithm for topic assignment](#topic_broker_algorithm) distributes the topics neutrally and fairly according to the priorities of all participants. A change by hand decides for a single person outside this procedure.

[To the top of the page ^](#topic_broker)<br>
[Up (Course owner perspective) ^](#topic_broker_setup)


### "Custom fields" tab {: #topic_broker_setup_tab_custom_fields}

If the participants need further information on each topic for their choice, such as ECTS points or an information sheet, you create additional fields for this in the "Custom fields" tab. Each additional field appears in every topic. You edit or delete a field at any time using the three dots at the end of a row.

![List with the custom field ECTS points, the button Add custom field and the three-dot menu of the row are marked](assets/course_element_topic_broker_custom_fields_v1_de.png){ class="shadow lightbox" title="Custom fields tab in the course editor" }

With "Add custom field" a dialog with these fields opens:

![Dialog with the name Fact sheet, the input type File and the toggle Display in table switched on, so that you see the three entries a custom field needs](assets/course_element_topic_broker_custom_field_add_v2_en.png){ class="shadow lightbox" title="Add custom field dialog · 2026.12.16" }

#### Name {: #topic_broker_custom_field_name}

The name entered here appears as an additional field in the dialog "Add topic".

#### Input type {: #topic_broker_custom_field_input_type}

- **Text**: When recording a topic, a text entry can be entered for each topic. In the [import](#topic_broker_import_topics) each text field gets its own column.
- **File**: When recording a topic, a file can be uploaded for each topic, e.g. a PDF file with information on the topic. In the [import](#topic_broker_import_topics) each file field gets its own folder in the template "files_import_template.zip".

#### Display in table {: #topic_broker_custom_field_display_in_table}

If the toggle is switched on, this field appears by default as a column in the table in the "Topics" tab.


[To the top of the page ^](#topic_broker)<br>
[Up (Course owner perspective) ^](#topic_broker_setup)


### "Topics" tab (Capturing topics) {: #topic_broker_setup_tab_topic}

Course owners add the selectable topics in the course editor in the "Topics" tab and describe them there with "Add topic". The same is also possible in the course view when you select the course element, with the right ["Edit topic"](#topic_broker_edit_topic) also by coaches.

The list of topics shows "Identifier", "Title", "Min." and "Max." among others for each topic. When a topic takes place is shown in the columns "Begin/First date", "End/Last date", "Schedule" with "Anytime", "Fixed period" or "Specific dates", and "Number of dates". Click the "+" in front of a topic to open its detail view. For a topic "With specific dates", the line "Schedule" shows the number of specific dates with the first and the last date, below it is the table "Dates" with "Date", "Time" and, if entered, "Location" and "Description". For a topic "With fixed period" with [dates within range](#topic_broker_execution_type), the line "Execution period" also shows the number of dates.

OpenOlat enters the period and the dates of a topic in the personal calendar of the participants who have prioritized the topic or are enrolled in it. If you change the title, the schedule or the dates of a topic or delete it, OpenOlat updates these entries, see [Topics in the personal calendar](#topic_broker_participant_calendar).

![Topic list with the columns Identifier, Title, Min., Max., Created by and ECTS points, the button Add topic with the entry Import topics is marked](assets/course_element_topic_broker_topics_v1_de.png){ class="shadow lightbox" title="Topics tab in the course editor" }

The dialog "Add topic" lists the fields in this order:

- **Standard fields**: "Title", "Identifier", "Teaser image", the toggle "With teaser video" with the field "Teaser video", "Description" and "Number of participants" with "Min." and "Max.". You can upload a teaser image of up to 2 MB and a teaser video of up to 100 MB.
- **Schedule**: when the topic takes place, with a fixed period or specific dates, see [Schedule of a topic](#topic_broker_execution).
- **Restrictions**: With the "Group restriction", only the members of the selected groups see the topic.
- **Custom fields**: the additional fields from the tab of the same name, one file of up to 10 MB per file field.

In the following example, the section "Custom fields" contains the field "ECTS points" from the "Custom fields" tab.

![Dialog with Title, Identifier, Teaser image, With teaser video, Description and Number of participants, below them the sections Schedule, Restrictions and Custom fields](assets/course_element_topic_broker_add_topic_v3_en.png){ class="shadow lightbox" title="Add topic dialog · 2026.12.16" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course owner perspective) ^](#topic_broker_setup)


### Schedule of a topic [:octicons-tag-16:{ title="from Release 21.2 (OO-9550)" }](https://track.frentix.com/issue/OO-9550){:target="_blank"} {: #topic_broker_execution}

If a topic takes place at fixed times, for example a seminar on several afternoons or a block week, you enter this in the "Schedule" section of the topic. The participants see this information when they make their selection and know on which days they must attend. If the [criterion](#topic_broker_criteria) against overlaps is set in the "Configuration" tab, OpenOlat assigns a person only topics that fit together in time. Otherwise, all entries serve to inform the participants.

You find the "Schedule" section in the dialog "Add topic" and in the dialog "Edit topic". You open it in the list of topics in the menu of a topic with "Edit".<br>
`Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics" > Button "Add topic"`<br>
In the course view, course owners and coaches with the right "Edit topic" record topics under: `Course > Course element "Topic broker" > Tab "Topics"`.

### Schedule type {: #topic_broker_execution_type}

Under "Type" you choose one of two cards:

- **With fixed period**: "Enrollment covers the period from start to end. If no period is specified, it will not be taken into account." Under "Execution period" you choose "Anytime", "Begin and end date" or "One-day". With "Begin and end date" you enter the first and the last day in the field "Date range", with "One-day" you enter the day in the field "Date". For the overlap check, whole days count, from 00:00 on the first day to 23:59 on the last day. A topic with "Anytime" is free in time and fits with any other topic.
- **With specific dates**: "Enrollment covers the individual dates." The topic has one or more dates with date, begin and end. The overlap check compares each date to the minute. Dates that directly follow each other, for example with the end at 12:00 and the begin at 12:00, count as separate.

![Schedule section with the type With specific dates, the checkbox Location and three dates on Tuesdays from 2:00 PM to 4:00 PM, below them the button Add date](assets/course_element_topic_broker_execution_dates_v1_en.png){ class="shadow lightbox" title="Edit topic dialog · 2026.12.16" }

With "Begin and end date" and with "One-day", the toggle "Dates within range" lets you also enter individual dates, for example the kick-off and the final presentation of a project or the times of a workshop. The dates are provided for the participants' information only. For the enrollment and the overlap check, the whole period counts. Each date lies within the date range of the topic. OpenOlat reports a date outside it with "The date is not within the date range.". With "One-day", you enter only "Begin" and "End" for each date; the date is the day of the topic.

![Type With fixed period with Begin and end date, the switch Dates within range turned on and two dates with a description for the kick-off and the final presentation](assets/course_element_topic_broker_execution_period_v1_en.png){ class="shadow lightbox" title="Edit topic dialog · 2026.12.16" }

The following overview shows what the overlap check compares for each setting:

![Type branches into With fixed period (Anytime, Begin and end date, One-day) and With specific dates; on the right, what the overlap check compares: nothing, whole days or each date](assets/course_element_topic_broker_execution_type_v1_en.svg){ class="shadow lightbox" title="Schedule type · 2026.12.16" }

### Enter the dates of a topic {: #topic_broker_execution_dates}

Each date needs "Date", "Begin" and "End". If a date is also to have a location or a description, check "Location" or "Description" under "Details per date". The field then appears for all dates. With "Add date" you add a date. With "Duplicate" you copy a date, with "Remove" you delete it. If only one date is left, "Remove" is greyed out.

The end of a date lies after its begin, otherwise OpenOlat shows "The end must be after the start.". You can save a date in the past. OpenOlat then shows the note "The date starts in the past.". If you change the type in the dialog, the dates you entered are kept.

### Use cases for the schedule {: #topic_broker_execution_examples}

| Case | Setting | Effect on the enrollment |
|---|---|---|
| Seminar on six Tuesdays, 2:00 PM to 4:00 PM | "With specific dates", six dates | A second seminar on Thursdays in the same semester fits in time. A person can receive both seminars. |
| Two workshops on the same day, 10:00 AM to 12:00 PM and 12:00 PM to 2:00 PM | "With specific dates", one date each | The dates directly follow each other and count as separate. A person can receive both workshops. |
| Block week or excursion from 6 to 10 April | "With fixed period", "Begin and end date" | Every other topic with a day or date in this week overlaps. |
| One-day workshop on 15 May | "With fixed period", "One-day", optionally "Dates within range" for the times | For the enrollment, the whole day counts. |
| Project work over the semester with kick-off and final presentation | "With fixed period", "Begin and end date", "Dates within range" for kick-off and presentation | For the enrollment, the whole period counts. The dates are for information only. |
| Literature work without fixed attendance | "With fixed period", "Anytime" | The topic fits with any other topic. |

The first example in comparison: If you enter two seminars in the same month "With fixed period", they overlap. A person then receives one of the two and is on the waiting list for the other. If you enter the same seminars "With specific dates" on Tuesday and Thursday, the person receives both.

![Two seminars in the same month: with fixed period they overlap and a person gets one of them at most, with specific dates on Tuesday and Thursday a person can get both](assets/course_element_topic_broker_overlap_v1_en.svg){ class="shadow lightbox" title="Overlap with fixed period and with specific dates · 2026.12.16" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course owner perspective) ^](#topic_broker_setup)

---

### Export/Import topics and data {: #topic_broker_export_import_topics}

With the export you save topics, requests and enrolments as a file or transfer the topics to another course. With the import you record many topics at once, including teaser images, teaser videos and files.

### Export topics {: #topic_broker_export_topics}

You find the button "Export data" in the "Topics" tab, in the course editor as well as in the course view:<br>
`Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics" > Button "Export data"`<br>
`Course > Course element "Topic broker" > Tab "Topics" > Button "Export data"`

OpenOlat creates the ZIP file "topicbroker.zip". It contains:

- the Excel file "topicbroker.xlsx" with these worksheets:
    - "Topics": all topics, "Begin" and "End" for topics with a fixed period,
    - "Dates": for each date the "Identifier" of the topic, "Begin", "End", "Location" and "Description", as soon as a topic has dates,
    - "Participants": the priority and the enrolment for each person and topic,
- the folder "topic files" with the teaser image, the teaser video and the files of the custom fields for each topic,
- the folder "topic enrollments" with one Excel file per topic.

![View as owner, the Topics tab and the button Export data are marked](assets/course_element_topic_broker_topic_export1_v1_de.png){ class="shadow lightbox" title="Topics tab in the course view" }

### Import topics {: #topic_broker_import_topics}

With the import you create several topics at once or transfer topics from another course element "Topic broker". If the course element already contains a topic with the same identifier, OpenOlat updates this topic with the imported data.

In the "Topics" tab, click the small arrow next to the button "Add topic" and select "Import topics". The entry is available in the course editor and in the course view as long as the enrolment is not done. In the course view, course owners and coaches with the right "Edit topic" see it.

![Button Add topic with the expanded entry Import topics](assets/course_element_topic_broker_topics_v1_de.png){ class="shadow lightbox" title="Topics tab in the course editor" }

The window "Import topics" opens with the steps "Topics" and "Overview". In the "Topics" step you fill in the section "Topics", the section "Files" or both. In the "Overview" step you see the recognized topics with any messages before you import them with "Finish".

![Section Topics with the column list, the link topic_import_template.xlsx and the text field Topics, below it the section Files with the link files_import_template.zip and the upload field](assets/course_element_topic_broker_topic_import1_v1_en.png){ class="shadow lightbox" title="Topics step in the Import topics window" }

**Section "Topics"**<br>
Here you insert the topics as rows of an Excel spreadsheet. In Excel, copy the rows with the topics, without the header row, and paste them into the text field "Topics". The columns must be in exactly this order, the columns with a star (*) are mandatory:

Identifier *, Title *, Description, Min. *, Max. *, Begin, End, Group restriction, followed by one column for each custom field with the input type "Text", in the order of the fields in the "Custom fields" tab.

Each identifier may appear only once in the import. It must not contain any characters that are not allowed in a folder name, because OpenOlat uses it as the folder name for the files of the topic. OpenOlat rejects an identifier that differs from an existing one only in upper and lower case. Enter "Begin" and "End" as a date, for example 15.03.2027. If the import contains all existing topics, OpenOlat adopts the order of the rows as the order of the topics.

With "Begin" and "End", the import takes over the period of a topic. A new topic from the import has the type "With fixed period", without "Begin" and "End" with the option "Anytime". You enter the type and the dates of a topic only in the dialog of the topic, see [Schedule of a topic](#topic_broker_execution). If an existing topic has specific dates, it keeps its dates, and OpenOlat reports in the "Overview" step: "Begin and end are not imported because the topic has specific dates."

Next to the label "Template", the link "topic_import_template.xlsx" downloads an Excel spreadsheet that contains only this header row. OpenOlat creates the template for this course element when you download it, so it also contains the columns of your custom text fields. Enter the topics below the header row and copy the rows into the text field.

You transfer topics from another course via its export: Unzip the ZIP file "topicbroker.zip" and copy the rows from the worksheet "Topics" of the file "topicbroker.xlsx". The columns are in the same order there. The values of the custom text fields arrive correctly if both course elements have the same text fields in the same order.

**Section "Files"**<br>
Here you add the teaser image, the teaser video and the files of the custom fields with the input type "File" to the topics. Next to the label "Template", the link "files_import_template.zip" downloads the matching folder structure. OpenOlat creates it for this course element when you download it: For each existing topic there is a folder named after the identifier, containing the empty folders "teaserimage", "teaservideo" and one folder for each custom field with the input type "File". For a new topic that you insert in the section "Topics" of the same import, create a folder with its identifier in the same structure.

Put at most one file in each folder, pack the folders as a ZIP file again and upload it in the field "File (.zip)". Instead of the template, you can also upload the whole ZIP file from "Export data": OpenOlat takes the files from its folder "topic files". OpenOlat assigns files only to topics that already exist in the course element or that you insert in the section "Topics" of the same import. [:octicons-tag-16:{ title="from Release 20.1 (OO-7898)" }](https://track.frentix.com/issue/OO-7898)

[To the top of the page ^](#topic_broker)<br>
[Up (Course owner perspective) ^](#topic_broker_setup)

---


## Coach topic exchange (course coach perspective) {: #topic_broker_coaching}

As soon as the topic broker is running, course owners and coaches accompany the selection in the course view: they see who has already made a choice and correct selections and enrolments if necessary. You find the tabs "Participants", "Topics" and "Activity log" under:<br>
`Course > Course element "Topic broker"`

The course owners define what coaches may edit there in the section ["User rights"](#topic_broker_config_rights), under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`. Only course owners start the manual enrolment process.

### Capture topics {: #topic_broker_coaching_capture_topics}

The selectable topics may already have been added and described by course owners, in the course editor under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics"`. If course owners have granted you the right "Edit topic", you as a coach also record topics. To do so, select the course element and the "Topics" tab in the course view. With "Add topic" you create a topic. Using the small arrow next to it and "Import topics" you import several topics and their files, you download the templates for this in the window "Import topics" (see [Import topics](#topic_broker_import_topics)).

![View as coach, the course element Topic broker, the Topics tab and the entry Import topics are marked](assets/course_element_topic_broker_topics_coach_v2_de.png){ class="shadow lightbox" title="Topics tab in the course view" }


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### View of topic requests {: #topic_broker_coaching_view_topic_requests}

In the "Participants" tab, you as a coach see who has already submitted their topic requests, who is on the waiting list or who is already enrolled. Until the enrolment, a selected topic has the status "Prioritized" and the tag "Prio 1", "Prio 2" and so on: the number is the priority the person gave the topic. Click on the + in front of one of the names to open the detail view.

![Status filters and list with Boost, Enrolled, Waiting list, Prioritized and the tags Prio 1 and Prio 2 per person](assets/course_element_topic_broker_participant_list1_v3_en.png){ class="shadow lightbox" title="Participants tab in the course view · 2026.12.16" }


!!! tip "Tip"

    If coaches have been given the right "Edit participants", they can intervene at any time and override a selection made or make a selection for the person if there is no selection.
    With "Select topic" in the detail view they also add another topic for the person.

    Only use this option in exceptional cases.


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Topic assignment (final enrolment pending) {: #topic_broker_coaching_topic_assignment}

In the "Participants" tab, the status to the right of the title shows the phase of the topic broker:

* "Not started"
* "Selection in progress"
* "Final enrollment pending"
* "Enrollment done"

With the end of the selection period, the phase "Selection in progress" is over, even if not all participants have made their choice yet. The status changes to "Final enrollment pending".

In this phase, OpenOlat assigns participants and topics to each other, based on the topic and priority requests and with a fair algorithm ([description of the algorithm as PDF](assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)). As soon as the enrolments are fixed, the status changes to "Enrollment done".

Enrollment here means: OpenOlat enrolls each person in the topics that the algorithm assigns to them. Course owners define who starts this step in the field ["Trigger enrollment after the deadline"](#topic_broker_trigger_enrollment), under: `Course > Administration > Course editor > Course element "Topic broker" > Tab "Configuration"`.

* **"Automatically"**: OpenOlat starts the assignment shortly after the end of the selection period by itself and enrolls the participants, see [Automatic topic assignment](#topic_broker_assignment_automatically).
* **"Manually"**: Course owners start the assignment with "Initiate enrollment process" and adopt the result with "Accept enrollments". Until then, the status remains "Final enrollment pending", see [Manual topic assignment/enrolment](#topic_broker_assignment_manually).

[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Automatic topic assignment {: #topic_broker_assignment_automatically}

If course owners have selected the option "Automatically" in the field ["Trigger enrollment after the deadline"](#topic_broker_trigger_enrollment), the assignment algorithm starts by itself shortly after the selection period has closed. (How long the process runs depends, for example, on the number of topics and participants.)

The assignment algorithm runs only once. OpenOlat enrols the participants based on the assignment result found.

Coaches with the right "Edit participants" can correct and amend the enrolments manually afterwards (see [Correction of the enrolment](#topic_broker_adjustment)).

After an automatic assignment, all participants who have made a selection receive an e-mail with their enrolments, even if they are not enrolled in all requested topics. Those who have made no selection receive no e-mail.

[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Manual topic assignment/enrolment {: #topic_broker_assignment_manually}

If course owners have selected the option "Manually" in the field ["Trigger enrollment after the deadline"](#topic_broker_trigger_enrollment), the course owners start the assignment algorithm themselves. Only course owners see the button "Initiate enrollment process" in the "Participants" tab.

You decide yourself when to trigger the enrolment. The button opens the page "Enrollment process". During the assignment, the course element remains in the status "Final enrollment pending".

![View as owner, the status Final enrolment pending and the button Initiate enrolment process are marked](assets/course_element_topic_broker_enrollment_start_v2_de.png){ class="shadow lightbox" title="Participants tab in the course view" }

When the assignment algorithm is triggered manually, several runs are possible. The results differ from one another because the algorithm includes a random component. Each run already shows the best of many calculated results. With "Run again" you calculate another run. The runs are listed in a dropdown, from which you select the run that is to apply to the final enrolment.

![Dropdown with the runs 1 and 2 next to the button Run again, below it the result statistics on enrolments, topics and participants](assets/course_element_topic_broker_choose_a_run_v2_de.png){ class="shadow lightbox" title="Enrollment process page" }

Once you have decided on a run (an assignment result), OpenOlat enrols the participants according to this assignment:

- "Accept enrollments" then informs the participants who have made a selection by e-mail about their enrolments.
- "Accept enrollments without notification" enrols without sending an e-mail.

In both cases, you confirm the step again in the dialog "Accept enrollments" with the checkbox "Accept enrollments" and the button "Accept". Afterwards, the personal calendar of the participants shows the dates of their assigned topics instead of the provisional entries with "BLOCKER:" before the title, see [Topics in the personal calendar](#topic_broker_participant_calendar).

![Warning with the number of enrolments and the note about the e-mail to the participants, below it the checkbox for confirmation](assets/course_element_topic_broker_confirm_assignment_v2_de.png){ class="shadow lightbox" title="Accept enrollments dialog" }

!!! tip "Tip"

    If there are still people on the waiting list or without selection after clicking "Accept", you can assign them manually (see [Correction of the enrolment](#topic_broker_adjustment)).<br>
    This is necessary, for example, for a person who has remained without a selected topic by the end of the selection period, because the algorithm only assigns persons with a selection.


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Adapt strategy [:octicons-tag-16:{ title="from Release 20.1 (OO-8540)" }](https://track.frentix.com/issue/OO-8540) {: #topic_broker_adapt_strategy}

OpenOlat assigns the topics according to an optimization strategy. Depending on the strategy, as many people as possible get a place, as many as possible get their first priority, or as many topics as possible get enough participants. In the manual enrolment process, course owners choose the strategy themselves. To do so, use the link "Adjust strategy" on the page "Enrollment process" on the right-hand side of the optimization strategy details.

![Marked link Adjust strategy next to the optimization strategy Maximum number of enrolments](assets/course_element_topic_broker_strategy1_v1_de.png){ class="shadow lightbox" title="Enrollment process page" }

The following strategies are then available:

* Maximum number of enrollments (High enrollment rate with minimal waiting list)
* Maximum priority consideration (High degree of fulfillment of participants' priorities)
* Maximum number of topics (High percentage of topics covered thanks to enough participants)
* Custom (Define your own weighting and fine-tuning for priorities)

With "Apply and run" OpenOlat calculates a new run with the selected strategy.

![Options Maximum number of enrolments, Maximum priority consideration, Maximum number of topics and Custom with the button Apply and run](assets/course_element_topic_broker_strategy2_v1_de.png){ class="shadow lightbox" title="Adjust strategy dialog" }

![Strategy Custom with weighting sliders for enrolments, priorities and topics plus fine-tuning of the priority function](assets/course_element_topic_broker_strategy3_v1_de.png){ class="shadow lightbox" title="Adjust strategy dialog, strategy Custom" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)



### Influence topic assignment {: #topic_broker_boost}

With the field "Boost", course owners and coaches with the right "Edit participants" can add a weighting for each individual person and thus take corrective action. You select the boost in the "Participants" tab in the detail view of a person, which you open with the plus in front of the name. The field can be changed until the enrolment process has started. The enrolment algorithm gives preference to participants with a boost.

![Expanded detail view of a person with the dropdown Boost: None, 1x bonus, 2x bonus](assets/course_element_topic_broker_boost_v2_de.png){ class="shadow lightbox" title="Participants tab in the course view" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Correction of topic assignment/enrolment by coaches {: #topic_broker_adjustment}

If a person remains without a topic or an assignment does not fit, course owners and coaches with the right ["Edit participants"](#topic_broker_edit_participants) correct the selection of this person, for example in the phase "Final enrollment pending".

To do so, select the course element and click the plus icon in front of a name in the list in the "Participants" tab. The detail view with the choice and the priorities of this person opens.

Using the three dots at the end of the row of a topic, you enrol the person in this topic with "Enroll", withdraw an enrolment with "Withdraw enrollment" or remove the topic from their selection with "Reset selection". OpenOlat updates the personal calendar of the person immediately after each of these changes, even before the enrolment is done (see [Topics in the personal calendar](#topic_broker_participant_calendar)).

![Detail view of a person with an open three-dot menu of a topic and the options Enroll and Remove](assets/course_element_topic_broker_enrollment_manually_v2_de.png){ class="shadow lightbox" title="Participants tab in the course view" }


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Export of topic requests and prioritizations {: #topic_broker_export}

To evaluate the requests and priorities of all persons, download the ZIP file "topicbroker.zip" in the "Topics" tab with the button "Export data". It contains all topics, requests and priorities as an Excel file (for the content see [Export topics](#topic_broker_export_topics)).

Course owners see the button in the course editor and in the course view, coaches in the course view.

![View as coach with the course element Topic broker, the Topics tab and the button Export data marked](assets/course_element_topic_broker_topic_export_coach_v2_de.png){ class="shadow lightbox" title="Topics tab in the course view" }


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)


### Adjust enrolment {: #topic_broker_adjust_enrollment}

Even in the phase "Enrollment done", course owners and coaches with the right "Edit participants" can still correct enrolments.

To do so, select the "Topics" tab and open a topic by clicking the "+" in the first column. Then click "Edit enrollments".

![Expanded topic in the status Enrollment done with the button Edit enrolments marked](assets/course_element_topic_broker_modify_enrollment1_v2_de.png){ class="shadow lightbox" title="Topics tab in the course view" }

Every enrolment can be cancelled again, including one created automatically. To do so, click "Withdraw" in the dialog "Edit enrollments" in the row of the person concerned. OpenOlat then removes the entries of this topic from the personal calendar of the person.

![List of enrolled persons with the link Withdraw per row, below it the empty waiting list](assets/course_element_topic_broker_modify_enrollment2_v1_de.png){ class="shadow lightbox" title="Edit enrollments dialog" }


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)

---

### Activity log [:octicons-tag-16:{ title="from Release 20.1 (OO-7901)" }](https://track.frentix.com/issue/OO-7901) {: #topic_broker_activitylog}

If a person asks why they are in a topic or who changed a setting, course owners and coaches find the answer in the "Activity log" tab. It shows when and by whom the configuration, topics, selections and enrolments were changed, with the original and the new value. You also open the activity log of an individual person or topic using the three dots at the end of the row in the "Participants" or "Topics" tab.

![Log entries with date, context, object, activity, original and new value and the person who made the change](assets/course_element_topic_broker_activitylog_v1_de.png){ class="shadow lightbox" title="Activity log tab in the course view" }


[To the top of the page ^](#topic_broker)<br>
[Up (Course coach perspective) ^](#topic_broker_coaching)

---


## Choice of topic (course participant perspective) {: #topic_broker_participant}

As a participant, select the course element "Topic broker" in your course. At the top, the section "Topic broker: Procedure and information" summarizes the rules: how many topics you select, for how many topics you will be enrolled and until when the selection period runs. Depending on the phase, the course element shows the current status of the topic allocation.

### 1. Step: Select topics {: #topic_broker_participant_step1}

Under "Topics offered" you see all topics you can select. For a topic you would like to enrol in, click the button "Add". OpenOlat adds it to the list "My topics". Using the arrow next to "Add" you put the topic directly at the desired position, for example with "Add on top" or "Add as priority 2". With "Details" you read the full description of a topic.

If a topic takes place at fixed times, its card shows the schedule. For specific dates, it shows the number of dates with the first and the last one, for example "3 dates: First …, last …". Under "Details" you see the table "Dates" with all dates. This way you check before your choice whether you can attend all dates. Depending on the topics, the list "Topics offered" has the filter tabs "With fixed period" and "With specific dates", and the list "My topics" shows the column "Schedule". Once you have selected a topic, its card has the tag "Prio 1", "Prio 2" and so on, according to its priority in "My topics".

![Topic card with the tag Prio 1, the status Prioritized and the line 3 dates with the first and last date, next to it the buttons Details and Withdraw](assets/course_element_topic_broker_participant_card_v1_en.png){ class="shadow lightbox" title="Course element Topic broker in the participant view · 2026.12.16" }

![Details of a topic with the schedule 3 specific dates and the table Dates with Date, Time and Location](assets/course_element_topic_broker_participant_details_v1_en.png){ class="shadow lightbox" title="Topic details in the participant view · 2026.12.16" }

Depending on the settings of the course owners, you adjust the number of your enrolments during the selection period with "Edit number of enrollments" or withdraw an enrolment again after the enrolment.

![Topic cards under Topics offered with the opened arrow next to Add: Add on top, Add on bottom and Add as priority 1 to 3](assets/course_element_topic_broker_topic_participant_choose_v2_en.png){ class="shadow lightbox" title="Course element Topic broker in the participant view · 2026.12.16" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course participant perspective) ^](#topic_broker_participant)


### 2. Step: Prioritize topics {: #topic_broker_participant_step2}

If you have many topics to choose from, it is advisable to first include all possible topics in your selection. In a second step, you then rank this preselection by your priorities.

As long as the status is "Selection in progress", you change the order of the topics in the list "My topics" with the double arrows in the column "Position". The order determines the priority: the top topic has the tag "Prio 1", the second "Prio 2" and so on. Until the enrolment, the topics have the status "Prioritized". Topics beyond the permitted number, which is shown at the top in the section "Topic broker: Procedure and information", have the status "Over limit". The topics with the status "Prioritized" go into the enrolment. OpenOlat enters their dates provisionally in your personal calendar, see [Topics in the personal calendar](#topic_broker_participant_calendar).

![List My topics with the tags Prio 1 and Prio 2, the status Prioritized and the double arrows in the column Position, below them the free slot Prio 3](assets/course_element_topic_broker_topic_participant_choose_priority_v2_en.png){ class="shadow lightbox" title="List My topics · 2026.12.16" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course participant perspective) ^](#topic_broker_participant)


### 3. Step: Wait for assignment {: #topic_broker_participant_step3}

After the selection period has ended, the status changes to "Final enrollment pending". Now OpenOlat assigns the topics, automatically or triggered by the course owners. To make the assignment fair, an algorithm calculates it from the priorities of all participants.

As soon as the enrolment is done, you receive an e-mail with your enrolments, unless the course owners have completed the enrolment without notification.

![Status Final enrolment pending with both selected topics in the status Waiting list](assets/course_element_topic_broker_participant_v1_de.png){ class="shadow lightbox" title="Course element Topic broker in the participant view" }

[To the top of the page ^](#topic_broker)<br>
[Up (Course participant perspective) ^](#topic_broker_participant)


### 4. Step: Request enrolment(s) {: #topic_broker_participant_step4}

As soon as the status is "Enrollment done", you see in the list "My topics" for which topics you are enrolled: these topics have the status "Enrolled". The dates of these topics are in your personal calendar, see [Topics in the personal calendar](#topic_broker_participant_calendar).

![Status Enrollment done with both topics in the status Enrolled](assets/course_element_topic_broker_participant_enrolled_v1_de.png){ class="shadow lightbox" title="Course element Topic broker in the participant view" }

If the course owners allow withdrawing, you withdraw from a topic with "Withdraw" until the displayed withdraw deadline. OpenOlat then removes the entries of this topic from your personal calendar.


[To the top of the page ^](#topic_broker)<br>
[Up (Course participant perspective) ^](#topic_broker_participant)


### Topics in the personal calendar [:octicons-tag-16:{ title="from Release 21.2 (OO-10086)" }](https://track.frentix.com/issue/OO-10086){:target="_blank"} {: #topic_broker_participant_calendar}

While you choose, you do not yet know which topic you will get. So that you can keep the dates of all topics in question free, OpenOlat enters them provisionally in your personal calendar. After the enrolment, only the dates of the topics you received remain there. You open the calendar in the personal menu under "User tools", or with the calendar icon in the main navigation if you have moved the tool there (see [User tools](../personal_menu/Personal_Tools/index.md)).

![Three phases: topics A and B appear as BLOCKER in the calendar, after enrollment the assigned topic A remains with the note Confirmed, topic C, which is over limit, gets no entry](assets/course_element_topic_broker_calendar_flow_v2_en.svg){ class="shadow lightbox" title="Topics of the topic broker in the personal calendar · 2026.12.17" }

As long as the status is "Selection in progress" or "Final enrollment pending", the calendar shows an entry with "BLOCKER:" before the title of the topic for each topic in your list "My topics", up to the number of topics shown at the top in the section "Topic broker: Procedure and information". If you click an entry, OpenOlat shows the date, time and location, the note "Provisional reservation: the topic is prioritized in the personal topic selection. The reservation will be removed if no enrollment takes place." and the title of the course. Click the title to open the topic broker.

![Week view with two BLOCKER entries for prioritized topics; one entry is open with the location, the note Provisional reservation and the link to the course](assets/course_element_topic_broker_calendar_blocker_v1_en.png){ class="shadow lightbox" title="Personal calendar, week view · 2026.12.16" }

As soon as enrollment is done, OpenOlat removes all BLOCKER entries. The dates of the topics with the status "Enrolled" are then in the calendar with the title of the topic and the note "Confirmed: the topic has been assigned and enrollment is complete.". If course owners or coaches enrol you in a topic before that, this topic gets the confirmed entry at once, and your other topics keep their BLOCKER entry. If you withdraw from a topic with "Withdraw", the entries of this topic disappear.

![Week view with the entries of two assigned workshops; one entry is open with the note Confirmed and the link to the course](assets/course_element_topic_broker_calendar_confirmed_v1_en.png){ class="shadow lightbox" title="Personal calendar, week view · 2026.12.16" }

Which entries a topic gets depends on its [schedule](#topic_broker_execution):

| Schedule of the topic | Entry in the calendar |
|---|---|
| "With specific dates" | one entry per date, with begin and end and, if entered, "Location" and "Description" |
| "With fixed period", "Begin and end date" | one all-day entry over the whole period |
| "With fixed period", "One-day" | one all-day entry on this day |
| "With fixed period" with "Dates within range" | only the individual dates |
| "With fixed period", "Anytime" (no fixed times) | no entry |

![Calendar week per schedule: specific dates with time and location, fixed period and One-day all-day, with dates within range only the dates, with Anytime no entry](assets/course_element_topic_broker_calendar_execution_v1_en.svg){ class="shadow lightbox" title="Schedule of the topic and calendar entry · 2026.12.16" }

OpenOlat manages these entries, in the calendar they show a lock icon. They can only be moved, changed or removed via the topic broker: if your selection, your enrolment or the topic changes, OpenOlat updates the entries itself. If your participation in the course ends, the course owners delete the course element or move the course to the trash, OpenOlat removes the entries. If the course owners open the [selection period](#topic_broker_selection_period) again after the enrolment, the status is "Selection in progress" again, and your selected topics without enrolment appear again as BLOCKER entries in the calendar.

Because the entries are in your personal calendar, you also see them in another calendar program, for example in Google Calendar or in Outlook, if you have integrated your personal calendar there via [iCal](../personal_menu/Calendar.md#share).

The entries are created as soon as system administrators have switched on the calendar module and the personal calendar. If the [calendar](../personal_menu/Calendar.md) is listed in your user tools, both are switched on.

[To the top of the page ^](#topic_broker)<br>
[Up (Course participant perspective) ^](#topic_broker_participant)

---

## Further information {: #further_information}

[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Course element "Topic assignment" >](../learningresources/Course_Element_Topic_Assignment.md)<br>
[Course element "Enrollment" >](../learningresources/Course_Element_Enrolment.md)<br>
[User tools >](../personal_menu/Personal_Tools/index.md)<br>
[User tools: Calendar >](../personal_menu/Calendar.md)<br>
[Course element "Selection" >](../learningresources/Course_Element_Selection.md)<br>
[Import templates >](../basic_concepts/Import_Templates.md)

[To the top of the page ^](#topic_broker)

