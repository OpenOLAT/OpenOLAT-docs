# Payment and credit points {: #offer_payment}

If an offer is to cost something, users book it with PayPal or, for implementations in the Course Planner, via invoice. This page shows which payment module must be set up for this and who creates an offer with a fee. It also explains that the credit points in the catalog are not a means of payment. What an offer is, is explained on the overview [Offer concepts](index.md).


## Offers with payment {: #offer_payed}

### PayPal [:octicons-tag-16:{ title="from Release 14.1 (OO-4203)" }](https://track.frentix.com/issue/OO-4203){:target="_blank"} {: #offer_payed_paypal}

With the PayPal payment module, authors offer learning content for payment. System administrators set up the module beforehand in the system administration under `Administration > Payment modules > PayPal` and switch it on.

Once the PayPal payment module is set up and switched on, the offer type "PayPal Checkout" is available when creating an offer: for courses under `Course > Administration > Settings > Tab "Share" > Section "Offer" > Button "Add offer"`, for implementations in the Course Planner and for groups in the [group administration](../../groups/Group_Administration/index.md#booking).

An offer "PayPal Checkout" can only be created by persons with the role author, learning resource manager or administrator. Course owners and course planners without one of these three roles see the other offer types under "Add offer". The role administrator is not the same as the role system administrator, who sets up the payment module, see [Roles and Rights](../Roles/index.md).

[Setting up the PayPal payment module (Administration manual) >](../../../manual_admin/administration/Payment_PayPal.md)


### Invoice [:octicons-tag-16:{ title="from Release 20.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210){:target="_blank"} {: #offer_payed_invoice}

Payment by invoice exists only for implementations in the Course Planner.

For an offer with invoice,

* the membership is active immediately or
* the membership is initially pending until someone accepts it. Who does this is described under [Offer implementations](Offer_Objects.md#what_is_offered_implementations).


![For the membership you choose "Standard", then the membership is active immediately, or "With confirmation", then it stays pending until someone accepts it](../assets/offer_concepts_invoice_membership_v2_en.png){ class="shadow lightbox" title="Membership section in the dialog Invoice of an implementation · 2026.11.09" }


!!! tip "Tip"

    The booking orders are collected per implementation:<br>
    `Course Planner > Implementations > "your implementation" > Tab Catalog > Button Booking orders`<br>
    The tabs of an implementation only appear once you have opened it in the table. There, you export the booking orders as an Excel file, for example for invoicing in another program.


[Setting up the invoice payment module (Administration manual) >](../../../manual_admin/administration/Payment_Invoice.md)

[To the top of the page ^](#offer_payment)

---


## Credit points in the catalog [:octicons-tag-16:{ title="from Release 20.1.1 (OO-8558)" }](https://track.frentix.com/issue/OO-8558){:target="_blank"} {: #offer_payed_credit_points}

Credit points are neither an offer type nor a payment method. A course awards them when participants complete it successfully. How many points a course awards is shown on its card in the catalog with the detail "Credit points", see [What can be shown in offers?](index.md#offers_card).

With a credit point system, participants collect credit points across different learning opportunities, for example ECTS or LearnCoins. Organisations define and name their own credit point systems in the system administration under `Administration > e-Assessment > Credit points` and restrict them as needed, for example by role or organisational area. Certification programs use credit points, for example, for recertification.

[Activate credit points system-wide (Administration manual) >](../../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[Awarding credit points in courses >](../../learningresources/Course_Settings_Assessment/index.md#section_credit_points)<br>
[Credit points in the personal menu >](../../personal_menu/Credit_Points.md)

[To the top of the page ^](#offer_payment)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Offer concepts >](index.md)<br>
[Group Administration >](../../groups/Group_Administration/index.md)<br>
[Roles and Rights: Which roles are available? >](../Roles/index.md)<br>
[PayPal Configuration (Administration manual) >](../../../manual_admin/administration/Payment_PayPal.md)<br>
[What can be offered? >](Offer_Objects.md)<br>
[Payment modules: Invoice (Administration manual) >](../../../manual_admin/administration/Payment_Invoice.md)<br>
[e-Assessment Administration: Credit points >](../../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[Course Settings - Tab Assessment >](../../learningresources/Course_Settings_Assessment/index.md)<br>
[Personal achievements/successes: Credit points >](../../personal_menu/Credit_Points.md)

**Further reading**<br>
[Create offers >](Offer_Create.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[User tools: Booking orders >](../../personal_menu/Bookings.md)

[To the top of the page ^](#offer_payment)
