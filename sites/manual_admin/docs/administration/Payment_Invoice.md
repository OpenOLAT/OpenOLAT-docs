# Payment modules: Invoice [:octicons-tag-16:{ title="from Release 20.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210){:target="_blank"} {: #invoice}

If you sell implementations in the Course Planner against invoice, interested persons book in the catalog and pay later. During the booking, OpenOlat collects the details your accounting needs for the invoice, for example the billing address and the price. With the Excel file of the booking orders, you pass these details on to the program in which your accounting writes the invoices.

OpenOlat itself does not create invoices. Accordingly, reminders can neither be created nor managed in OpenOlat.

You find the payment module in the system administration under:<br>
`Administration > Payment modules > Invoice`

The menu item has the tabs "Configuration", with the section "Defaults" for the cancellation fee, and "Cost centers". The invoice is switched on in the [Access control](Core_functions/index.md#access_control) of the core functions: if the offer type "Invoice" is selected there under "Available offer types", it is available in the offers of implementations.

---

## Booking order with invoice [:octicons-tag-16:{ title="from Release 20.0 (OO-8211)" }](https://track.frentix.com/issue/OO-8211){:target="_blank"} {: #booking_order_with_invoice}

Booking orders with invoice are only created via offers of an implementation in the Course Planner. The person who manages the implementation in the Course Planner stores an offer with the offer type "Invoice" for this; which roles these are is described in [Roles and rights in the Course Planner](../../manual_user/area_modules/Course_Planner/index.md#roles_rights). In the catalog, interested persons see the offer with its price and book it there. Anyone who is not logged in yet logs in or registers during the booking. The booking process is described in [Catalog 2.0 - Offers](../../manual_user/area_modules/catalog2.0_angebote.md#offer_booking).

During the booking, the interested persons open the selection of the billing address with "Select billing address". Under "Organisation addresses" are the addresses of their organisations, under "Personal addresses" their own. With "Add new personal address" they enter a further address of their own. If the right address of the organisation is missing, they enter it manually with "Other organisation address". OpenOlat saves it as an address proposal, not as an address of the organisation: in the booking orders of the implementation, the tab "Address proposal" shows these orders, and with "Change billing address" the management of the implementation replaces the proposal with a stored address of the organisation. System administrators maintain the addresses of the organisations in the [Module Organisations](Modules_Organisations.md). OpenOlat shows the section "Organisation addresses" with "Other organisation address" only when the Organisations module is switched on.

In addition, the interested persons enter a "P.O. number" and a "Comment" if needed and complete the booking with "Order for a fee". OpenOlat creates a booking order with a booking number in the process, and the person becomes a member of the implementation, with an offer "With confirmation" only after the confirmation.

The booking order then has the status "Open". After the payment has been received, the person who manages the implementation in the Course Planner sets it to "Paid" with «Set as "Paid"». This person writes off a claim that is no longer collected with "Write off booking order". The order then has the status "Written off". The membership of the person remains. What the statuses mean is described in [Offer types: Status of booking orders](../../manual_user/learningresources/Offer_Types.md#order_status).

The bookings apply to the implementation, not to a course. You can therefore also wait to create the corresponding OpenOlat course until it is certain that the implementation takes place.

The booking orders of an implementation are in the Course Planner under:<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Booking orders`

With "Export booking orders" you download them as an Excel file. The list and its actions are described in [Course Planner: Implementations](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.md#tab_catalog_booking_orders).

If the [customer number](Modules_Organisations.md#customer_number) is switched on in the Organisations module, the Excel file contains three customer numbers: that of the person, that of the billing address and that of the organisation to which the billing address belongs. This way, your accounting assigns each booking directly to the right account. The file has the same columns as the Booking orders report; all columns are described on the page [Reports: Booking orders](../../manual_user/area_modules/Reports_BookingOrders.md). [:octicons-tag-16:{ title="from Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}


[To the top of the page ^](#invoice)

---

## Further information {: #further_information}

[Core functions: Overview >](Core_functions/index.md)<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Module Organisations >](Modules_Organisations.md)<br>
[Offer types >](../../manual_user/learningresources/Offer_Types.md)<br>
[Implementations: Catalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.md)<br>
[Reports: Booking orders >](../../manual_user/area_modules/Reports_BookingOrders.md)

[To the top of the page ^](#invoice)