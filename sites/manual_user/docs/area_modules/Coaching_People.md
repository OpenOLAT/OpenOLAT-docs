# Coaching - People {: #people}

You see the people you coach in Coaching under the button "People": the people from all courses you own or coach, and from your responsibilities as line manager or education manager, in one list. You find "Coaching" in the main navigation. From there you search for a person, write them an e-mail and open their detail view to see how far they have got in their courses. You open the list under:<br>
`Coaching > People`

![The button People in the group People and courses on the Coaching entry page leads to the list of all people you coach](assets/coaching_people1_v3_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }


![Marked scope buttons Participants and As line manager above the people list with courses, visits, progress and success status; which scope buttons appear depends on your roles](assets/coaching_people_who_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }


## Search for people {: #user_search}

If you are looking for a specific person you coach, you do not have to browse the list. The search field on the entry page of Coaching takes you directly to them and to their courses.

![Marked search field next to the title of the entry page with the placeholder Who do you want to coach?, the Search button and the Search form link](assets/coaching_user_search1_v4_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

Enter a name or a part of it and click "Search". OpenOlat opens the "People" list with the matches. Separate several search terms with a space or a comma; a person appears when all terms apply to them. The asterisk `*` stands for any number of characters, for example `Mei*` for all names beginning with "Mei". The asterisk behaves in the same way as in the course search in Coaching [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9630)" }](https://track.frentix.com/issue/OO-9630){:target="_blank"}.

!!! tip "Tip"

    If you click "Search" without entering a name, you get the list of all people you coach. Above the list, you narrow it down with the filters "Organisations", "Not visited", "Last visit" and "Success status"; you add the filter "Certificates" with "More...". The filter "Organisations" only exists when your instance uses organisations.

![Complete list of the people you coach with the filters Organisations, Not visited, Last visit and Success status, after a search without input](assets/coaching_user_search2_v2_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.10.22" }

### Search form {: #search_form}

Only administrators, learning resource managers and principals see the "Search form" link below the search field, and only if the search field appears. The search field only appears together with the "People" button, see [Who sees which button?](Coaching/index.md#visibility). Administrators and learning resource managers without a further coaching role therefore see neither the search field nor the link. [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"}<br>
The link opens the user search, where you search by username and further account details. In these fields, too, the asterisk `*` stands for any number of characters.

![Search form with fields from Username to Title, the checkbox Only active and the button Search](assets/coaching_user_search3_v2_en.png){ class="shadow lightbox" title="User search in Coaching · 2026.10.22" }

[To the top of the page ^](#people)

---

## WHOM does the list show? [:octicons-tag-16:{ title="from Release 20.0.0 (OO-8374)" }](https://track.frentix.com/issue/OO-8374){:target="_blank"} {: #people_who}

The button "People" in the Coaching Tool shows the list of the people you coach. The section [Who sees which button?](Coaching/index.md#visibility) shows with which roles you see the button.

  * The list shows the participants from all coached courses. The [assessment tool](../learningresources/Assessment_tool_overview/index.md) of a course, in contrast, only shows the participants of this course.
  * Coaches only see the participants they coach.
  * The people you coach are grouped by the roles you have in relation to the person. Depending on your roles, you call up presorted lists with the scope buttons, in this order [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946){:target="_blank"}:
    * "Participants": the participants of the courses in which you are coach, owner or master coach
    * "As principal"
    * "As line manager"
    * "As education manager"
    * "As" with the name of each own role in which people are assigned to you, for example As "Mentor"
  * If you only have one of these roles, the scope buttons are absent and the list directly shows the people of this role.


!!! info "Note on the roles line manager and education manager"

    These roles are only displayed in the Coaching Tool if system administrators have activated the [Module Organisations](../../manual_admin/administration/Modules_Organisations.md) in the system administration.



!!! info "Note on other person relations"

    If people are assigned to you via [own roles and relations](../../manual_user/basic_concepts/Assign_Roles.md#role_assignment_relations), these also appear here as a separate, pre-grouped list.


[To the top of the page ^](#people)

---


## WHAT does the list show? [:octicons-tag-16:{ title="from Release 20.0.3 (OO-8591)" }](https://track.frentix.com/issue/OO-8591){:target="_blank"} {: #people_what}

You can define the displayed columns yourself by clicking on the gear icon at the top right above the list. The available columns may vary depending on the selected role.

With the search field above the list, you narrow down the people by name and further account details. Separate several search terms with a space or a comma; a person appears when all terms apply to them. The asterisk `*` stands for any number of characters, for example `Mei*` for all names beginning with "Mei". The wildcard behaves in the same way as in the [course search of the Coaching Tool](Coaching_Courses.md#courses_search) [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9630)" }](https://track.frentix.com/issue/OO-9630){:target="_blank"}.

* **Status**
* **Username**
* **Last name, First name**<br>Clicking on the username, last name or first name of a person leads to the overview of all courses of this participant. This gives you access, for each course of the person, to their evidence of achievement, to the assessment tool of the course and, if "Event & absence management" is switched on in the course, to the events. The search field above this course list also knows the asterisk `*` as a wildcard.
* **E-mail**
* **Gender**
* **Birth date**
* **Organisation**<br> Only if the module Organisations is activated: Which organisation unit does the person belong to? _(This information is particularly interesting for education managers.)_
* **Courses**<br> In how many of the courses you coach is a user a member?
* **Not visited**<br> In how many of the courses you coach is a user a member but has never visited the course?
* **Last visit**<br> How many days ago was the last visit to one of the courses you coach?
* **ø Progress**<br> Average across all courses you coach
* **Success status**
    * "Passed"/"Not passed"/"Undefined" in graphic depiction
    * "Passed"/"Not passed"/"Undefined" in numbers
* **Certificates**<br> Number of certificates received / Number of possible certificates
* **Further actions** _(icon with 3 dots)_<br>
    * Contact (by e-mail)

!!! tip "Exact numbers for the success status"

    Hover the mouse over the graphic bar in the "Success status" column. A tooltip shows the exact numbers with their share in percent, for example "Passed: 12 (60%) | Not passed: 3 (15%) | Undefined: 5 (25%)" [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9229)" }](https://track.frentix.com/issue/OO-9229){:target="_blank"}.

[To the top of the page ^](#people)

---


## Contacting coached people [:octicons-tag-16:{ title="from Release 20.0.3 (OO-8591)" }](https://track.frentix.com/issue/OO-8591){:target="_blank"} {: #contact}

To send an e-mail to a specific person, click on the 3 dots at the end of their row and select "Contact".

To write an e-mail to several people, select the relevant people in the first column. A "Contact" button then appears above the list.

![Marked: button Contact with the note 2 selected entries above the list; highlighted are the two checked people and the entry Contact in the row menu](assets/coaching_people_contact_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

[To the top of the page ^](#people)

---

## The detail view of a person {: #person_detail_view}

If you want to know how far a coached person has got in their courses, when they attend a course or since when they have been booked into a course, you find the answer in their detail view. You open the detail view in the people list by clicking on the name or the username of the person. How the detail view is structured depends on the scope button under which you opened the person.

If you have a coached person in front of you elsewhere in OpenOlat, for example in the expanded row of a person in the [members management](../learningresources/Members_management.md#member_details) or at the top of the assessment of a single person in the assessment tool of a course, you open their detail view from there with one click. Next to the name of the person there are small buttons, for example for the visiting card and for an e-mail. The button with the Coaching icon, a person in front of a blackboard, has no label; if you point at it with the mouse, "Open in Coaching" appears. One click opens the detail view under the scope button ["Participants"](#person_detail_view_coach) in a new browser tab, and your previous view stays open. [:octicons-tag-16:{ title="from Release 21.2 (OO-9951)" }](https://track.frentix.com/issue/OO-9951){:target="_blank"}

You see the button for a person who is a participant in at least one course in which one of these conditions applies to you:

* **Owner**: You are an owner of the course, and the course has the status "Preparation", "Review", "Access for coach", "Published" or "Finished".
* **Coach**: You are a coach where the person is a participant: in the course itself, in the same group of the course or in the same implementation. The course has the status "Access for coach", "Published" or "Finished".
* **Master coach**: You are a [master coach](Course_Planner/index.md#roles_rights) in an implementation of the Course Planner in which the person is a participant, and the administration has switched on the Course Planner. The same statuses apply to the course as for coaches.

Owners see and set the status of a course in the course toolbar, see [Publish course](../learningresources/General_Information/index.md#stage4).

A course in preparation therefore only counts for owners. The button depends only on ownership, coaching and the role master coach; responsibilities as line manager, as education manager or in an own role do not count for it. The button is missing for yourself, and also in the detail view in Coaching, because you are already there. In addition, "Coaching" must be in your main navigation, see [When is the Coaching Tool available?](Coaching/index.md#availability)

![Check path for the button Open in Coaching: not yourself, Coaching in the navigation, one of the three conditions ownership, coaching or master coach](assets/coaching_people_open_in_coaching_v1_de.svg){ class="shadow lightbox" title="When the button Open in Coaching appears · 2026.12.10" }

### Under "Participants" [:octicons-tag-16:{ title="from Release 20.1.2 (OO-8775)" }](https://track.frentix.com/issue/OO-8775){:target="_blank"} {: #person_detail_view_coach}

If you coach a person in your courses as coach, owner or master coach, the detail view mainly shows you their courses, so that you can jump from there directly to the evidence of achievement and the assessment tool of a course. There are no tabs in this view. If the Course Planner module is switched on, the switches "All courses" and "Educational products" appear below the details of the person; "Educational products" shows the implementations of the person. Under this scope, you also see implementations in preparation there in a separate tab "Preparation", and the columns "Progress" and "Timetable" always appear.

Under this scope, you find the events and absences of the people you coach in the tool [Coaching - Events and Absences](Coaching_Events_Absences.md). It shows the events of all the courses you coach, not those of a single person.

### Under "As line manager", "As education manager" and own roles [:octicons-tag-16:{ title="from Release 20.0.4 (OO-8687)" }](https://track.frentix.com/issue/OO-8687){:target="_blank"} {: #person_detail_view_tabs}

If you are responsible for a person as line manager, as education manager or in an [own role](../../manual_user/basic_concepts/Assign_Roles.md#role_assignment_relations), the detail view arranges all information about the person by topic in tabs. This way you find the learning progress, events and bookings of the person without switching to the individual courses. Each tab only appears if system administrators have granted your role the corresponding right; the rights are shown in the section [Observational tasks](#linemanager_educationmanager_observe). The tabs are located below the details of the person in the following order.

![The tabs from Courses to Account are arranged in a bar below the details of the person.](assets/coaching_people_detail_tabs_v1_en.png){ class="shadow lightbox" title="Detail view of a person in Coaching" }

#### Courses {: #tab_courses}

Here you see how far the person has got in their courses. Depending on the rights of your role, the list shows progress, passed and score and, if the module Events and Absences is switched on, the number of units and absences per course. The tab shows the learning progress, not the schedule: when an event takes place is shown in the tab "Events & Absences", when the person was booked in is shown in the tab "Bookings". If the Course Planner module is switched on, you switch to the implementations of the person with the switch "Educational products", see [The educational products of a person](#linemanager_educationmanager_products). The prerequisite for the tab is the right "View courses and CPL products".

### Events & Absences {: #tab_lectures}

Here you see when the person attends a course. The first list shows the planned and the attended units per course (columns "Units" and "Attended") as well as the absences. If you click on a course, you see the individual events with "Date", "From", "To", "Event" and "Teachers". This is the only place in the detail view that shows the date and time of an event.

The prerequisites are the activated [Module Events / Absences](../../manual_admin/administration/Modules_Events_and_Absences.md) and the right "View events and absences". As a line manager or education manager, you moreover only see courses that are assigned to an organisation unit in which you hold this role. The right alone is therefore not sufficient. This is the most frequent cause of an empty list although the right is set.

![Individual events of a course with Date, From and To, after clicking on the course.](assets/coaching_people_lectures_detail_v1_en.png){ class="shadow lightbox" title="Tab Events & Absences of a person" }

!!! tip "Why is a course missing under Events & Absences?"

    Check the causes in this order. The first one takes effect before all others.

    1. The [Event & absence management](../learningresources/Course_Settings_Execution.md#lecture_enabled) is switched off in the course. Then the course is missing, even if right, role and organisation unit are correct.
    2. No [events have been recorded](../learningresources/Events_and_absences.md) for the course.
    3. The course does not belong to any organisation unit in which you are line manager or education manager.
    4. The course has neither the status "Published" nor the status "Finished".
    5. The person is not a participant in the course.

#### Efficiency statements {: #tab_statements}

Here you see the evidence of achievement of the person, i.e. per course their results from the assessable course elements with points and status. The prerequisite is the right "View evidence of achievement".

#### Certificates {: #tab_certificates}

Here you see which certificates the person has received. The tab appears with the same right as the tab "Efficiency statements".

#### Badges {: #tab_badges}

Here you see which badges the person has received. The prerequisite is the right "View badges".

### Credit points [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"} {: #tab_credit_points}

Here you see how many credit points the person has in each credit point system and which bookings they come from. The tab shows the same view as the page [My credit points](../personal_menu/Credit_Points.md) of the person: per credit point system the tile "Credit point balance", for a credit point system with a validity period additionally the tile "Next credit point expiry", and below it the table "Transactions".

![Tab Credit points between Badges and Bookings, below it the credit point balance and transactions of a coached person, without buttons for booking](assets/coaching_people_detail_credit_points_v1_en.png){ class="shadow lightbox" title="Tab Credit points of a person in Coaching · 2026.10.26" }

The tab is read-only. The buttons "Add credit points" and "Remove credit points" are missing, and the menu of a transaction only contains "Transaction detail". Administrators can credit, remove or cancel credit points in the user management. If a credit point system is restricted to organisations, you only see it if you belong to one of these organisations yourself.

The prerequisites are the activated [credit points module](../../manual_admin/administration/e-Assessment_Credit_Points.md) and the right "View credit points", which system administrators set [on the organisation](../../manual_admin/administration/Modules_Organisations.md#edit_linemanager) or on an [own role](../../manual_user/basic_concepts/Assign_Roles.md#role_assignment_relations). By default, the right is off. If one of the two prerequisites is missing, the tab is missing completely, without a notice.

### Bookings {: #tab_bookings}

Here you see when and via which offer the person booked a course or an implementation and how far each booking has got, also for canceled bookings. The list of booking orders shows per booking the "Booking number", the "Status", the "Offer type", the "Offer", the "Content", the "Order date" and the "Price". What the statuses mean is described in [Offer types: Status of booking orders](../learningresources/Offer_Types.md#order_status). The list is read-only. The prerequisites are the activated [Module Catalog](../../manual_admin/administration/Modules_Catalog_2.0.md) and the right "View bookings", which system administrators grant your role (see [Requirements](#linemanager_educationmanager_conditions)).

Depending on the configuration, switches appear above the list. The first one, "Booking orders", shows the list of booking orders; in addition:

* "Pending memberships" shows the memberships of the person that are waiting for a confirmation, see [Confirm pending memberships](#linemanager_educationmanager_confirm_membership). The switch appears if you additionally hold the right "Pending course booking orders" and the Course Planner module and the offer type "Invoice" are switched on.
* "Pre-orders" shows the pre-orders of the person: bookings entered before the person had an account, which OpenOlat carries out as soon as they log in via Shibboleth or the self-registration. The switch appears if system administrators have switched on the offer type "Automatic booking" in the [Core functions under Access control](../../manual_admin/administration/Core_functions/index.md#access_control).

#### Groups {: #tab_groups}

Here you see in which groups the person is a member. The prerequisite is the right "View groups".

### Calendar [:octicons-tag-16:{ title="from Release 15.3 (OO-4683)" }](https://track.frentix.com/issue/OO-4683){:target="_blank"} {: #tab_calendar}

Here you see at a glance when the person is scheduled. The calendar combines their personal calendar, the course calendars of the courses in which they are a participant, and the calendars of their groups with the tool Calendar. Which of these appear depends on which calendars system administrators have switched on in the [Core functions](../../manual_admin/administration/Core_functions/index.md#calendar_administration). An event from the event and absence management only appears if it is linked to a course and the course synchronises its events with the course calendar. The prerequisite for the tab is the right "View course calendar".

!!! tip "Why is a course missing in the calendar?"

    Check the causes in this order.

    1. No events have been recorded for the course.
    2. The event has been recorded in the Course Planner on an implementation without a linked course. Such events do not appear in any calendar.
    3. The option [Synchronize course calendar](../learningresources/Course_Settings_Execution.md#course_calendar_sync) is switched off in the course.
    4. The person has a pending membership and is not yet a participant in the course.
    5. The course has neither the status "Access for coach" nor "Published" nor "Finished".

    It is not due to your authorisation. The calendar shows the courses of the person regardless of the organisation unit they belong to.

The tabs "Events & Absences" and "Calendar" can show different things for the same course, because they do not check the same conditions. "Events & Absences" requires the status "Published" or "Finished" and, for line managers and education managers, the matching organisation unit. The calendar is content with the status "Access for coach" and does not ask for the organisation unit. In addition, the calendar does not follow the setting "Event & absence management" in the course: if it is switched off, the course is missing under "Events & Absences", while its events can still appear in the calendar.

#### Profile {: #tab_profile}

Here you see the profile details of the person. With the right "View profile", the tab is read-only; with the right "Edit profile", you can also edit the details. If the person has additional roles, the tab remains read-only, see [Extended people view](#linemanager_educationmanager_extended_view).

#### Account {: #tab_account}

Here you see when the account of the person was created and when they last logged in, and you can change the status of the account, for example to deactivate it. The prerequisite is the right "Deactivate accounts".

[To the top of the page ^](#people)

---

## Coaching tasks as line manager / education manager [:octicons-tag-16:{ title="from Release 20.0.0 (OO-7839)" }](https://track.frentix.com/issue/OO-7839){:target="_blank"} {: #linemanager_educationmanager}

Line managers and education managers find an additional button under People in the Coaching Tool, under which they find all people they are responsible for in their role.

![Marked scope button As line manager next to Participants; for education managers, the button As education manager appears in the same place](assets/coaching_people_line_manager1_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

### Extended people view [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9168)" }](https://track.frentix.com/issue/OO-9168){:target="_blank"} {: #linemanager_educationmanager_extended_view}

In the people list under the scope "As line manager" or "As education manager", all users of the organisation are displayed, by default including its sub-organisations, regardless of their role. People with the role Guest or Invitee are excluded.

If a person has further roles besides the author role, an info message with an icon appears in the detail view: "Due to additional organisational roles, administration is restricted for this person." In this case:

* The tabs "Profile" and "Account" are read-only.
* The action "Reset password" is not available.

[To the top of the page ^](#people)

---


### Requirements {: #linemanager_educationmanager_conditions}

You see the additional scope button "As line manager" or "As education manager" if requirements 1 and 2 are met. What you can see and do under the button is determined by requirement 3.

**Requirement 1:**
The module "Organisations" must be activated in the system administration.<br> `Administration > Modules > Organisations`

**Requirement 2:**
The role must be assigned to you yourself. Administrators do this in the user management:<br> `User management > Select person > Tab Roles`

**Requirement 3:**
System administrators grant your role the rights you need in the system administration. Without a right, the corresponding tab or button is missing. To confirm pending memberships, your role needs the right "View bookings" and the right "Pending course booking orders" indented below it. The second can only be set once the first is set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Options "View bookings" and "Pending course booking orders"`<br>
What each right does is described in [Module Organisations: The rights in detail](../../manual_admin/administration/Modules_Organisations.md#rights_linemanager).

---

### Create account for employees [:octicons-tag-16:{ title="from Release 20.0.1 (OO-8491)" }](https://track.frentix.com/issue/OO-8491){:target="_blank"} {: #linemanager_educationmanager_create_account}

As a line manager or education manager, you will find the button "Create account" at the top right of the Coaching Tool. It opens a form for entering the necessary details to add people not yet registered to OpenOlat.

Whether this button is available is defined in the system administration. The option "Create accounts" is indented below "Edit profile", which is indented below "View profile". It can only be set once both of these rights are set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Option "Create accounts"`

An account created by line managers or education managers automatically contains an assignment of the newly registered person to the organisation unit of the line manager or education manager.

![Marked button Create account at the top right; the scope As line manager is selected, with the filter tabs All, Relevant, Without courses and To be confirmed](assets/coaching_people_line_manager2_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

---

### Book participants on behalf of someone {: #linemanager_educationmanager_book_participants}

If you, as a line manager or education manager, want to book a person already registered in OpenOlat into an implementation, select the person in the Coaching Tool and click the button "Book on behalf of". There you select the implementation in which the person should participate. Only implementations are available for selection, no courses or other learning resources. Offers with PayPal or PayPal Checkout do not appear there.

Whether this button is available is defined in the system administration. The option "Create booking on behalf of" is indented below "View bookings" and can only be set once "View bookings" is set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Option "Create booking on behalf of"`

People with an [own role](../../manual_user/basic_concepts/Assign_Roles.md#role_assignment_relations) also see the button if the same right is assigned to the role.

If the offer uses forms, OpenOlat guides you through the [booking wizard](catalog2.0_angebote.md#offer_booking_wizard). You fill in the forms on behalf of the person. The answers belong to the booking order of the booked person, not to yours. [:octicons-tag-16:{ title="from Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"}

![Marked button Book on behalf of at the right above the tabs of the detail view of a coached person](assets/coaching_people_line_manager3_v2_en.png){ class="shadow lightbox" title="Detail view of a person in Coaching · 2026.10.26" }


**Example 1:**<br>
A new employee is to complete several introductory courses next month.

**Example 2:**<br>
Your employees are required to take safety or compliance courses. As you are responsible as line manager or education manager, you book all persons yourself.


---

### Confirm pending memberships [:octicons-tag-16:{ title="from Release 20.1.5 (OO-8892)" }](https://track.frentix.com/issue/OO-8892){:target="_blank"} {: #linemanager_educationmanager_confirm_membership}

Line managers and education managers often decide whether learners can participate in a training measure. With the necessary rights (see [Requirements](#linemanager_educationmanager_conditions)), they accept or decline pending memberships in Coaching.

To do this, select the relevant person in the Coaching Tool. If the person has a pending membership, their detail view shows a notice with the link "Go to confirmation". It opens the list "Pending memberships" in the tab "Bookings". A click on the plus symbol at the beginning of a row expands the details of the membership.

At the top right of the expanded details, you decide on the membership with the buttons "Accept" and "Decline".

Alternatively, use the link in the notification. If the Course Planner module and the offer type "Invoice" are switched on and you have the right "Pending course booking orders", the button "Pending memberships" in the group "Oversight" of the Coaching entry page additionally leads to a list of all open memberships; its search field knows the asterisk `*` as a wildcard.

![Path to the decision on a pending membership: link Go to confirmation in the notice, tab Bookings with the list Pending memberships and the buttons Accept and Decline in the expanded row, all marked](assets/coaching_people_line_manager4_v2_en.png){ class="shadow lightbox" title="Tab Bookings of a person in Coaching · 2026.10.26" }

!!! info "How do pending memberships arise?"

    Coaching shows pending memberships in implementations that were booked via an offer for which the option "With confirmation" is selected under "Membership". The booking was made either by the person in the catalog, by you with "Book on behalf of", or by someone in the Course Planner who selected such an offer in the step "Booking order" when adding the person.

    If someone adds the person in the Course Planner with "Without booking order" and selects the option "With confirmation" in the step "Membership", the membership is pending. However, it appears in Coaching neither in the notice nor in the list, because there is no booking order for it.

    More about that: [Confirmation of the membership in the Course Planner >](../../manual_user/area_modules/Course_Planner_Implementations.md#confirm_membership)

---


### Observational tasks {: #linemanager_educationmanager_observe}

If you are a line manager or education manager, you can inform yourself about the learning progress within your organisation unit in the Coaching Tool at any time. Automatic notification about all certificates received is also possible.

As a line manager or education manager, you generally receive read access. In the courses, the coaches and course owners edit.

**Examples:**<br>

* You can see who is attending which courses, but you cannot access checklists, tasks etc. within the courses to view the entries of the participants.
* You can view received badges and other performance data, but you cannot award badges yourself.
* You can view absences, but you cannot record them yourself. The course owners and coaches do this. You do create absence reports yourself, provided your organisation has the right for it, see [Coaching - Reports](Coaching_Reports/index.md#booking_absence_templates).
* You can view the credit point balance and the transactions of a person, but you cannot credit, remove or cancel credit points. This way you see, for example, whether someone has collected enough credit points for the recertification in a certification program. [:octicons-tag-16:{ title="from Release 21.1 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"}

In the detail view of a person, you find this information in separate tabs: the courses attended in the tab [Courses](#tab_courses), the badges received in the tab [Badges](#tab_badges), the absences in the tab [Events & Absences](#tab_lectures) and the credit points in the tab [Credit points](#tab_credit_points). Which tab belongs to which right is described in the [detail view of a person](#person_detail_view_tabs) for each tab.

If you, as a line manager or education manager, want certain rights, you can have them set up by system administrators. The screenshot below shows which options system administrators can set in the tab "Line manager" of an organisation. (The same options exist for education managers.)

![Rights of the role Line manager as a checkbox list, from View courses and CPL products to View "Reset password" action, all set](assets/coaching_people_line_manager5_v2_en.png){ class="shadow lightbox" title="Tab Line manager of an organisation · 2026.10.26" }

What each of these rights does is described in the administration manual under [Module Organisations: Line managers](../../manual_admin/administration/Modules_Organisations.md#edit_linemanager).

### The educational products of a person [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"} {: #linemanager_educationmanager_products}

Open a person and switch to "Educational products". The list shows the implementations of this person. It follows the same logic as the list under [Coaching - Educational products](../area_modules/Coaching_Educational_Products.md#filter), but offers fewer filters and columns:

* The filter tabs available are "All", "Relevant" and "Finished". "Relevant" is preselected.
* The tabs "Favourites" and "Preparation" do not exist here. Only coaches and course owners see implementations in preparation.
* There is no column "Status". Cancelled implementations appear in the tab "Finished", but cannot be filtered out separately there.
* The columns "Progress" and "Timetable" only appear if system administrators granted your role the corresponding rights.

[To the top of the page ^](#people)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment tool - overview >](../learningresources/Assessment_tool_overview/index.md)<br>
[Module Organisations >](../../manual_admin/administration/Modules_Organisations.md)<br>
[Roles and Rights: Assign roles >](../../manual_user/basic_concepts/Assign_Roles.md)<br>
[Coaching: Courses >](../../manual_user/area_modules/Coaching_Courses.md)<br>
[Members management >](../learningresources/Members_management.md)<br>
[Course Planner: Overview >](Course_Planner/index.md)<br>
[General Information on courses >](../learningresources/General_Information/index.md)<br>
[Coaching - Overview >](Coaching/index.md)<br>
[Coaching: Events / Absences >](../area_modules/Coaching_Events_Absences.md)<br>
[Module Events / Absences >](../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Course Settings - Tab Execution >](../learningresources/Course_Settings_Execution.md)<br>
[Events and absences >](../learningresources/Events_and_absences.md)<br>
[Personal achievements/successes: Credit points >](../personal_menu/Credit_Points.md)<br>
[e-Assessment Administration: Credit points >](../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[Offer types >](../learningresources/Offer_Types.md)<br>
[Module Catalog >](../../manual_admin/administration/Modules_Catalog_2.0.md)<br>
[Core functions: Overview >](../../manual_admin/administration/Core_functions/index.md)<br>
[Catalog 2.0 - Offers >](../area_modules/catalog2.0_angebote.md)<br>
[Course Planner: Implementations >](../../manual_user/area_modules/Course_Planner_Implementations.md)<br>
[Coaching: Reports >](../../manual_user/area_modules/Coaching_Reports/index.md)<br>
[Coaching: Educational products >](../area_modules/Coaching_Educational_Products.md)

**Further reading**<br>
[Coaching: Assessment orders >](../area_modules/Coaching_Assessment_Orders.md)<br>
[Coaching: Groups >](../../manual_user/area_modules/Coaching_Groups.md)<br>
[Coaching: Order management >](../../manual_user/area_modules/Coaching_Order_Management.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)

[To the top of the page ^](#people)
