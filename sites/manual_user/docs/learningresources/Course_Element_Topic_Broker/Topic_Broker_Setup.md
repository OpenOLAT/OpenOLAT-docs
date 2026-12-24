# Set up topic broker {: #topic_broker_setup}

Before the participants make their choice, as a course owner you define in the course editor when and how many topics the participants select, which custom fields describe a topic and which topics are available. You find the tabs "Configuration", "Custom fields" and "Topics" under:<br>
`Course > Administration > Course editor > Course element "Topic broker"`


## "Configuration" Tab {: #topic_broker_setup_tab_config}

In the "Configuration" tab you define when and how many topics the participants select, how OpenOlat enrolls them afterwards and who may edit topics and participants besides the course owners. The form is divided into the sections "Topic selection", "Enrollment" and "User rights".

![Configuration tab of the topic broker with the sections Topic selection, Enrollment and User rights, so that you set selection, enrollment and rights in one place](../assets/course_element_topic_broker_config_v1_en.png){ class="shadow lightbox" title="Course editor, course element Topic broker, Configuration tab · 2026.12.16" }


### Topic selection {: #topic_broker_config_topic_selection}

In the "Topic selection" section you define when and how many topics the participants select.

#### Relative dates {: #topic_broker_relative_dates}

The toggle only appears if the course has an execution period with a start date. When it is switched on, you define the start of the selection period relative to "Course start" and enter the number of days it lasts in the field "Duration of selection period".

#### Selection period {: #topic_broker_selection_period}

The selection period is the time frame within which the participants must submit their topic requests. After the selection period has ended, the enrollment follows, automatically or manually, depending on the setting in the field "Trigger enrollment after the deadline".

!!! info "Important"

    Course owners can change the selection period even if OpenOlat has already enrolled the participants. In this case, the status changes back to "Selection in progress". Existing enrollments remain unchanged, but the participants can adjust them again.

#### Selections/Priorities per participant {: #topic_broker_selections_per_participant}

The participants rank the selected topics by their priorities. In this field you specify how many topics count at most. Further topics in a person's list have the status "Over limit". The topics up to this number go into the enrollment.<br>
"Selection period" and "Selections/Priorities per participant" are mandatory fields.

### Enrollment {: #topic_broker_config_enrollment}

In the "Enrollment" section you define for how many topics OpenOlat enrolls each person and how the enrollment is triggered.

#### Enrollments per participant {: #topic_broker_enrollments_per_participant}

Here you define for how many topics a participant is ultimately enrolled, regardless of the number of priorities. This information is binding.

#### Participants can {: #topic_broker_participants_can}

- **Reduce their number of enrollments**: During the selection period, participants can reduce the number from "Enrollments per participant" for themselves, e.g. if they do not want to work on several topics.
- **Withdraw their enrollments**: Participants can withdraw from a topic again after the enrollment.

#### Withdraw deadline {: #topic_broker_withdraw_deadline}

The field appears if "Withdraw their enrollments" is checked. Here you enter the date until which participants can withdraw an enrollment. With "Relative dates" switched on, you enter instead how many days after the selection period withdrawing remains possible.

#### Enrollment method {: #topic_broker_enrollment_method}

