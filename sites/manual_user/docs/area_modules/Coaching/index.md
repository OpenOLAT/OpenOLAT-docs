# Coaching - Overview {: #coaching}

## Profile

Name | Coaching
---------|----------
Available since | Release 10.0 (2014)
Redesign | Release 20.0: new navigation concept (OO-8374)<br>Release 21.0: courses you coach or own only in Coaching instead of "Courses" (OO-9576)<br>Release 21.2: one course list for all roles, navigation in groups, new sort options (OO-9945)

## What is Coaching for? {: #purpose}

Coaching is used for the cross-course organisation and administration of courses, participants and groups, for the correction of assessable course elements, for the management of events and absences and for the correction workflow of OpenOlat tests.

With Coaching, course owners, course coaches, group coaches, education managers and other authorised persons have the possibility to see and manage all course or group participants assigned to them at a glance. They can then quickly go from these overviews to the assessment tool for individual participants in different ways.

This page describes the navigation of the entry page. When you see Coaching and who sees which buttons is described in [Coaching - Who sees what?](Who_Sees_What.md); the widgets below the navigation are described in [Coaching - Widgets](Widgets.md).

![Coaching entry page, expanded: People and courses leads to the people you coach, Oversight to the tools, each button with a sentence on its content; below them the widgets Courses and Events](../assets/coaching_tools_v4_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

### Who typically uses Coaching? {: #users}

Coaching is mainly used by

* Coaches who supervise participants in multiple courses
* Education managers
* Line managers
* Individuals with defined person-to-person relations, e.g. mentor - mentee

Additionally, administrative roles have access.

[To the top of the page ^](#coaching)

---


## Navigation of the entry page [:octicons-tag-16:{ title="from Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039) {: #tools}

The Coaching entry page shows you at a glance where to go for your coaching work. The navigation arranges the buttons in the three groups "People and courses", "Oversight" and "Administration". In the expanded view, a short sentence below each button says what lies behind it; how to hide the sentences is described in [Expand or collapse the view](#tools_display).

Up to Release 21.1, the same buttons were in sections: what was in the section "Coaching" is now under "People and courses", what was under "Assignments" is now under "Oversight". "Administration" has kept its name. The button "Pending memberships" was called "Pending confirmations".

On the entry page you see the buttons that match your roles and the modules switched on. You do not see groups without one of these buttons. This is why the entry page looks different for colleagues with other roles. The group "Administration", for example, only appears with the corresponding role, such as administrator or owner of a test with correction workflow. The tables below name all buttons; for which role which button appears is shown in the section [Who sees which button?](Who_Sees_What.md#visibility).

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

### Expand or collapse the view {: #tools_display}

The sentences below the buttons help while you get to know the entry page. Once you know the buttons, collapse the navigation to a compact list with icon and title; the group headings remain. The widgets then move further up.<br>
The "Collapse" button at the bottom edge of the navigation switches to the compact view, the "Expand" button brings the sentences back. OpenOlat remembers your choice for this entry page, also for your next login. The Course Planner entry page remembers its view separately.

![Marked navigation in the collapsed view: the buttons form a short list under the groups People and courses and Oversight, the Expand button shows the descriptions again](../assets/coaching_tools_collapsed_v1_en.png){ class="shadow lightbox" title="Coaching entry page, collapsed view · 2026.12.09" }

On a narrow screen, for example on a mobile phone, the "Menu" button takes the place of the navigation. It opens the buttons as a list, without group headings and without sentences. The "Collapse" button is not available there.

[To the top of the page ^](#coaching)

---


## The scopes {: #focus_elements}

If you coach people in several roles, you use the buttons above the list behind the "People" button, the scopes, to select the role in which you see the list; which scopes exist is described in [Coaching - People](../Coaching_People/index.md#people_who).

![Marked scope buttons above the people list: Participants is selected, next to it As line manager; which scope buttons appear depends on your roles](../assets/coaching_focus_elements_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

[To the top of the page ^](#coaching)

---

## User search {: #user_search}

You find a person you coach via the search field "Who do you want to coach?" next to the title of the entry page, which appears together with the "People" button; how the search works and who also sees the "Search form" link for a search by account details is described in [Search for people](../Coaching_People/index.md#user_search).

[To the top of the page ^](#coaching)

---

## Further information {: #further_information}

**Further reading**<br>
[Roles and Rights >](../../basic_concepts/Roles/index.md)<br>
[Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.md)<br>
[Module Events / Absences >](../../../manual_admin/administration/Modules_Events_and_Absences.md)

[To the top of the page ^](#coaching)
