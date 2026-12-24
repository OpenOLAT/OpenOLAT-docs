# Defining structure rules (element types) {: #element_types}

!!! warning "Concept study: possible new presentation"
    This page is part of an experiment exploring how the visual entry point to the Course Planner could look in the future. The content is deliberately abbreviated. The regular manual page [Course Planner](../../Course_Planner/) is authoritative.

Before the first educational product is created, system administrators set the rules of the game in the system administration: which components should a program consist of, what may or should be at the top, what lies within what? In OpenOlat these rules are called "element types"; they give all later structures a reliable framework.

## How do I do this?

In the segment "Element types" of the Course Planner module settings:

1. Select "Create type for implementation" if the type is at the top (e.g. program). Select "Create type for element" if it lies below (e.g. semester or module).
2. Enter title and reference.
3. Under "Subelements", define whether the type can contain further elements.
4. Under "Content", select "No content", "Single course" or "Course bundle" (several courses).
5. Optionally switch on the features "Absences", "Calendars" and "Progress".

## Prerequisites

The Course Planner must be activated. For the feature "Absences", the module "Events and absences" must be active.

## Where do I find the setting

In the system administration under `Administration > Modules > Course Planner > Segment "Element types"`

## Connections

Element types determine which elements a product may contain and their hierarchy (e.g. program > semester > module > course). Automation rules can be stored per type as a template, which individual elements adopt or override.

## Further information {: #further_information}

[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course Planner: Application map >](../course_planner_map/index.md)<br>
[Module Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Course Planner: Products >](../Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../Course_Planner_Implementations/index.md)

[To the top of the page ^](#element_types)
