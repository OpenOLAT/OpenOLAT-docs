# Finding courses {: #courses}

:octicons-device-camera-video-24: **Video introduction (German)**: [Wo finde ich meine Kurse?](<https://www.youtube.com/embed/2sN32vLD9UY>){:target="_blank"}

The "Courses" menu item gives you access to the courses and possibly other learning resources available to you. Click on the "Courses" menu item in the main navigation at the top. The area is open to all logged-in users; guests and accounts with the role Invitee do not see it.

## Profile

Name | Courses
---------|----------
Available since | Release 10.0 (OO-964)

## My courses

Under "My courses", you can view all active and finished courses and learning resources in which you are a participant. You can also mark favorites and display only the favorites. Or you can use the search function to find a course or learning resource based on a keyword.

The type of your membership determines where you find a learning resource. Under "My courses" are the learning resources in which you yourself are entered as a participant. Learning resources in which you are a coach or owner are found under `Coaching > Courses`. You therefore filter by membership in Coaching: If you have several roles there, the [filter "Roles"](Coaching_Courses.md#courses_filters) narrows down the list, for example to the courses you coach. [:octicons-tag-16:{ title="from Release 21.0 (OO-9576)" }](https://track.frentix.com/issue/OO-9576)

!!! info "Important"
    If you are a participant in the same learning resource and at the same time a coach or owner, it appears in both places: under "My courses" and in the "Coaching" area.

You can also filter your courses. The small arrow above the list ("Open search filters") opens the filters. In the tab "Active", by default the filters "Favorites", "Execution period", "Result", "Author / owner" and "Implementation format" stand above the list. [:octicons-tag-16:{ title="from Release 21.2.1 (OO-10237)" }](https://track.frentix.com/issue/OO-10237) Under "Result" you choose "Passed", "Not passed" or "No assessment". Via "More..." you show or hide individual filters. The same arrow, now below the filters ("Hide search filters"), hides them again.

![Marked: menu with Save filter, arrow Hide search filters and gear Displayed columns above the table](assets/courses_my_courses_filter_v4_en.png){ class="shadow lightbox" title="Tab Active in the My courses area · 2026.12.22" }

Filters can be combined. A combination you need more often you save via the menu with the three dots to the right of the filters: "Save filter". The saved filter appears under its name as an additional tab. You choose which columns the list shows in the table view via the gear "Displayed columns" at the top right above the table.

Your favorites are also divided by membership. The tab "Favorites" in "My courses" shows marked courses that you attend as a participant and marked courses that are openly accessible or bookable for you. With the filter "Favorites", you also narrow down the other tabs to marked courses. Courses that you have marked as a favorite as a coach or owner are found in the tab "Favorites" of the area [Coaching - Courses](Coaching_Courses.md).

### Filter and sort by execution period [:octicons-tag-16:{ title="from Release 20.3 (OO-9218)" }](https://track.frentix.com/issue/OO-9218) {: #execution_period}

The filter "Execution period" shows the courses whose execution period is "Current", "Upcoming" or "Finished".

The sort button stands at the top right above the list. Its right part opens the menu: At the top of the menu stand the criteria of the list, after the separator the sortable columns. Which criteria these are and what they mean is described in the section [Sorting courses](#sort). [:octicons-tag-16:{ title="from Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949)

The menu has no criterion "Execution period" of its own. You sort by execution period via the columns "Begin" and "End": Select the column in the menu below the separator, or click its column title in the table view. The left part of the sort button then shows the column as the active criterion, and the arrow symbol shows the direction. A click on the left part reverses the direction. How the sort button works is described under [Working with tables](../basic_concepts/Table_Concept.md#sorting).

![The left part of the sort button shows the active criterion Begin, the right part opens the menu: Most used, Newest and Relevance at the top, the sortable columns below the separator line](assets/courses_sort_order_v2_en.png){ class="shadow lightbox" title="Tab Active in the My courses area · 2026.12.09" }

!!! info "Important"
    Sorted by "Begin", the list is chronological by the begin date of the execution period, sorted by "End" by the end date. With the same date, it sorts alphabetically by the title. Courses without this date, including courses without an execution period, appear at the end of the list in both directions.

A time period is not another word for the execution period, but a span such as a semester or quarter that system administrators set up centrally. Authors can choose it as the execution period of a course instead of entering a "Begin and end date". How system administrators manage the time periods is described on the page [Module Time periods](../../manual_admin/administration/Modules_Time_Period.md). How you filter your view is described under [Working with tables](../basic_concepts/Table_Concept.md).

The courses can be displayed in the table view or in the list view. In the table view, the columns "Begin" and "End" show when a course takes place. Via the gear "Displayed columns" you show or hide the two columns, also if your organisation does not use the "Time periods" module. The columns "Time period" and "Time period desc.", in contrast, only appear when system administrators have switched the module on. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9295)" }](https://track.frentix.com/issue/OO-9295){:target="_blank"}

### Sorting courses [:octicons-tag-16:{ title="from Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943){:target="_blank"} {: #sort}

If you have many courses in "My courses", bring the ones that matter right now to the top: courses you are working with, or courses you have just been added to. To do so, click the right part of the sort button at the top right above the list, see the image in the section [Filter and sort by execution period](#execution_period). In the menu, choose "Most used", "Newest" or "Relevance" above the separator. The criteria are based on your own visits and memberships and are available without any further setting. Every opening of a course counts as a visit.

* **Most used:** The courses you have opened often and recently stand at the top. Every opening counts, older visits count less and less over time. A course you used often months ago therefore slips below a course you open daily this week. Courses you have never opened stand at the end.
* **Newest:** The courses you were added to most recently stand at the top, even if you have never opened them. What counts is the day on which you were first entered in the course as owner, coach or participant, also via a group or an implementation in the [Course Planner](Course_Planner/index.md). Courses in which you are not a member, for example further hits in the tab "Search", stand at the end.
* **Relevance:** combines both. A course you have just been added to gets a head start and stands at the top for the first few days, even before you open it for the first time. Compared with a course you use daily, it is level after about one week. If you do not open it, it then sinks and stands clearly lower after about two weeks. The head start ends as soon as you open the course for the third time. After that, only how often and how recently you use it counts.

![A new course that was never opened starts above a course used daily, is level after about one week and then sinks](assets/courses_sort_relevance_v1_de.svg){ class="shadow lightbox" title="Course of the Relevance sorting · 2026.12.10" }

If you are looking for the courses you visited last, choose "Most used". Besides how often, this criterion takes into account how recently you opened a course: a visit from yesterday counts more than one from last month. A course you opened only once yesterday may therefore stand below a course you use daily this week.

As long as you do not choose another criterion, the list is sorted by "Title". OpenOlat remembers your choice for your next visit to the list.

[Authoring](Authoring/index.md#sort_columns) offers the same three criteria in the sort button; there, too, the title applies as long as you do not choose another criterion. The course list under `Coaching > Courses` also offers the three criteria. What they order by there and how you reverse the order is described in [Coaching - Courses: Sorting courses](Coaching_Courses.md#courses_sort). The widget "Courses" on the [Coaching entry page](Coaching/Widgets.md#widget_courses) always orders its courses by relevance. In the area "In preparation" with the learning resources that are not yet published, you sort in the table view via the column titles.

![Which course list offers which sorting and how it is sorted when opened](assets/courses_sort_per_list_v1_de.svg){ class="shadow lightbox" title="Sorting per course list · 2026.12.10" }

### Search

In the tab "Search", you find the learning resources in which you are a participant, and additionally those that are openly accessible or bookable for you. Enter a keyword or part of the course title: the search finds all titles that contain the term at any position. If you do not know the exact spelling, use the asterisk `*` as a wildcard for any number of characters: `Blog*` finds courses whose title begins with "Blog", `ab*cd` courses in whose title "ab" is followed at a later point by "cd". If you put the search term in quotation marks, for example `"Blog"`, the search only finds courses whose title reads exactly like that. You search for courses that you coach or own under `Coaching > Courses`.

![In the Search tab, a keyword and filters such as My resources and Status narrow down the hits, the sort button with the criterion Begin sorts the table](assets/courses_search_v4_en.png){ class="shadow lightbox" title="Tab Search in the My courses area · 2026.12.22" }

In the tab "Search", the filters are already shown. Unlike in the tabs "Active" and "Finished", the filters "My resources" and "Status" are also available here. "My resources" limits the hits to learning resources in which you are a participant. Under "Status" you choose "In preparation", "Active" or "Finished".

If you do not find a course, check whether an unwanted filter is still active, for example "Result" with the value "Not passed". As long as a filter is set, the link "Reset filter" stands to the right of the tabs. It resets all filters at once.

Once you have found the course, you can also mark it as a favorite. To do this, click the flag symbol with the hint "Set bookmark": in the list view at the top right of the course row, in the table view in the first column. The empty flag with the red outline fills red, and the course appears in the tab "Favorites". A second click removes the bookmark again. On the info page of a course, the button "Set bookmark" serves the same purpose. The next time you log in, you will find the course directly in your favorites.

![Marked flag symbols at the right of the row: empty for setting the bookmark, filled red for a marked favorite](assets/courses_bookmark_v2_en.png){ class="shadow lightbox" title="Tab Active in the My courses area · 2026.12.09" }

## Educational products

In the "Educational products" area, you find offers with several courses, for example a training program. It appears as soon as you are entered in an implementation, i.e. in a concrete offer of an educational product with its own members. If the offer comprises exactly one course (type "Single course"), you find that course under "My courses".

If the area is missing although you are entered, ask the system administrators: they switch on the [Course Planner](../area_modules/Course_Planner/index.md) and the setting [Products in "Courses"](../../manual_admin/administration/Modules_Course_Planner.md#product_in_my_courses) for this.

The list shows your implementations. A click on the title opens the structure of the implementation with the courses and learning resources that belong to it. The column "Product" names the educational product each implementation belongs to, the column "Progress" your learning progress in it. [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"}

You mark an implementation that you need often as a favorite with the flag symbol in the first column. It then additionally appears as its own area before "Educational products". The area carries the title of the implementation, below it its period, provided a begin or end date is entered. A click on it opens its structure directly. [:octicons-tag-16:{ title="from Release 20.0.2 (OO-8519)" }](https://track.frentix.com/issue/OO-8519)

![Two implementations stand as their own areas before Educational products, below them the list with product, begin and end](assets/courses_educational_products_v2_en.png){ class="shadow lightbox" title="Educational products area in the Courses menu · 2026.12.23" }

The filter tabs "Favorites", "All", "Relevant" and "Finished" narrow down the list, the search field above it searches the title and the reference of the implementation and of the product. What the individual tabs show and which columns are available is described in the section [Filtering the list](../area_modules/Coaching_Educational_Products.md#filter). It applies to all areas that list educational products.

You find learning resources that are not yet published in the area "In preparation".

## In preparation [:octicons-tag-16:{ title="from Release 20.0 (OO-8506)" }](https://track.frentix.com/issue/OO-8506)

Here you see the learning resources in which you are already entered as a participant, but which are not yet released for participants. They are in the status "Preparation", "Review" or "Access for coach". A click on "Learn more" opens the info page of the learning resource. There the box "Get started" shows the message "The content is not yet available", and for participants the button "Open Course" stays inactive until the course is published.

![Marked message The content is not yet available with the request to try again later, below it the inactive button Open Course](assets/courses_in_preparation_v2_en.png){ class="shadow lightbox" title="Info page of a course in the In preparation area · 2026.10.02" }

Owners open the course already in the status "Preparation", coaches from the status "Access for coach".

You sort this list in the table view via the column titles, for example "Title of learning resource" or "Begin". You switch to the table view via the button "Table view" above the list. The list has no sort button.

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Courses >](../area_modules/Coaching_Courses.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)<br>
[Module Time periods >](../../manual_admin/administration/Modules_Time_Period.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Coaching - Widgets >](../area_modules/Coaching/Widgets.md)<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Coaching - Educational products >](../area_modules/Coaching_Educational_Products.md)

**Further reading**<br>
[Catalog 2.0: Overview >](../area_modules/catalog2.0/index.md)<br>
[Roles and their working areas >](../basic_concepts/Roles_Home_Areas.md)

**youtube**<br>
[Wo finde ich meine Kurse?](<https://www.youtube.com/embed/2sN32vLD9UY>)

[To the top of the page ^](#courses)
