# Catalog 2.0 - Sorting/order {: #catalog_sort}

In Catalog 2.0, offers can be compiled manually or dynamically. If course owners have specified during configuration that they want their course to appear in the catalog, entries are dynamically added to the catalog.

This raises the question of where in the catalog the offers are displayed.


## Sorting/order on the catalog start page {: #sorting_startpage}

On the start page of the catalog, the order of the objects is determined by the launchers. The sections are referred to as launchers.

![Each launcher is a section of its own on the start page, here a taxonomy level with its categories and below it selected learning resources](assets/catalog20_sort_offers_startpage_v2_en.png){ class="shadow lightbox" title="Start page of the catalog · 2026.09.28" }

!!! note "How do I display my courses in the catalog?"
    Instructions on how to display courses in the catalog.<br>
    [How do I display my courses in the catalog? >](../../manual_how-to/catalog/catalog.md)


### Set the order of launchers {: #sorting_startpage_launcher}

The order of the launchers (sections on the start page) is defined in the system administration under:<br>
`Administration > Modules > Catalog > Segment "Launch page"`

The order can be set by clicking on the double arrows at the beginning of the lines.

![The double arrows in the Position column move a launcher up or down on the start page of the catalog](assets/catalog20_sort_offers_startpage_launchers_v2_en.png){ class="shadow lightbox" title="Segment Launch page in the module Catalog · 2026.12.09" }