The method ["Fair selection"](index.md#topic_broker_algorithm) is available.

#### Criteria {: #topic_broker_criteria}

If topics take place at fixed times, for example as an in-person session, a person should only receive topics they can all attend. To achieve this, check "Execution periods of the topics must not overlap". During the enrollment, OpenOlat then compares whole days from begin to end for topics "With fixed period" and each date with its time for topics "With specific dates". Topics "With fixed period" with the option "Anytime" fit with any other topic. How you define the period and the dates of a topic is described under [Schedule of a topic](#topic_broker_execution).<br>
If topics selected by a person overlap, OpenOlat shows them the note "The execution periods of n topics overlap. When enrolling, a maximum of one of the topics will be considered." in the list "My topics".

#### Trigger enrollment after the deadline {: #topic_broker_trigger_enrollment}

After the selection period has ended, there are two ways to trigger the distribution of the participants: "Manually" by the course owners (see [Manual enrollment](Topic_Broker_Coaching.md#topic_broker_assignment_manually)) or "Automatically" by OpenOlat after the end of the selection period.<br>
If you select "Automatically", the field "Optimization strategy" appears. There you define the principle by which OpenOlat distributes the participants automatically:<br>
**Maximum number of enrollments**: High enrollment rate with minimal waiting list<br>
**Maximum priority consideration**: High degree of fulfillment of participants' priorities<br>
**Maximum number of topics**: High percentage of topics covered thanks to enough participants


### User rights {: #topic_broker_config_rights}

If necessary, coaches can also be given the right to edit topics and/or participants in addition to the course owners.

#### Edit topic {: #topic_broker_edit_topic}

By default, the right to edit the topics is reserved for the course owners. With the checkbox "Coach", the coaches also receive this right.<br>
With the toggle "Show advanced configuration" on the right-hand side, you grant the right specifically to roles, individual persons or groups, optionally with a start and end date.

#### Edit participants {: #topic_broker_edit_participants}

By default, only course owners may edit the topic selection of participants and thereby override it. With the checkbox "Coach", the coaches also receive this right. Coaches without this right can only view the selection and the priorities of a person: the plus symbol in front of a name opens the detail view of this person, under: `Course > Course element "Topic broker" > Segment "Participants"`.<br>
With the toggle "Show advanced configuration" on the right-hand side, you also grant this right specifically to roles, individual persons or groups, optionally with a begin and an end.

!!! info "Important"

    Override a topic selection only in exceptional cases. The [algorithm for topic assignment](index.md#topic_broker_algorithm) distributes the topics neutrally and fairly according to the priorities of all participants. A change by hand decides for a single person outside this procedure.

[To the top of the page ^](#topic_broker_setup)


## "Custom fields" tab {: #topic_broker_setup_tab_custom_fields}

If the participants need further information on each topic for their choice, such as ECTS points or an information sheet, you create additional fields for this in the "Custom fields" tab. Each additional field appears in every topic. You edit or delete a field at any time using the three dots at the end of a row.

![Overview of additional fields: input type and display in table for each field, edit or delete via the three dots](../assets/course_element_topic_broker_custom_fields_v2_en.png){ class="shadow lightbox" title="Custom fields tab in the course editor · 2026.12.23" }

With "Add custom field" a dialog with these fields opens:

![Dialog with the name Fact sheet, the input type File and the toggle Display in table switched on, so that you see the three entries a custom field needs](../assets/course_element_topic_broker_custom_field_add_v2_en.png){ class="shadow lightbox" title="Add custom field dialog · 2026.12.16" }

### Name {: #topic_broker_custom_field_name}

The name entered here appears as an additional field in the dialog "Add topic".

### Input type {: #topic_broker_custom_field_input_type}

- **Text**: When recording a topic, a text entry can be entered for each topic. In the [import](#topic_broker_import_topics) each text field gets its own column.
- **File**: When recording a topic, a file can be uploaded for each topic, e.g. a PDF file with information on the topic. In the [import](#topic_broker_import_topics) each file field gets its own folder in the template "files_import_template.zip".

### Display in table {: #topic_broker_custom_field_display_in_table}

If the toggle is switched on, this field appears by default as a column in the table in the "Topics" tab.


[To the top of the page ^](#topic_broker_setup)


## "Topics" tab (Capturing topics) {: #topic_broker_setup_tab_topic}

Course owners add the selectable topics in the course editor in the "Topics" tab and describe them there with "Add topic". In the course view, you record topics in the segment "Topics" of the course element. There, coaches with the right ["Edit topic"](#topic_broker_edit_topic) add topics as well.

The list of topics shows "Identifier", "Title", "Min." and "Max." among others for each topic. When a topic takes place is shown in the columns "Begin/First date", "End/Last date", "Schedule" with "Anytime", "Fixed period" or "Specific dates", and "Number of dates" (calendar icon in the column header).

![See at a glance when each topic takes place and how many places it has; Add topic creates further ones](../assets/course_element_topic_broker_topics_v2_en.png){ class="shadow lightbox" title="Topics tab in the course editor · 2026.12.23" }

Click the "+" in front of a topic to open its detail view. When it takes place is shown there depending on the [type of schedule](#topic_broker_execution_type):

- **With specific dates**: in the line "Schedule" the number of specific dates with the first and the last date, below it in the table "Dates" each date with "Date", "Time" and, if entered, "Location" and "Description".
- **With fixed period**: in the line "Execution period", with "Dates within range" also with the number of dates.

![Check at a glance on which days, at what time and where a topic with specific dates takes place](../assets/course_element_topic_broker_topic_details_v1_en.png){ class="shadow lightbox" title="Detail view of a topic in the Topics tab, course editor · 2026.12.24" }

OpenOlat enters the period and the dates of a topic in the personal calendar of the participants who have prioritized the topic or are enrolled in it. If you change the title, the schedule or the dates of a topic or delete it, OpenOlat updates these entries, see [Topics in the personal calendar](Topic_Broker_Participants.md#topic_broker_participant_calendar).

The dialog "Add topic" lists the fields in this order:

- **Standard fields**: "Title", "Identifier" (unique short name, such as "SEM01"), "Teaser image", the toggle "With teaser video" with the field "Teaser video", "Description" and "Number of participants" with "Min." and "Max.". You can upload a teaser image of up to 2 MB and a teaser video of up to 100 MB.
- **Schedule**: when the topic takes place, with a fixed period or specific dates, see [Schedule of a topic](#topic_broker_execution).
- **Restrictions**: With the "Group restriction", only the members of the selected groups see the topic.
- **Custom fields**: the additional fields from the tab of the same name, one file of up to 10 MB per file field.

In the following example, the list gets a fourth topic: a paper without fixed dates, with the execution period "Anytime". The section "Custom fields" contains the field "ECTS points" from the tab of the same name.

![Describe a new topic in a single dialog, from the title and the schedule to the additional field ECTS points](../assets/course_element_topic_broker_add_topic_v4_en.png){ class="shadow lightbox" title="Add topic dialog · 2026.12.24" }

[To the top of the page ^](#topic_broker_setup)


## Schedule of a topic [:octicons-tag-16:{ title="from Release 21.2 (OO-9550)" }](https://track.frentix.com/issue/OO-9550){:target="_blank"} {: #topic_broker_execution}

If a topic takes place at fixed times, for example a seminar on several afternoons or a block week, you enter this in the "Schedule" section of the topic. The participants see this information when they make their selection and know on which days they must attend. If the [criterion](#topic_broker_criteria) against overlaps is set in the "Configuration" tab, OpenOlat assigns a person only topics that fit together in time. Otherwise, all entries serve to inform the participants.

You find the "Schedule" section in the dialog "Add topic" and in the dialog "Edit topic". You open the dialog "Edit topic" in the list of topics: click the menu with three dots at the end of the row and then "Edit".<br>
`Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics" > Button "Add topic"`<br>
In the course view, course owners and coaches with the right "Edit topic" record topics under: `Course > Course element "Topic broker" > Segment "Topics"`.

## Schedule type {: #topic_broker_execution_type}

Under "Type" you choose one of two cards:

- **With fixed period**: "Enrollment covers the period from start to end. If no period is specified, it will not be taken into account." Under "Execution period" you choose "Anytime", "Begin and end date" or "One-day". With "Begin and end date" you enter the first and the last day in the field "Date range", with "One-day" you enter the day in the field "Date". For the overlap check, whole days count, from 00:00 on the first day to 23:59 on the last day. A topic with "Anytime" is free in time and fits with any other topic.
- **With specific dates**: "Enrollment covers the individual dates." The topic has one or more dates with date, begin and end. The overlap check compares each date to the minute. Dates that directly follow each other, for example with the end at 12:00 and the begin at 12:00, count as separate.

![Schedule section with the type With specific dates, the checkbox Location and three dates on Tuesdays from 2:00 PM to 4:00 PM, below them the button Add date](../assets/course_element_topic_broker_execution_dates_v1_en.png){ class="shadow lightbox" title="Edit topic dialog · 2026.12.16" }

With "Begin and end date" and with "One-day", the toggle "Dates within range" lets you also enter individual dates, for example the kick-off and the final presentation of a project or the times of a workshop. The dates are provided for the participants' information only. For the enrollment and the overlap check, the whole period counts. Each date lies within the date range of the topic. OpenOlat reports a date outside it with "The date is not within the date range.". With "One-day", you enter only "Begin" and "End" for each date; the date is the day of the topic.

![Type With fixed period with Begin and end date, the switch Dates within range turned on and two dates with a description for the kick-off and the final presentation](../assets/course_element_topic_broker_execution_period_v1_en.png){ class="shadow lightbox" title="Edit topic dialog · 2026.12.16" }

The following overview shows what the overlap check compares for each setting:

![Type branches into With fixed period (Anytime, Begin and end date, One-day) and With specific dates; on the right, what the overlap check compares: nothing, whole days or each date](../assets/course_element_topic_broker_execution_type_v1_en.svg){ class="shadow lightbox" title="Schedule type · 2026.12.16" }

## Enter the dates of a topic {: #topic_broker_execution_dates}

Each date needs "Date", "Begin" and "End". If a date is also to have a location or a description, check "Location" or "Description" under "Details per date". The field then appears for all dates. With "Add date" you add a date. With "Duplicate" you copy a date, with "Remove" you delete it. If only one date is left, "Remove" is greyed out.

The end of a date lies after its begin, otherwise OpenOlat shows "The end must be after the start.". You can save a date in the past. OpenOlat then shows the note "The date starts in the past.". If you change the type in the dialog, the dates you entered are kept.

## Use cases for the schedule {: #topic_broker_execution_examples}

| Case | Setting | Effect on the enrollment |
|---|---|---|
| Seminar on six Tuesdays, 2:00 PM to 4:00 PM | "With specific dates", six dates | A second seminar on Thursdays in the same semester fits in time. A person can receive both seminars. |
| Two workshops on the same day, 10:00 AM to 12:00 PM and 12:00 PM to 2:00 PM | "With specific dates", one date each | The dates directly follow each other and count as separate. A person can receive both workshops. |
| Block week or excursion from 6 to 10 April | "With fixed period", "Begin and end date" | Every other topic with a day or date in this week overlaps. |
| One-day workshop on 15 May | "With fixed period", "One-day", optionally "Dates within range" for the times | For the enrollment, the whole day counts. |
| Project work over the semester with kick-off and final presentation | "With fixed period", "Begin and end date", "Dates within range" for kick-off and presentation | For the enrollment, the whole period counts. The dates are for information only. |
| Literature work without fixed attendance | "With fixed period", "Anytime" | The topic fits with any other topic. |

The first example in comparison: If you enter two seminars in the same month "With fixed period", they overlap. A person then receives one of the two and is on the waiting list for the other. If you enter the same seminars "With specific dates" on Tuesday and Thursday, the person receives both.

![Two seminars in the same month: with fixed period they overlap and a person gets one of them at most, with specific dates on Tuesday and Thursday a person can get both](../assets/course_element_topic_broker_overlap_v1_en.svg){ class="shadow lightbox" title="Overlap with fixed period and with specific dates · 2026.12.16" }

[To the top of the page ^](#topic_broker_setup)

---

## Export/Import topics and data {: #topic_broker_export_import_topics}

With the export you save topics, requests and enrollments as a file or transfer the topics to another course. With the import you record many topics at once, including teaser images, teaser videos and files.

## Export topics {: #topic_broker_export_topics}

You find the button "Export data" in the course editor in the "Topics" tab and in the course view in the segment "Topics":<br>
`Course > Administration > Course editor > Course element "Topic broker" > Tab "Topics" > Button "Export data"`<br>
`Course > Course element "Topic broker" > Segment "Topics" > Button "Export data"`

OpenOlat creates the ZIP file "topicbroker.zip". It contains:

- the Excel file "topicbroker.xlsx" with these worksheets:
    - "Topics": all topics, "Begin" and "End" for topics with a fixed period,
    - "Dates": for each date the "Identifier" of the topic, "Begin", "End", "Location" and "Description", as soon as a topic has dates,
    - "Participants": the priority and the enrollment for each person and topic,
- the folder "topic files" with the teaser image, the teaser video and the files of the custom fields for each topic,
- the folder "topic enrollments" with one Excel file per topic.

![Save topics, requests and enrollments as a file with the button Export data](../assets/course_element_topic_broker_topic_export1_v2_en.png){ class="shadow lightbox" title="Segment Topics in the course view · 2026.12.23" }

## Import topics {: #topic_broker_import_topics}

With the import you create several topics at once or transfer topics from another course element "Topic broker".

Open the "Topics" tab in the course editor or the segment "Topics" in the course view. Click the small arrow next to the button "Add topic" and select "Import topics". The entry is available in both places until the enrollment is done. In the course view, course owners and coaches with the right "Edit topic" see it.

![The entry Import topics opens via the small arrow next to the button Add topic](../assets/course_element_topic_broker_topics_import_entry_v1_en.png){ class="shadow lightbox" title="Topics tab in the course editor · 2026.12.23" }

The window "Import topics" opens with the steps "Topics" and "Overview". In the "Topics" step you fill in the section "Topics", the section "Files" or both. With "Next" you get to the "Overview" step. There you see the recognized topics and, in the column "Import message", any messages before you import them with "Finish".

![Read the order of the columns for the import, download templates, insert topics and upload files](../assets/course_element_topic_broker_topic_import1_v2_en.png){ class="shadow lightbox" title="Topics step in the Import topics window · 2026.12.23" }

![See before the import what OpenOlat does not import: import message for the topic SEM01 with specific dates](../assets/course_element_topic_broker_topic_import2_v1_en.png){ class="shadow lightbox" title="Overview step in the Import topics window · 2026.12.24" }

**Section "Topics"**<br>
Here you insert the topics as rows of an Excel spreadsheet. In Excel, copy the rows below the header row and paste them into the text field "Topics". The columns must be in exactly this order, the columns with a star (*) are mandatory:

Identifier *, Title *, Description, Min. *, Max. *, Begin, End, Group restriction, followed by one column for each custom field with the input type "Text", in the order of the fields in the "Custom fields" tab. In the images above, this is the column "ECTS points".

You fill in these columns as follows:

* **Identifier:** Use letters and digits, such as "SEM01", because the identifier also serves as the folder name for the files of the topic. Each identifier may appear only once in the import.
* **Begin, End:** Enter a date, for example 15.03.2027.
* **Group restriction:** Enter the numbers of groups of this course. Separate several numbers with a comma, without a space after it: `123456,123457`. You find the number of a group in its administration in the tab "Description" under "Details" in the field "Id".

If the course element already contains a topic with the same identifier, OpenOlat updates this topic with the imported data. For this, use exactly the same upper and lower case as in the existing identifier. If the import contains all existing topics, OpenOlat adopts the order of the rows as the order of the topics.

With "Begin" and "End", the import takes over the period of a topic. A new topic from the import has the type "With fixed period". If "Begin" and "End" are left empty, the option "Anytime" applies. You enter the type and the dates of a topic only in the dialog of the topic, see [Schedule of a topic](#topic_broker_execution). An existing topic with specific dates keeps its dates. The "Overview" step points this out: "Begin and end are not imported because the topic has specific dates."

Next to the label "Template", the link "topic_import_template.xlsx" downloads an Excel spreadsheet that contains only this header row. OpenOlat creates the template for this course element when you download it, so it also contains the columns of your custom text fields. Enter the topics below the header row and copy the rows into the text field.

You transfer topics from another course via its [export](#topic_broker_export_topics): Download the ZIP file "topicbroker.zip" there with "Export data", unzip it and copy the rows from the worksheet "Topics" of the file "topicbroker.xlsx". The columns are in the same order there. The values of the custom text fields arrive correctly if both course elements have the same text fields in the same order.

**Section "Files"**<br>
Here you add the teaser image, the teaser video and the files of the custom fields with the input type "File" to the topics. Next to the label "Template", the link "files_import_template.zip" downloads the matching folder structure. For each existing topic, it contains a folder named after the identifier. In it are these empty folders:

- "teaserimage" for the teaser image,
- "teaservideo" for the teaser video,
- one folder for each custom field with the input type "File".

For a new topic that you insert in the section "Topics" of the same import, create a folder with its identifier in the same structure.

Put at most one file in each folder, pack the folders named after the identifiers together as a ZIP file again and upload it in the field "File (.zip)". Instead of the template, you can also upload the whole ZIP file from "Export data": OpenOlat takes the files from its folder "topic files". OpenOlat assigns files only to topics that already exist in the course element or that you insert in the section "Topics" of the same import. [:octicons-tag-16:{ title="from Release 20.1 (OO-7898)" }](https://track.frentix.com/issue/OO-7898)

[To the top of the page ^](#topic_broker_setup)


## Further information {: #further_information}

[Course element "Topic broker" >](index.md)<br>
[Select topics (participants) >](Topic_Broker_Participants.md)<br>
[Supervise topic broker >](Topic_Broker_Coaching.md)<br>
[Import templates >](../../basic_concepts/Import_Templates.md)

[To the top of the page ^](#topic_broker_setup)
