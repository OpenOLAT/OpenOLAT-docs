# Data Collection Preview {: #Data_Collection_Preview}

[:octicons-tag-16:{ title="from Release 18.2 (OO-7399)" }](https://track.frentix.com/issue/OO-7399)

## What is a Data Collection Preview?

With the module "Quality management", persons with the role "Quality manager" create surveys (data collections, based on forms) across several courses and evaluate them, for example one survey at the beginning and one at the end of each course. A data collection generator creates many of these data collections automatically: a rule that plans, for example, a survey at the end of each course.

Quality managers see the results across courses. If the module "Organisations" is switched on, they see the results of the organisations for which they have the role.

If a planned data collection concerns a course, the persons responsible for this course also have a legitimate interest in finding out about it.

The data collection preview shows them which data collections are planned for the course. Who sees the entry in the course is described in the section [Activation](#activation).

![Menu item "Data collection preview" marked](assets/data_collection_preview_menu_v1_de.png){ class="shadow lightbox" title="Administration menu in the course" }

![Time span tabs 1 month, 3 months and Custom, and tabs All and Negative list](assets/data_collection_preview_v1_de.png){ class="shadow lightbox" title="Data collection preview page" }

!!! info "Important"

    Owners of the course, administrators and learning resource managers adjust a planned data collection for this course in the data collection preview. They move the start in the field "From" and apply it with "Save". The field "To" cannot be edited: it moves along, and the duration of the data collection stays the same. With "Reset to standard" they discard a change that has not been saved yet. With "Add to blacklist" they put the course on the negative list of the generator. For coaches and principals, the preview is purely informative. If a quality manager has ticked "Only quality managers can edit" in the [data collection generator](../area_modules/Quality_Management_Data_Collection_Generators.md#course_limit_edit_rights), the planned data collections of this generator can only be viewed in the course by everyone: all fields are locked and the buttons are missing. [:octicons-tag-16:{ title="from Release 19.0.4 (OO-7519)" }](https://track.frentix.com/issue/OO-7519)

**Negative list:**<br>
If you put the course on the negative list, this generator no longer creates data collections for the course. The course then appears in the tab "Black list". With "Remove from blacklist" you undo this. If only a single date is cancelled, for example because the course does not take place on the last day before the vacation, move the start of this one data collection instead.

## Activation {: #activation}

So that data can be collected for quality management purposes, system administrators switch on the "Quality management" module in the system administration.

In the module configuration, the option "Data collections previews" is switched on by default, in the system administration under `Administration > Modules > Quality management`. If it is switched on, the entry "Data collection previews" appears in the menu of the course administration, for owners and coaches of the course as well as for administrators, learning resource managers and principals:<br>
`Course > Administration > Data collection previews`

See [Module Quality management](../../manual_admin/administration/Modules_Quality_Management.md).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Quality Management: Data Collection Generators >](../area_modules/Quality_Management_Data_Collection_Generators.md)<br>
[Module Quality management >](../../manual_admin/administration/Modules_Quality_Management.md)

**Further reading**<br>
[Quality Management: Data Collection Preview >](../area_modules/Quality_Management_Data_Collection_Preview.md)<br>
[Quality Management: Overview >](../area_modules/Quality_Management/index.md)<br>
[Quality Management: Data collections >](../area_modules/Quality_Management_Data_Collections.md)

[To the top of the page ^](#Data_Collection_Preview)