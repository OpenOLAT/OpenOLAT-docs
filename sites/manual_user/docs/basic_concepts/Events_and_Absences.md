# Events and absences {: #events_and_absences}

## What types of events are there in OpenOlat? {: #event_types}

There are basically two types of events in OpenOlat:

- Basic events (entries in calendars)
- Events with additional options: They appear in [Courses](../learningresources/Events_and_absences.md), in the [Course Planner](../area_modules/Course_Planner/index.md), and in [Absence Management](../area_modules/Absence_Management.md).
These events can be linked to online meetings, and it is possible to record absences. Teachers can also be booked for these events. As teacher of an event, you enter coaches of the course.<br>
Events with additional options can have the status "Scheduled", "Running", "Done" or "Canceled".<br>
If you do not have the necessary permissions, your view of events may be restricted. 


|                           | Basic event | Event with additional options |
| ------------------------- |:-----------------:|:--------------------:|
|[Events in courses](../learningresources/Events_and_absences.md#edit_events)|   |x|
|[Events in course element appointment scheduling](../learningresources/Course_Element_Appointment_Scheduling.md)|   |x|
|[Events in Course Planner](../area_modules/Course_Planner_Events.md)|   |x|
|[Events in the Absence management](#access_absences)|   |x|
|[Schedule in projects](../area_modules/Project_Schedule.md)| x |  | 
|[Events in (project) to-dos](../area_modules/Project_Schedule.md)| x |  | 
|[Events in the personal menu](../personal_menu/Absences.md)| x | x | 
|[Events in Calendars](../personal_menu/Calendar.md#create_entry)| x |  | 
|[Events in BigBlueButton](../../manual_admin/administration/BigBlueButton_module.md#tab_online-meetings)| x |  | 
|[Events in Microsoft Teams](../learningresources/Course_Element_Microsoft_Teams.md#closed_editor_configuration)| x |  | 

[To the top of the page ^](#events_and_absences)

---

### Which events (with additional options) are displayed? {: #event_conditions}

If an event is missing although it has been entered, this list helps you find the cause. The order is the order of checking, from the overarching setting down to the individual role. The visibility of events depends on

- whether the "Events and absences" module is globally enabled in the system administration: `Administration > Modules > Events and absences`
- whether the [Event & absence management](../learningresources/Course_Settings_Execution.md#lecture_enabled) is switched on in the course concerned: `Course > Administration > Settings > Tab "Execution"`
- whether the "Events" focus element is displayed
- whether there are actually any relevant events
- whether your own role may see the event

!!! tip "An event is missing from the event lists?"

    Check these causes, the most frequent one first:

    - **Event & absence management switched off in the course**: The event appears in no event list, neither in the course nor in Coaching nor in Absence management. In the Course Planner, it stays visible at the implementation.
    - **Implementation without a course**: The event belongs to an implementation, but to no course. It then only appears in the Course Planner.
    - **Module switched off**: The "Events and absences" module is switched off in the system administration.
    - **Role without a view of the event**: Your own role may not see the event.

[To the top of the page ^](#events_and_absences)

---

### Where are the events with additional options displayed? {: #event_display}

Participants see their events in the toolbar of the course under the "Events" icon. They only see their own events and cannot record absences.

On the overview pages in [Coaching](../area_modules/Coaching/Widgets.md#widget_events) and in the [Course Planner](../area_modules/Course_Planner_Dashboard.md#widget_events), the "Events" widget shows the events of the current week.

Which information an event list contains depends on the area:

- **Course Planner**: The list serves the planning. You do not record absences there.
- **Coaching**: Teachers see the events they are entered for, master coaches the events of their implementations. They also record the absences there.
- **Toolbar of a course**: Participants only see their own events with the information relevant to them.

[To the top of the page ^](#events_and_absences)

---

### What statuses can events have in OpenOlat? {: #event_status}

Events with additional options (e.g. in the Course Planner or in Coaching) have one of the following status values:

- Scheduled
- Running
- Done
- Canceled

The next upcoming event carries the label "Scheduled next" instead of "Scheduled".

In the event lists, the status is shown in the "Status" column.

[To the top of the page ^](#events_and_absences)

---


## Which absences can be administrated? {: #administrated_absences}

!!! info "General note"

    In OpenOlat, absences are recorded as a matter of principle, not attendance.

    Which of the following options are available is defined by system administrators in the system administration: `Administration > Modules > Events and absences > Segment "Configuration"`. More on this in [Module Events and absences](../../manual_admin/administration/Modules_Events_and_Absences.md). If any of the options described are not available to you, please contact your system administrators.


### Absences [:octicons-tag-16:{ title="from Release 12.0 (OO-2637)" }](https://track.frentix.com/issue/OO-2637) {: #absences_categories}

In the roll call, each participant is listed with one of these values:

- Present
- Authorized absence
- Unauthorized absence
- Dispensed

Coaches enter absences manually in the roll call of an event, for example under `Toolbar > Events`. This also applies to events with BigBlueButton or Microsoft Teams. If the roll call remains empty until the [auto close period](../../manual_admin/administration/Modules_Events_and_Absences.md#auto_close_period), a set number of days after the event, has expired, OpenOlat closes the event automatically and saves all participants without a notice of absence or dispensation as present.

Participants can find their recorded absences in the [personal menu](../personal_menu/Absences.md).

From the recorded absences, OpenOlat calculates the attendance rate. If it falls below the required rate, for example 80 %, OpenOlat points this out.

### Notices of absence [:octicons-tag-16:{ title="from Release 14.1 (OO-4217)" }](https://track.frentix.com/issue/OO-4217) {: #abcenses_cancellations}

Participants can be allowed to give notice of absence in advance in the [personal menu](../personal_menu/Absences.md#tab_notices_dispensation).

### Authorized absences {: #excused_absences}

An authorized absence is an absence with a recognised reason, for example illness. Those who may authorize absences tick the checkbox "Authorized" in the roll call or authorize a recorded absence later with "Authorize absence". Without a recognised reason, it remains an "Unauthorized absence". System administrators define whether teachers and master coaches may authorize absences.

For the attendance rate, authorized absences count as absent. System administrators can set that they count as present.

### Dispensations {: #dispensations}

A dispensation exempts a person from attending certain events as a matter of principle. It is recorded as a separate notice: absence managers and, depending on their permissions, teachers and master coaches create it with "Record new dispensation", for example under:<br>
`Absence management > Segment "Notices"`<br>
In the roll call, the person is marked as dispensed for these events.

For the attendance rate, dispensations count as absent. System administrators can set that they count as present.

### Appeals {: #appeals}

Participants have the opportunity to appeal against a decision made by coaches, e.g., a supposedly unauthorized absence. Appeals are also recorded in OpenOlat.

[To the top of the page ^](#events_and_absences)

---


## Where can I find the absence management? {: #access_absences}

Depending on the task and the role, you find the absence management in seven places:

1. **Activation and configuration of the module** by system administrators in the system administration at:<br>
   `Administration > Modules > Events and absences`<br>
   [More about that >](../../manual_admin/administration/Modules_Events_and_Absences.md)


2. **Configuration in a course**<br>
    Course owners configure the event and absence management for their course in the course administration:<br>
    `Course > Administration > Settings > Tab "Execution" > Section "Configuration of Event & Absence management in course"`<br>
    [More about that >](../learningresources/Course_Settings_Execution.md#config_event_and_absence_management)


3. **Recording and management in a course by course owners**<br>
    Course owners record the absences in the roll call of an event at:<br>
    `Toolbar > Events`<br>
    In the course administration they get an overview of the attendance of all participants. There they also set which attendance rate an individual person has to achieve:<br>
    `Course > Administration > Events and absences > Segment "Participants"`<br>
    [More about that >](../learningresources/Events_and_absences.md)

4. **Recording and management in a course by coaches**<br>
    Coaches record and manage the absences at:<br>
    `Toolbar > Events`<br>
    [More about that >](../learningresources/Toolbar_Events.md)

5. **Personal absences**<br>
    You and all participants can find your personal absences in your personal menu. If your organization allows it, you also give notice of absence for events there yourself.<br>
    [More about that >](../personal_menu/Absences.md)


6. **Cross-course absence recording by coaches**<br>
    Coaches find the option to record absences in various courses under:<br>
    `Coaching > Events / Absences`<br>
    [More about that >](../area_modules/Coaching_Events_Absences.md)


7. **Cross-course absence management** by authorised persons with the role absence manager.<br>
    Administration includes, for example, processing dispensations and appeals. This administrative task goes beyond simple recording and is therefore assigned to a separate role. Authorised persons find the tools in the main navigation under:<br>
   `Absence management`<br>
   [More about that >](../area_modules/Absence_Management.md)

[To the top of the page ^](#events_and_absences)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Events and absences >](../learningresources/Events_and_absences.md)<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Absence management >](../area_modules/Absence_Management.md)<br>
[Course Element "Appointment scheduling" >](../learningresources/Course_Element_Appointment_Scheduling.md)<br>
[Course Planner: Events >](../area_modules/Course_Planner_Events.md)<br>
[Projects - Schedule >](../area_modules/Project_Schedule.md)<br>
[User tools: To-dos >](../personal_menu/To-Dos.md)<br>
[User tools: Calendar >](../personal_menu/Calendar.md)<br>
[BigBlueButton module >](../../manual_admin/administration/BigBlueButton_module.md)<br>
[Course Element "Microsoft Teams" >](../learningresources/Course_Element_Microsoft_Teams.md)<br>
[Course Settings - Tab Execution >](../learningresources/Course_Settings_Execution.md)<br>
[User tools: Absences >](../personal_menu/Absences.md)<br>
[Module Events and absences >](../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Toolbar: Events >](../learningresources/Toolbar_Events.md)<br>
[Coaching - Widgets >](../area_modules/Coaching/Widgets.md)<br>
[Course Planner: Dashboard >](../area_modules/Course_Planner_Dashboard.md)<br>
[Coaching - Events and Absences >](../area_modules/Coaching_Events_Absences.md)

**Further reading**<br>
[Coaching - People >](../area_modules/Coaching_People/index.md)

[To the top of the page ^](#events_and_absences)

---