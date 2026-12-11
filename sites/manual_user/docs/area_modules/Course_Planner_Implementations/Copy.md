# Implementations: Copy element [:octicons-tag-16:{ title="from Release 20.0 (OO-8418)" }](https://track.frentix.com/issue/OO-8418){:target="_blank"} {: #copy}

If an implementation is to take place once more, copy it together with courses and events instead of building it up again. You will find the "Copy element" action in the list of implementations at the end of a row under the 3 dots. The "Copy element" action is available to administrators, course planners and product owners. You will find the complete overview in the [rights matrix](../Course_Planner/index.md#rights_matrix) of the Course Planner.

![The Copy element action in the menu of the 3 dots at the end of a row, which starts the copy wizard](../assets/course_planner_implementations_copy1_v2_en.png){ class="shadow lightbox" title="List of implementations · 2026.09.30" }

In the first step of the wizard, you select whether course content, events, to-dos, room bookings and the memberships of coaches, master coaches, course owners and element owners are copied as well. The copy never takes over participants. Under "Title" and "Reference", the wizard suggests the details of the original element with the addition "(Copy)". The copy adopts the [display settings](Settings/Infos.md#tab_settings_infos) from the original element, not from the default values of the administration.

- **Content**: "Copy" reuses an existing template and copies the events; if no template is available, the course is copied. "Reuse" shares the course with other implementations or reuses the template. "Don't copy" adopts no course content.
- **Standalone events**: Events without a course are adopted with "Copy", not with "Don't copy".
- **To-dos** and **Room scheduling** (only if the module "Rooms" is active): see [Adopt to-dos when copying](#copy_todos) and [Adopt room bookings when copying](#copy_rooms).
- **Coaches**: "Standard" copies the memberships and the assignments to events, "Membership only" only the memberships, "Don't copy" none.
- **Master coaches / Course owners / Element owners**: "Including membership" copies the memberships, "Don't copy" none.

![Title and reference of the copy as well as the options for course content, standalone events, to-dos, room scheduling and memberships](../assets/course_planner_implementations_copy2_v4_en.png){ class="shadow lightbox" title="General settings step of the Copy element wizard · 2026.12.11" }

The second step "Overview elements" shows the elements that OpenOlat copies. Here you still adjust mainly the events. A click on the + in front of an element shows its courses and events. Counters such as "#Events" show in front of the slash what the copy takes over, and behind it what the original element contains. What "#To-dos" and "#Rooms" count is described in the sections [Adopt to-dos when copying](#copy_todos) and [Adopt room bookings when copying](#copy_rooms).

![One element expanded: #Events shows 4/4 and #Rooms 3/3, because two of the four events have booked rooms, one of them two; the Events table shows the Rooms column](../assets/course_planner_implementations_copy3_v3_en.png){ class="shadow lightbox" title="Overview elements step of the Copy element wizard · 2026.12.11" }

In the detail areas "Courses", "Events" and "To-dos", the "Activity" column shows with an icon what happens to the individual row: copy, reuse or don't copy.

An implementation contains many dates that follow each other in a specific order. When copying, you shift all these dates together: use the "Shift all dates" button in the "Overview elements" step, at the top right of the list of elements. As the "Reference date (earliest)", the dialog shows the earliest begin date of the elements in the list. Under "Shift by" you choose between "Date" and "Days" and then enter the "New date" or the number of days.

![The Shift all dates dialog shows the earliest date as the reference date, under Shift by you choose Date or Days and enter the new date](../assets/course_planner_implementations_copy5_v3_en.png){ class="shadow lightbox" title="Shift all dates dialog of the Copy element wizard · 2026.10.09" }

If the implementation has offers, the third step "Offers" follows. It lists the offers of the original element, all of them selected; an offer you deselect is not included in the copy. The copied offers keep their settings, including "Cancelable" and the choice under "Participants can cancel". If an offer has a period, the wizard shifts it by the same number of days as "Shift all dates". You adjust the period in the row of the offer.

The copy is created with the status "Preparation", regardless of the status of the original element.

## Adopt to-dos when copying [:octicons-tag-16:{ title="from Release 21.0 (OO-9419)" }](https://track.frentix.com/issue/OO-9419){:target="_blank"} {: #copy_todos}

Whoever copies an implementation takes its to-dos over into the copy and does not have to create them again for the new implementation. In the first step of the wizard, the "To-dos" selection determines how OpenOlat takes them over:

* **Standard:** Copy to-dos with assignments.
* **To-dos only:** Copy to-dos without assignments.
* **Don't copy:** To-dos are not copied.

With "Standard", the copy also takes over the entries under "Assigned" and "Delegated". The persons entered receive a single e-mail per copy, not one per to-do: with several to-dos the e-mail "New to-dos" with one line and one link per to-do, with exactly one to-do the e-mail "New to-do". With more than 20 to-dos, the e-mail shows the first 20 and below them the line "… and N more". OpenOlat sends the e-mails only once the copy is completed; if the copy is aborted, no e-mail is sent. If you do not want to trigger any e-mails when copying, choose "To-dos only" or "Don't copy"; with "To-dos only" the to-dos are created without entries under "Assigned" and "Delegated", and you assign them manually afterwards. A to-do deselected in the "Overview elements" step is not copied and does not appear in any e-mail. [:octicons-tag-16:{ title="from Release 21.1 (OO-9731)" }](https://track.frentix.com/issue/OO-9731){:target="_blank"}

Exceptions, for example for the person who copies and is entered themselves, are described in the section [When OpenOlat sends e-mails about to-dos](../../basic_concepts/To_Dos_Basics.md#notifications).

In the overview of the elements, the "#To-dos" column shows how many to-dos an element contains. In the detail view of an element, the "To-dos" section lists all to-dos with the columns "Activity", "Title", "Priority", "Date input" (absolute or relative), "Due date", "Due" (the remaining time), "Status", "Assigned", "Delegated" and "Tags". Use the checkbox at the start of a row to deselect individual to-dos from copying. If no to-dos exist, the note "No to-dos available." is shown.

![The #To-dos column in the overview of the elements and below it the To-dos area of an expanded element with three selected to-dos that are copied along](../assets/course_planner_implementations_copy_todos_details_v3_en.png){ class="shadow lightbox" title="Overview elements step of the Copy element wizard · 2026.12.11" }

## Adopt room bookings when copying [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9710)" }](https://track.frentix.com/issue/OO-9710){:target="_blank"} {: #copy_rooms}

If the module "Rooms" is activated, the first step of the wizard additionally shows the section "Rooms" ("Room management"). The "Room scheduling" selection there determines whether the room bookings of the events are copied as well:

* **Copy:** The room bookings are copied along with the events. This option is preselected.
* **Don't copy:** The room bookings are not copied.

The selection is only active if events are copied at all, that is if the "Copy" option is selected for "Content" or for "Standalone events". Otherwise it is greyed out and no bookings are created.

!!! note "You cannot see the section «Rooms» («Room management»)?"

    The section only appears once a system administrator has activated the module "Rooms".<br>
    [Manage rooms (Administration manual) >](../../../manual_admin/administration/Modules_Rooms.md#activation)

The copy takes over the room of the original booking. The period of the booking follows the copied event: if you shift the events with "Shift all dates", the bookings move along with them. The copy does not take over bookings of rooms that are set to inactive in the system administration. [:octicons-tag-16:{ title="from Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} The copy also only takes over rooms that you can book yourself. [:octicons-tag-16:{ title="from Release 21.1.5 / 21.2.1 (OO-10205)" }](https://track.frentix.com/issue/OO-10205){:target="_blank"} When copying, OpenOlat does not check whether the room is still free in the new period. Conflicts such as a double booking only appear afterwards as a warning in [Room Scheduling](../Course_Planner_Rooms.md#room_scheduling).

In the "Overview elements" step, the "#Rooms" column additionally appears if the module is active and the "Copy" option is selected under "Room scheduling"; expand an element and the "Events" table there also lists the "Rooms" column with the booked rooms. With "Don't copy", both columns are missing.

The number behind the slash in the "#Rooms" column states all room bookings of the events of an element. Unlike with "#Events", the number in front of it does not state what the copy takes over: it is the same, even if you exclude events from copying under "Content" or "Standalone events", or if a room is inactive. The copy only creates bookings for the copied events in active rooms.

Without the wizard, you copy events in the event list of an implementation with the "Copy" action. If you copy a single event, the dialog "Edit event" opens with the rooms of the source event in the "Rooms" field; with "Save" OpenOlat books them. If you tick several events and copy them together, OpenOlat books the rooms immediately. Either way, the copy only takes over the rooms that you can book yourself. More on this under [Copying events](../Course_Planner_Events.md#copy_events).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Implementations: Settings - Infos >](Settings/Infos.md)<br>
[To-dos: basics >](../../basic_concepts/To_Dos_Basics.md)<br>
[Module Rooms (Administration manual) >](../../../manual_admin/administration/Modules_Rooms.md)<br>
[Course Planner: Rooms >](../Course_Planner_Rooms.md)<br>
[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Events >](../Course_Planner_Events.md)

**Further reading**<br>
[Course Planner: Implementations >](index.md)

[To the top of the page ^](#copy)
