# Implementations: Structure [:octicons-tag-16:{ title="from Release 20.0 (OO-8634)" }](https://track.frentix.com/issue/OO-8634){:target="_blank"} {: #tab_structure}

A structured implementation shows the "Structure" tab; you select the type when you create the implementation. In the tree structure you edit each element of the implementation or call up information about it.

You find the tab under:<br>
`Course Planner > Implementations > "your implementation" > Tab "Structure"`

![The tree structure with the Create menu, the download, the Ref. column with Referenced courses and the icon columns](../assets/course_planner_implementations_tab_structure1_v2_en.png){ class="shadow lightbox" title="Structure tab of an implementation · 2026.09.28" }

Tabs by status and filters such as "Status", "Type" and "Execution period" narrow down the elements. With "Open all" and "Close all" below the table you expand or collapse the whole tree structure.

The table in the "Structure" tab offers the following functions:

- **Create**: With the "Create" button, you add further elements directly below the implementation. The menu only offers the element types that the element type of the implementation permits under "Child elements", plus "Create new element". They are defined in the system administration under `Administration > Modules > Course Planner > Segment "Element types"`. The product itself has no structure: it lies in the implementation and passes to a new implementation with "Copy element".
- **Download**: With the download button you download the displayed structure as an Excel file.
- **Ref.**: In this column you display the content that the element references; the detail area is called "Referenced courses".
- **Schedules**: In the column with the calendar icon you will find the schedules of the elements.
- **Absences**: In the next column you will find the absences, provided that "Absences" is switched on for the element, directly in the options of the settings or via the element type.
- **Data collection preview**: If the module "Quality management" and the "Data collections previews" are switched on in the system administration, you can jump to the assigned data collection preview for each element. You find both under: `Administration > Modules > Quality management`.
- **Learning progress**: The column shows the average progress of all participants across all learning path courses of this element. Conventional courses do not provide any data on learning progress.
- **3 dots**: At the end of the row you will find the actions on an element: "Open in a new Tab", "Edit", "Move element", an entry for creating a sub-element, labelled with the element type (for example «Create new sub-element "Modul"»), "Copy element", "Members management" and "Delete".

![The menu of the three dots with all actions on an element, from opening in a new tab to deleting](../assets/course_planner_implementations_tab_structure2_v2_en.png){ class="shadow lightbox" title="Menu of the 3 dots in the Structure tab" }

## Move an element [:octicons-tag-16:{ title="from Release 20.3 (OO-8841)" }](https://track.frentix.com/issue/OO-8841){:target="_blank"} {: #move_element}

Use the "Move element" action under the 3 dots to open the dialog for moving. The element to be moved is highlighted in colour together with its sub-elements; these rows cannot be chosen as a target.

The dialog shows every possible target position as a radio button. Positions that are not allowed, for example for an incompatible element type, are greyed out and cannot be selected.

After selecting a target position, the following actions appear directly on the element:

* **Above**
* **Below**
* **Sub-element**

A click on "Move element" moves the element.

![The possible target positions as radio buttons with the actions Above, Below and Sub-element, the element to be moved highlighted in colour](../assets/course_planner_implementations_move_element_v2_en.png){ class="shadow lightbox" title="Move element dialog" }

## Further information {: #further_information}

**Further reading**<br>
[Course Planner: Implementations >](index.md)

[To the top of the page ^](#tab_structure)
