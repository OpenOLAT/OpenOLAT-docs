# Coaching - Who sees what? {: #who_sees_what}

Whether you see the "Coaching" entry in the main menu, and which buttons and widgets the entry page then shows you, depends on your roles. This is why the entry page often looks different for colleagues than for you. This page first names the conditions for the entry in the main menu, then the conditions for each button and each widget. You open the entry page in the main menu under:<br>
`Coaching`

## When is Coaching available? [:octicons-tag-16:{ title="from Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661) {: #availability}

You are looking for the "Coaching" entry in the main menu and cannot find it? OpenOlat shows it to everyone who coaches, corrects or manages other people. Coaching itself cannot be switched off in OpenOlat.

The "Coaching" entry appears as soon as at least one of these points applies to you:

* **Coaching in a course**: You are a coach in a course with the status "Access for coach", "Published" or "Finished".
* **Ownership of a learning resource**: You are the owner of a course or of another learning resource. The status does not matter; only learning resources in the trash are excluded.
* **Organisation role**: You are a line manager or an education manager, and the Organisations module is switched on.
* **Events**: You are entered as a teacher for an event, and the module "Events and absences" is switched on.
* **Course Planner**: You are a master coach in an implementation, and the Course Planner module is switched on.
* **User relation**: A user relation assigns another person to you, for example as a mentor.
* **Correction workflow**: You are entered as a corrector for a test, and the correction workflow is switched on system-wide.
* **Administrative role**: You are an administrator, principal or learning resource manager.

Guests never see the entry. Anyone who is only a participant in courses does not see it either.

For absence managers, their role opens the "Absence management" entry in the main menu. There they manage events and absences across all courses, see [Absence management](../Absence_Management.md). They see the "Coaching" entry as soon as one of the points above also applies to them, for example as the owner of a course. [:octicons-tag-16:{ title="from Release 21.2.1 (OO-10230)" }](https://track.frentix.com/issue/OO-10230){:target="_blank"}

These points only determine whether you see Coaching. Which buttons the entry page then shows you is described in the section [Who sees which button?](#visibility).

[To the top of the page ^](#who_sees_what)

---

## Who sees which button? [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"} {: #visibility}

The entry page shows you the buttons and widgets that match your roles. Some also need a module switched on or a right; the column "Additional condition" of the table below names them. You do not see buttons and widgets for roles you do not have. All this requires that you see the "Coaching" entry in the main menu, see [When is Coaching available?](#availability).

The roles that open a button come from four families:

* **Course roles**: You are the owner or a coach of a course or of another learning resource. You also count as a coach if you coach the course through a group or an [implementation](../Course_Planner_Implementations/index.md#definition). Owners count in every status from "Preparation" to "Finished", coaches from "Access for coach" to "Finished".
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
| "Events / Absences" | You see it as a teacher of an event or as a master coach. | Module "Events and absences" switched on; as a master coach, also the Course Planner module. |
| "Assessment orders" | You see it as an owner or coach or as a corrector of a test. | For correctors, the correction workflow must be switched on system-wide. |
| "Pending memberships" | You see it as a line manager, as an education manager or with a role from a user relation, in each case only with the right "Pending course booking orders". | Course Planner module and offer type "Invoice" switched on. |
| "Reports" | You see it as an owner, coach or master coach. Line managers, education managers and roles from a user relation need the right "Absence report" or "Booking orders report" for it. | none |
| "Order management" | You see it as an administrator, learning resource manager or principal, or as the owner of a test with the correction workflow switched on. | For owners of a test, the correction workflow must be switched on system-wide. |
| Widget "Courses" | You see it as an owner, coach or master coach. | none |
| Widget "Events" | You see it as a teacher of an event if you are also an owner, coach or master coach. | Module "Events and absences" switched on. |

The rights of line managers and education managers only apply to the organisations in which they have this role. System administrators set these rights in the Organisations module; which rights exist is described in [The rights in detail](../../../manual_admin/administration/Modules_Organisations.md#rights_linemanager). Roles from a user relation receive their rights with the role, see [Module Role user to user](../../../manual_admin/administration/Modules_Role_User_To_User.md).

You cannot show a missing button yourself. It appears as soon as you meet the conditions in the table, for example when someone enters you as a coach in a course. Widgets, on the other hand, you hide and show again yourself via [Edit overview](Widgets.md#overview_customize).

[To the top of the page ^](#who_sees_what)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Absence management >](../Absence_Management.md)<br>
[Course Planner: Implementations >](../Course_Planner_Implementations/index.md)<br>
[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)<br>
[Coaching - People >](../Coaching_People/index.md)<br>
[Coaching - Groups >](../Coaching_Groups.md)<br>
[Module Organisations >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Module Role user to user >](../../../manual_admin/administration/Modules_Role_User_To_User.md)<br>
[Coaching - Widgets >](Widgets.md)

**Further reading**<br>
[Coaching - Overview >](index.md)<br>
[Roles and Rights: Assign roles >](../../basic_concepts/Assign_Roles.md)

[To the top of the page ^](#who_sees_what)
