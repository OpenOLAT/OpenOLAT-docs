# Course Planner: Dashboard [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9173)" }](https://track.frentix.com/issue/OO-9173){:target="_blank"} {: #dashboard}

When you open the Course Planner, you are taken directly to its entry page. Its lower part, the Dashboard, uses widgets to show the implementations relevant to you, your upcoming events, and other key figures at a glance, without you first having to switch to the individual areas. The arrangement and selection of widgets (tiles) can be personalized, so each person sees the information that matters to them first.

From top to bottom, the entry page is structured as follows:

- next to the title the search field "What do you want to plan?",
- the navigation with the buttons to the functions, in the groups "Products & implementations", "Oversight" and "Accreditation", described under [Navigation of the entry page](Course_Planner/index.md#start_page) and [Expand or collapse the display](Course_Planner/index.md#start_page_display),
- the widgets, for example on implementations, events and to-dos,
- at the end the button ["Edit overview"](#overview_customize).

![The Course Planner dashboard with the search next to the title, the navigation of the entry page and the Implementations, Events and To-do widgets with their key figures](assets/course_planner_overview_v6_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }

Course planners and administrators also see the more menu (⋮) at the top right with the entry "Import". It starts the [import wizard](Course_Planner_Import_Export/index.md#import_wizard), which reads products, implementations, users and memberships from an Excel file.

Use the search field to find implementations, courses and events.<br>
As with other searches, you narrow down the search result with filters.

![Search result with the search field shown bright and the highlighted Status filter that offers the statuses from Preparation to Deleted](assets/course_planner_search_v2_en.png){ class="shadow lightbox" title="Search result in the Course Planner · 2026.12.09" }

Below the navigation are the widgets. Depending on the screen width, OpenOlat arranges them differently.

[To the top of the page ^](#dashboard)

---

## Implementation widget [:octicons-tag-16:{ title="from Release 20.3.0 (OO-8864, OO-9289)" }](https://track.frentix.com/issue/OO-8864){:target="_blank"} {: #widget_implementations}

The "Implementations" widget shows you the implementations relevant to you at a glance.

The key figures appear as cards above the table. The following are available: "All", "Relevant", "Pending memberships" and one card each for the status "Preparation", "Provisional", "Confirmed", "Canceled" and "Finished". "Relevant" covers the implementations with the status "Preparation", "Provisional", "Confirmed" and "Active". By default, "Relevant" is the main figure, and the widget also shows "Preparation", "Provisional", "Confirmed" and "Pending memberships". The table shows the implementations of the main figure, by default up to 10. A click on a card opens the list of implementations with the matching tab. How cards, main figure and settings work together is described in [Overview pages and widgets](../basic_concepts/Dashboard_Concept.md#key_figures). [:octicons-tag-16:{ title="from Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

The table lists the implementations with reference, title, structure, status as well as start and end date, sorted by start date. Status and execution period share one column, with a two-digit year. If the main figure is a status, for example "Confirmed", the rows show no status, because all implementations in the list share it. A click on the title opens the implementation. [:octicons-tag-16:{ title="from Release 21.2 (OO-10091)" }](https://track.frentix.com/issue/OO-10091){:target="_blank"}

Using the card "Pending memberships", you can quickly find implementations for which memberships still need to be confirmed.

Use the "Show all" button [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"} to go to the full list of implementations.

[To the top of the page ^](#dashboard)

---

## Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

The widget "Events" shows the events of the displayed week from the selected day. It only appears if the module "Events and absences" is switched on system-wide.

Displayed are events from products you are responsible for:

* as product owner, element owner or owner of the course,
* as administrator, principal or absence manager in the organisation of the product or of the course,
* as course planner in the organisation of the product,
* as learning resource manager in the organisation of the course.

!!! info "Important"

    The widget with the same name "Events" in Coaching shows different events: there you only see events in which you are entered as a teacher yourself. Events without a course are missing there, as are events from courses in which the event and absence management is switched off in the course. See [Coaching - Widgets](Coaching/Widgets.md#widget_events).

### Week bar and event list {: #widget_events_week}

The header shows the period of the displayed week with month, year and calendar week, for example "WK 50". Next to it, the "Today" button takes you back to the current day. If the widget is narrow, OpenOlat hides the calendar week and shows today's day number in the button instead of "Today". [:octicons-tag-16:{ title="from Release 21.2 (OO-9950)" }](https://track.frentix.com/issue/OO-9950){:target="_blank"}

The week bar runs from Monday to Sunday. A dot below the day figure marks the days on which events take place [:octicons-tag-16:{ title="from Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515){:target="_blank"}. A click on a day sets the starting point of the list, the arrow buttons change the week. If the week holds many events, you scroll in the list. Weekday and date of a day stay in place as long as events of that day are visible. The header and the week bar lie outside the scroll area.

The list shows the events from the selected day to Sunday, sorted by start. Weekday and date appear before the first event of a day. The first line of an event shows the start, the hour large and the minutes small, and the title, the second line shows the location. If rooms are booked via the module Rooms, they follow after a dot; a room appears with its reference. If the event has an online meeting, the online meeting icon replaces the location icon, and without a location the title of the meeting or "Online meeting" appears. A click on the row opens the event in the event list of the Course Planner. [:octicons-tag-16:{ title="from Release 21.2 (OO-10081)" }](https://track.frentix.com/issue/OO-10081){:target="_blank"}

A coloured stripe at the left edge of a row places the event in time: it marks the next scheduled event and the one currently running. Screen readers additionally read "Scheduled next" and "Running".

![Header with WK 50 and Today, week bar with dots on the days with events, five events with start, title and location, a yellow stripe at the next event](assets/course_planner_widget_events_week_v2_en.png){ class="shadow lightbox" title="Events widget of the Course Planner · 2026.12.09" }

### Empty state {: #widget_events_empty}

If no event is left from the selected day until Sunday, the message "No events until the end of the week" appears. Use the buttons "Previous event" and "Next event" to jump to the closest event before or after. The buttons are only active if such an event exists.

![Message No events until the end of the week with the greyed out buttons Previous event and Next event](assets/course_planner_widget_events_empty_v1_en.png){ class="shadow lightbox" title="Events widget of the Course Planner" }

At the bottom, the widget states how many events the displayed week has and which calendar week it is, for example "2 events" and "Week 50". Use the button "Show all" to get to the complete event list of the Course Planner.

[To the top of the page ^](#dashboard)

---

## Configure table widget [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9132)" }](https://track.frentix.com/issue/OO-9132){:target="_blank"} {: #widget_table_settings}

You set up the widgets "Implementations" and "To-do" for yourself via :o_icon_o_icon_customize: "Change settings": main figure, further key figures and number of entries, by default 10. The settings are the same on all overview pages and are described there once: [Overview pages and widgets: Change tile settings >](../basic_concepts/Dashboard_Concept.md#widget_settings)

![The Settings popover with the main figure Relevant and the selectable key figures, opened via the gear symbol of the implementation widget](assets/course_planner_widget_settings_v1_en.png){ class="shadow lightbox" title="Settings of the implementation widget" }

[To the top of the page ^](#dashboard)

---

## Edit overview [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9273)" }](https://track.frentix.com/issue/OO-9273){:target="_blank"} {: #overview_customize}

The button "Edit overview" is below the widgets. Use it to rearrange the tiles, to hide them and to bring them back. The operation is the same on all overview pages and is described there once: [Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md#customize)

[To the top of the page ^](#dashboard)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Course Planner: Import / Export >](../area_modules/Course_Planner_Import_Export/index.md)<br>
[Coaching - Widgets >](../area_modules/Coaching/Widgets.md)<br>
[Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md)

**Further reading**<br>
[Course Planner: Products >](../area_modules/Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../area_modules/Course_Planner_Implementations/index.md)<br>
[Course Planner: Events >](../area_modules/Course_Planner_Events.md)<br>
[Course Planner: Certification programs >](../area_modules/Course_Planner_Certification_Programs.md)<br>
[Course Planner: Reports >](../area_modules/Course_Planner_Reports/index.md)

[To the top of the page ^](#dashboard)
