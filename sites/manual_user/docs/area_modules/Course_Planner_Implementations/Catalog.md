# Implementations: Catalog [:octicons-tag-16:{ title="from Release 20.0 (OO-8236)" }](https://track.frentix.com/issue/OO-8236){:target="_blank"} {: #tab_catalog}

If an implementation is to be bookable in the catalog, you create an [offer](../catalog2.0_angebote.md) for it, as for every catalog entry.

You find the tab under:<br>
`Course Planner > Implementations > "your implementation" > Tab "Catalog"`<br>
The tab only appears for the implementation itself, not for its subordinate elements. In addition, access control and Catalog V2 must be switched on in the system administration.

For the offer types "Freely available" and "Access code", you decide in the offer with the switch "Cancelable" whether participants may cancel their booking themselves, at any time or only until the begin date, see [Offer concepts: Cancellation](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}

The "Offers" subsection shows, from top to bottom, the overview, the settings, the offers with the "Add offer" button and the booking order forms.

![The overview, the Settings section and the offers of an implementation with the Add offer button](../assets/course_planner_implementations_tab_catalog1_v2_en.png){ class="shadow lightbox" title="Offers subsection in the Catalog tab · 2026.09.28" }

To draw the attention of potential participants to an offer in the catalog, you send a direct link to the offer, for example by e-mail. You will find the links in the overview of the offers, row "Access", link "Links" (per implementation in the Catalog tab). The "Links" dialog lists one direct link each for the external and the internal catalog. Next to each link are the buttons "Copy to clipboard" and "Show QR code", see [Copy links and pass them on as a QR code](../../basic_concepts/Navigation.md#url_field). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

![Links dialog with one direct link each for the external and the internal catalog, each with the buttons for copying and for the QR code; the QR code of the external catalog is shown](../assets/course_planner_implementations_tab_catalog3_v3_en.png){ class="shadow lightbox" title="Links dialog in the Catalog tab · 2026.11.09" }

## Settings {: #tab_catalog_settings}

In the "Settings" section below the overview, you define whether every participation in this implementation must be booked through an offer and how high up the implementation appears in the catalog.

- **Booking**: The setting determines whether adding a participant in the Course Planner requires a booking through an offer. With "Allowed without booking order" (default), the wizard in the Members tab also offers adding participants without an offer. With "Requires booking order", this option is missing and every addition goes through an offer. The setting applies to the whole implementation, not to a single offer.
- **Catalog priority when sorting**: Priority determines how high up an offer appears in the catalog. Use the "Edit" button next to the value to change it. The row only appears if "Sorting by priority" is switched on in the system administration: `Administration > Modules > Catalog > Segment "Settings"`. [More about sorting by priority >](../catalog2.0_sort_offers.md#sorting_microsites_define_priority)

![The Booking selection with Allowed without booking order and Requires booking order, below it the Catalog priority when sorting with the Edit button](../assets/course_planner_implementations_tab_catalog_settings_v1_en.png){ class="shadow lightbox" title="Settings section in the Catalog tab · 2026.09.28" }

## Booking order forms [:octicons-tag-16:{ title="from Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #booking_order_forms}

If an implementation needs more than a name and a billing address at booking, for example dietary requirements, prior knowledge or a membership number, forms collect the information needed when booking an offer. For each offer, you define which forms are used and in what order. An offer for working professionals can thus ask different questions than an offer of the same implementation for students. The answers are then available in three places: with the form in the implementation, with the [booking order](#tab_catalog_booking_orders) and with the membership of the person, see [View and export answers](#booking_order_forms_answers).

A form is used in two stages. First you add it to the implementation, then you switch it on in the individual offer. Booking requires the form only after this second step.

A [form learning resource](../../learningresources/Form/index.md) serves as the form. The section only exists for implementations in the Course Planner. You set up forms in all offer types except PayPal Checkout. Everyone who may edit the implementation can add, use and remove forms; the roles are listed in the [rights matrix](../Course_Planner/index.md#rights_matrix).

### Add form {: #booking_order_forms_add}

You will find the section "Booking order forms" below the offers:<br>
`Course Planner > Implementations > "your implementation" > Tab Catalog > Booking order forms > Add form`

The dialog "Select form" opens in the view "My forms"; you find further forms under "All", "Shared with me" and "Search", see [Selecting a learning resource](../../learningresources/General_Configuration_of_Course_Elements.md#select_learning_resource). Click the row of the form and then "Select". [:octicons-tag-16:{ title="from Release 21.2.0 (OO-7574)" }](https://track.frentix.com/issue/OO-7574){:target="_blank"} You can choose form learning resources of any [usage](../../learningresources/Course_Settings_Share/index.md#section_usage). If the selected form lacks the status "Published" or the usage "Embedding", a tip in the dialog recommends these settings; with "Select" you take over the form anyway. [:octicons-tag-16:{ title="from Release 21.2.1 (OO-10202)" }](https://track.frentix.com/issue/OO-10202){:target="_blank"}

The chosen form is then available to all offers of the implementation.

![The forms with step name, position per offer and the counters per status, plus Export data and Add form](../assets/course_planner_implementations_tab_catalog_forms_v1_en.png){ class="shadow lightbox" title="Booking order forms section in the Catalog tab · 2026.09.28" }

The table lists for each form:

- **Title** and "Reference" of the form learning resource.
- **Step name**: the label under which the form appears as a step when booking. When the form is added, OpenOlat takes over the title of the form. A click on the step name opens "Edit step name"; the field requires a text.
- **Offer**: one column for each offer of the implementation, labelled with the internal label of the offer or alternatively with its offer type. If the offer uses the form, the column shows its position.
- **#Open, #Completed, #Cancelled**: the number of forms per status. "Open" is a form that belongs to a booking order and is waiting to be filled in. "Completed" is a filled-in form. A form becomes "Cancelled" when its booking order is cancelled.

The view "Used" shows the forms that at least one offer uses, the view "Not used" the others. Under the 3 dots at the end of the row, "Open form" opens the form learning resource and "Remove form" takes the form out of the implementation, see [Disable or remove a form](#booking_order_forms_remove).

### Use a form in an offer {: #booking_order_forms_offer}

For a form to be required at booking, switch it on in the offer. To do this, open the offer for editing. If the implementation has forms, the dialog shows the section "Booking order forms". There you determine which forms are used for the offer and in what order.

- **Use**: The toggle adds the form to this offer. It is switched off at first.
- **Position**: Use the arrows to set the order of the forms used and thus the order of the steps when booking.
- **Title, Reference and Step name** are for orientation. You change the step name in the table of the implementation.

OpenOlat applies the changes when you save the offer.

![Two forms in use with the Use toggle switched on and the arrows for the position, below them a form that is not used](../assets/course_planner_implementations_offer_forms_v1_en.png){ class="shadow lightbox" title="Booking order forms section in the dialog of an offer · 2026.09.28" }

If persons have already booked the offer, OpenOlat creates one form with the status "Open" for each of their booking orders when you switch it on. These persons count under "#Open" until someone fills in the form via "Edit form".

### Forms when booking [:octicons-tag-16:{ title="from Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"} {: #booking_order_forms_booking}

When a person books an offer that uses forms, OpenOlat guides them through a wizard. Each form is a separate step, labelled with the step name and in the order of the position. This applies to the offer types Freely available, Access code and Invoice. The booking is only completed once all forms have been filled in; the answers are then stored with the booking order with the status "Completed". The forms of the chosen offer also appear as steps when [adding participants](Members.md#add_members) in the Members tab. How the booking person goes through the wizard is described in [Booking with forms as a wizard](../catalog2.0_angebote.md#offer_booking_wizard).

### View and export answers {: #booking_order_forms_answers}

If you expand the row of a form in the table of the implementation, all persons appear with offer, booking order, status and submission date. The views "Open", "Completed" and "Cancelled" and the "Status" filter narrow the list down. "Open form" opens the form learning resource in a new browser tab, "Export" downloads the answers of this one form. If the [customer number](../../../manual_admin/administration/Modules_Organisations.md#customer_number) is switched on, you show the "User cust. no." column with the customer number of the person via "Displayed columns".

![The expanded row of a form with the persons, their offer, booking order, status and submission date and the views Open, Completed and Cancelled](../assets/course_planner_implementations_tab_catalog_forms_details_v1_en.png){ class="shadow lightbox" title="Expanded form in the Booking order forms section · 2026.09.28" }

"View form" shows the filled-in form. Above it you see the implementation and the person as well as offer, booking order, submission date and status. "Edit form" under the 3 dots corrects the answers as long as the form has the status "Open" or "Completed". A cancelled form can only be viewed.

![A filled-in form, above it the implementation and the person as well as offer, booking order, submission date and status](../assets/course_planner_implementations_form_view_v1_en.png){ class="shadow lightbox" title="View of a filled-in form · 2026.09.28" }

"Export data" above the table downloads the answers of all forms shown. For each form, OpenOlat creates an Excel file with the sheets "Response - Completed" and "Response - All". With several forms, with a form that contains the element "Upload file" or with a configured PDF service, you receive a ZIP file. It contains the Excel files, the uploaded files and, with a configured PDF service, each form as a PDF.

The detail view of a [booking order](#tab_catalog_booking_orders) and the detail view of a [membership](Members.md#tab_members) list the same forms with status and submission date.

### Disable or remove a form {: #booking_order_forms_remove}

There are two ways to take a form out of booking. They differ in what happens to the submitted forms:

- **Switching off Use** in the dialog of the offer: The form is no longer used when booking this offer. The submitted forms remain. If submitted forms already exist, you confirm the step in the "Disable form" dialog.
- **Remove form** in the table of the implementation: The form leaves the implementation and all its offers. OpenOlat deletes the submitted forms.

!!! danger "Attention"
    "Remove form" deletes all submitted forms of this form. If the answers are to be kept, switch off "Use" in the offers instead or export the data beforehand.

## Booking orders [:octicons-tag-16:{ title="from Release 20.0 (OO-8318)" }](https://track.frentix.com/issue/OO-8318){:target="_blank"} {: #tab_catalog_booking_orders}

If the implementation has offers, you find the booking orders and their details in the "Catalog" tab in the "Booking orders" subsection.

Tabs and filters narrow down the list:

- **Tabs by status:** "All", "Open", "Done", "Paid", "Canceled" and "Error"
- **Tabs for invoices:** "Adjusted amount" shows the orders whose price or cancellation fee differs from the offer, for example after "Change price". "Address proposal" shows the orders whose billing address the person entered themselves with "Other organisation address" when booking, instead of choosing a stored address of their organisation. Both tabs appear if the offer type Invoice is available in the system administration.
- **Filters:** "Status", "Offer type" and "Offer"

What the statuses mean, which tab shows which statuses and what to do with which status is described in [Offer types: Status of booking orders](../../learningresources/Offer_Types.md#order_status). If the person entered a comment when booking, their row shows a note icon ("Participant comment"). A click on it opens the comment.

"Export booking orders" gives you all booking orders of the implementation as an Excel file. Columns, prerequisites and structure of the file are described in [Reports: Booking orders](../Reports_BookingOrders.md#file_structure).

![The Export booking orders button, tabs and filters by Status, Offer type and Offer, plus a note icon for the participant's comment](../assets/course_planner_implementations_tab_catalog2_v2_en.png){ class="shadow lightbox" title="Booking orders subsection of the Catalog tab · 2026.09.30" }

For orders via "Invoice", the menu at the end of the row offers actions that depend on the status of the order:

- **Status "Open":** "Write off booking order". If the order has a price, «Set as "Paid"» and "Change price" are added. If there is a billing address or an address proposal, you change the address with "Change billing address".
- **Status "Paid":** «Set as "Open"», for an order with a price
- **Canceled order with a cancellation fee:** "Change cancellation fee"

You change several orders via "Invoice" at once: Select the orders and click «Set as "Paid"» or «Set as "Open"».

If the booked offer requires forms, the detail view of a booking order shows the section "Booking order forms" with title, reference, step name, status and submission date. There, the forms can be viewed and, as long as their status is "Open" or "Completed", edited.

For the accounting, the table has the customer number of the person in the "User cust. no." column and, if the offer type Invoice is available in the system administration, the number of the billing address in the "Billing cust. no." column to the right of the "Billing address" column. Both columns are hidden; you show them via "Displayed columns". The number of the organisation to which the billing address belongs is contained in the Excel file of "Export booking orders". What distinguishes the three numbers is described in [Implementations: Members](Members.md#customer_numbers). [:octicons-tag-16:{ title="from Release 21.2 (OO-9877)" }](https://track.frentix.com/issue/OO-9877){:target="_blank"}

"User cust. no." is listed under "Displayed columns" as soon as the property Customer number is added to the context with the description "Booking list". System administrators do this, see [User Properties: Contexts](../../../manual_admin/administration/Customizing_User_Properties.md#user_properties_context_edit):<br>
`Administration > Customizing > User Properties > Tab "Contexts"`

If a booking order has a billing address with a recorded customer number, its detail view shows the number as the first line of the billing address, labelled "Cust. no.:".

## Further information {: #further_information}

**Mentioned on this page**<br>
[Catalog 2.0 - Offers >](../catalog2.0_angebote.md)<br>
[Cancellation >](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md)<br>
[Navigation >](../../basic_concepts/Navigation.md)<br>
[Catalog 2.0 - Sorting/order >](../catalog2.0_sort_offers.md)<br>
[Forms - Overview >](../../learningresources/Form/index.md)<br>
[Course Planner: Overview >](../Course_Planner/index.md)<br>
[Course elements in the Course editor >](../../learningresources/General_Configuration_of_Course_Elements.md)<br>
[Course settings - Tab Share >](../../learningresources/Course_Settings_Share/index.md)<br>
[Implementations: Members >](Members.md)<br>
[Module Organisations (Administration manual) >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[Reports: Booking orders >](../Reports_BookingOrders.md)<br>
[Customizing: User Properties (Administration manual) >](../../../manual_admin/administration/Customizing_User_Properties.md)

**Further reading**<br>
[Course Planner: Implementations >](index.md)<br>
[The form editor >](../../learningresources/Form_Editor/index.md)

[To the top of the page ^](#tab_catalog)
