# Coaching - Overview {: #coaching}

## Profile

Name | Coaching Tool
---------|----------
Available since | Release 10.0 (2014)

## What is the Coaching Tool for? {: #purpose}

The Coaching Tool is used for the cross-course organisation and administration of courses, participants and groups, for the correction of assessable course elements, for the management of events and absences and for the correction workflow of OpenOlat tests.

With the Coaching Tool, course owners, course coaches, group coaches, education managers and other authorised persons have the possibility to see and manage all course or group participants assigned to them at a glance. They can then quickly go from these overviews to the assessment tool for individual participants in different ways.

![Coaching entry page, expanded: People and courses leads to the people you coach, Oversight to the tools, each entry with a sentence on its content; below them the widgets Courses and Events](../assets/coaching_tools_v4_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

---


## Navigation of the entry page [:octicons-tag-16:{ title="from Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039) {: #tools}

The Coaching entry page shows you at a glance where to go for your coaching work. The navigation arranges the entries in the three groups "People and courses", "Oversight" and "Administration". In the expanded view, a short sentence below each entry says what lies behind it. Up to Release 21.1, the same destinations were buttons in sections: what was in the section "Coaching" is now under "People and courses", what was under "Assignments" is now under "Oversight". "Administration" has kept its name. The entry "Pending memberships" was called "Pending confirmations".

You only see the entries that match your roles and the modules switched on. A group without a matching entry is left out entirely. This is why the entry page looks different for colleagues with other roles. The group "Administration", for example, only appears with the corresponding role, such as administrator. The tables below name all entries.

**People and courses: the people, courses, educational products and groups you coach**

| Entry | Purpose |
|---|---|
| [People](../Coaching_People.md) | Participants you coach, with their courses and their detail view |
| [Courses](../Coaching_Courses.md) | Courses you coach |
| [Educational products](../Coaching_Educational_Products.md) | Educational products you coach, with their implementations |
| [Groups](../Coaching_Groups.md) | Groups linked in courses you coach |

**Oversight: the tools for your daily coaching work**

| Entry | Purpose |
|---|---|
| [Events / Absences](../Coaching_Events_Absences.md) | Events, attendance and absence notices across all courses you are responsible for |
| [Assessment orders](../Coaching_Assessment_Orders.md) | Assessments assigned to you |
| [Pending memberships](../Coaching_People.md#linemanager_educationmanager_confirm_membership) | Membership requests awaiting your confirmation |
| [Reports](../Coaching_Reports/index.md) | Create and download reports |

**Administration: the management of graders and their orders**

| Entry | Purpose |
|---|---|
| [Order management](../Coaching_Order_Management.md) | Graders, their grading orders and the open coach assignments |

Next to the title "Coaching", above the navigation, there is the search field "Who do you want to coach?". Use it to find a person you coach directly: OpenOlat opens the "People" list right away with the matches, see [User search](#user_search).

### Expand or collapse the view {: #tools_display}

The sentences below the entries help while you get to know the entry page. Once you know the entries, collapse the navigation to a compact list with icon and title; the group headings remain. The widgets then move further up.<br>
The "Collapse" button at the bottom edge of the navigation switches to the compact view, the "Expand" button brings the sentences back. OpenOlat remembers your choice for this entry page, also for your next login. The Course Planner entry page remembers its view separately.

![Marked navigation in the collapsed view: the entries form a short list under the groups People and courses and Oversight, the Expand button shows the descriptions again](../assets/coaching_tools_collapsed_v1_en.png){ class="shadow lightbox" title="Coaching entry page, collapsed view · 2026.12.09" }

On a narrow screen, for example on a mobile phone, the "Menu" button takes the place of the navigation. It opens the entries as a list, without group headings and without sentences. The "Collapse" button is not available there.

[To the top of the page ^](#coaching)

---

## When is the Coaching Tool available? [:octicons-tag-16:{ title="from Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661) {: #availability}

You are looking for the "Coaching" entry in the main menu and cannot find it? OpenOlat shows it to everyone who coaches, corrects or manages other people. The Coaching Tool itself is an integral part of OpenOlat.

The "Coaching" entry appears as soon as at least one of these points applies to you:

* **Coaching in a course**: You are a coach in a course with the status "Access for coach", "Published" or "Finished".
* **Ownership of a learning resource**: You are the owner of a course or of another learning resource. The status does not matter; only learning resources in the trash are excluded.
* **Organisation role**: You are a line manager or an education manager, and the Organisations module is switched on.
* **Events**: You are entered as a teacher for an event or are a master coach in an implementation of the Course Planner, and the Events and absences module is switched on.
* **User relation**: A user relation assigns another person to you, for example as a mentor.
* **Correction workflow**: You are entered as a corrector for a test, and the correction workflow is switched on system-wide.
* **Administrative role**: You are an administrator, principal, learning resource manager or absence manager.

Guests never see the entry. Anyone who is only a participant in courses does not see it either.

Which entries the entry page then shows you is described in the section [Navigation of the entry page](#tools).


[To the top of the page ^](#coaching)

---


## Who typically uses the Coaching Tool? {: #users}

The Coaching Tool is used by

* Coaches who supervise participants in multiple courses
* Education managers
* Line managers
* Individuals with defined person-to-person relations, e.g. mentor - mentee

Additionally, administrative roles have access.

[To the top of the page ^](#coaching)

---


## The scopes {: #focus_elements}

The Coaching Tool often displays a list of the people you are coaching.
If, for example, you are only a direct coach in one course but also an education manager, you can access all other participants based on this role.

You can select one of your roles using the scopes above the list. This will give you a preselection. The list will then only contain people you are responsible for in this role.

![Marked scope buttons above the people list: As coach is selected, next to it Line manager; which scope buttons appear depends on your roles](../assets/coaching_focus_elements_v2_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.11.02" }


[To the top of the page ^](#coaching)

---

## User search {: #user_search}

If you are looking for a specific person you coach, enter their name in the search field next to the title of the entry page. OpenOlat opens the "People" list directly with the matches. Administrators, learning resource managers and principals can also search by username and further account details via the "Search form" link. The section [Search for people](../Coaching_People.md#user_search) describes how the search works.

[To the top of the page ^](#coaching)

---

## Widgets {: #widgets}

The widgets follow below the navigation. They show events and courses at a glance without you having to open a tool. If you have collapsed the navigation, they appear further up.

---

### The Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865) {: #widget_events}

The "Events" widget appears as a tile on the Coaching entry page and shows the upcoming events from today until the end of the current week at a glance.

Displayed are only events in which you are entered as a lecturer yourself, and only from courses with their own event configuration. Events from educational products do not appear here.

!!! info "Important"

    The widget with the same name "Events" in the Course Planner shows different events: there you see events from educational products for which you are administrator, absence manager, owner or coach. See [Course Planner: Dashboard](../Course_Planner_Dashboard.md#widget_events).

The widget only appears if the module Events and absences is switched on system-wide.

#### Header and day display

The widget header shows the period of the displayed week with month, year and calendar week, for example "WK 50". Next to it, the "Today" button with today's day figure takes you back to the current day. Today's date is highlighted. The weekend is visually toned down.

#### Week navigation

Use the `<` and `>` buttons to navigate through the events week by week. A week always runs from Monday to Sunday. Initially, the current week from today onwards is displayed.<br>
A dot below the day figure marks the days on which events take place. The day column stays in place while you scroll, even if the week holds many events. [:octicons-tag-16:{ title="from Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515)

### Event list {: #widget_events_list}

Each event shows the following information:

- Weekday and date
- Status indicator
- Reference and title
- Location (with location icon)
- Start as time of day

!!! note "Note"
    In the narrow (mobile) view, the location column is omitted.

![Marked widget Events below the navigation of the entry page: week bar with calendar week and today highlighted, two events with start time and location and the Show all button](../assets/coaching_widget_events_v3_en.png){ class="shadow lightbox" title="Widgets on the Coaching entry page · 2026.12.09" }

#### Empty state

If there are no events in the displayed week, the message "No events until the end of the week" appears. Use the "Previous event" and "Next event" buttons to jump to the nearest event in the past or future.

!!! info "Important"
    The widget is absent entirely if you are not entered as a lecturer on any event. As a lecturer, you only see it if you are also a coach of a course, an owner of a learning resource or a master coach. If the displayed week holds no event, the empty state appears instead.

#### Full view

Use the "Show all" button [:octicons-tag-16:{ title="from Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244) to go to the "Events / Absences" tool.

!!! note "Note"
    The widget is a quick overview of the current week. The full "Events / Absences" tool additionally offers the tabs Cockpit, Absences, Notices, Appeals and User search.

[To the top of the page ^](#coaching)

---

### The Course widget [:octicons-tag-16:{ title="from Release 20.2 (OO-8863)" }](https://track.frentix.com/issue/OO-8863) {: #widget_courses}

The "Courses - As coach" widget shows the courses you coach.

![Marked widget Courses with the key figures Relevant, Favorites, Published and Access for coach, below them the coached courses and the Show all button](../assets/coaching_widget_courses_v3_en.png){ class="shadow lightbox" title="Widgets on the Coaching entry page · 2026.12.09" }

Use the defined filter "Relevant" (selected by default) or one of the other filter variants to get a corresponding preselection [:octicons-tag-16:{ title="from Release 20.3 (OO-9195)" }](https://track.frentix.com/issue/OO-9195):

* **Favourites** (selected by default)
* **All** (not selected by default)
* **Relevant** (selected by default, main key figure)
* **Published** (selected by default)
* **Access for coach** (selected by default)
* **Finished** (not selected by default)

Use the "Show all" button to go to the full course list in the "Courses" tool.

[To the top of the page ^](#coaching)

---

### Edit overview [:octicons-tag-16:{ title="from Release 20.3 (OO-9273)" }](https://track.frentix.com/issue/OO-9273) {: #overview_customize}

Below the widgets, the button "Edit overview" takes you to the edit mode. Use it to rearrange the tiles, to hide them and to bring them back. The operation is the same on all overview pages and is described there once: [Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md#customize)

[To the top of the page ^](#coaching)

---

## Further information {: #further_information}

**Further reading**<br>
[Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.md)<br>
[Module Events / Absences >](../../../manual_admin/administration/Modules_Events_and_Absences.md)

[To the top of the page ^](#coaching)
