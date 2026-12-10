# Coaching - Overview {: #coaching}

## Profile

Name | Coaching Tool
---------|----------
Available since | Release 10.0 (2014)
Redesign | Release 20.0: new navigation concept (OO-8374)<br>Release 21.0: courses you coach or own only in Coaching instead of "Courses" (OO-9576)<br>Release 21.2: one course list for all roles, navigation in groups, new sort options (OO-9945)

## What is the Coaching Tool for? {: #purpose}

The Coaching Tool is used for the cross-course organisation and administration of courses, participants and groups, for the correction of assessable course elements, for the management of events and absences and for the correction workflow of OpenOlat tests.

With the Coaching Tool, course owners, course coaches, group coaches, education managers and other authorised persons have the possibility to see and manage all course or group participants assigned to them at a glance. They can then quickly go from these overviews to the assessment tool for individual participants in different ways.

![Coaching entry page, expanded: People and courses leads to the people you coach, Oversight to the tools, each button with a sentence on its content; below them the widgets Courses and Events](../assets/coaching_tools_v4_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

---


## Navigation of the entry page [:octicons-tag-16:{ title="from Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039) {: #tools}

The Coaching entry page shows you at a glance where to go for your coaching work. The navigation arranges the buttons in the three groups "People and courses", "Oversight" and "Administration". In the expanded view, a short sentence below each button says what lies behind it. Up to Release 21.1, the same buttons were in sections: what was in the section "Coaching" is now under "People and courses", what was under "Assignments" is now under "Oversight". "Administration" has kept its name. The button "Pending memberships" was called "Pending confirmations".

You only see the buttons that match your roles and the modules switched on. A group without a matching button is left out entirely. This is why the entry page looks different for colleagues with other roles. The group "Administration", for example, only appears with the corresponding role, such as administrator or owner of a test with correction workflow. The tables below name all buttons; which role opens which button is shown in the section [Who sees which button?](#visibility).

![If you only coach courses, the navigation stays short: People and Courses, under Oversight only Assessment orders and Reports, no Administration; below it only the widget Courses](../assets/coaching_tools_coach_v1_en.png){ class="shadow lightbox" title="Coaching entry page of a course coach · 2026.12.10" }

**People and courses: the people, courses, educational products and groups you coach**

| Button | Purpose |
|---|---|
| [People](../Coaching_People/index.md) | Participants you coach, with their courses and their detail view |
| [Courses](../Coaching_Courses.md) | Courses you coach |
| [Educational products](../Coaching_Educational_Products.md) | Educational products you coach, with their implementations |
| [Groups](../Coaching_Groups.md) | Groups linked in courses you coach |

**Oversight: the tools for your daily coaching work**

| Button | Purpose |
|---|---|
| [Events / Absences](../Coaching_Events_Absences.md) | Events, attendance and absence notices across all courses you are responsible for |
| [Assessment orders](../Coaching_Assessment_Orders.md) | Assessments assigned to you |
| [Pending memberships](../Coaching_People/Line_Managers.md#linemanager_educationmanager_confirm_membership) | Membership requests awaiting your confirmation |
| [Reports](../Coaching_Reports/index.md) | Create and download reports |

**Administration: the management of graders and their orders**

| Button | Purpose |
|---|---|
| [Order management](../Coaching_Order_Management.md) | Graders, their grading orders and the open coach assignments |

Next to the title "Coaching", above the navigation, there is the search field "Who do you want to coach?". Use it to find a person you coach directly: OpenOlat opens the "People" list right away with the matches, see [User search](#user_search).

### Who sees which button? [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"} {: #visibility}

Which buttons and widgets the entry page shows depends on your roles. These rules only apply once you see the "Coaching" entry in the main menu at all. When that is the case is described in the section [When is the Coaching Tool available?](#availability).

The roles that open a button come from four families:

* **Course roles**: You are the owner or a coach of a course or of another learning resource. You also count as a coach if you coach the course through a group or an [implementation](../Course_Planner_Implementations.md#definition). Owners count in every status from "Preparation" to "Finished", coaches from "Access for coach" to "Finished".
* **Roles in the Course Planner**: You are a master coach, coach or course owner of an implementation in the [Course Planner](../Course_Planner/index.md), the area for planning educational products. These roles only count if the Course Planner module is switched on.
* **Organisation roles**: You are a [line manager or an education manager](../../basic_concepts/Roles/index.md#org), or you have a role from a [user relation](../../basic_concepts/Roles/index.md#relations), for example as a mentor. The administrative roles administrator, learning resource manager and principal also belong here.
* **Other roles**: You are a teacher of an event, a corrector of a test or the owner of a test with correction workflow.

One role that meets the condition of a button is enough. You can have several roles at the same time, for example coach in a course and line manager in your organisation. You then see the buttons of all your roles together. What the individual roles mean is described in [Roles and Rights](../../basic_concepts/Roles/index.md); which people you coach in which role is described in [Coaching - People](../Coaching_People/index.md#people_who).

![Buttons and widgets against the roles: Educational products only with a role in an implementation, Pending memberships only with an organisation role and right](../assets/coaching_visibility_buttons_v1_de.svg){ class="shadow lightbox" title="Who sees which button and which widget · 2026.12.10" }

| Button | Who sees it | Additional condition |
|---|---|---|
| "People" | You see it as an owner, coach or master coach, as a line manager or education manager, with a role from a user relation or as a principal. Administrators and learning resource managers without one of these roles do not see it. | The search field "Who do you want to coach?" only appears together with this button. |
| "Courses" | You see it as an owner, coach or master coach. As a line manager or education manager alone, it does not appear; you then find your people under "People". | none |
| "Educational products" | You see it as a master coach, coach or course owner of an implementation. A role only in a course is not enough. | Course Planner module switched on. Implementations of type Single course do not count. |
| "Groups" | You see it as a coach of a group linked to a course, and as the owner of a course to which a group is linked. | The list behind it only shows groups with participants, see [Coaching - Groups](../Coaching_Groups.md). |
| "Events / Absences" | You see it as a teacher of an event or as a master coach. | Module Events / Absences switched on. |
| "Assessment orders" | You see it as an owner or coach and as a corrector of a test. | For correctors, the correction workflow must be switched on system-wide. |
| "Pending memberships" | You see it as a line manager, as an education manager or with a role from a user relation, in each case only with the right "Pending course booking orders". | Course Planner module and offer type "Invoice" switched on. |
| "Reports" | You see it as an owner, coach or master coach. Line managers, education managers and roles from a user relation need the right "Absence report" or "Booking orders report" for it. | none |
| "Order management" | You see it as an administrator, learning resource manager or principal, and as the owner of a test with the correction workflow switched on. | For owners of a test, the correction workflow must be switched on system-wide. |
| Widget "Courses" | You see it as an owner, coach or master coach. | none |
| Widget "Events" | You see it as a teacher of an event if you are also an owner, coach or master coach. | Module Events / Absences switched on. |

The rights of line managers and education managers only apply to the organisations in which they have this role. Which rights exist is described in [The rights in detail](../../../manual_admin/administration/Modules_Organisations.md#rights_linemanager). Roles from a user relation receive their rights with the role, see [Module Role user to user](../../../manual_admin/administration/Modules_Role_User_To_User.md).

You cannot show a missing button yourself. It appears as soon as you receive a matching role, for example when someone enters you as a coach in a course. Widgets, on the other hand, you hide and show again yourself via [Edit overview](#overview_customize).

### Expand or collapse the view {: #tools_display}

The sentences below the buttons help while you get to know the entry page. Once you know the buttons, collapse the navigation to a compact list with icon and title; the group headings remain. The widgets then move further up.<br>
The "Collapse" button at the bottom edge of the navigation switches to the compact view, the "Expand" button brings the sentences back. OpenOlat remembers your choice for this entry page, also for your next login. The Course Planner entry page remembers its view separately.

![Marked navigation in the collapsed view: the buttons form a short list under the groups People and courses and Oversight, the Expand button shows the descriptions again](../assets/coaching_tools_collapsed_v1_en.png){ class="shadow lightbox" title="Coaching entry page, collapsed view · 2026.12.09" }

On a narrow screen, for example on a mobile phone, the "Menu" button takes the place of the navigation. It opens the buttons as a list, without group headings and without sentences. The "Collapse" button is not available there.

[To the top of the page ^](#coaching)

---

## When is the Coaching Tool available? [:octicons-tag-16:{ title="from Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661) {: #availability}

You are looking for the "Coaching" entry in the main menu and cannot find it? OpenOlat shows it to everyone who coaches, corrects or manages other people. The Coaching Tool itself is an integral part of OpenOlat.

The "Coaching" entry appears as soon as at least one of these points applies to you:

* **Coaching in a course**: You are a coach in a course with the status "Access for coach", "Published" or "Finished".
* **Ownership of a learning resource**: You are the owner of a course or of another learning resource. The status does not matter; only learning resources in the trash are excluded.
* **Organisation role**: You are a line manager or an education manager, and the Organisations module is switched on.
* **Events**: You are entered as a teacher for an event, and the module Events / Absences is switched on.
* **Course Planner**: You are a master coach in an implementation, and the Course Planner module is switched on.
* **User relation**: A user relation assigns another person to you, for example as a mentor.
* **Correction workflow**: You are entered as a corrector for a test, and the correction workflow is switched on system-wide.
* **Administrative role**: You are an administrator, principal, learning resource manager or absence manager.

Guests never see the entry. Anyone who is only a participant in courses does not see it either.

This section decides whether you see Coaching at all. Which buttons the entry page then shows you is described in the section [Who sees which button?](#visibility).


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

The Coaching Tool often shows a list of the people you coach. If you coach people in several roles, for example as a coach in one course and also as an education manager, you select the role with the scopes above the list. The list then only shows the people you coach in this role.

Above the "People" list, the scopes appear in this order, each only with the matching role: "Participants" for the participants of the courses in which you are coach, owner or master coach, then "As principal", "As line manager", "As education manager" and "As" with the name of each own role of a person relationship. If you only have one of these roles, the scopes are absent and the list directly shows your people. "Participants" counts as one scope, even if you are a coach in one course and an owner in another. The details are described in [Coaching - People](../Coaching_People/index.md#people_who). [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946)

![Marked scope buttons above the people list: Participants is selected, next to it As line manager; which scope buttons appear depends on your roles](../assets/coaching_focus_elements_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }


[To the top of the page ^](#coaching)

---

## User search {: #user_search}

If you are looking for a specific person you coach, enter their name in the search field next to the title of the entry page. OpenOlat opens the "People" list directly with the matches. The search field only appears if you also see the "People" button, see [Who sees which button?](#visibility). Administrators, learning resource managers and principals can also search by username and further account details via the "Search form" link below the search field. Administrators and learning resource managers without a further coaching role see neither the search field nor the link. The section [Search for people](../Coaching_People/index.md#user_search) describes how the search works.

[To the top of the page ^](#coaching)

---

## Widgets {: #widgets}

The widgets follow below the navigation. They show events and courses at a glance without you having to open a tool. If you have collapsed the navigation, they appear further up. Which role opens which widget is shown in the table in the section [Who sees which button?](#visibility).

---

### The Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865) {: #widget_events}

The "Events" widget appears as a tile on the Coaching entry page and shows the upcoming events from today until the end of the current week at a glance.

Displayed are only events for which you are entered as a teacher yourself, and only events of a course with event and absence management switched on. An event that only belongs to an implementation and to no course does not appear here.

!!! info "Important"

    The widget with the same name "Events" in the Course Planner selects the events differently: there you see events from educational products for which you are administrator, absence manager, owner or coach. See [Course Planner: Dashboard](../Course_Planner_Dashboard.md#widget_events).

The widget only appears if the module Events / Absences is switched on system-wide.

#### Header and day display [:octicons-tag-16:{ title="from Release 21.2 (OO-9950)" }](https://track.frentix.com/issue/OO-9950)

The widget header shows the period of the displayed week with month, year and calendar week, for example "WK 50". Next to it, the "Today" button with today's day figure takes you back to the current day. Today's date is highlighted, the weekend appears dimmed.

#### Week navigation

Use the `<` and `>` buttons to navigate through the events week by week. A week always runs from Monday to Sunday. When opened, the widget shows the current week from today onwards.<br>
A dot below the day figure marks the days on which events take place. If the week holds many events, you scroll in the event list. Weekday and date to the left of the events stay in place as long as events of that day are visible. The header and the week bar with the day figures lie outside the scroll area. [:octicons-tag-16:{ title="from Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515)

### Event list [:octicons-tag-16:{ title="from Release 21.2 (OO-10081)" }](https://track.frentix.com/issue/OO-10081) {: #widget_events_list}

The events are ordered by day, with weekday and date before the first event of a day. The first line of an event shows the start, the hour large and the minutes small, and the title, the second line shows the location. A click on an event opens the course, there the course tool "Events" with the event expanded.

- **Location**: the location of the event with the location icon. If rooms are booked for the event in the module "Rooms", they follow after a dot, for example "Campus Nord · SR". Several rooms are separated by commas. A room appears with its reference. If the event has a room but no location, only the room follows the location icon.
- **Online meeting**: If the event has an online meeting, the online meeting icon replaces the location icon. Without a location, the title of the meeting or "Online meeting" appears.
- **Marking**: The next scheduled event is marked with a yellow bar on the left. An event that is currently running is also marked.
- **Roll call**: For a started event from a course with roll call switched on, the book icon with the tooltip "Edit absence" appears on the right. It opens the roll call of the event in the tool "Events / Absences".

![Marked widget Events below the navigation of the entry page: week bar with calendar week and today highlighted, two events with start time and location and the Show all button](../assets/coaching_widget_events_v3_en.png){ class="shadow lightbox" title="Widgets on the Coaching entry page · 2026.12.09" }

#### Empty state

If there are no events in the displayed week, the message "No events until the end of the week" appears. Use the "Previous event" and "Next event" buttons to jump to the nearest event in the past or future.

!!! info "Important"
    The widget only appears if you are entered as a teacher on at least one event and are also a coach of a course, an owner of a learning resource or a master coach. If one of the two conditions is missing, the widget is absent entirely. If the displayed week holds no event, the empty state appears instead.

#### Footer and full view

At the bottom, the widget states how many events the displayed week has and which calendar week it is, for example "7 events – Week 50". Use the "Show all" button [:octicons-tag-16:{ title="from Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244) to go to the "Events / Absences" tool.<br>
If past events for which you are a teacher have a roll call that is still open or has been reopened, a button with their number appears next to it, for example "3 to check". It opens the ["Events" tab](../Coaching_Events_Absences.md#tab_events) in the "Events / Absences" tool with the filter tab "Pending", with two roles in the scope "As teacher". The period is then set to "Custom" and runs from the first of these events until today.

!!! note "Note"
    The widget is a quick overview of the current week. The full "Events / Absences" tool additionally offers the tabs Cockpit, Absences, Notices, Appeals and User search.

[To the top of the page ^](#coaching)

---

### The Course widget [:octicons-tag-16:{ title="from Release 20.2 (OO-8863)" }](https://track.frentix.com/issue/OO-8863) {: #widget_courses}

The "Courses" widget shows the courses in which you are coach, owner or master coach. Master coaches coach the participants of an implementation in the Course Planner across all its courses. The widget appears as soon as you have one of these roles and shows the same courses as the course list under the button [Courses](../Coaching_Courses.md) of the navigation; only the card "Relevant" counts differently, see below. If the widget is still missing, you may have hidden it via [Edit overview](#overview_customize). [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946)

![Marked widget Courses with the key figures Relevant, Favorites, Published and Access for coach, below them the coached courses with their number of participants and the Show all button](../assets/coaching_widget_courses_v4_en.png){ class="shadow lightbox" title="Widgets on the Coaching entry page · 2026.12.09" }

The key figures appear as cards above the table [:octicons-tag-16:{ title="from Release 20.3 (OO-9195)" }](https://track.frentix.com/issue/OO-9195). In the settings of the widget, gear "Change settings", the following are available:

* "Favorites"
* "All"
* "Relevant"
* "Published"
* "Access for coach"
* "Finished"

By default, "Relevant" is the main figure, and the widget also shows "Favorites", "Published" and "Access for coach". The table shows the courses of the main figure, by default up to 10. At the bottom, it says for example "10 of 23" with "Relevant". If there are no courses under the main figure, it says: No courses in "Relevant". A click on a card opens the course list with the tab of the same name. How cards, main figure and settings work together is described in [Overview pages and widgets](../../basic_concepts/Dashboard_Concept.md#key_figures). [:octicons-tag-16:{ title="from Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955)

The card "Relevant" counts the courses with the status "Access for coach" and "Published". For owners, the tab "Relevant" of the course list also shows courses with the status "Preparation" and "Review". The list can therefore contain more courses than the card states.

Whichever main figure you choose, the widget orders the courses by relevance: the courses you have opened often and recently and the courses you have just been added to stand at the top. With equal relevance, the title decides. This order is fixed in the widget and is not related to the card "Relevant", which selects courses by their status. How the relevance of a course comes about is described in [Finding courses: Sorting courses](../Courses.md#sort). [:octicons-tag-16:{ title="from Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943)

Each row shows the image and title of the course, above them its reference and its type. Below, a bar without a number shows the average progress of the participants. If the course has a success status, that is, it assesses with "Passed" or "Not passed", a second bar shows the ratio of "Passed", "Not passed" and "Undefined". On the right is the number of participants with the group icon. For courses with a success status, a click on the number opens a window with "Passed", "Not passed" and "Undefined", each with number and percentage. A click on the image, title or bar opens the course. [:octicons-tag-16:{ title="from Release 21.2 (OO-10091)" }](https://track.frentix.com/issue/OO-10091)

Use the "Show all" button to go to the full course list in the "Courses" tool, tab "All".

[To the top of the page ^](#coaching)

---

### Edit overview [:octicons-tag-16:{ title="from Release 20.3 (OO-9273)" }](https://track.frentix.com/issue/OO-9273) {: #overview_customize}

Below the widgets, the button "Edit overview" takes you to the edit mode. Use it to rearrange the tiles, to hide them and to bring them back. The operation is the same on all overview pages and is described there once: [Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md#customize)

[To the top of the page ^](#coaching)

---

## Further information {: #further_information}

**Further reading**<br>
[Roles and Rights >](../../basic_concepts/Roles/index.md)<br>
[Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.md)<br>
[Module Events / Absences >](../../../manual_admin/administration/Modules_Events_and_Absences.md)

[To the top of the page ^](#coaching)
