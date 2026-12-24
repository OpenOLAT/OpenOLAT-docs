# Coaching - Widgets {: #widgets_page}

On the Coaching entry page, below the navigation, you see for which events this week you are a teacher and how far the participants in your courses have progressed. This page describes the two widgets "Events" and "Courses" and how you rearrange, hide and bring back the widgets. You find the widgets in the main menu under:<br>
`Coaching`

## Widgets on the entry page {: #widgets}

The widgets follow below the navigation. They show events and courses at a glance without you having to open a tool. If you have [collapsed](index.md#tools_display) the navigation, they appear further up. Who sees which widget is shown in the last two rows of the table in the section [Who sees which button?](Who_Sees_What.md#visibility).

[To the top of the page ^](#widgets_page)

---

## The Events widget [:octicons-tag-16:{ title="from Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865) {: #widget_events}

The "Events" widget appears as a tile on the Coaching entry page and shows the upcoming events from today until the end of the current week at a glance.

Displayed are only events for which you are entered as a teacher yourself, and only events of a course with event and absence management switched on. An event that only belongs to an implementation and to no course does not appear here.

!!! info "Important"

    The widget with the same name "Events" in the Course Planner selects the events differently: there you see events from educational products for which you are administrator, absence manager, owner or coach. See [Course Planner: Dashboard](../Course_Planner_Dashboard.md#widget_events).

The widget only appears if the module "Events and absences" is switched on system-wide.

### Header and day display [:octicons-tag-16:{ title="from Release 21.2 (OO-9950)" }](https://track.frentix.com/issue/OO-9950) {: #widget_events_header}

The widget header shows the period of the displayed week with month, year and calendar week, for example "WK 50". Next to it, the "Today" button with today's day figure takes you back to the current day. Today's date is highlighted, the weekend appears dimmed.

### Week navigation {: #widget_events_week}

Use the `<` and `>` buttons to navigate through the events week by week. A week always runs from Monday to Sunday. When opened, the widget shows the current week from today onwards.<br>
A dot below the day figure marks the days on which events take place. If the week holds many events, you scroll in the event list. Weekday and date to the left of the events stay in place as long as events of that day are visible. The header and the week bar with the day figures lie outside the scroll area. [:octicons-tag-16:{ title="from Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515)

### Event list [:octicons-tag-16:{ title="from Release 21.2 (OO-10081)" }](https://track.frentix.com/issue/OO-10081) {: #widget_events_list}

The events are ordered by day, with weekday and date before the first event of a day. The first line of an event shows the start, the hour large and the minutes small, and the title, the second line shows the location. A click on an event opens the course, there the course tool "Events" with the event expanded.

- **Location**: the location of the event with the location icon. If rooms are booked for the event in the module "Rooms", they follow after a dot, for example "Campus Nord · SR". Several rooms are separated by commas. A room appears with its reference. If the event has a room but no location, only the room follows the location icon.
- **Online meeting**: If the event has an online meeting, the online meeting icon replaces the location icon. Without a location, the title of the meeting or "Online meeting" appears.
- **Marking**: The next scheduled event is marked with a yellow bar on the left. An event that is currently running is also marked.
- **Roll call**: For a started event from a course with roll call switched on, the book icon with the tooltip "Edit absence" appears on the right. It opens the roll call of the event in the tool "Events / Absences".

![Marked widget Events below the navigation of the entry page: week bar with calendar week and today highlighted, two events with start time and location and the Show all button](../assets/coaching_widget_events_v3_en.png){ class="shadow lightbox" title="Widgets on the Coaching entry page · 2026.12.09" }

### Empty state {: #widget_events_empty}

If there are no events in the displayed week, the message "No events until the end of the week" appears. Use the "Previous event" and "Next event" buttons to jump to the nearest event in the past or future.

!!! info "Important"
    The widget only appears if you are entered as a teacher on at least one event and are also a coach of a course, an owner of a learning resource or a master coach. If one of the two conditions is missing, the widget is absent entirely. If the displayed week holds no event, the empty state appears instead.

### Footer and full view {: #widget_events_footer}

At the bottom, the widget states how many events the displayed week has and which calendar week it is, for example "7 events – Week 50". Use the "Show all" button [:octicons-tag-16:{ title="from Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244) to go to the "Events / Absences" tool.<br>
A button such as "3 to check" next to it reminds you of past events for which you are a teacher and whose roll call is still open or has been reopened. A click on it shows these events in the "Events / Absences" tool, in the [segment "Events"](../Coaching_Events_Absences.md#tab_events) with the filter tab "Pending". The period is set to "Custom" and runs from the first of these events until today. If you are also a master coach, the scope "As teacher" is selected there.

!!! note "Note"
    The widget is a quick overview of the current week. The full "Events / Absences" tool additionally offers the segments "Cockpit", "Absences" and "User search", plus "Notices" and "Appeals" if these are switched on in the system administration.

[To the top of the page ^](#widgets_page)

---

## The Course widget [:octicons-tag-16:{ title="from Release 20.2 (OO-8863)" }](https://track.frentix.com/issue/OO-8863) {: #widget_courses}

The "Courses" widget shows the courses in which you are coach, owner or master coach. Master coaches coach the participants of an implementation in the Course Planner across all its courses. The widget appears as soon as you have one of these roles and shows the same courses as the course list under the button [Courses](../Coaching_Courses.md) of the navigation. [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946)

![Marked widget Courses with the key figures Relevant, Favorites, Published and Access for coach, below them the coached courses with their number of participants and the Show all button](../assets/coaching_widget_courses_v4_en.png){ class="shadow lightbox" title="Widgets on the Coaching entry page · 2026.12.09" }

The key figures appear as cards above the table [:octicons-tag-16:{ title="from Release 20.3 (OO-9195)" }](https://track.frentix.com/issue/OO-9195). In the settings of the widget, gear "Change settings", the following are available:

* "Favorites"
* "All"
* "Relevant"
* "Published"
* "Access for coach"
* "Finished"

By default, "Relevant" is the main figure, and the widget also shows "Favorites", "Published" and "Access for coach". The table shows the courses of the main figure, by default up to 10. At the bottom, it says for example "10 of 23" with "Relevant". If there are no courses under the main figure, it says: No courses in "Relevant". A click on a card opens the course list with the [tab of the same name](../Coaching_Courses.md#courses_filters). How cards, main figure and settings work together is described in [Overview pages and widgets](../../basic_concepts/Dashboard_Concept.md#key_figures). [:octicons-tag-16:{ title="from Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955)

Whichever main figure you choose, the widget orders the courses by relevance: the courses you have opened often and recently and the courses you have just been added to stand at the top. With equal relevance, the title decides. This order is fixed in the widget. The card "Relevant", in contrast, selects courses by their status. How the relevance of a course comes about is described in [Finding courses: Sorting courses](../Courses.md#sort). In the course list, you choose the sorting yourself, see [Coaching - Courses: Sorting courses](../Coaching_Courses.md#courses_sort). [:octicons-tag-16:{ title="from Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943)

Each row shows the image and title of the course, above them its type and, if entered, its reference. If progress values are available, a bar below shows the average progress of the participants. If the course has a success status, that is, it assesses with "Passed" or "Not passed", a second bar shows the ratio of "Passed", "Not passed" and "Undefined". On the right is the number of participants with the group icon. For courses with a success status, a click on the number opens a window with "Passed", "Not passed" and "Undefined", each with number and percentage. A click on the image, title or bar opens the course. [:octicons-tag-16:{ title="from Release 21.2 (OO-10091)" }](https://track.frentix.com/issue/OO-10091)

Use the "Show all" button to go to the full course list, tab "All".

If the widget is missing although you have one of the three roles, it may be hidden. You bring it back under [Edit overview](#overview_customize).

[To the top of the page ^](#widgets_page)

---

## Edit overview [:octicons-tag-16:{ title="from Release 20.3 (OO-9273)" }](https://track.frentix.com/issue/OO-9273) {: #overview_customize}

Below the widgets, the button "Edit overview" takes you to the edit mode. Use it to rearrange the tiles, to hide them and to bring them back. The operation is the same on all overview pages and is described there once: [Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md#customize)

[To the top of the page ^](#widgets_page)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](Who_Sees_What.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.md)<br>
[Coaching - Events and Absences >](../Coaching_Events_Absences.md)<br>
[Coaching - Courses >](../Coaching_Courses.md)<br>
[Overview pages and widgets >](../../basic_concepts/Dashboard_Concept.md)<br>
[Finding courses >](../Courses.md)

**Further reading**<br>
[Coaching - Overview >](index.md)<br>
[Module Events and absences >](../../../manual_admin/administration/Modules_Events_and_Absences.md)

[To the top of the page ^](#widgets_page)
