# Implementations: To-dos {: #element_tab_todos}

Every element in the Course Planner has a "To-dos" tab. There you create, edit and manage tasks that are assigned to this element. The "Create to-do" button is visible to persons who are allowed to edit the element.

You find the tab under:<br>
`Course Planner > Implementations > "your implementation" > Tab "To-dos"`<br>
The tab appears if you may see the to-dos of the element.

For products with several levels, you determine the scope of the list with the "All levels" and "This level" switches: "All levels" additionally shows the to-dos of all subordinate elements, "This level" only those of the element you opened.

Persons who are allowed to edit the element see the "New" marker next to the title of to-dos that were created since the last time the "To-dos" tab was opened in the same implementation.

![The All levels and This level switches, the quick filters and the "Create to-do" button](../assets/course_planner_todos_element_tab_v2_en.png){ class="shadow lightbox" title="To-dos tab of an implementation · 2026.10.02" }

## Permissions {: #todo_permissions}

* **Administrators and course planners** create, edit, duplicate, delete and restore to-dos on the elements of the products they manage.
* **Product owners** can do the same on all elements of their products.
* **Element owners** can do the same on their elements.
* **Principals** can view to-dos but not edit them.
* **Assigned and delegated persons** change the status of the to-do in the personal to-do list, for example with "Start" or "Mark as done". This also applies to course owners without a role in the Course Planner, who have no access to to-dos there themselves.

## Creating a to-do {: #create_todo}

In the "To-dos" tab of an element, click on "Create to-do". The "Edit to-do" dialog opens and contains these fields:

* **Title** (mandatory field): Names the task.
* **Context**: The product and the element to which the to-do is assigned. The element you opened is preselected. For products with several levels, administrators, course planners and product owners assign the to-do to a different element of the same implementation with "Change".
* **Tags**: Freely assignable keywords.
* **Assigned**: The person responsible for completing it. The field is not mandatory; you find to-dos without an assigned person via the "Not assigned" filter.
* **Delegated**: Execution can be delegated to other persons; responsibility remains with the assigned person. The same person cannot be assigned and delegated at the same time.
* **Status**: Sets the current processing state (Open, In progress, Done).
* **Priority**: Urgent, High, Medium or Low.
* **Start date and Due date**: Absolute or [relative to the implementation period](../Course_Planner_Todos.md#relative_date).
* **Expenditure of work**: Estimated effort in weeks, days and hours, input format `3w 1d 6h`.
* **Description**: Additional information about the task.

For "Assigned" and "Delegated" you can select the element owners and course owners of the element, the product owners as well as the course planners and administrators of the organisation of the product. When you edit a to-do later, the dialog contains the same fields and below them the collapsible "Metadata" section. Under "Created" and "Last modified" it shows the date and the person.

Every person you newly enter under "Assigned" or "Delegated" receives the e-mail "New to-do" with a link to the to-do. If you enter yourself, no e-mail is sent. The rules are described under [When OpenOlat sends e-mails about to-dos](../../basic_concepts/To_Dos_Basics.md#notifications).

![The fields of a to-do from Title to Description, below them the Context with the "Change" action and the Absolute and Relative switches](../assets/course_planner_todos_edit_v2_en.png){ class="shadow lightbox" title="Edit to-do dialog when creating a to-do · 2026.10.02" }

!!! tip "More actions"
    The "More actions" symbol (three dots) at the end of a to-do row provides "Edit" and "Delete", in the "To-dos" tab of an element also "Duplicate". With "Duplicate" you copy an existing to-do together with its properties. For a deleted to-do, "Restore" appears. These actions require editing permissions.

### Overview of the to-do statuses {: #todo_status}

| Status | Meaning |
|---|---|
| Open | The task has been created but not yet started. |
| In progress | Work on the task has begun. |
| Done | The task is completed. |
| Deleted | The to-do is deleted, only visible in the "Deleted" filter and can be restored there. |

## Quick actions in the detail area [:octicons-tag-16:{ title="from Release 21.0 (OO-9563)" }](https://track.frentix.com/issue/OO-9563){:target="_blank"} {: #quick_actions}

Use the plus sign at the start of a row to expand the detail area of a to-do. It shows title, status and priority, who last updated the to-do, the tags and the description, start date, due date, the "Due" value and expenditure of work as well as the assigned and the delegated persons with their contact options. If start date and due date are both set, a progress bar appears in addition.

At the top right of the detail area you find the quick actions, depending on the status of the to-do:

* **Start** sets the status to "In progress". The action only appears with the status "Open".
* **Mark as done** completes the task. The action appears with the statuses "Open" and "In progress".
* **Edit** opens the dialog with all fields. This action is available in every status.

For a to-do that is done, only "Edit" therefore remains visible.

In the tables of the Course Planner, the quick actions appear for the roles that are allowed to edit the element (see [Permissions](#todo_permissions)). In the personal to-do list, they appear for the assigned and the delegated person; there only the status can be changed in the dialog.

![An expanded completed to-do with last update, tags, dates, progress bar, assigned persons and the "Edit" action](../assets/course_planner_todos_details_v2_en.png){ class="shadow lightbox" title="Expanded detail area in the To-dos tab · 2026.10.02" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: To-dos >](../Course_Planner_Todos.md)<br>
[To-dos: basics >](../../basic_concepts/To_Dos_Basics.md)

**Further reading**<br>
[Course Planner: Implementations >](index.md)

[To the top of the page ^](#element_tab_todos)
