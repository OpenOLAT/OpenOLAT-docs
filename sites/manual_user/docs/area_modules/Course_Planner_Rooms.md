# Course Planner: Rooms [:octicons-tag-16:{ title="from Release 21.0 (OO-9570)" }](https://track.frentix.com/issue/OO-9570){:target="_blank"} {: #course_planner_rooms}


## What's the purpose of the "Rooms" area in the Course Planner? {: #purpose}

You see at a glance which rooms are booked for the events of your implementations and where bookings overlap.

The "Rooms" area shows you the room scheduling and the rooms your organisation is responsible for. The information is available to you for reading in the Course Planner. You do not need access to the system administration for this.

[To the top of the page ^](#course_planner_rooms)

---

## Who has access? [:octicons-tag-16:{ title="from Release 21.0.3 (OO-9721)" }](https://track.frentix.com/issue/OO-9721){:target="_blank"} {: #access_roles}

The "Rooms" area in the Course Planner is available to two roles:

* Administrator
* Course planner

All other roles do not see the area, including Product owner, Element owner and Principal. Course owner, Master coach, Coach and Participant work on running the course, not on its organisational planning.

Both roles read the information. System administrators create and change rooms and buildings in the system administration: `Administration > Modules > Rooms`. The complete overview of rights can be found in the [rights matrix](../area_modules/Course_Planner/index.md#rights_matrix) of the Course Planner.

[To the top of the page ^](#course_planner_rooms)

---

## Where can I find the "Rooms" area? {: #access}

You will find the "Rooms" area on the entry page of the Course Planner in the group "Oversight":<br>
`Course Planner > Rooms` [:octicons-tag-16:{ title="from Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039){:target="_blank"}

Until Release 21.1, the button was called "Room management" and was located in the "Tools" area.

!!! tip "Requirement"

    The "Rooms" area is only available if a system administrator has switched on the module "Rooms". If the area is not available, please contact your system administrator or the support of your OpenOlat instance.

[To the top of the page ^](#course_planner_rooms)

---

## Room Scheduling [:octicons-tag-16:{ title="from Release 21.0 (OO-9525)" }](https://track.frentix.com/issue/OO-9525){:target="_blank"} {: #room_scheduling}

Under "Room Scheduling" you see every booking that has arisen from the events of your courses.

A booking arises as soon as you assign a room to an event. It also arises when you copy events: when copying one or several events ([Copying events](Course_Planner_Events.md#copy_events)) [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"}, when copying an implementation together with its events ([Adopt room bookings when copying](Course_Planner_Implementations/Copy.md#copy_rooms)) [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9710)" }](https://track.frentix.com/issue/OO-9710){:target="_blank"} and when copying a course with its events ([Events and room bookings](../learningresources/Course_Copy_Wizard.md#events_rooms)) [:octicons-tag-16:{ title="from Release 21.0 (OO-9459)" }](https://track.frentix.com/issue/OO-9459){:target="_blank"}. Every copy only takes over bookings of active rooms; when copying events and courses, it also only takes over rooms that you can book yourself. [:octicons-tag-16:{ title="from Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} The same applies when copying an implementation. [:octicons-tag-16:{ title="from Release 21.1.5 / 21.2.1 (OO-10205)" }](https://track.frentix.com/issue/OO-10205){:target="_blank"}

Above the table you select the period of the display: "Today and upcoming", "Last 3 months" or "Custom" with a timerange of your own.

Use the pre-defined tabs "All", "Today", "Upcoming" and "With warnings" as well as the filters by building and room to narrow down the display. A full-text search is also available. Above the table on the right you switch between table and calendar; the calendar offers the views "Month", "Week", "Day" and "Year". The switch appears as soon as the display holds at least one booking. Via "Open in Course Planner" you jump from a booking to the corresponding event in the Course Planner; the event opens in a new browser tab. [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"}

![The room bookings of the last 3 months with Date, From, To, Reference, Description, Building, Event, #Participants and #Seats, warnings as a triangle at the start of the row](assets/course_planner_rooms_scheduling_table_v4_en.png){ class="shadow lightbox" title="Room scheduling in the Rooms area · 2026.12.09" }

![The switch between table and calendar with the views Month, Week, Day and Year, below it a section of the month view](assets/course_planner_rooms_scheduling_calendar_v3_en.png){ class="shadow lightbox" title="Calendar of the room scheduling · 2026.10.30" }

### Details of a booking {: #booking_details}

For every booking you see which course, which teachers and which rooms belong to it.

Every booking has its own row in the table; expand the row to do so. The detail view shows the title and the reference of the event with its status badge, any warnings highlighted, the subjects as well as date, time, "Participants" with their number, absences and "Compulsory", that is whether attendance is mandatory. A location appears if a location is additionally recorded as text for the event. Below it you find the "Teachers" as profile cards, depending on your rights with actions such as "Visiting card", "E-mail" and "Chat". If the event belongs to a course, the course follows as a course card. Last come the booked rooms as room cards. If more than one room is booked, the room of the expanded row is shown under "Room", the others under "More rooms for this booking".

![The details of an event without a course, the teachers and two room cards, the first under Room, the second under More rooms for this booking](assets/course_planner_rooms_scheduling_details_v2_en.png){ class="shadow lightbox" title="Expanded booking in the room scheduling · 2026.12.11" }

### View a booking in the calendar [:octicons-tag-16:{ title="from Release 21.0.3 (OO-9715)" }](https://track.frentix.com/issue/OO-9715){:target="_blank"} {: #booking_callout}

A click on a booking in the calendar shows you which event occupies the room.

In the calendar, every booking appears as a calendar entry labelled with the reference of the room and the title of the event, preceded by the time and the duration of the booking, for example "1h" for one hour. Its colour is the colour that is set for the building. A click on the calendar entry opens the "Booking" window with the reference of the room and, if recorded, its description, the title of the event with its reference, the date and the time. Via "Open in Course Planner" you reach the event in the Course Planner.

![The Booking window shows the room, the event with its reference, the date and the time of the clicked booking, plus the Open in Course Planner action](assets/course_planner_rooms_scheduling_callout_v4_en.png){ width="354" class="shadow lightbox" title="Month view in the calendar of the room scheduling · 2026.10.30" }

The window is available in every calendar view of the "Rooms" area: in the room scheduling, in the room list and in the calendar of a single room row. In the table view, the expanded row leads to the [details of a booking](#booking_details) instead.

### Warnings {: #warnings}

A warning shows you that something is wrong with the room of a booking. There are three warnings:

* "The room "..." is double-booked during this period!": Two bookings of the same room overlap in time.
* "There aren't enough seats!": The event has more participants than all rooms booked for it have seats together.
* "The room "..." is inactive!": The booked room is set to inactive in the system administration.

You recognise a booking with a warning by the warning triangle. In the table, it is at the start of the row, and the row is highlighted in colour. The column itself shows a warning triangle in its header; when you point at it with the mouse, its name "Warnings" appears. A click on the warning triangle of a row shows the warnings of this booking. In the calendar, the calendar entry carries the warning triangle before the time, in addition to the colour of its building; the table shows which warning it is. The tab "With warnings" above the table shows only the bookings with a warning, also in the calendar.

[To the top of the page ^](#course_planner_rooms)

---

## Rooms {: #rooms}

Under "Rooms" you see which rooms are available to you and how heavily they are booked.

The list holds the rooms your organisation is responsible for. Use the pre-defined tabs "All" and "Relevant" as well as the filters by status (active/inactive), building and room to narrow down the display. A full-text search is also available. Here, too, you switch to the calendar above the table on the right.

For each room you see, among other things, the building, the "Occupancy rate" (utilisation of the current month) and the column "Next event". Via the "Calendar" icon you open the occupancy of the room, via the "Details" icon a preview of the room with location and map. Via the building link you reach the building concerned.

In the calendar of a single room row, too, a click on a booking opens the ["Booking" window](#booking_callout).

![The rooms with Reference, Description, Status, #Seats, Building, Occupancy rate and Next event, each with a calendar and a details icon](assets/course_planner_rooms_list_v3_en.png){ class="shadow lightbox" title="List of rooms in the Rooms area · 2026.12.09" }

!!! info "Deleted rooms in the system administration"

    The "Rooms" area of the Course Planner holds the active and the inactive rooms. Deleted rooms appear in the system administration under:<br>
    `Administration > Modules > Rooms > Rooms`<br>
    There, the "Deleted" tab lists the deleted rooms.

[To the top of the page ^](#course_planner_rooms)

---

## Manage rooms and buildings [:octicons-tag-16:{ title="from Release 21.0 (OO-9460)" }](https://track.frentix.com/issue/OO-9460){:target="_blank"} {: #admin_edit}

!!! info "Editing only in the system administration"

    System administrators create, edit and delete rooms and buildings in the system administration: `Administration > Modules > Rooms`. There you find "Settings", "Room Scheduling", "Rooms" and "Buildings". [Manage rooms (Administration manual) >](../../manual_admin/administration/Modules_Rooms.md)

[To the top of the page ^](#course_planner_rooms)

---

## Further information {: #further_information}

[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Course Planner: Events >](../area_modules/Course_Planner_Events.md)<br>
[Implementations: Copy element >](Course_Planner_Implementations/Copy.md)<br>
[Copy a course with wizard >](../learningresources/Course_Copy_Wizard.md)<br>
[Module Rooms (Administration manual) >](../../manual_admin/administration/Modules_Rooms.md)<br>
[Course Planner: Import / Export >](Course_Planner_Import_Export/index.md)

[To the top of the page ^](#course_planner_rooms)
