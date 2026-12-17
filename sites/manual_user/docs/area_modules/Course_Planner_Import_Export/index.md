# Course Planner: Import / Export {: #import_export}

Products, implementations, and memberships can be exported and imported in the Course Planner via an Excel file. The import wizard validates the data at every step and shows exactly what will be created, changed, or ignored before execution [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9083)" }](https://track.frentix.com/issue/OO-9083){:target="_blank"}.

## Overview {: #overview}

Export and import complement manual data entry in the Course Planner: existing structures can be exported as an Excel file, edited in that file, and then imported again to create or update products, implementations, and memberships in bulk.

Export and import are intended for tasks that affect many objects at the same time. A single product, implementation or membership is easier to change directly in the user interface. Typical use cases are:

* creating many new products, implementations, and events at once
* coordinating the date, time, location, and rooms of several events
* checking the planning data: the import wizard checks a file completely and shows errors and warnings. If it is cancelled before the last step, it changes nothing.
* archiving a planning state as an Excel file. Courses and templates are contained in it by their reference: if a course or template with this reference exists exactly once on the instance, a new import links it again. The export contains no passwords. For new accounts, passwords can be set during the import, in an additional column after "Creation date" in the "Users" sheet. For existing accounts, this column must remain empty.
* setting up a demo or test environment, provided that organisations, element types, subjects, rooms, as well as courses and templates with the same references already exist there

!!! warning "Attention"

    An import changes many objects in one run. It is recommended to export the current state before every import and to check the overview of every step carefully. Ideally, test larger imports on a test instance first.

The following elements can be exported and imported:

* Products
* Implementations (elements, templates, courses, events)
* Memberships: which user belongs to an implementation or one of its elements, and in which role
* Accounts: the access of the users to OpenOlat, with username and profile data

