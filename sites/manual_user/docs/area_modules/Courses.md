# Finding courses {: #courses}

:octicons-device-camera-video-24: **Video introduction (German)**: [Wo finde ich meine Kurse?](<https://www.youtube.com/embed/2sN32vLD9UY>){:target="_blank"}

The "Courses" menu item gives you access to the courses and possibly other learning resources available to you. Click on the "Courses" menu item in the main navigation at the top. The area is open to all logged-in users; guests and accounts with the role Invitee do not see it.

## Profile

Name | Courses
---------|----------
Available since | Release 10.0 (OO-964)

## My courses

Under "My Courses", you can view all courses and learning resources that are active or finished. You can also mark favourites and display only the favourites. Or you can use the search function to find a course or learning resource based on a keyword.

Learning resources in which you are a coach or owner are found in the "Coaching" area. Under "My Courses", learning resources are displayed in which you yourself are entered as a participant. [:octicons-tag-16:{ title="from Release 21.0 (OO-9576)" }](https://track.frentix.com/issue/OO-9576)

!!! info "Important"
    If you are a participant in the same learning resource and at the same time a coach or owner, it appears in both places: under "My courses" and in the "Coaching" area.

You can also filter your courses. In the tab "Active", by default the filters "Favourites", "Execution period", "Membership", "Result", "Author / owner" and "Implementation format" stand above the list. Under "Membership" you choose the role in which you are entered in the learning resource, for example "Booked as participant". Under "Result" you choose "Passed", "Not passed" or "No assessment". Via "More..." you show or hide individual filters. The small arrow below the filters ("Hide search filters") hides the filters and shows them again.

![Marked: menu with Save filter, arrow Hide search filters and gear Customize columns above the table](assets/courses_my_courses_filter_v3_en.png){ class="shadow lightbox" title="Tab Active in the My courses area · 2026.12.09" }

Filters can be combined. A combination you need more often you save via the menu with the three dots to the right of the filters: "Save filter". The saved filter appears under its name as an additional tab. You choose which columns the table shows via the gear "Customize columns" at the top right above the table.

### Filter and sort by execution period [:octicons-tag-16:{ title="from Release 20.3 (OO-9218)" }](https://track.frentix.com/issue/OO-9218) {: #execution_period}

The filter "Execution period" shows the courses whose execution period is "Current", "Upcoming" or "Finished".

The sort button stands at the top right above the list. Its right part opens the menu: At the top of the menu stand the criteria of the list, after the separator the sortable columns. [:octicons-tag-16:{ title="from Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949)

The menu has no criterion "Execution period" of its own. You sort by execution period via the columns "Begin" and "End": Select the column in the menu below the separator, or click its column title in the table view. The left part of the sort button then shows the column as the active criterion, and the arrow symbol shows the direction. A click on the left part reverses the direction. How the sort button works is described under [Working with tables](../basic_concepts/Table_Concept.md#sorting).

![The left part of the sort button shows the active criterion Begin, the right part opens the menu: Most used, Newest and Relevance at the top, the sortable columns below the separator line](assets/courses_sort_order_v2_en.png){ class="shadow lightbox" title="Tab Active in the My courses area · 2026.12.09" }

!!! info "Important"
    Sorted by "Begin", the list is chronological by the begin date of the execution period, sorted by "End" by the end date. With the same date, it sorts alphabetically by the title. Courses without this date, including courses without an execution period, appear at the end of the list in both directions.

A time period is not another word for the execution period, but a span such as a semester or quarter that system administrators set up centrally. Authors can choose it as the execution period of a course instead of entering a "Begin and end date". How system administrators manage the time periods is described on the page [Module Time periods](../../manual_admin/administration/Modules_Time_Period.md). How you filter your view is described under [Working with tables](../basic_concepts/Table_Concept.md).

The courses can be displayed in the table view or in the list view. In the table view, the columns "Begin" and "End" show when a course takes place. Via the gear "Customize columns" you show or hide the two columns, also if your organisation does not use the "Time periods" module. The columns "Time period" and "Time period desc.", in contrast, only appear when system administrators have switched the module on. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9295)" }](https://track.frentix.com/issue/OO-9295){:target="_blank"}

### Search

Use the search function to find all the learning resources you have access to. Enter a keyword or the course title and have the matching courses or learning resources displayed. If you do not know the exact spelling, use the asterisk `*` as a wildcard for any number of characters: `Blog*` finds courses whose title begins with "Blog", `ab*cd` courses whose title begins with "ab" and ends with "cd". If you put the search term in quotation marks, for example `"Blog"`, the search only finds courses whose title reads exactly like that.

![In the Search tab, a keyword and filters such as My resources and Status narrow down the hits, the sort button with the criterion Begin sorts the table](assets/courses_search_v3_en.png){ class="shadow lightbox" title="Tab Search in the My courses area · 2026.12.09" }

In the tab "Search", the filters are already shown. Unlike in the tabs "Active" and "Finished", the filters "My resources" and "Status" are also available here. "My resources" limits the hits to learning resources in which you are a member. Under "Status" you choose "In preparation", "Active" or "Finished".

If you do not find a course, check whether an unwanted filter is still active, for example "Result" with the value "Not passed". As long as a filter is set, the link "Reset filter" stands to the right of the tabs. It resets all filters at once.

Once you have found the course, you can also mark it as a favourite. To do this, click the flag symbol with the hint "Set bookmark": in the list view at the top right of the course row, in the table view in the first column. The empty flag with the red outline fills red, and the course appears in the tab "Favourites". A second click removes the bookmark again. On the info page of a course, the button "Set bookmark" serves the same purpose. The next time you log in, you will find the course directly in your favourites.

![Marked flag symbols at the right of the row: empty for setting the bookmark, filled red for a marked favourite](assets/courses_bookmark_v2_en.png){ class="shadow lightbox" title="Tab Active in the My courses area · 2026.12.09" }

## Educational products

The "Educational products" area appears when three conditions are met:

* System administrators have activated the [Course Planner](../area_modules/Course_Planner/index.md) in the system administration: `Administration > Modules > Course Planner`.
* In this module, the setting [Product in "My courses"](../../manual_admin/administration/Modules_Course_Planner.md#product_in_my_courses) is switched on.
* You are entered in at least one implementation.

The list shows your implementations, not individual courses. A click on the title of an implementation opens its structure, and only there do you see the courses and learning resources that belong to it. If you are entered in several implementations, they all stand in this list. The column "Product" names the educational product each implementation belongs to, the column "Progress" your learning progress in it. [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"}

![The implementation Staffel 6 - 2026 marked as a favourite stands as its own area before Educational products](assets/courses_educational_products_v1_en.png){ class="shadow lightbox" title="Educational products area in the Courses menu" }

If you have marked an implementation as a favourite, it additionally appears as its own area before "Educational products". The area carries the title of the implementation, below it its period, provided a begin or end date is entered. A click on it opens its structure directly. [:octicons-tag-16:{ title="from Release 20.0.2 (OO-8519)" }](https://track.frentix.com/issue/OO-8519)

The filter tabs "Favourites", "All", "Relevant" and "Finished" narrow down the list, the search field above it searches the title and the reference. What the individual tabs show and which columns are available is described in the section [Filtering the list](../area_modules/Coaching_Educational_Products.md#filter). It applies to all areas that list educational products.

There is no filter tab "Preparation" here. Learning resources that are not yet published you find in the area "In preparation" instead.

## In preparation [:octicons-tag-16:{ title="from Release 20.0 (OO-8506)" }](https://track.frentix.com/issue/OO-8506)

Here you see the learning resources in which you are already entered as a member, but which are not yet released for participants. They are in the status "Preparation", "Review" or "Access for coach". A click on "Learn more" opens the info page of the learning resource. There the box "Get started" shows the message "The content is not yet available", and for participants the button "Open Course" stays inactive until the course is published.

![Marked message The content is not yet available with the request to try again later, below it the inactive button Open Course](assets/courses_in_preparation_v2_en.png){ class="shadow lightbox" title="Info page of a course in the In preparation area · 2026.10.02" }

Owners open the course already in the status "Preparation", coaches from the status "Access for coach".

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Module Time periods >](../../manual_admin/administration/Modules_Time_Period.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Coaching - Educational products >](../area_modules/Coaching_Educational_Products.md)

**Further reading**<br>
[Catalog 2.0: Overview >](../area_modules/catalog2.0/index.md)<br>
[Coaching - Overview >](../area_modules/Coaching/index.md)

**youtube**<br>
[Wo finde ich meine Kurse?](<https://www.youtube.com/embed/2sN32vLD9UY>)

[To the top of the page ^](#courses)
