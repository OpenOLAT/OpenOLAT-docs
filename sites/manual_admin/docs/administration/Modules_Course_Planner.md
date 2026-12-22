# Module Course Planner {: #module_course_planner}

## Profile

Name | Course Planner
---------|----------
Available since | Release 13.0 (OO-3288)
Default setting | enabled
Controls | The "Course Planner" site with products, implementations and course planning: [Course Planner: Overview](../../manual_user/area_modules/Course_Planner/index.md)<br>The access of accounts of external systems to the Course Planner reports via the REST API: [Tab Reports via REST](#tab_reports_rest)
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Course Planner" module for? {: #purpose}

With the "Course Planner" module, system administrators set up the course planning for the whole instance:

* switch on the Course Planner
* define the presets for new courses and implementations
* determine the rights of course planners
* set up the element types
* select the accounts of external systems that start the reports via the REST API

You find the module in the system administration under:<br>
`Administration > Modules > Course Planner`

In the Course Planner, a product is the top level: it describes an educational offering with its structure, for example a training program. The implementations hang below the product, the elements of an implementation below it, and the courses are attached to the elements.

## Activation of the Course Planner {: #activation}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of the activation.

The Course Planner is switched on after a new installation. If your OpenOlat is not operated by frentix, system administrators switch it on or off themselves in the "Settings" tab with the switch [Module "Course Planner"](#enable_course_planner). When it is switched on, the "Courses" area can also show the products, see [Products in "Courses"](#product_in_my_courses).

[To the top of the page ^](#module_course_planner)

---

## Tab Settings {: #tab_course_planner}

In the "Settings" tab, system administrators switch on the Course Planner and define the presets with which new courses and implementations start. You find it in the system administration under: `Administration > Modules > Course Planner`. Next to "Settings", the tabs "Course planner", "Element types" and "Reports via REST" appear as soon as the module is switched on.

Five entry points open the same list of products and implementations:

* `Courses > Educational products` for participants
* `Coaching > Educational products` for coaches and course owners
* `Coaching > People > "Person" > Educational products` as a coach or a course owner
* the same path `Coaching > People > "Person" > Educational products` as a line manager or an education manager
* `User management > "Person" > Educational products` for user managers, roles managers, administrators and principals

The option [Products in "Courses"](#product_in_my_courses) turns the first entry point, `Courses > Educational products`, on or off.

![Five entry points lead to the same list of implementations, a click on the title opens their structure.](assets/modules_course_planner_entry_points_v1_en.svg){ class="shadow lightbox" title="Entry points to the list of implementations" }

### Module settings {: #module_settings}

#### Module "Course Planner" {: #enable_course_planner }

This switch turns the entire module on or off. If it is switched off, OpenOlat hides the other settings of this tab and the tabs "Course planner", "Element types" and "Reports via REST".

#### Products in "Courses" {: #product_in_my_courses }

All participants find the "Courses" area in the main navigation. If the option Products in "Courses" is selected under "Enable option", this area also shows the participants their products.

### Configuration {: #configuration_section}

#### Linked taxonomies {: #linked_taxonomies }

From the taxonomies created in the "Taxonomy" module, you can select those that should also be available in the Course Planner.

!!! tip "Tip"

    The taxonomies selected here should be the same as those used in the catalog. Only then can these taxonomies be searched for in the catalog.

### Default settings [:octicons-tag-16:{ title="from Release 21.1 (OO-9756)" }](https://track.frentix.com/issue/OO-9756){:target="_blank"} {: #default_settings}

New courses and implementations start with the values you define here once. Whoever creates them does not have to adjust each one individually. The default values apply to courses and implementations that are newly created after the change.

![Default settings with the usage for new courses, the options for the info page and the roles for Meet your teachers](assets/modules_course_planner_settings_v1_en.png){ class="shadow lightbox" title="Settings tab in the Course Planner module · 2026.10.09" }

#### Usage for new courses {: #default_purpose_new_courses }

A course is either standalone or intended for integration into a product. Here you define which usage is preselected for a new course.<br>
**Standalone**: An independent course has its own member administration. How participants gain access is defined in the course by the setting "Access for participants" in the "Share" tab: with "Private", course owners, for example, enter them as members; with "Bookable and open offers", they book the course themselves, for example with an access code or via the catalog ([Access configuration](../../manual_user/learningresources/Access_configuration.md)).<br>
**Use in Course Planner**: If the course is integrated into a product, the Course Planner assigns and manages the memberships. The course then does not require a second, independent membership administration.

!!! tip "Tip"

    If the Course Planner is used extensively, the setting "Use in Course Planner" is recommended here.

#### Display on info page {: #default_display_on_info_page}

Here you define which sections the info page of a new implementation shows: "Outline", "Events", "Meet your teachers" and "Certificate". By default, all four options are selected. There is no default value for "Credit points", the option is selected for each implementation individually.<br>
"Meet your teachers" counts as selected for new implementations as long as at least one role is selected under "Members displayed as teacher". If new implementations are to start without this section, select no role there.

#### Members displayed as teacher {: #default_taught_by}

Here you define which roles a new implementation shows in the "Meet your teachers" section: "Teachers in events", "Coaches" or "Course owners". The same roles are preselected when someone selects "Meet your teachers" again in an existing implementation. By default, "Teachers in events" and "Coaches" are selected.<br>
How the display settings of an individual implementation are changed is described in [Course Planner: Implementations](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Infos.md#tab_settings_infos).

!!! info "Default values for the info page only affect new implementations"

    The two default values for the info page apply to implementations and elements that are created after the change. Existing implementations keep their own setting, and a copy adopts the setting of the original. Courses do not adopt these values, you define their default values for the info page in the [Module Course](Modules_Course.md#default_settings).

[To the top of the page ^](#module_course_planner)

---

## Tab Course planner {: #tab_course_planner_role}

In the "Course planner" tab you define what course planners see about the members of their products in the Course Planner: which columns their reports contain and whether they can read the credit points of a person. At the top, the tab shows the "Organisation role" with the fixed value "Course planner", below it the list "Rights". It appears as soon as the module is switched on.

### Rights [:octicons-tag-16:{ title="from Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} {: #user_overview }

The list "Rights" contains three checkboxes: "View course progress and status", "View events and absences" and "View credit points". By default, the first two are set, "View credit points" is not.

The first two rights determine which columns the [Booking orders report](../../manual_user/area_modules/Reports_BookingOrders.md) in the Course Planner contains:

- **View course progress and status**: the columns from "Score" to "Last visit", including "Success status", "Progress" and "Certificate".
- **View events and absences**: the columns "Units", "Attended", "Not excused", "Authorized" and "Dispensed".

If one of these two rights is not selected, its columns are missing in all reports of the category Booking orders.

If "View credit points" is set, course planners see the tab "Credit points" in the detail view of a person under `Course Planner > People` and read their credit points there. The prerequisite is the activated [credit points module](e-Assessment_Credit_Points.md). Without the checkbox, the tab is missing. Product owners without the role course planner do not see the tab even with the checkbox. The checkbox only applies in the Course Planner; you set the right of the same name for coaches in Coaching on the organisation or on a role. More about this under [Course Planner: People](../../manual_user/area_modules/Course_Planner_People.md#tab_credit_points).

[To the top of the page ^](#module_course_planner)

---

## Tab Element types {: #tab_element_types}

### Element type overview [:octicons-tag-16:{ title="from Release 21.0 (OO-8924)" }](https://track.frentix.com/issue/OO-8924){:target="_blank"} {: #element_types_overview}

Element types define which elements a product can contain and give these elements a meaning. A hierarchical structure can be mapped when creating the element types. An example of a hierarchical product: a training program contains semesters, a semester contains modules, a module contains courses.

The overview table shows all element types that have been created. An element type is edited via the :o_icon_o_icon_edit: symbol. You copy or delete the type via the more menu (⋮) of the row.

**Table columns:**

| Column | Meaning |
|---|---|
| Title | The name of the element type |
| Reference | The unique value that distinguishes the element type from types with the same name |
| State | Whether the type is available for selection for new elements: "Active" or "Inactive" |
| For use as | Function of the element type in the product: "Implementation", "Element" or "Implementation or element (legacy)" |
| Subelements | Whether elements of this type can contain subelements |
| Content | Which course content elements of this type carry: "No content", "Single course" or "Course bundle" |
| #Uses | Number of elements of this type present in the system |
| #Parents | Number of superordinate element types that allow this type as a child element |
| #Children | Number of element types defined as child elements of this type |

![Overview table of the element types with usage, subelements, content and number of uses, above it the buttons for creating new types](assets/modules_course_planner_element_types_v2_en.png){ class="shadow lightbox" title="Element types tab in the Course Planner module · 2026.10.09" }


[To the top of the page ^](#module_course_planner)

---


### Create and edit element types {: #create_element_types}

Two buttons create new element types: "Create type for implementation" and "Create type for element". The button you choose determines the use of the type and cannot be changed in the dialog. An existing type is opened via the :o_icon_o_icon_edit: symbol.

![Title, reference, description, the features and the configuration of subelements and content of a new type for implementations](assets/modules_course_planner_element_type_create_v1_en.png){ class="shadow lightbox" title="Dialog Create type for implementation" }

#### Title (mandatory field) {: #element_type_title }

The name of the element type that is shown in the selection when an element is created.

#### Reference (mandatory field) {: #element_type_identifier }

A unique value that distinguishes elements with the same title. Appears as a selection option when a new element is created.

#### CSS class {: #element_type_css_class }

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of creating custom layouts.

Use the "CSS class" field to define your own layout for elements of this type.

#### Description {: #element_type_description }

Explanatory text for the element type.

#### Features {: #element_type_features }

* **Absences**: Course planners get the "Absences" tab on elements of this type and can view the absences of all participants. Prerequisite: the [Module Events and absences](Modules_Events_and_Absences.md) is switched on.
* **Calendars**: Combines all course calendar dates of the courses assigned to the product element.
* **Progress**: Shows the learning progress in learning path courses as a pie chart. With several subelements, the average of the subelements is calculated.

### Configuration {: #configuration }

In the "Configuration" section you define the structure.

#### For use as {: #for_use_as }

Shows the function of elements of this type in the product. The value results from the button you chose and cannot be edited.<br>
**Implementation**: Elements of this type are implementations (the topmost parent element directly below the product). They have an implementation period and are the starting point for automation rules.<br>
**Element**: Elements of this type are subelements below an implementation and have no implementation period of their own.<br>
**Implementation or element (legacy)**: Elements of this type can be used both as an implementation and as a subelement. Existing product structures carry this value; it is not available for new types.

#### Subelements {: #subelements }

* **No**: Elements of this type stand alone, with no subelements.
* **Yes**: Elements of this type can contain subelements.

#### Content {: #content }

* **No content**: The element carries no course. It is a pure structure element, comparable to the course element "Structure".
* **Single course**: The element has exactly one course.
* **Course bundle**: The element can have several courses.

#### Parent elements and Child elements {: #parent_and_child_elements }

For an existing type you determine here under which types it may be used and which types can be subordinated to it. This is how the hierarchy of a product is built.

#### State {: #status }

* **Active**: The type is available for selection when creating new elements.
* **Inactive**: The type is hidden and is no longer available for selection for new elements. Existing elements of this type are retained.


[To the top of the page ^](#module_course_planner)

---


### Automation rules per element type [:octicons-tag-16:{ title="from Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452){:target="_blank"} {: #automation_rules}

Automation rules can be defined for each element type. These rules serve as a template for all elements of this type: elements can adopt the template or override it individually (see [Automation in the settings of an implementation](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation)).

**Configuring automation rules**

Open the desired element type via the :o_icon_o_icon_edit: symbol and switch on "Automation" in the "Automation" section. The table below shows the rules of the element type. New rules cannot be added: you switch each rule on or off in the column "Rule". You adjust the condition of a rule, for example trigger and relative date, via the more menu (⋮) of the row with "Edit automation rule". The tabs above the table narrow it down: "All" shows every rule, "Relevant" only the rules switched on, "Implementation" or "Element" and "Content" the rules of the respective context.

For element types with the usage "Implementation or element (legacy)", the section only shows a note. Implementations and elements of this type cannot be automated. To automate an implementation, assign it an element type with the usage "Implementation", for an element one with the usage "Element".

![Automation switch turned on, rule table with one switch per rule in the column Rule](assets/modules_course_planner_element_type_automation_v1_en.png){ class="shadow lightbox" title="Automation section in the dialog of an element type" }

The columns of the table describe each rule:

* **Context**: What the rule acts on. "Implementation" or "Element" stands for the object itself, "Content" for its courses.
* **Automation**: What the rule does. "Status change" sets the status to the value in the column "Target status", "Instantiation" creates courses from the templates of the implementation or element.
* **Condition**: When the rule applies. In the dialog "Edit automation rule" you choose a "Trigger" for this:
  * **On status change**: The rule applies as soon as the implementation or element has one of the statuses under "On status".
  * **Time-controlled**: The rule applies at the point in time you define under "Relative date" before or after the begin or end of the execution period. "Only when current status is" limits it to certain statuses.

Context, automation and target status of a rule are fixed, in the dialog you only change the condition. The rules switched on run once a day.


[To the top of the page ^](#module_course_planner)

---

## Tab Reports via REST [:octicons-tag-16:{ title="from Release 21.2 (OO-10065)" }](https://track.frentix.com/issue/OO-10065){:target="_blank"} {: #tab_reports_rest}

An external system, for example software that passes bookings on to the CRM, retrieves the Course Planner reports regularly and only needs read access for this. In the "Reports via REST" tab, system administrators define which accounts of such systems start the Course Planner reports via the REST API. An account in this list receives the data of all products and [certification programs](../../manual_user/area_modules/Course_Planner_Certification_Programs.md) of the entire system and works exclusively via the REST API. The tab appears as soon as the module is switched on.

Administrators, course planners, product owners and principals start the reports via the REST API without an entry in this list. They work with their own rights and receive the data they see in OpenOlat.

![Accounts of external systems and persons with report rights start the reports via the REST API and receive different data](assets/modules_course_planner_reports_rest_v1_en.svg){ class="shadow lightbox" title="Course Planner reports via the REST API · 2026.12.17" }

### List of accounts {: #reports_rest_list}

For each account, the list shows "Last name", "First name", "User name", "E-mail" and "Added on". As long as no one is entered, it shows "No users have been added yet."

### Add accounts {: #reports_rest_add}

With the "Add users" button you open the "Select users" dialog and select one or more accounts. OpenOlat accepts an account if it logs in exclusively with an API key (in the user interface "API-Key") and has User as its only role. This rule protects persons from losing their access: an account in this list only logs in to the REST API with its API key, the login in the browser and via WebDAV is blocked. An external system therefore receives an account of its own, as described under [Connect an external system](#reports_rest_connect). When adding the account, OpenOlat ends its open sessions.

OpenOlat rejects an account with a different login or a further role and states the reason:

- **Login**: "Not added: ... These users have a password or another login than an API key and would lose their access to OpenOlat."
- **Role**: "Not added: ... These users have further roles and would lose their access to OpenOlat."

### Remove accounts {: #reports_rest_remove}

You remove an account with "Remove" in its row, several selected accounts with the "Remove" button below the list. The "Remove users" dialog asks: "Do you want to remove the selected users from the list? They can no longer start reports through the REST API." When removing, OpenOlat deletes the reports the account generated via the REST API. After that, the same login rules apply to the account as to all users.

### Connect an external system {: #reports_rest_connect}

This is how an external system gets access to the Course Planner reports. The [REST API](REST_API.md) must be switched on.

1. In the user management, create an account for the external system with "Create user", see [Create a single account](../usermanagement/Create_User.md#create_account). Under "OpenOlat password", untick "Create now". The new account receives the role User; leave it with this single role.<br>
`User management > User search`
2. In the account, open the "Authentications" tab, and generate an API key with "Add API-Key". OpenOlat shows the key only once. Hand it over to the external system. More about it: [REST API: API Key for REST access](REST_API.md#api_key)<br>
`User management > "Account of the person" > Tab "Authentications"`
3. Open the "Reports via REST" tab, and add the account with "Add users":<br>
`Administration > Modules > Course Planner > Tab "Reports via REST"`

The external system starts the Course Planner reports with this key. Its reports are available only to itself via the REST API, the "Generated reports" area in the Course Planner shows the reports from the user interface. OpenOlat deletes a report via the REST API 2 days after its start. An account runs at most 3 reports at the same time; it starts another one as soon as one of them is finished. The accounts in this list receive exclusively the Course Planner reports.

Which endpoints the REST API offers for the reports is described in its documentation, see [REST API: Documentation](REST_API.md#documentation).

[To the top of the page ^](#module_course_planner)

---

## Importing data into the Course Planner [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9083)" }](https://track.frentix.com/issue/OO-9083){:target="_blank"} {: #import}

Anyone who sets up a Course Planner with many products and implementations or updates them in large numbers does not have to record them one by one: course planners and administrators read products, implementations, users and memberships from an Excel file with the import wizard. The import is not a setting of the system administration. You start the wizard on the Course Planner entry page via the more menu (⋮) at the top right with the entry "Import".

How the wizard checks the file step by step and what it creates or changes is described in the user manual on the page [Course Planner: Import / Export](../../manual_user/area_modules/Course_Planner_Import_Export/index.md). All error and warning messages as well as the field rules of the Excel file are listed in the [Course Planner: Import/Export - Reference](../../manual_user/area_modules/Course_Planner_Import_Export_Reference.md).

[To the top of the page ^](#module_course_planner)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Implementations: Settings - Infos >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Infos.md)<br>
[Implementations: Settings - Automation >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md)<br>
[Module Course >](Modules_Course.md)<br>
[Reports: Booking orders >](../../manual_user/area_modules/Reports_BookingOrders.md)<br>
[e-Assessment Administration: Credit points >](e-Assessment_Credit_Points.md)<br>
[Course Planner: People >](../../manual_user/area_modules/Course_Planner_People.md)<br>
[Module Events and absences >](Modules_Events_and_Absences.md)<br>
[REST API >](REST_API.md)<br>
[Course Planner: Certification programs >](../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[Create user >](../usermanagement/Create_User.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.md)<br>
[Course Planner: Import/Export - Reference >](../../manual_user/area_modules/Course_Planner_Import_Export_Reference.md)

**Further reading**<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)<br>
[Course Planner: Products >](../../manual_user/area_modules/Course_Planner_Products.md)<br>
[Course Planner: Events >](../../manual_user/area_modules/Course_Planner_Events.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.md)

[To the top of the page ^](#module_course_planner)















