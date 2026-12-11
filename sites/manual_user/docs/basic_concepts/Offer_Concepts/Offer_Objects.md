# What can be offered? {: #what_is_offered}

How you create an offer and where users find it depends on what you offer. This page describes the way for courses, implementations, groups and other learning resources. What an offer is, is explained on the overview [Offer concepts](index.md).

Offers exist for

- Courses
- Implementations
- Groups
- other learning resources

Courses and implementations appear with their offer in the catalog. You offer another learning resource as a course, see [Offer other learning resources](#what_is_offered_other). Groups appear under `Groups > Published groups`.


## Offer courses {: #what_is_offered_courses}

You create offers for a course under:<br>
`Course > Administration > Settings > Tab "Share" > Section "Offer" > Button "Add offer"`<br>
First select the option "Bookable and open offers" under "Access for participants" and click "Save". The section "Offer" then appears, and OpenOlat immediately opens the dialog "Add offer" for the first offer. Which offer types a course offers is shown in [Offer types for courses](Offer_Create.md#offer_types_courses).

Detailed information about [offering courses in the catalog can be found here >](../../area_modules/catalog2.0_angebote.md)

[To the top of the page ^](#what_is_offered)

---


## Offer implementations {: #what_is_offered_implementations}

If you offer the same course several times on different dates, use implementations in the Course Planner.

You also advertise an implementation in the catalog if it is still unclear whether it will take place, for example because this depends on the number of bookings. A course for it does not have to exist yet when you create the offer. You therefore always create the offer for an implementation in the implementation in the Course Planner, not in a course that is intended for this implementation. Courses can be designated specifically for implementations with the usage "Use in Course Planner" and then do not have their own member management, see [Offer types for courses](Offer_Create.md#offer_types_courses).

Users book an implementation by logging in from the catalog (if they are already OpenOlat users) or by registering as new users (if they have found a suitable implementation in the external catalog, which they can view without registering).

With an offer "Invoice", interested parties enter their billing address and further details when booking. OpenOlat creates a booking number in the process. The offer type "Invoice" exists only for implementations in the Course Planner, see [Invoice](Offer_Payment.md#offer_payed_invoice).

OpenOlat records every booking through an offer as a booking order. The booking order is only created when the person completes the booking. If you select the option "With confirmation" under "Membership" in the offer of the implementation, whatever the offer type, the membership of the booking person is then pending until someone accepts or declines it. This is possible in two places:

* **In the Course Planner:** Whoever manages the members of the implementation selects "Pending" above the member list and decides with "Accept" or "Decline", for all persons at once with "Accept all":<br>
`Course Planner > Implementations > "your implementation" > Tab Members`<br>
See [Tab Members](../../area_modules/Course_Planner_Implementations/Members.md#tab_members).
* **In Coaching:** If the payment module Invoice is switched on, line managers and education managers with the rights "View bookings" and "Pending course booking orders" also decide in the detail view of the booking person in the tab "Bookings", see [Confirm pending memberships](../../area_modules/Coaching_Pending_Memberships.md#linemanager_educationmanager_confirm_membership).

With the option "Standard", the membership is active right after the booking.

Whether participants may cancel a booked implementation themselves is defined in the offer, see [Cancellation](Offer_Cancellation.md#offer_cancellation).

If an implementation needs further details at booking, for example dietary requirements or prior knowledge, an offer of the implementation can require forms. The booking person fills them in as steps when booking, and the answers are then available with the booking order. This is only possible for offers of implementations in the Course Planner, not for course offers and not for the offer type PayPal Checkout. [Booking order forms >](../../area_modules/Course_Planner_Implementations/Catalog.md#booking_order_forms) [:octicons-tag-16:{ title="from Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"}

With forms, the booking becomes a wizard with several steps, and the booking order is only created in the last step. [Booking with forms as a wizard >](../../area_modules/catalog2.0_angebote.md#offer_booking_wizard) [:octicons-tag-16:{ title="from Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"}

You create offers for implementations in the Course Planner under:<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers`<br>
Which offer types an implementation offers is shown in [Offer types for implementations](Offer_Create.md#offer_types_implementations).

[More about offering implementations in the catalog >](../../area_modules/Course_Planner_Implementations/Catalog.md#tab_catalog)

[To the top of the page ^](#what_is_offered)

---


## Offer groups {: #what_is_offered_groups}

If people are to sign up for a group themselves, for example for a study group or a course-independent training, you offer the group. You create the offer under `Group > Administration > Tab "Share"`, which offer types are available is shown in [Offer types for groups](Offer_Create.md#offer_types_groups).

As soon as an offer exists, the group appears under `Groups > Published groups`. There users book it with "Join", see [Become a group member](../../groups/Group_Membership.md). Groups do not appear in the catalog.

[More about offers of a group >](../../groups/Group_Administration/index.md#booking)

[To the top of the page ^](#what_is_offered)

---


## Offer other learning resources {: #what_is_offered_other}

If you want to offer individual videos or documents in the catalog, set up one course with only one course element for each (e.g., course element Video or course element Document). Make sure that the course automatically switches to the first course element when it is opened.

You then create the offer as for any other independent course.

Adapt the metadata and description of this course to the learning resource it contains, so that, for example, "Video xy" appears as an offer in the catalog.


[To the top of the page ^](#what_is_offered)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Offer concepts >](index.md)<br>
[Create offers >](Offer_Create.md)<br>
[Catalog 2.0 - Offers >](../../area_modules/catalog2.0_angebote.md)<br>
[Payment and credit points >](Offer_Payment.md)<br>
[Implementations: Members >](../../area_modules/Course_Planner_Implementations/Members.md)<br>
[Coaching - People >](../../area_modules/Coaching_People/index.md)<br>
[Coaching - Pending memberships >](../../area_modules/Coaching_Pending_Memberships.md)<br>
[Cancellation >](Offer_Cancellation.md)<br>
[Become a group member >](../../groups/Group_Membership.md)<br>
[Group Administration >](../../groups/Group_Administration/index.md)

**Further reading**<br>
[User tools: Booking orders >](../../personal_menu/Bookings.md)<br>
[Course Planner: Overview >](../../area_modules/Course_Planner/index.md)<br>
[How do I present my courses in the OpenOlat catalog? >](../../../manual_how-to/catalog/catalog.md)

[To the top of the page ^](#what_is_offered)
