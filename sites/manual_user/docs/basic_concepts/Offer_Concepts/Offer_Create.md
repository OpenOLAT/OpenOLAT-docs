# Create offers {: #offer_create}

For users to get access to a course, an implementation or a group, you create an offer for it. This page shows where you create offers, which offer types are available and which further conditions you set in the offer. What an offer is, is explained on the overview [Offer concepts](index.md).


## Where can offers be created? {: #create_offers}

You create offers in three places:

* in a course
* in an implementation in the Course Planner
* in a group under `Group > Administration > Tab "Share"`, see [Group administration: Tab Share](../../groups/Group_Administration/index.md#booking)

The two subsections show the ways for courses and implementations. For groups, the group administration describes the tab "Share" in full.

### Create offers in courses [:octicons-tag-16:{ title="from Release 17.0.0 (OO-6141)" }](https://track.frentix.com/issue/OO-6141){:target="_blank"} {: #create_offers_course}

To offer a course in the catalog, select the option "Bookable and open offers" under "Access for participants" in the "Share" tab and save. Then you create the offers:<br>
`Course > Administration > Settings > Tab "Share" > Section "Offer" > Button "Add offer"`

The "Offer" section first shows the overview of the catalogs in which the course is bookable, and below it the button "Add offer" and the offers. If the course has no offer yet, the offer types are also available as separate buttons. More on this under [Section Offer](../../learningresources/Course_Settings_Share/index.md#section_offer).

![In the section Offer you create the first offer with the button "Add offer" or directly with the offer types Without booking, Freely available, Access code and PayPal Checkout](../assets/offer_concepts_create_offer_course_v1_en.png){ class="shadow lightbox" title="Share tab of the course settings · 2026.11.09" }

!!! tip "Tip"

    You see who booked your course through which offer under:<br>
    `Course > Administration > Offer types`<br>
    Despite its name, the menu item shows the booking orders of the course. It only appears once the course has an offer with booking, see [Offer types: When does the menu item appear?](../../learningresources/Offer_Types.md#menu_visibility).<br>
    [Details on the offer configuration >](../../learningresources/Access_configuration.md#offer)


### Create offers in the Course Planner [:octicons-tag-16:{ title="from Release 20.0 (OO-8301)" }](https://track.frentix.com/issue/OO-8301){:target="_blank"} {: #create_offers_implementation}

To offer an implementation in the catalog, open the implementation in the Course Planner and select:<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers`

![In the Catalog tab of an implementation, the button Offers opens the offers, below it you create a new offer with "Add offer"](../assets/offer_concepts_create_offer_implementation_v1_en.png){ class="shadow lightbox" title="Catalog tab of an implementation in the Course Planner · 2026.11.09" }

[To the top of the page ^](#offer_create)

---


## Offer types {: #offer_types}

The offer type determines how persons get access to a course, an implementation or a group: without booking, as a guest, with a free booking, with an access code or for a fee. Which offer types are available depends on whether you offer a course, an implementation or a group:

|                       | Member status  |                                 | available in |
| --------------------- | --------------- |-------------------------------- | --- |
| <b>Without booking</b>    | without  |With this offer, the resource is accessible to users without a membership. | Standalone course |
| <b>Guest</b>    | without  | With this offer, the resource is accessible to guests without registration. | Standalone conventional course, not a learning path course |
| <b>Freely available</b>  | Membership | This offer allows the resource to be booked. Users receive a corresponding membership that gives them access to the resource. | Standalone course, implementation and group |
| <b>Access code</b> | Membership | With this offer, the resource can be booked with an access code. Users receive a corresponding membership that allows them to access the resource. | Standalone course, implementation and group |
| <b>PayPal Checkout</b> | Membership | With this offer, the resource can be booked for a fee using PayPal. Users receive a corresponding membership that gives them access to the resource. Who creates this offer is described under [PayPal](Offer_Payment.md#offer_payed_paypal). | Standalone course, implementation and group without waiting list |
| <b>Invoice</b> | Membership | With this offer, the resource can be booked for a fee via invoice. Users receive a corresponding membership that gives them access to the resource. | Implementation |

When creating an offer, you choose the offer type in the menu next to "Add offer" or in the dialog that a click on "Add offer" opens. The dialog groups the offer types by membership. If the course or the implementation does not have an offer yet, the same offer types are also available as buttons under "No offer created yet". In the tab "Share" of a group, you create offers in the same way.

[Offer types of a course in detail >](../../learningresources/Access_configuration.md#offer)

### Offer types for courses {: #offer_types_courses}

A course with the usage "Standalone", in the table above "Standalone course", offers "Without booking", "Freely available", "Access code" and "PayPal Checkout". The usage determines who manages the members of the course: a course with "Standalone" has its own member management and can be released privately or offered in the catalog. With "Use in Course Planner", the Course Planner manages the members. A course with "Template" serves as a template for course content and has no member management of its own. You choose the usage when creating the course in the field "Usage". Later you see and change it under:<br>
`Course > Administration > Settings > Tab "Share" > Section "Usage" > Button "Change"`<br>
If "Access for participants" in the same tab is set to "Bookable and open offers", the dialog "Change usage" blocks the switch to "Use in Course Planner" and to "Template". As the condition, the dialog states that "Access for participants" must be set to "Private", see [Section Usage](../../learningresources/Course_Settings_Share/index.md#section_usage).

The prerequisite for offers in the course is that "Access for participants" in the tab "Share" is set to "Bookable and open offers". The way to the button "Add offer" is shown in [Create offers in courses](#create_offers_course). Whether "PayPal Checkout" is available depends on the configured and switched-on payment module and on your role, see [PayPal](Offer_Payment.md#offer_payed_paypal).

![Menu next to Add offer with Without booking, Freely available, Access code and PayPal Checkout, the same offer types as buttons under No offer created yet](../../learningresources/assets/offer_types_course1_v2_en.png){ class="shadow lightbox" title="Offer section in the Share tab of a course · 2026.11.18" }

![Without booking under Without membership, Freely available and Access code under With membership, PayPal Checkout under With membership - Chargeable](../../learningresources/assets/offer_types_course2_v2_en.png){ class="shadow lightbox" title="Add offer dialog of a course · 2026.11.18" }

In a conventional course, that is not a [learning path course](../../learningresources/Learning_path_course/index.md), the offer type "Guest" is also available. With it, you open the course to guests without registration, see [Roles and Rights: Guest access](../guest_access.md).

### Offer types for implementations [:octicons-tag-16:{ title="from Release 20.0 (OO-8236)" }](https://track.frentix.com/issue/OO-8236){:target="_blank"} {: #offer_types_implementations}

An implementation in the Course Planner offers "Freely available", "Access code", "Invoice" and "PayPal Checkout". The way to the offers of the implementation is shown in [Create offers in the Course Planner](#create_offers_implementation). Whether "Invoice" and "PayPal Checkout" are available there depends on the configured and switched-on payment modules, for "PayPal Checkout" also on your role, see [PayPal](Offer_Payment.md#offer_payed_paypal) and [Invoice](Offer_Payment.md#offer_payed_invoice).

![Menu next to Add offer with Freely available, Access code, Invoice and PayPal Checkout, the same offer types as buttons under No offer created yet](../../learningresources/assets/offer_types_course_planner1_v2_en.png){ class="shadow lightbox" title="Offer section in the Catalog tab of an implementation · 2026.11.18" }

![Freely available and Access code under With membership, Invoice and PayPal Checkout under With membership - Chargeable](../../learningresources/assets/offer_types_course_planner2_v2_en.png){ class="shadow lightbox" title="Add offer dialog of an implementation · 2026.11.18" }

### Offer types for groups {: #offer_types_groups}

A group offers "Freely available", "Access code" and, for a booking with a fee, "PayPal Checkout". Coaches of the group create the offers under `Group > Administration > Tab "Share"`. "PayPal Checkout" is only available as long as the waiting list is switched off in the tab "Description" of the group. Conversely, the waiting list cannot be switched on as long as the group has an offer "PayPal Checkout". In addition, the same prerequisites apply as for courses: the configured and switched-on payment module and one of the roles author, learning resource manager or administrator, see [PayPal](Offer_Payment.md#offer_payed_paypal).

A group shows the tab "Share" if access control is switched on. System administrators set this in the system administration with the option "Enable resource access control":<br>
`Administration > Core configuration > Access control`<br>
Persons with the role Invitee, who therefore only use OpenOlat through an invitation, do not see the tab. It is also missing for a group that is connected to a course with the usage "Use in Course Planner" (the course is listed in the tab "Courses" of the group), because there the Course Planner assigns the memberships.

[Offer types of a group in detail >](../../groups/Group_Administration/index.md#booking)

[To the top of the page ^](#offer_create)

---


## Further conditions for offers {: #further_boundary_conditions}

You set further conditions for offers. You enter most configuration options directly when creating a new offer.

![Further conditions of an offer: "Available if" with implementation status or custom condition, the membership "Standard" or "With confirmation", the booking receipt by e-mail and auto-booking](../assets/offer_concepts_example1_v2_en.png){ class="shadow lightbox" title="Catalog and Membership sections in the dialog Freely available of an implementation · 2026.11.09" }

* **Available if: Implementation status "Provisional" and "Confirmed":**<br>
An implementation does not have to be fully planned for you to publish an offer. For courses, the default condition is Course status "Published".

* **Available if: Custom condition:**<br>
The offer is only available in the selected statuses and additionally limited to a period, with fixed dates or relative to the execution period. [Details on availability >](../../learningresources/Access_configuration.md) [:octicons-tag-16:{ title="from Release 21.0 (OO-9304)" }](https://track.frentix.com/issue/OO-9304){:target="_blank"}

* **Membership Standard:**<br>
The membership is active immediately after booking the offer.

* **Membership with confirmation:**<br>
The membership is initially pending until someone accepts it. Who does this is described under [Offer implementations](Offer_Objects.md#what_is_offered_implementations). The option "With confirmation" exists only for offers of implementations, not for offers of courses and groups.

* **Booking receipt:**<br>
With the option "Send e-mail to participant", the booking person receives the booking receipt by e-mail after booking.

* **Auto-booking:**<br>
OpenOlat creates the membership automatically when the person opens the course. With auto-booking, OpenOlat does not show the offer description, and users only see the action "Open". Therefore, do not use this option together with other offers.

* Even with immediately active membership (implementations, offer with invoice), bookers usually first accept the privacy policy and further terms of use. In the terms of use, you define additional conditions if required.

* You also offer an implementation if it is still unclear whether it will take place. A course does not even have to exist when you create the offer. An independent course, on the other hand, is offered in the course, and the offer only appears in the catalog once the course has been published.

* With an offer "Access code", users book the resource with an access code. They receive a corresponding membership that allows them to access the resource.

[To the top of the page ^](#offer_create)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Offer concepts >](index.md)<br>
[Group Administration >](../../groups/Group_Administration/index.md)<br>
[Course settings - Tab Share >](../../learningresources/Course_Settings_Share/index.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[Access configuration >](../../learningresources/Access_configuration.md)<br>
[Payment and credit points >](Offer_Payment.md)<br>
[Learning path course - Overview >](../../learningresources/Learning_path_course/index.md)<br>
[Roles and Rights: Guest access >](../guest_access.md)<br>
[What can be offered? >](Offer_Objects.md)

**Further reading**<br>
[Cancellation >](Offer_Cancellation.md)<br>
[Catalog 2.0 - Offers >](../../area_modules/catalog2.0_angebote.md)<br>
[Course Planner: Implementations >](../../area_modules/Course_Planner_Implementations/index.md)

[To the top of the page ^](#offer_create)
