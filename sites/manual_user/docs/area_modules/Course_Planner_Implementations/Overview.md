# Implementations: Overview [:octicons-tag-16:{ title="from Release 20.2 (OO-8953)" }](https://track.frentix.com/issue/OO-8953){:target="_blank"} {: #tab_overview}

When you open an implementation, the "Overview" tab shows you at a glance how things stand with the members, events, course content, to-dos and catalog offers of this implementation. From every widget you go directly to the corresponding tab.

The "Overview" tab is the first to open as soon as you open an implementation:<br>
`Course Planner > Implementations > "your implementation" > Tab "Overview"`

The "Events" widget only appears if the module "Events and absences" is active system-wide, switched on in the system administration under `Administration > Modules > Events and absences`. When the "Content" and "Catalog" widgets appear is described under [Content widget](#widget_courses) and [Catalog widget](#widget_offers).

How an overview page is structured and how you arrange the widgets is described centrally: [Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md)

![Overview tab of an implementation with the widgets Members, Events, Content, To-do and Catalog, which show the state of the implementation at a glance](../assets/course_planner_implementations_tab_overview_v5_en.png){ class="shadow lightbox" title="Overview tab of an implementation · 2026.12.11" }

## Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

The widget "Events" shows the events of the current week from the selected day onwards, from today when it opens, limited to this implementation and its subordinate elements. It only appears if the module "Events and absences" is active system-wide.

The week bar runs from Monday to Sunday, a dot below the day figure marks the days with events. A click on a day sets the starting point of the list, a click on a row opens the event. If no event is left until Sunday, the note "No events until the end of the week" appears with the buttons "Previous event" and "Next event". You find the complete description of the widget under [Course Planner: Dashboard](../Course_Planner_Dashboard.md#widget_events).

Use the button "Show all" to go directly to the tab "Events" of this implementation.

## Member widget [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9243)" }](https://track.frentix.com/issue/OO-9243){:target="_blank"} {: #widget_members}

The "Members" widget shows at a glance how full the implementation is, whether the minimum has been reached, who still has to be confirmed and who looks after the implementation. If you allocate seats, you see whether there is something to do without switching to the "Members" tab. [:octicons-tag-16:{ title="from Release 21.2 (OO-10052)" }](https://track.frentix.com/issue/OO-10052){:target="_blank"}

![The Members widget shows 8 of 12 seats taken with the occupancy bar, one row each for active and pending participants and the other roles, and the button 2 to confirm](../assets/course_planner_implementations_widget_members2_v4_en.png){ class="shadow lightbox" title="Members widget in the Overview tab · 2026.12.11" }

At the top you see the key figure "Participants". It counts the active and the pending participants together, that is also the people whose membership still has to be confirmed. They take up a seat as well. If a maximum is set for the implementation, it appears as a fraction, for example "8/12 Participants". Next to it on the right there is exactly one status text, namely the first that applies, in this order:

1. "\<number\> to minimum" with an info icon: this many participants are still missing to reach the minimum. This text also appears without a maximum.
2. "\<number\> overbooked" with a warning icon: there are this many more participants than the implementation has seats.
3. "Fully booked": all seats are taken.
4. "\<number\> seats left" or "1 seat left": this many seats are still free.

Without a maximum, a status text only appears if the minimum has not been reached yet.

If a maximum is set, a bar below the key figure shows the occupancy: active participants in green, pending participants in yellow, free seats stay empty. As long as the minimum has not been reached, a line marks where it lies. If the implementation is overbooked, the excess appears as a red section behind a red line at the maximum. From the bar you can read how far the implementation still is from the minimum and how many seats are only taken by pending memberships. These seats can still become free if a membership is not confirmed.

![Four states of the occupancy bar with the status text shown for each: to minimum, seats left, Fully booked and overbooked](../assets/course_planner_implementations_widget_members_occupancy_v1_en.svg){ class="shadow lightbox" title="Occupancy bar and status text in the Members widget · 2026.12.10" }

You set the minimum and maximum in the settings of the implementation in the field "Number of participants", with one input each for "Min." and "Max.", see [Execution in the settings](Settings/Execution.md#tab_settings_execution). The field only exists for the implementation itself, not for its subordinate elements.

Below, the widget lists the people by role, one row per role with the number: "Active participants", "Pending participants", "Coaches", "Master coaches", "Course owners" and "Element owners". Each row shows up to 5 profile pictures, "+\<number\>" sums up the further people, from 100 further people "99+". A check mark identifies the active participants, an hourglass the pending participants. The widget only counts people with a role in the implementation itself. Someone who is, for example, a coach only in a subordinate element does not appear in the widget.

The row "Active participants" is always in the list, with a grey icon at 0. The roles "Coaches", "Master coaches", "Course owners" and "Element owners" only appear with at least one person. The row "Pending participants" appears as soon as there are pending participants or the implementation has an offer in which the option "With confirmation" is selected under "Membership", see [Confirmation of membership](Members.md#confirm_membership); in the second case also with 0 and a grey icon. If the implementation has neither participants nor people in one of the other roles, the widget shows "No members yet" instead of the list, even if there is an offer with confirmation.

A click on a row opens the "Members" tab with exactly this group of people: the pending participants in the "Pending" view, all other rows in the "Active" view, filtered on the role.

If there are pending participants, the button "\<number\> to confirm" appears in the footer. It opens the "Pending" view in the "Members" tab with the people whose membership still has to be confirmed. Who confirms them is described under [Confirmation of membership](Members.md#confirm_membership). Use the "Details" button next to it to go directly to the "Members" tab of this implementation. [:octicons-tag-16:{ title="from Release 21.0 (OO-9405)" }](https://track.frentix.com/issue/OO-9405){:target="_blank"}

## Content widget [:octicons-tag-16:{ title="from Release 21.2 (OO-10100)" }](https://track.frentix.com/issue/OO-10100){:target="_blank"} {: #widget_courses}

The "Content" widget shows at a glance whether the implementation already has its courses and which status the courses are in, for example "Preparation" or "Published". At the top you see the key figure "\<number\> Courses" or "1 Course". The image shows an implementation with two courses. You see its type in the header of the implementation below the title, here "Lehrgang".

![The Content widget shows the two courses of an implementation of type Lehrgang, each with its status and execution period](../assets/course_planner_implementations_widget_courses_v3_en.png){ class="shadow lightbox" title="Content widget of an implementation of type Lehrgang · 2026.12.11" }

Below, there is one row per course with thumbnail, reference, the kind of course (for example "Learning path"), title, status and execution period. A click on the row opens the course.

An implementation can already be planned and offered in the catalog before its course exists. If an [implementation of type Single course](index.md#definition) works with a [course template](Content.md#content_course_templates), OpenOlat creates its course from this template only later, for example when there are enough booking orders. In OpenOlat this step is called "Instantiate". Until then, the widget shows the key figure "0/1 Course": the course has not yet been created from the template. The row below shows the course template with the label "Template" and the button "Instantiate". As soon as the course exists, it shows "1/1 Course". The image shows a second implementation for this case: below its title, the type is "Einzelkurs".

![For an implementation of type Single course without a course, the Content widget shows the course template with the label Template and the button Instantiate](../assets/course_planner_implementations_widget_courses_template_v3_en.png){ class="shadow lightbox" title="Content widget of an implementation of type Single course · 2026.12.11" }

The button "Instantiate" opens the dialog "Instantiate course from template". There you set the title, reference and execution period of the new course and confirm with "Instantiate". The existing events are assigned to the new course: afterwards they are in the course under "Events" and still in the ["Events" tab](Events.md#tab_events) of the implementation. Administrators, course planners, product owners and element owners see the button. Principals see the row without the button.

If the implementation has no course, the widget shows "No course yet". For an implementation of type Single course without a course and without a course template, it shows "No course or course template yet".

The footer states the number of courses, for an implementation of type Single course as "0 of 1 Course" or "1 of 1 Course". Use the "Details" button to go directly to the ["Content" tab](Content.md#tab_content) of this implementation. [:octicons-tag-16:{ title="from Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"}

Everyone who may see the courses of the implementation sees the widget: administrators, course planners, product owners, element owners and principals. If the element type of the implementation does not allow courses, the widget only appears if a course is assigned to it anyway. This happens when system administrators later switch the content of the element type to "No content", under `Administration > Modules > Course Planner > Segment "Element types"`. Neither the bulk action ["Change type"](index.md#change_type) nor the field "Type" in the settings offers a type without courses for an implementation with a course.

## Catalog widget [:octicons-tag-16:{ title="from Release 21.2 (OO-10101)" }](https://track.frentix.com/issue/OO-10101){:target="_blank"} {: #widget_offers}

The "Catalog" widget shows at a glance whether the implementation is bookable in the internal and the external catalog and which offers are running. At the top there is a card for each catalog with the status of the implementation in this catalog. The "Internal catalog" card always appears, the "External catalog" card only if the external catalog (web catalog) is switched on, in the system administration under `Administration > Modules > Catalog > Segment "Settings"`. A card shows one of these statuses:

- "Bookable": at least one offer published in this catalog can be booked now.
- "Not available": no offer in this catalog can be booked now, for example because there is none yet or all offers are "Planned" or "Finished".
- "Fully booked": the maximum under "Number of participants" has been reached, pending memberships included. This status takes precedence over all others.

![The Catalog widget shows that the implementation is bookable in the internal and the external catalog, below it two offers with offer type, status and timing, one of them with a price](../assets/course_planner_implementations_widget_offers_v2_en.png){ class="shadow lightbox" title="Catalog widget in the Overview tab · 2026.12.11" }

Below, there is one row per offer. At the top, in grey, you see the internal label of the offer, below it the offer type, for example "Freely available", "Access code" or "Invoice". For offers without booking or for guests, it shows "Offer without booking" or "Offer for guests". The widget only shows the price for offer types with payment, that is "Invoice", "PayPal Checkout" and "PayPal (legacy)", and only if a price has been entered.

On the right of the row you see the status of the offer:

- "Bookable": the offer can be booked now.
- "Planned": the period of the offer has not started yet.
- "Finished": the period of the offer has expired.
- "Not available": the status of the implementation does not match the condition selected in the offer under "Available if".

If the offer has a period, a time indication follows below the status: "Starts in \<number\> days", "Ends in \<number\> days", "Ends today" or "Ended on" with the date. How you create offers, in which catalog they appear and when they are available is described under [Tab Catalog](Catalog.md#tab_catalog) and under [Publish offers](../catalog2.0_angebote.md#offer_publish).

If the implementation has no offer yet, the widget shows "No offers available yet". The footer states the number of offers. Use the "Details" button to go directly to the "Catalog" tab of this implementation.

The widget only appears for the implementation itself, not for its subordinate elements. In addition, Catalog V2 and [access control](../../../manual_admin/administration/Core_functions/index.md#access_control) must be switched on in the system administration, access control under `Administration > Core configuration > Access control`. The same people see it as the "Catalog" tab: administrators, course planners, product owners and principals.

## To-do widget [:octicons-tag-16:{ title="from Release 21.0 (OO-9422)" }](https://track.frentix.com/issue/OO-9422){:target="_blank"} {: #widget_todos}

The "To-do" widget shows you which tasks are pending in this implementation. The key figures "My to-dos", "Open" and "Overdue" each lead to the matching view of the to-dos. Use the "Show all" button to go to the ["To-dos" tab](Todos.md#element_tab_todos) of this implementation.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.md)<br>
[Implementations: Settings - Execution >](Settings/Execution.md)<br>
[Implementations: Members >](Members.md)<br>
[Course Planner: Implementations >](index.md)<br>
[Implementations: Content >](Content.md)<br>
[Implementations: Events >](Events.md)<br>
[Implementations: Catalog >](Catalog.md)<br>
[Catalog 2.0 - Offers >](../catalog2.0_angebote.md)<br>
[Core configuration (Administration manual) >](../../../manual_admin/administration/Core_functions/index.md)<br>
[Implementations: To-dos >](Todos.md)

[To the top of the page ^](#tab_overview)