[To the top of the page ^](#catalog_sort)

---


### Sorting within the launcher {: #sorting_startpage_inside_launcher}

Within a launcher, the order of the offers depends on the launcher type:

!!! note "Launcher type"
    System administrators configure the launcher types in the system administration under: `Administration > Modules > Catalog > Segment "Launch page"`<br>
    [Launcher type >](../../manual_admin/administration/Modules_Catalog_2.0.md#tab_start_page)


**Launcher type "Static text":**<br>
OpenOlat does not sort the contents automatically.

**Launcher type "Popular courses":**<br>
The order of the offers is determined by the number of clicks on course components during the last 28 days. Only courses with the status "Published" are taken into account.

**Launcher type "Last published":**<br>
The order of offers is determined by publishing date.

**Launcher type "Random":**<br>
The offers appear in random order.

**Launcher type "Taxonomy level":**<br>
A launcher of the type "Taxonomy level" does not show courses and learning resources directly. The taxonomy levels shown correspond to folders in which the courses and learning resources are found.<br>
The offers are automatically selected based on the taxonomy and then listed alphabetically on a microsite that opens when you click on one of the taxonomy levels in a launcher of the type "Taxonomy level".

**Launcher type "Selected learning resources":**<br>
The manually added learning resources can be sorted by clicking on the double arrows in front of the entries.

**Launcher type "Selected implementations":**<br>
The manually added implementations can be sorted by clicking on the double arrows in front of the entries.

[To the top of the page ^](#catalog_sort)

---


### Set the order of subpages/categories {: #sorting_startpage_categories}

If a launcher is to display subcategories, a launcher of the "taxonomy level" type is used.

![The launcher of the type Taxonomy level shows its sub-pages as tiles in the order of the taxonomy levels](assets/catalog20_sort_offers_microsites_taxonomy1_v2_en.png){ class="shadow lightbox" title="Start page of the catalog · 2026.12.09" }

The order of entries within a launcher of the type "Taxonomy level" (order of subpages/categories in the catalog) is determined by the structure of the taxonomy. You therefore change it in the taxonomy, in the system administration under:<br>
`Administration > Modules > Taxonomy > "Your taxonomy" > Tab "Levels"`

Example: Taxonomy structure for the launcher displayed above:

![The row menu of a taxonomy level opens the level for editing with Edit](assets/catalog20_sort_offers_microsites_taxonomy2_v2_en.png){ class="shadow lightbox" title="Levels tab of the taxonomy · 2026.12.09" }

* In the row of the level, click the three dots and then "Edit".<br>
* In the "Metadata" tab, the "Order" field specifies the sorting order.<br>
* The number in the field "Order" of the level also determines the position within the launcher. The level with the smallest number comes first. With the same number, the name decides alphabetically, and levels without a number come last. In the example shown below, eAssessment carries the number 1 and appears second in the catalog.

![The Order field with the value 1 places the level eAssessment second in the launcher](assets/catalog20_sort_offers_microsites_taxonomy3_v2_en.png){ class="shadow lightbox" title="Metadata tab of a taxonomy level · 2026.12.09" }

!!! info "Important"

    A change in the taxonomy structure not only affects the catalog, but also everywhere else where this taxonomy is used for selection. 


[To the top of the page ^](#catalog_sort)

---


## Sorting/order within categories (microsites) of the catalog {: #sorting_microsites}


### Choosing the sort order {: #sorting_microsites_button}

The sort button sits at the top right above the list of a category. It has two parts. The left part names the active criterion, the arrow symbol shows the direction, and a click on it reverses the direction. The right part opens the menu. [:octicons-tag-16:{ title="from Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949){:target="_blank"}

![The menu of the sort button lists Relevance above the separator line and below it all columns by which you can sort the offers](assets/catalog20_sort_offers_microsites_sort_button_v2_en.png){ class="shadow lightbox" title="Table view of a catalog category · 2026.12.09" }

At the top of the menu stands "Relevance". After the separator follow all sortable columns of the list, among them "Time period" and "Time period desc.". How the sort button works is described in [Working with tables](../basic_concepts/Table_Concept.md#sorting).

!!! info "Important"
    The sort button only appears when "Sorting by priority" is activated. Without this setting the list is sorted by title in ascending order and can only be re-sorted in the table view through the column titles. The section [Sorting by priority](#sorting_microsites_by_priority) describes the activation.

!!! info "Module Time periods"
    The columns "Time period" and "Time period desc." appear in the list as soon as system administrators have switched on the "Time periods" module. The columns "Begin" and "End" are available regardless of it. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9295)" }](https://track.frentix.com/issue/OO-9295){:target="_blank"}<br>
    [Module Time periods >](../../manual_admin/administration/Modules_Time_Period.md)

[To the top of the page ^](#catalog_sort)

---


### Sorting through the column titles [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9218)" }](https://track.frentix.com/issue/OO-9218){:target="_blank"} {: #sorting_microsites_lists}

As with all lists in OpenOlat, the offerings in the catalog can also be sorted by clicking on a column title.

!!! note "Note"
    The "Time period" column sorts chronologically by the time frame and not alphabetically by the short label: first by the begin date, then by the end date, and finally by the title. Entries without a time period always appear at the end of the list.

    The "Time period desc." criterion sorts alphabetically by the description. Entries without a description appear at the end of the list.

[To the top of the page ^](#catalog_sort)

---


### Sorting by priority [:octicons-tag-16:{ title="from Release 20.2.0 (OO-9039)" }](https://track.frentix.com/issue/OO-9039){:target="_blank"} {: #sorting_microsites_by_priority}

System administrators activate "Sorting by priority" in the system administration under:<br>
`Administration > Modules > Catalog > Segment "Settings" > Toggle button "Sorting by priority"`

The sort button then appears at the top right above a list. Its default criterion is "Relevance".

![Unless you choose otherwise, the catalog sorts the offers by relevance, as the sort button above the list shows](assets/catalog20_sort_offers_microsites_button_relevance_v2_en.png){ class="shadow lightbox" title="Tile view of a catalog category · 2026.12.09" }

If the criterion "Relevance" is selected, the catalog sorts in several stages:<br>
1. Criterion: Sorting by priority<br>
2. Criterion: Sorting by start date<br>
3. Criterion: Sorting by end date<br>
4. Criterion: Sorting by title (alphabetically)

If no date is specified, entries without a date are displayed after those with a date.

[To the top of the page ^](#catalog_sort)

---


### Where can I set priorities? [:octicons-tag-16:{ title="from Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #sorting_microsites_define_priority}

You set the priority with the offer, in the "Settings" section below the overview of the offers. The row "Catalog priority when sorting" shows the current value, the "Edit" button next to it opens the "Change priority" dialog.

**In a course:**<br>
`Course > Administration > Settings > Tab "Share" > Section "Settings" > Row "Catalog priority when sorting" > Button "Edit"`

**In the Course Planner:**<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Offers > Section "Settings" > Row "Catalog priority when sorting" > Button "Edit"`

For an implementation, the section also contains the "Booking" setting, which is described in the [manual page on implementations](Course_Planner_Implementations/Catalog.md#tab_catalog_settings).

Example Course Planner:

![The row Catalog priority when sorting with the value Normal and the Edit button, above it the Booking selection](assets/catalog20_sort_offers_microsites_cp_change_priority_v2_en.png){ class="shadow lightbox" title="Settings section in the Catalog tab of an implementation · 2026.09.28" }

[To the top of the page ^](#catalog_sort)

---


### What priorities can be set? {: #sorting_microsites_priorities}

As a priority, you can select a preset boost value or enter your own boost value. The higher the boost value, the further up an offer will appear in the catalog. With your own boost values, you fine-tune the display order.

- Normal (boost value 0)
- Medium (boost value 1000)
- High (boost value 2000)
- Very high (boost value 3000)
- Ultimate (boost value 4000)
- Custom (your own boost value)

![Priority selection High with the corresponding boost value 2000](assets/catalog20_sort_offers_microsites_boost_v2_en.png){ class="shadow lightbox" title="Dialog Change priority · 2026.12.09" }

!!! info "Important"

    Sorting by priority does not affect the sorting on the start page. There, the respective launcher types and the manual arrangement in the system administration determine the order of the offers.


[To the top of the page ^](#catalog_sort)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I present my courses in the OpenOlat catalog? >](../../manual_how-to/catalog/catalog.md)<br>
[Module Catalog >](../../manual_admin/administration/Modules_Catalog_2.0.md)<br>
[Module Time periods >](../../manual_admin/administration/Modules_Time_Period.md)<br>
[Implementations: Catalog >](Course_Planner_Implementations/Catalog.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)

**Further reading**<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Catalog 2.0 - Design >](../../manual_user/area_modules/catalog2.0_design.md)<br>
[Externally available catalog >](../../manual_user/area_modules/catalog2.0_web.md)

[To the top of the page ^](#catalog_sort)
