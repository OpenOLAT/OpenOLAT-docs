# Course Planner: People [:octicons-tag-16:{ title="from Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} {: #people}

If a participant withdraws or a coach drops out, you want to know in which implementations this person is entered and in which role. Under "People" you see this for all members of the products you manage in one list, without opening each implementation separately. Memberships that still have to be confirmed stand out there before their deadline "Confirmation until" expires. You open the list on the Course Planner entry page with the button "People" in the group "Products & implementations":<br>
`Course Planner > People`

![List People with the tabs above the table and, per person, user portrait or initials, number of implementations, roles and number of pending memberships](assets/course_planner_people_list_v1_de.png){ class="shadow lightbox" title="Course Planner > People · 2026.12.14" }

## Who sees which people {: #visibility}

The list does not show all people of the platform, but the members of the products you are responsible for:

* As a course planner, administrator or principal, you see the members of the products of the organisations in which you hold this role.
* As a product owner, you see the members of your own products.
* If you hold several of these roles, you see the members of all these products together.

A member is anyone who holds a role in an implementation or in an element below it. People who only have a pending membership in these products are also in the list. The organisation of the product is decisive, not that of the person: the members themselves can belong to other organisations.

The role product owner applies to the whole product and is not a membership in an implementation. Product owners are therefore only in the list if they additionally hold a role in an implementation or an element.

Course planners, administrators, principals and product owners see the button "People". If you are only an element owner, the button is missing on your entry page.

![The roles determine the products whose members and pending members the list shows; the detail view has three tabs, Credit points only under conditions](assets/course_planner_people_visibility_v1_en.svg){ class="shadow lightbox" title="Scope of the list People · 2026.12.14" }

