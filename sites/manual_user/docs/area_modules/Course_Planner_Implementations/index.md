# Course Planner: Implementations [:octicons-tag-16:{ title="from Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #implementations}

A product takes place several times, each time at a different time and with different participants. You plan each of these implementations separately in the Course Planner: its courses, events, members and its offer in the catalog. This page shows how you find and open an implementation and which of its tabs takes on which task.

![The Implementations button in the group Products & implementations on the Course Planner entry page leads to the list of all implementations](../assets/course_planner_implementations_v7_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }


## What is an implementation? {: #definition}

You carry out a product that consists of one or more courses several times. Each implementation takes place at its own time, and different participants take part in each one.

You assign one or more courses to each implementation. A course that several implementations use exists only once.

If a course is to be used several times and always in the same way, create it as a template. OpenOlat then creates a course from the template for each implementation (instantiation). You can also schedule the instantiation automatically for a point in time, for example a few days before an implementation starts. Until then, the owners of the template still work on the course, while you already prepare the organizational aspects of the implementation (events, catalog offer) in the Course Planner.

As a rule, all implementations of a product use the same courses. You can also adapt the content per implementation, though.

What an implementation may contain is defined by its element type. You choose the type when you create the implementation. System administrators define the types in the system administration: `Administration > Modules > Course Planner > Segment "Element types"`. They name a type freely. Your OpenOlat instance may therefore show other type names than the image below.

