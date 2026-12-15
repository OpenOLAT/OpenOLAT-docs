# Creating and structuring a product {: #product}

!!! warning "Concept study: possible new presentation"
    This page is part of an experiment exploring how the visual entry point to the Course Planner could look in the future. The content is deliberately abbreviated. The regular manual page [Course Planner](../../Course_Planner/) is authoritative.

Course planners create a product and build its structure of elements below it, for example semesters, modules and courses. The product describes what is offered; an implementation is the concrete run with its period, members and courses. Each implementation passes through the status values "Preparation", "Provisional" and "Confirmed" to "Finished" or "Canceled". For the elements within an implementation, the status "Active" is available instead of "Provisional" and "Confirmed". The status sequences of the implementation and its elements together are called the implementation life cycle. [:octicons-tag-16:{ title="from Release 20.0 (OO-8092)" }](https://track.frentix.com/issue/OO-8092)

The implementation life cycle only sets status values and does not delete anything. This is what distinguishes it from the automatic user lifecycle, the group life cycle and the course life cycle: these three take accounts, groups and courses through deadlines up to deletion, and system administrators configure them in the system administration under `Administration > Lifecycles`. You can set the status values manually or via [automation](../Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation): the [element type](../../../manual_admin/administration/Modules_Course_Planner.md#automation_rules) specifies the rules, and the individual implementation can override them. [:octicons-tag-16:{ title="from Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

## How do I do this?

Open the "Products" area in the Course Planner and create a product. Title and reference are mandatory fields, and so is the organisation if the module "Organisations" is switched on; optionally add "Absences" and a description.

## Prerequisites

System administrators have switched on the Course Planner in the system administration: `Administration > Modules > Course Planner`. The field "Organisation" only appears if the module "Organisations" is switched on. The field "Absences" only appears if the system administration has switched on the module "Events and absences":<br>
`Administration > Modules > Events and absences`

## Where do I find the setting

`Course Planner > Products > Create product`

## Connections

The product is the central copy template on which the implementations are based. Structured products map courses and learning resources in a tree structure of elements.

## Further information {: #further_information}

[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Application map >](../course_planner_map/index.md)<br>
[Implementations: Settings - Automation >](../Course_Planner_Implementations/Settings/Automation.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.md)<br>
[Module Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Life cycles: Overview >](../../../manual_admin/administration/Life_cycles_-_Administration/index.md)

[To the top of the page ^](#product)
