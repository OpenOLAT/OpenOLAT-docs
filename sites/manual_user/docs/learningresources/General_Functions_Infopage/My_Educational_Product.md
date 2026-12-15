# Info page: My educational product {: #my_educational_product}

If you have booked an implementation, its info page shows the box "My educational product" on the right. In it, you cancel your booking with the button "Cancel booking" if the offer allows it. Without this button, the box is missing completely. For an implementation of type Single course, the button is in the box "My course", see [Cancel a single course](#cancel_booking_single_course). Which box belongs to which booking is shown in [Get started, My course and My educational product](index.md#get_started_my_course).


## Info page of an implementation [:octicons-tag-16:{ title="from Release 20.0 (OO-8286)" }](https://track.frentix.com/issue/OO-8286){:target="_blank"} {: #implementation}

Anyone booking an implementation in the catalog first sees its info page, with facts, sections, events and "Get started". You can also [download this info page as PDF](Download_PDF.md). How an info page is structured is described in [Information on the info page](index.md#content).

![Info page of an implementation with reference and element type, actions, facts, description, teachers, Get started with price and events](../assets/general_functions_infopage_example_v3_en.png){ class="shadow lightbox" title="Info page of an implementation in the catalog · 2026.12.09" }

On the info page of an implementation, from top to bottom:

- **In the header**, the element type of the implementation appears next to the reference.
- **On the right**, participants who can cancel see the box "My educational product" with [Cancel booking](#cancel_booking).
- **In the facts**, "Participants" shows the number of places.
- **In the sections**, "Outline" shows the elements of the implementation with the number of their events.
- **License, rating and comments** do not exist on this info page.

Whoever manages the implementation enters the details in its settings, in the sub-tabs "Metadata", "Infos" and "Execution":<br>
`Course Planner > Implementations > "your implementation" > Tab "Settings"`

More on this under [Implementations: Settings](../../area_modules/Course_Planner_Implementations/Settings/index.md#tab_settings).


## Cancel booking [:octicons-tag-16:{ title="from Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397){:target="_blank"} {: #cancel_booking}

If you cannot take part in a booked implementation after all, you cancel the booking yourself if the offer allows it. This applies to bookings via an offer of an implementation in the Course Planner. You leave a course that you booked via an offer of the course itself with [Leave course](My_Course.md#leave_course) instead.

The following sections describe the standard case. Some differences apply to an implementation of type Single course; they are collected under [Cancel a single course](#cancel_booking_single_course).

### Open the info page of the implementation {: #cancel_booking_open}

You cancel on the info page of the implementation, which you reach via the catalog:<br>
`Catalog > "Your implementation" > Learn more > Box "My educational product" > Cancel booking` [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}

![As a participant you find the button "Cancel booking" in its own box "My educational product" below "Get started"](../assets/general_functions_infopage_my_product_v2_en.png){ class="shadow lightbox" title="Info page of an implementation as a participant · 2026.12.09" }

The catalog shows the implementation as long as its offer is valid. If the offer has expired, open the info page under `Courses > Educational products` via "Learn more". If you have clicked "Set bookmark" on the info page, the implementation also appears under `Courses` as an area of its own with its title before "Educational products".

If system administrators have switched on the scope "In preparation" under "Courses" in the system administration at `Administration > Modules > Learning resource`, you also reach the same info page under `Courses > In preparation > Learn more`. An implementation is listed there only as long as it is not running yet. The administration manual describes the setting under [Module Learning resource](../../../manual_admin/administration/Modules_Learning_Resource.md).

!!! info "Important"

    If you booked an implementation and the button is missing on the info page of one of its courses, open the info page of the implementation: in the catalog, under `Courses > Educational products` or, if you have set a bookmark, in the area with its title under `Courses`, each via "Learn more". The [Booking orders](../../personal_menu/Bookings.md) do not show the button.

### Cancel in the dialog {: #cancel_booking_dialog}

A click on the button opens a dialog with the same title. The offer you booked through determines whether a cancellation fee applies. If one applies, the button and the dialog are called "Cancel booking for a fee", otherwise "Cancel booking". At the top of the dialog, a text warns: With the cancellation, you lose your membership and access to the educational product. If a cancellation fee applies, the text also states its amount. Below it, the field "Educational product" shows the title of the implementation. You do not need to enter anything there. Under "Confirmation", tick the checkbox, which is also called "Cancel booking". With a fee, it reads "I cancel for …", and the amount appears in place of the dots. Then click the button "Cancel booking", with or without a fee. Without a tick in the checkbox, the dialog shows "Please confirm.", and the booking remains. With "Cancel", you also keep the booking. [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

The cancellation takes effect immediately. Afterwards, you receive an e-mail whose subject names the type and title of the implementation and ends with "Confirmation of your cancellation". If a fee applies, the e-mail states it in the line "Cancellation fee".

### If the button is missing {: #cancel_booking_missing}

The button only appears if the offer allows cancellation and your booking meets the conditions below. Without the button, the box "My educational product" is missing completely. As a participant, you do not see the settings of the offer. If the button is missing, one of these reasons applies:

- **The offer does not allow cancellation:** The offer you booked does not let participants cancel themselves. With payment via "PayPal Checkout", this is always the case.
- **The start has been reached:** With "Invoice" and with offers that can only be cancelled until the begin date, you can cancel until the day before the start of the implementation. From the begin date on, the button is missing. If the implementation has no begin date, it is missing completely with these offers. If the offer allows cancelling at any time, you can also cancel after the start.
- **You were enrolled without a booking order:** The button needs a booking order with the status "Done", "Open" or "Paid", see [Offer types: Status of booking orders](../Offer_Types.md#order_status). You have one if you booked in the catalog or if the administration of the implementation enrolled you with an offer. You can see whether a booking order exists under [Booking orders](../../personal_menu/Bookings.md).
- **You have another role:** Only participants of the implementation and persons whose membership is still waiting for confirmation after booking see the button.

In these cases, contact your coaches or the person who enrolled you. Whoever manages the members of the implementation cancels your booking regardless of the setting of the offer, see [Offer concepts: Cancellation by the administration](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation_management). If there is no booking order, this person removes you from the implementation.

The settings of the offer and how long each offer type can be cancelled are described in [Offer concepts: Cancellation](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation).

### Cancel a single course {: #cancel_booking_single_course}

An implementation of type Single course consists of exactly one course. You cancel it as described above, with these differences:

- **Box:** It is called "My course" instead of "My educational product".
- **Info page:** If the offer has expired, you find the course under `Courses > Active`. In the open course, the link "Info page" in the toolbar also leads to the info page. A bookmark does not create an area of its own under `Courses`.
- **Dialog:** The warning text refers to the course instead of the educational product, and the field below it is called "Course".
- **Missing button:** The box "My course" remains, only without the button.

![For an implementation of type Single course, you find the button "Cancel booking" in the box "My course" below "Get started"](../assets/general_functions_infopage_single_course_v1_en.png){ class="shadow lightbox" title="Info page of an implementation of type Single course as a participant · 2026.12.09" }

If the box "My course" shows the button "Leave course" instead of "Cancel booking", you are a direct member of the course, not via the implementation. Then [Leave course](My_Course.md#leave_course) applies.


## Further information {: #further_information}

**Mentioned on this page**<br>
[General Functions: Info Page >](index.md)<br>
[Info page: Download as PDF >](Download_PDF.md)<br>
[Implementations: Settings >](../../area_modules/Course_Planner_Implementations/Settings/index.md)<br>
[Info page: My course >](My_Course.md)<br>
[Module Learning resource >](../../../manual_admin/administration/Modules_Learning_Resource.md)<br>
[User tools: Booking orders >](../../personal_menu/Bookings.md)<br>
[Offer types >](../Offer_Types.md)<br>
[Cancellation >](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md)

**Further reading**<br>
[Course Planner: Implementations >](../../area_modules/Course_Planner_Implementations/index.md)<br>
[Info page: Get started >](Get_Started.md)

[To the top of the page ^](#my_educational_product)
