# Offer concepts {: #offer_concepts}

With an offer, users get access to a course, an implementation or a group. With most offer types, they book the offer and thus become members. This page explains what an offer is, what the card of an offer shows in the catalog and where offers appear. The subpages describe the individual topics:

| Topic | Purpose |
|---|---|
| [Create offers](Offer_Create.md) | Where you create offers, which offer types exist for courses, implementations and groups and which further conditions you set in the offer. |
| [What can be offered?](Offer_Objects.md) | What you consider for courses, implementations, groups and other learning resources, for example prerequisites and confirmation of the membership, and where users find the offer. |
| [Payment and credit points](Offer_Payment.md) | How you offer an offer for a fee with PayPal or, for implementations in the Course Planner, via invoice. In addition, that the detail "Credit points" on the card in the catalog is not a price but shows how many credit points a course awards on successful completion. |
| [Cancellation](Offer_Cancellation.md) | Only for implementations: whether and until when participants cancel a booking themselves and how course planners, administrators and product owners cancel a booking. |


## What is an offer? {: #offers}

Once courses and other learning content have been created in OpenOlat, you determine which users access them and when. You grant access (release) in two ways:

* **Private:** If you enter registered OpenOlat users under `Course > Administration > Members management`, they become members of the course or learning resource and access it.

* **Bookable and open offers:** Owners add an offer to the course. Users find the offer in the catalog and become members by booking it.<br>
For the same course, you also create several offers for different target groups.<br>
For example, you offer a course free of charge to internal users and, with a second offer, for a fee to external users.<br>
Whether an offer appears in the catalog for everyone or only for specific organisational units is set in the offer, see [Where can offers be displayed?](#show_offers). With the offer type "Without booking", not even a membership is required, see [Offer types](Offer_Create.md#offer_types).

Groups have offers too. Users do not find a bookable group in the catalog but under `Groups > Published groups`, see [Offer groups](Offer_Objects.md#what_is_offered_groups).

**Example of courses offered in the catalog:**
![Below the search field, the catalog shows its sections and a launcher with course cards, each card with format, reference, type and title](../assets/offer_concepts_example_v1_en.png){ class="shadow lightbox" title="Start page of the catalog · 2026.11.09" }

[More about offers >](../../area_modules/catalog2.0/index.md)

[To the top of the page ^](#offer_concepts)

---


## What can be shown in offers? {: #offers_card}

In the catalog, an offer appears as a card or as a row of the list view. In addition, there are rules that are not visible in the catalog: when and where the offer appears.

Which details a card shows is defined uniformly for all cards by system administrators in the system administration:<br>
`Administration > Modules > Catalog > Segment "Layout" > Section "Launchers"`

The title always appears, the other details are available for selection:

* Implementation format
* Certificate
* Credit points
* Reference
* Type
* Title
* Teaser
* Author
* Expenditure of work
* Main language
* Execution period
* Location
* Subjects / Catalog

[To the top of the page ^](#offer_concepts)

---


## Where can offers be displayed? {: #show_offers}

OpenOlat has an internal and an external catalog. You determine whether an offer appears in one or in both catalogs.

The catalog shows offers of courses and of implementations. An implementation is the concrete run of an educational offer with a period, a place and members, for example a course that takes place in spring and once more in autumn. You plan implementations in the [Course Planner](../../area_modules/Course_Planner/index.md), the module with which an organisation plans its educational offering.

The catalog is divided into sections, the launchers. Which launchers exist and by which rules they show offers is defined by system administrators, see [segment "Launch page" (Administration manual)](../../../manual_admin/administration/Modules_Catalog_2.0.md#tab_start_page). The catalog then compiles the offers dynamically and assigns them to the launchers. You do not choose a launcher in the offer itself. As the owner of a course, you influence the assignment through the subjects in the metadata of the course: taxonomy launchers show folders that correspond to specific taxonomy levels, and in them the courses and learning resources assigned to that level.

An offer also appears in several launchers of the catalog, for example in a launcher "Popular courses" and in a launcher that compiles courses thematically based on a specific taxonomy.

Offers also appear in launchers that only members of certain organisational units see. This requires that system administrators have switched on the module "Organisations" in the system administration under `Administration > Modules > Organisations`.

You set the release directly in the offer:<br>
Course: `Course > Administration > Settings > Tab "Share" > Section "Offer" > Link "Edit offer"`<br>
Implementation: `Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers > Link "Edit offer"`

![With "Published in" you choose the internal or external catalog, with "Released for" the organisational units whose members see the offer, here two units](../assets/offer_concepts_share_org_v2_en.png){ class="shadow lightbox" title="Catalog section in the dialog Freely available of an implementation · 2026.11.09" }

!!! info "Important"

    An offer can be booked in the catalog as soon as the course has the status "Published". For an implementation, the status "Provisional" or "Confirmed" is sufficient by default. You set other conditions in the offer, see [Further conditions for offers](Offer_Create.md#further_boundary_conditions).

!!! tip "Tip"

    Within a launcher, you also define the order of the offers.
    [Find out more >](../../area_modules/catalog2.0_sort_offers.md)

[To the top of the page ^](#offer_concepts)

---


## Further information {: #further_information}

**Further reading**<br>
[How do I present my courses in the OpenOlat catalog? >](../../../manual_how-to/catalog/catalog.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[User tools: Booking orders >](../../personal_menu/Bookings.md)<br>
[Reports: Booking orders >](../../area_modules/Reports_BookingOrders.md)

[To the top of the page ^](#offer_concepts)
