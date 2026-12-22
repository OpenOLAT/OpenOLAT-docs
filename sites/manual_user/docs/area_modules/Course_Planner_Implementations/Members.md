# Implementations: Members [:octicons-tag-16:{ title="from Release 20.3 (OO-8514)" }](https://track.frentix.com/issue/OO-8514){:target="_blank"} {: #tab_members}

Different participants take part in each implementation of a product. Participants therefore become members of a specific implementation, not of individual courses and not of the product. You determine whether they become members of the entire implementation or only of an element below it, see [Tab Structure](Structure.md#tab_structure).

You find the tab under:<br>
`Course Planner > Implementations > "your implementation" > Tab "Members"`

Above the member list you choose which people the list shows. "Active" shows the current members, "Pending" the people with a pending membership and "Members' history" every change to a membership with its date. "Non-members" shows people whose membership in this implementation has ended, for example because they were removed or their membership was declined or canceled. People with a pending membership are not listed there but under "Pending".

If a person cannot take part after all, you cancel their booking with "Cancel booking" under the 3 dots at the end of their row. The action appears if the person has a booking order, that is only in the implementation itself, and it works regardless of whether the offer allows participants to cancel, see [Offer concepts: Cancel the booking of another person](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation_management).

In the member list, a note icon in the "Participant comment" column shows whether the participant has attached a comment to the booking; the column header also shows only the icon. A click on it opens the comment. The booking orders table in the Catalog tab lists the same information in the "Participant comment" column [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9484)" }](https://track.frentix.com/issue/OO-9484){:target="_blank"}.

![A note icon in the member list shows which participant has left a comment on the booking](../assets/course_planner_implementations_tab_members_v2_en.png){ class="shadow lightbox" title="Members tab · 2026.09.30" }

To check the booking of a person, open the details of their membership in the member list. For participants, the details show their booking orders, that is their bookings through an offer. If the membership is pending and the booking order is neither canceled nor written off, the "Cancel booking" button is also available there. Both only appear if you have opened the implementation itself. Offers only exist for the whole implementation, so it is always the implementation that is booked. A membership in an element below it, in contrast, you assign yourself, without a booking order. If you have opened an element, for example a module, switch to the implementation with [Go to…](index.md#navigation).

If the person booked an offer with [booking order forms](Catalog.md#booking_order_forms), the detail view shows the section "Booking order forms" below the booking orders. The table lists title, reference, step name, booking order, status and submission date for each form. "View form" opens the answers, "Edit form" lets you correct them as long as the form has the status "Open" or "Completed".

![The section Booking order forms below the booking orders, with two completed forms including step name, booking order and submission date](../assets/course_planner_implementations_member_details_forms_v1_en.png){ class="shadow lightbox" title="Detail view of a membership in the Members tab · 2026.09.28" }

The member list also shows you under which number the accounting keeps a person: in the "User cust. no." column. The column is available for selection if system administrators have switched on the [customer number](../../../manual_admin/administration/Modules_Organisations.md#customer_number) in the Organisations module. It is hidden by default; you show it via "Displayed columns". If a customer number is recorded for a person, the details of their membership also show the number, labelled "User customer number". Which number a column means is described in [Three customer numbers](#customer_numbers). [:octicons-tag-16:{ title="from Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}

!!! info "Member administration in the Course Planner"
    Because you manage the members in the Course Planner in the implementation, the course settings offer the usage "Use in Course Planner":<br>
    `Course > Administration > Settings > Tab Share > Section Usage`

A course with this usage has no member administration of its own. You manage its members exclusively in the implementation in the Course Planner.

## Three customer numbers [:octicons-tag-16:{ title="from Release 21.2 (OO-9877)" }](https://track.frentix.com/issue/OO-9877){:target="_blank"} {: #customer_numbers}

A booking order can carry up to three customer numbers: that of the person, that of the billing address and that of the organisation to which the billing address belongs. So that your accounting uses the right number on the invoice, the beginning of each label says which number is in the column: "User", "Billing" or "Org."; "cust. no." is short for customer number.

| Customer number | in tables | in the billing address | in the export |
|---|---|---|---|
| of the person | "User cust. no." | | "User customer number" |
| of the billing address | "Billing cust. no." | first line "Cust. no.:" | "Billing address cust. no." |
| of the organisation to which the billing address belongs | "Org. cust. no." (only in the "Overview" step when [adding](#add_members)) | | "Org. cust. no. (Billing address)" |

All customer number columns are available for selection if system administrators have switched on the [customer number](../../../manual_admin/administration/Modules_Organisations.md#customer_number) in the Organisations module. They are hidden by default; you show them via "Displayed columns". The number of the billing address and that of the organisation only exist for bookings with the offer type Invoice, because only there does a booking order have a billing address. If "User cust. no." is not available for selection in a table, the property Customer number is missing in the context of this table, see [User Properties: Contexts](../../../manual_admin/administration/Customizing_User_Properties.md#user_properties_context_edit). You get the export with "Export booking orders" in the [Catalog tab](Catalog.md#tab_catalog_booking_orders) or as the [Booking orders report](../Reports_BookingOrders.md).

In the details of a membership, the table of booking orders has the columns "Billing address" and "Billing cust. no.". Both are hidden and available for selection if the offer type Invoice is available in the system administration.

## Add members {: #add_members}

To add participants to an implementation as members, use:<br>
`Course Planner > Implementations > "your implementation" > Tab Members > Button "Add participants"`

![The Add participants button at the top right of the member list, which starts the wizard for adding members](../assets/course_planner_implementations_add_member_v2_en.png){ class="shadow lightbox" title="Members tab of an implementation · 2026.10.02" }

The wizard leads through the steps "User search", "Booking order", "Membership", "Overview" and "Notification". The "Booking order" step only exists if the implementation has offers.

In the "Booking order" step, you choose the offer through which the participants are added. If the offer has the offer type Invoice, the step also sets the billing address:

- If all selected persons belong to the same organisations, the step shows the "Billing address" field. If there is exactly one billing address for these organisations, it is already filled in. With "Select billing address" you choose an address or change it. If a customer number is recorded for the address, it appears below the identifier of the address as the first line with "Cust. no.:".
- If the persons belong to different organisations, OpenOlat sets the billing address for each person automatically. You adjust it in the "Overview" step if needed.

![Booking order step with the selected offer Invoice, below it the Billing address field with the customer number as the first address line and the Select billing address button](../assets/course_planner_implementations_add_member_billing_address_v1_en.png){ class="shadow lightbox" title="Booking order step in the Add participants wizard · 2026.12.15" }

If the offer uses forms, a separate step follows for each form, labelled with its step name. These steps are located between the steps "Booking order" and "Membership" and appear as soon as you leave the "Booking order" step with "Next". You fill in the forms once, and OpenOlat saves the answers for each selected person with their own booking order. The option "Without booking order" only appears if the implementation is set to [Allowed without booking order](Catalog.md#tab_catalog_settings) in the Catalog tab. With this option, no booking order is created, and no steps for forms follow.

![Two steps for forms between the Booking order and Membership steps](../assets/course_planner_implementations_add_member_forms_v2_en.png){ class="shadow lightbox" title="Step of a form in the Add participants wizard · 2026.10.20" }

In the "Overview" step, you check before completing whether each person is booked via the right billing address. For an offer with the offer type Invoice, the table shows the columns "Organisations" and "Billing address". If the selected billing address belongs to an organisation, "Organisations" shows only this organisation. For a personal billing address or without a billing address, the column shows all organisations of the person, and "Org. cust. no." remains empty. If the customer number is switched on, you additionally show "User cust. no.", "Org. cust. no." and "Billing cust. no." via "Displayed columns", see [Three customer numbers](#customer_numbers).

## Invitation and membership requests [:octicons-tag-16:{ title="from Release 20.3 (OO-9156)" }](https://track.frentix.com/issue/OO-9156){:target="_blank"} {: #invitation_flow}

When participants are assigned to an implementation, they receive a system notification by email depending on the context:

- **Course**: notification with a link to the course area
- **Product**: notification with a link to the course area
- **Group**: notification with a link to the group area

The notification box "Accept membership requests" appears in the course area, in the group area, and directly on the info page of the course or the implementation. Participants can accept or decline the request there. Acceptance is possible equally at all three locations. With "Later", they close the notification box without deciding.

![The notification box Accept membership requests with the actions Details, Accept and Decline](../assets/course_planner_implementations_accept_membership_v1_en.png){ class="shadow lightbox" title="Course area of an invited person" }

!!! info "Important"

    Whether confirmation by the invited persons is required depends on the reservation requirement configuration. Details on this can be found in the section on confirming membership below.

For system administrators: [System-wide configuration of the invitation >](../../../manual_admin/administration/Modules_Groups.md#accept_membership)

## Confirmation of membership {: #confirm_membership}

If line managers or education managers are to decide on a participation, a booking via an offer is required. In the [offer](../catalog2.0_angebote.md) of the implementation, select the option "With confirmation" under "Membership". Anyone booked via this offer receives a pending membership. Line managers and education managers with the necessary rights accept or decline it in Coaching, see [Confirm pending memberships](../Coaching_Pending_Memberships.md#linemanager_educationmanager_confirm_membership). This option is not available for payment with PayPal: there the booking is completed immediately with the payment.

If you add participants yourself, the same applies when you select such an offer in the step "Booking order" of the wizard. The step "Membership" then offers no separate choice for confirmation.

If you select the option "Without booking order" in the step "Booking order", you choose between "Standard" and "With confirmation" in the step "Membership". With "Standard", the membership is active immediately. With "With confirmation", you determine under "Confirmation by" whether "Administrative roles" or the "Participant" confirms, and under "Confirmation until" the date by which the confirmation must take place. A pending membership created this way has no booking order. It therefore does not appear in Coaching, and line managers or education managers cannot confirm it there.

![The choice between Standard and With confirmation, plus confirmation by administrative roles and the Confirmation until field](../assets/course_planner_implementations_confirm_member_v1_en.png){ class="shadow lightbox" title="Membership step of the Add participants wizard" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[Implementations: Structure >](Structure.md)<br>
[Cancellation >](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md)<br>
[Course Planner: Implementations >](index.md)<br>
[Implementations: Catalog >](Catalog.md)<br>
[Module Organisations (Administration manual) >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Customizing: User Properties (Administration manual) >](../../../manual_admin/administration/Customizing_User_Properties.md)<br>
[Reports: Booking orders >](../Reports_BookingOrders.md)<br>
[Module Groups (Administration manual) >](../../../manual_admin/administration/Modules_Groups.md)<br>
[Catalog 2.0 - Offers >](../catalog2.0_angebote.md)<br>
[Coaching - Pending memberships >](../Coaching_Pending_Memberships.md)

[To the top of the page ^](#tab_members)
