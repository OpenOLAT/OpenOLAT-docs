
# Release Notes OpenOlat 21.2

![Release graphic 21.2](assets/212/press-release-21.2_transparent.png)

* * *

:material-calendar-month-outline: **Release date: 12/09/2026 • Last update: 12/16/2026**

* * *

OpenOlat 21.2 has three focal points. In the **Coaching Tool**, the overview has been specifically improved: courses and coached persons are no longer separated by owner and coach, the start page is more compact, and the most important information can be reached with fewer clicks. With the **MCP server**, AI assistants such as Claude or ChatGPT connect directly to OpenOlat, always with the rights of the respective person. And in terms of **accessibility**, OpenOlat can be operated more reliably with keyboard and screen reader in many places.

The **Topic broker** now supports topics with several specific dates. Dates and execution periods appear directly in the personal calendar. A **uniform color system** provides consistent, easily readable colors throughout the application.

In the Course Planner, the new **«People»** view shows all persons of the implementations at a glance, and **Reports** can be created for a freely selectable time period. Learning resources are found faster thanks to a new **selection dialog**, additional filters and new **sorting**. With the **Safe Exam Browser**, participants now see exactly why an exam does not start.

Numerous optimizations in usability, wording and consistency round off the release, from the new sort menu in tables to around 440 harmonized texts.

![Number of features and bugs in release 21.2](assets/212/Features_Improvements_Labels_21.2_EN.png)

Since release 21.1, around 115 new features and improvements have been added to OpenOlat; the most important ones are summarized here. In addition, more than 130 bugs have been fixed. The complete list of changes in 21.1.x can be found [here](Release_notes_21.1.md){:target="_blank"}.

* * *

## Coaching Tool

<!-- karte: Courses and participants at a glance. -->