How accounts and memberships belong together and what the import does with them is described in the section [Accounts and memberships](#accounts_memberships).

You start the import wizard on the Course Planner dashboard via the more-menu (⋮) at the top right:<br>
`Course Planner > More-menu (⋮) > Import`

![Import entry in the more menu at the top right](../assets/course_planner_import_v2_en.png){ class="shadow lightbox" title="Course Planner entry page · 2026.12.15" }

[To the top of the page ^](#import_export)

---

## Export [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9178)" }](https://track.frentix.com/issue/OO-9178){:target="_blank"} {: #export}

### Entry points {: #export_entry_points}

Export is available to course planners and administrators for all products and implementations, to product owners for their products and the implementations of these products, and to element owners for the implementations they own. You find it at several places in the Course Planner:

* On the "Products" and "Implementations" pages, which you open via the navigation of the Course Planner dashboard: in the more-menu (⋮) at the end of a row or as a bulk action: as soon as you have selected several entries, the "Export" button appears above the table
* On the page of a single product: in the more-menu (⋮) at the top right, as well as in the "Implementations" tab in the more-menu at the end of a row or as a bulk action
* On the page of a single implementation: in the more-menu (⋮) at the top right, regardless of which tab is open

Element owners export their implementations individually, via the more-menu at the end of the row or on the page of the implementation. The bulk action "Export" is available to course planners, administrators and product owners.

An export at implementation level contains the implementation with all elements, courses, templates and events below it, even when you export several selected implementations. Whether the memberships and accounts are included depends on your rights, see [Structure of the Excel file](#export_file_structure).

##### Products page, row menu
![Export action in the menu of the three dots at the end of a product row](../assets/course_planner_export_product_v2_en.png){ class="shadow lightbox" title="Product list of the Course Planner · 2026.12.15" }

##### Products page, bulk action
![Two selected products and the Export button above the list](../assets/course_planner_export_product_bulk_v2_en.png){ class="shadow lightbox" title="Product list with two selected products · 2026.12.15" }

##### Implementations page
![Two selected implementations with the Export button above the list, plus the Export action in the row menu](../assets/course_planner_export_implementation_v2_en.png){ class="shadow lightbox" title="List of implementations in the Course Planner · 2026.12.15" }

##### Page of an implementation
![Export action in the menu of the three dots at the top right of an implementation](../assets/course_planner_export_members_v2_en.png){ class="shadow lightbox" title="Page of an implementation · 2026.12.15" }

### Structure of the Excel file {: #export_file_structure}

The file name of the exported Excel file follows the pattern "CPL_Products_\<date and time\>".

The exported Excel file contains up to four sheets with data:

* **Products:** Title, Reference, ORG - Reference, Absences, Description, Creation date, Last modified
* **Implementations:** one row per object (implementation, element, template, course, or event), with object type, Reference, title, status, period, as well as type-specific fields such as calendar, absences, progress, or subject. The subject path starts with the taxonomy identifier ("\<Identifier\>:/\<Path\>") [:octicons-tag-16:{ title="from Release 21.0 (OO-9440)" }](https://track.frentix.com/issue/OO-9440){:target="_blank"}. If the module "Rooms" is switched on, the column "Rooms" follows the column "Location" and lists the booked rooms of the events in the format "building reference:room reference", several rooms separated by a semicolon. If the module is switched off, the column is missing. What the import does with this column is described in the section [Rooms of events](#import_rooms).
* **Memberships:** one row per membership, with the references of product, implementation and element ("PROD - Reference", "IMPL - Reference", "Reference"), the role and the username. The role is a fixed value, for example PARTICIPANT for participant; the [reference](../Course_Planner_Import_Export_Reference.md#enum_reference) lists all values.
* **Users:** one row per user who appears in the "Memberships" sheet: username, first name, last name, e-mail, organisation membership, account expiration [:octicons-tag-16:{ title="from Release 20.3.2 (OO-9438)" }](https://track.frentix.com/issue/OO-9438){:target="_blank"}, creation date

The export contains the "Memberships" and "Users" sheets only if the exporting person may see the administrative user properties, which include the username. Which roles may do so is set in the system administration: `Administration > Modules > Privacy`, option "Administrative user properties", see [Privacy](../../../manual_admin/administration/Modules_Privacy.md#data_privacy). An export without these two sheets cannot be imported again, because the import wizard requires at least four sheets.

In addition, every export file contains an "Export information" sheet with URL, OpenOlat version, export language, as well as date and name of the exporting person [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9217)" }](https://track.frentix.com/issue/OO-9217){:target="_blank"}.

!!! tip "Tip"

    For an import, it is recommended to first export the existing structure and use that file as a basis, rather than creating the file from scratch.

[To the top of the page ^](#import_export)

---

## Import wizard {: #import_wizard}

Only users with the role "Course planner" or "Administrator" may import. Only they see the "Import" entry in the more-menu of the Course Planner dashboard.

The import wizard opens as the dialog "Import/update elements of the Course Planner" and guides you through the review and execution of the import in five steps [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9191)" }](https://track.frentix.com/issue/OO-9191){:target="_blank"}. With the import, you adjust many products, implementations and memberships in one go. The import applies the file completely and consistently: all products, implementations, accounts and memberships of the file together. With the "Ignored" checkbox, you leave out individual rows that no other rows depend on. The "Start Import" button in the last step runs the import. It becomes active as soon as all rows of steps 2 to 5 are error-free. How to find and correct errors is described in the section [Handling errors and warnings](#errors_warnings).

### The reference links file and system {: #identifier_matching}

The import uses the reference to recognise whether a row updates an existing object or creates a new one. If it finds exactly one object with the same reference, it compares the values and shows the row as "Modified" or "No changes". If it finds none, it shows the row as "New", except for courses and templates. If it finds several, it reports "Reference: Value not unique".

The search area depends on the object:

* **Product:** among all products that are not deleted
* **Implementation:** within the specified product
* **Element:** within the specified implementation
* **Event:** in the whole system, by the reference of the event
* **Course and template:** in the whole system, by the reference of the learning resource. The import never creates courses or templates. If it finds no learning resource, it reports "Reference: \<value\> does not exist". If the learning resource is not yet linked to the parent element, it shows the row as "New" and links it during the import.

!!! warning "Attention"

    A reference cannot be renamed via the import. If the reference of an existing product, implementation, element, or event is changed in the Excel file, the import creates an additional object. The existing object remains unchanged. To update existing entries, keep the references from the export unchanged.

### Steps of the import wizard {: #import_steps}

Before the import creates or changes anything, you check the content of the file sheet by sheet. Steps 2 to 5 each show one sheet with the import status of every row: step 2 the "Products" sheet, step 3 "Implementations", step 4 "Users" and step 5 "Memberships". "Next" leads to the next step even if there are errors. The wizard shows the "Start Import" button at the bottom right in every step. It becomes active in the last step "Review memberships".

Every table has an "Ignored" column. With this checkbox, you take an error-free row out of the import that stands on its own: a product without implementations and memberships, an implementation or an element without memberships. The import applies all other rows. The wizard automatically marks a row with an error as "Ignored": it shows what you correct in the Excel file before you start the import. Likewise, you adjust rows with memberships in the file and upload it again, see [Handling errors and warnings](#errors_warnings).

### Step 1: Select file {: #step1}

Upload the Excel file with the data to be imported in the field "Import file".

You download an example file as a pattern for the structure via the link "Excel template". The link is located at "Import example", directly above the field "Import file". The example file shows a product with two implementations including elements, courses, templates and events, plus memberships and accounts. In the example file, sheets and columns have English names. This does not matter for the import, because it reads sheets and columns by their position.

![Conditions for the Excel file and the Excel template link under Import example](../assets/course_planner_import_excel_v3_en.png){ class="shadow lightbox" title="Select file step of the import wizard · 2026.12.15" }

!!! info "Important"

    The Excel file must meet the following conditions: all mandatory fields must be filled in (their column header carries an asterisk \*), references must be unique across the entire system, and organisations, element types, and subjects must already exist in the system. Only certain attributes can be updated, the import ignores all others. The column "Updatable" in the [reference](../Course_Planner_Import_Export_Reference.md#attribute_rules) shows which ones.

    In addition, the file needs at least four sheets, in the order of the export: the first for products, the second for implementations, the third for memberships and the fourth for accounts. The import reads the sheets by this order, not by their name. If the file has fewer than four sheets, the wizard reports: "The Excel file does not appear to be in the correct format for importing a product."

    Whether the sheet "Implementations" contains the column "Rooms" depends on the module "Rooms". If it is switched on, the export writes the column directly after the column "Location", and the import expects it there. If it is switched off, the column is missing in the export, and the import does not expect it. A current export therefore shows you which structure your instance requires. An older file, by contrast, may date from before the module was switched on or off.

    The example file always contains the column, there it is called "Rooms". If the column "Rooms" is missing in your export, delete the entire column "Rooms" in the example file before you fill in the file. Only emptying the cells is not enough. If the structure is not correct, all following columns shift by one position. The wizard then reports errors in the step "Review implementations" in columns that you have not changed, for example "ELEM Type - Reference: Value required".

### Step 2: Review products {: #step2}

The table shows all products from the Excel file with their import status: "No changes", "Modified", or "New". Predefined filters next to "All" allow the list to be narrowed down: by import status ("Modified", "New"), to ignored rows ("Ignored") or by the messages of a row ("With errors", "With warnings", "With changes").

The wizard highlights a row with an error and sets its "Ignored" checkbox automatically. As soon as you have corrected the file, you can start the import, see [Handling errors and warnings](#errors_warnings).

![Message that 1 product contains invalid data, below it the Ignored column: checked and locked for the product with an error, empty for the error-free new product, no checkbox for the status No changes](../assets/course_planner_import_products_v3_en.png){ class="shadow lightbox" title="Review products step of the import wizard · 2026.12.15" }

In the "Ignored" column, every row with the import status "New" or "Modified" has a checkbox. For a row with an error, the checkbox is already set and locked. For an error-free row, it is empty, and you can set it.

Directly in the wizard, you ignore a product that stands alone in the file, without implementations and memberships. You take a product with implementations or memberships out of the import in the Excel file: delete its row with everything that belongs to it and upload the file again, see [Handling errors and warnings](#errors_warnings).

### Step 3: Review implementations {: #step3}

Similar to step 2, but for the implementation structure (implementations, elements, templates, courses, events).

![Message that 3 elements contain invalid data, the rows with an error symbol automatically marked as Ignored](../assets/course_planner_import_implementations_v3_en.png){ class="shadow lightbox" title="Review implementations step of the import wizard · 2026.12.15" }

An additional "Object type" filter allows narrowing down by kind of object [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9210)" }](https://track.frentix.com/issue/OO-9210){:target="_blank"}.

In this step, the rows depend on each other: an element belongs to an implementation or to another element, a course, a template or an event belongs to an element. If you set the "Ignored" checkbox for an implementation, for example, the wizard also sets it for all rows below it and locks it there. The import then leaves out the implementation with its elements, courses, templates and events. Likewise, all rows below a row with an error count as ignored.

Directly in the wizard, you ignore implementations and elements without memberships in the file. You take an element with its participants out of the import in the Excel file: delete its rows in the "Implementations" sheet and the related memberships in the "Memberships" sheet, and upload the file again.

If the module "Events and absences" is switched off in the system administration, the wizard automatically marks events as "Ignored", and the import leaves them out. System administrators find the module under: `Administration > Modules > Events and absences`, see [Module Events and absences](../../../manual_admin/administration/Modules_Events_and_Absences.md#module_events_and_absences).

!!! info "Important"

    If a course is configured with the usage "Standalone", the wizard exceptionally shows administrators only a warning instead of an error. This way, older courses that have not yet been converted to the Course Planner can also be imported. For all other users, it is an error. Therefore, it is best to use courses with the usage "Use in Course Planner" [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9424)" }](https://track.frentix.com/issue/OO-9424){:target="_blank"}. Where the usage of a course is shown is described in [Creating Courses](../../learningresources/Creating_Course.md#purpose).

### Step 4: Review users {: #step4}

The table shows the accounts from the "Users" sheet with username, first and last name, e-mail, ORG - Reference and account expiration. The import creates new accounts and uses existing accounts with their data in the system. The filters are therefore limited to "All", "New", "Ignored", "With errors" and "With warnings". If the first and last name, organisation membership or account expiration of an existing account differ in the file, the import shows a warning and keeps the data from the system.

![Columns from Username to account expiration and an existing account with import status No changes and a warning for the account expiration](../assets/course_planner_import_users_v3_en.png){ class="shadow lightbox" title="Review users step of the import wizard · 2026.12.15" }

Every account needs at least one membership in the "Memberships" sheet, otherwise the username shows an error. Because every account has memberships, you take an account out of the import in the Excel file, together with its memberships. How the two sheets belong together is described in the section [Accounts and memberships](#accounts_memberships).

!!! info "Important"

    If the option "Mandatory" is switched off in the system administration under `Administration > Core configuration > E-mail`, the e-mail field can be left empty, see [Email Settings](../../../manual_admin/administration/E-Mail_Settings.md#email_address).

### Step 5: Review memberships {: #step5}

The table shows the memberships from the "Memberships" sheet with the references of product, implementation and element, the role and the username. The import adds new memberships to the existing ones: a user who is already a member in the system remains a member, even without a row in the file. The filters are limited to "All", "New", "Ignored" and "With errors", and a column with the error symbol counts the errors per row.

A membership shows an error if its product, implementation, element or account is missing from the file, contains an error or is ignored, see [Handling errors and warnings](#errors_warnings).

![Message that 3 memberships contain invalid data, and the inactive Start Import button](../assets/course_planner_import_memberships_v3_en.png){ class="shadow lightbox" title="Review memberships step of the import wizard · 2026.12.15" }

With "Start Import", the import creates the new objects and applies the changes of all steps. The button becomes active as soon as all rows of steps 2 to 5 are error-free.

### Accounts and memberships [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9224)" }](https://track.frentix.com/issue/OO-9224){:target="_blank"} {: #accounts_memberships}

If you enrol users in implementations with the import, you fill two sheets that belong together: the "Users" sheet says who the user is, the "Memberships" sheet says where they take part and in which role. An account is a user's access to OpenOlat, with username, profile data and organisation membership. A membership links an account to a role in an implementation or in one of its elements.

An example: Anna Muster is to take part in two implementations. In the "Users" sheet, she appears in a single row, with her username "amuster". In the "Memberships" sheet, she appears in two rows, one per implementation, both with the username "amuster" and the role "PARTICIPANT" (participant).

| | "Users" sheet | "Memberships" sheet |
|---|---|---|
| One row describes | one account | one user in one role in an implementation or an element |
| Rows per user | exactly one | one per implementation or element and role |
| Step in the import wizard | Step 4 "Review users" | Step 5 "Review memberships" |
| Import status "New" | The username does not yet exist in the system. The import creates the account. | The user does not yet have this role in the element. The import adds them as a member. |
| Import status "No changes" | The account exists. The import uses it but does not change it. | The user already has this role in the element. |

The two sheets are linked by the username. Every username in the "Memberships" sheet must appear in the "Users" sheet, and every account in the "Users" sheet needs at least one membership. If the counterpart is missing, the import reports an error for the username. If a user is not to be imported, remove their rows from both sheets, see [Handling errors and warnings](#errors_warnings).

### Rooms of events [:octicons-tag-16:{ title="from Release 21.0.1 (OO-9303)" }](https://track.frentix.com/issue/OO-9303){:target="_blank"} {: #import_rooms}

If you plan many events at once, you book their rooms in the same pass with the import. To do this, enter in the sheet "Implementations" for each event (object type EVENT) the references of the rooms it is to occupy. The corresponding column only exists if the module "Rooms" is switched on, see [Step 1](#step1). The import reads the references only in the rows of events. In the rows of implementations, elements, templates and courses, the column is empty in the export.

You enter a room with the reference of its building and its own reference, separated by a colon, for example "BG_1:AULA". A semicolon separates several rooms: "BG_1:AULA;BG_1:H101". The import removes spaces before and after a reference, "BG_1 : AULA" counts as "BG_1:AULA". The references of rooms that are already booked are in the export. You find all others in the Course Planner in the area [Rooms](../Course_Planner_Rooms.md#rooms): the list shows the reference and status of each room, the "Details" icon in the row of a room also the reference of its building. Both references are assigned by system administrators in the system administration in the [Rooms module](../../../manual_admin/administration/Modules_Rooms.md#rooms) under: `Administration > Modules > Rooms`.

!!! warning "Attention"

    The import replaces the room bookings of an event, it does not add to them. It books the rooms that are in the cell and removes every existing booking whose room is missing from the cell. An empty cell "Rooms" for an existing event therefore removes all room bookings of this event. The import wizard shows such a row as "Modified" in the step "Review implementations".

If a reference is unknown in OpenOlat, the import reports the error "Rooms: \<value\> does not exist" for a new event. For an existing event, it shows the same message as a warning with the addition "Change will not be applied": the event keeps its previous room bookings, and the import applies the other changes of the row. If an entry deviates from the format, for example "AULA" instead of "BG_1:AULA", it reports the error "Rooms: Invalid format".

The import only books new rooms that you can also select for an event in the user interface. If the cell contains an inactive room, the import reports the error "Rooms: Room inactive". A building can be limited to certain organisations via its [Organisational restriction](../../../manual_admin/administration/Modules_Rooms.md#building_org_restriction). If a room is in a building that is reserved for other organisations, the import reports the error "Rooms: Insufficient permissions". All errors concerning rooms lock the import until you have corrected the cell, see [Handling errors and warnings](#errors_warnings). The warning for an existing event lets the import proceed.

The check for inactive rooms and organisations applies to new bookings. Rooms that the event has already booked and that remain in the cell stay booked, even if they have become inactive or their building is now reserved for other organisations. The import also books a room that is already occupied at the time of the event. After the import, the area "Rooms" shows double bookings under "Room Scheduling" as [warnings](../Course_Planner_Rooms.md#warnings).

### Handling errors and warnings {: #errors_warnings}

The wizard shows every erroneous cell directly in the table with the column name and reason, for example "Reference: Value required" or "ORG - Reference: \<value\> does not exist". It highlights a row with an error and sets its "Ignored" checkbox automatically. The import applies the file as a whole: the "Start Import" button becomes active as soon as the rows of all steps are error-free. This way, the import creates every product together with its implementations from the file, and every implementation together with its memberships.

Above the table, a message states how many rows of the step are affected, for example "The import could not be completed: 3 products contain invalid data." The wizard shows this message during the check, before the import creates anything. The filter "With errors" shows the rows themselves. The column with the symbols for errors, warnings and changes counts them per row, for example "1/0/0". A click on the numbers lists the messages of the row, a click on a marked cell shows its message.

Warnings allow the import and indicate possible issues, for example when a value is too long and therefore gets shortened, or when an element has already been changed since the last export.

With the "Ignored" checkbox, you take error-free rows that no other rows depend on out of the import directly in the wizard. If implementations or memberships depend on a row, you take the row out of the Excel file together with these rows and upload the file again. The step "Review memberships" shows the connection: it reports an error for every membership of an ignored product, implementation, element or account, for example "Username: Has been ignored in "Users"".

How to correct the errors of a file:

1. Go through steps 2 to 5 with "Next", and in every step note the rows with errors using the filter "With errors".
2. In the Excel file, correct the erroneous values, or remove rows you want to take out of the import, together with their memberships.
3. Click "Back" until the step "Select file" is open, select the corrected file and click "Next". The wizard checks the new file from the beginning.

Alternatively, you can close the wizard with "Cancel" and start the import again with the corrected file. The Course Planner keeps its previous state.

The complete list of all error and warning codes can be found in the [Import/Export: Reference](../Course_Planner_Import_Export_Reference.md#errors_warnings_reference).

[To the top of the page ^](#import_export)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Import/Export: Reference >](../Course_Planner_Import_Export_Reference.md)<br>
[Module Privacy (Administration manual) >](../../../manual_admin/administration/Modules_Privacy.md)<br>
[Module Rooms (Administration manual) >](../../../manual_admin/administration/Modules_Rooms.md)<br>
[Course Planner: Rooms >](../Course_Planner_Rooms.md)<br>
[Module Events and absences (Administration manual) >](../../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Creating Courses >](../../learningresources/Creating_Course.md)<br>
[Email Settings (Administration manual) >](../../../manual_admin/administration/E-Mail_Settings.md)

**Further reading**<br>
[Modules: Overview (Administration manual) >](../../../manual_admin/administration/Modules/index.md)<br>
[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../Course_Planner_Implementations/index.md)<br>
[Import templates >](../../basic_concepts/Import_Templates.md)

[To the top of the page ^](#import_export)
