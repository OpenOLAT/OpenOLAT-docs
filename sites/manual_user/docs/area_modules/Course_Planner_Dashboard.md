# Course Planner: Dashboard [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9173)" }](https://track.frentix.com/issue/OO-9173){:target="_blank"} {: #dashboard}

When you open the Course Planner, you are taken directly to its entry page. Its lower part, the Dashboard, uses widgets to show the implementations relevant to you, your upcoming events, and other key figures at a glance, without you first having to switch to the individual areas. The arrangement and selection of widgets (tiles) can be personalized, so each person sees the information that matters to them first.

From top to bottom, the entry page is structured as follows:

- next to the title the search field "What do you want to plan?",
- the navigation with the entries to the functions, in the groups "Products & implementations", "Oversight" and "Accreditation", described under [Navigation of the entry page](Course_Planner/index.md#start_page) and [Expand or collapse the display](Course_Planner/index.md#start_page_display),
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

In the header area, you select a preselection via the main key figure "Relevant" or one of the other key figures ("Preparation", "Provisional", "Confirmed", "Pending memberships"). The table lists the corresponding implementations with reference, title, structure, status as well as start and end date, sorted by start date.

Using the "Pending memberships" filter, you can quickly find implementations for which memberships still need to be confirmed.

Use the "Show all" button [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"} to go to the full list of implementations.

[To the top of the page ^](#dashboard)

---

## Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

The widget "Events" shows the events of the current week from the selected day. It only appears if the module "Events and absences" is switched on system-wide.

Displayed are events from products for which you are administrator, absence manager, owner or coach.

!!! info "Important"

    The widget with the same name "Events" in Coaching shows different events: there you only see events in which you are entered as a lecturer yourself, and no events from products. See [Coaching - Overview](Coaching/index.md#widget_events).

### Week bar and event list {: #widget_events_week}

The week bar runs from Monday to Sunday. A dot below the day figure marks the days on which events take place [:octicons-tag-16:{ title="from Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515){:target="_blank"}. A click on a day sets the starting point of the list, the arrow buttons change the week. The day column stays in place while you scroll, even if the week holds many events.

The list shows the events from the selected day to Sunday, sorted by start. Each entry shows weekday, date, reference, title, location, start and duration. A click on the row opens the event.

A coloured stripe at the left edge of a row places the event in time: it marks the next scheduled event and the one currently running. Screen readers additionally read "Scheduled next" and "Running".

![Week bar with dots below the days with events, below it three events with reference, title, location and duration](assets/course_planner_widget_events_week_v1_en.png){ class="shadow lightbox" title="Events widget of the Course Planner" }

### Empty state {: #widget_events_empty}

If no event is left from the selected day until Sunday, the message "No events until the end of the week" appears. Use the buttons "Previous event" and "Next event" to jump to the closest event before or after. The buttons are only active if such an event exists.

![Message No events until the end of the week with the greyed out buttons Previous event and Next event](assets/course_planner_widget_events_empty_v1_en.png){ class="shadow lightbox" title="Events widget of the Course Planner" }

Use the button "Show all" to get to the complete event list of the Course Planner.

[To the top of the page ^](#dashboard)

---

## Configure table widget [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9132)" }](https://track.frentix.com/issue/OO-9132){:target="_blank"} {: #widget_table_settings}

You can individually configure widgets (e.g. the implementation widget) via :o_icon_o_icon_customize: in the widget:

* **Main figure**: Determines which key figure is displayed in the widget's title row.
* **Key figures**: A checkbox group lets you determine which other key figures are visible. The main key figure is always selected and cannot be deselected.
* **Number of entries**: Determines how many rows the table displays (5 to 15).

Use "Save" to apply the settings, use "Cancel" to discard them.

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
[Coaching - Overview >](../area_modules/Coaching/index.md)<br>
[Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md)

**Further reading**<br>
[Course Planner: Products >](../area_modules/Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../area_modules/Course_Planner_Implementations.md)<br>
[Course Planner: Events >](../area_modules/Course_Planner_Events.md)<br>
[Course Planner: Certification programs >](../area_modules/Course_Planner_Certification_Programs.md)<br>
[Course Planner: Reports >](../area_modules/Course_Planner_Reports/index.md)

[To the top of the page ^](#dashboard)
