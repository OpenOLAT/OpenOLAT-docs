# Implementations: Content {: #tab_content}

In the "Content" tab you define which courses an implementation works with: with finished courses or with a course template from which OpenOlat creates the course only later. This way you see in one place whether the implementation already has its courses.

The list shows the courses assigned directly to the implementation, with the columns "Type", "Title", "Creator" and "Status", depending on the configuration also "Time period". The courses of an element of the implementation are listed in the tab "Content" of this element. The "Ref." column gives the number of events of a course; a click on the number lists the events.

You find the tab under:<br>
`Course Planner > Implementations > "your implementation" > Tab "Content"`

If this implementation needs further courses deviating from the original structure, add them with the "Add course" button at the top right.

The "Add course" dialog only offers courses with the usage "Use in Course Planner". Of these, it shows your own courses, courses shared with the organisation of the product or one of its sub-organisations, and courses that you manage through a role in the course's organisation. It opens on the "My courses" tab. You find courses of other owners in the "Search form" tab. If a course is missing, OpenOlat gives no reason. The three conditions and what to do if a course is missing are described here:<br>
[Which courses the "Add course" dialog shows >](../../../manual_how-to/course_planner_courses/course_planner_courses.md#add_course_dialog)<br>
[Setting in the courses of the product >](../Course_Planner_Products.md#course_settings)

If it is the first course of the implementation, OpenOlat assigns the existing events of the implementation to this course and reports "The course has been successfully added and the existing events have been assigned to the course." In the process, OpenOlat switches on the Event & absence management in the course if it is still switched off.

You remove a single course from this implementation via "Remove" under the 3 dots at the end of its row.<br>
To remove several courses, select them with the checkboxes in the first column. The buttons "Change status" and "Remove" then appear above the list.

![Two selected courses with the Change status and Remove buttons above them, at the top right the Add course button](../assets/course_planner_implementations_tab_content_v2_en.png){ class="shadow lightbox" title="Content tab of an implementation · 2026.09.30" }

## Automatically controlled course content [:octicons-tag-16:{ title="from Release 20.0 (OO-8467)" }](https://track.frentix.com/issue/OO-8467){:target="_blank"} {: #content_automation}

If automation rules control the content of this implementation, the "Automation overview" section appears above the list. Only active rules that concern the content are listed. For each rule you see the type of rule, either "Instantiation" or the target status, plus the date of the planned execution and the condition that triggers the execution. Use the "Settings" link to switch directly to the [automation configuration](Settings/Automation.md#tab_settings_automation).

![The Automation overview info box with type, planned execution date and triggering condition per rule as well as the Settings link](../assets/course_planner_implementations_tab_content_automation_v1_en.png){ class="shadow lightbox" title="Content tab of an implementation" }

## Course template as course content [:octicons-tag-16:{ title="from Release 20.0 (OO-8424)" }](https://track.frentix.com/issue/OO-8424){:target="_blank"} {: #content_course_templates}

If "Content" is set to "Single course" for the element type of the implementation, you can also add a course template that is only instantiated later. During planning in the Course Planner, the course is thus only announced but not yet added. Only when the implementation actually takes place, for example because there are enough booking orders, is the course created from the template and added to the implementation (instantiation).

A template is recommended for a course that always recurs in the same way.

![The Course template section below the still empty course list, with the Add course template button for a course template that is instantiated later](../assets/course_planner_implementations_tab_content_template1_v2_en.png){ class="shadow lightbox" title="Content tab of an implementation · 2026.09.30" }

The "Add course" and "Add course template" buttons become inactive once the number of courses or templates corresponding to the selected implementation type has been added.

### Creation of course templates {: #create_course_templates}

A course becomes a course template when you select the usage "Template" in its settings:<br>
`Course > Administration > Settings > Tab Share > Section Usage`<br>
A template has no members management of its own, because you add the members per implementation in the Course Planner.

!!! info "Important"

    OpenOlat copies the template. If you change the template later, the copies already created remain unchanged.

## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)<br>
[Implementations: Settings - Automation >](Settings/Automation.md)

**Further reading**<br>
[Course Planner: Implementations >](index.md)

[To the top of the page ^](#tab_content)
