# Course Element "Appointment scheduling" {: #appointment_scheduling}


## Profile

Name | Appointment scheduling
---------|----------
Icon | :o_icon_o_appointment_icon:
Available since | Release 15.3
Functional group | [Administration and organisation](Course_Elements/Administration_and_Organisation/index.md)
Purpose | Appointment finding and enrolment for specific joint appointments
Assessable | No
Specialty / Note |



With the course element "Appointment scheduling", you set appointments with all participants in one place. You choose between two types:

* **Appointment booking:** Participants enrol for fixed appointments, for example for an office hour or a progress meeting.
* **Appointment finding:** Participants indicate which of the suggested appointments suit them. You then confirm the appointment at which the meeting takes place.

You combine the selectable appointments into an occasion. Participants see the appointments of the occasion with time, location and free seats and choose with "Select".

![For the occasion "Progress meeting", participants see three appointments with date, time, location and free seats and choose one of them with "Select"](assets/course_element_appointment_scheduling_view_v1_en.png){ class="shadow lightbox" title="Course element Appointment scheduling as seen by participants · 2026.12.24" }

For each occasion, you define among other things whether several appointments can be selected, how many people there is room for and whether a virtual classroom such as BigBlueButton or Teams is included. How to proceed is described under [Configure occasion](#config_occassion).

[To the top of the page ^](#appointment_scheduling)

---

## In the course editor [:octicons-tag-16:{ title="from Release 15.3 (OO-4918)" }](https://track.frentix.com/issue/OO-4918){:target="_blank"} {: #editor}

In the course editor, you determine who organises the appointments. In this way, you hand over the organisation to the coaches if needed. You also switch on notification and comment here. You then create the occasions and appointments themselves in the [course view](#course_run).

`Course > Administration > Course editor > Course element "Appointment scheduling" > Tab "Configuration"`

OpenOlat saves changes in this tab immediately. They apply in the course as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) it. Under "User rights", you determine whether coaches edit occasions and appointments. By default, they may do both.

![Owners and coaches are organizers, and coaches may edit occasions and appointments; notification and comment are switched off](assets/course_element_appointment_scheduling_config_v1_en.png){ class="shadow lightbox" title="Course editor, Appointment scheduling, tab Configuration · 2026.12.24" }

#### Organizers {: #organizers}

Here you choose whether owners, coaches or both are available for selection as organizer of an occasion. Which person organises an occasion is only defined [in the occasion](#config_occassion).

#### Notification to organizers {: #organizer_notification}

With this option, the organizers of an occasion receive an e-mail as soon as somebody selects an appointment. :octicons-tag-16:{ title="from Release 20.1 (OO-8499)" }

#### Comment {: #comment}

With this option, participants can write a comment on the appointment when enrolling, for example their concern for the office hour. :octicons-tag-16:{ title="from Release 20.1 (OO-8500)" }

#### Edit occasion {: #edit_occasion}

With this right, coaches create new occasions. They also edit, duplicate and delete occasions in which they are entered as organizer, and add further appointments there. Course owners always have this right, for all occasions.

#### Edit appointments {: #edit_appointments}

With this right, coaches change and delete individual appointments and add or remove participants. This right, too, only applies to occasions in which they are entered as organizer. Course owners always have it, for all occasions.

#### Show advanced configuration {: #advanced_configuration}

With the switch "Show advanced configuration" next to a right, you also give it to individual people or groups and limit it in time if needed. Instead of the checkboxes, a table then appears with one row per role, person or group and the columns "Start date" and "End date". You add further rows with "Add users" and "Add groups". If you switch the advanced configuration off again, OpenOlat deletes the settings of this table after a confirmation prompt.

!!! tip "Tip"

    If participants are only to select their appointments within a certain period, limit the access to the course element. In a learning path course, you enter a "Release date" and a deadline "Due date" in the tab "Learning path" for this. In a conventional course, you use the tabs "Visibility" and "Access".

[To the top of the page ^](#appointment_scheduling)

---


## Setup in the course view [:octicons-tag-16:{ title="from Release 15.3 (OO-4918)" }](https://track.frentix.com/issue/OO-4918){:target="_blank"} {: #course_run}

You set up the selectable appointments in the course with the course editor closed.

First, you create an appointment booking or an appointment finding with "Create occasion" and enter the first appointments. With "Add appointment", you add more later. You edit existing appointments via the three-dot menu of the appointment.

[To the top of the page ^](#appointment_scheduling)

---


### Configure occasion [:octicons-tag-16:{ title="from Release 20.1 (OO-8501)" }](https://track.frentix.com/issue/OO-8501){:target="_blank"} {: #config_occassion}

Open the course element in the course and click on "Create occasion". In the dialog, you define what it is about, how participants select and which appointments are available.

![Dialog with all details of an occasion: For "Duration", you add appointments with the plus symbol; with the enrollment deadline enabled, you enter the time before the start of the appointment](assets/course_element_appointment_scheduling_create_occasion_v1_en.png){ class="shadow lightbox" title="Create occasion dialog · 2026.12.24" }

#### Title {: #occasion_title}

Name the occasion, for example "Vote on closing meeting" or "Kick-off meeting". The title is mandatory.

#### Description {: #occasion_description}

Explain what it is about. Participants see the text above the appointments.

#### Type {: #occasion_type}

Choose "Appointment booking" if participants enrol for one or more fixed appointments, for example for lab appointments. Choose "Appointment finding" if you are looking for a joint appointment. You can change the type and the options "Selection of several appointments" and "Confirmation by organizer" until the first person enrols.

#### Configuration {: #occasion_configuration}

"Selection of several appointments": Participants select more than one appointment.<br>"Participants visible to other participants": Everybody sees who has enrolled.<br>"Confirmation by organizer" (only for the appointment booking): A selected appointment is only valid once you [confirm](#config_appointment) it. Until then, participants can deselect it themselves. If the option is switched off, every selection applies immediately.

#### Organizer {: #occasion_organizer}

Choose who organises the occasion. You can choose from the people with the roles that are defined in the course editor under [Organizers](#organizers). If you are one of them, you are already selected. Participants see the name next to the title of the occasion. Coaches only see the occasions in which they are entered here.

#### Location {: #occasion_location}

The location initially applies to all appointments of the occasion. Later, you adjust it for each appointment.

#### Maximum number of participants {: #max_participants}

For the appointment booking, you limit the number of seats per appointment. This value, too, initially applies to all appointments and can be changed later for each appointment.

#### Enrollment deadline {: #enrollment_deadline}

Use the "Enrollment deadline" toggle to define whether a deadline applies. When the toggle is enabled, use the time field to specify how long before the start of the appointment enrolment ends (format "1d 1h 1m" for days, hours and minutes, e.g. "1d" for one day). The enrolment deadline can also be toggled on or off and changed later when editing an existing appointment. :octicons-tag-16:{ title="from Release 20.3.1 (OO-9387)" }

#### Type of appointment {: #appointment_type}

The type of appointment determines how you enter the appointments. "Duration" is suitable for appointments of equal length on the same day, "Start/End" for appointments on different days and "Recurring" for a series on fixed weekdays.

#### Appointments {: #occasion_appointments}

With the plus symbol, you add further appointments for "Duration" and "Start/End", and with the minus symbol you remove them.<br>"Duration": OpenOlat suggests the second appointment on the same day at a later hour. An appointment from 2:00 PM to 2:30 PM is followed, for example, by one at 3:00 PM. Adjust the time if necessary, for example to 2:30 PM. From the third appointment on, OpenOlat adopts the duration and the interval of the two appointments before it.<br>"Start/End": OpenOlat adopts date and times, and you only change the date.<br>"Recurring": You enter the first appointment with its time, the days of the week and the last appointment.

#### Online meeting {: #online_meeting}

If the appointment takes place online, choose "BigBlueButton" or "Teams" and configure the room right here (see [Virtual classrooms](../basic_concepts/Virtual_classrooms.md)). Which of the two are available depends on your OpenOlat instance. With "Other providers", you connect a further meeting system, for example Zoom: You enter the name of the provider and the meeting URL and choose whether the meeting is recorded. If it is recorded, participants tick the checkbox "I agree" before they join the meeting. :octicons-tag-16:{ title="from Release 19.0.4 (OO-7733)" }

!!! note "Note"

    For BigBlueButton and Teams, OpenOlat automatically shows "Online" as the location. If you have entered a location, "Online" is shown next to it in addition.


### Manage an existing occasion {: #manage_occasion}

You edit, duplicate or delete an existing occasion via the cogwheel at the top right of the occasion. With "Participation restrictions", you restrict the occasion to certain groups or individual people. With "Export participants", you download the list of the enrolled people.

![Cogwheel menu of an occasion with "Edit occasion", "Participation restrictions", "Export participants", "Duplicate occasion" and "Delete"; "Show appointments" opens the appointment list](assets/course_element_appointment_scheduling_manage_occasion_v1_en.png){ class="shadow lightbox" title="Course element Appointment scheduling in the course view · 2026.12.24" }

[To the top of the page ^](#appointment_scheduling)

---

### Create appointments {: #create_appointment}

You create the first appointments together with the occasion (see [Configure occasion](#config_occassion)).

You add further appointments later: Open the occasion with "Show appointments" and click on "Add appointment". There, too, you choose between three types of appointment. The button is visible to course owners and to coaches who organise the occasion and have the right "Edit occasion".

![Expanded "Add appointment" button above the appointment list of an occasion: The options are appointments with start/duration, appointments with start/end and recurring appointments](assets/course_element_appointment_scheduling_create_appointment_v2_en.png){ class="shadow lightbox" title="Appointment list of an occasion · 2026.12.24" }

[To the top of the page ^](#appointment_scheduling)

---


### Organize appointments {: #config_appointment}

If you want to see who has enrolled or change an appointment, open the occasion with the link "Show appointments".

In the appointment list, the actions are in the three-dot menu of the appointment: You edit or delete the appointment, add participants and remove them. When removing, you choose whether to delete the person or rebook them to another appointment.

You see the button "Confirm" in two cases:

* **Appointment booking with "Confirmation by organizer":** You confirm each appointment individually as soon as somebody has enrolled.
* **Appointment finding:** You confirm the appointment at which the meeting takes place and choose who takes part. This completes the selection. With "Reopen", you revoke the confirmation.

![Appointment list of an appointment finding: Each appointment shows the enrolled people and the "Confirm" button; in the three-dot menu, you edit or delete the appointment and add or remove people](assets/course_element_appointment_scheduling_manage_appointments_v1_en.png){ class="shadow lightbox" title="Appointment list of an appointment finding · 2026.12.24" }

If you remove or rebook the last person of an immediately confirmed appointment, OpenOlat sets the appointment back to "Unconfirmed". :octicons-tag-16:{ title="from Release 19.0.7 (OO-8100)" }

[To the top of the page ^](#appointment_scheduling)

---

## Participant view [:octicons-tag-16:{ title="from Release 20.1 (OO-8715)" }](https://track.frentix.com/issue/OO-8715){:target="_blank"} {: #participant}

If you open the course element as a participant, you see the occasions for which you can select appointments. If there are several occasions, an overview appears first. With "Select appointments" or "Select", you open the appointments of an occasion.

![Overview from the participant view with two occasions as tiles: The link is called "Select appointments" if several appointments can be selected, otherwise "Select"](assets/course_element_appointment_scheduling_participant_overview_v1_en.png){ class="shadow lightbox" title="Course element Appointment scheduling for participants · 2026.12.24" }

If there is only one occasion, you see the appointments directly before your first selection.

With "Select", you choose an appointment. Depending on the configuration, you select several appointments or write a comment. If an enrolment deadline is set, the appointment shows until when you can enrol.

If a selected appointment has the status "Unconfirmed", the confirmation by the organizers is pending. Until it is confirmed, you can withdraw with "Deselect". A confirmed appointment is changed for you by the organizers. If your selection applies immediately, OpenOlat asks for confirmation before enrolling you.

![Appointment selection: The selected appointment has the status "Unconfirmed" and the button "Deselect", free appointments show "Select" and the enrollment deadline with "Select until"](assets/course_element_appointment_scheduling_participant_selection_v1_en.png){ class="shadow lightbox" title="Appointment selection for participants · 2026.12.24" }

You narrow down the list with the tabs "All", "Future", "Selected" and, for an appointment booking, "Fully booked". For each appointment, you see who has enrolled, provided the organizers allow this. In this way, you find a person with whom you would like to swap an appointment. The organizers carry out the swap.

[To the top of the page ^](#appointment_scheduling)

---

## Email notifications {: #emails}

The course element "Appointment scheduling" automatically informs participants by e-mail. OpenOlat sends an e-mail when:

- a person selects a confirmed appointment,
- an appointment is confirmed or its confirmation is revoked,
- a selected appointment of an appointment booking or the confirmed appointment of an appointment finding is deleted,
- participants are removed from a confirmed appointment,
- participants are rebooked to another appointment.

These e-mails are an integral part of the course element.

Organizers receive an e-mail in two cases:

- when somebody selects an appointment, provided the option "Notification to organizers" is switched on in the course editor (see [In the course editor](#editor)),
- when an occasion with future confirmed appointments is deleted, regardless of this option.

[To the top of the page ^](#appointment_scheduling)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Virtual classrooms >](../basic_concepts/Virtual_classrooms.md)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "Enrollment" >](Course_Element_Enrolment.md)<br>
[Course Element "Calendar" >](Course_Element_Calendar.md)

[To the top of the page ^](#appointment_scheduling)
