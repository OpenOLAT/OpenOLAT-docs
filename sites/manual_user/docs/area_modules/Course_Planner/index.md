# Course Planner: Overview [:octicons-tag-16:{ title="from Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #course_planner}

The section [Navigation of the entry page](#start_page) shows what each button on the entry page is for and where it is described.


## Profile

Name | Course Planner
---------|----------
Available since | Release 13.0 (2018)
Redesign | Release 20.0: new Course Planner module (OO-7834)<br>Release 21.2: entry page with navigation in groups (OO-10039)


## Navigation of the entry page [:octicons-tag-16:{ title="from Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039){:target="_blank"} {: #start_page}

When you open the Course Planner, its entry page shows you at a glance where to go for your planning work. At the top, next to the title, is the search field "What do you want to plan?". Below it, the navigation arranges the buttons in the three groups "Products & implementations", "Oversight" and "Accreditation". In the expanded display, a short sentence under each button says what lies behind it. Below the navigation follow widgets, for example on implementations, events and to-dos.

![The Course Planner entry page with the groups Products & implementations, Oversight and Accreditation, below it the Implementations, Events and To-do widgets](../assets/course_planner_overview_v6_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }

Until Release 21.1, the buttons were in the areas "Products", "Productivity" and "Tools". The buttons from "Products" are in the group "Products & implementations", "To-dos" and "Reports" from "Productivity" in the group "Oversight". From "Tools", the button "Rooms", which was called "Room management", is also in the group "Oversight". The certification programs from "Tools" are in the group "Accreditation".

On the entry page you see the buttons that match your roles and the modules switched on. You do not see groups without one of these buttons. This is why the entry page looks different for colleagues with other roles, and also when someone has collapsed the display or adapted the widgets. The tables below list all buttons in the order of the user interface, each with a sentence on what it is for and, where available, the link to its description.

**Products & implementations: the educational offerings, their implementations, events and people**

| Button | What for |
|---|---|
| [Products](../Course_Planner_Products.md) | Create and manage educational products. A product is a learning offer that you run in one or more implementations. |
| [Implementations](../Course_Planner_Implementations/index.md) | Create and manage the implementations of all products. Each implementation takes place at its own time and with its own participants. |
| [Events](../Course_Planner_Events.md) | View and plan the events of your implementations, for example the course days of a module. |
| [People](../Course_Planner_People.md) [:octicons-tag-16:{ title="from Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} | All people who hold a role in the implementations of your products, in one place, with their implementations, bookings and pending memberships. |

**Oversight: the tools you use to follow the planning**

| Button | What for |
|---|---|
| [To-dos](../Course_Planner_Todos.md) | Track the to-dos of all elements in one place, for example those assigned to you and the overdue ones. |
| [Rooms](../Course_Planner_Rooms.md) | Read the room scheduling and the rooms of your organisation, for example which rooms are booked for events and where bookings overlap. System administrators maintain rooms and buildings in the system administration under `Administration > Modules > Rooms`. |
| [Reports](../Course_Planner_Reports/index.md) | Generate Excel reports on the booking orders of your products and implementations from templates. |

**Accreditation: the programs that lead to a certificate**

| Button | What for |
|---|---|
| [Certification programs](../Course_Planner_Certification_Programs.md) | Award a certificate for attending an implementation or several courses and manage the recertification of the members. |

Most buttons depend on a role, some also on a module that a system administrator has switched on. The entry page shows a button when its condition is met:

* **Products** and **Implementations**: You are a course planner, administrator, principal, product owner or element owner.
* **Events**: The module Events and absences is switched on, and you have one of the roles for products and implementations.
* **People** and **Reports**: You are a course planner, administrator, principal or product owner.
* **Rooms**: The module Rooms is switched on, and you are a course planner or administrator.
* **Certification programs**: You are a course planner, administrator, principal or certification program owner.

The entry page always shows the button "To-dos", without a condition. What the individual roles may do in the Course Planner is described in the section [Roles and rights in the Course Planner](#roles_rights).

The following two functions are located outside the navigation.

**Further functions of the entry page**

| Function | What for |
|---|---|
| [Search and dashboard](../Course_Planner_Dashboard.md) | Search for implementations, courses and events and adapt the widgets below the navigation to your needs. |
| [Import](../Course_Planner_Import_Export/index.md) | Read in products, implementations, users and memberships from an Excel file, via the entry "Import" in the more menu (⋮) at the top right. Course planners and administrators see the more menu. You start the export in the lists "Products", "Implementations" and "Events". |

### Expand or collapse the display {: #start_page_display}

The sentences under the buttons help while you get to know the entry page. Once you know the buttons, collapse the navigation to a compact list with icon and title; the group headings remain. The widgets then move further up.<br>
The "Collapse" button at the bottom of the navigation switches to the compact display, the "Expand" button brings the sentences back. OpenOlat remembers your choice for this entry page, also for the next login and on other devices. The entry page of Coaching remembers its display separately.

![Highlighted navigation in the collapsed display: buttons with icon and title only, below them the Expand button, directly followed by the widgets](../assets/course_planner_overview_collapsed_v1_en.png){ class="shadow lightbox" title="Entry page of the Course Planner, collapsed display · 2026.12.10" }

On a narrow screen, for example on a mobile phone, the "Menu" button takes the place of the navigation. It opens the buttons as a list, without group titles and without sentences, regardless of the display you have chosen.

[To the top of the page ^](#course_planner)

---


## When the Course Planner pays off {: #purpose}

The Course Planner pays off as soon as a course takes place several times or several courses belong together. You then plan implementations, offers and members in one place, and OpenOlat creates the courses automatically from a template if you wish. Course planners take care of the planning while authors create the content in the authoring area.

| Task | in the individual course | in the Course Planner |
|---|---|---|
| Offer a course several times | create and set up a course for each run | create an implementation for each run, the course is created from the template |
| Manage members | in each course | in the implementation, for all its courses at once |
| Offer in the catalog | one offer per course | one offer per implementation, also for several courses together |

With the Course Planner you plan:

* **[Single courses](#planning_single_courses)**: An implementation contains exactly one course.
* **[Course bundles](#planning_course_bundles)**: An implementation contains several courses.
* **[Structured educational programs](#planning_structured_product)**: An implementation is structured into elements, for example semesters and modules, and the courses belong to the elements.

[To the top of the page ^](#course_planner)

---


## Planning tasks {: #planning}

The planning tasks include:

- Create different offer types (e.g. chargeable / not chargeable)
- Plan several implementations, each with its own time window
- Place offers in the catalog
- Define space quotas in the courses
- Prepare automatic course creation from template
- Set up automated status changes in the course

[To the top of the page ^](#course_planner)

---


## Planning single courses {: #planning_single_courses}

If the same course takes place several times, for example every spring and every fall, you plan all runs in one place in the Course Planner. A product brings all runs together. Each run is an implementation of this product, and each implementation has its own course. You can plan and accept bookings while authors are still working on the course.

1. **Plan**: As a course planner, you create a [product](../Course_Planner_Products.md), create the implementations in it with their period and [events](../Course_Planner_Events.md) and create an [offer](../Course_Planner_Implementations/Catalog.md#tab_catalog) for each one. The implementation is then listed in the catalog. By default, it can be booked as soon as you change its status from "Preparation" to "Provisional".
2. **Create the course from the template**: Authors create the course once as a [course template](../Course_Planner_Implementations/Content.md#content_course_templates), that is, as a master to copy from. You add the template to each implementation in the "Content" tab with "Add course template". OpenOlat copies it and adds the copy to the implementation as its course. This process is called instantiation. You start it in the same tab with "Instantiate" or leave it to an [automation rule](../Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation): the rule creates the course at a point in time, for example a few days before the begin, or on a status change, for example as soon as the implementation is "Confirmed".
3. **Book**: Whoever books an implementation becomes a [member](../Course_Planner_Implementations/Members.md#tab_members) of this implementation and thus also of its course. This also applies to bookings received before the instantiation. In the template itself, only its owners are registered.

![Three implementations of a product, each with its own course, event, offer and members](../assets/course_planner_planning_single_course_v3_en.svg){ class="shadow lightbox" title="Planning, creating and booking single courses · 2026.12.24" }

If the course for an implementation is already finished, add it directly in the [Content](../Course_Planner_Implementations/Content.md#tab_content) tab of the implementation with "Add course". The guide [How do I plan and run a course in several implementations with the Course Planner?](../../../manual_how-to/course_planner_courses/course_planner_courses.md) shows all steps with their click paths.

[To the top of the page ^](#course_planner)

---

## Planning for course bundles {: #planning_course_bundles}

If you offer several courses as a package, plan a course bundle. Each implementation then contains several courses, and participants book all of them together with a single booking.

1. **Plan**: You create the implementations in the product and create an [offer](../Course_Planner_Implementations/Catalog.md#tab_catalog) in the catalog for each one.
2. **Add courses**: You add the courses to each implementation in the [Content](../Course_Planner_Implementations/Content.md#tab_content) tab with "Add course". You decide for each implementation individually which courses it includes: in the image, implementation 2 contains course D in place of course B.
3. **Book**: Whoever books an implementation becomes a member of the implementation and thus of all its courses.

![Three implementations with three courses each, implementation 2 with a different course than the others](../assets/course_planner_planning_course_bundles_v2_en.svg){ class="shadow lightbox" title="Planning, assembling and booking course bundles · 2026.12.24" }

If you add the same course to several implementations, their members work together in this course. If each implementation is to have its own courses, [copy the implementation](../Course_Planner_Implementations/Copy.md#copy) and select the option "Copy" for "Content" in the first step of the wizard.

[To the top of the page ^](#course_planner)

---


## Planning for structured educational programs {: #planning_structured_product}

If your offering consists of several parts, for example semesters with modules, plan it as a structured educational program. You structure each implementation into elements and assign the courses to the matching elements. Participants book the whole educational program with a single booking.

1. **Plan**: You create the implementation in the product, create an [offer](../Course_Planner_Implementations/Catalog.md#tab_catalog) for it in the catalog and build its structure in the [Structure](../Course_Planner_Implementations/Structure.md#tab_structure) tab. There you create the elements with the "Create" button, for example the semesters and the modules below them. If the educational program is to be chargeable, select an [offer type](../catalog2.0_angebote.md#offer_content) with costs, for example "Invoice".
2. **Add courses**: You open an element and add its course in the [Content](../Course_Planner_Implementations/Content.md#tab_content) tab with "Add course".
3. **Book**: Whoever books the implementation becomes a member of the implementation, of all elements below it and thus of all courses.

![Two implementations structured into elements with courses, one booking covers all elements and courses](../assets/course_planner_planning_structured_product_v2_en.svg){ class="shadow lightbox" title="Planning, structuring and booking educational programs · 2026.12.24" }

If a person attends only part of the educational program, add them in the [Members](../Course_Planner_Implementations/Members.md#add_members) tab of the element. The guide [How do I plan and run a product with several courses with the Course Planner?](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md) shows all steps with their click paths.

[To the top of the page ^](#course_planner)

---

## Who can use the Course Planner? [:octicons-tag-16:{ title="from Release 20.3.0 (OO-8916)" }](https://track.frentix.com/issue/OO-8916){:target="_blank"} {: #users}

After activation of the Course Planner by a system administrator, it is available to all users with the role "Course Planner". (When using organisational units, the role course planner may also be restricted to certain organisational units.) 

Administrators and principals also have access. (These roles may also be restricted to organisational units.)

Principals have exclusively read access to the entire Course Planner: actions such as "Change status", "Remove" or "Instantiate" are not available to them. If a principal opens a course directly from the Course Planner, the same read-only restriction also applies to the course view.

!!! info "Note on the restriction as principal"
    The read restriction is active whenever the principal only holds this role. There can be overlaps if a user has several roles in a product, for example. In that case, this user can become active wherever the role permits, for example in a to-do assigned to "them".

Limited to a specific product, product owners and element owners can access it within their area of responsibility.

!!! info "Other OpenOlat roles"
    Authors and learning resource administrators do not have access to the Course Planner. Their role, rights and responsibilities focus on content creation rather than on the planning, scheduling and administration of courses and implementations.

[To the top of the page ^](#course_planner)

---

## Roles and rights in the Course Planner {: #roles_rights}

Access in the Course Planner is based on three areas of responsibility:

* **subject-related and structural responsibility**: setting up and maintaining products, implementations and elements
* **administrative responsibility**: managing members, for example by a secretariat
* **content-related responsibility**: content, events and tasks of the individual elements

Depending on the role, one, two or all three areas are covered:

* **Course planner** (organisation role): covers all three areas and has unrestricted access to all products and certification programs of their own organisation.
* **Administrator**: has the same rights in the Course Planner as a course planner.
* **Product owner**: takes on the same tasks as a course planner, but limited to the products for which they are registered as product owner (regardless of the organisation).
* **Element owner**: holds the content-related responsibility for their own elements (regardless of the organisation). They have full access to the content and events of their own element, but can only read members and settings and cannot change the structure.
* **Principal**: has exclusively read access to the entire Course Planner (see section above).

In addition, owners of certification programs have access to the Course Planner.

### Rights matrix {: #rights_matrix}

The following overview shows which actions the individual roles can perform on the objects of the Course Planner.

Legend: :material-check: access or action available · :material-cancel: no access · the remaining entries name the actions available in each case.

|  | Administrator | Course planner | Product owner | Principal | Element owner | Course owner | Master coach | Coach | Participant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Access to the Course Planner | :material-check: | :material-check: | :material-check: | :material-check: | :material-check: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Product (active) | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Read, Edit | Read | Read | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Product (deleted) | Read | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Implementation | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Read | Read (only the implementation of their own element) | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Element | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Read | Read, Edit | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Event | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Read | Create, Read, Edit, Delete | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Template | Add, Read, Instantiate, Remove | Add, Read, Instantiate, Remove | Add, Read, Instantiate, Remove | Read | Add, Read, Instantiate, Remove | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Course | Add, Read, Remove | Add, Read, Remove | Add, Read, Remove | Read | Add, Read, Remove | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| To-do | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Create, Read, Edit, Delete | Read | Create, Read, Edit, Delete | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| To-do (assigned or delegated) | :material-check: | :material-check: | :material-check: | :material-cancel: | :material-check: | :material-check: | :material-cancel: | :material-cancel: | :material-cancel: |
| Rooms [:octicons-tag-16:{ title="from Release 21.0.3 (OO-9721)" }](https://track.frentix.com/issue/OO-9721){:target="_blank"} | Read | Read | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| [People](../Course_Planner_People.md) [:octicons-tag-16:{ title="from Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} | Read | Read | Read | Read | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |

!!! info "Course and group roles in the Course Planner"
    Course owner, Master coach, Coach and Participant are course or group roles. They have no management rights in the Course Planner itself; their tasks lie in running the course. One exception are to-dos: course owners can be assigned to a to-do or entered as a delegated person. In the personal to-do list they then change its status; all other details are edited by the roles with editing rights in the Course Planner.

[To the top of the page ^](#course_planner)

---

## Where can I find the Course Planner? {: #access}

If you have one of the roles from the section [Who can use the Course Planner?](#users), you will find the Course Planner in the main navigation.

!!! tip "Requirement"

    In order to use the Course Planner, it must be activated by a system administrator. If the option is not available in the main navigation, please contact your system administrator or the support of your OpenOlat instance.


[To the top of the page ^](#course_planner)

---


## Further information {: #further_information}

[How do I create my first OpenOlat course? >](../../../manual_how-to/my_first_course/my_first_course.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)<br>
[Module Course Planner (Administration manual) >](../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[What rights do the roles have within a course? >](../../basic_concepts/Authorisation_Concept.md)

[To the top of the page ^](#course_planner)
