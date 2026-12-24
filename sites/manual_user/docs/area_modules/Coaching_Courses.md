# Coaching - Courses {: #courses}


![Next to the scope Courses, the scope Other resources lists your own learning resources, here a wiki, a form and a test, with filter tabs, filters and status](assets/coaching_courses2_v5_en.png){ class="shadow lightbox" title="Courses in Coaching, scope Other resources · 2026.12.09" }


### WHICH courses and learning resources does the course list show? {: #courses_which}

You open the course list on the [entry page of Coaching](Coaching/index.md) with the button "Courses". It shows the courses and learning resources you are responsible for, divided into two scopes:

* **Courses** [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946){:target="_blank"}: courses with the [usage](../learningresources/General_Functions_Concept.md#usage) "Standalone" or "Use in Course Planner" that you own or in which you are master coach or coach. In addition, learning resources with the usage "Standalone" that are not courses, for example a test, if you own them or are coach in them.
* **Other resources** [:octicons-tag-16:{ title="from Release 20.1.5 (OO-8870)" }](https://track.frentix.com/issue/OO-8870){:target="_blank"}: learning resources with the usage "Embedding" or "Template" that you own, for example a test, a wiki or a course template.

You see the button "Courses" as an owner, coach or master coach. As an owner, a learning resource other than a course is also enough, for example a test or a wiki. The section [Who sees which button?](Coaching/Who_Sees_What.md#visibility) shows the exact conditions of all buttons.

The scope selection above the list only appears if the scope "Other resources" is offered to you as well; the tip below says when that is the case. Otherwise the course list shows the scope "Courses" directly. In the image at the top of the page, both scopes are available; "Other resources" is selected.

!!! tip "This is where you find your embedded resources and your templates"

    The scope "Other resources" is intended for people without author rights. You see it if you own at least one learning resource with the usage "Embedding" or "Template" with a status from "Preparation" to "Finished" and have neither the role Author nor Learning resource manager nor Administrator. With one of these roles, you manage the same resources in [Authoring](Authoring/index.md); the scope is then not offered to you. For all other owners, it is the only way to a learning resource that is embedded in someone else's course.

Up to Release 21.1, the two scopes "As coach" and "As owner" stood in place of the scope "Courses". Today you distinguish by role with the filter "Roles", see [Predefined filter tabs and filters](#courses_filters).

![Up to 21.1 three scopes, from 21.2 the scope Courses with the sources owner, master coach and coach, each with its starting status and counting rule, plus Other resources unchanged](assets/coaching_courses_scope_v1_de.svg){ class="shadow lightbox" title="Scopes of the course list in Coaching up to 21.1 and from 21.2 · 2026.12.09" }

In the scope "Courses", OpenOlat brings together the courses from three roles in one list:

* **Owner**: courses you own, in every status from "Preparation" to "Finished".
* **Master coach** [:octicons-tag-16:{ title="from Release 21.2 (OO-9111)" }](https://track.frentix.com/issue/OO-9111){:target="_blank"}: courses of Course Planner [implementations](Course_Planner_Implementations/index.md) in which you are master coach, in the status "Access for coach", "Published" and "Finished". This role only exists if the Course Planner is switched on.
* **Coach**: courses in which you are coach, in the status "Access for coach", "Published" and "Finished".

Each course appears only once in the list. If you have several of these roles in a course, the first one in the order owner, master coach, coach applies. This role also determines whom the numbers of the row count. In courses you own, the columns count all participants of the course. In courses in which you are master coach or coach, they only count the participants you coach in this role: if, for example, you only coach one group of the course, only its participants count. The column "Participants" can therefore show fewer people than are enrolled in the course.

[To the top of the page ^](#courses)

---

### Predefined filter tabs and filters [:octicons-tag-16:{ title="from Release 20.0.4 (OO-8677)" }](https://track.frentix.com/issue/OO-8677) {: #courses_filters}

Predefined filter tabs are available above the list. They narrow down which courses are displayed. In the scope "Courses", six tabs are available:

* **Favorites**: only the courses you have marked as a favorite.
* **All**: all courses regardless of status.
* **Relevant** [:octicons-tag-16:{ title="from Release 20.2.2 (OO-9167)" }](https://track.frentix.com/issue/OO-9167) (selected by default when opening): courses with the status "Published" and "Access for coach", i.e. the currently active courses that may require action. If you own courses, the tab also shows the status "Preparation" and "Review" [:octicons-tag-16:{ title="from Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}.
* **Published**: only courses with the status "Published".
* **Access for coach**: only courses with the status "Access for coach".
* **Finished**: only courses with the status "Finished".

In the scope "Courses", the filter "Status" offers the status "Preparation" and "Review" as soon as you own courses. If you have more than one of the three roles, the filter "Roles" appears as well, with the values "As course owner", "As master coach" and "As coach". With it you narrow down the list to the courses of one role, for example to the courses you only coach. A course counts towards the role with which it appears in the list [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946){:target="_blank"}.

In the scope "Other resources", the same six tabs are available [:octicons-tag-16:{ title="from Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}. Because you own these resources, "Relevant" covers the status "Preparation", "Review", "Access for coach" and "Published" here. The default when opening is "All" here. OpenOlat does not load course statistics for embedded resources and templates. That is why the filters for visits, assessments, number of participants and certificates are missing here. Available here are the filters "Favorites", "Execution period", "Status", "Implementation format" and "Type". If your resources belong to educational products, the filter "Products" is added. Only courses carry an implementation format, course templates included. Tests, wikis and other learning resources drop out of the list when the filter "Implementation format" is active.

If you coach many courses, the filter "Implementation format" brings together the courses with a similar coaching effort, for example the self-study courses whose progress you check continuously. The filter is available in both scopes and narrows down the list to courses of one or more formats, for example to all lectures [:octicons-tag-16:{ title="from Release 21.0.6 (OO-9879)" }](https://track.frentix.com/issue/OO-9879){:target="_blank"}.

All formats that are defined in the system administration under `Administration > Modules > Course > Segment "Implementation formats"` are available for selection, see [Module Course](../../manual_admin/administration/Modules_Course.md#implementation_formats). The format of a course is selected in the course under `Course > Administration > Settings`, tab "Metadata", see [Implementation format](../learningresources/Course_Settings_Metadata.md#educational_type). Courses without a selected format do not appear when the filter is active.

![Filter Implementation format set to Blended-learning and Self-study, the column Implementation format shows only these formats](assets/coaching_courses_educational_type_filter_v2_en.png){ class="shadow lightbox" title="Courses in Coaching, filter Implementation format · 2026.12.09" }

For more information on working with filters and filter tabs in general, see [Working with tables](../basic_concepts/Table_Concept.md). A tab of this view can also be set as a [personal landing page](../personal_menu/Settings.md#landing_page).

[To the top of the page ^](#courses)

---

### Course search {: #courses_search}

With the search field above the list, you narrow down the courses by title, reference or external ID. The search does not distinguish between upper and lower case. Without further characters, it finds all courses that contain the search term at any position.

If you do not know the exact spelling, use the asterisk `*` as a wildcard. It stands for any number of characters [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9630)" }](https://track.frentix.com/issue/OO-9630){:target="_blank"}:

* `Blog*` finds courses whose title begins with "Blog".
* `*2026` finds courses whose title ends with "2026".
* `ab*cd` finds courses whose title begins with "ab" and ends with "cd", regardless of what lies in between.

At the beginning or end of the term, the asterisk works in the same way in the [Courses](Courses.md) area. If it is in the middle, the search there finds both parts at any position in the title.

[To the top of the page ^](#courses)

---

### Sorting courses [:octicons-tag-16:{ title="from Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943){:target="_blank"} {: #courses_sort}

If you coach or own many courses, the sort button brings the list into the order you need right now: by your use, by the start of your role in the course or by a column such as "Title". Click the right part of the sort button at the top right above the list and choose a criterion in the menu. Above the separator stand "Most used", "Newest" and "Relevance", below it the sortable columns.

![Sort button with the active criterion Most used, in the menu above the separator Most used, Newest and Relevance](assets/coaching_courses_sort_v1_en.png){ class="shadow lightbox" title="Courses in Coaching, sort menu · 2026.12.23" }

* **Most used:** orders by how often and how recently you have opened a course. Courses you have never opened always stand at the end of the list, even if you reverse the order.
* **Newest:** orders by how long you have had your role in the course. If you have several roles in a course, the first one in the order owner, master coach, coach counts.
* **Relevance:** combines both, your use and how new your role in the course is. From the third opening of a course onwards, only your use counts.

As long as you do not choose another criterion, the list is sorted by "Most used". OpenOlat remembers your choice for your next visit to the list.

If the courses you are looking for stand at the other end of the list, reverse the order: click the left part of the sort button, which names the active criterion. Read more about the sort button under [Working with tables](../basic_concepts/Table_Concept.md#sorting).

The sorting "Relevance" determines the order of the courses. The [filter tab "Relevant"](#courses_filters), in contrast, selects which courses appear in the list, based on their status, for example "Published".

For "Most used" and "Relevance", every opening of a course counts as a visit, and older visits count less and less over time. How this calculation affects the list "My courses" is described in [Finding courses: Sorting courses](Courses.md#sort).

[To the top of the page ^](#courses)

---

### WHAT does the list show? [:octicons-tag-16:{ title="from Release 20.1.1 (OO-8806)" }](https://track.frentix.com/issue/OO-8806) {: #courses_what}

!!! tip "Tip"

    By clicking on the small buttons at the top right above the list, you can switch between list view and table view at any time.

![Table view, chosen with the two view buttons: per course Time period, Begin, End, Status, Participants, Not visited and Last visit](assets/coaching_courses3_v5_en.png){ class="shadow lightbox" title="Courses in Coaching in table view · 2026.12.09" }


You see at a glance, for example,

* which courses you own and in which you are master coach or coach,
* how many participants you accompany in these courses
* and how far the processing of these courses has progressed overall.

From this list, you can switch directly to a course and its assessment tool.<br>
Clicking on a course name takes you directly to the course. There, you can navigate further to individual participants and view performance summaries or the absence management.

You can choose which columns are displayed by clicking on the gear icon at the top right.

* **ID** (unique number)
* **Bookmark**
* **Type** (icon for the type of the learning resource, a cube for courses)
* **Technical Type** (e.g. "Learning path" or "Conventional course")
* **Title**
* **Ext. ID** (external ID, which may follow a different system than the ID automatically assigned by OpenOlat)
* **Reference**
* **Time period** (time period the course uses as its implementation period, for example a semester) [:octicons-tag-16:{ title="from Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}
* **Time period desc.** (description of this time period) [:octicons-tag-16:{ title="from Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}
* **Begin** (begin of the implementation period of this course)
* **End** (end of the implementation period of this course)
* **Implementation format** (format selected in the course under `Course > Administration > Settings`, tab "Metadata", for example "Lecture"; hidden by default)
* **Ref.** (number of products whose implementations use this course, only with the Course Planner switched on. A click on the number opens a window with these products and a link to each product. As owner you see all products, in the other roles only the products in whose implementations you have this role.)
* **Status** (status of the learning resource, for example "Access for coach", "Published" or "Finished")
* **Participants** (number of participants, counted according to your role in the course, see [WHICH courses and learning resources does the course list show?](#courses_which))
* **Visited** (number of participants who have already visited this course)
* **Not visited** (number of participants who have never visited this course)
* **Last visit** (time when participants last visited the course)
* **ø Progress** (average of the progress values of all participants who have already visited the course)
* **Success status** (graphically and in numbers: "Passed" | "Not passed" | "Undefined")
* **Passed**
* **Not passed**
* **Undefined**
* **ø Score** (average score of all participants who have already worked on this course)
* **Certificates** (number of certificates already issued in this course)
* **Assessment tool** (clickable icon that leads directly to the assessment tool of this course)
* **Info page** (clickable info icon, a circle with "i". A click opens the info page of the course in this row with the details entered in the course under `Course > Administration > Settings`.) [:octicons-tag-16:{ title="from Release 21.1 (OO-9758)" }](https://track.frentix.com/issue/OO-9758){:target="_blank"}

Hidden by default are the columns ID, Technical Type, Ext. ID, Time period desc., Implementation format, Visited, Passed, Not passed and Undefined. The columns "Time period" and "Time period desc." only exist if the [Module Time periods](../../manual_admin/administration/Modules_Time_Period.md) is switched on.

The list only shows the success status for courses that have a success status. If the top course element, in the course editor the entry with the course title, delivers no success status, the columns "Success status", "Passed" and "Not passed" stay empty. The column "Undefined" keeps counting [:octicons-tag-16:{ title="from Release 21.2 (OO-10092)" }](https://track.frentix.com/issue/OO-10092){:target="_blank"}.

At the right edge of each row, the three-dot menu opens the actions for this entry: "Assessment tool", "Info page" and "Open in new tab". The menu contains the entry "Assessment tool" only for courses and tests.

In the scope "Other resources", the list shows no participant, progress and certificate columns and no assessment tool, neither as a column nor in the three-dot menu. Available here are the columns ID, Bookmark, Type, Technical Type, Title, Ext. ID, Reference, Time period, Time period desc., Begin, End, Implementation format, Ref., Status and Info page.

!!! tip "Exact numbers for the success status"

    Hover the mouse over the graphic bar in the "Success status" column. A tooltip shows the exact numbers with their share in percent, for example "Passed: 12 (60%) | Not passed: 3 (15%) | Undefined: 5 (25%)" [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9229)" }](https://track.frentix.com/issue/OO-9229){:target="_blank"}.


[To the top of the page ^](#courses)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Overview >](Coaching/index.md)<br>
[Function concept courses and learning resources >](../learningresources/General_Functions_Concept.md)<br>
[Coaching - Who sees what? >](Coaching/Who_Sees_What.md)<br>
[Course Planner: Implementations >](Course_Planner_Implementations/index.md)<br>
[Authoring - Overview >](Authoring/index.md)<br>
[Module Course >](../../manual_admin/administration/Modules_Course.md)<br>
[Module Time periods >](../../manual_admin/administration/Modules_Time_Period.md)<br>
[Course Settings - Tab Metadata >](../learningresources/Course_Settings_Metadata.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)<br>
[Personal Configuration: Settings >](../personal_menu/Settings.md)<br>
[Finding courses >](Courses.md)

**Further reading**<br>
[Assessment tool - overview >](../learningresources/Assessment_tool_overview/index.md)<br>
[Coaching: People >](Coaching_People/index.md)<br>
[Coaching: Educational products >](../../manual_user/area_modules/Coaching_Educational_Products.md)<br>
[Coaching: Events / Absences >](../../manual_user/area_modules/Coaching_Events_Absences.md)<br>
[Coaching: Assessment orders >](../area_modules/Coaching_Assessment_Orders.md)<br>
[Coaching: Reports >](../../manual_user/area_modules/Coaching_Reports/index.md)<br>
[Coaching: Groups >](../../manual_user/area_modules/Coaching_Groups.md)<br>
[Coaching: Order management >](../../manual_user/area_modules/Coaching_Order_Management.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)

[To the top of the page ^](#courses)
