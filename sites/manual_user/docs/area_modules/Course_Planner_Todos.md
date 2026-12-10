# Course Planner: To-dos [:octicons-tag-16:{ title="from Release 21.0 (OO-9417)" }](https://track.frentix.com/issue/OO-9417){:target="_blank"} {: #course_planner_todos}

In the Course Planner, every task (to-do) belongs to an element, for example to an implementation or to one of its subordinate elements. You create to-dos in the "To-dos" tab of an element or with a bulk action for several implementations at once. The central overview and the "To-dos" tab of a product bring the to-dos together, without you having to open individual elements. The to-do widget shows open and overdue to-dos at a glance.

The to-dos in the Course Planner are visible to administrators, course planners, product owners, element owners and principals. What each role may do with them is described under [Permissions](#todo_permissions).

![The To-dos button in the group Oversight leads to the list of all to-dos, the highlighted to-do widget shows with My to-dos, Open and Overdue what needs to be done first](assets/course_planner_todos_entry_v3_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }


[To the top of the page ^](#course_planner_todos)

---


## To-do widget [:octicons-tag-16:{ title="from Release 21.0 (OO-9422)" }](https://track.frentix.com/issue/OO-9422){:target="_blank"} {: #todo_widget}

The To-do widget shows at a glance which tasks require your immediate attention. It is located on the entry page of the Course Planner below the navigation. You find the same widget in the "Overview" tab of a product and of an element. There it shows only the to-dos of this product or of this element.

Above the table, three key figures appear as cards by default:

* **My to-dos**: to-dos with status "Open" or "In progress" for which you are assigned or delegated.
* **Open**: to-dos with status "Open".
* **Overdue**: to-dos with status "Open" or "In progress" whose due date has passed.

A click on a card opens the to-do list with the matching filter.

The first card is the main figure, by default "My to-dos". It determines which to-dos the table below lists. By default, the table shows 10 to-dos; if not all rows fit into the tile, scroll within the table. The columns are Title, Priority, Due date and Due; dates that have passed appear in red. A click on the title opens the to-do. With the circle in front of the title you mark a to-do as done directly in the widget. The circle can be clicked if you are allowed to edit the to-do.

Below the table, the widget states for example "10 of 14 – My to-dos": it shows 10 of the 14 to-dos of the main figure. If the main figure has no to-dos, it states: No to-dos in "My to-dos", with the hint that you set the main figure in the settings. For "My to-dos" this means: no to-do with status "Open" or "In progress" is assigned or delegated to you. If you want to see all open to-dos, for example, choose "Open" as the main figure. The "Show all" button opens the to-do list with the "All" filter. [:octicons-tag-16:{ title="from Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

You set the main figure, the further key figures and the number of entries, 5 to 15, via the gear :o_icon_o_icon_customize: "Change settings". The settings apply only to you; for another person, the same widget can show more or fewer entries. How cards, main figure and settings work together is described in [Overview pages and widgets](../basic_concepts/Dashboard_Concept.md#key_figures), the settings themselves in [Change tile settings](../basic_concepts/Dashboard_Concept.md#widget_settings).

The widget shows the to-dos of the Course Planner. All your to-dos, wherever they come from, are in the personal tool [To-dos](../personal_menu/To-Dos.md). It combines personal to-dos, to-dos from courses and from the course element Task, from implementations of the Course Planner, from projects and from quality management in one list. Listed are the to-dos for which you are assigned or delegated. For to-dos of the Course Planner you only change the status there; you edit all other details in the Course Planner.

!!! note "Edit overview"
    Like every widget on an overview page, the to-do widget can be shown and hidden via "Edit overview".


[To the top of the page ^](#course_planner_todos)

---


## Central to-do overview [:octicons-tag-16:{ title="from Release 21.0 (OO-9418)" }](https://track.frentix.com/issue/OO-9418){:target="_blank"} {: #central_overview}

The central to-do overview brings together the to-dos of all products and elements to which you have access in the Course Planner in one table. You open it on the entry page of the Course Planner with the button "To-dos" in the group "Oversight":<br>
`Course Planner > To-dos`

In the overview you edit, delete and restore to-dos. You create new to-dos on an element (see ["To-dos" tab on an element](#element_tab_todos)) or for several implementations at once (see [Create to-dos directly for several implementations](#bulk_create)).

The same table for a single product is shown in the "To-dos" tab of the product. There the "Product" column is hidden by default.

![All to-dos with the Product and Element columns, the quick filters from All to Deleted and the due dates](assets/course_planner_todos_overview_v2_en.png){ class="shadow lightbox" title="To-dos page in the Course Planner · 2026.10.02" }


### Predefined filters {: #predefined_filters}

Use the quick filters to narrow the view thematically:

| Filter | Shows |
|---|---|
| All | All to-dos except the deleted ones |
| My to-dos | To-dos for which you are assigned or delegated, preset to the statuses "Open" and "In progress" |
| Open | To-dos with status "Open" |
| Overdue | To-dos whose due date has passed |
| Not assigned | To-dos without an assigned person |
| Done | To-dos with status "Done" |
| Deleted | Deleted to-dos |


### Table columns {: #table_columns}

Use the gear symbol to choose which columns are displayed. Shown by default:

* **Title**
* **Product** (the reference of the associated product)
* **Element** (the associated element with its reference)
* **Priority**
* **Due date** (the date that is set)
* **Due** (the distance to today, overdue entries in red)
* **Status**
* **Assigned**
* **Delegated**
* **Tags**

Optionally displayable: Expenditure of work, Start date, Done date, Creation date, Created by, Modified, Deleted on, Deleted by.


### Bulk action "Delete" {: #bulk_actions}

Activate the checkbox in the first column to select individual to-dos, or use the checkbox in the table header to select all to-dos of the current view at once. As soon as at least one to-do is selected, the bulk action "Delete" appears above the table.

After a confirmation prompt, OpenOlat deletes the selected to-dos that you are allowed to edit. Deleted to-dos are not permanently removed: they receive the status "Deleted" and remain viewable via the "Deleted" filter. In the "Deleted" view, the bulk action itself is not available. There you bring a deleted to-do back via "More actions" with "Restore".


[To the top of the page ^](#course_planner_todos)

---


## Create to-dos directly for several implementations [:octicons-tag-16:{ title="from Release 21.0 (OO-9539)" }](https://track.frentix.com/issue/OO-9539){:target="_blank"} {: #bulk_create}

In the implementation overview, in the "Implementations" tab of a product and in the "Structure" tab of an element, you use a bulk action to create the same to-do for several implementations or elements at once. OpenOlat creates a separate to-do for each selected row.

1. In the table, select the desired implementations (checkbox in the first column).
2. Above the table, click on "Create to-dos". The button appears if you are allowed to manage to-dos for at least one row of the table. The action skips selected rows without this permission.
3. Fill in the "Create to-dos" dialog. It does not contain a "Context" field: product and element result from the selected rows.

"Assigned" and "Delegated" are selection fields. The caret :o_icon_o_icon_caret: at the right edge marks them; a click on the field opens the list of selectable persons. The "Browse" button :o_icon_o_icon_browse: next to it opens the user search and helps when the list is long.

Every person you enter under "Assigned" or "Delegated" receives a single e-mail "New to-dos" for this action, listing all newly created to-dos, each with a link; you yourself receive none. If only one row is selected, the e-mail "New to-do" is sent. The rules are described under [When OpenOlat sends e-mails about to-dos](../basic_concepts/To_Dos_Basics.md#notifications). [:octicons-tag-16:{ title="from Release 21.1 (OO-9731)" }](https://track.frentix.com/issue/OO-9731){:target="_blank"}

The remaining fields of the dialog are described under [Creating a to-do](#create_todo). OpenOlat calculates a relative date for each selected implementation from its own implementation period. The dialog therefore shows no calculated date.

![Two selected implementations, the "Create to-dos" button above the table and the dialog without a Context field](assets/course_planner_todos_bulk_create_v2_en.png){ class="shadow lightbox" title="Create to-dos dialog in the implementation overview · 2026.10.02" }

!!! info "Important"
    The selection fields "Assigned" and "Delegated" only show persons who are element owner or course owner in all selected implementations. In addition, there are the product owners as well as the course planners and administrators of the organisation of the product.


[To the top of the page ^](#course_planner_todos)

---


## "To-dos" tab on an element {: #element_tab_todos}

Every element in the Course Planner has a "To-dos" tab. There you create, edit and manage tasks that are assigned to this element. The "Create to-do" button is visible to persons who are allowed to edit the element.

For products with several levels, you determine the scope of the list with the "All levels" and "This level" switches: "All levels" additionally shows the to-dos of all subordinate elements, "This level" only those of the element you opened.

Persons who are allowed to edit the element see the "New" marker next to the title of to-dos that were created since the last time the "To-dos" tab was opened in the same implementation.

![The All levels and This level switches, the quick filters and the "Create to-do" button](assets/course_planner_todos_element_tab_v2_en.png){ class="shadow lightbox" title="To-dos tab of an implementation · 2026.10.02" }


### Permissions {: #todo_permissions}

* **Administrators and course planners** create, edit, duplicate, delete and restore to-dos on the elements of the products they manage.
* **Product owners** can do the same on all elements of their products.
* **Element owners** can do the same on their elements.
* **Principals** can view to-dos but not edit them.
* **Assigned and delegated persons** change the status of the to-do in the personal to-do list, for example with "Start" or "Mark as done". This also applies to course owners without a role in the Course Planner, who have no access to to-dos there themselves.

### Creating a to-do {: #create_todo}

In the "To-dos" tab of an element, click on "Create to-do". The "Edit to-do" dialog opens and contains these fields:

* **Title** (mandatory field): Names the task.
* **Context**: The product and the element to which the to-do is assigned. The element you opened is preselected. For products with several levels, administrators, course planners and product owners assign the to-do to a different element of the same implementation with "Change".
* **Tags**: Freely assignable keywords.
* **Assigned**: The person responsible for completing it. The field is not mandatory; you find to-dos without an assigned person via the "Not assigned" filter.
* **Delegated**: Execution can be delegated to other persons; responsibility remains with the assigned person. The same person cannot be assigned and delegated at the same time.
* **Status**: Sets the current processing state (Open, In progress, Done).
* **Priority**: Urgent, High, Medium or Low.
* **Start date and Due date**: Absolute or [relative to the implementation period](#relative_date).
* **Expenditure of work**: Estimated effort in weeks, days and hours, input format `3w 1d 6h`.
* **Description**: Additional information about the task.

For "Assigned" and "Delegated" you can select the element owners and course owners of the element, the product owners as well as the course planners and administrators of the organisation of the product. When you edit a to-do later, the dialog contains the same fields and below them the collapsible "Metadata" section. Under "Created" and "Last modified" it shows the date and the person.

Every person you newly enter under "Assigned" or "Delegated" receives the e-mail "New to-do" with a link to the to-do. If you enter yourself, no e-mail is sent. The rules are described under [When OpenOlat sends e-mails about to-dos](../basic_concepts/To_Dos_Basics.md#notifications).

![The fields of a to-do from Title to Description, below them the Context with the "Change" action and the Absolute and Relative switches](assets/course_planner_todos_edit_v2_en.png){ class="shadow lightbox" title="Edit to-do dialog when creating a to-do · 2026.10.02" }

!!! tip "More actions"
    The "More actions" symbol (three dots) at the end of a to-do row provides "Edit" and "Delete", in the "To-dos" tab of an element also "Duplicate". With "Duplicate" you copy an existing to-do together with its properties. For a deleted to-do, "Restore" appears. These actions require editing permissions.


#### Overview of the to-do statuses {: #todo_status}

| Status | Meaning |
|---|---|
| Open | The task has been created but not yet started. |
| In progress | Work on the task has begun. |
| Done | The task is completed. |
| Deleted | The to-do is deleted, only visible in the "Deleted" filter and can be restored there. |


### Quick actions in the detail area [:octicons-tag-16:{ title="from Release 21.0 (OO-9563)" }](https://track.frentix.com/issue/OO-9563){:target="_blank"} {: #quick_actions}

Use the plus sign at the start of a row to expand the detail area of a to-do. It shows title, status and priority, who last updated the to-do, the tags and the description, start date, due date, the "Due" value and expenditure of work as well as the assigned and the delegated persons with their contact options. If start date and due date are both set, a progress bar appears in addition.

At the top right of the detail area you find the quick actions, depending on the status of the to-do:

* **Start** sets the status to "In progress". The action only appears with the status "Open".
* **Mark as done** completes the task. The action appears with the statuses "Open" and "In progress".
* **Edit** opens the dialog with all fields. This action is available in every status.

For a to-do that is done, only "Edit" therefore remains visible.

In the tables of the Course Planner, the quick actions appear for the roles that are allowed to edit the element (see [Permissions](#todo_permissions)). In the personal to-do list, they appear for the assigned and the delegated person; there only the status can be changed in the dialog.

![An expanded completed to-do with last update, tags, dates, progress bar, assigned persons and the "Edit" action](assets/course_planner_todos_details_v2_en.png){ class="shadow lightbox" title="Expanded detail area in the To-dos tab · 2026.10.02" }


[To the top of the page ^](#course_planner_todos)

---


## Relative dates [:octicons-tag-16:{ title="from Release 21.0 (OO-9425)" }](https://track.frentix.com/issue/OO-9425){:target="_blank"} {: #relative_date}

When creating or editing a to-do in the Course Planner, you set "Start date" and "Due date" either absolutely as a fixed calendar date or relatively. A relative date refers to the implementation period of the element to which the to-do is assigned.


### Configuring a relative date {: #configure_relative_date}

Switch the "Start date" or the "Due date" from "Absolute" to "Relative". Use "Set rule" to open a small window and define there:

* **Reference date**: "Begin of the execution period" or "End of the execution period".
* **With offset** (optional): Activate this switch to specify a distance from the reference date. Without an offset, the reference date itself applies.
  * **Offset**: Number, "before" or "after" the reference date and the unit days, weeks, months or years.

Use "Apply" to save the rule and "Remove" to discard it.

If "With offset" is switched on, the window shows the resulting date under "Calculated date". If the element has no reference date, the option shows the note "No date". If the implementation period changes later, start date and due date adjust automatically. If you assign the to-do to a different element with "Change", the rule applies to the implementation period of that element.

![The "Relative" switch for start date and due date and the "Set rule" window with reference date, offset before or after and the units](assets/course_planner_todos_relative_date_v2_en.png){ class="shadow lightbox" title="Create to-dos dialog · 2026.10.02" }

!!! info "Important"
    For to-dos, relative dates exist only in the Course Planner. Personal to-dos and to-dos from projects, from courses, from the course element Task and from quality management have fixed calendar dates. A to-do of the Course Planner keeps its rule in the personal to-do list as well. Independently of to-dos, other functions work with their own relative deadlines, for example the [reminders](../learningresources/Course_Reminders.md) in a course.


[To the top of the page ^](#course_planner_todos)

---


## Further information {: #further_information}

[Course Planner: Overview >](Course_Planner/index.md)<br>
[Course Planner: Implementations >](Course_Planner_Implementations.md)<br>
[User tools: To-dos >](../personal_menu/To-Dos.md)<br>
[To-dos: basics >](../basic_concepts/To_Dos_Basics.md)<br>
[Module Course Planner (Administration manual) >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md)<br>
[Course Reminders >](../learningresources/Course_Reminders.md)

[To the top of the page ^](#course_planner_todos)
