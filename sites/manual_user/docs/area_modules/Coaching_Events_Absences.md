# Coaching - Events and absences {: #events}

![The button Events / Absences in the group Oversight on the Coaching entry page leads to the cross-course event and absence management](assets/coaching_events_absences1_v3_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

!!! info "Prerequisites"

    You see the "Events / Absences" button if system administrators have activated the [Module Events and absences](../../manual_admin/administration/Modules_Events_and_Absences.md) and you have one of these roles:

    * You are entered as a teacher for at least one event.
    * You are a master coach in an implementation, and the Course Planner module is switched on.

    A role as owner or coach of a course is not enough. The section [Who sees which button?](Coaching/Who_Sees_What.md#visibility) compares all buttons. [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"}

The button "Events / Absences" in the group "Oversight" of the entry page opens the complete management. You already see the upcoming events of the current week on the entry page in the "Events" widget if you are also an owner, coach or master coach.

In the management, several buttons appear side by side: the segments "Cockpit", "Events", "Absences", "Notices", "Appeals" and "User search". The active segment is highlighted, a click on another one switches the view below. "Notices" and "Appeals" only appear if they are switched on. The conditions are described in the sections [Notices](#tab_notices) and [Appeals](#tab_appeals).

Here you see the events and absences across all courses you are responsible for. If you are looking for the events of a single person, for example as a line manager, you find them in the detail view of the person in the tab [Events & Absences](Coaching_People/Person_Detail_View.md#tab_lectures). Separate prerequisites apply there.


## As teacher - As master coach [:octicons-tag-16:{ title="from Release 14.1 (OO-4216)" }](https://track.frentix.com/issue/OO-4216) {: #tabs_coach-master_coach}

![Marked buttons As teacher and As master coach above the segments switch the role for which you see events and absences](assets/coaching_events_absences_events_coach-master_v3_en.png){ class="shadow lightbox" title="Events tool of Coaching · 2026.12.09" }

If you are a teacher of events and at the same time master coach of an implementation, you use the scope buttons above the segments to choose for which role you see the events and absences:

* **As teacher** shows the events where you are entered as teacher.
* **As master coach** shows the events and absences of your classes, that is, of the implementations where you are master coach.

If you have only one of the two roles, the scope selection is missing and you see the events of this role directly. Who is master coach is set in the [Course Planner](../../manual_user/area_modules/Course_Planner/index.md) for each implementation separately. This requires the Course Planner module to be switched on.

[To the top of the page ^](#events)

---


## Cockpit [:octicons-tag-16:{ title="from Release 14.1 (OO-4215)" }](https://track.frentix.com/issue/OO-4215) {: #tab_cockpit}

In the segment "Cockpit" you see the "Daily overview" with the sections "Events", "Absences" and "Notices" for today. What they contain depends on whether you have chosen the scope "As teacher" or "As master coach" above. In the scope "As master coach", the section "Events" is missing. Use the arrows and the date field on the right to switch to another day.

If events of past days are not closed yet, a notice above the list names these days. A click on a day shows its daily overview.

The list of events counts the participants for each event. The symbols above the columns mean:

* Hash: all participants
* Tick: participants present
* Cross: participants absent
* Triangle: unauthorized dispensations and notices of absence
* Exclamation mark: unauthorized absences

![Marked date selection switches the day, the event row shows its counters, button Close events for 12/9/2026 closes the day; below it the absences and notices](assets/coaching_events_absences_tab_events_cockpit_v3_en.png){ class="shadow lightbox" title="Segment Cockpit in the Events tool of Coaching · 2026.12.09" }

A click on the book icon in the row of an event lets you record the absences.

In the 3-dot menu at the end of the row, you export the event as an Excel file with "Export" and download the "Absence list" and the "Attendance list" as PDF.

A click on the course title opens the events of this course.

After a confirmation, the button "Close events for ..." below the list closes all events of this day. It appears in the scope "As teacher" if system administrators allow the [Daily recording of absences](../../manual_admin/administration/Modules_Events_and_Absences.md#daily_absence_recording) for all events of the current day. The setting is in the system administration under: `Administration > Modules > Events and absences > Segment "Configuration"`

[To the top of the page ^](#events)

---


## Events {: #tab_events}

In the segment "Events" you see all events you are responsible for. Use the buttons for the period, the filter tabs and the filters to narrow down the list.

If absences still need to be recorded for events, a notice above the buttons shows their number. The link "Show event(s) with open absences" shows only these events.

![Marked period buttons, filter tabs All, Relevant, Pending, Closed and filters Status, Teachers, Absences and More... narrow down the event list](assets/coaching_events_absences_tab_events_events_v3_en.png){ class="shadow lightbox" title="Segment Events in the Events tool of Coaching · 2026.12.09" }

With the gear icon at the top right above the list, you choose which columns the list shows. In the row of an event you find:

* **Book icon**: opens the recording of the absences, provided that absence recording is switched on for the events of this course.
* **Asterisk symbol**: The column shows whether attendance is compulsory for the event.
* **3-dot menu**: Among other things, you download the event as an Excel file with "Export" as well as the "Absence list" and the "Attendance list" as PDF here.

A click on the + at the beginning of the row expands the detail view of the event.

[To the top of the page ^](#events)

---


## Absences {: #tab_absences}

You record absences in the segment "Cockpit" or "Events" by clicking on the book icon in the row of an event.

In the segment "Absences" you then see the recorded absences. Use the fields above the list to narrow them down:

* **Search**: for users, teachers, course titles and events.
* **Date**: the period the absences fall in.
* **Display**: "All" or only "Unauthorized".

![Marked search form with Search, Date and Display All or Unauthorized narrows down the list of recorded absences](assets/coaching_events_absences_tab_absences1_v3_en.png){ class="shadow lightbox" title="Segment Absences in the Events tool of Coaching · 2026.12.09" }

To excuse an absence, tick the absence in the first column. The "Authorize absence" button then appears above the list.

![As soon as the marked row is ticked, the button Authorize absence with 1 selected entry appears above the list](assets/coaching_events_absences_authorize_v3_en.png){ class="shadow lightbox" title="Segment Absences in the Events tool of Coaching · 2026.12.09" }

[To the top of the page ^](#events)

---


## Notices {: #tab_notices}

In the segment "Notices", all notices on absences and dispensations are listed under "Notices of absence / dispensations". The segment only exists if system administrators have switched on the option "Enable absences/notices of absence/dispensations" in the system administration: `Administration > Modules > Events and absences > Segment "Configuration"`

![Marked filters Search, Type of notice, Reason and Date narrow down the notices; the buttons Record new absence, Record new dispensation and Record new notice of absence add a new notice](assets/coaching_events_absences_tab_notices_v3_en.png){ class="shadow lightbox" title="Segment Notices in the Events tool of Coaching · 2026.12.09" }

Use the fields above the list to narrow down the notices:

* **Search**: for users, teachers, course titles and events.
* **Type of notice**: "Without notification", "Notice of absence" or "Dispensation", plus a tick at "Authorized", "Not authorized" or both.
* **Reason**: the reasons of absence predefined by system administrators, for example illness.
* **Date**: the period the notices fall in.
* **Display**: "All" or only "Unauthorized".

You record a new notice with one of these buttons:

* "Record new absence": The person is absent without having given notice.
* "Record new notice of absence": The person has given notice in advance.
* "Record new dispensation": The person is [exempt](../basic_concepts/Events_and_Absences.md#dispensations) from attending.


[To the top of the page ^](#events)

---


## Appeals {: #tab_appeals}

In this segment you see the appeals submitted for your events. The segment appears if system administrators have [enabled appeals](../../manual_admin/administration/Modules_Events_and_Absences.md#appeal_enabled) and your role may see appeals. There is one option per role for this:

* ["Teachers can see appeals"](../../manual_admin/administration/Modules_Events_and_Absences.md#teacher_see_appeal)
* ["Master coaches can see appeals"](../../manual_admin/administration/Modules_Events_and_Absences.md#mastercoach_see_appeal)

As a rule, absence managers process the appeals in the cross-course [Absence management](../area_modules/Absence_Management.md).

Use the fields above the list to narrow down the appeals:

* **Search**: for users, teachers and events.
* **Status**: "Pending", "Rejected" or "Approved", one or several together. "Pending" is preselected.
* **Date**: the period the appeals fall in.

If there are pending appeals, a notice above the list shows their number.

If your role may also authorize appeals, there is a pencil icon at the end of each row. Use it to select the status of the appeal and enter the reason. There is one option per role for this as well: ["Teachers can authorize appeals"](../../manual_admin/administration/Modules_Events_and_Absences.md#teacher_authorize_appeal) and ["Master coaches can authorize appeals"](../../manual_admin/administration/Modules_Events_and_Absences.md#mastercoach_authorize_appeal).

![Marked are the notice, the search form and the list with one pending appeal for the event of 12/2/2026: pending appeals are visible at once and can be edited directly](assets/coaching_events_absences_tab_appeals_v3_en.png){ class="shadow lightbox" title="Segment Appeals in the Events tool of Coaching · 2026.12.10" }

[To the top of the page ^](#events)

---


## User search {: #tab_user_search}

In this segment you find the participants of your events. It starts with "Search by participants": enter a name or click the magnifier to see all participants. A click on a person opens their overview with "Daily overview", "Events and absences", "Notices / Dispensation" and "Appeals".

You can also reach the people via a course or a product. For this, two links stand next to the large title. A click on a link switches the search; the large title then shows which search applies:

* **Search by courses** lists your courses. A click on a course shows its participants.
* **Search by products** lists the elements of your products, for example implementations. A click on an element shows its participants.

With the link "Search by participants" you return to the person search. In the scope "As master coach", "Search by teachers" is also available.

![Marked title Search by participants shows the selected search, the links Search by courses and Search by products switch it; below it a search result](assets/coaching_events_absences_tab_user_search_v3_en.png){ class="shadow lightbox" title="Segment User search in the Events tool of Coaching · 2026.12.09" }

[To the top of the page ^](#events)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](Coaching/Who_Sees_What.md)<br>
[Module Events and absences >](../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Course Settings - Tab Execution >](../learningresources/Course_Settings_Execution.md)<br>
[Coaching - People >](Coaching_People/index.md)<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Absence management >](../area_modules/Absence_Management.md)

**Further reading**<br>
[Events and absences (course administration) >](../learningresources/Events_and_absences.md)<br>
[Coaching - Courses >](../../manual_user/area_modules/Coaching_Courses.md)<br>
[Coaching - Educational products >](../../manual_user/area_modules/Coaching_Educational_Products.md)<br>
[Coaching - Assessment Orders >](../area_modules/Coaching_Assessment_Orders.md)<br>
[Coaching - Reports >](../../manual_user/area_modules/Coaching_Reports/index.md)<br>
[Coaching - Groups >](../../manual_user/area_modules/Coaching_Groups.md)<br>
[Coaching - Order management >](../../manual_user/area_modules/Coaching_Order_Management.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)<br>
[Assessment tool - overview >](../learningresources/Assessment_tool_overview/index.md)

[To the top of the page ^](#events)
