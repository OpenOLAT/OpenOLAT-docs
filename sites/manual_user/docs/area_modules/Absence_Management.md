# Absence management {: #absence_management}

## Profile

Name | Absence management
---------|----------
Available since | Release 14.1 (OO-4214)

## What does absence management enable?  {: #purpose}

Absence management is where authorized persons with the role of absence manager process absences across courses. You open it in the main navigation under:<br>
`Absence management`

Users with this role process dispensations and appeals, for example. This administrative task goes beyond the simple recording that takes place in a specific course, and is therefore assigned to a separate role.

Absences can also be queried or recorded in other places.<br>
Links to explanations of the remaining points can be found under [further information](#further_information) and in the [learning resources](../learningresources/Events_and_absences.md).

[To the top of the page ^](#absence_management)

---


## Where can I find the absence management?  {: #access}

Authorized users can find the cross-course absence management in the **main navigation**:

![Entry Absence management highlighted in the main navigation, below it the segments from Cockpit to Report](assets/absence_mgmt_menu_v1_de.png){ class="shadow lightbox" title="Main navigation with the absence management opened" }

!!! note "Note"

    The menu item may also be located elsewhere in the main navigation. If there are many items displayed in the main navigation, "Absence management" may be located under "More" on the far right.


[To the top of the page ^](#absence_management)

---

## Who can use the absence management? {: #users}

Course owners decide whether absence management is **used** in a particular course.

The **recording** of individual absences is then usually the responsibility of the coaches. That is why they will find the tools for recording absences in the courses or in the Coaching area.<br>
Participants record their own absences/notices of absence/appeals in the [personal menu >](../personal_menu/Absences.md).

The absence management displayed in the main navigation and described below is available to **absence managers**, principals and administrators. In cross-course absence management, all absences can be accessed in the overview, and authorized persons can **manage** all absences comprehensively.


[To the top of the page ^](#absence_management)

---

## Activation of the "Events and absences" module {: #activation}

As with all modules, system administrators switch this module on. For absence management to be available in the main navigation, the "Events and absences" module must be switched on in the system administration:<br>
`Administration > Modules > Events and absences`<br>
Find out more under [Module Events and absences](../../manual_admin/administration/Modules_Events_and_Absences.md).

In a specific course, OpenOlat switches on the Event & absence management itself as soon as an event is created for the course with "Add event", for example in the Course Planner. Course owners can switch it on and off manually and configure it for the course in the course administration:<br>
`Course > Administration > Settings > Tab "Execution" > Section "Configuration of Event & Absence management in course"`<br>
Find out more, also about the cases in which OpenOlat does not switch the function on itself, under [Course Settings - Tab Execution](../learningresources/Course_Settings_Execution.md#lecture_enabled). [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9711)" }](https://track.frentix.com/issue/OO-9711){:target="_blank"}

[To the top of the page ^](#absence_management)

---

## What are the main functions/components of absence management? {: #features}

After you open the absence management, several buttons appear side by side at the top: the segments. The active segment is highlighted, a click on another one switches the view below:

- [Cockpit](#tab_cockpit)
- [Events](#tab_events)
- [Absences](#tab_absences)
- [Notices](#tab_notices)
- [Appeals](#appeals)
- [User search](#user_search)
- [Report](#report)

You only see two of the segments if system administrators have switched on the corresponding option in the system administration: "Notices" with "Enable absences/notices of absence/dispensations" and "Appeals" with ["Appeal absence enabled"](../../manual_admin/administration/Modules_Events_and_Absences.md#appeal_enabled). Both options are located under:<br>
`Administration > Modules > Events and absences > Segment "Configuration"`

[To the top of the page ^](#absence_management)

---



## Cockpit {: #tab_cockpit}

The cockpit shows the absences and the notices of a day in two sections, one below the other. By default you see the current day, you select another one at the top right.

In both sections, under "Display" you choose whether the list shows all entries ("All") or only the unauthorized ones ("Unauthorized"). This switch is available if the option [Authorized absences](../../manual_admin/administration/Modules_Events_and_Absences.md#authorized_absences) is switched on in the system administration: `Administration > Modules > Events and absences > Segment "Configuration"`. You then find the same switch in the segments "Absences" and "Notices".

![Daily overview with two absences and an empty Notices section, each with the Display switch, date selection in the top right corner](assets/absence_mgmt_cockpit1_v1_de.png){ class="shadow lightbox" title="Segment Cockpit of the absence management" }

[To the top of the page ^](#absence_management)

---


## Events {: #tab_events}

The segment "Events" lists the events across courses. Use the period buttons, the quick filters and the filters to narrow down the list. You only see the "Product" filter if you manage at least one product.

At the top right, absence managers and administrators see the "Add event" button. It is greyed out here because neither an implementation nor a product is selected. You create events in the Course Planner, more on this under [Course Planner: Events](Course_Planner_Events.md#create_events).

![Event list with period buttons, quick filters and the filters Product, Execution, Teachers and Absences above the table](assets/absence_management_events_v2_en.png){ class="shadow lightbox" title="Segment Events of the absence management · 2026.10.07" }

[To the top of the page ^](#absence_management)

---


## Absences {: #tab_absences}

The segment "Absences" lists the recorded absences. You can use the search field to search for users, teachers, course titles and events. You narrow down the period with the date range. Under "Display" you choose whether the list shows all absences ("All") or only the unauthorized ones ("Unauthorized").

![Search field and date range above the list of absences with the columns course, event, absent and authorized](assets/absence_mgmt_absences1_v1_de.png){ class="shadow lightbox" title="Segment Absences of the absence management" }

[To the top of the page ^](#absence_management)

---


## Notices {: #tab_notices}

The segment "Notices" lists the notices of absence and dispensations. You record a notice for a person with one of these buttons:

- "Record new absence": The person is absent without having given notice.
- "Record new notice of absence": The person has given notice in advance.
- "Record new dispensation": The person is [exempt](../basic_concepts/Events_and_Absences.md#dispensations) from attending.

![Notices of absence and dispensations with filters by type of notice, reason and date as well as three buttons for new notices](assets/absence_mgmt_notices1_v1_de.png){ class="shadow lightbox" title="Segment Notices of the absence management" }

You can use the search field to search for users, teachers, course titles and events. The filters "Type of notice", "Reason" and "Date" narrow down the list further. If authorized absences are switched on, you use the checkboxes "Authorized" and "Not authorized" to set which notices the search finds. Under "Display" you choose between "All" and "Unauthorized".

[To the top of the page ^](#absence_management)

---


## Appeals {: #appeals}

The segment "Appeals" lists the objections of participants to recorded absences. You can use the search field to search for users, teachers and events. The "Status" filter shows the appeals by their state: pending, rejected or approved. Use "Date" to narrow down the period.

To decide on an appeal, click the pencil icon at the end of the row, select the status and enter the reason.

![List of appeals with the status filter pending, rejected and approved and one approved appeal](assets/absence_mgmt_appeals1_v1_de.png){ class="shadow lightbox" title="Segment Appeals of the absence management" }

Participants submit an appeal within the [appeal period](../../manual_admin/administration/Modules_Events_and_Absences.md#appeal_period). System administrators set it system-wide in the system administration: `Administration > Modules > Events and absences > Segment "Configuration"`.

[To the top of the page ^](#absence_management)

---


## User search {: #user_search}

The user search finds participants. Use the links next to the title to switch to the search by teachers, by courses or by products.

![Search by participants with the links Search by teachers, Search by courses and Search by products, below it the list of results](assets/absence_management_user_search_v2_en.png){ class="shadow lightbox" title="Segment User search of the absence management · 2026.10.07" }


[To the top of the page ^](#absence_management)

---


## Report {: #report}

The report summarizes the attendances per person: as an "Aggregated list" across all courses or as a "Detailed list" per course. The segment first opens a search form; the lists appear after the search. Use "Export" to download the result. The report only takes into account courses with the status "Published" or "Finished".

![Per person across all courses the units, attended, not excused, authorized, dispensed and % attended, plus Export](assets/absence_management_report_aggregated_v2_en.png){ class="shadow lightbox" title="Aggregated list in the segment Report · 2026.10.07" }

![The same figures per person and course, supplemented by the columns Course and Course Ref.](assets/absence_management_report_detailed_v2_en.png){ class="shadow lightbox" title="Detailed list in the segment Report · 2026.10.07" }


[To the top of the page ^](#absence_management)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Events and absences >](../learningresources/Events_and_absences.md)<br>
[User tools: Absences >](../personal_menu/Absences.md)<br>
[Module Events and absences >](../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Course Settings - Tab Execution >](../learningresources/Course_Settings_Execution.md)<br>
[Course Planner: Events >](../area_modules/Course_Planner_Events.md)

**Further reading**<br>
[Basic concept events and absences >](../basic_concepts/Events_and_Absences.md)<br>
[Toolbar: Events >](../learningresources/Toolbar_Events.md)<br>
[Coaching - Overview >](../area_modules/Coaching/index.md)


[To the top of the page ^](#absence_management)
