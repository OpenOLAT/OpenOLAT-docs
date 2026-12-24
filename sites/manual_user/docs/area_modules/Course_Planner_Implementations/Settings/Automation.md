# Implementations: Settings - Automation [:octicons-tag-16:{ title="from Release 21.0 (OO-9578)" }](https://track.frentix.com/issue/OO-9578){:target="_blank"} {: #tab_settings_automation}

If a course is to be used multiple times and always in the same way, create it as a template. OpenOlat then creates the courses from the template for each implementation. The [instantiation](../Content.md#content_course_templates) can be set automatically to a specific time and controlled role-specifically, for example accessible to coaches a few days before an implementation starts. Until then, the template owners still work on the template while the organizational planning in the Course Planner is already under way.

In the sub-tab "Automation" of the tab "Settings", you define when courses are [instantiated](../Content.md#content_course_templates) automatically and when status changes are triggered automatically.

The sub-tab appears for elements whose element type has the use "Implementation" or "Element". For the use "Implementation or element (legacy)" it is missing.

**Scope of the automation rules:**

Automation rules arise at two levels:

* **Element type level** in the system administration under `Administration > Modules > Course Planner > Segment "Element types"`: System administrators define default rules for each element type. These rules serve as a template for all elements of this type.
* **Element level** under `Course Planner > Implementations > "your implementation" > Tab Settings > Automation`: For each individual element, you decide whether the rules of the element type are adopted or overridden individually.

Two modes are available for the individual element:

* **Adopt from type "Element type"**: The element uses the default rules of the element type. The label names the type and whether rules are active there. If system administrators adjust the template, this automatically affects all elements that use this mode.
* **Override**: The element uses deviating, individually configured rules, independent of the element type.

**Types of automation rules:**

| Type | Trigger |
|---|---|
| On status change | OpenOlat triggers an action as soon as the implementation or element status reaches a certain value. |
| Time-controlled | OpenOlat triggers an action relative to the start or end of the implementation period. |

Time-controlled rules calculate from the begin or the end in the [execution period](Execution.md#tab_settings_execution). If an element has no such date itself, the date of the nearest superordinate element that has one applies. If it is missing there too, OpenOlat does not execute the rule. For a one-day implementation, the day of the implementation is both the begin and the end.

**Execution of the rules:**

Enabled automations run once a day at a fixed time. The information text above the configuration names the time.

As soon as at least one rule is active, the header of the implementation above the tabs shows the date of the next execution under "Automation". If no execution is pending, a dash appears there.

**Table of rules:**

Below the configuration, a table lists the rules of the element. The tabs "All", "Relevant", "Implementation" and "Content" above it narrow down the list; for elements with the use "Element", the third tab is called "Element". "Relevant" is preselected and shows only the rules that are switched on. "Implementation" and "Content" show the rules that concern the implementation itself or its courses. For each rule, the columns give "Context", "Automation", "Target status" and "Condition", plus under "Implementation status is", for elements "Element status is", the status that the implementation or the element must have for the execution, as well as "Planned execution" and "Execution date". The toggle in the "Rule" column shows whether the rule is switched on.

![The Override mode and the table of rules with context, automation, target status, condition and planned execution](../../assets/course_planner_implementations_tab_settings_automation_v4_en.png){ class="shadow lightbox" title="Automation sub-tab of the settings of an implementation · 2026.10.02" }

[To the element types and automation rules (Administration manual) >](../../../../manual_admin/administration/Modules_Course_Planner.md#tab_element_types)<br>
[To the to-dos on CPL elements >](../Todos.md#element_tab_todos)

## Further information {: #further_information}

**Mentioned on this page**<br>
[Implementations: Content >](../Content.md)<br>
[Implementations: Settings - Execution >](Execution.md)<br>
[Module Course Planner (Administration manual) >](../../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Implementations: To-dos >](../Todos.md)

**Further reading**<br>
[Implementations: Settings >](index.md)<br>
[Course Planner: Implementations >](../index.md)

[To the top of the page ^](#tab_settings_automation)