An implementation of type Single course consists of exactly one course, without further elements below it. For participants, it looks like a course: its info page shows the box "My course", see [Which info page participants see](#participant_info_page). Whether an implementation is of type Single course does not depend on the name of its type but on two settings that every element type has: "Subelements" is set to "No" (standalone, with no subelements), and "Content" is set to "Single course" (only one course). The table of element types shows both values in the columns of the same name.

![Only the element type in the last row has the value "No" in the column "Subelements" and the value "Single course" in the column "Content"](../assets/course_planner_implementations_element_types_v1_en.png){ class="shadow lightbox" title="Element types segment in the Course Planner module · 2026.10.09" }

### Which info page participants see {: #participant_info_page}

"Implementation" and "element type" are terms of the Course Planner. Participants know what they booked in the catalog and return there via `Catalog > "Your offer" > Learn more`. They see one of two boxes on the right of the info page. The table shows when which box appears and which button for leaving it contains:

| Box on the right | Appears on the info page | Button for leaving | Where participants open the info page |
|---|---|---|---|
| "My course" | of a course or of an implementation of type Single course | Participants who are not members of the course via an implementation: [Leave course](../../learningresources/General_Functions_Infopage/My_Course.md#leave_course), if the course allows it. Participants of an implementation of type Single course: [Cancel booking](../../learningresources/General_Functions_Infopage/My_Educational_Product.md#cancel_booking), if the offer allows it. Participants of an implementation with several courses cancel the whole implementation on its info page, see the next row. | in the catalog or under `Courses > My courses > Active` via "Learn more", in the course via the link "Info page" in the toolbar. If a course belongs to an implementation of type Single course and to no other element in the Course Planner, the last two ways open the info page of the implementation. |
| "My educational product" | of an implementation that is not of type Single course, only if participants can cancel | [Cancel booking](../../learningresources/General_Functions_Infopage/My_Educational_Product.md#cancel_booking), if the offer allows it | in the catalog, under `Courses > Educational products` or in the scope with the name of the implementation under `Courses`, each via "Learn more" |

What participants do on the info page is described in [General functions: Info page](../../learningresources/General_Functions_Infopage/index.md#get_started_my_course).


## The list of implementations {: #listing}

If you have selected the button "Implementations" on the entry page of the Course Planner, you are taken to a list of the implementations of all products. The "Product" column shows which product an implementation belongs to.

The list opens with the "Relevant" tab. The "Pending memberships" tab shows the implementations with pending memberships, the tabs "Preparation", "Provisional", "Confirmed", "Canceled" and "Finished" one status each and the "All" tab the whole list. Use filters such as "Product", "Type", "Execution period" or "Occupancy status" to narrow down the selection further.

![Opened Occupancy status filter with the values Number not specified, Minimum number not reached, Minimum number reached, Free seats available, Fully booked and Overbooked](../assets/course_planner_implementations_list_v2_en.png){ class="shadow lightbox" title="Implementations page in the Course Planner · 2026.09.30" }

Administrators and course planners, as well as product owners in their own products, can create, edit and delete implementations. Principals only see the implementations read-only. The complete overview is shown in the [rights matrix](../Course_Planner/index.md#rights_matrix) of the Course Planner.

Depending on your rights, the menu of the 3 dots at the end of a row offers actions such as "Copy element", "Members management", "Export" and "Delete". How the export works is described in [Course Planner: Import / Export](../Course_Planner_Import_Export/index.md#export_entry_points).

You save frequently used filter combinations with "Save filter" as your own preset and reuse them. [:octicons-tag-16:{ title="from Release 20.3 (OO-9223)" }](https://track.frentix.com/issue/OO-9223){:target="_blank"}

![The menu of the three dots to the right of the filters contains the Save filter action, which keeps a filter combination as your own preset](../assets/course_planner_implementations_list_filter_v2_en.png){ class="shadow lightbox" title="Implementations page in the Course Planner · 2026.10.09" }

Via "Displayed columns" you additionally show the columns "Subjects" and "Subject paths", which are hidden by default, between the columns "Status" and "Calendar". System administrators maintain the subjects themselves in the system administration under `Administration > Modules > Taxonomy`. [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9392)" }](https://track.frentix.com/issue/OO-9392){:target="_blank"}

### Bulk action "Change type" [:octicons-tag-16:{ title="from Release 21.0 (OO-9583)" }](https://track.frentix.com/issue/OO-9583){:target="_blank"} {: #change_type}

By activating the checkbox in the first column you select several implementations. The action "Change type" then appears above the table, next to the bulk actions "Create to-dos", "Export" and "Delete". In the dialog you choose the new element type and confirm with "Change type". Only types that fit the selected elements are offered.

The same action is available in the search of the Course Planner and in the "Structure" tab of an implementation.

![Three selected implementations with the "Change type" action displayed and the dialog for choosing the new element type](../assets/course_planner_implementations_change_type_v1_en.png){ class="shadow lightbox" title="Change type dialog on the Implementations page" }


## Navigation in the implementations [:octicons-tag-16:{ title="from Release 20.0 (OO-8128)" }](https://track.frentix.com/issue/OO-8128){:target="_blank"} {: #navigation}

Once you have opened an implementation, you move within it, to its neighbours and to its product as follows:

- **Product**: The field with the reference of the product to the left of the title leads to the product with one click. If the product has a [color](../Course_Planner_Products.md#create_product_color), the field appears in this color, in the header of the implementation and of each of its elements. [:octicons-tag-16:{ title="from Release 21.2 (OO-8355)" }](https://track.frentix.com/issue/OO-8355){:target="_blank"}

- **Go to…**: With the button at the top right you jump to an element within the implementation.

- **Arrows**: With the four buttons with arrows at the top right you switch between implementations and elements. The two outer ones lead to the previous or next implementation, the two inner ones to the previous or next element within the implementation. When you point at an arrow, its label appears, for example "Next implementation" or "Next element".

- **Tabs**: In the tabs you configure the implementation. What each tab is for is shown in the table [Tabs of an implementation](#tabs).

- **Headings**: A click on the heading of a widget leads directly to the corresponding tab.

![The colored field with the reference leads to the product, Go to… and the arrow buttons switch between elements and implementations, tabs and widget headings lead to the sections](../assets/course_planner_implementations_navigation_v4_en.png){ class="shadow lightbox" title="Header of an opened implementation · 2026.12.14" }


## Tabs of an implementation {: #tabs}

The tabs are listed in the order in which OpenOlat shows them. If a tab is missing, the last column names the condition under which it appears.

Tab | What for | Appears
---------|----------|----------
[Overview](Overview.md) | See at a glance what is coming up in the implementation: events, members, content, catalog and to-dos. | always
[Structure](Structure.md) | Create, edit and move the elements of the implementation in a tree structure. | if the element type allows sub-elements
<a id="tab_content"></a>[Content](Content.md) | Define which courses or course templates the implementation works with, and create courses from a template. | if the element type allows courses or a course is already assigned to the implementation
[Events](Events.md) | Plan, import and copy the events of the implementation. | if the module "Events and absences" is switched on
[Members](Members.md) | Add and invite participants and other members, and confirm their membership. | always
[To-dos](Todos.md) | Create, assign and track tasks for the implementation. | if you may see the to-dos of the element
[Catalog](Catalog.md) | Create an offer so that the implementation can be booked in the catalog, with booking order forms and the list of booking orders. | only for the implementation itself, if access control and Catalog V2 are switched on
[Settings](Settings/index.md) | Define metadata, infos, execution period, automation, assessment and options. | always
[Absences](Absences.md) | See the attendance of all participants of the implementation. | if absences are switched on for the element
[Reports](Reports.md) | Create Excel files with the data of this implementation only. | only for the implementation itself


## Actions outside the tabs {: #actions}

Two actions are not in a tab but in the menu of the 3 dots. You find "Copy element" in the list at the end of a row, "Delete" there and additionally at the top right of an opened implementation.

Action | What for
---------|----------
[Copy element](Copy.md) | Copy an implementation for the next run, optionally with course content, events, to-dos, room bookings and coaches; the copy never takes over participants.
[Delete](Delete.md) | Remove an implementation that does not take place or was created by mistake.


## Further information {: #further_information}

**Mentioned on this page**<br>
[General Functions: Info Page >](../../learningresources/General_Functions_Infopage/index.md)<br>
[Info page: My course >](../../learningresources/General_Functions_Infopage/My_Course.md)<br>
[Info page: My educational product >](../../learningresources/General_Functions_Infopage/My_Educational_Product.md)<br>
[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)

**Further reading**<br>
[Implementations: Overview >](Overview.md)<br>
[Implementations: Structure >](Structure.md)<br>
[Implementations: Content >](Content.md)<br>
[Implementations: Events >](Events.md)<br>
[Implementations: Members >](Members.md)<br>
[Implementations: To-dos >](Todos.md)<br>
[Implementations: Catalog >](Catalog.md)<br>
[Implementations: Settings >](Settings/index.md)<br>
[Implementations: Absences >](Absences.md)<br>
[Implementations: Reports >](Reports.md)<br>
[Implementations: Copy element >](Copy.md)<br>
[Implementations: Delete >](Delete.md)<br>
[How do I create my first OpenOlat course? >](../../../manual_how-to/my_first_course/my_first_course.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)

[To the top of the page ^](#implementations)
