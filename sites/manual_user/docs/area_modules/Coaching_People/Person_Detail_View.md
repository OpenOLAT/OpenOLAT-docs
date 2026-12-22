# Coaching - People: Person detail view {: #person_detail}

If you want to know how far a person you are responsible for has got in their courses, when they attend a course or since when they have been booked into a course, you find the answer in their detail view. This page describes the detail view under the scope buttons that begin with "As". Under "Participants" it is structured differently, see [Coaching - People: Participants](Participants.md#person_detail_view_coach). You open the detail view by clicking on the name or the username of the person:<br>
`Coaching > People > Scope "As …" > Name of the person`

## The tabs of the detail view [:octicons-tag-16:{ title="from Release 20.0.4 (OO-8687)" }](https://track.frentix.com/issue/OO-8687){:target="_blank"} {: #person_detail_view_tabs}

If you are responsible for a person as line manager, as education manager or in an [own role](../../basic_concepts/Assign_Roles.md#role_assignment_relations), the detail view arranges all information about the person by topic in tabs. This way you find the learning progress, events and bookings of the person without switching to the individual courses. Each tab only appears if system administrators have granted your role the corresponding right; the rights are shown in the section [Observational tasks](Line_Managers.md#linemanager_educationmanager_observe). What you see under "As principal" is described in [Scope "As principal"](Line_Managers.md#scope_principal). The tabs are located below the details of the person in the following order.

![The tabs from Courses to Account are arranged in a bar below the details of the person.](../assets/coaching_people_detail_tabs_v1_en.png){ class="shadow lightbox" title="Detail view of a person in Coaching" }

### Courses {: #tab_courses}

Here you see how far the person has got in their courses. Depending on the rights of your role, the list shows progress, passed and score and, if the module "Events and absences" is switched on, the number of units and absences per course. The tab shows the learning progress, not the schedule: when an event takes place is shown in the tab "Events & Absences", when the person was booked in is shown in the tab "Bookings". If the Course Planner module is switched on, you switch to the implementations of the person with the switch "Educational products", see [The educational products of a person](#linemanager_educationmanager_products). The prerequisite for the tab is the right "View courses and CPL products".

### Events & Absences {: #tab_lectures}

Here you see when the person attends a course. The first list shows the planned and the attended units per course (columns "Units" and "Attended") as well as the absences. If you click on a course, you see the individual events with "Date", "From", "To", "Event" and "Teachers". This is the only place in the detail view that shows the date and time of an event.

The prerequisites are the activated [Module Events and absences](../../../manual_admin/administration/Modules_Events_and_Absences.md) and the right "View events and absences". As a line manager or education manager, you moreover only see courses that are assigned to an organisation unit in which you hold this role. The right alone is therefore not sufficient. This is the most frequent cause of an empty list although the right is set.

![Individual events of a course with Date, From and To, after clicking on the course.](../assets/coaching_people_lectures_detail_v1_en.png){ class="shadow lightbox" title="Tab Events & Absences of a person" }

!!! tip "Why is a course missing under Events & Absences?"

    Check the causes in this order. The first one takes effect before all others.

    1. The [Event & absence management](../../learningresources/Course_Settings_Execution.md#lecture_enabled) is switched off in the course. Then the course is missing, even if right, role and organisation unit are correct.
    2. No [events have been recorded](../../learningresources/Events_and_absences.md) for the course.
    3. The course does not belong to any organisation unit in which you are line manager or education manager.
    4. The course has neither the status "Published" nor the status "Finished".
    5. The person is not a participant in the course.

### Evidence of achievement {: #tab_statements}

Here you see the evidence of achievement of the person, i.e. per course their results from the assessable course elements with points and status. The prerequisite is the right "View evidence of achievement".

### Certificates {: #tab_certificates}

Here you see which certificates the person has received. The tab appears with the same right as the tab "Evidence of achievement".

### Badges {: #tab_badges}

Here you see which badges the person has received. The prerequisite is the right "View badges".

### Credit points [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"} {: #tab_credit_points}

Here you see how many credit points the person has in each credit point system and which transactions they come from. The tab shows the same view as the page [My credit points](../../personal_menu/Credit_Points.md) of the person: per credit point system the tile "Credit point balance", for a credit point system with a validity period additionally the tile "Next credit point expiry", and below it the table "Transactions".

![Tab Credit points between Badges and Bookings, below it the credit point balance and transactions of a coached person, without buttons for booking](../assets/coaching_people_detail_credit_points_v1_en.png){ class="shadow lightbox" title="Tab Credit points of a person in Coaching · 2026.10.26" }

The tab is read-only. The buttons "Add credit points" and "Remove credit points" are missing, and the menu of a transaction only contains "Transaction detail". Administrators can credit, remove or cancel credit points in the user management. If a credit point system is restricted to organisations, you only see it if you belong to one of these organisations yourself.

The prerequisites are the activated [credit points module](../../../manual_admin/administration/e-Assessment_Credit_Points.md) and the right "View credit points", which system administrators set [on the organisation](../../../manual_admin/administration/Modules_Organisations.md#edit_linemanager) or on an [own role](../../basic_concepts/Assign_Roles.md#role_assignment_relations). By default, the right is off. If one of the two prerequisites is missing, the tab is missing completely, without a notice.

Course planners also see the credit points of a person under `Course Planner > People`, restricted to the members of the products they manage, see [Course Planner: People](../Course_Planner_People.md#tab_credit_points).

### Bookings {: #tab_bookings}

Here you see when and via which offer the person booked a course or an implementation and how far each booking has got, also for canceled bookings. The list of booking orders shows per booking the "Booking number", the "Status", the "Offer type", the "Offer", the "Content", the "Order date" and the "Price". What the statuses mean is described in [Offer types: Status of booking orders](../../learningresources/Offer_Types.md#order_status). The list is read-only. The prerequisites are the activated [Module Catalog](../../../manual_admin/administration/Modules_Catalog_2.0.md) and the right "View bookings", which system administrators grant your role (see [Requirements](Line_Managers.md#linemanager_educationmanager_conditions)).

Depending on the configuration, switches appear above the list. The first one, "Booking orders", shows the list of booking orders; in addition:

* "Pending memberships" shows the memberships of the person that are waiting for a confirmation, see [Coaching - Pending memberships: A single person](../Coaching_Pending_Memberships.md#pending_memberships_person). The switch appears if you additionally hold the right "Pending course booking orders" and the Course Planner module and the offer type "Invoice" are switched on.
* "Pre-orders" shows the pre-orders of the person: bookings entered before the person had an account, which OpenOlat carries out as soon as they log in via Shibboleth or the self-registration. The switch appears if system administrators have switched on the offer type "Automatic booking" in the [Core configuration under Access control](../../../manual_admin/administration/Core_functions/index.md#access_control).

Course planners, administrators, principals and product owners also see the bookings of a person under `Course Planner > People`, restricted to the products they manage, see [Course Planner: People](../Course_Planner_People.md#tab_bookings).

### Groups {: #tab_groups}

Here you see in which groups the person is a member. The prerequisite is the right "View groups".

### Calendar [:octicons-tag-16:{ title="from Release 15.3 (OO-4683)" }](https://track.frentix.com/issue/OO-4683){:target="_blank"} {: #tab_calendar}

Here you see at a glance when the person is scheduled. The calendar combines their personal calendar, the course calendars of the courses in which they are a participant, and the calendars of their groups with the tool Calendar. Which of these appear depends on which calendars system administrators have switched on in the [Core configuration](../../../manual_admin/administration/Core_functions/index.md#calendar_administration). An event from the event and absence management only appears if it is linked to a course and the course synchronises its events with the course calendar. The prerequisite for the tab is the right "View course calendar".

!!! tip "Why is a course missing in the calendar?"

    Check the causes in this order.

    1. No events have been recorded for the course.
    2. The event has been recorded in the Course Planner on an implementation without a linked course. Such events do not appear in any calendar.
    3. The option [Synchronize course calendar](../../learningresources/Course_Settings_Execution.md#course_calendar_sync) is switched off in the course.
    4. The person has a pending membership and is not yet a participant in the course.
    5. The course has neither the status "Access for coach" nor "Published" nor "Finished".

    It is not due to your authorisation. The calendar shows the courses of the person regardless of the organisation unit they belong to.

The tabs "Events & Absences" and "Calendar" can show different things for the same course, because they do not check the same conditions. "Events & Absences" requires the status "Published" or "Finished" and, for line managers and education managers, the matching organisation unit. The calendar is content with the status "Access for coach" and does not ask for the organisation unit. In addition, the calendar does not follow the setting "Event & absence management" in the course: if it is switched off, the course is missing under "Events & Absences", while its events can still appear in the calendar.

### Profile {: #tab_profile}

Here you see the profile details of the person. With the right "View profile", the tab is read-only; with the right "Edit profile", you can also edit the details. If the person has additional roles, the tab remains read-only, see [Extended people view](Line_Managers.md#linemanager_educationmanager_extended_view).

### Account {: #tab_account}

Here you see when the account of the person was created and when they last logged in, and you can change the status of the account, for example to deactivate it. The prerequisite is the right "Deactivate accounts".

[To the top of the page ^](#person_detail)

---

## The educational products of a person [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"} {: #linemanager_educationmanager_products}

Open a person and switch to "Educational products". The list shows the implementations of this person. It follows the same logic as the list under [Coaching - Educational products](../Coaching_Educational_Products.md#filter), but offers fewer filters and columns:

* The filter tabs available are "All", "Relevant" and "Finished". "Relevant" is preselected.
* The tabs "Favourites" and "Preparation" do not exist here. Only coaches and course owners see implementations in preparation.
* There is no column "Status". Cancelled implementations appear in the tab "Finished", but cannot be filtered out separately there.
* The columns "Progress" and "Timetable" only appear if system administrators granted your role the corresponding rights.

[To the top of the page ^](#person_detail)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - People: Participants >](Participants.md)<br>
[Roles and Rights: Assign roles >](../../basic_concepts/Assign_Roles.md)<br>
[Coaching - People: Line managers and education managers >](Line_Managers.md)<br>
[Coaching - Pending memberships >](../Coaching_Pending_Memberships.md)<br>
[Module Events and absences >](../../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Course Settings - Tab Execution >](../../learningresources/Course_Settings_Execution.md)<br>
[Events and absences >](../../learningresources/Events_and_absences.md)<br>
[Personal achievements/successes: Credit points >](../../personal_menu/Credit_Points.md)<br>
[e-Assessment Administration: Credit points >](../../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[Module Organisations >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[Module Catalog >](../../../manual_admin/administration/Modules_Catalog_2.0.md)<br>
[Core configuration: Overview >](../../../manual_admin/administration/Core_functions/index.md)<br>
[Coaching: Educational products >](../Coaching_Educational_Products.md)<br>
[Course Planner: People >](../Course_Planner_People.md)

**Further reading**<br>
[Coaching - People >](index.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)

[To the top of the page ^](#person_detail)
