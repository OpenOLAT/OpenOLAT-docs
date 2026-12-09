# Working with tables {: #tables}

You operate all lists in OpenOlat the same way: You filter, sort and set them up alike, for example in the [Courses](../area_modules/Courses.md) section, in the [Authoring](../area_modules/Authoring/index.md) section or in Coaching. Which filters and sort criteria a list offers depends on the list. This page describes the operation that all lists have in common.

## The filter bar [:octicons-tag-16:{ title="from Release 16.0 (OO-5480)" }](https://track.frentix.com/issue/OO-5480){:target="_blank"} {: #filter_bar}

The filter bar stands above the list. It shows the displayed filters as buttons, followed by the button "More...". If the list allows your own filter tabs, the menu with the three dots with "Save filter" stands on the right of the filter bar. As soon as a filter is set, the button "Reset filter" appears: in lists with filter tabs on the right next to the tabs, in lists without filter tabs on the right of the filter bar. With the button "Hide search filters" (small arrow below the filters) you collapse the filter bar, with "Open search filters" you expand it again.

You select filters either in drop-down menus or enter a value in an input field. To apply a filter, click the filter, select the desired value and then click "Apply". To remove a single filter, click "Remove filter" in the opened filter. You remove all filters at once with the button "Reset filter".

The active filters are combined. The list therefore only shows entries that match **all** filters.

### Add and remove filters [:octicons-tag-16:{ title="from Release 21.2 (OO-10083)" }](https://track.frentix.com/issue/OO-10083){:target="_blank"} {: #add_filters}

With the button "More..." in the filter bar you choose which filters stand in the bar. Tick the desired filters in the window that opens and confirm with "Save". "Reset" restores the original selection of the list, "Cancel" discards your change.

OpenOlat remembers which filters you have added via "More...". On your next visit they stand in the filter bar again, and they remain visible when you switch to another filter tab. This applies in all lists that save your personal settings such as the column selection and the sorting, for example in the "Courses" section, in Authoring, in the Media Center, in folders and in the catalog. In the other lists the selection applies until you leave the list.

Only the filters that stand in the bar are remembered, not the values you have set in them. You save set values with ["Save filter"](#save_filter) as your own filter tab.

Some predefined filter tabs set fixed filters. These filters do not appear in the filter bar and cannot be changed.

![OpenOlat keeps the filters you add via More... and confirm with Save or Reset in the settings of the list and shows them again; Save filter creates a custom filter tab with the values](assets/table_concept_filter_selection_v1_en.svg){ class="shadow lightbox" title="Saved filter selection of a list · 2026.12.09" }

### Save filter [:octicons-tag-16:{ title="from Release 16.0 (OO-5482)" }](https://track.frentix.com/issue/OO-5482){:target="_blank"} {: #save_filter}

A combination of filters you need more often you save together with the set values as your own filter tab. To do so, click the menu with the three dots on the right of the filter bar and then "Save filter". Your saved filters then stand above the filter bar as filter tabs. When one of your own filter tabs is active, the same menu also offers "Delete filter" and "Update filter". The menu only appears in lists that allow your own filter tabs.

![A saved filter appears as its own filter tab above the list; when it is active, the menu with the three dots on the right of the filter menu offers Delete filter and Update filter next to Save filter](assets/table_concept_filter_menu_v1_en.png){ class="shadow lightbox" title="Custom filter tab in Authoring · 2026.12.09" }

### Table settings on narrow screens {: #table_settings}

If the browser window is narrower than 540 pixels, for example on a smartphone, OpenOlat hides the filter bar, the sort button, the gear, the button "Download" and the number of entries. Instead, a button with three dots ("Table settings") stands on the right above the list. It opens the dialog "Table settings" with these areas, from top to bottom:

- The button "Reset filter" removes all set filters.
- Under "Sorted by", the link "Sorted by" with the active criterion shows how the list is sorted. A click on it opens the list of criteria.
- Under "Filters", all filters of the list stand directly one below the other, including those that only appear via "More..." in the filter bar.
- Under "Settings", you select the displayed columns with "Displayed columns".

"Close" closes the dialog. The dialog does not offer "Save filter". You create your own filter tab in a wider window.

In a wider window you find the same settings directly above the list: the filters in the filter bar, the sorting in the [sort button](#sorting) and the columns in the gear "Customize columns".

## Filter tabs {: #filter_tabs}

Above the filter bar you will find the filter tabs. They contain the predefined filters and your own saved filters.

Some tables also offer predefined, context-specific filters whose meaning depends on the respective function. In Coaching, for example, the "Relevant" filter shows the courses currently most important to the coach, i.e. courses with the status "Published" and "Access for coach". See [Coaching - Courses](../area_modules/Coaching_Courses.md).

## Sorting [:octicons-tag-16:{ title="from Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949){:target="_blank"} {: #sorting}

The sorting determines the order of the entries, for example the newest first or alphabetically by title. You sort via the sort button or via the column titles.

The sort button stands at the top right above the list. It has two parts so that you can reverse the direction with one click without opening the menu:

- **Left part:** It names the active criterion, and the arrow symbol shows the direction. When you move the mouse over it, the direction appears as text, "Ascending" or "Descending". A click on the left part reverses the direction.
- **Right part:** The downward arrow (on mouse-over "Sort table") opens the menu. At the top of the menu stand the criteria of the list that do not correspond to a single column, for example "Relevance". After the separator follow all sortable columns of the list, including columns you have hidden under "Customize columns".

A click on another criterion in the menu makes it the active criterion. A click on the active criterion reverses the direction. Only the active criterion carries the arrow symbol in the menu.

![The left part of the sort button shows the active criterion with its direction and reverses it on click, the right part opens the menu: list criteria above the separator, all sortable columns below](assets/table_concept_sort_button_v1_en.svg){ class="shadow lightbox" title="Sort button above a list · 2026.12.09" }

A click on a column title sorts the list by this column, a second click reverses the direction. The sort button takes over the column as the active criterion.

If no criterion is active, the left part is missing. You do not see the sort button if the list is empty or offers no sort criteria. The catalog, for example, only offers it if [Sorting by priority](../area_modules/catalog2.0_sort_offers.md#sorting_microsites_by_priority) is switched on. In a narrow browser window you sort via the [table settings](#table_settings).

## Mass actions {: #bulk_actions}

If you have selected one or more entries in the table, the available mass actions appear above the table. This way you edit several entries at the same time.

## Search {: #search}

With the search you find specific entries. The selected filters remain active. Conversely, you narrow down your search results further with the filters.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Finding courses >](../area_modules/Courses.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Coaching - Courses >](../area_modules/Coaching_Courses.md)<br>
[Catalog 2.0 - Sorting/order >](../area_modules/catalog2.0_sort_offers.md)

**Further reading**<br>
[General information on the search >](Search_General/index.md)<br>
[Folder concept >](Folder_Concept/index.md)<br>
[Media Center Concept >](Media_Center_Concept/index.md)

[To the top of the page ^](#tables)
