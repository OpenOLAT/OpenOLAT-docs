# Cancellation {: #offer_cancellation}

If a person cannot take part in a booked educational product (called "implementation" in the Course Planner) after all, they cancel their booking themselves if the offer allows it. [:octicons-tag-16:{ title="from Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397){:target="_blank"} Cancelling a booking is only possible for an offer of an implementation. In courses and groups, participants leave instead, if the course or the group allows it:

| Offer in | What participants do | Who allows it | Where participants find it |
|---|---|---|---|
| Implementation in the Course Planner | Cancel booking | Course planners, product owners and element owners in the offer of the implementation, see the sections below | Info page of the implementation, depending on the implementation box "My educational product" or, for an implementation of type Single course, box "My course", see [Cancel booking](../../learningresources/General_Functions_Infopage/My_Educational_Product.md#cancel_booking) |
| Course | Leave course | Course owners with "Participants can leave" under `Course > Administration > Settings > Tab "Share"` | Info page of the course, box "My course", see [Leave course](../../learningresources/General_Functions_Infopage/My_Course.md#leave_course) |
| Group | Leave group | Group coaches with "Participants can leave the group" under `Group > Administration > Tab "Members"` | Column "Leave" in the list under `Groups`, see [Leave a group](../../groups/Leave_a_Group.md) |

**You are a participant yourself and want to leave again?** The way depends on how you joined:

- **You booked in the catalog:** Go back the same way: `Catalog > "Your offer" > Learn more`. On the right of the info page is the button that matches your booking, if the offer or the course allows leaving:
    - **"Cancel booking":** You give back your booking. If it includes several courses (an educational product, called "implementation" in the Course Planner), you cancel all of them together.
    - **"Leave course":** You end your membership in this one course.
- **Your offer is no longer in the catalog, for example because the offer period has expired:** You still find your booking under `Courses`. Several courses that you booked together are under `Courses > Educational products > "Your educational product" > Learn more`, provided that system administrators have switched on this scope. A single course is under `Courses > My courses > Active > "Your course" > Learn more`. What you booked is shown in the column "Content" under `Personal menu > User tools > Booking orders`.
- **Someone enrolled you, or you are in the course through a group:** Open `Courses > My courses > Active > "Your course" > Learn more` and click "Leave course". If the button is missing, contact your coaches.
- **You want to leave a group:** The column "Leave" is in the list under `Groups > My groups`.

**You plan implementations in the Course Planner?** Course planners, product owners and element owners set in the offer whether participants may cancel: `Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers > Link "Edit offer"`. Course planners, administrators and product owners cancel the booking of another person with "Cancel booking" in the menu of the member row: `Course Planner > Implementations > "your implementation" > Tab Members`.

The following sections address course planners, product owners and element owners, the roles of the Course Planner, see [Roles and rights in the Course Planner](../../area_modules/Course_Planner/index.md#roles_rights). Whether and until when participants can cancel depends on the offer type and its setting. The graphic shows the cases on a timeline:

![Timeline: how long participants can cancel their booking, by offer type and setting](../assets/offer_concepts_cancellation_timeline_v1_en.svg){ class="shadow lightbox" title="Cancellation by offer type and setting · 2026.11.11" }

## Freely available and Access code [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"} {: #offer_cancellation_free_token}

With the toggle "Cancelable", you decide for the offers "Freely available" and "Access code" of an implementation whether participants may withdraw their booking themselves. If the toggle is off (default), only course planners, administrators and product owners cancel a booking. The toggle is located in the offer directly below "Offer description":<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers > Link "Edit offer"`

If it is switched on, you choose under "Participants can cancel":

* **At any time:** Participants also cancel after the start and for an implementation without a begin date, for example for an ongoing self-study offer. This option is preselected.
* **Until begin date:** Participants cancel until the day before the begin date, no longer on the day of the start. This way, the number of participants is fixed from the start. If the execution period has no begin date, the offer shows the warning "Participants can only cancel if a begin date is specified in the execution period!", and participants do not cancel themselves.

![If "Cancelable" is switched on, you define whether participants can cancel at any time or only until the begin date; without a begin date in the execution period, OpenOlat warns at "Until begin date"](../assets/offer_concepts_cancellation_v1_en.png){ class="shadow lightbox" title="Dialog Freely available of an implementation · 2026.11.09" }

The execution period has a similar option, "Anytime", which means something else: the implementation is not bound to a period and therefore has no begin date, see [Execution in the settings](../../area_modules/Course_Planner_Implementations/Settings/Execution.md#tab_settings_execution). For such an implementation, participants only cancel with the option "At any time" in the offer.

The current setting of the offer always applies, also to earlier bookings. If you switch "Cancelable" off, participants who have already booked no longer see the button "Cancel booking" either. With the update that introduces this toggle for "Freely available" and "Access code", OpenOlat switches "Cancelable" off for all existing offers except "Invoice". If participants are to cancel an existing offer "Freely available" or "Access code" themselves, switch "Cancelable" on there.

You see which offers are cancelable in the list of offers under `Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers`. A cancelable offer shows the row "Cancelable" with the selected option, "At any time" or "Until begin date". If the row is missing, "Cancelable" is switched off.

!!! tip "Tip"

    The catalog does not show bookers whether an offer "Freely available" or "Access code" is cancelable. Therefore, write the rule in the "Offer description", for example "You can cancel your booking yourself until the day before the start."

## Cancellation policy for Invoice [:octicons-tag-16:{ title="from Release 21.0 (OO-9382)" }](https://track.frentix.com/issue/OO-9382){:target="_blank"} {: #offer_invoice_cancellation}

For the offer "Invoice", you define whether participants may cancel their booking and whether a fee applies.

![With "Cancelable" switched on and the cancellation policy "With fee", you enter the cancellation fee and the number of days before the start until which participants cancel free of charge](../assets/offer_concepts_invoice_cancellation_v2_en.png){ class="shadow lightbox" title="Dialog Invoice of an implementation · 2026.11.30" }

* **Cost center:** Above the cancellation options, you can assign a cost center to the offer if required. The field only appears if at least one activated cost center exists in the payment module Invoice or if the offer already carries one. With "No cost center" the offer remains without. System administrators manage the cost centers, see [Payment modules: Invoice, Cost centers (Administration manual)](../../../manual_admin/administration/Payment_Invoice.md#tab_cost_centers).
* **Cancelable:** This toggle determines whether participants may cancel their booking. It is switched on by default.
* **Cancellation Policy:** If the offer is cancelable, choose between "Free of charge" and "With fee".
* **Cancellation fee:** If "With fee" is selected, you enter the amount of the fee. With "Cancelable free of charge until \<number\> days before start" you additionally define a period during which cancellation is free of charge. After that, participants cancel with a fee until the day before the begin date. For the deadline to count, the execution period needs a "Start date". If it is missing, participants cannot cancel themselves at all, and the offer warns: "In order for the deadline to be taken into account, a start date must be specified in the execution period!"

For a new offer, OpenOlat takes the defaults of the payment module Invoice. If a cancellation fee is stored there for the currency that the field "Currency" proposes in the new offer, "With fee" is preselected with this amount, otherwise "Free of charge". OpenOlat also prefills the number of days for "Cancelable free of charge until" from the defaults. With or without a default, you enter or change the fee and the deadline in the offer yourself. System administrators define the defaults in the system administration under `Administration > Payment modules > Invoice > Segment "Configuration"`, see [Payment modules: Invoice, Configuration (Administration manual)](../../../manual_admin/administration/Payment_Invoice.md#tab_configuration).

Participants cancel until the day before the begin date of the implementation. Without a begin date in the execution period, they do not cancel themselves; course planners, administrators and product owners then cancel the booking, see [Cancel the booking of another person](#offer_cancellation_management). For a booking, the toggle "Cancelable" and the cancellation policy apply as they were set at the time of booking; a later change to the offer only affects new bookings.

With "With fee", the catalog shows with the offer "Cancellation free of charge up to \<number\> days before start." or, without a deadline, "Not cancelable free of charge.", and the booking dialog states the cancellation fee. In the list of offers under `Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers`, the row "Cancelable" shows "Free of charge" or "With fee" for a cancelable offer.

## PayPal Checkout {: #offer_cancellation_paypal}

A booking with "PayPal Checkout" is cancelled by course planners, administrators and product owners. The offer has no toggle "Cancelable", so a cancellation by participants cannot be set. How they proceed is described under [Cancel the booking of another person](#offer_cancellation_management).

## Cancel the booking of another person [:octicons-tag-16:{ title="from Release 20.0 (OO-8326)" }](https://track.frentix.com/issue/OO-8326){:target="_blank"} {: #offer_cancellation_management}

Whoever manages the members of the implementation, that is course planners, administrators and product owners, cancels a booking in the tab "Members" with "Cancel booking" in the menu of the member row:<br>
`Course Planner > Implementations > "your implementation" > Tab Members`<br>
This works for every offer type, also for "PayPal Checkout", and regardless of the toggle "Cancelable". It requires a booking order of the person, see [Tab Members](../../area_modules/Course_Planner_Implementations/Members.md#tab_members). If the person has none, for example because they were entered directly, "Cancel booking" is missing from the menu; you then take the person out of the implementation with "Remove".

[To the top of the page ^](#offer_cancellation)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Info page: My educational product >](../../learningresources/General_Functions_Infopage/My_Educational_Product.md)<br>
[Info page: My course >](../../learningresources/General_Functions_Infopage/My_Course.md)<br>
[Leave a group >](../../groups/Leave_a_Group.md)<br>
[Course Planner: Overview >](../../area_modules/Course_Planner/index.md)<br>
[Implementations: Settings - Execution >](../../area_modules/Course_Planner_Implementations/Settings/Execution.md)<br>
[Payment modules: Invoice (Administration manual) >](../../../manual_admin/administration/Payment_Invoice.md)<br>
[Implementations: Members >](../../area_modules/Course_Planner_Implementations/Members.md)

**Further reading**<br>
[Offer concepts >](index.md)<br>
[Payment and credit points >](Offer_Payment.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[Course settings - Tab Share >](../../learningresources/Course_Settings_Share/index.md)

[To the top of the page ^](#offer_cancellation)
