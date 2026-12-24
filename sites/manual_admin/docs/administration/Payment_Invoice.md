# Payment modules: Invoice [:octicons-tag-16:{ title="from Release 20.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210){:target="_blank"} {: #invoice}

If you sell [implementations](../../manual_user/area_modules/Course_Planner_Implementations/index.md) in the Course Planner against invoice, interested persons book in the catalog and pay later. During the booking, OpenOlat collects the details your accounting needs for the invoice, for example the billing address and the price. With the Excel file of the booking orders, you pass these details on to the program in which your accounting writes the invoices.

You create invoices and reminders in the program of your accounting.

You find the payment module in the system administration under:<br>
`Administration > Payment modules > Invoice`

The invoice is switched on in the [Access control](Core_functions/index.md#access_control) of the Core configuration: if the offer type "Invoice" is selected there under "Available offer types", it is available in the offers of implementations.

When you open the menu item "Invoice", two buttons appear side by side above the view: the segments "Configuration" and "Cost centers". The active segment is highlighted, and a click on the other one switches the view below. In the segment [Configuration](#tab_configuration) you define the cancellation conditions with which new offers start. In the segment [Cost centers](#tab_cost_centers) you manage the cost centers that are assigned to the offers.

---

## Configuration {: #tab_configuration}

!!! info "frentix customers"

    Which currencies are available for invoices and which one a new offer proposes is part of the server configuration and only takes effect after the next restart following a change. For frentix customers, their customer advisor at frentix takes care of the change.

In the segment "Configuration" you define once with which deadline and which fee new offers with the offer type "Invoice" start. Whoever creates an offer then finds these values already filled in.

The section "Defaults" contains the defaults:

* **Cancelable free of charge until (days before start):** A whole number from 1, counted before the begin date of the implementation. OpenOlat uses it to fill in the deadline "Cancelable free of charge until … days before start" in the new offer. The offer shows the deadline as soon as "With fee" is selected there.
* **Cancellation fee (CHF) and further currencies:** There is a separate field for each currency available for invoices, for example "Cancellation fee (EUR)". By default these are 22 currencies from AUD to USD, and a new offer proposes CHF. If there is an amount for the proposed currency, "With fee" with this amount is selected in the new offer, otherwise "Free of charge". If someone changes the currency in the offer, OpenOlat inserts the default of the new currency, provided that the cancellation fee there still matches the previous default.

The defaults apply to newly created offers. If you copy an implementation with its offers, the copied offers take over the deadline, fee and cost center of the original. How the deadline and fee work in the offer is described in [Cancellation policy for Invoice](../../manual_user/basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_invoice_cancellation).

In the section "Additional invoice-related settings", the link "Payment modules" next to "VAT" leads to the VAT information that applies to all payment modules, see [Payment modules: VAT](Payment_modules/index.md#payment_VAT).

[To the top of the page ^](#invoice)

---

## Cost centers {: #tab_cost_centers}

A cost center is the unit in the accounting of your organisation to which your accounting assigns a booking. If you assign a cost center to an "Invoice" offer, your accounting recognises on each booking order to which unit it assigns the revenue. The name and account of the cost center appear in the lists of booking orders (columns "Cost center" and "Account", hidden by default, shown via the table settings with the gear icon), in the Excel file of the booking orders and in the [Booking orders report](../../manual_user/area_modules/Reports_BookingOrders.md).

The list in the segment "Cost centers" shows the columns "Name", "Account", "Activated" (checkmark) and "Number of offers". Persons who also have the role Administrator can show the column "ID" in the table settings as well.

![List of cost centers with account, checkmark Activated and number of offers, the menu of the row with Edit, Deactivate and Delete](assets/payment_invoice_cost_centers_v1_en.png){ class="shadow lightbox" title="Segment Cost centers in the payment module Invoice · 2026.12.15" }

With "Create" you open the dialog "Edit cost center", the same dialog as for editing. Fill in the fields and click "Save":

* **Name:** Mandatory field. Under this name the cost center appears in the selection in the offer and in the booking orders.
* **Account:** Optional, for example the account number of your accounting.
* **Activated:** Switch with "On" and "Off", set to "On" by default. It only takes effect when creating. When editing, the dialog shows it greyed out; you then change the state via the menu of the row.

The menu of the row contains "Edit", "Deactivate" or "Activate" and "Delete":

* **Deactivate:** The cost center is locked for new assignments. Offers that already carry it keep it; the selection in the offer then shows its name with the addition "(deactivated)". If the cost center has offers, the dialog "Deactivate cost center" asks for confirmation with the number of offers.
* **Delete:** Only appears if "Number of offers" is 0. The dialog "Delete cost center" points out that the deletion cannot be undone.

!!! info "Important"

    Booking orders, lists, the Excel file and reports only read the name and account from the cost center of the offer when they are displayed or downloaded. If you change the name or account of a cost center or the cost center of an offer, earlier booking orders of this offer also show the new value. If earlier bookings are to keep their details, leave the existing offers with their cost center: create a new cost center for new offers and deactivate the old one.

You assign the cost center in the "Invoice" offer of an implementation in the field "Cost center":<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Button Offers`<br>
The field appears as soon as at least one cost center is activated. More on this in [Cancellation: Cancellation policy for Invoice](../../manual_user/basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_invoice_cancellation).

[To the top of the page ^](#invoice)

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

If the [customer number](Modules_Organisations.md#customer_number) is switched on in the Organisations module, the Excel file contains three customer numbers: that of the person, that of the billing address and that of the organisation to which the billing address belongs. This way, your accounting assigns each booking directly to the right account. All columns of the file are described on the page [Reports: Booking orders](../../manual_user/area_modules/Reports_BookingOrders.md#columns). [:octicons-tag-16:{ title="from Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}


[To the top of the page ^](#invoice)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Core configuration: Overview >](Core_functions/index.md)<br>
[Cancellation >](../../manual_user/basic_concepts/Offer_Concepts/Offer_Cancellation.md)<br>
[Payment modules: Overview >](Payment_modules/index.md)<br>
[Reports: Booking orders >](../../manual_user/area_modules/Reports_BookingOrders.md)<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Module Organisations >](Modules_Organisations.md)<br>
[Offer types >](../../manual_user/learningresources/Offer_Types.md)<br>
[Implementations: Catalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.md)

**Further reading**<br>
[PayPal Configuration >](Payment_PayPal.md)<br>
[Payment and credit points >](../../manual_user/basic_concepts/Offer_Concepts/Offer_Payment.md)<br>
[Offer concepts >](../../manual_user/basic_concepts/Offer_Concepts/index.md)

[To the top of the page ^](#invoice)