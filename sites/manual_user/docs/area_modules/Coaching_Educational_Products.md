# Coaching - Educational products {: #educational_products}


An educational product groups several courses and/or course implementations into one overarching offering.

As a master coach, coach or course owner of an implementation, you may also be responsible for educational products that consist of several courses and/or several implementations. You can find an overview of all educational products in which you have one of these roles in the Coaching Tool via the button "Educational products" in the group "People and courses" of the entry page.

![The button Educational products in the group People and courses on the Coaching entry page leads to the implementations you coach](assets/coaching_educational_products1_v2_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }


## Where does an educational product come from? {: #origin}

Educational products are created in the [Course Planner](../area_modules/Course_Planner/index.md), not in the Coaching Tool. Course planners first create the [product](../area_modules/Course_Planner_Products.md#create_product) in:<br>
`Course Planner > Products`

They then plan one or more [implementations](../area_modules/Course_Planner_Implementations.md) for this product.

The Course Planner calls this object "product", the Coaching Tool calls it "educational product". Both refer to the offering to which the courses and the implementations belong.

In the Coaching Tool you work with the result of this planning. You see the implementations in which you are a master coach, coach or course owner. You change the structure of a product in the Course Planner.

[To the top of the page ^](#educational_products)

---

## When does the "Educational products" button appear? [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"} {: #availability}

The button appears when both conditions are met:

* System administrators have activated the [Course Planner module](../../manual_admin/administration/Modules_Course_Planner.md).
* You are a master coach, coach or course owner in at least one implementation.

A role only in the course is not enough. An implementation of type [Single course](../area_modules/Course_Planner_Implementations.md#definition) does not count either; you find its course under the "Courses" button.

The table in the section [Who sees which button?](../area_modules/Coaching/index.md#visibility) shows which role opens which button of the entry page. The section [When is the Coaching Tool available?](../area_modules/Coaching/index.md#availability) shows which conditions govern access to the Coaching Tool as a whole.

[To the top of the page ^](#educational_products)

---

## What does the list show? [:octicons-tag-16:{ title="from Release 20.1.7 (OO-8860)" }](https://track.frentix.com/issue/OO-8860){:target="_blank"} {: #list}

The list shows your implementations. The "Product" column names the educational product each implementation belongs to. In the first step, select an implementation.

![Five filter tabs above the list, one implementation per row with reference, product, begin and end, in the Educational products of the Coaching Tool.](assets/coaching_educational_products2_v1_en.png){ class="shadow lightbox" title="List of educational products in Coaching" }

As a coach or a course owner, you meet the same list in a second place: under `Coaching > People > "Person" > Educational products` you see the implementations of a single person. This list works with the same filter logic. The tab "Favourites" is missing there, because you can only mark an implementation in your own list.

The same list also appears for other roles, under `Courses > Educational products` for participants and under `User management > "Person" > Educational products` for user managers, roles managers, administrators and principals. The list works in the same way there, the filters and the columns are set differently per area.


### Filtering the list [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"} {: #filter}

You find the filter tabs above the list under:<br>
`Coaching > Educational products`

Each tab shows the implementations in a certain status:

* **Favourites**<br>Only the implementations that you marked with the flag yourself, regardless of the status. As soon as at least one mark exists, this tab is preselected when you open the list.
* **All**<br>All implementations without restriction, including the finished and the cancelled ones. Useful when you look for an implementation and do not know its status.
* **Relevant**<br>The implementations with the status "Provisional", "Confirmed" or "Active". That is everything that runs or is firmly planned, and therefore the view for everyday work. If you did not mark any favourites, this tab is preselected.
* **Preparation**<br>Implementations that are not yet released. Only coaches and course owners see this tab. Participants do not see implementations in preparation.
* **Finished**<br>The implementations with the status "Finished" and those with the status "Cancelled", together in one tab. A cancelled implementation therefore does not disappear, it moves here.

![Assignment of the five filter tabs to the five statuses of an implementation, the tab Finished also covers cancelled implementations.](assets/coaching_educational_products_filter_status_v1_en.svg){ class="shadow lightbox" title="Filter tabs and statuses of an implementation · 2026.10.06" }

With the "Filter" menu you additionally narrow the list by product, status and execution period. The search field above the list searches the title and the reference of the implementation as well as the title and the reference of the product. How you combine filters and save your own filters is shown in [Working with tables](../basic_concepts/Table_Concept.md).

### The columns of the list [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"} {: #columns}

Which columns the list shows, you determine with the gear icon to the right above the list. Your selection is stored for your account.

![Nine columns to choose from, the last one Calendar, all ticked except ID and Status.](assets/coaching_educational_products_columns_v2_en.png){ class="shadow lightbox" title="Dialog Displayed columns of the educational products · 2026.11.16" }

* **Favourite**<br>The flag with which you mark an implementation. You reach marked implementations through the tab "Favourites".
* **ID**<br>The number under which OpenOlat keeps the implementation. Useful for enquiries to the support. This column is hidden at the start.
* **Title**<br>The name of the implementation. A click on it opens its structure.
* **Reference**<br>The reference from your own system of identifiers, for example a course number. Course planners assign it when they create the implementation.
* **Product**<br>The educational product to which the implementation belongs, with its reference.
* **Begin** and **End**<br>The planned period of the implementation.
* **Status**<br>The status of the implementation, that is "Preparation", "Provisional", "Confirmed", "Active", "Cancelled" or "Finished". This column is hidden at the start.
* **Calendar**<br>The link "Timetable" leads to the events of the implementation.

In the other areas the choice of columns differs. The user management additionally shows the columns "Roles" and "All roles" and offers the filter "Roles" [:octicons-tag-16:{ title="from Release 21.1.3 (OO-10009)" }](https://track.frentix.com/issue/OO-10009){:target="_blank"}, described under [Manage user settings](../../manual_admin/usermanagement/Configure_User.md) in the administration manual. The educational products under "Courses" and the person view in the Coaching Tool show the additional column "Progress".

[To the top of the page ^](#educational_products)

---

## The structure of an implementation {: #structure}

Clicking on a name opens the tree structure of that implementation.

![Tree structure of the contained courses with the columns Info page and Open, above it the button Learn more, in an opened implementation.](assets/coaching_educational_products3_v1_en.png){ class="shadow lightbox" title="Structure of an implementation in Coaching" }

You can now **open** an item in the product **directly** by clicking on it and navigate further from there. The "Open" link launches the course, the "Info page" link shows the [info page of the course](../learningresources/Info_page.md).

The **"Learn more" button** takes you to the info page of the implementation. It shows the description, the contained courses and the dates.

### Filtering the structure [:octicons-tag-16:{ title="from Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"} {: #structure_filter}

Open an implementation with a click on its title:<br>
`Coaching > Educational products > "Title of the implementation"`

The structure shows how the implementation is organised, for example into semesters and modules. If a course hangs on a row, the column "Title of learning resource" names it. Here too, filter tabs stand above the list: "All", "Active", "In preparation" and "Finished".

Two of the tabs have almost the same name, but they answer different questions:

* **"Preparation" in the list of implementations**<br>What is coming up for me? You see the implementations that do not run yet, and you can prepare them before participants join.
* **"In preparation" in the structure**<br>Is this implementation ready to start? You see which parts are not yet released. What appears here, participants do not see yet.

![Two filter bars one below the other, each with its menu path: above the tabs of the implementation list with Preparation, below the tabs of the structure with In preparation.](assets/coaching_educational_products_filter_levels_v1_en.png){ class="shadow lightbox" title="Filter tabs of the list and of the structure" }

The picture shows only the two filter bars. You find the complete views further up: the list of implementations in the section [What does the list show?](#list), the opened implementation in the section [The structure of an implementation](#structure).

Where a part lands in the tab "In preparation" depends on what stands in the row: for a row with a course, the status counts that the course owners set in the course. For a row without a course, the status of the structure element from the Course Planner counts. A module can therefore stand in the tab "Active" while the course in it still appears in the tab "In preparation".

[To the top of the page ^](#educational_products)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Course Planner: Products >](../../manual_user/area_modules/Course_Planner_Products.md)<br>
[Course Planner: Implementations >](../../manual_user/area_modules/Course_Planner_Implementations.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Coaching: Overview >](../../manual_user/area_modules/Coaching/index.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)<br>
[Manage user settings >](../../manual_admin/usermanagement/Configure_User.md)<br>
[Info page >](../learningresources/Info_page.md)

**Further reading**<br>
[Coaching: People >](../../manual_user/area_modules/Coaching_People.md)<br>
[Coaching: Courses >](../../manual_user/area_modules/Coaching_Courses.md)<br>
[Coaching: Events / Absences >](../../manual_user/area_modules/Coaching_Events_Absences.md)<br>
[Coaching: Assessment orders >](../../manual_user/area_modules/Coaching_Assessment_Orders.md)<br>
[Coaching: Reports >](../../manual_user/area_modules/Coaching_Reports/index.md)<br>
[Coaching: Groups >](../../manual_user/area_modules/Coaching_Groups.md)<br>
[Coaching: Order management >](../../manual_user/area_modules/Coaching_Order_Management.md)<br>
[Roles >](../basic_concepts/Roles/index.md)

[To the top of the page ^](#educational_products)
