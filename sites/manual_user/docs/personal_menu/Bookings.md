# User tools: Booking orders {: #bookings}

![Entry Booking orders, marked with a frame, in the section User tools of the personal menu: entry point to the overview of all booked courses and learning resources](assets/pers_menu_bookings_v4_en.png){ class="aside-right lightbox" }

## Profile

Name | Booking orders
---------|----------
Icon | :o_icon_o_icon_booking:
Available since | Release 8.0 (2011)
Functional group | User tools
Purpose | View your bookings and their status
Specialty / Note | Appears only if the administration enables access control

If you want to check what you have booked and which status a booking has, open the booking orders: `Personal menu > User tools > Booking orders`. The overview shows all courses, implementations and learning resources that are linked to an [offer type](../learningresources/Access_configuration.md), for example "Access code", and for which a booking order exists for you. This also applies if another person made the booking for you. "Booking" stands for enrolling, registering and purchasing. What a status means, for example "Open" or "Done", is described in [Offer types: Status of booking orders](../learningresources/Offer_Types.md#order_status).

Learning resources in which owners enter you directly or which you join via a group are missing from this list, because no booking order is created in that case. If you booked a group yourself through an offer, this booking is in the list.

![Table My booking orders with booking number, status, offer type, content and order date per booking, above it the tabs Booking orders and Billing addresses](assets/pers_menu_booking_orders2_v1_en.png){ class="shadow lightbox" title="Booking orders in the User tools" }

Use the cogwheel to select the columns you want to see, for example the offer type ("Access code", "Freely available", "Invoice", "PayPal Checkout"), the offer and the content, that is the booked learning resource. With every booking, OpenOlat assigns a booking number under which it keeps the booking order. The table shows this number too.

Use the download icon to the right of the cogwheel to download all booking orders as a table. Use "Details" in the 3-dot menu of a booking to open the dialog "Booking" with the detail information on this booking order. If the booked offer used forms, the dialog also shows the completed forms. [:octicons-tag-16:{ title="from Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"}

You cancel a booking and leave a course on the info page, not in the booking orders. To cancel, open the info page of the implementation, for example in the catalog:<br>
`Catalog > "Your implementation" > Learn more > Box "My educational product" > Cancel booking`

Depending on the implementation, the box is called "My educational product" or, for an implementation of type Single course, "My course". Whether the button appears is set by the offer. Further ways to the info page and the conditions are described in [Info page: Cancel booking](../learningresources/General_Functions_Infopage/My_Educational_Product.md#cancel_booking). You leave a course in the box "My course" of its info page, see [Info page: Leave course](../learningresources/General_Functions_Infopage/My_Course.md#leave_course).

If system administrators have switched on the offer type "Invoice" in the system administration under `Administration > Core configuration > Access control`, the additional tab "Billing addresses" appears. There you see the billing addresses stored for your bookings. [System administrators](../../manual_admin/administration/Modules_Organisations.md) maintain the billing addresses of organisations.

You book in the [catalog](../area_modules/catalog2.0_angebote.md#offers_create) if the offer is published there. The booking process is described in [Catalog 2.0 - Offers](../area_modules/catalog2.0_angebote.md#offer_booking).

## Further information {: #further_information}

[Access configuration >](../learningresources/Access_configuration.md)<br>
[Offer types >](../learningresources/Offer_Types.md)<br>
[Info page: My educational product >](../learningresources/General_Functions_Infopage/My_Educational_Product.md)<br>
[Info page: My course >](../learningresources/General_Functions_Infopage/My_Course.md)<br>
[Module Organisations >](../../manual_admin/administration/Modules_Organisations.md)<br>
[Catalog 2.0 - Offers >](../area_modules/catalog2.0_angebote.md)<br>
[Members management >](../learningresources/Members_management.md)

[To the top of the page ^](#bookings)
