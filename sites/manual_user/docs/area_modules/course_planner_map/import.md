# Excel import and export {: #import_export}

!!! warning "Concept study: possible new presentation"
    This page is part of an experiment exploring how the visual entry point to the Course Planner could look in the future. The content is deliberately abbreviated. The regular manual page [Course Planner](../../Course_Planner/) is authoritative.

Whole semesters at once: products, structures and members are imported and exported via Excel, with validation and error report.

## How do I do this?

Start the import wizard via the more-menu (⋮) on the dashboard and upload the Excel file. The wizard checks products, implementations, users and memberships in five steps and shows before execution what will be created, changed or ignored. The export works the same way via the more-menu or as a bulk action.

## Prerequisites

Role course planner or administrator. The Excel file must contain the sheet "Products", mandatory fields filled in, references unique system-wide; organisations, element types and subjects must already exist in the system.

## Where do I find the setting

Import: `Course Planner > More-menu (⋮) > Import`<br>
Export: on the "Products" and "Implementations" pages in the more-menu (⋮) at the end of a row or as a bulk action

## Connections

Products and implementations can be created or updated. The import only creates new accounts and memberships; it uses existing ones unchanged. If a row contains an error, the import can only be started once the Excel file has been corrected.

## Further information {: #further_information}

[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Application map >](../course_planner_map/index.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.md)<br>
[Course Planner: Import/Export - Reference >](../Course_Planner_Import_Export_Reference.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)

[To the top of the page ^](#import_export)