[To the top of the page ^](#people)

---

## People list {: #people_list}

The list shows at a glance who takes part in your products, how often and in which role. By default, it is sorted by last name.

### Tabs above the table {: #people_list_tabs}

The tabs above the table narrow down the list with one click: "All", "Participants", "Pending", "Coaches", "Master coaches", "Course owners" and "Element owners". Each role tab shows the people who hold this role in your products. "Pending" shows the people with at least one pending membership.

### Filters {: #people_list_filters}

With the filters you combine several conditions:

* "Organisation": the organisations of the people, several can be selected at once. The filter appears if the Organisations module is switched on.
* "Roles": participant, coach, master coach, course owner, element owner and product owner.
* "Pending memberships": only people with at least one pending membership.

### Columns {: #people_list_columns}

The first column shows the user portrait of the person; without a user portrait, their initials are shown there. This way you recognise people at a glance, even if names are similar. Instead of a word, the column header shows a symbol with the tooltip "User portrait". Like every column, you hide it via the gear icon above the table. [:octicons-tag-16:{ title="from Release 21.2.1 (OO-10220)" }](https://track.frentix.com/issue/OO-10220){:target="_blank"}

These are followed by the "Username", "First name", "Last name" and "E-mail" of the person and these columns:

* "#Implementations": in how many of your implementations the person is a member.
* "Role": all roles of the person in your products, on the implementations and on the elements below them.
* "#Pending memberships": how many memberships of the person still have to be confirmed.

### Write a message {: #people_list_contact}

If you want to inform several people at once, for example all participants with a pending membership, select them in the table and click on "Contact". You write to a single person via "Contact" in the more menu (⋮) of their row. People who only have a pending membership have no more menu; you write to them via the selection and "Contact".

[To the top of the page ^](#people)

---

## Person detail view {: #person_detail}

The detail view bundles what you need to know about a person in your products: where they are a member, what they have booked and, under conditions, which credit points they have. You open it with a click on the username, the first name or the last name of the person in the list. At the top are their user portrait and their name with buttons such as "Visiting card", "E-mail" and "Chat". With the buttons "Previous" and "Next" at the top right, you switch to the person before or after in the list without returning to the list.<br>
`Course Planner > People > "Name of the person"`

If the person has memberships that still have to be confirmed, a notice appears below these details, for example "There are 2 pending memberships that need to be confirmed." The link "Go to confirmation" next to it opens the pending memberships of the person in the tab "Bookings". The detail view of a person in Coaching shows the same notice.

### Product implementations {: #tab_implementations}

Here you see all implementations in which the person is a member, directly on the implementation or on an element below it.

* Tabs: "All", "Relevant" and "Finished". By default, "Relevant" is selected; it shows implementations with the status "Preparation", "Provisional", "Confirmed" or "Active". "Finished" shows the finished implementations, "All" additionally the canceled ones.
* Filters: "Product", "Type", "Roles", "Status" and "Execution period".
* Sorting: By default, the list is sorted by "Relevance", that is by the execution period and the status.
* Columns: "Title" opens the implementation, "Structure" opens the structure of its elements. These are followed by "Reference", "Product", "Begin", "End", "Type", "Status", "Role", "All roles" and "Calendar", which opens the timetable of the implementation. "ID" and "External ID" are hidden. The last column opens the implementation in a new tab of the browser.

The two role columns answer different questions. "Role" names the roles of the person on the implementation itself. "All roles" additionally names the roles on the elements below it. If a person is a participant on the implementation and a coach in an element below it, "Role" shows participant and "All roles" shows participant and coach. Implementations of a single course have no elements below them; there the column "Structure" remains empty.

![Person detail view: if the person only holds roles on elements of an implementation, the column Role remains empty and All roles names these roles](assets/course_planner_people_detail_v1_de.png){ class="shadow lightbox" title="Course Planner > People > Detail view · 2026.12.14" }

### Bookings {: #tab_bookings}

Here you see the booking orders of the person, restricted to the products you manage. Columns and statuses are the same as in the detail view in Coaching, see [Coaching - People: Bookings](Coaching_People/Person_Detail_View.md#tab_bookings). If the offer type "Invoice" is switched on (see [Access control](../../manual_admin/administration/Core_functions/index.md#access_control)), the switch "Pending memberships" takes you to the memberships of the person that are waiting for a confirmation. Without this offer type, the switch is missing, and the link "Go to confirmation" only opens the booking orders.

The column "Confirmation by" in the pending memberships comes before "Confirmation until" and shows who has to confirm the membership: "Administrative roles" or "Participant". With the symbols "Accept" and "Decline" in the row, you confirm or decline a membership, as described under [Coaching - Pending memberships: A single person](Coaching_Pending_Memberships.md#pending_memberships_person).

### Credit points {: #tab_credit_points}

Here you see how many credit points the person has and which transactions they come from. Tiles and table are the same as in Coaching, see [Coaching - People: Credit points](Coaching_People/Person_Detail_View.md#tab_credit_points). Unlike in Coaching, administrators can credit, remove or cancel credit points here. All other roles only read the credit points.

You see the tab if all three conditions are met:

* The [credit points module](../../manual_admin/administration/e-Assessment_Credit_Points.md) is switched on.
* System administrators have set the right "View credit points" in the [Module Course Planner, tab "Course planner"](../../manual_admin/administration/Modules_Course_Planner.md#tab_course_planner_role). By default, it is not set. It is a separate right of the Course Planner, independent of the right of the same name for coaches in Coaching, which is set on the organisation or on a role.
* You hold the organisation role course planner.

If a condition is missing, the tab is missing without a notice. Product owners without the role course planner therefore never see it.

[To the top of the page ^](#people)

---

## People in the Course Planner and in Coaching {: #people_vs_coaching}

Under `Coaching > People` you see the people you coach, with the rights you have been given for this. Under `Course Planner > People` you see the members of the products you manage. Administrators see all bookings of a person, independent of products, in the user management. More about this under [Coaching - People](Coaching_People/index.md).

[To the top of the page ^](#people)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - People: Person detail view >](Coaching_People/Person_Detail_View.md)<br>
[e-Assessment Administration: Credit points >](../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Coaching - People >](Coaching_People/index.md)

**Further reading**<br>
[Course Planner: Overview >](Course_Planner/index.md)<br>
[Course Planner: Implementations >](Course_Planner_Implementations/index.md)<br>
[Coaching - Pending memberships >](Coaching_Pending_Memberships.md)

[To the top of the page ^](#people)
