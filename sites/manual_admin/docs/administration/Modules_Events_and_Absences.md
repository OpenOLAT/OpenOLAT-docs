# Module Events and absences {: #module_events_and_absences}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of the activation.

With the module "Events and absences", courses record their events as well as the attendance and the absences of the participants. After a new installation, the module is switched off; it can be used as soon as it is activated in the system administration. System administrators find the configuration under:<br>
`Administration > Modules > Events and absences`

After activation, additional settings for the system-wide configuration are available. If your OpenOlat is not operated by frentix, system administrators switch the module on there themselves.

## Profile

Name | Events and absences
---------|----------
Available since | Release 12.0 (OO-2636)
Default setting | disabled
Controls | Events and absences in courses ([Events and absences](../../manual_user/learningresources/Events_and_absences.md)), the cross-course [absence management](../../manual_user/area_modules/Absence_Management.md) and, for participants, the user tool [Absences](../../manual_user/personal_menu/Absences.md)
Specialty / Note | On instances operated by frentix, the default setting may differ.


[To the top of the page ^](#module_events_and_absences)

---

## Tab Configuration

![Switch for the module and absence option at the top level, below it the course-level configuration with the options Read-only and Overridable.](assets/modules_events_and_absences_config_course_level_v3_en.png){ class="shadow lightbox" title="Tab Configuration on the page Events / Absences" }

The two topmost options apply to the whole system. They are placed outside the section "Course-level configuration".

**Module "Event & absence management"**: The switch for the whole module. If it is set to "off", all further options of this tab are hidden and courses cannot enable the event and absence management.

**Enable absences/notices of absence/dispensations**: Causes coaches to see the "Notifications" tab under `Coaching > Events`.

### Course-level configuration [:octicons-tag-16:{ title="from Release 20.3.8 / 21.0.2 (OO-9676)" }](https://track.frentix.com/issue/OO-9676)

This section sets the default values for all courses. The option "Default configuration" defines whether course owners may change these values per course.

#### Default configuration {: #default_configuration }

Two options are available.<br>
**Read-only**: "The configuration is read-only and cannot be changed." Courses take over the default values set here and cannot change them.<br>
**Overridable**: "The configuration can be overridden in the course settings." Course owners may adapt the default values per course under `Course > Administration > Settings > Execution`.<br>
The selection only applies to the following options of this section. "Safe Exam Browser - Type of use" and "Downloadable configuration file" are excepted: these two settings apply to all courses, also with "Overridable". The values of the "Global configuration" are not affected and always apply system-wide.

#### Roll call enabled {: #roll_call_enabled }

Attendance can only be checked with this option. Teachers then see the participants and the checkboxes.

#### Calculate attendance rate {: #attendance_rate_calculation }

If this option is activated, the attendance rate is calculated in percent.

#### Attendance quota global in % {: #global_absence_rate }

You enter the required attendance here, not the permitted absence: the value indicates the minimum percentage of attendance a person needs to fulfill the conditions of a course. The preset is 80 percent.

#### Synchronize teachers calendars {: #teacher_calendar_sync }

Teachers are coaches of the course whom course owners assign to an event ([Manage teachers](../../manual_user/learningresources/Events_and_absences.md#manage_teachers)). With this option, they receive entries in their personal calendar (not in the course calendar) for those events for which they are assigned as teachers.

#### Synchronize courses calendars {: #course_calendar_sync }

With this option, the course calendar displays the entered events directly, for all participants, teachers and course owners.

#### Event can be marked as an exam {: #event_as_exam }

The help icon next to the option shows the text "If this option is enabled, the event can be marked as an 'Exam'. A marked event is executed in assessment mode, optionally with SEB."<br>
The option is the default value for all courses. It applies in every course that does not override the default configuration under `Course > Administration > Settings > Execution`. If it is switched off, the entry "Mark as exam" in the 3-dot menu of the events is missing in these courses: for course owners in the course administration and for coaches in the course toolbar. No note on the cause appears in the course. The user manual describes further reasons for a missing entry: [If "Mark as exam" is missing](../../manual_user/learningresources/Toolbar_Events.md#mark_as_exam_missing)<br>
The option itself only appears if the assessment mode is enabled system-wide. You find the switch "Enable assessment mode" in the system administration under:<br>
`Administration > e-Assessment > Assessment management`<br>
The following fields "Prep time", "Follow-up", "Admissible IP addresses", "Safe Exam Browser - Type of use" and "Downloadable configuration file" appear if "Default configuration" is set to "Overridable" or if "Event can be marked as an exam" is enabled. They are all hidden only if "Default configuration" is set to "Read-only" and the option is switched off.<br>
The fields set the default values for the assessment mode that is created when an event is marked as an exam. "Prep time" and "Follow-up" are the minutes during which OpenOlat is locked for the participants before the start and after the end of the exam. "Admissible IP addresses" restricts access to the exam to the addresses entered. The user manual describes the fields in the assessment mode: [Assessment mode from an event](../../manual_user/learningresources/Assessment_mode.md#exam_from_event)

#### Safe Exam Browser - Type of use {: #seb_type_of_use }

Defines where assessment modes from events take the settings of the Safe Exam Browser from: from a configuration template or from manually entered keys. The selected type applies to all courses. Courses cannot override it, not even with "Overridable". The type takes effect in the dialog that appears when an event is marked as an exam.<br>
**From template (recommended)**: After switching on "Use Safe Exam Browser", the dialog shows the field "Configuration" with the active templates. System administrators maintain the [configuration templates](e-Assessment_AssessmentMgmt.md#tab_seb) in the system administration under `Administration > e-Assessment > Assessment management`, tab "Safe Exam Browser configuration".<br>
**With manual keys**: The dialog shows the read-only field "Safe Exam Browser Keys". You enter the system-wide default value directly below this setting in the field "Safe Exam Browser Keys". It can be overridden per course in the field ["Safe Exam Browser Keys"](../../manual_user/learningresources/Course_Settings_Execution.md#seb_key) under `Course > Administration > Settings > Execution`.

!!! note "Note: effect in the course"

    Whether an exam requires the Safe Exam Browser is not determined by this setting. In the course, this is decided by whoever marks the event as an exam, with the switch "Use Safe Exam Browser" in the dialog of the exam. With "From template (recommended)", this person additionally selects one of the active templates in the field "Configuration"; the template marked as default is preselected.

    Assessment modes that do not originate from an event are independent of this setting. There, the type is chosen per assessment mode in the field "SEB configuration":<br>
    `Course > Administration > Assessment management`

    Course owners enable the event and absence management in the course: [Configuring event and absence management in the course](../../manual_user/learningresources/Course_Settings_Execution.md#config_event_and_absence_management). The user manual describes where the entry "Mark as exam" is located, who can use it and why it can be missing: [Toolbar: Events, Mark an event as an exam](../../manual_user/learningresources/Toolbar_Events.md#mark_event_as_exam)

#### Downloadable configuration file {: #seb_downloadable_config }

This option appears with the type "From template (recommended)". It defines for all exams from events whether participants can download the configuration file of the Safe Exam Browser. The value cannot be changed in the dialog of the exam. The file is important if the participants use their own devices for the exam (BYOD).


### Global configuration

![System-wide defaults for periods, authorized absences and appeals, which no course can override.](assets/modules_events_and_absences_global_config_v1_en.png){ class="shadow lightbox" title="Section Global configuration in the tab Configuration" }

These values apply to all courses. Courses cannot override them.

#### Daily recording of absences {: #daily_absence_recording }

Defines from when teachers may record absences. "No, only from the start time of the event" releases the event only at its start time. "Yes, allow recording of absences for all events of the current day" releases all events of the current day.

#### Allow holding partial events {: #partially_done }

When completing an event, the number of units that have actually been completed can be selected under "Effective units". This means that the attendance rate is only partially calculated.

#### Event status {: #event_status }

If this option is selected, whole events can be cancelled. A cancelled event does not count for the attendance quota.

#### Default number of planned units {: #default_planned_lectures }

The number of units a new event receives by default. 12 is the maximum number of units per day.

#### Reminder enabled {: #reminder_enabled }

This activates the reminder function. The reminder period and the auto close period must then be defined.

#### Reminder period in days {: #reminder_period }

The reminder period is entered here in number of days. Once this number of days has been reached, the teacher is reminded to check attendance. One day corresponds to 24 hours and counting begins at the end of the event entered.

#### Auto close period in days {: #auto_close_period }

Again, the number of days is entered. After this period has expired, the status of the event is automatically set to completed. The attendance check already entered is saved. If nothing is entered, all participants are saved as present. The count begins on the day after the event has reached its end time and runs until the end of the day.

#### Authorized absences {: #authorized_absences }

This option allows absences to be authorized. If it is switched off, all absences are considered unauthorized.

#### Count authorized absence as attendant {: #authorized_absences_as_attendance }

With this option, authorized absences and dispensations count as present for the calculation of the attendance rate.

#### Count dispensation as attendant {: #dispensations_as_attendance }

With this option, dispensations count as present for the calculation of the attendance rate. The option only appears as long as "Count authorized absence as attendant" is switched off.

#### Absence per default authorized {: #absences_default_authorized }

In principle, registered absences are considered unauthorized. This option automatically sets all entered absences to authorized. If this is not the case, the absence must be manually set to unauthorized.

#### Course owner can see all courses in elements {: #owner_view_all_courses }

Affects the event list of an element in the Course Planner. An element is a building block in the structure of a product, for example a semester, a module or an implementation; the courses are attached to the elements. The option affects element owners, even though the label names course owners. If it is switched off, element owners only see the courses they are involved in there. If it is switched on, they see all courses of the element with events. Course planners, administrators, principals and product owners always see all courses.

#### Appeal absence enabled {: #appeal_enabled }

If this option is switched on, participants are given the opportunity to submit an appeal for a registered absence. This may be necessary, for example, if an absence is subsequently recognized as authorized or if the teacher has entered an absence incorrectly.

#### Appeal absence period in days {: #appeal_period }

The appeal period begins as soon as the event is completed. Either the teacher has manually set the event to completed or the auto close period has expired and the event has been set to completed automatically. The counting of days begins on the day after the status of the event has been set to completed. Whole days are then counted and the deadline for appeals is at the end of each day.

#### Default display in course {: #display_in_courses }

Defines which events teachers see in the course: "Events of all teachers" or "Only my events".


[To the top of the page ^](#module_events_and_absences)

---


## Tab Permissions

In this tab, you define what teachers, master coaches and participants may do with events and absences. These rights are granted system-wide. There is no course-specific right for events and absences.

Master coaches have the role master coach in the Course Planner. They look after the participants of an implementation across all courses of the implementation, even where they are not entered as coaches in the single courses. These participants are the "people they supervise" in the rights below. The role is assigned at the element in the Course Planner: [Roles and rights in the Course Planner](../../manual_user/area_modules/Course_Planner/index.md#roles_rights).

??? info "What coaches are allowed to do"

    Coaches find no entry in the course administration, but the "Events" tool in the course toolbar. There they record attendance and absences and can mark their events as an exam as well. This view is described in the user manual: [Toolbar: Events, Call as coach](../../manual_user/learningresources/Toolbar_Events.md#call_as_coach)

    This tab defines whether teachers may authorize absences, record notices or view and approve appeals.

    In the course, owners control who is assigned to an event as a teacher: [Manage teachers](../../manual_user/learningresources/Events_and_absences.md#manage_teachers). Coaches see their own events; the setting "Default display in course" in the global configuration defines whether the events of the other teachers can be displayed in addition.

![Three permission blocks for teachers, master coaches and participants, all granted system-wide.](assets/modules_events_and_absences_tab_permissions_v1_en.png){ class="shadow lightbox" title="Tab Permissions on the page Events / Absences" }

### Teachers / master coaches permissions

All three permission blocks are listed under this title, including the right of the participants at the bottom. Some rights only appear when the related option of the global configuration is switched on: the rights to authorize with ["Authorized absences"](#authorized_absences), the rights on appeals and "Participants are allowed to notify an absence" with ["Appeal absence enabled"](#appeal_enabled).

#### Teachers can authorize absences {: #teacher_authorize_absence }

Teachers can mark a recorded absence as authorized.

#### Teachers can see appeals {: #teacher_see_appeal }

Teachers see the appeals for their own events.

#### Teachers can authorize appeals {: #teacher_authorize_appeal }

Teachers can accept or reject an appeal.

#### Teachers can record notice of absences {: #teacher_record_notice }

Teachers can record notices of absence, dispensations and absences without notice.

#### Master coaches can see absences {: #mastercoach_see_absence }

Master coaches see the absences of the people they supervise.

#### Master coaches can record notice of absences {: #mastercoach_record_notice }

Master coaches can record notices of absence, dispensations and absences without notice.

#### Master coaches can authorize absences {: #mastercoach_authorize_absence }

Master coaches can mark a recorded absence as authorized.

#### Master coaches can see appeals {: #mastercoach_see_appeal }

Master coaches see the appeals of the people they supervise.

#### Master coaches can authorize appeals {: #mastercoach_authorize_appeal }

Master coaches can accept or reject an appeal.

#### Master coaches can reopen events {: #mastercoach_reopen_events }

Master coaches can reopen a completed event in order to correct the attendance check.

#### Participants are allowed to notify an absence {: #participant_notice }

Participants can notify an absence for an event themselves.


[To the top of the page ^](#module_events_and_absences)

---


## Tab Reasons events

Events can be ended automatically or manually. If an event is ended earlier, for example, a reason should be given. When an event is closed or cancelled, the reason is selected from a list in the field "Reason".

The available terms and descriptions for these reasons can be defined here by system administrators.

If no reasons are entered here, the reason selection does not appear when the event is closed.


[To the top of the page ^](#module_events_and_absences)

---


## Tab Reasons absences [:octicons-tag-16:{ title="from Release 14.1 (OO-4155)" }](https://track.frentix.com/issue/OO-4155)

In the course, owners and coaches record absences. Various terms can be selected for the reason for the absences, such as "illness", "accident", "teacher ill", etc.

The selection of terms and descriptions offered there can be defined here.

[To the top of the page ^](#module_events_and_absences)

---


## Tab Report

Reports for specific time periods can be displayed here. You can preselect according to the status of the events:

- Open
- Closed
- Auto-closed
- Reopen

All reports can also be downloaded as Excel files.

[To the top of the page ^](#module_events_and_absences)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Events and absences >](../../manual_user/learningresources/Events_and_absences.md)<br>
[Absence management >](../../manual_user/area_modules/Absence_Management.md)<br>
[User tools: Absences >](../../manual_user/personal_menu/Absences.md)<br>
[Toolbar: Events >](../../manual_user/learningresources/Toolbar_Events.md)<br>
[e-Assessment Administration: Assessment management >](e-Assessment_AssessmentMgmt.md)<br>
[Course Settings - Tab Execution >](../../manual_user/learningresources/Course_Settings_Execution.md)

**Further reading**<br>
[As a system administrator, how do I set up the Safe Exam Browser (SEB) system-wide? >](../../manual_how-to/SEB_Admin/SEB_Admin.md)<br>
[Module Rooms >](Modules_Rooms.md)<br>
[Module Course Planner >](Modules_Course_Planner.md)

[To the top of the page ^](#module_events_and_absences)
