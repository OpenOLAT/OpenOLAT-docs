# How do I plan and run a course in several implementations with the Course Planner? {: #plan_and_run_courses_with_course_planner}

??? abstract "Purpose and content of this guide"

    This guide shows you how to use the Course Planner to plan a course that takes place several times and to have the course created automatically for each implementation.


??? abstract "Target group"

    [ ] Authors [ ] Coaches  [ ] Participants  [x] Course planners

    [ ] Beginners [x] Advanced users  [x] Experts


??? abstract "Expected previous knowledge"

    * ["How do I create my first OpenOlat Course?"](../my_first_course/my_first_course.md)<br>
    * [Familiarity with basic concepts of OpenOlat >](../../manual_user/basic_concepts/index.md)<br>


You offer the language course "Spanish for Beginners" every spring and every fall. Each run has new participants, its own events and its own course. In the Course Planner, the area of OpenOlat for planning such offerings, the language course as a whole is a product, and each run is an implementation of this product. You plan the product once and create an implementation for each run.

This is how the Course Planner maps the language course from the example:

| In the language course | In the Course Planner |
|---|---|
| the language course as a whole | Product |
| the run in spring or in fall | Implementation of the product |
| the course of a run | Course that you assign to the implementation, or course template |

You assign a finished course to the implementation directly (step 7). A course template is a course from which the Course Planner creates a separate course for each implementation ([step 10](#automatic_course_creation)). This way, each run gets its own course without you copying it by hand. If your offer consists of several courses, for example a training programme with semesters and modules, follow the guide [How do I plan and run a product with several courses with the Course Planner?](../course_planner_curriculum/course_planner_curriculum.md)

---

## What can the Course Planner do? {: #purpose}

With the Course Planner, **planning work** can be separated from **content creation** (in the authoring area).

**Course planners** can carry out all organizational planning even before the content (courses) has been completed by **authors**:

* Planning several implementations of the same product at different times, each with its own course
* Planning of products with several courses, see [How do I plan and run a product with several courses with the Course Planner?](../course_planner_curriculum/course_planner_curriculum.md)
* Creation of offers in the catalog
* Reports on booking orders already received
* Planning events related to the various implementations (e.g., for in-person events or exams)
* Defining when the Course Planner automatically creates the courses from course templates

Of course, you can also create OpenOlat courses without Course Planner. However, Course Planner provides you with a tool that brings together all the organizational tasks.


##  Where can I find the Course Planner? {: #access}

If you have the **role of Course planner**, you will find the Course Planner as a site in the **main navigation**.

![The Course Planner site in the main navigation opens the entry page with its navigation in the groups Products & implementations, Oversight and Accreditation](assets/course_planner_menu_v3_en.png){ class="shadow lightbox" title="Main navigation and entry page of the Course Planner · 2026.12.09" }

!!! info "Requirement"

    In order to use the Course Planner, a system administrator must have activated it. If the site is not available in the main navigation, please contact your system administration.

[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 1: Create product  {: #create_product}

We distinguish between a [product](../../manual_user/area_modules/Course_Planner_Products.md#create_product) (e.g., a course that can be offered multiple times) and an [implementation](../../manual_user/area_modules/Course_Planner_Implementations/index.md).

Example:<br>
- A language course entitled "Spanish for Beginners" is created and planned as a product.
- Implementations will then take place as "Spanish for Beginners, Spring 2025," "Spanish for Beginners, Fall 2025," etc.

Open the Course Planner and select the button "Products" in the group "Products & implementations" on its entry page. There you can select an existing product from the list or create a new one. This product will then be offered multiple times in different implementations.

You can find out more about this in the user manual under:<br>
[Products >](../../manual_user/area_modules/Course_Planner_Products.md#create_product)

!!! note "Note"

    In the following instructions, we will initially limit ourselves to a single course. It is also possible to integrate several courses into a single implementation. How this works is shown in the guide [How do I plan and run a product with several courses with the Course Planner?](../course_planner_curriculum/course_planner_curriculum.md)


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 2: Determine product owners {: #define_product_owners}

In the newly created product, you will find various tabs where you can now configure the product. First, select the **"Owners" tab**. There you add product owners with the "Add product owner" button.

As the creator of the product, you already have editing rights. If you do not want to do the planning and administration of the product yourself and alone, you should designate a responsible person as the product owner here.

![In the Owners tab of a product, you add further responsible persons with the Add product owner button, the list shows the current owners](assets/course_planner_curriculum_owner_v2_en.png){ class="shadow lightbox" title="Owners tab of a product · 2026.10.09" }

**Why can I only enter owners here? Why not participants as well?**

The idea is that a product consisting of several courses is not only attended once by a group of participants. Rather, there should be **several implementations** of a product with the same or very similar content, but with different participants and coaches.

Owners have the right to edit the product (the "original version," the "copy template"). It does not make sense to also make participants members of the "copy template". They would then be participants in all implementations of a product.

!!! info "Important"

    In Course Planner, you have full access to all products in the role of **Course planner**.<br>
    **Owners** of a product, on the other hand, only have access to their respective product.


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 3: Planning/creating an implementation {: #implementations}

Now select the **"Implementations" tab** and create a new implementation.

![In the Implementations tab of a product, you add a new implementation with the Create button, below it are the implementations already planned](assets/course_planner_curriculum_implementations1_v2_en.png){ class="shadow lightbox" title="Implementations tab of a product · 2026.10.09" }

Under the "Create" button, you will find a selection of [element types](../../manual_admin/administration/Modules_Course_Planner.md#tab_element_types) that have been defined in the system administration.

![The opened Create menu offers one entry per element type, such as Create "Lehrgang", plus Create new element](assets/course_planner_curriculum_implementations2_v3_en.png){ class="shadow lightbox" title="Implementations tab of a product · 2026.12.23" }

All planned implementations of this product can then be found in the list under this tab. You can select any implementation and customize it according to your requirements.

Instead of creating new implementations using the button above the list, you can also create a copy of an implementation that has already been planned and modified. The action "Copy element" can be found in the menu of the three dots at the end of a line. Depending on your rights, the same menu also offers "Open in a new Tab", "Edit", "Members management" (see step 8), "Export" and "Delete".

![The menu of the three dots at the end of an implementation's row contains the entry Copy element, which lets you reuse a planned implementation as a template](assets/course_planner_curriculum_implementations3_v2_en.png){ class="shadow lightbox" title="List of implementations of a product · 2026.10.09" }


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 4: Events {: #events}

When planning events, a distinction must be made between:

### Step 4a: Implementation period
Once a new implementation has been created and set up (the process/program for the implementation has been defined), the implementation still needs to be scheduled.

You define the execution period, that is when an implementation takes place, when configuring the implementation:<br>
`Course Planner > Implementations > "Title of the implementation" > Tab "Settings" > Sub-tab "Execution"`

Under "Execution period", choose "Anytime", "Begin and end date" or "One-day". With "Begin and end date", enter the begin and the end in the "Dates" field; with "One-day", enter the day in the "Date" field. With "Anytime", the implementation has no fixed period. The execution period has no effect on visibility and access for the members. Time-controlled automation rules, however, depend on its begin or end (see step 10).

![In the Settings tab, sub-tab Execution, you choose Anytime, Begin and end date or One-day for the execution period and enter the dates in the Dates field](assets/course_planner_courses_implementation_settings_v2_en.png){ class="shadow lightbox" title="Settings tab of an implementation · 2026.10.09" }

[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


### Step 4b: Events within an implementation

Once a new implementation has been created and set up, and its execution period has been defined, events that take place within an implementation can now be planned and created:<br>
`Course Planner > Implementations > "Title of the implementation" > Tab "Events"`

Use the "Add event" button to the right above the table to add further events.

![In the Events tab of an implementation, the planned events are listed, with the Add event button to the right above the table you create further ones](assets/course_planner_courses_implementation_events_v2_en.png){ class="shadow lightbox" title="Events tab of an implementation · 2026.10.09" }

!!! info "Technical background"

    As long as no courses have been added yet, the events are linked to an implementation. As soon as a course has been added to the implementation (step 7, step 10), the events are assigned to the courses.

[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


### Step 4c: Overview of events from all implementations

If several implementations have been created and set up, there will be events for each implementation. To get an overview, select the "Events" tab in the **product**. There you can also edit the individual events and create new ones with the "Add event" button.

![The Events tab of a product lists the events of all implementations, you add more with the Add event button](assets/course_planner_curriculum_events1_v2_en.png){ class="shadow lightbox" title="Events tab of a product · 2026.10.09" }

The event can refer to the entire implementation of a product or only to part of the implementation of the product. In the first step of the dialog, select the desired element from the structure tree displayed. If the element has courses, they are listed below it in the "Carried out in" section: select the course in which the event takes place. The first course is preselected.

![In the Select element step, you mark the element the event applies to and choose below it, under Carried out in, the course in which it takes place](assets/course_planner_curriculum_events2_v2_en.png){ class="shadow lightbox" title="Add event dialog · 2026.10.09" }

Once the element of the implementation to be scheduled has been selected, configure the event in the "Settings" step, i.e., make the appropriate settings.

![In the Settings step, you enter all details of the event, from title, date, time and unit through location, rooms, online meeting and subjects to teacher and compulsory attendance](assets/course_planner_curriculum_events3_v2_en.png){ class="shadow lightbox" title="Add event dialog · 2026.10.09" }

You can find more information about the events in the user manual:<br>
[Course Planner: Events >](../../manual_user/area_modules/Course_Planner_Events.md)

#### Title {: #event_title}

This title is used to display the event in various locations.

#### Reference {: #event_reference}

The additional identifier serves to uniquely identify an event in case there are events with the same title.

#### Date {: #event_date}

Date and time (start and end).

#### Unit {: #event_unit}

If, for example, a morning session from 8:00 a.m. to 12:00 p.m. has been scheduled, it can be divided into four units of 50 minutes each (with breaks in between).

#### Location {: #event_location}

Where the event takes place, if physical attendance is planned.

#### Rooms {: #event_rooms}

If the "Rooms" module is enabled, you assign one or more rooms to the event. The selection only becomes active once the date and time are entered, and then shows which rooms are available in this period. More on this under [Course Planner: Events >](../../manual_user/area_modules/Course_Planner_Events.md#room_booking)

#### Online meeting {: #event_online_meeting}

The Course Planner allows you to manage and maintain events for online meetings directly in the planning phase, on the product or on the implementation, even without any course content having been stored yet. Online meetings can be set up with BigBlueButton and Teams. (This depends on what is set up in OpenOlat for you.)<br>
The stored events are later applied to the course when linking the implementation to a course and are then also available in the course.<br>
Teachers are planned for events in the Course Planner. For Microsoft Teams, therefore leave the setting "Participants can open the meeting" on "Not allowed" so that the teachers start the online meeting themselves. The guide to Microsoft Teams gives the reason under [Decide whether participants may start](../teams_participants_open/teams_participants_open.md#step_2).

#### Subjects {: #event_subjects}

Assign the event to one or more subjects. With the "Adopt" button, you adopt the subjects of the implementation and of the selected course. The field only appears if subjects are set up in your OpenOlat instance.

#### Teacher {: #event_teachers}

In order to select teachers, coaches must first be added as members.

#### Description {: #event_description}

The text entered here is intended to supplement the title with a more detailed description.

#### Preparation/Follow up {: #event_preparation}

The text entered here can be used to describe tasks for preparing for and following up on the event.

#### Compulsory {: #event_compulsory}

If attendance is determined to be mandatory, the absence management can be used later to manage whether a person was present or absent with or without excuse.


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 5: Offer of the implementation  {: #offer}

You can offer a course in the catalog as early as the planning phase and, for example, allow interested parties to book it themselves.

1. In the Course Planner, select the implementation you would like to offer in the catalog.
2. Select the "Catalog" tab.
3. Select the "Offers" section.
4. Create a new [offer](../../manual_user/area_modules/catalog2.0_angebote.md) with the "Add offer" button.

![In the Catalog tab of an implementation, you open the Offers section and create an offer with the Add offer button, the menu next to it lists the available offer types](assets/course_planner_courses_implementation_catalog_v2_en.png){ class="shadow lightbox" title="Catalog tab of an implementation · 2026.10.09" }

In the same tab, under "Settings", you use "Booking" to determine whether you can also add participants without an offer ("Allowed without booking order") or whether every addition goes through an offer ("Requires booking order"). [Settings in the Catalog tab >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.md#tab_catalog_settings)


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 6: Specify the usage in the courses {: #embedding}

The usage of a course defines whether the course keeps members of its own or whether the Course Planner manages them. You can find it in every course under:<br>
`Course > Administration > Settings > Tab "Share" > Section "Usage"`<br>
The "Change" button opens the "Change usage" dialog. A course knows three usages:

- **Standalone**: The course manages its members itself. It does not appear in the "Select course" dialog of an implementation.
- **Use in Course Planner**: for courses that you add directly to an implementation. The members come from the implementation; in the course itself you only manage the owners.
- **Template**: for course templates from which the Course Planner instantiates a course of its own for every implementation (see [step 10](#automatic_course_creation)). A template has no participants.

The dialog shows the present value under "Current usage" at the top and, below it under "Change usage to", the other usages to choose from.

![In the Change usage dialog of a standalone course, you choose Use in Course Planner so that the course appears in the Select course dialog of an implementation](assets/course_planner_course_share_embedding1_v2_en.png){ class="shadow lightbox" title="Change usage dialog · 2026.10.09" }

!!! info "What does the usage «Use in Course Planner» do?"

    With the usage "Use in Course Planner", participants are managed by the Course Planner and no longer in the course's member management. If members were added directly in the course, this would result in duplication (member directly in the course **and** member in the product). For this reason, with this usage the member management in the course itself is restricted to the course owners who can edit the course.


**Substep 1, Variant A**<br>
In the Course Planner, all courses used in an implementation can be viewed and added in the **"Content" tab** of an implementation (see [step 7](#add_content)).

You can select a course directly there and make the settings described above for the usage.

**Substep 1, Variant B**<br>
Go to the **authoring area** and select the courses that you want to include in your product one by one.

**Substep 2**<br>
In the course, under `Course > Administration > Settings > Tab "Share"`, select **Use in Course Planner** as the usage.

![In the Share tab of the course settings, the Usage section shows that the course is set to Use in Course Planner, you switch the usage with the Change button](assets/course_planner_course_share_embedding2_v2_en.png){ class="shadow lightbox" title="Share tab of the course settings · 2026.10.09" }


The method described for specifying the usage also serves for verification. If a course with the usage "Standalone" is already part of an implementation, its "Share" tab shows a warning message: this usage is not recommended for courses in the Course Planner.

In the "Select course" dialog of the implementation, a course without the usage "Use in Course Planner" does not appear at all. If a course is missing from the list, check its usage first (see [step 7](#add_course_dialog)).

You can find more about the Usage section in the user manual under:<br>
[Course settings - Tab Share >](../../manual_user/learningresources/Course_Settings_Share/index.md#section_usage)

!!! tip "Tip"

    If the Course Planner is used extensively, it is advisable to set the usage for new courses in the system administration to "Use in Course Planner".<br>
    Please contact your system administration for assistance.<br>
    The default setting "Usage for new courses" can be found under: `Administration > Modules > Course Planner > Tab "Settings"`

### If the usage cannot be changed {: #embedding_locked}

If you want to use a course in the Course Planner that has already been in use, the option "Use in Course Planner" in the "Change usage" dialog is often not selectable. The dialog shows the reason above the selection. Three reasons block the change from "Standalone" to "Use in Course Planner":

- The course has members other than the owners, that is coaches or participants.
- A group of the course is also embedded in another course.
- The "Access for participants" in the "Share" tab is not set to "Private".

If the course has members, copy it with `Course > Administration > Copy` and change the usage of the copy. The copy is created without coaches, participants and group members.

You can find more about copying in the user manual under:<br>
[Copy (a course) >](../../manual_user/learningresources/Course_Copy.md)


[To the top of the page ^](#plan_and_run_courses_with_course_planner)


---


## Step 7: Add content {: #add_content}

As mentioned at the beginning, the Course Planner serves to separate the **planning work** from the **content creation** (in the authoring area). Content can also be added to the implementations only once the implementations have already been planned.

![From one course template, one course is created per implementation of a product, each with its own offer and event](assets/course_planner_planning_single_course2_v1_de.png){ class="shadow lightbox" title="Planning with the Course Planner" }

To add content (courses) to an implementation, select the **"Content" tab** in an implementation and click the "Add course" button.

![The Content tab of an implementation lists the courses included, you add more with the Add course button](assets/course_planner_courses_implementations_tab_content_v2_en.png){ class="shadow lightbox" title="Content tab of an implementation · 2026.10.09" }

!!! note "Note"

    Step 10 describes how a course can be automatically created from a course template on a specific date.

### Which courses the "Select course" dialog shows {: #add_course_dialog}

If you are looking for a course in the "Select course" dialog, which the "Add course" button opens, and the course is not in the list, OpenOlat gives no reason. Three conditions decide which courses the dialog offers:

1. **Usage:** The dialog only shows courses with the usage "Use in Course Planner" (see [step 6](#embedding)). Courses with the usage "Standalone" or "Template" never appear here. You add a template with the "Add course template" button (see [step 10](#automatic_course_creation)).
2. **Organisation:** In addition to your own courses, the dialog shows courses whose administrative access contains the organisation of the product or one of its sub-organisations. Added to these are courses that you manage through a role in the course's organisation, for example as learning resource manager. The access only works downwards: if a course is only shared with a parent organisation of the product, it does not appear. In that case, add the organisation of the product in the course under `Course > Administration > Settings > Tab "Share" > Administrative access`. The field accepts several organisations.
3. **Tab:** The "Select course" dialog opens on the "My courses" tab, and this tab only shows courses you own. You find courses of other owners in the "All" tab, which shows all courses the dialog offers, or in the "Search" tab. This tab opens without results: enter a search term, or click "Search" directly. How the tabs of the dialog work is described under [Selecting a learning resource](../../manual_user/learningresources/General_Configuration_of_Course_Elements.md#select_learning_resource).

![The Select course dialog opens on the My courses tab with your own courses, you find courses of other owners in the All and Search tabs](assets/course_planner_courses_add_course_dialog_v2_en.png){ class="shadow lightbox" title="Select course dialog of an implementation · 2026.12.18" }

!!! tip "Course not in the list?"

    - Is the usage of the course set to "Use in Course Planner"?
    - Are you an owner of the course, do you manage it through a role in its organisation, or does its administrative access contain the organisation of the product or one of its sub-organisations?
    - Have you switched to the "All" or "Search" tab for courses of other owners?

[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 8: Participants {: #add_members}

Participants are added as **members** to one of the **implementations** of the product.
Why they become members of an implementation and not members of a product has already been explained in
[Step 2](#define_product_owners).

You can therefore find the member management in the **"Implementations" tab** of the product in the menu of the **three dots at the end of a line** (= implementation), entry "Members management". In the opened implementation, the "Members" tab leads there as well.

![The menu of the three dots at the end of an implementation's row leads with the entry Members management to the participants of this implementation](assets/course_planner_curriculum_add_members1_v2_en.png){ class="shadow lightbox" title="List of implementations of a product · 2026.10.09" }


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 9: Get an overview of the booking orders {: #reports}

### Creating report files

Select the button "Reports" in the group "Oversight" on the entry page of the Course Planner.

With the template "Booking orders" you create an Excel file there with the current data on the booking orders received.

Click the name "Booking orders" or the "Generate report" icon in the "Run" column. In the dialog, choose the date range, for example "Relative to today" > "Last 4 weeks", and click "Run report". The section [Choose parameters](../../manual_user/area_modules/Course_Planner_Reports/index.md#parameters) shows which date ranges there are. In the same way, you create a report for just one implementation in the ["Reports" tab of the implementation](../../manual_user/area_modules/Course_Planner_Implementations/Reports.md).

![On the Reports page of the Course Planner, a click on the name Booking orders or on the icon in the Run column opens the dialog with the parameters](assets/course_planner_courses_reports2_v3_en.png){ class="shadow lightbox" title="Reports page in the Course Planner · 2026.12.15" }

The Excel files created in this way are listed below in the "Generated reports" section. With "Info", "Copy to", "Delete" and "Download" you work with the file. A report is kept for 10 days, after which OpenOlat deletes it. Its row shows how long it remains, for example "10 more days".

![The Generated reports section lists the created Excel files by month, each with the actions Info, Copy to, Delete and Download](assets/course_planner_courses_reports3_v2_en.png){ class="shadow lightbox" title="Reports page in the Course Planner · 2026.10.09" }


### Booking orders received via the catalog

You download an Excel file containing all booking orders received via the catalog with the "Export booking orders" button:<br>
`Course Planner > Implementations > "Title of the implementation" > Tab "Catalog" > Booking orders`

![In the Catalog tab of an implementation, the Booking orders section shows all booking orders received, the Export booking orders button gives you them as an Excel file](assets/course_planner_courses_reports4_v2_en.png){ class="shadow lightbox" title="Catalog tab of an implementation · 2026.10.09" }

[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Step 10: Automated course creation {: #automatic_course_creation}

If the course is actually going to take place (e.g., after enough booking orders have been received), only then can a corresponding OpenOlat course be created from a course template (see [step 7](#add_content)).

A course template is a course with the usage **Template**:<br>
`Course > Administration > Settings > Tab "Share" > Section "Usage"`<br>
In the "Content" tab of the implementation, you add it with the "Add course template" button. The button is only available if the element type of the implementation is set to "Single course" under "Content".

You can find the preparation of the automated instantiation (course creation from the course template) here:<br>
`Course Planner > Implementations > "Title of the implementation" > Tab "Settings" > Sub-tab "Automation"`<br>
The sub-tab is only available if the element type of the implementation is set to "Implementation" under "For use as".

![In the Automation sub-tab of an implementation, the rules adopted from the element type are listed, in the Content context the instantiation of the course and the status changes of the course](assets/course_planner_courses_implementations_tab_settings_automation_v2_en.png){ class="shadow lightbox" title="Settings tab of an implementation · 2026.10.09" }

Under "Configuration", you choose whether the implementation adopts the rules of its element type or whether you define them yourself with "Override". The rules in the "Content" context determine when the course is instantiated from the course template and when its course status changes automatically. The rules in the "Implementation" context change the status of the implementation itself, for example to "Confirmed" before the begin or to "Finished" at the end of the execution period.

You can find more about the automation in the user manual under:<br>
[Implementations: Settings - Automation >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation)


[To the top of the page ^](#plan_and_run_courses_with_course_planner)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[Basic concepts >](../../manual_user/basic_concepts/index.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../course_planner_curriculum/course_planner_curriculum.md)<br>
[Course Planner: Products >](../../manual_user/area_modules/Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../../manual_user/area_modules/Course_Planner_Implementations/index.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Course Planner: Events >](../../manual_user/area_modules/Course_Planner_Events.md)<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Implementations: Catalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.md)<br>
[Course settings - Tab Share >](../../manual_user/learningresources/Course_Settings_Share/index.md)<br>
[Copy (a course) >](../../manual_user/learningresources/Course_Copy.md)<br>
[Course elements in the Course editor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.md)<br>
[Implementations: Reports >](../../manual_user/area_modules/Course_Planner_Implementations/Reports.md)<br>
[Implementations: Settings - Automation >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md)<br>
[How do participants start an online meeting with Microsoft Teams? >](../teams_participants_open/teams_participants_open.md)

**Further reading**<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)

[To the top of the page ^](#plan_and_run_courses_with_course_planner)