The Coaching Tool is clearer and faster to operate in 21.2. Until now, courses and persons were spread across separate views for coaches and owners. Anyone who had both roles had to switch between the views. Now all courses appear in a single list, and the **[«Roles»](https://docs.openolat.org/en/manual_user/area_modules/Coaching_Courses/#courses_filters){:target="_blank"}** filter narrows them down when needed. Under **«People»**, all coached participants are brought together. Master coaches now also see their courses and their participants.

Instead of large launchers, the start page shows a **[compact menu](https://docs.openolat.org/en/manual_user/area_modules/Coaching/#tools){:target="_blank"}** that adapts to the available space: expanded with a short description per entry or reduced as a list. The same navigation applies in the Course Planner. Menu items and widgets only appear when they match the role and the switched-on modules. From :octicons-tag-24: Release 21.2.1 onward, [absence managers](https://docs.openolat.org/en/manual_user/area_modules/Coaching/Who_Sees_What/#availability){:target="_blank"} only see the Coaching Tool if they also have a role in courses.

![Coaching Tool start page with expanded navigation and widgets](assets/212/coaching_tools_v4_en.png){ class="shadow lightbox" title="Coaching Tool start page with expanded navigation and widgets" }

The **[widgets](https://docs.openolat.org/en/manual_user/area_modules/Coaching/Widgets/#widgets){:target="_blank"}** on the start page are more compact: key figures appear as cards, the events widget pages through week by week, and the courses widget shows the ten most relevant courses instead of five. From the visiting card of a coached person, the new action **«Open in Coaching»** opens their view in the Coaching Tool in a new tab.

* * *

## MCP server

<!-- karte: Connect AI assistants securely to OpenOlat. -->

With the new **MCP server**, AI assistants such as Claude or ChatGPT connect directly to OpenOlat. Until now, only the general REST API was available for this. Via the Model Context Protocol (MCP), an AI assistant answers questions about courses, events and subscriptions, for example «What's coming up this week?». In projects, it can also create or change to-dos and other content on request. In doing so, it only sees and does what the person is allowed to do in OpenOlat.

Each person sets up access themselves with a personal **MCP token** and can revoke it at any time.

<!-- ![SCREENSHOT: Settings, MCP tab, «New MCP token» dialog](assets/212/XXXX.png){ class="shadow lightbox" title="SCREENSHOT" } -->

The MCP server is switched off by default. The Administration switches it on and uses **MCP profiles** to define which tools a role or person may use. Request limits and the audit log ensure control.

* * *

## Accessibility

<!-- karte: Easier to operate with keyboard and screen reader. -->

Anyone who operates OpenOlat with the keyboard or a screen reader reaches their goal more reliably in many places in 21.2. Until now, the Enter key in forms always triggered «Save», regardless of which button was selected. Now it triggers exactly that button.

Elsewhere, too, the **focus** stays where the work is done: in action menus, in tables and in dialogs. Tables have a new **sort menu** that shows the current sorting and is easy to operate with the keyboard. Numerous elements such as progress bars, time fields, sliders and the HTML editor are now labeled in a way that screen readers can understand.

![Course list with the open «Sort table» sort menu and a visible focus frame](assets/212/Table_sorting_menu_and_focus_frame_EN.png){ class="shadow lightbox" title="Course list with the open «Sort table» sort menu and a visible focus frame" }

* * *

## Topic broker: Specific dates and calendar

<!-- karte: Topics with specific dates, directly in the calendar. -->

In the **Topic broker**, participants select topics by priority, and OpenOlat calculates the enrollment from this. Until now, a topic only had one execution period. Now a topic can also consist of **specific dates**, for example, if several scheduled dates are planned for it. Each date can contain a location and a description. If topics must not overlap, OpenOlat also compares the individual dates and points out during topic selection when selected topics collide. At most one of them is then taken into account.

![Topic with several specific dates](assets/212/Topic_broker_specific_dates_EN.png){ class="shadow lightbox" title="Topic with several specific dates" }

The execution periods and dates now also appear in the **personal calendar**: during topic selection as a provisional reservation, after enrollment as confirmed events of the assigned topics.

![Personal calendar with provisional and confirmed events](assets/212/Topic_broker_blocked_and_enrolled_events_EN.png){ class="shadow lightbox" title="Personal calendar with provisional and confirmed events" }

* * *

## Uniform color system

<!-- karte: Uniform, easily readable colors everywhere. -->

Until now, every color selection in OpenOlat had its own color list. Now they all draw from a common **palette**, with the same color names everywhere and supplemented by the colors of the system layout. This applies, for example, to the calendar, projects, the page editor and badges. Existing colors are retained: the update assigns them to the matching hue, which may change slightly in the process.

![Uniform color selection, using a project event as an example](assets/212/Uniform_color_palette_calendar_event_EN.png){ class="shadow lightbox" title="Uniform color selection, using a project event as an example" }

All colors have been checked for good **readability**. Text on a colored background, focus frames and borders achieve sufficient contrast.

The **status colors** now also follow uniform rules. As a result, some familiar statuses change their color, for example in the learning path «Started» from yellow to blue and «To review» from green to yellow.

* * *

## Course Planner

### People

<!-- karte: All persons of the Course Planner at a glance. -->

Until now, members could only be displayed per implementation. Now the **[«People»](https://docs.openolat.org/en/manual_user/area_modules/Course_Planner_People/#people_list){:target="_blank"}** view, directly on the start page of the Course Planner, brings together all persons who have a role in a product implementation or in one of its elements, across all accessible implementations. Tabs filter by role, and a bulk action for contacting them is added. A click on a person shows their product implementations and bookings and, with the appropriate rights, also their credit points.

![«People» view in the Course Planner with filters and roles](assets/212/course_planner_people_list_v1_de.png){ class="shadow lightbox" title="«People» view in the Course Planner with filters and roles" }

### Configurable reports

<!-- karte: Create reports with a freely selectable time period. -->

Reports in the Course Planner and in the Coaching Tool have been extended with additional information and can now be created more flexibly. Until now, there was a separate template for each time period. Now each report exists only once, and when it is created, OpenOlat asks for the desired **time period**, for example the last four weeks, a fiscal year or all data. Anyone who regularly evaluates booking orders uses **«Only changes since»** to get only the new entries since a reference date. The title and info of the finished report show what was selected.

![Settings for a dynamic report in the Coaching Tool](assets/212/Coaching_dynamic_report_EN.png){ class="shadow lightbox" title="Settings for a dynamic report in the Coaching Tool" }

### Further improvements

* **[Color for products](https://docs.openolat.org/en/manual_user/area_modules/Course_Planner_Products/#create_product_color){:target="_blank"}:** Products can be marked with their own color, which also appears on the associated implementations and elements. Until now, the primary color applied everywhere.
* **Occupancy status:** The catalog and the Course Planner show at a glance whether places are still available or whether an offer is fully booked or overbooked.
* **[Widgets](https://docs.openolat.org/en/manual_user/area_modules/Course_Planner_Implementations/Overview/#tab_overview){:target="_blank"}:** The widgets for catalog, course content and members are clearer and show offers, courses and occupancy with the most important key figures and direct actions.
* **Customer number:** It is now clearly recognizable whether a customer number belongs to the person, to the billing address or to the organisation, also in the booking order report.
* **Product implementations:** This is the new name of the previous «Educational products» tab in user management. It also shows single course implementations and implementations in preparation.
* **Certification program:** Implementations are selected in the same dialog as in the Course Planner.
* **Import:** The import in the Course Planner reads times in English format with AM and PM.

* * *

## Courses and learning resources

### New selection dialog for learning resources

<!-- karte: Find and select learning resources faster. -->

Tabs such as «My tests» or «Shared with me», additional custom filters and a search function lead directly to the goal, and a click on the row is enough to select it.

From :octicons-tag-24: Release 21.2.1 onward, quality management uses this dialog as well, and the same rules as in the course apply to forms there and in the Course Planner. If a selected learning resource is not published or not intended for embedding, a tip recommends the status «Published» and the usage «Embedding».

![Selection dialog for test resource with tabs and (own) filters](assets/212/Selection_dialog_for_test_with_filters_EN.png){ class="shadow lightbox" title="Selection dialog for test resource with tabs and (own) filters" }

### Filters in Authoring

<!-- karte: Filter learning resources more precisely. -->

In Authoring, new filters help to find learning resources more precisely, for example by **reference**, **time period** or **execution period**. The filters can be shown when needed. OpenOlat now remembers which filters are visible, in all tables with saved settings. Until now, they were hidden again the next time the table was opened.

### Sorting of the course list

<!-- karte: Important courses are at the top. -->

Course lists can now be sorted so that the important courses are at the top. **[«Most used»](https://docs.openolat.org/en/manual_user/area_modules/Courses/#sort){:target="_blank"}** shows courses first that were launched often and recently, **«Newest»** shows courses with a new membership. **«Relevance»** combines both and brings new courses to the top first. This applies in «My courses», in Authoring and in the Coaching Tool. In return, the previous options «Last visited», «Creation date» and «Last modified» are no longer available in «My courses».

### Default values for the Structure course element

<!-- karte: Preconfigure Structure elements uniformly. -->

The Administration now defines what a newly created **Structure** course element looks like, for example with an automatic overview and in one or two columns. Until now, these values were fixed. The default also applies to the top element of every new course. Existing structures do not change.

### Further improvements

* **[Course calendar](https://docs.openolat.org/en/manual_user/learningresources/Course_Settings_Toolbar/#calendar){:target="_blank"}:** A new option in the toolbar allows coaches to create, change and delete events in the course calendar. Until now, only owners were allowed to do this.
* **Embedded learning resources:** Course elements such as Form, Survey, SCORM or Wiki display the embedded learning resource uniformly. If it is missing, it can be selected, created or imported directly.
* **Delete and restore:** After deleting or restoring, the learning resource closes automatically. The status «Trash» is now called «Deleted».
* **edu-sharing:** OpenOlat supports edu-sharing 10 and detects the version itself. Content from edu-sharing is displayed more securely.

* * *

## e-Assessment and testing

### Safe Exam Browser: one dialog per cause

<!-- karte: Clear notices when starting with SEB. -->

If an exam cannot be started with the **Safe Exam Browser**, participants now see exactly what the cause is. Until now, OpenOlat always showed the same error message. Now a separate, neutral notice appears for each cause: when the Safe Exam Browser is missing, outdated or uses a different configuration. Each notice names the next step, for example the required version. This applies in assessment mode and in assessment inspection.

<!-- ![SCREENSHOT: «Please update the Safe Exam Browser» dialog with minimum version](assets/212/XXXX.png){ class="shadow lightbox" title="SCREENSHOT" } -->

### Further improvements

* **Correction tool:** Correcting an answer locks it for everyone else, regardless of whether they correct by «Questions» or by «Participants». This way, no one overwrites someone else's correction.
* **AI correction:** If a free-text answer contains instructions to the AI, OpenOlat rejects it with a notice. Implausibly high scores are capped.

* * *

## UX, Usability

* **Status selection:** Statuses appear in the selection with a colored icon instead of a colored background.
* **Tables without multiple selection:** The column header no longer shows a prohibition icon.
* **Tags:** Selected tags are applied immediately, and the «Apply» button is no longer needed.
* **Empty Screens:** Notices in empty lists adapt to the available space, for example in widgets, tables and forms.
* **Roles:** The roles appear in the same order everywhere in user management. «All system users» is now called «All roles».
* **Deleted accounts:** Deleted accounts appear as «Unknown user» instead of «unknown user».
* **User portraits:**
    * Tables show the column uniformly with the tooltip «User portrait», and the Excel export does not contain it.
    * The «People» view in the Coaching Tool and in the [Course Planner](https://docs.openolat.org/en/manual_user/area_modules/Course_Planner_People/#people_list_columns){:target="_blank"} shows the user portrait. In the Coaching Tool, the «Status» column is hidden by default for this (:octicons-tag-24: Release 21.2.1)

* * *

## Other, in brief

* **Languages and wording:** Around 440 texts in German and English have been harmonized. French, Italian, Slovak, Polish and Spanish are fully up to date with 21.2.
* **Projects:** Notes now also show tables, strikethrough text and task lists in the read view. When objects are linked, events appear with date and time.

* * *

## Administrative / Technical

* **Database:** OpenOlat only supports PostgreSQL and Oracle. Installations with MySQL must migrate to PostgreSQL before the update.
* **Java and Tomcat:**
    * OpenOlat 21.2 requires Java 25 and Tomcat 11.
    * With Tomcat 11, a click on the image of a tile in the catalog opens the taxonomy level again, also in the web catalog (:octicons-tag-24: Release 21.2.1)
* **System layouts:** Custom system layouts must be adapted to the new color system and built with Dart Sass 1.97.1 or later. If this fails, the previous CSS is retained.
* **Monitoring:** The new endpoint `/metrics` provides key figures in Prometheus format. It is switched off by default and can only be reached from allowed IP addresses.
* **WebSocket:** The new module reports changes to the browser immediately. It is switched off by default, and the proxy must let WebSocket connections through.
* **REST API:**
    * Reports of the Course Planner can be retrieved via REST, and users can be queried by modification date.
    * The session statistics only count real clicks. Charts of the five-minute value drop to the real click count after the update.
    * Microsoft Teams meetings of events can be read, created, changed and deleted with all settings of the user interface (:octicons-tag-24: Release 21.2.1)
* **Quality management:** The start trigger «Daily» for data collection generators is no longer available. The update switches off affected generators.
* **Taxonomy:** The taxonomy import reads ZIP, Excel and CSV. The import via a text field is no longer available.
* **Libraries:** Hibernate 7.4.17, Spring 7.0.11, Infinispan 16.3.2 and Apache POI 6.0.0, among others, have been updated.

* * *

## System administrators: Activate / configure new features

!!! note "Before updating to 21.2: Server and surrounding systems"

    The following work outside of OpenOlat is required for an update to Release 21.2:

    * [x] Migrate the database from MySQL to PostgreSQL before the update and adjust `db.vendor`
    * [x] Install Java 25 and Tomcat 11 before the update
    * [x] Adapt custom system layouts to the new color system and rebuild them with Dart Sass 1.97.1 or later
    * [x] Let WebSocket connections to `/ws/notifications` through in the reverse proxy
    * [x] Connect monitoring to the `/metrics` endpoint if needed and block the path in the reverse proxy

!!! note "Checklist after updating to 21.2"

    The following features have to be activated or configured in the `Administration` after an update to Release 21.2:

    * [x] Switch on the MCP server, check self-service and MCP profiles, the four default profiles are switched off: `Core configuration > MCP server`
    * [x] Switch on WebSocket: `Core configuration > WebSocket`
    * [x] Check the rights of course planners, the remaining rights are «View course progress and status», «View events and absences» and «View credit points»: `Modules > Course Planner > Course planner`
    * [x] Define the default values for the Structure course element: `Modules > Course elements > Structure`
    * [x] Check the edu-sharing version, define the display of content and the allowed hosts: `External tools > edu-sharing`
    * [x] Activate the customer number if needed, the columns now distinguish user, invoice and organisation: `Modules > Organisations`
    * [x] [Check the rights «Pending course booking orders» and «Booking orders report», they control the menu items in the Coaching Tool](https://docs.openolat.org/en/manual_user/area_modules/Coaching/Who_Sees_What/#visibility){:target="_blank"}: `Modules > Organisations`
    * [x] Enter technical users for retrieving reports: `Modules > Course Planner > Reports via REST`
    * [x] Check the user property customer number for the booking list: `Customizing > User Properties > Contexts`
    * [x] Delete the removed color list properties: `olat.properties` (`color.list`, `color.default`, `ceditor.table.styles`, `video.marker.styles`)
    * [x] Switch on the `/metrics` endpoint if needed and define access: `olat.properties` (`metrics.enabled`, `metrics.allowed.ips`, `metrics.token`)
    * [x] Adjust the weighting of the «Relevance» and «Most used» sortings if needed: `olat.properties` (`course.activity.halflife.days`, `course.newness.weight`, `course.newness.halflife.days`)

* * *

## Further information

* [YouTrack Release notes 21.2.1](https://track.frentix.com/releaseNotes/OO?q=fix%20version:%2021.2.1&title=Release%20Notes%2021.2.1){:target="_blank"}
* [YouTrack Release notes 21.2.0](https://track.frentix.com/releaseNotes/OO?q=fix%20version:%2021.2.0&title=Release%20Notes%2021.2.0){:target="_blank"}
