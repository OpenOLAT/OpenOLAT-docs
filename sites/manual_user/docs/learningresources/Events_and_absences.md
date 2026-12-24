# Events and absences {: #course_admin_events_and_absences}

With events and absences you keep attendance lists online and document absences. You always record attendance within one course.

For this, you create events in the course and divide each event into units. A morning, for example, is an event with four units of one hour each. If a person misses only one hour, you record the absence for this one unit and not for the whole event.

Course owners create the events themselves, or they come from an external administration system of your organization. The events appear in the course calendar if "Synchronize course calendar" is switched on for the course: [Course Settings - Tab Execution](../learningresources/Course_Settings_Execution.md#course_calendar_sync).

To use events and absences in the course, you as course owner switch on "Event & absence management":<br>
`Course > Administration > Settings > Tab Execution`<br>
After that, further settings are available there, and the "Events" icon appears in the course toolbar.


## "Events" in the toolbar {: #toolbar_events}

As a course owner, you create events here and manage the absences. You find largely the same options in the Administration menu of the course:<br>
`Course > Administration > Events and absences`

![The menu entry "Events and absences" opens the event and absence management for course owners](assets/events_and_absences_adminmenu_v2_en.png){ class="shadow lightbox" title="Menu Administration of a course · 2026.10.09" }

As a coach, you open the events only via the "Events" icon in the toolbar; the Administration menu has no entry "Events and absences". You do not create new events. You see the existing events and, if switched on in the course, record the absences. With "Show only mine" you see only the events where you are entered as teacher.

![Coaches reach the events only via the toolbar icon "Events"; for them the Administration menu contains no entry "Events and absences"](assets/events_and_absences_toolbar_for_coach_v1_en.png){ class="shadow lightbox" title="Course toolbar in the coaches' view" }

Participants open their events in the course via the "Events" icon in the toolbar, on site as well as online, for example in a blended learning course.

![Participants open the course's event list via the toolbar icon "Events", with date, time, title, status, location and teachers](assets/events_and_absences_participant_v1_en.png){ class="shadow lightbox" title="Event list in the participants' view" }

Participants find their own absences in the user tools in the [Absences menu](../personal_menu/Absences.md).

[To the top of the page ^](#course_admin_events_and_absences)

---

The following sections describe the view of the course owners. Above this view there are buttons next to each other, the segments "Events" and "Participants", plus "Appeals" if the option ["Appeal absence enabled"](../../manual_admin/administration/Modules_Events_and_Absences.md#appeal_enabled) is switched on in the system administration. The active segment is highlighted, a click on another one switches the view below.

## Events [:octicons-tag-16:{ title="from Release 12.0 (OO-2636)" }](https://track.frentix.com/issue/OO-2636) {: #tab_events}

In the segment "Events" you see and manage the events of the course.

![The event management for course owners with the segments Events, Participants and Appeals and the expanded detail view of an event](assets/events_and_absences_owner_v1_en.png){ class="shadow lightbox" title="Segment Events in the course administration" }

### Display events {: #display_events}

You narrow down the event list with the tabs and filters. If you have assigned events to subjects (taxonomy), you can also filter by them. You expand the details of an event with the + at the beginning of its row.

In the 3-dot menu at the end of each line, you find the actions for an event:

- **Edit** and "Copy"
- **Change to an online meeting** or "Change to an on-location meeting", for an event with an online meeting additionally "Join online meeting"
- **Mark as exam**, for an event already marked instead "Edit exam" and "Delete exam", see [Mark event as exam](#mark_event_as_exam)
- **Absence list** and "Attendance list" as PDF, "Log" and "Export" as Excel file
- **Reopen event** for a closed or cancelled event, see [Reopen events](#reopen_events)
- **Delete**

![The 3-dot menu of a scheduled event offers Edit, Copy, Change to an online meeting, Mark as exam, Absence list and Attendance list, Log, Export and Delete](assets/events_and_absences_event_menu_v1_en.png){ class="shadow lightbox" title="Segment Events in the course administration" }

If the course is used in the Course Planner, you manage its events there. In the Course Planner you edit, copy and delete an event and change it to an online meeting or an on-location meeting. The menu in the course then contains the remaining entries. If the events come from an external administration system, you may have to edit and delete them in that system.

The page on the toolbar describes which entries coaches see in the same menu: [Menu at the end of the row](../learningresources/Toolbar_Events.md#lists_and_export)

Use the column selection (gear icon) to show further columns. If the module "Rooms" is activated, the column "Rooms" with the booked rooms of the event is available there.


[To the top of the page ^](#course_admin_events_and_absences)

---

### Views: timeline and table {: #views}

The event list is available in two views. The two switches sit next to each other above the list on the right: the "Timeline" on the left, the "Table view" on the right. For course owners the table view is preset, participants see the timeline.

In the timeline, each event stands as its own block, grouped by year and date. The head of the block names the title and the reference of the event with the status badge on the left, and the time below it. The 3-dot menu with the actions for the event is on the right. Optional additions are: the subjects as labels below the title, the location, and for an online meeting the button to join. If lead or follow-up times are recorded, they appear as a minute value after the time.

[To the top of the page ^](#course_admin_events_and_absences)

---

### Detail view of an event [:octicons-tag-16:{ title="from Release 21.0 (OO-9526)" }](https://track.frentix.com/issue/OO-9526){:target="_blank"} {: #event_details}

In the table view, a click on the + at the beginning of a line expands the detail view; in the timeline it is the arrow at the bottom edge of the block. The content is the same in both views.

In the table view, a title line at the top names the title and the reference of the event, the badges "Status" and "Absences", and on the right the action "Edit". In the timeline this line is missing because the head of the block shows the same information; there you edit the event via the 3-dot menu.

Below it, one line shows the date, time, participants and compulsory presence. "Unit" only appears if the event covers more than one unit, "Location" only if a location is recorded.

The teachers follow as user cards with business card, e-mail and chat. If nobody is assigned, it says "No teachers assigned yet.".

The remaining details only appear if they are maintained for the event:

* **Online meeting**: "Join online meeting" as a highlighted button, plus the link to a stored recording.
* **Room**: the room card under the label "Room", with several rooms under "Rooms". If a room is double-booked during the period of the event, the warning appears below the room card and the card gets a yellow border. [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"}
* **Description** and "Preparation/Follow up" as their own paragraphs.

At the very bottom a table shows who the event is for: one row per course, group or element of the Course Planner, with the number of participants and whether they are included or excluded. How to leave participants out is described under [Exclude participants](#exclude_participants).

![Expanded event with date, time, location, compulsory presence, room card, description, preparation and at the bottom the table of who the event is for](assets/events_and_absences_timeline_v2_en.png){ class="shadow lightbox" title="Timeline of the event list · 2026.10.09" }

You assign rooms in the Course Planner. A standalone course therefore shows no room cards: [Book rooms for an event >](../area_modules/Course_Planner_Events.md#room_booking)

[To the top of the page ^](#course_admin_events_and_absences)

---


### Create/Edit event {: #edit_events}

You create an event with the "Add event" button at the top right above the list in the segment "Events".

![The "Add event" button at the top right above the event list](assets/events_and_absences_tab_events_create1_v1_en.png){ class="shadow lightbox" title="Segment Events in the course administration" }

!!! info "Important"

    OpenOlat shows the "Add event" button only in a standalone course. You see the usage of the course under:<br>
    `Course > Administration > Settings > Tab Share > Section Usage`<br>
    If the course is used in the Course Planner, you create and manage the events in the Course Planner.

In the dialog "Add event" you enter the details of the event.

![Dialog with the mandatory fields Title, Date, Time and Unit, the switched-on Online meeting with Meeting link and the switch Compulsory](assets/events_and_absences_tab_events_create2_v3_en.png){ class="shadow lightbox" title="Dialog Add event" }

**Title**: Give the event a meaningful name.

**Reference**: The optional reference distinguishes events with the same title.

**Date**: The date is a mandatory field.

**Time**: The time is also a mandatory field, because without a time the calendar, for example, does not display the event correctly.

**Unit**: Here you specify how many (time) units the event comprises, 1 to 12.<br>
Example: An event lasts 2 hours and is divided into 4 thematic units (4 x 0.5 hours).

!!! info "Important"

    If the events come from an external administration system that synchronises them to OpenOlat, the "Unit" field is locked in OpenOlat. The value comes from this system, and you change it there. The field is also locked as soon as the roll call of the event has been closed.

**Location**: Here you specify where the event takes place, for example the on-site location or the exact room designation.

**Online meeting**: If the event is to take place online, switch on "Online meeting". Available options are BigBlueButton, Microsoft Teams and "Meeting link". The meeting link covers other providers, for example Zoom. For this option, enter the "Meeting link provider name" and the "URL to join meeting".<br>
The online meeting takes over the title, time and people from the event. You open it later in the event list via "Join online meeting".
Participants reach it via the calendar or the "Events" icon in the toolbar.

**Recording URL**: Here you enter any URL under which the recording of the meeting can be accessed. The field is also available if the switch "Online meeting" is switched off.

**Subjects**: Here you assign the event to one or more terms of a stored taxonomy. This way you find the event faster.

**Teacher**: Select the course coaches who lead the event. For a new event, all course coaches are preselected. Only the selected course coaches can record attendance in the event. (Only a person who also has the role "Coach" can be added as a teacher.) If a course owner also wants to take on this function, this person must additionally register as a course coach in the course.

**Description**: Here you optionally add a description of the event.

**Preparation/Follow up**: Here you give the participants a preparation or follow-up assignment for the event. The calendar shows it, provided the events are synchronized with the course calendar:<br>
`Course > Administration > Settings > Tab Execution`

**Compulsory**: If the switch is set to "Off", absence recording is switched off for the event.

[To the top of the page ^](#course_admin_events_and_absences)

---


### Copy or delete events {: #copy_delete_events}

Tick one or several events in the first column. The buttons "Copy" and "Delete" then appear above the list.<br>
You also copy or delete a single event via the 3-dot menu at the end of its row.

![With an event selected, the buttons "Copy" and "Delete" appear above the list; the same options are available in the 3-dot menu at the end of the line](assets/events_and_absences_tab_events_copy_v1_en.png){ class="shadow lightbox" title="Segment Events in the course administration" }

### Copying one or several events [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"} {: #copy_events}

If the same lesson takes place again, copy the event and then only change the date and time. The copy takes over the other details of the source event. You copy events in the segment "Events":<br>
`Course > Administration > Events and absences > Segment "Events"`

**Copying one event:** Select "Copy" in the 3-dot menu of the event. OpenOlat does not create the copy yet, but opens the dialog "Edit event" with all details taken over. Title and reference carry the suffix "(Copy)", date and time are still those of the source event. Adjust the date and time and click "Save". Only then is the new event created; with "Cancel", none is created. The "Copy" button above the list behaves the same way if you have ticked exactly one event.

![The dialog Edit event of a copy: title and reference with the suffix (Copy), all other details taken over from the source event, date and time still unchanged](assets/events_and_absences_copy_event_dialog_v1_en.png){ class="shadow lightbox" title="Dialog Edit event of a copy · 2026.10.21" }

**Copying several events:** Tick the events and click "Copy" above the list. OpenOlat creates the copies immediately, without a dialog. Each copy is on the same date and at the same time as its source event. Then open each copy with "Edit" and reschedule it.

The copy takes over from the source event:

- **Title** and "Reference", each with the suffix "(Copy)". If the source event has no reference, the field stays empty.
- **Date**, "Time" and "Unit"
- **Location** and "Recording URL"
- **Online meeting**: The copy takes over a meeting link with provider name and URL. With BigBlueButton and Microsoft Teams, the copy gets its own meeting with the same settings. This way, the participants of two events do not meet in the same meeting.
- **Subjects**
- **Teacher**: the same teachers as the source event. If the source event has no teachers, the copy has none either. Unlike with a new event, not all course coaches are preselected in this case.
- **Description**, "Preparation/Follow up" and "Compulsory"
- **Rooms**, if the event is planned in the Course Planner and the module "Rooms" is activated: only the rooms that you can book yourself, see [Copying events in the Course Planner](../area_modules/Course_Planner_Events.md#copy_events) [:octicons-tag-16:{ title="from Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"}

The recorded absences are not taken over. The attendance check of the copy is open, even if it was already closed for the source event.

!!! warning "After copying several events: include the participants"

    If you copy several events at once, the column "Participants" shows 0 for the copies. In the detail view of a copy, the course appears in the table at the bottom with the status "Excluded". So that the participants belong to the event, select "Include participants again" in the 3-dot menu there, see [Exclude participants](#exclude_participants). A copy that you save in the dialog "Edit event" applies to the participants of the course right away.

[To the top of the page ^](#course_admin_events_and_absences)

---


### Import events [:octicons-tag-16:{ title="from Release 13.0 (OO-3666)" }](https://track.frentix.com/issue/OO-3666){:target="_blank"} {: #import_events}

You enter many events at once faster with an Excel file than one by one in the dialog. To do this, click on the small arrow next to the "Add event" button in the segment "Events" and select "Import events". The arrow only appears together with the button, that is in a standalone course. If the course is used in the Course Planner, you import the events there: [Creating new events in the Course Planner](../area_modules/Course_Planner_Events.md#create_events)

In the step "Data input", the wizard "Import events from Excel" offers the link "Template excel import" for download. The template is an Excel table with the columns in the order the import requires. The header row is in English. Marked with an asterisk are "External ID", "Title", "Lectures", "Date", "Start", "End", "Compulsory", "Teacher" and "Participants", followed by "Location", "Description", "Preparation" and "Comment". Three sample events show how you specify teachers by e-mail address, username or institution identifier and take participants from the course, from a group or from an element of the Course Planner.

Copy the completed rows without the header row from the Excel file into the field "Copied columns from Excel (comma separated)". The import skips a row without an entry in "Participants" and in the columns after it, without a message. If a row carries the External ID of an existing event, the import updates this event instead of creating a new one. In the step "Overview" you see the events before OpenOlat saves them.

![The small arrow next to the "Add event" button opens the option "Import events"](assets/events_and_absences_tab_events_import_v1_en.png){ class="shadow lightbox" title="Segment Events in the course administration" }

[To the top of the page ^](#course_admin_events_and_absences)

---

### Mark event as exam [:octicons-tag-16:{ title="from Release 14.0 (OO-4045)" }](https://track.frentix.com/issue/OO-4045) {: #mark_event_as_exam}

If an event takes place as an exam, you mark it via "Mark as exam" in the 3-dot menu. OpenOlat creates an assessment mode for this, which takes the date, time and participants from the event. In the following dialog, you select the course elements of the exam and, if required, switch on the [Safe Exam Browser](../../manual_how-to/SEB/SEB.md): [Assessment mode from an event](../learningresources/Assessment_mode.md#exam_from_event)

![Entry "Mark as exam" in the 3-dot menu at the end of the event row](assets/events_and_absences_tab_events_mark_as_exam_v2_en.png){ class="shadow lightbox" title="Segment Events in the course administration · 2026.10.09" }

After saving, the column "Exam" shows a symbol, and the 3-dot menu offers "Edit exam" and "Delete exam". The exam also appears in the assessment management of the course under `Course > Administration > Assessment management`.

![Symbol in the column Exam and the entries Edit exam and Delete exam in the 3-dot menu](assets/events_and_absences_tab_events_exam_marked_v3_en.png){ class="shadow lightbox" title="Segment Events in the course administration · 2026.10.09" }

Coaches have the same entry in the toolbar. The page on the toolbar describes who else can use it and why it can be missing: [If "Mark as exam" is missing](../learningresources/Toolbar_Events.md#mark_as_exam_missing)

[To the top of the page ^](#course_admin_events_and_absences)

---


### Cancel events {: #cancel_events}

You cancel events via the ["Events" icon in the toolbar](../learningresources/Toolbar_Events.md#cancel_events).

[To the top of the page ^](#course_admin_events_and_absences)

---


### Close events {: #close_events}

You close events via the ["Events" icon in the toolbar](../learningresources/Toolbar_Events.md#close_events).

[To the top of the page ^](#course_admin_events_and_absences)

---

### Reopen events [:octicons-tag-16:{ title="from Release 13.0 (OO-3716)" }](https://track.frentix.com/issue/OO-3716){:target="_blank"} {: #reopen_events}

As a course owner, you reopen a closed event: choose "Reopen event" in the 3-dot menu of its row.

Alternatively, click the "Events" icon in the course toolbar. In this event list, the book icon ("Edit absence") opens the absence recording of the event, and there you click "Reopen event".

![The book icon "Edit absence" opens the absence recording; the button "Reopen event" opens the closed event again](assets/events_and_absences_reopen_event2_v1_en.png){ class="shadow lightbox" title="Absence recording of an event" }

[To the top of the page ^](#course_admin_events_and_absences)

---

### Manage teachers [:octicons-tag-16:{ title="from Release 20.0.3 (OO-8622)" }](https://track.frentix.com/issue/OO-8622) {: #manage_teachers}

Tick one or several events in the first column. The button "Manage teachers" then appears above the list. In the dialog of the same name, you assign teachers to individual events with a tick, or to all selected events at once with "Assign to all events" and "Remove from all events".

![With an event selected, the button "Manage teachers" appears above the event list next to the buttons "Copy" and "Delete"](assets/events_and_absences_tab_events_teachers1_v1_en.png){ class="shadow lightbox" title="Segment Events in the course administration" }

![In the "Manage teachers" dialog, teachers are assigned to or removed from individual events via checkbox or from all events via the buttons](assets/events_and_absences_tab_events_teachers2_v1_en.png){ class="shadow lightbox" title="Dialog Manage teachers" }

[To the top of the page ^](#course_admin_events_and_absences)

---


### Exclude participants {: #exclude_participants}

If a group of participants is not to take part in an event, you leave them out of this event. To do so, open the detail view of the event (click on the + at the beginning of the row). The table at the very bottom has one row per course, group or element. Open the 3-dot menu at the end of the row and choose "Exclude participants". The column "Status" then shows "Excluded"; with "Include participants again" in the same menu you add the participants back.

![The 3-dot menu at the bottom of the event detail view contains the option "Exclude participants"](assets/events_and_absences_tab_events_exclude_participants_v1_en.png){ class="shadow lightbox" title="Detail view of an event" }

[To the top of the page ^](#course_admin_events_and_absences)


---


## Participants {: #tab_participants}

In the segment "Participants" you see at a glance how the attendance of all participants of the course stands. Owners and coaches are in the list if they are additionally registered in the role participant. With the "Print" button you print the list.

![The participant list shows per person first admission, units, attended, not excused, authorized, dispensed, the coloured bar and the presence rate](assets/events_and_absences_tab_participants_v2_en.png){ class="shadow lightbox" title="Segment Participants in the course administration · 2026.10.09" }

**First admission**<br>
The first admission defines when the person started the course. The events from this date on count for their units and their attendance.

**Units**<br>
The maximum number of units a person can achieve. Future events are already included.

**Attended**<br>
The number of units the person attended. OpenOlat counts the events whose absence recording is closed.

**Not excused**<br>
Units for which the person is marked as not excused.

**Authorized**<br>
Units for which the person is marked as authorized. A reason can be specified.

**Dispensed**<br>
Units for which the person is dispensed, that is [exempted from attending in advance](../basic_concepts/Events_and_Absences.md#dispensations). System administrators define in the system administration whether dispensations count as attended, with the option "Count dispensations as present":<br>
`Administration > Modules > Events and absences > Segment "Configuration"`

**Progress**<br>
The bar shows the attendance graphically. Green stands for attended, orange for authorized, red for absent or not excused, and blue for dispensed units.

:o_icon_o_midwarn:<br>
The attention column with this icon shows whether the person reaches the required attendance rate. You find it in the course settings under [Attendance quota global in %](../learningresources/Course_Settings_Execution.md#global_absence_rate). The red icon :o_icon_o_icon_error: means that the person is below the required rate. The warning icon :o_icon_o_icon_warning: appears when they are less than five percentage points above it.

**Presence**<br>
The attendance rate of the person in percent. The column appears together with the attention column when the attendance rate is calculated for the course.

:o_icon_o_icon_info:<br>
The info column shows details that deviate from the default settings, for example a personal rate or a later course start. You define both with the pencil in the row of the person. The personal rate is the attendance rate this person has to achieve.

If you recorded absences while the participant list was already open, open "Events and absences" again. The list then shows the current values.

[To the top of the page ^](#course_admin_events_and_absences)

---


### Customize the threshold for mandatory attendance {: #personal_rate}

If a person has to achieve a different attendance rate than the other participants, set a personal rate for them. To do this, click the pencil in the row of the person in the segment "Participants".

![The "Edit participant's rate" dialog shows the course's rate and the fields for the personal rate and the first admission of a person](assets/events_and_absences_tab_participants_personal_rate_v2_en.png){ class="shadow lightbox" title="Dialog Edit participant's rate · 2026.10.09" }

[To the top of the page ^](#course_admin_events_and_absences)

---


## Appeals {: #tab_appeals}

If participants consider a recorded absence to be wrong, they submit an appeal. In the segment "Appeals" you as course owner see these appeals. With many appeals, use the filter at the top right above the list to show only the pending, approved or rejected ones.

![The segment "Appeals" lists submitted appeals and offers a filter by Pending, Approved and Rejected](assets/events_and_absences_tab_appeals1_v1_en.png){ class="shadow lightbox" title="Segment Appeals in the course administration" }

You decide on an appeal with the pencil in its row: you give a reason for the decision and set the status to "Approved" or "Rejected". For several appeals at once, tick them and click "Change status". As a rule, absence managers take care of this, for all courses together in the [Absence management](../area_modules/Absence_Management.md).

[To the top of the page ^](#course_admin_events_and_absences)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Settings - Tab Execution >](../learningresources/Course_Settings_Execution.md)<br>
[User tools: Absences >](../personal_menu/Absences.md)<br>
[Module Events and absences >](../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Toolbar: Events >](../learningresources/Toolbar_Events.md)<br>
[Course Planner: Events >](../area_modules/Course_Planner_Events.md)<br>
[How do I prepare an exam with the Safe Exam Browser (SEB)? >](../../manual_how-to/SEB/SEB.md)<br>
[Assessment management: Assessment mode >](../learningresources/Assessment_mode.md)<br>
[Events and Absences (basic concept) >](../basic_concepts/Events_and_Absences.md)<br>
[Absence management >](../area_modules/Absence_Management.md)

**Further reading**<br>
[Coaching - Overview >](../area_modules/Coaching/index.md)<br>
[Coaching - Events and Absences >](../area_modules/Coaching_Events_Absences.md)<br>
[Module Rooms >](../../manual_admin/administration/Modules_Rooms.md)<br>
[Import templates >](../basic_concepts/Import_Templates.md)

[To the top of the page ^](#course_admin_events_and_absences)
