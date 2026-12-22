# Payment modules: Overview {: #payment}

## Profile

Name | Payment modules
---------|----------
Available since | Release 14.1 (2019)

## What is the "Payment modules" menu for? {: #purpose}

![Payment modules menu with the entries Invoice and PayPal in the system administration](../assets/admin_payment_overview_v3_en.png){ class="shadow lightbox aside-left-lg" }

If people are to pay for a course, a group or an implementation in the Course Planner, system administrators set up a payment module for it. You find the payment modules in the system administration under:<br>
`Administration > Payment modules`

Two payment modules are available: Invoice and PayPal. You define the VAT information once for both. In offers, the offer types "Invoice" and "PayPal Checkout" are available if they are selected in the [Access control](../Core_functions/index.md#access_control) of the Core configuration under "Available offer types".

You set up the credit points that participants receive for passed courses in the e-Assessment menu, see [e-Assessment Administration: Credit points](../e-Assessment_Credit_Points.md).

---

## Invoice [:octicons-tag-16:{ title="from Release 20.0.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210) {: #payment_invoice}

With the offer type "Invoice", users book an implementation in the Course Planner and pay later by invoice. This offer type is available for the offers of an implementation.

[See the details >](../Payment_Invoice.md)<br>
[To the top of the page ^](#payment)

---

## PayPal [:octicons-tag-16:{ title="from Release 14.1 (OO-4203)" }](https://track.frentix.com/issue/OO-4203) {: #payment_paypal}

With the offer type "PayPal Checkout", buyers pay for an offer online, by credit card or via their PayPal account. For this, you enter the Client ID and the Client secret in the form "Configure PayPal Checkout". You create both beforehand in your organisation's PayPal business account. OpenOlat takes over the confirmation of a payment from PayPal. If a payment is cancelled in PayPal later, the membership in OpenOlat remains until you end it yourself.

[See the details >](../Payment_PayPal.md)<br>
[To the top of the page ^](#payment)

---


## VAT for all payment modules {: #payment_VAT}

If your offers show the price with VAT, you define the VAT information once for all payment modules. It is on the page "Payment modules", which opens when you click the entry "Payment modules" in the menu on the left. The information is for display only: OpenOlat adds a note such as "incl. 8.1% VAT" to the price of an offer. OpenOlat does not change the price itself, buyers pay the amount stated in the offer.

* **VAT**: If the switch is set to "On", the other fields appear.
* **Option**: "Inclusive" states that the price contains the VAT, "Exclusive" that it does not. [:octicons-tag-16:{ title="from Release 20.0.0 (OO-8456)" }](https://track.frentix.com/issue/OO-8456)
* **VAT identification number**: Here you enter the number of your organisation. OpenOlat does not display it anywhere; next to the price, only the VAT note appears.
* **VAT rate**: The rate in percent, for example 8.1. Without a rate, the note only reads "incl. VAT" or "excl. VAT".
* **Example**: Shows the note as it appears next to the price.

OpenOlat saves the switch, the option and the rate immediately.

![VAT switch set to On with option, number and rate: the Example field shows the note buyers read next to the price](../assets/admin_payment_overview_vat_v2_en.png){ class="shadow lightbox" title="Payment modules page in the system administration · 2026.11.30" }

[To the top of the page ^](#payment)

---

## Further information {: #further_information}

[Offer types >](../../../manual_user/learningresources/Offer_Types.md)<br>
[Offer concepts >](../../../manual_user/basic_concepts/Offer_Concepts/index.md)

[To the top of the page ^](#payment)
