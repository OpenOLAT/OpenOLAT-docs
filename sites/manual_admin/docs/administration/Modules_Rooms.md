# Module Rooms {: #module_rooms}

## Profile

Name | Rooms
---------|----------
Available since | Release 21.0 (OO-9460)
Default setting | disabled
Controls | Buildings, rooms and room bookings for events in the Course Planner: [Course Planner: Rooms](../../manual_user/area_modules/Course_Planner_Rooms.md)
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Rooms" module for? {: #purpose}

With the module "Rooms" you manage physical rooms in buildings centrally in OpenOlat and book them for events in the Course Planner. Location, capacity and occupancy of a room are maintained in one place and are available for event planning.

## Activate the module {: #activation}

System administrators switch on the module in the system administration:<br>
`Administration > Modules > Rooms > Settings`

Use the switch Module "Rooms" to switch on the module. Then the tabs "Room Scheduling", "Rooms" and "Buildings" appear, as well as the read-only "Rooms" area in the group "Oversight" in the Course Planner.

!!! info "Events without rooms"
    If the module is switched off, these views are hidden and no rooms can be booked for events.

### Module dependencies [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"} {: #module_dependencies}

The section "Module dependencies" shows the state of the two modules that room bookings need: "Course Planner" and "Events and absences". Rooms are booked for events in the Course Planner, and these events are provided by the module "Events and absences". The room selection only appears for events that belong to an implementation or an element in the Course Planner. For each module it says "Enabled" or "Disabled". For the Course Planner it also says which roles reach the site "Course Planner" in the main navigation, for example "Course planners, product and element owners, certification program owners". You set these roles under: [Customizing: Sites >](Customizing_Sites.md#sites)

If one of the two modules is disabled, no room bookings arise there. Buildings and rooms can still be maintained, but the room scheduling then lists no bookings from that module.


## Buildings [:octicons-tag-16:{ title="from Release 21.0 (OO-9522)" }](https://track.frentix.com/issue/OO-9522){:target="_blank"} {: #buildings}

You manage the buildings in the system administration under:<br>
`Administration > Modules > Rooms > Buildings`

Every room belongs to a building. In the tab "Buildings" you create the buildings of your organisation and maintain their master data.

A building has the status "Active", "Inactive" or "Deleted". If a building is deactivated, all of its rooms become inactive as well. Deleting is only possible for an inactive building and also removes its rooms. As long as rooms of the building still have active bookings, the building cannot be deleted. The pre-defined filters "All", "Relevant" (active buildings only) and "Deleted" control which buildings the list shows.

The button "Create" opens the dialog "Create building" with the following details:

#### Reference (mandatory field) {: #building_identifier }

An abbreviation or a house number for the building. The reference is displayed wherever the building is referred to.

#### Description {: #building_description }

An optional name such as "Main building". If a description is set, it appears in addition to the reference.

#### Color {: #building_color }

A color for quick recognition of the building in lists and in the calendar. Which colors are available is shown in [Accessibility: Colors](../../manual_user/basic_concepts/Accessibility_Colors.md#color_chooser).

#### Organisational restriction {: #building_org_restriction }

By default, a building is available to the entire organisation. If the toggle is activated, you select under "Administrative access" the organisations for which the building is available.

#### Location {: #building_location }

Under "Address" you enter the postal address. "Find on map" sets the position on the map. Via the map you open the location directly in Apple Maps or Google Maps.

#### Info-URL and Additional information {: #building_info }

Optional additional details, such as a link with further information on the building or a note like "Collect the key at reception".


## Rooms [:octicons-tag-16:{ title="from Release 21.0 (OO-9524)" }](https://track.frentix.com/issue/OO-9524){:target="_blank"} {: #rooms}

You manage the rooms in the system administration under:<br>
`Administration > Modules > Rooms > Rooms`

In the tab "Rooms" you create the individual rooms and assign them to a building.

In the room list you see for each room, among other things, the "Next event" and the "Occupancy rate" (utilisation of the current month). An icon opens the "Calendar" of the room with its occupancy, and "Details" opens the preview of the room with location and map. In addition to the table view, a calendar view is available.

A click on a calendar entry opens the "Booking" window with the details of the room booking. It is available in every calendar view of the room scheduling and the room list, here as in the Course Planner, including the calendar of a single room row. [:octicons-tag-16:{ title="from Release 21.0.3 (OO-9715)" }](https://track.frentix.com/issue/OO-9715){:target="_blank"} What the window contains is described in the section [View a booking in the calendar >](../../manual_user/area_modules/Course_Planner_Rooms.md#booking_callout).

As with the building, a room has the status "Active", "Inactive" or "Deleted". An inactive room can no longer be booked; bookings that have already been made remain valid. A room cannot be deleted as long as it still has active bookings.

The button "Create" opens the dialog "Create room". It offers, among others, the following fields:

#### Reference (mandatory field) {: #room_identifier }

The detail by which you recognise the room, for example the room number.

#### Description {: #room_description }

An optional name of the room, such as "Auditorium".

#### Seats (mandatory field) {: #room_seats }

The number of seats. The value must be greater than 0 and is used to detect insufficient capacity when booking.

#### Building (mandatory field) {: #room_building }

The building the room belongs to. The active buildings are available for selection.

#### Additional information {: #room_notes }

General additional details about the room.

#### Administrative information {: #room_admin_info }

Details that are visible only to persons with an administrative role, for example notes on the equipment.


## Room Scheduling [:octicons-tag-16:{ title="from Release 21.0 (OO-9525)" }](https://track.frentix.com/issue/OO-9525){:target="_blank"} {: #room_scheduling}

You find the room scheduling in the system administration under:<br>
`Administration > Modules > Rooms > Room Scheduling`

The tab "Room Scheduling" bundles all room bookings as an overview. Filters and a calendar view are available.

Course planners and administrators reach the same view in the Course Planner via the button "Rooms" in the group "Oversight":<br>
`Course Planner > Rooms`<br>
It differs only in the note "Here you can view all room bookings.", which appears above the table in the system administration only. The warnings, the filters, the expandable detail view of a booking and the "Booking" window in the calendar view are described there: [Room Scheduling in the Course Planner: details >](../../manual_user/area_modules/Course_Planner_Rooms.md#room_scheduling)


---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: Rooms >](../../manual_user/area_modules/Course_Planner_Rooms.md)<br>
[Accessibility: Colors >](../../manual_user/basic_concepts/Accessibility_Colors.md)<br>
[Customizing: Sites >](Customizing_Sites.md)

**Further reading**<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Course Planner: Events >](../../manual_user/area_modules/Course_Planner_Events.md)<br>
[Sites and modules >](../../manual_user/area_modules/index.md)

[To the top of the page ^](#module_rooms)
