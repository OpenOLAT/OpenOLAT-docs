# Excel import and export {: #import_export}

!!! warning "Concept study: possible new presentation"
    This page is part of an experiment exploring how the visual entry point to the Course Planner could look in the future. The content is deliberately abbreviated. The regular manual page [Course Planner](../../Course_Planner/) is authoritative.

Whole semesters in one go: with an Excel file, you create or adjust many products, implementations and memberships at once. A typical case is the change of semester: you export the current state, update events and participants in Excel and import the file again. The import applies the file completely and consistently, every product with its implementations and every implementation with its memberships. Before that, the import wizard shows every change for review.

## How do I do this?

Start the import wizard via the more-menu (⋮) on the Course Planner dashboard and upload the Excel file. The wizard then checks products, implementations, accounts and memberships in one step each and shows before execution what will be created, changed or ignored. The export works the same way via the more-menu or as a bulk action.

## Prerequisites

Role course planner or administrator. The Excel file has the four sheets of the export in the same order (Products, Implementations, Memberships, Users), the mandatory fields are filled in and the references are unique system-wide. Organisations, element types and subjects already exist in the system.

## Where do I find the setting

Import: `Course Planner > More-menu (⋮) > Import`<br>
Export: on the "Products" and "Implementations" pages in the more-menu (⋮) at the end of a row or as a bulk action

## Connections

The import creates or updates products and implementations. It creates new accounts and memberships, uses existing ones with their data in the system and reports differing data in the file as a warning. You leave out rows that no other rows depend on, for example a new product without implementations, in the wizard with "Ignored"; everything else you change in the Excel file. The "Start Import" button becomes active as soon as all rows are error-free.

## Further information {: #further_information}

[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Application map >](../course_planner_map/index.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.md)<br>
[Course Planner: Import/Export - Reference >](../Course_Planner_Import_Export_Reference.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)

[To the top of the page ^](#import_export)
