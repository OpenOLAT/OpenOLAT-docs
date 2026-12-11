# Course Planner: Implementations [:octicons-tag-16:{ title="from Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #implementations}

![The Implementations button in the group Products & implementations on the Course Planner entry page leads to the list of all implementations](assets/course_planner_implementations_v7_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }

## What is an implementation? {: #definition}

You carry out a product that consists of one or more courses several times. Each implementation takes place at its own time, and different participants take part in each one.

You assign one or more courses to each implementation. A course that several implementations use exists only once.

If a course is to be used several times and always in the same way, create it as a template. OpenOlat then creates a course from the template for each implementation (instantiation). You can also schedule the instantiation automatically for a point in time, for example a few days before an implementation starts. Until then, the owners of the template still work on the course, while you already prepare the organizational aspects of the implementation (events, catalog offer) in the Course Planner.

As a rule, all implementations of a product use the same courses. You can also adapt the content per implementation, though.

What an implementation may contain is defined by its element type. You choose the type when you create the implementation. System administrators define the types in the system administration: `Administration > Modules > Course Planner > Tab "Element types"`. They name a type freely. Your OpenOlat instance may therefore show other type names than the image below.

An implementation of type Single course consists of exactly one course, without further elements below it. For participants, it looks like a course: its info page shows the box "My course", see [Which info page participants see](#participant_info_page). Whether an implementation is of type Single course does not depend on the name of its type but on two settings that every element type has: "Subelements" is set to "No" (standalone, with no subelements), and "Content" is set to "Single course" (only one course). The table of element types shows both values in the columns of the same name.

![Only the element type in the last row has the value "No" in the column "Subelements" and the value "Single course" in the column "Content"](assets/course_planner_implementations_element_types_v1_en.png){ class="shadow lightbox" title="Element types tab in the Course Planner module · 2026.10.09" }

### Which info page participants see {: #participant_info_page}

Participants do not know the element type of an implementation. They see one of two boxes on the right of the info page. The table shows when which box appears and which button for leaving it contains:

| Box on the right | Appears on the info page | Button for leaving | Where participants open the info page |
|---|---|---|---|
| "My course" | of a course or of an implementation of type Single course | Participants who are not members of the course via an implementation: [Leave course](../learningresources/General_Functions_Infopage.md#leave_course), if the course allows it. Participants of an implementation of type Single course: [Cancel booking](../learningresources/General_Functions_Infopage.md#cancel_booking), if the offer allows it. Participants of another implementation that uses the course: none; they open the implementation in the catalog or under "Educational products". | in the catalog or under `Courses > Active` via "Learn more", in the course via the link "Info page" in the toolbar. If a course belongs to an implementation of type Single course and to no other element in the Course Planner, the last two ways open the info page of the implementation. |
| "My educational product" | of an implementation that is not of type Single course, only if participants can cancel | [Cancel booking](../learningresources/General_Functions_Infopage.md#cancel_booking), if the offer allows it | in the catalog, under `Courses > Educational products` or in the scope with the name of the implementation under `Courses`, each via "Learn more" |

What participants do on the info page is described in [General functions: Info page](../learningresources/General_Functions_Infopage.md#get_started_my_course).

[To the top of the page ^](#implementations)

---


## The list of implementations {: #listing}

If you have selected the button "Implementations" on the entry page of the Course Planner, you are taken to a list of the implementations of all products. The "Product" column shows which product an implementation belongs to.

The list opens with the "Relevant" tab. The "Pending memberships" tab shows the implementations with pending memberships, the tabs "Preparation", "Provisional", "Confirmed", "Cancelled" and "Finished" one status each and the "All" tab the whole list. Use filters such as "Product", "Type", "Execution period" or "Occupancy status" to narrow down the selection further.

![Opened Occupancy status filter with the values Number not specified, Minimum number not reached, Minimum number reached, Free seats available, Fully booked and Overbooked](assets/course_planner_implementations_list_v2_en.png){ class="shadow lightbox" title="Implementations page in the Course Planner · 2026.09.30" }

Administrators and course planners, as well as product owners in their own products, can create, edit and delete implementations. Principals only see the implementations read-only. The complete overview is shown in the [rights matrix](Course_Planner/index.md#rights_matrix) of the Course Planner.

Depending on your rights, the menu of the 3 dots at the end of a row offers actions such as "Copy element", "Members management", "Export" and "Delete". How the export works is described in [Course Planner: Import / Export](Course_Planner_Import_Export/index.md#export_entry_points).

You save frequently used filter combinations with "Save filter" as your own preset and reuse them. [:octicons-tag-16:{ title="from Release 20.3 (OO-9223)" }](https://track.frentix.com/issue/OO-9223){:target="_blank"}

![The menu of the three dots to the right of the filters contains the Save filter action, which keeps a filter combination as your own preset](assets/course_planner_implementations_list_filter_v2_en.png){ class="shadow lightbox" title="Implementations page in the Course Planner · 2026.10.09" }

Via "Displayed columns" you additionally show the columns "Subjects" and "Subject paths", which are hidden by default, between the columns "Status" and "Calendar". System administrators maintain the subjects themselves in the system administration under `Administration > Modules > Taxonomy`. [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9392)" }](https://track.frentix.com/issue/OO-9392){:target="_blank"}

### Bulk action "Change type" [:octicons-tag-16:{ title="from Release 21.0 (OO-9583)" }](https://track.frentix.com/issue/OO-9583){:target="_blank"} {: #change_type}

By activating the checkbox in the first column you select several implementations. The action "Change type" then appears above the table, next to the bulk actions "Create to-dos", "Export" and "Delete". In the dialog you choose the new element type and confirm with "Change type". Only types that fit the selected elements are offered.

The same action is available in the search of the Course Planner and in the "Structure" tab of an implementation.

![Three selected implementations with the "Change type" action displayed and the dialog for choosing the new element type](assets/course_planner_implementations_change_type_v1_en.png){ class="shadow lightbox" title="Change type dialog on the Implementations page" }


[To the top of the page ^](#implementations)

---

## Navigation in the implementations [:octicons-tag-16:{ title="from Release 20.0 (OO-8128)" }](https://track.frentix.com/issue/OO-8128){:target="_blank"} {: #navigation}

Once you have opened an implementation in the list, you move within it and to its neighbours as follows:

- **Go to…**: With the button at the top right you jump to an element within the implementation.

- **Arrows**: With the four buttons with arrows at the top right you switch. The two outer ones lead to the previous or next implementation, the two inner ones to the previous or next element within the implementation. When you point at an arrow, its label appears, for example "Next implementation" or "Next element".

- **Tabs**: In the tabs you configure the implementation.

- **Headings**: A click on the heading of a widget leads directly to the corresponding tab.

![The Go to… button, four buttons with arrows for switching between elements and implementations, the tabs from Overview to Reports and the widget headings as jump targets](assets/course_planner_implementations_navigation_v3_en.png){ class="shadow lightbox" title="Header of an opened implementation · 2026.10.02" }


[To the top of the page ^](#implementations)

---



### Tab Overview [:octicons-tag-16:{ title="from Release 20.2 (OO-8953)" }](https://track.frentix.com/issue/OO-8953){:target="_blank"} {: #tab_overview}

When you open an implementation, the "Overview" tab shows you at a glance how things stand with the members, events, course content, to-dos and catalog offers of this implementation. From every widget you go directly to the corresponding tab.

The "Events" widget only appears if the module "Events and absences" is active system-wide, switched on in the system administration under `Administration > Modules > Events / Absences`. When the "Content" and "Catalog" widgets appear is described under [Content widget](#widget_courses) and [Catalog widget](#widget_offers).

How an overview page is structured and how you arrange the widgets is described centrally: [Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md)

![Overview tab of an implementation with the widgets Members, Events, Content, To-do and Catalog, which show the state of the implementation at a glance](assets/course_planner_implementations_tab_overview_v5_en.png){ class="shadow lightbox" title="Overview tab of an implementation · 2026.12.11" }

### Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

The widget "Events" shows the events of the current week from the selected day onwards, from today when it opens, limited to this implementation and its subordinate elements. It only appears if the module "Events and absences" is active system-wide.

The week bar runs from Monday to Sunday, a dot below the day figure marks the days with events. A click on a day sets the starting point of the list, a click on a row opens the event. If no event is left until Sunday, the note "No events until the end of the week" appears with the buttons "Previous event" and "Next event". You find the complete description of the widget under [Course Planner: Dashboard](Course_Planner_Dashboard.md#widget_events).

Use the button "Show all" to go directly to the tab "Events" of this implementation.

### Member widget [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9243)" }](https://track.frentix.com/issue/OO-9243){:target="_blank"} {: #widget_members}

The "Members" widget shows at a glance how full the implementation is, whether the minimum has been reached, who still has to be confirmed and who looks after the implementation. If you allocate seats, you see whether there is something to do without switching to the "Members" tab. [:octicons-tag-16:{ title="from Release 21.2 (OO-10052)" }](https://track.frentix.com/issue/OO-10052){:target="_blank"}

![The Members widget shows 8 of 12 seats taken with the occupancy bar, one row each for active and pending participants and the other roles, and the button 2 to confirm](assets/course_planner_implementations_widget_members2_v4_en.png){ class="shadow lightbox" title="Members widget in the Overview tab · 2026.12.11" }

At the top you see the key figure "Participants". It counts the active and the pending participants together, that is also the people whose membership still has to be confirmed. They take up a seat as well. If a maximum is set for the implementation, it appears as a fraction, for example "8/12 Participants". Next to it on the right there is exactly one status text, namely the first that applies, in this order:

1. "\<number\> to minimum" with an info icon: this many participants are still missing to reach the minimum. This text also appears without a maximum.
2. "\<number\> overbooked" with a warning icon: there are this many more participants than the implementation has seats.
3. "Fully booked": all seats are taken.
4. "\<number\> seats left" or "1 seat left": this many seats are still free.

Without a maximum, a status text only appears if the minimum has not been reached yet.

If a maximum is set, a bar below the key figure shows the occupancy: active participants in green, pending participants in yellow, free seats stay empty. As long as the minimum has not been reached, a line marks where it lies. If the implementation is overbooked, the excess appears as a red section behind a red line at the maximum. From the bar you can read how far the implementation still is from the minimum and how many seats are only taken by pending memberships. These seats can still become free if a membership is not confirmed.

![Four states of the occupancy bar with the status text shown for each: to minimum, seats left, Fully booked and overbooked](assets/course_planner_implementations_widget_members_occupancy_v1_en.svg){ class="shadow lightbox" title="Occupancy bar and status text in the Members widget · 2026.12.10" }

You set the minimum and maximum in the settings of the implementation in the field "Number of participants", with one input each for "Min." and "Max.", see [Execution in the settings](#tab_settings_execution). The field only exists for the implementation itself, not for its subordinate elements.

Below, the widget lists the people by role, one row per role with the number: "Active participants", "Pending participants", "Coaches", "Master coaches", "Course owners" and "Element owners". Each row shows up to 5 profile pictures, "+\<number\>" sums up the further people, from 100 further people "99+". A check mark identifies the active participants, an hourglass the pending participants. The widget only counts people with a role in the implementation itself. Someone who is, for example, a coach only in a subordinate element does not appear in the widget.

The row "Active participants" is always in the list, with a grey icon at 0. The roles "Coaches", "Master coaches", "Course owners" and "Element owners" only appear with at least one person. The row "Pending participants" appears as soon as there are pending participants or the implementation has an offer in which the option "With confirmation" is selected under "Membership", see [Confirmation of membership](#confirm_membership); in the second case also with 0 and a grey icon. If the implementation has neither participants nor people in one of the other roles, the widget shows "No members yet" instead of the list, even if there is an offer with confirmation.

A click on a row opens the "Members" tab with exactly this group of people: the pending participants in the "Pending" view, all other rows in the "Active" view, filtered on the role.

If there are pending participants, the button "\<number\> to confirm" appears in the footer. It opens the "Pending" view in the "Members" tab with the people whose membership still has to be confirmed. Who confirms them is described under [Confirmation of membership](#confirm_membership). Use the "Details" button next to it to go directly to the "Members" tab of this implementation. [:octicons-tag-16:{ title="from Release 21.0 (OO-9405)" }](https://track.frentix.com/issue/OO-9405){:target="_blank"}

### Content widget [:octicons-tag-16:{ title="from Release 21.2 (OO-10100)" }](https://track.frentix.com/issue/OO-10100){:target="_blank"} {: #widget_courses}

The "Content" widget shows at a glance whether the implementation already has its courses and which status the courses are in, for example "Preparation" or "Published". At the top you see the key figure "\<number\> Courses" or "1 Course". The image shows an implementation with two courses. You see its type in the header of the implementation below the title, here "Lehrgang".

![The Content widget shows the two courses of an implementation of type Lehrgang, each with its status and execution period](assets/course_planner_implementations_widget_courses_v3_en.png){ class="shadow lightbox" title="Content widget of an implementation of type Lehrgang · 2026.12.11" }

Below, there is one row per course with thumbnail, reference, the kind of course (for example "Learning path"), title, status and execution period. A click on the row opens the course.

An implementation can already be planned and offered in the catalog before its course exists. If an [implementation of type Single course](#definition) works with a [course template](#content_course_templates), OpenOlat creates its course from this template only later, for example when there are enough booking orders. In OpenOlat this step is called "Instantiate". Until then, the widget shows the key figure "0/1 Course": the course has not yet been created from the template. The row below shows the course template with the label "Template" and the button "Instantiate". As soon as the course exists, it shows "1/1 Course". The image shows a second implementation for this case: below its title, the type is "Einzelkurs".

![For an implementation of type Single course without a course, the Content widget shows the course template with the label Template and the button Instantiate](assets/course_planner_implementations_widget_courses_template_v3_en.png){ class="shadow lightbox" title="Content widget of an implementation of type Single course · 2026.12.11" }

The button "Instantiate" opens the dialog "Instantiate course from template". There you set the title, reference and execution period of the new course and confirm with "Instantiate". The existing events are assigned to the new course: afterwards they are in the course under "Events" and still in the ["Events" tab](#tab_events) of the implementation. Administrators, course planners, product owners and element owners see the button. Principals see the row without the button.

If the implementation has no course, the widget shows "No course yet". For an implementation of type Single course without a course and without a course template, it shows "No course or course template yet".

The footer states the number of courses, for an implementation of type Single course as "0 of 1 Course" or "1 of 1 Course". Use the "Details" button to go directly to the ["Content" tab](#tab_content) of this implementation. [:octicons-tag-16:{ title="from Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"}

Everyone who may see the courses of the implementation sees the widget: administrators, course planners, product owners, element owners and principals. If the element type of the implementation does not allow courses, the widget only appears if a course is assigned to it anyway. This happens when system administrators later switch the content of the element type to "No content", under `Administration > Modules > Course Planner > Tab "Element types"`. Neither the bulk action ["Change type"](#change_type) nor the field "Type" in the settings offers a type without courses for an implementation with a course.

### Catalog widget [:octicons-tag-16:{ title="from Release 21.2 (OO-10101)" }](https://track.frentix.com/issue/OO-10101){:target="_blank"} {: #widget_offers}

The "Catalog" widget shows at a glance whether the implementation is bookable in the internal and the external catalog and which offers are running. At the top there is a card for each catalog with the status of the implementation in this catalog. The "Internal catalog" card always appears, the "External catalog" card only if the external catalog (web catalog) is switched on, in the system administration under `Administration > Modules > Catalog > Tab "Settings"`. A card shows one of these statuses:

- "Bookable": at least one offer published in this catalog can be booked now.
- "Not available": no offer in this catalog can be booked now, for example because there is none yet or all offers are "Planned" or "Finished".
- "Fully booked": the maximum under "Number of participants" has been reached, pending memberships included. This status takes precedence over all others.

![The Catalog widget shows that the implementation is bookable in the internal and the external catalog, below it two offers with offer type, status and timing, one of them with a price](assets/course_planner_implementations_widget_offers_v2_en.png){ class="shadow lightbox" title="Catalog widget in the Overview tab · 2026.12.11" }

Below, there is one row per offer. At the top, in grey, you see the internal label of the offer, below it the offer type, for example "Freely available", "Access code" or "Invoice". For offers without booking or for guests, it shows "Offer without booking" or "Offer for guests". The widget only shows the price for offer types with payment, that is "Invoice", "PayPal Checkout" and "PayPal (legacy)", and only if a price has been entered.

On the right of the row you see the status of the offer:

- "Bookable": the offer can be booked now.
- "Planned": the period of the offer has not started yet.
- "Finished": the period of the offer has expired.
- "Not available": the status of the implementation does not match the condition selected in the offer under "Available if".

If the offer has a period, a time indication follows below the status: "Starts in \<number\> days", "Ends in \<number\> days", "Ends today" or "Ended on" with the date. How you create offers, in which catalog they appear and when they are available is described under [Tab Catalog](#tab_catalog) and under [Publish offers](catalog2.0_angebote.md#offer_publish).

If the implementation has no offer yet, the widget shows "No offers available yet". The footer states the number of offers. Use the "Details" button to go directly to the "Catalog" tab of this implementation.

The widget only appears for the implementation itself, not for its subordinate elements. In addition, Catalog V2 and [access control](../../manual_admin/administration/Core_functions/index.md#access_control) must be switched on in the system administration, access control under `Administration > Core configuration > Access control`. The same people see it as the "Catalog" tab: administrators, course planners, product owners and principals.

### To-do widget [:octicons-tag-16:{ title="from Release 21.0 (OO-9422)" }](https://track.frentix.com/issue/OO-9422){:target="_blank"} {: #widget_todos}

The "To-do" widget shows you which tasks are pending in this implementation. The key figures "My to-dos", "Open" and "Overdue" each lead to the matching view of the to-dos. Use the "Show all" button to go to the ["To-dos" tab](Course_Planner_Todos.md#element_tab_todos) of this implementation.

[To the top of the page ^](#implementations)

---


### Tab Structure [:octicons-tag-16:{ title="from Release 20.0 (OO-8634)" }](https://track.frentix.com/issue/OO-8634){:target="_blank"} {: #tab_structure}

A structured implementation shows the "Structure" tab; you select the type when you create the implementation. In the tree structure you edit each element of the implementation or call up information about it.

![The tree structure with the Create menu, the download, the Ref. column with Referenced courses and the icon columns](assets/course_planner_implementations_tab_structure1_v2_en.png){ class="shadow lightbox" title="Structure tab of an implementation · 2026.09.28" }

Tabs by status and filters such as "Status", "Type" and "Execution period" narrow down the elements. With "Open all" and "Close all" below the table you expand or collapse the whole tree structure.

The table in the "Structure" tab offers the following functions:

- **Create**: With the "Create" button, you add further elements directly below the implementation. The menu only offers the element types that the element type of the implementation permits under "Child elements", plus "Create new element". They are defined in the system administration under `Administration > Modules > Course Planner > Tab "Element types"`. The product itself has no structure: it lies in the implementation and passes to a new implementation with "Copy element".
- **Download**: With the download button you download the displayed structure as an Excel file.
- **Ref.**: In this column you display the content that the element references; the detail area is called "Referenced courses".
- **Schedules**: In the column with the calendar icon you will find the schedules of the elements.
- **Absences**: In the next column you will find the absences, provided that "Absences" is switched on for the element, directly in the options of the settings or via the element type.
- **Data collection preview**: If the module "Quality management" and the "Data collections previews" are switched on in the system administration, you can jump to the assigned data collection preview for each element. You find both under: `Administration > Modules > Quality management`.
- **Learning progress**: The column shows the average progress of all participants across all learning path courses of this element. Conventional courses do not provide any data on learning progress.
- **3 dots**: At the end of the row you will find the actions on an element: "Open in a new Tab", "Edit", "Move element", an entry for creating a sub-element, labelled with the element type (for example «Create new sub-element "Modul"»), "Copy element", "Members management" and "Delete".

![The menu of the three dots with all actions on an element, from opening in a new tab to deleting](assets/course_planner_implementations_tab_structure2_v2_en.png){ class="shadow lightbox" title="Menu of the 3 dots in the Structure tab" }

### Move an element [:octicons-tag-16:{ title="from Release 20.3 (OO-8841)" }](https://track.frentix.com/issue/OO-8841){:target="_blank"}

Use the "Move element" action under the 3 dots to open the dialog for moving. The element to be moved is highlighted in colour together with its sub-elements; these rows cannot be chosen as a target.

The dialog shows every possible target position as a radio button. Positions that are not allowed, for example for an incompatible element type, are greyed out and cannot be selected.

After selecting a target position, the following actions appear directly on the element:

* **Above**
* **Below**
* **Sub-element**

A click on "Move element" moves the element.

![The possible target positions as radio buttons with the actions Above, Below and Sub-element, the element to be moved highlighted in colour](assets/course_planner_implementations_move_element_v2_en.png){ class="shadow lightbox" title="Move element dialog" }

[To the top of the page ^](#implementations)

---


### Tab Content {: #tab_content}

The list shows all courses belonging to this implementation with the columns "Type", "Title", "Creator" and "Status", depending on the configuration also "Time period". The "Ref." column gives the number of events of a course; a click on the number lists the events.

If this implementation needs further courses deviating from the original structure, add them with the "Add course" button at the top right.

The "Add course" dialog only offers courses with the usage "Use in Course Planner". Of these, it shows your own courses, courses shared with the organisation of the product or one of its sub-organisations, and courses that you manage through a role in the course's organisation. It opens on the "My courses" tab. You find courses of other owners in the "Search form" tab. If a course is missing, OpenOlat gives no reason. The three conditions and what to do if a course is missing are described here:<br>
[Which courses the "Add course" dialog shows >](../../manual_how-to/course_planner_courses/course_planner_courses.md#add_course_dialog)<br>
[Setting in the courses of the product >](Course_Planner_Products.md#course_settings)

If it is the first course of the implementation, OpenOlat assigns the existing events of the implementation to this course and reports "The course has been successfully added and the existing events have been assigned to the course." In the process, OpenOlat switches on the Event & absence management in the course if it is still switched off.

You remove a single course from this implementation via "Remove" under the 3 dots at the end of its row.<br>
To remove several courses, select them with the checkboxes in the first column. The buttons "Change status" and "Remove" then appear above the list.

![Two selected courses with the Change status and Remove buttons above them, at the top right the Add course button](assets/course_planner_implementations_tab_content_v2_en.png){ class="shadow lightbox" title="Content tab of an implementation · 2026.09.30" }

### Automatically controlled course content [:octicons-tag-16:{ title="from Release 20.0 (OO-8467)" }](https://track.frentix.com/issue/OO-8467){:target="_blank"} {: #content_automation}

If automation rules control the content of this implementation, the "Automation overview" section appears above the list. Only active rules that concern the content are listed. For each rule you see the type of rule, either "Instantiation" or the target status, plus the date of the planned execution and the condition that triggers the execution. Use the "Settings" link to switch directly to the [automation configuration](#tab_settings_automation).

![The Automation overview info box with type, planned execution date and triggering condition per rule as well as the Settings link](assets/course_planner_implementations_tab_content_automation_v1_en.png){ class="shadow lightbox" title="Content tab of an implementation" }

### Course template as course content [:octicons-tag-16:{ title="from Release 20.0 (OO-8424)" }](https://track.frentix.com/issue/OO-8424){:target="_blank"} {: #content_course_templates}

If "Content" is set to "Single course" for the element type of the implementation, you can also add a course template that is only instantiated later. During planning in the Course Planner, the course is thus only announced but not yet added. Only when the implementation actually takes place, for example because there are enough booking orders, is the course created from the template and added to the implementation (instantiation).

A template is recommended for a course that always recurs in the same way.

![The Course template section below the still empty course list, with the Add course template button for a course template that is instantiated later](assets/course_planner_implementations_tab_content_template1_v2_en.png){ class="shadow lightbox" title="Content tab of an implementation · 2026.09.30" }

The "Add course" and "Add course template" buttons become inactive once the number of courses or templates corresponding to the selected implementation type has been added.

#### Creation of course templates {: #create_course_templates}

A course becomes a course template when you select the usage "Template" in its settings:<br>
`Course > Administration > Settings > Tab Share > Section Usage`<br>
A template has no members management of its own, because you add the members per implementation in the Course Planner.

!!! info "Important"

    OpenOlat copies the template. If you change the template later, the copies already created remain unchanged.


[To the top of the page ^](#implementations)

---

### Tab Events [:octicons-tag-16:{ title="from Release 20.0 (OO-8064)" }](https://track.frentix.com/issue/OO-8064){:target="_blank"} {: #tab_events}

In the "Events" tab you see and plan the events of this implementation. The page [Course Planner: Events](Course_Planner_Events.md#events_of_an_implementation) describes this in detail.

- **Tabs and filters**: If there are many events, the tabs "All", "Relevant", "Today", "Upcoming", "Past", "Without teachers", "Pending" and "Closed" as well as the filters above the table help you keep an overview.
- **All levels**: If the element type of the implementation can contain sub-elements, "All levels" also shows the events of the subordinate elements, "This level" only the events of this element.
- **View**: At the top right of the table you switch between table view and timeline.
- **Add event**: With the button you add a new event to the implementation.
- **Details**: A click on the + at the beginning of a row shows the details of the event.
- **Import**: You take over many events from an Excel file. To do this, click on the small arrow next to the "Add event" button.
- **Copy**: With "Copy" in the 3-dot menu of an event or above the list you copy individual events including their rooms, see [Copying events](Course_Planner_Events.md#copy_events). To copy a whole implementation with its events, use "Copy element" instead, see [Copy an implementation](#copy). [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"}

If an event is assigned to a course, OpenOlat switches on the Event & absence management in the course if it is still switched off. Course owners then find the event in the course under `Course > Administration > Events and Absences`, coaches via the "Events" icon in the course toolbar. When OpenOlat does not switch the function on itself is described in [Course Settings - Tab Execution](../learningresources/Course_Settings_Execution.md#lecture_enabled). [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9711)" }](https://track.frentix.com/issue/OO-9711){:target="_blank"}

![The All levels and This level switches above the event list, on the right the Add event button with the arrow for the import](assets/course_planner_implementations_tab_events_v2_en.png){ class="shadow lightbox" title="Events tab · 2026.09.30" }

[To the top of the page ^](#implementations)

---

### Tab Members [:octicons-tag-16:{ title="from Release 20.3 (OO-8514)" }](https://track.frentix.com/issue/OO-8514){:target="_blank"} {: #tab_members}

![A note icon in the member list shows which participant has left a comment on the booking](assets/course_planner_implementations_tab_members_v2_en.png){ class="shadow lightbox" title="Members tab · 2026.09.30" }

Different participants take part in each implementation of a product. Participants therefore become members of a specific implementation, not of individual courses and not of the product. You determine whether they become members of the entire implementation or only of an element below it, see [Tab Structure](#tab_structure).

Above the member list you choose which people the list shows. "Active" shows the current members, "Pending" the people with a pending membership and "Members' history" every change to a membership with its date. "Non-members" shows people whose membership in this implementation has ended, for example because they were removed or their membership was declined or canceled. People with a pending membership are not listed there but under "Pending".

If a person cannot take part after all, you cancel their booking with "Cancel booking" under the 3 dots at the end of their row. The action appears if the person has a booking order, that is only in the implementation itself, and it works regardless of whether the offer allows participants to cancel, see [Offer concepts: Cancellation by the administration](../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation_management).

In the member list, a note icon in the "Participant comment" column shows whether the participant has attached a comment to the booking; the column header also shows only the icon. A click on it opens the comment. The booking orders table in the Catalog tab lists the same information in the "Participant comment" column [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9484)" }](https://track.frentix.com/issue/OO-9484){:target="_blank"}.

The member list also shows you under which number the accounting keeps a person. The "Customer number" column is hidden by default; you show it via "Displayed columns". The column only shows values if the [customer number](../../manual_admin/administration/Modules_Organisations.md#customer_number) is switched on in the Organisations module. If a customer number is recorded for a person, the details of their membership also show the number. [:octicons-tag-16:{ title="from Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}

To check the booking of a person, open the details of their membership in the member list. For participants, the details show their booking orders, that is their bookings through an offer. If the membership is pending and the booking order is neither canceled nor written off, the "Cancel booking" button is also available there. Both only appear if you have opened the implementation itself. Offers only exist for the whole implementation, so it is always the implementation that is booked. A membership in an element below it, in contrast, you assign yourself, without a booking order. If you have opened an element, for example a module, switch to the implementation with [Go to…](#navigation).

If the person booked an offer with [booking order forms](#booking_order_forms), the detail view shows the section "Booking order forms" below the booking orders. The table lists title, reference, step name, booking order, status and submission date for each form. "View form" opens the answers, "Edit form" lets you correct them as long as the form has the status "Open" or "Completed".

![The section Booking order forms below the booking orders, with two completed forms including step name, booking order and submission date](assets/course_planner_implementations_member_details_forms_v1_en.png){ class="shadow lightbox" title="Detail view of a membership in the Members tab · 2026.09.28" }

As members of the product, participants would be present in all implementations of this product. Therefore, a product only takes owners as members, not participants.

!!! info "Member administration in the Course Planner"
    Because you manage the members in the Course Planner in the implementation, the course settings offer the usage "Use in Course Planner":<br>
    `Course > Administration > Settings > Tab Share > Section Usage`

A course with this usage has no member administration of its own. You manage its members exclusively in the implementation in the Course Planner.

### Tab Members > Add members {: #add_members}

To add participants to an implementation as members, use:<br>
`Course Planner > Implementations > "your implementation" > Tab Members > Button "Add participants"`

![The Add participants button at the top right of the member list, which starts the wizard for adding members](assets/course_planner_implementations_add_member_v2_en.png){ class="shadow lightbox" title="Members tab of an implementation · 2026.10.02" }

The wizard leads through the steps "User search", "Booking order", "Membership", "Overview" and "Notification". The "Booking order" step only exists if the implementation has offers.

In the "Booking order" step, you choose the offer through which the participants are added. If this offer uses forms, a separate step follows for each form, labelled with its step name. These steps are located between the steps "Booking order" and "Membership" and appear as soon as you leave the "Booking order" step with "Next". You fill in the forms once, and OpenOlat saves the answers for each selected person with their own booking order. The option "Without booking order" only appears if the implementation is set to [Allowed without booking order](#tab_catalog_settings) in the Catalog tab. With this option, no booking order is created, and no steps for forms follow.

![Two steps for forms between the Booking order and Membership steps](assets/course_planner_implementations_add_member_forms_v2_en.png){ class="shadow lightbox" title="Step of a form in the Add participants wizard · 2026.10.20" }

### Tab Members > Invitation and membership requests [:octicons-tag-16:{ title="from Release 20.3 (OO-9156)" }](https://track.frentix.com/issue/OO-9156){:target="_blank"} {: #invitation_flow}

When participants are assigned to an implementation, they receive a system notification by email depending on the context:

- **Course**: notification with a link to the course area
- **Product**: notification with a link to the course area
- **Group**: notification with a link to the group area

The notification box "Accept membership requests" appears in the course area, in the group area, and directly on the info page of the course or the implementation. Participants can accept or decline the request there. Acceptance is possible equally at all three locations. With "Later", they close the notification box without deciding.

![The notification box Accept membership requests with the actions Details, Accept and Decline](assets/course_planner_implementations_accept_membership_v1_en.png){ class="shadow lightbox" title="Course area of an invited person" }

!!! info "Important"

    Whether confirmation by the invited persons is required depends on the reservation requirement configuration. Details on this can be found in the section on confirming membership below.

For system administrators: [System-wide configuration of the invitation >](../../manual_admin/administration/Modules_Groups.md#accept_membership)

### Tab Members > Confirmation of membership {: #confirm_membership}

If line managers or education managers are to decide on a participation, a booking via an offer is required. In the [offer](../../manual_user/area_modules/catalog2.0_angebote.md) of the implementation, select the option "With confirmation" under "Membership". Anyone booked via this offer receives a pending membership. Line managers and education managers with the necessary rights accept or decline it in Coaching, see [Confirm pending memberships](Coaching_Pending_Memberships.md#linemanager_educationmanager_confirm_membership). This option is not available for payment with PayPal: there the booking is completed immediately with the payment.

If you add participants yourself, the same applies when you select such an offer in the step "Booking order" of the wizard. The step "Membership" then offers no separate choice for confirmation.

If you select the option "Without booking order" in the step "Booking order", you choose between "Standard" and "With confirmation" in the step "Membership". With "Standard", the membership is active immediately. With "With confirmation", you determine under "Confirmation by" whether "Administrative roles" or the "Participant" confirms, and under "Confirmation until" the date by which the confirmation must take place. A pending membership created this way has no booking order. It therefore does not appear in Coaching, and line managers or education managers cannot confirm it there.

![The choice between Standard and With confirmation, plus confirmation by administrative roles and the Confirmation until field](assets/course_planner_implementations_confirm_member_v1_en.png){ class="shadow lightbox" title="Membership step of the Add participants wizard" }


[To the top of the page ^](#implementations)

---


### Tab Catalog [:octicons-tag-16:{ title="from Release 20.0 (OO-8236)" }](https://track.frentix.com/issue/OO-8236){:target="_blank"} {: #tab_catalog}

If an implementation is to be bookable in the catalog, you create an [offer](../../manual_user/area_modules/catalog2.0_angebote.md) for it, as for every catalog entry.

For the offer types "Freely available" and "Access code", you decide in the offer with the switch "Cancelable" whether participants may cancel their booking themselves, at any time or only until the begin date, see [Offer concepts: Cancellation](../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}

The "Offers" subsection shows, from top to bottom, the overview, the settings, the offers with the "Add offer" button and the booking order forms.

![The overview, the Settings section and the offers of an implementation with the Add offer button](assets/course_planner_implementations_tab_catalog1_v2_en.png){ class="shadow lightbox" title="Offers subsection in the Catalog tab · 2026.09.28" }

To draw the attention of potential participants to an offer in the catalog, you send a direct link to the offer, for example by e-mail. You will find the links in the overview of the offers, row "Access", link "Links" (per implementation in the Catalog tab). The "Links" dialog lists one direct link each for the external and the internal catalog. Next to each link are the buttons "Copy to clipboard" and "Show QR code", see [Copy links and pass them on as a QR code](../basic_concepts/Navigation.md#url_field). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

![Links dialog with one direct link each for the external and the internal catalog, each with the buttons for copying and for the QR code; the QR code of the external catalog is shown](assets/course_planner_implementations_tab_catalog3_v3_en.png){ class="shadow lightbox" title="Links dialog in the Catalog tab · 2026.11.09" }

### Tab Catalog > Settings {: #tab_catalog_settings}

In the "Settings" section below the overview, you define whether every participation in this implementation must be booked through an offer and how high up the implementation appears in the catalog.

- **Booking**: The setting determines whether adding a participant in the Course Planner requires a booking through an offer. With "Allowed without booking order" (default), the wizard in the Members tab also offers adding participants without an offer. With "Requires booking order", this option is missing and every addition goes through an offer. The setting applies to the whole implementation, not to a single offer.
- **Catalog priority when sorting**: Priority determines how high up an offer appears in the catalog. Use the "Edit" button next to the value to change it. The row only appears if "Sorting by priority" is switched on in the system administration: `Administration > Modules > Catalog > Tab "Settings"`. [More about sorting by priority >](catalog2.0_sort_offers.md#sorting_microsites_define_priority)

![The Booking selection with Allowed without booking order and Requires booking order, below it the Catalog priority when sorting with the Edit button](assets/course_planner_implementations_tab_catalog_settings_v1_en.png){ class="shadow lightbox" title="Settings section in the Catalog tab · 2026.09.28" }

### Tab Catalog > Booking order forms [:octicons-tag-16:{ title="from Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #booking_order_forms}

If an implementation needs more than a name and a billing address at booking, for example dietary requirements, prior knowledge or a membership number, forms collect the information needed when booking an offer. For each offer, you define which forms are used and in what order. An offer for working professionals can thus ask different questions than an offer of the same implementation for students. The answers are then available in three places: with the form in the implementation, with the booking order and with the membership of the person.

A [form learning resource](../learningresources/Form/index.md) serves as the form. The section only exists for implementations in the Course Planner, not for offers of a course or another learning resource. Offers of the offer type PayPal Checkout do not use forms. Everyone who may edit the implementation can add, use and remove forms; the roles are listed in the [rights matrix](Course_Planner/index.md#rights_matrix).

A form is used in two stages. First you add it to the implementation, then you switch it on in the individual offer. A form that has only been added is not yet required at booking.

### Add form {: #booking_order_forms_add}

You will find the section "Booking order forms" below the offers:<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Offers > Button "Add form"`

You can choose form learning resources with the usage "Embedding" that you can access in the authoring area. The dialog opens with your "Favourites"; you find all other forms under "My entries" or "Search form". The chosen form is then available to all offers of the implementation, but no offer uses it yet.

![The forms with step name, position per offer and the counters per status, plus Export data and Add form](assets/course_planner_implementations_tab_catalog_forms_v1_en.png){ class="shadow lightbox" title="Booking order forms section in the Catalog tab · 2026.09.28" }

The table lists for each form:

- **Title** and "Reference" of the form learning resource.
- **Step name**: the label under which the form appears as a step when booking. When the form is added, OpenOlat takes over the title of the form. A click on the step name opens "Edit step name"; the field must not be left empty.
- **Offer**: one column for each offer of the implementation, labelled with the internal label of the offer or, if none is set, with its offer type. If the offer uses the form, the column shows its position.
- **#Open, #Completed, #Cancelled**: the number of forms per status. "Open" is a form that belongs to a booking order but has not been filled in yet. "Completed" is a filled-in form. A form becomes "Cancelled" when its booking order is cancelled.

The views "Used" and "Not used" narrow the list down to forms that at least one offer uses or that no offer uses. Under the 3 dots at the end of the row, "Open form" opens the form learning resource and "Remove form" takes the form out of the implementation.

### Use a form in an offer {: #booking_order_forms_offer}

For a form to be required at booking, switch it on in the offer. To do this, open the offer for editing. If the implementation has forms, the dialog shows the section "Booking order forms". There you determine which forms are used for the offer and in what order.

- **Use**: The toggle adds the form to this offer. It is switched off at first.
- **Position**: Use the arrows to set the order of the forms used and thus the order of the steps when booking.
- **Title, Reference and Step name** are for orientation. You change the step name in the table of the implementation.

OpenOlat applies the changes when you save the offer.

![Two forms in use with the Use toggle switched on and the arrows for the position, below them a form that is not used](assets/course_planner_implementations_offer_forms_v1_en.png){ class="shadow lightbox" title="Booking order forms section in the dialog of an offer · 2026.09.28" }

If persons have already booked the offer, OpenOlat creates one form with the status "Open" for each of their booking orders when you switch it on. These persons count under "#Open" until someone fills in the form via "Edit form".

### Forms when booking [:octicons-tag-16:{ title="from Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"} {: #booking_order_forms_booking}

When a person books an offer that uses forms, OpenOlat guides them through a wizard. Each form is a separate step, labelled with the step name and in the order of the position. This applies to the offer types Freely available, Access code and Invoice. The booking is only completed once all forms have been filled in; the answers are then stored with the booking order with the status "Completed". The forms of the chosen offer also appear as steps when [adding participants](#add_members) in the Members tab. How the booking person goes through the wizard is described in [Booking with forms as a wizard](catalog2.0_angebote.md#offer_booking_wizard).

### View and export answers {: #booking_order_forms_answers}

If you expand the row of a form in the table of the implementation, all persons appear with offer, booking order, status and submission date. The views "Open", "Completed" and "Cancelled" and the "Status" filter narrow the list down. "Open form" opens the form learning resource in a new browser tab, "Export" downloads the answers of this one form.

![The expanded row of a form with the persons, their offer, booking order, status and submission date and the views Open, Completed and Cancelled](assets/course_planner_implementations_tab_catalog_forms_details_v1_en.png){ class="shadow lightbox" title="Expanded form in the Booking order forms section · 2026.09.28" }

"View form" shows the filled-in form. Above it you see the implementation and the person as well as offer, booking order, submission date and status. "Edit form" under the 3 dots corrects the answers as long as the form has the status "Open" or "Completed". A cancelled form can only be viewed.

![A filled-in form, above it the implementation and the person as well as offer, booking order, submission date and status](assets/course_planner_implementations_form_view_v1_en.png){ class="shadow lightbox" title="View of a filled-in form · 2026.09.28" }

"Export data" above the table downloads the answers of all forms shown. For each form, OpenOlat creates an Excel file with the sheets "Response - Completed" and "Response - All". With several forms, with a form that contains the element "Upload file" or with a configured PDF service, you receive a ZIP file. It contains the Excel files, the uploaded files and, with a configured PDF service, each form as a PDF.

The detail view of a [booking order](#tab_catalog_booking_orders) and the detail view of a [membership](#tab_members) list the same forms with status and submission date.

### Disable or remove a form {: #booking_order_forms_remove}

There are two ways to take a form out of booking. They differ in what happens to the submitted forms:

- **Switching off Use** in the dialog of the offer: The form is no longer used when booking this offer. The submitted forms remain. If submitted forms already exist, you confirm the step in the "Disable form" dialog.
- **Remove form** in the table of the implementation: The form leaves the implementation and all its offers. OpenOlat deletes the submitted forms.

!!! danger "Attention"
    "Remove form" deletes all submitted forms of this form. If the answers are to be kept, switch off "Use" in the offers instead or export the data beforehand.

### Tab Catalog > Booking orders [:octicons-tag-16:{ title="from Release 20.0 (OO-8318)" }](https://track.frentix.com/issue/OO-8318){:target="_blank"} {: #tab_catalog_booking_orders}

If the implementation has offers, you find the booking orders and their details in the "Catalog" tab in the "Booking orders" subsection.

The tabs "All", "Open", "Done", "Paid", "Canceled" and "Error" as well as the filters "Status", "Offer type" and "Offer" narrow down the list. If the offer type Invoice is available, the tabs "Adjusted amount" and "Address proposal" are added. "Adjusted amount" shows the orders whose price or cancellation fee differs from the offer, for example after "Change price". "Address proposal" shows the orders whose billing address the person entered themselves with "Other organisation address" when booking, instead of choosing a stored address of their organisation. What the statuses mean, which tab shows which statuses and what to do with which status is described in [Offer types: Status of booking orders](../learningresources/Offer_Types.md#order_status). "Export booking orders" gives you the booking orders of the implementation as an Excel file. It contains the same columns as the [Booking orders report](Reports_BookingOrders.md), so with the [customer number](../../manual_admin/administration/Modules_Organisations.md#customer_number) switched on also the three customer number columns.

The menu at the end of a row is available for orders via "Invoice" and offers different actions depending on the status of the order. For an order with the status "Open" and a price these are «Set as "Paid"» and "Change price", for an order with the status "Paid" «Set as "Open"». If the order has no price, these actions are missing. If there is a billing address or an address proposal, you change the address of an order with the status "Open" with "Change billing address". "Write off booking order" is available for every order with the status "Open", "Change cancellation fee" for a canceled order with a cancellation fee. If you select several orders, you set the orders via "Invoice" among them at once with the buttons «Set as "Paid"» or «Set as "Open"».

![The Export booking orders button, tabs and filters by Status, Offer type and Offer, plus a note icon for the participant's comment](assets/course_planner_implementations_tab_catalog2_v2_en.png){ class="shadow lightbox" title="Booking orders subsection of the Catalog tab · 2026.09.30" }

If the booked offer requires forms, the detail view of a booking order shows the section "Booking order forms" with title, reference, step name, status and submission date. There, the forms can be viewed and, as long as their status is "Open" or "Completed", edited.

If a booking order has a billing address with a recorded customer number, its detail view shows the number as the first line of the billing address.


[To the top of the page ^](#implementations)

---


### Tab Settings {: #tab_settings}

Everything that describes and controls an implementation is set in the sub-tabs of the settings. The sub-tabs "Metadata", "Infos", "Execution" and "Options" are always available, "Automation" and "Assessment" only under the conditions named in their sections below. For the implementation itself, not for its subordinate elements, the "Preview info page" button shows how the info page of the implementation appears.

### Metadata of the settings

The metadata makes it easier, among other things, to find the implementation.

Mandatory fields are "Title", "Reference" and "Type". For an implementation, the "Implementation format" is added. If taxonomies are configured for the Course Planner, you assign subjects via "Browse"; with the catalog switched on, the field of an implementation is called "Subjects / Catalog". Administrators also see the "ID" of the element, in the form and in the header of the settings.

![The mandatory fields Title, Reference and Type as well as the fields Implementation format and Subjects / Catalog](assets/course_planner_implementations_tab_settings_metadata_v2_en.png){ class="shadow lightbox" title="Metadata sub-tab of the settings of an implementation · 2026.09.30" }


### Infos in the settings [:octicons-tag-16:{ title="from Release 21.1 (OO-9756)" }](https://track.frentix.com/issue/OO-9756){:target="_blank"} {: #tab_settings_infos}

With the details in the "Infos" tab you determine how the implementation appears in the catalog and on its info page. The tab is structured in the same way as the ["Info" tab of a course](../learningresources/Course_Settings_Info.md), where the individual fields are described. For an implementation, the tab contains the following details, for a subordinate element only the cover image:

- "Cover image (jpg, png, gif)", the "With teaser movie" toggle, "Teaser" and "Description".
- Section "Facts": "Authors / taught by", "Main language" and "Expenditure of work".
- Section "Display settings": Under "Display on info page" you choose whether the info page shows "Outline", "Events", "Meet your teachers", "Certificate" and "Credit points". If "Meet your teachers" is selected, you define under "Members displayed as teacher" who appears as teacher: "Teachers in events", "Coaches" or "Course owners". At least one role is then mandatory, the number in brackets states how many persons the implementation has in this role.
- Collapsible section "Additional information": "Objectives", "Requirements" and "Certification".

In the display settings, the implementation differs from the course in three points:

- **Outline**: The option shows the structure of the implementation with its elements on the info page. It is available if the element type allows sub-elements. A course does not have this option.
- **Credit points**: The option is available as soon as system administrators have switched on the [credit points](../../manual_admin/administration/e-Assessment_Credit_Points.md); "Events" and "Certificate" are always available. If "Credit points" is selected, the mandatory field "Credit points" appears below it: there you enter the number and choose the credit point system.
- **Default settings**: A new implementation starts with the [default settings from the Module Course Planner](../../manual_admin/administration/Modules_Course_Planner.md#default_settings). If you select "Meet your teachers" again, the roles defined there are preselected.

![Five options from Outline to Credit points, the roles with their number of people and the Credit points field with amount and credit point system](assets/course_planner_implementations_tab_settings_infos_v3_en.png){ class="shadow lightbox" title="Infos sub-tab of the settings of an implementation · 2026.10.09" }


### Execution in the settings {: #tab_settings_execution}

When and where the implementation takes place and how many people can participate is set in the sub-tab "Execution": with the fields "Execution period", "Location" and "Number of participants". The execution period appears on the info page of the implementation under "Facts", and time-controlled [automations](#tab_settings_automation) calculate with it. "Number of participants" is only available for the implementation itself, not for its subordinate elements.

Three options are available for the execution period: [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9807)" }](https://track.frentix.com/issue/OO-9807){:target="_blank"}

- "Anytime": The implementation is not bound to a period.
- "Begin and end date": In the field "Dates", you enter the begin and the end of the implementation.
- "One-day": For implementations on a single day. In the field "Date", you only enter this day, OpenOlat sets the begin and the end to this day.

Unlike the [course](../learningresources/Course_Settings_Execution.md#execution_period), there is no "Time period" here. If the begin and the end of an implementation fall on the same day, for example after an import, "One-day" is selected the next time it is opened. If an external system manages the execution period, the options and the date cannot be edited.

![The execution period with begin and end date, the location and the number of participants with min. and max.](assets/course_planner_implementations_tab_settings_execution_v2_en.png){ class="shadow lightbox" title="Execution sub-tab of the settings · 2026.09.30" }


### Configure automation [:octicons-tag-16:{ title="from Release 21.0 (OO-9578)" }](https://track.frentix.com/issue/OO-9578){:target="_blank"} {: #tab_settings_automation}

If a course is to be used multiple times and always in the same way, create it as a template. OpenOlat then creates the courses from the template for each implementation. The [instantiation](#tab_content) can be set automatically to a specific time and controlled role-specifically, for example accessible to coaches a few days before an implementation starts. Until then, the template owners still work on the template while the organizational planning in the Course Planner is already under way.

In the sub-tab "Automation" of the tab "Settings", you define when courses are [instantiated](#tab_content) automatically and when status changes are triggered automatically.

The sub-tab appears for elements whose element type has the use "Implementation" or "Element". For the use "Implementation or element (legacy)" it is missing.

**Scope of the automation rules:**

Automation rules arise at two levels:

* **Element type level** in the system administration under `Administration > Modules > Course Planner > Tab Element types`: System administrators define default rules for each element type. These rules serve as a template for all elements of this type.
* **Element level** under `Course Planner > Implementations > "your implementation" > Tab Settings > Automation`: For each individual element, you decide whether the rules of the element type are adopted or overridden individually.

Two modes are available for the individual element:

* **Adopt from type "Element type"**: The element uses the default rules of the element type. The label names the type and whether rules are active there. If system administrators adjust the template, this automatically affects all elements that use this mode.
* **Override**: The element uses deviating, individually configured rules, independent of the element type.

**Types of automation rules:**

| Type | Trigger |
|---|---|
| On status change | OpenOlat triggers an action as soon as the implementation or element status reaches a certain value. |
| Time-controlled | OpenOlat triggers an action relative to the start or end of the implementation period. |

Time-controlled rules calculate from the begin or the end in the [execution period](#tab_settings_execution). If an element has no such date itself, the date of the nearest superordinate element that has one applies. If it is missing there too, OpenOlat does not execute the rule. For a one-day implementation, the day of the implementation is both the begin and the end.

**Execution of the rules:**

Enabled automations run once a day at a fixed time. The information text above the configuration names the time.

As soon as at least one rule is active, the header of the implementation above the tabs shows the date of the next execution under "Automation". If no execution is pending, a dash appears there.

**Table of rules:**

Below the configuration, a table lists the rules of the element. The tabs "All", "Relevant", "Implementation" and "Content" above it narrow down the list; for elements with the use "Element", the third tab is called "Element". "Relevant" is preselected and shows only the rules that are switched on. "Implementation" and "Content" show the rules that concern the implementation itself or its courses. For each rule, the columns give "Context", "Automation", "Target status" and "Condition", plus under "Implementation status is", for elements "Element status is", the status that the implementation or the element must have for the execution, as well as "Planned execution" and "Execution date". The toggle in the "Rule" column shows whether the rule is switched on.

![The Override mode and the table of rules with context, automation, target status, condition and planned execution](assets/course_planner_implementations_tab_settings_automation_v4_en.png){ class="shadow lightbox" title="Automation sub-tab of the settings of an implementation · 2026.10.02" }

[To the element types and automation rules (Administration manual) >](../../manual_admin/administration/Modules_Course_Planner.md#tab_element_types)<br>
[To the to-dos on CPL elements >](Course_Planner_Todos.md)


### Assessment in the settings [:octicons-tag-16:{ title="from Release 21.0 (OO-9499)" }](https://track.frentix.com/issue/OO-9499){:target="_blank"} {: #tab_settings_assessment}

The sub-tab "Assessment" requires certification programs to be switched on in the OpenOlat instance, which is the default. It then appears for implementations of type Single course and for every implementation that is already assigned to a certification program. Here you link the implementation directly to a certification program, without going through the program itself.

* Use the "Certification program" toggle to show the selection of a program. The link is only saved once you have selected a program; without a program, the toggle is back on "Off" the next time you open the sub-tab. If you switch it off while a program is linked, the same confirmation dialog appears as with "Remove".
* If no program is linked yet, use the "Select" button to choose a program. The "Select certification program" dialog shows title, reference, validity period, recertification and required credit points. It only lists programs whose "Administrative access" contains the organisation of the product. In addition, you must be a certification program owner of the program or have the role Administrator, Principal or Course planner in one of its organisations. If the list stays empty, check the Administrative access of the program first.
* If a program is linked, a panel shows the program title and, if set, the reference. Validity period and required credit points appear there provided they are configured on the program, the recertification only if it is switched on for the program. Use "Open" to open the program in a new tab, provided you have access to the program. Use "Remove" to remove the link; the confirmation dialog "Remove certification program" completes the step. Participants who have already received a certificate remain members of the program.

The toggle and the "Select" and "Remove" buttons can be used by administrators, course planners and product owners.

![The Certification program toggle and the Select button as long as no program is linked](assets/course_planner_implementations_tab_settings_assessment_v2_en.png){ class="shadow lightbox" title="Assessment sub-tab of the settings of an implementation · 2026.10.02" }

![The program list with title, reference, validity period, recertification and required credit points](assets/course_planner_implementations_tab_settings_assessment_select_v2_en.png){ class="shadow lightbox" title="Select certification program dialog · 2026.10.02" }

![The linked program with validity period, recertification and the actions Remove and Open, shown when the Certification program toggle is on](assets/course_planner_implementations_tab_settings_assessment_linked_v2_en.png){ class="shadow lightbox" title="Assessment sub-tab of the settings · 2026.10.02" }

You can also add an implementation directly in the [certification program](Course_Planner_Certification_Programs.md#config_tab_implementations).

When [copying an implementation](#copy), OpenOlat applies the link to the certification program, provided you have permission for the program. If the permission is missing, the wizard shows the warning "The certification program cannot be applied due to a lack of permissions." Copying creates an entry in the program's activity log.


### Options in the settings

For each implementation you define separately here:

- Calendar configuration
- Calendars
- Absences configuration
- Absences
- Progress configuration
- Progress

![Calendar, absences and progress configuration, each adopted from the type or overridden, with the Calendars, Absences and Progress switches](assets/course_planner_implementations_tab_settings_options_v2_en.png){ class="shadow lightbox" title="Options sub-tab · 2026.09.30" }

[To the top of the page ^](#implementations)

---


### Tab Absences [:octicons-tag-16:{ title="from Release 20.0 (OO-8442)" }](https://track.frentix.com/issue/OO-8442){:target="_blank"} {: #tab_absences}

In the "Absences" tab you see the attendance of all participants of the implementation. The tab only appears if absences are switched on for the element.

You switch on the absences in the settings of the implementation:<br>
`Course Planner > Implementations > "your implementation" > Tab Settings > Options > Absence configuration`

![Per participant the units, attended, not excused, authorized and dispensed, plus the Progress column with bars and % Attended, below them the Total row and the colour legend](assets/course_planner_implementations_tab_absences_v2_en.png){ class="shadow lightbox" title="Absences tab of an implementation · 2026.09.30" }

[To the top of the page ^](#implementations)

---


### Tab Reports [:octicons-tag-16:{ title="from Release 20.0 (OO-8387)" }](https://track.frentix.com/issue/OO-8387){:target="_blank"} {: #tab_reports}

The reports in this tab relate to the open implementation. Only the implementation itself, at the top level, has the "Reports" tab. If you have opened an element below it, for example a module, switch to the implementation with [Go to…](#navigation) for the reports. [:octicons-tag-16:{ title="from Release 21.2 (OO-10111)" }](https://track.frentix.com/issue/OO-10111){:target="_blank"}

The reports you create on the entry page of the Course Planner with the button [Reports](../../manual_user/area_modules/Course_Planner_Reports/index.md), in contrast, cover all implementations. The columns of the Excel files and the procedure are the same for both.

![The report templates with the Run column and below them a generated report as an Excel file with Info, Copy to, Delete and Download](assets/course_planner_implementations_tab_reports1_v2_en.png){ class="shadow lightbox" title="Reports tab of an implementation · 2026.09.30" }

A click on the icon in the "Run" column generates an Excel file with the current data from the template of this row.

The generated Excel files are listed below in a separate list. There you copy or download them.

[To the top of the page ^](#implementations)

---


## Copy an implementation [:octicons-tag-16:{ title="from Release 20.0 (OO-8418)" }](https://track.frentix.com/issue/OO-8418){:target="_blank"} {: #copy}

If an implementation is to take place once more, copy it together with courses, events and members instead of building it up again. You will find the "Copy element" action in the list of implementations at the end of a row under the 3 dots.

![The Copy element action in the menu of the 3 dots at the end of a row, which starts the copy wizard](assets/course_planner_implementations_copy1_v2_en.png){ class="shadow lightbox" title="List of implementations · 2026.09.30" }

In the first step of the wizard, you select whether course content, events, members, to-dos and room bookings are copied as well. Under "Title" and "Reference", the wizard suggests the details of the original element with the addition "(Copy)". The copy adopts the [display settings](#tab_settings_infos) from the original element, not from the default values of the administration.

- **Content**: "Copy" reuses an existing template and copies the events; if no template is available, the course is copied. "Reuse" shares the course with other implementations or reuses the template. "Don't copy" adopts no course content.
- **Standalone events**: Events without a course are adopted with "Copy", not with "Don't copy".
- **To-dos** and **Room scheduling**: see [Adopt to-dos when copying](#copy_todos) and [Adopt room bookings when copying](#copy_rooms).
- **Coaches**: "Standard" copies the memberships and the assignments to events, "Membership only" only the memberships, "Don't copy" none.
- **Master coaches / Course owners / Element owners**: "Including membership" copies the memberships, "Don't copy" none.

![Title and reference of the copy as well as the options for course content, standalone events, to-dos, room scheduling and memberships](assets/course_planner_implementations_copy2_v3_en.png){ class="shadow lightbox" title="General settings step of the Copy element wizard" }

The second step "Overview elements" shows the elements that OpenOlat copies. Here you still adjust mainly the events. A click on the + in front of an element shows its courses and events.

![The elements to be copied with the counters #Courses, #Templates, #Events, #Rooms and #To-dos, one element expanded with the Rooms column in the Events table](assets/course_planner_implementations_copy3_v2_en.png){ class="shadow lightbox" title="Overview elements step" }

In the detail areas "Courses", "Events" and "To-dos", the "Activity" column shows with an icon what happens to the individual row: copy, reuse or don't copy.

An implementation contains many dates that follow each other in a specific order. When copying, you shift all these dates together: use the "Shift all dates" button in the "Overview elements" step, at the top right of the list of elements. The dialog shows the "Reference date (earliest)". Under "Shift by" you choose between "Date" and "Days" and then enter the "New date" or the number of days.

![The Shift all dates dialog shows the earliest date as the reference date, under Shift by you choose Date or Days and enter the new date](assets/course_planner_implementations_copy5_v3_en.png){ class="shadow lightbox" title="Shift all dates dialog of the Copy element wizard · 2026.10.09" }

If the implementation has offers, the third step "Offers" follows. It lists the offers of the original element, all of them selected; an offer you deselect is not included in the copy. The copied offers keep their settings, including "Cancelable" and the choice under "Participants can cancel". If an offer has a period, the wizard shifts it by the same number of days as "Shift all dates". You adjust the period in the row of the offer.

### Adopt to-dos when copying [:octicons-tag-16:{ title="from Release 21.0 (OO-9419)" }](https://track.frentix.com/issue/OO-9419){:target="_blank"} {: #copy_todos}

Whoever copies an implementation takes its to-dos over into the copy and does not have to create them again for the new implementation. In the first step of the wizard, the "To-dos" selection determines how OpenOlat takes them over:

* **Standard:** Copy to-dos with assignments.
* **To-dos only:** Copy to-dos without assignments.
* **Don't copy:** To-dos are not copied.

With "Standard", the copy also takes over the entries under "Assigned" and "Delegated". The persons entered receive a single e-mail per copy, not one per to-do: with several to-dos the e-mail "New to-dos" with one line and one link per to-do, with exactly one to-do the e-mail "New to-do". With more than 20 to-dos, the e-mail shows the first 20 and below them the line "… and N more". OpenOlat sends the e-mails only once the copy is completed; if the copy is aborted, no e-mail is sent. If you do not want to trigger any e-mails when copying, choose "To-dos only" or "Don't copy"; with "To-dos only" the to-dos are created without entries under "Assigned" and "Delegated", and you assign them manually afterwards. A to-do deselected in the "Overview elements" step is not copied and does not appear in any e-mail. [:octicons-tag-16:{ title="from Release 21.1 (OO-9731)" }](https://track.frentix.com/issue/OO-9731){:target="_blank"}

Exceptions, for example for the person who copies and is entered themselves, are described in the section [When OpenOlat sends e-mails about to-dos](../basic_concepts/To_Dos_Basics.md#notifications).

In the overview of the elements, the "#To-dos" column shows how many to-dos an element contains. In the detail view of an element, the "To-dos" section lists all to-dos with the columns "Activity", "Title", "Priority", "Date input" (absolute or relative), "Due date", "Due" (the remaining time), "Status", "Assigned", "Delegated" and "Tags". Use the checkbox at the start of a row to deselect individual to-dos from copying. If no to-dos exist, the note "No to-dos available." is shown.

![The #To-dos column in the overview of the elements and below it the To-dos area of an expanded element with three selected to-dos that are copied along](assets/course_planner_implementations_copy_todos_details_v2_en.png){ class="shadow lightbox" title="Overview elements step · 2026.09.30" }

### Adopt room bookings when copying [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9710)" }](https://track.frentix.com/issue/OO-9710){:target="_blank"} {: #copy_rooms}

If the module "Rooms" is activated, the first step of the wizard additionally shows the section "Rooms" ("Room management"). The "Room scheduling" selection there determines whether the room bookings of the events are copied as well:

* **Copy:** The room bookings are copied along with the events. This option is preselected.
* **Don't copy:** The room bookings are not copied.

The selection is only active if events are copied at all, that is if the "Copy" option is selected for "Content" or for "Standalone events". Otherwise it is greyed out and no bookings are created.

!!! note "You cannot see the section «Rooms» («Room management»)?"

    The section only appears once a system administrator has activated the module "Rooms".<br>
    [Manage rooms (Administration manual) >](../../manual_admin/administration/Modules_Rooms.md#activation)

The copy takes over the room of the original booking if the room is active; it does not take over bookings of inactive rooms. [:octicons-tag-16:{ title="from Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} The period of the booking follows the copied event: if you shift the events with "Shift all dates", the bookings move along with them. When copying, OpenOlat does not check whether the room is still free in the new period. Conflicts such as a double booking only appear afterwards as a warning in [Room Scheduling](Course_Planner_Rooms.md#room_scheduling).

In the "Overview elements" step, the "#Rooms" column additionally appears if the module is active and the "Copy" option is selected; expand an element and the "Events" table there also lists the "Rooms" column with the booked rooms. With "Don't copy", both columns are missing.

The "Copy element" action is available to administrators, course planners and product owners. You will find the complete overview in the [rights matrix](Course_Planner/index.md#rights_matrix) of the Course Planner.

You copy individual events in the event list of an implementation instead, with the "Copy" action. If you tick several events there and copy them together, OpenOlat books the rooms immediately. If you copy a single event, the dialog "Edit event" opens with the rooms of the source event in the "Rooms" field; with "Save" OpenOlat books them. Either way, the copy only takes over the rooms that you can book yourself. More on this under [Copying events](Course_Planner_Events.md#copy_events).

[To the top of the page ^](#implementations)

---

## Delete an implementation [:octicons-tag-16:{ title="from Release 20.0 (OO-8354)" }](https://track.frentix.com/issue/OO-8354){:target="_blank"} {: #delete}

You will also find the option to delete in the list of implementations at the end of a line under the 3 dots.

![The Delete action in the menu of the 3 dots at the end of a row](assets/course_planner_implementations_delete1_v2_en.png){ class="shadow lightbox" title="List of implementations in the Course Planner · 2026.09.30" }

If you have already opened an implementation, you will also find the option to delete it at the top right under the 3 dots.

![The Delete action in the menu of the 3 dots at the top right, above the tabs](assets/course_planner_implementations_delete2_v2_en.png){ class="shadow lightbox" title="Header of an opened implementation · 2026.09.30" }

[To the top of the page ^](#implementations)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[General Functions: Info Page >](../learningresources/General_Functions_Infopage.md)<br>
[Course Planner: Overview >](Course_Planner/index.md)<br>
[Course Planner: Import / Export >](Course_Planner_Import_Export/index.md)<br>
[Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md)<br>
[Course Planner: Dashboard >](Course_Planner_Dashboard.md)<br>
[Course Planner: To-dos >](Course_Planner_Todos.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[Course Planner: Products >](Course_Planner_Products.md)<br>
[Course Planner: Events >](Course_Planner_Events.md)<br>
[Course Settings - Tab Execution >](../learningresources/Course_Settings_Execution.md)<br>
[Offer concepts >](../basic_concepts/Offer_Concepts/index.md)<br>
[Module Organisations (Administration manual) >](../../manual_admin/administration/Modules_Organisations.md)<br>
[Module Groups (Administration manual) >](../../manual_admin/administration/Modules_Groups.md)<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Coaching - People >](Coaching_People/index.md)<br>
[Coaching - Pending memberships >](Coaching_Pending_Memberships.md)<br>
[Navigation >](../basic_concepts/Navigation.md)<br>
[Catalog 2.0 - Sorting/order >](catalog2.0_sort_offers.md)<br>
[Forms - Overview >](../learningresources/Form/index.md)<br>
[Offer types >](../learningresources/Offer_Types.md)<br>
[Reports: Booking orders >](Reports_BookingOrders.md)<br>
[Course Settings - Tab Info >](../learningresources/Course_Settings_Info.md)<br>
[e-Assessment Administration: Credit points >](../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[Module Course Planner (Administration manual) >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Course Planner: Certification programs >](Course_Planner_Certification_Programs.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.md)<br>
[To-dos: basics >](../basic_concepts/To_Dos_Basics.md)<br>
[Module Rooms (Administration manual) >](../../manual_admin/administration/Modules_Rooms.md)<br>
[Course Planner: Rooms >](Course_Planner_Rooms.md)

**Further reading**<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)

[To the top of the page ^](#implementations)
