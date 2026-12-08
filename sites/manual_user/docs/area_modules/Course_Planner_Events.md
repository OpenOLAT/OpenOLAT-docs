# Course Planner: Events [:octicons-tag-16:{ title="from Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #events}


![The way to the events: the Course Planner entry in the main navigation and the Events button, both highlighted](assets/course_planner_events_access_v4_en.png){ class="shadow lightbox" title="Start page of the Course Planner" }

## Which events does the Course Planner cover? {: #type_of_events}

In the Course Planner you see and plan the events of your implementations, for example the course days of a module. Events from other areas, such as projects, do not appear here.

[To the top of the page ^](#events)

---

## Where can I see events? {: #display_events}

### Selection of current events [:octicons-tag-16:{ title="from Release 20.0 (OO-8067)" }](https://track.frentix.com/issue/OO-8067){:target="_blank"}

You see the events of the current week on the start page of the Course Planner in the "Events" widget.

![Course Planner entry in the main navigation and Events widget with the week bar and the events of the selected day, both highlighted](assets/course_planner_events_display1_v4_en.png){ class="shadow lightbox" title="Start page of the Course Planner" }


### List of all events {: #event_list}

You will find the complete overview of all events in the Course Planner in the "Events" area:<br>
`Course Planner > Events`

Use the buttons for the period, the tabs and the filters to narrow down the list. The images under [Views](#views) show what the list looks like.


### Events of an implementation {: #events_of_an_implementation}

You also see the upcoming events of an implementation in its "Overview" tab:<br>
`Course Planner > Implementations > "your implementation" > Tab Overview`

The "Events" widget shows the current week. If no event is left until the end of the week, it shows "No events until the end of the week". "Next event" then takes you to the week with the next event.

![The Events widget shows the next event of the implementation in the week bar](assets/course_planner_events_display4_v3_en.png){ class="shadow lightbox" title="Overview tab of an implementation · 2026.10.08" }

All events of an implementation are in its "Events" tab:<br>
`Course Planner > Implementations > "your implementation" > Tab Events`

In the Course Planner, every part of a product is called an element: the implementation itself and everything below it, for example a module. If your implementation can contain further elements, the buttons "All levels" and "This level" appear above the list:

* **All levels** shows the events of the implementation and of all its elements. This way you also see the events of the modules.
* **This level** shows only the events that belong directly to the open implementation.

The "Element" column shows which element an event belongs to. You show it via the gear icon at the top right above the list. If the two buttons are missing, your implementation cannot contain further elements; its type determines this. Use the tabs and filters to narrow down the list further.

![With All levels the event list also shows the events of the modules, the Element column names the module](assets/course_planner_events_display5_v3_en.png){ class="shadow lightbox" title="Events tab of an implementation · 2026.10.08" }


### Views {: #views}

You see the events as a timeline or as a table. Use the two symbols at the top right above the list to switch the view: the timeline on the left, the table view on the right.

#### Timeline

![Switch to the timeline highlighted, below it the upcoming events as a timeline by day](assets/course_planner_events_display7_v2_en.png){ class="shadow lightbox" title="Timeline in the Events area" }

#### Table view

![Switch to the table view highlighted, below it the events as a table with date, time, title, element and status](assets/course_planner_events_display6_v2_en.png){ class="shadow lightbox" title="Table view in the Events area" }

### Who an event is for [:octicons-tag-16:{ title="from Release 21.0 (OO-9544)" }](https://track.frentix.com/issue/OO-9544){:target="_blank"} {: #event_elements}

In the event list, the "Element" column shows which element an event belongs to, for example the implementation or one of its modules. A click on the name opens this element, even if it does not belong to the implementation or product that is currently open.

If a course is used in several implementations or modules, an event of this course can apply to participants from several elements. You see who an event is for in its detail view: click the + at the beginning of the row. At the very bottom there is a table with one row per element:

* **For participants of** names the element the participants come from. The "Participants" column shows their number.
* **Default element** shows the "Default" label for the default element of the course. You see the same label in the course in the [members management in the Course Planner area](../learningresources/Members_management.md#section_course_planner).
* **Status** shows "Included" if the participants of this element belong to the event, and "Excluded" if they are left out.

If the participants of an element are not to take part in this event, open the 3-dot menu at the end of their row and choose "Exclude participants". With "Include participants again" in the same menu you add them back; the "Status" column shows the new state. You only see both entries if you may edit the event. "Open product" opens the element in a new window.

Above the table, the detail view shows the "Date", "Time", "Unit", "Location", "Participants", "Compulsory" and "Teachers" of the event as well as the associated course under "Course".

![At the bottom of the detail view the table For participants of, in the 3-dot menu Open product and Exclude participants](assets/course_planner_events_event_elements_v2_en.png){ class="shadow lightbox" title="Detail view of an event · 2026.10.08" }


[To the top of the page ^](#events)


---

## How do I create new events? {: #create_events}

You create a new event with "Add event" in the "Events" tab of the implementation:<br>
`Course Planner > Implementations > "your implementation" > Tab Events`

"Add event" is also available in the Events tab of a product as soon as the product has at least one implementation. In the first step of the wizard, "Select element", you choose the implementation or the element the event belongs to:<br>
`Course Planner > Products > "your product" > Tab Events`

In the "Events" area of the Course Planner, "Add event" is greyed out because neither an implementation nor a product is selected there.

To take over many events at once from an Excel file, use the Events tab of an implementation: click the small arrow next to the "Add event" button and choose "Import events".

If you create an event for a course with "Add event", OpenOlat switches on the Event & absence management in the course if it is still switched off. The event is then also available in the course without anyone having to adjust the course settings. Imported events do not switch it on, neither from "Import events" nor from the [import wizard of the Course Planner](Course_Planner_Import_Export/index.md#import_wizard). More on this under [Course Settings - Tab Execution](../learningresources/Course_Settings_Execution.md#lecture_enabled). [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9711)" }](https://track.frentix.com/issue/OO-9711){:target="_blank"}

![The Add event button with the expanded Import events entry](assets/course_planner_events_create_v2_en.png){ class="shadow lightbox" title="Events tab of an implementation · 2026.10.07" }

!!! tip "So an event also appears in the calendar"

    An event is entered in the course calendar only if the implementation is linked to a course and the calendar synchronization is switched on for this course. If no course is linked, the event stays visible in the Course Planner but appears in no calendar. You switch the synchronization on in the course here:<br>
    `Course > Administration > Settings > Tab Execution > Synchronize course calendar`<br>
    More on this under [Course Settings, Tab Execution](../learningresources/Course_Settings_Execution.md#course_calendar_sync).

[To the top of the page ^](#events)


---

## How do I book rooms for an event? [:octicons-tag-16:{ title="from Release 21.0 (OO-9526)" }](https://track.frentix.com/issue/OO-9526){:target="_blank"} {: #room_booking}

If the module "Rooms" is activated, you can assign one or more rooms to an event. The "Rooms" field is available in the dialog for creating or editing an event, which you open here:<br>
`Course Planner > Implementations > "your implementation" > Tab Events`

The room selection takes the time period of the event into account and shows which rooms are "Available" and which are "Occupied". For each room you see the building and the number of seats; if the capacity is not sufficient for the number of participants, OpenOlat points this out. With the "Browse" button next to the field you open a selection with table and calendar view, where you can filter by availability and see the earlier or later free time slot for occupied rooms. In the calendar view of this selection, a click on an entry opens the "Booking" window with room, event, date and time of the existing booking. [:octicons-tag-16:{ title="from Release 21.0.3 (OO-9715)" }](https://track.frentix.com/issue/OO-9715){:target="_blank"}

In the detail view of an event, the booked room appears under the label "Room" as a room card with reference, building and location; if several rooms are booked, the label is "Rooms".

If a room is double-booked during the period of the event, the warning "The room "..." is double-booked during this period!" appears below the room card, and the card gets a yellow border. [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"} You see the warnings about missing seats and inactive rooms in the [room scheduling](Course_Planner_Rooms.md#warnings).

![Two booked rooms as room cards with building and address, one with the double booking warning](assets/course_planner_events_room_booking_v2_en.png){ class="shadow lightbox" title="Detail view of an event · 2026.10.09" }

!!! note "System administrator role required"
    System administrators manage rooms and buildings in the system administration under `Administration > Modules > Rooms`. If you need new rooms or want to have the details of a room adjusted, contact your system administrators.

[To the top of the page ^](#events)


---


## Copying events [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"} {: #copy_events}

If an event of the implementation recurs, copy it instead of entering it again. You copy in the "Events" tab, as in the course:<br>
`Course Planner > Implementations > "your implementation" > Tab Events`

Copy a single event with "Copy" in the 3-dot menu of its row, several events with ticks and the "Copy" button above the list. What the copy takes over and how the two ways differ is described under [Copying one or several events](../learningresources/Events_and_absences.md#copy_events).

If the "Rooms" module is activated, the copy takes over those rooms of the source event that you can book yourself. These are the same rooms that the room selection in the "Rooms" field offers you: active rooms in buildings that are open to everyone, and in buildings with an [organisational restriction](../../manual_admin/administration/Modules_Rooms.md#building_org_restriction) that are available to an organisation you belong to. This way, a copy only books rooms that can still be booked and that you have access to. If system administrators copy, the copy takes over the active rooms of all buildings, including the buildings with an organisational restriction. [:octicons-tag-16:{ title="from Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"}

If a room is missing in the copy, there is one of these reasons:

- The room is inactive and can no longer be booked.
- The organisational restriction of its building contains no organisation you belong to.

OpenOlat silently leaves out such a room. When you copy a single event, you see the rooms taken over in the "Rooms" field of the dialog "Edit event"; they are preselected there and are booked with "Save". When you copy several events, OpenOlat books the rooms immediately, and you check them in the detail view of each copy. For a missing room, assign another one in the "Rooms" field, for a copy that has already been created with "Edit"; the room selection only offers you rooms that you can book.

![The dialog Edit event of a copy in the Course Planner with the room taken over from the source event in the Rooms field](assets/course_planner_events_copy_event_rooms_v1_en.png){ class="shadow lightbox" title="Dialog Edit event of a copy · 2026.10.21" }

!!! warning "Room booked twice until you reschedule the copy"

    The copy is on the same date and at the same time as the source event. Until you reschedule it, it occupies the rooms taken over a second time. In the room selection, the room is therefore listed under "Occupied", and the detail view of the copy shows the double booking warning. When you copy a single event, change the date and time before you save. Reschedule copies from a multiple selection afterwards, one by one, with "Edit".

After copying several events, each copy initially applies to no one: in its detail view, the table at the very bottom shows the value "Excluded" in the column "Status". With "Include participants again" in the 3-dot menu of the row you add the participants, see [Who an event is for](#event_elements).

[To the top of the page ^](#events)


---

## Download events as an Excel list {: #download_events}

Use the download button at the top right above the list to download the events the list currently shows as an Excel file.

![The download button at the top right above the event list highlighted](assets/course_planner_events_download_v2_en.png){ class="shadow lightbox" title="Events area in the Course Planner · 2026.10.07" }

[To the top of the page ^](#events)


---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Members management >](../../manual_user/learningresources/Members_management.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.md)<br>
[Course Settings - Tab Execution >](../../manual_user/learningresources/Course_Settings_Execution.md)<br>
[Course Planner: Room management >](../../manual_user/area_modules/Course_Planner_Rooms.md)<br>
[Events and absences >](../../manual_user/learningresources/Events_and_absences.md)<br>
[Module Rooms >](../../manual_admin/administration/Modules_Rooms.md)

**Further reading**<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Course Planner: Products >](../../manual_user/area_modules/Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../../manual_user/area_modules/Course_Planner_Implementations.md)<br>
[Course Planner: Certification programs >](../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)

[To the top of the page ^](#events)
