# PayPal Configuration {: #PayPal}

With the PayPal payment module, authors offer courses and groups for a fee. Buyers pay via their PayPal account or by credit card. For the credit card, they do not need a PayPal account of their own if the option "PayPal Smart Buttons" is selected in the configuration (step 4 under ["In OpenOlat"](#paypal_in_openolat)). System administrators store the PayPal account details that OpenOlat uses for all payments in the system administration under:<br>
`Administration > Payment modules > PayPal`

There, two buttons appear side by side above the view: the segments "Account" and "Transactions". The active segment is highlighted, and a click on the other one switches the view below. Under "Account" you enter the account details, under "Transactions" you [check the payments](#transactions).

To accept payments via PayPal, your organisation needs a PayPal business account. You can create such an account at PayPal at no cost. In this account you then create API credentials: the access data with which OpenOlat initiates payments at PayPal on behalf of your organisation. They consist of the "Client ID" and the "Client secret" (key). You enter both values in the PayPal configuration of OpenOlat so that OpenOlat processes the buyers' payments to your organisation's account. The steps are described below.

## Usage in courses and groups [:octicons-tag-16:{ title="from Release 14.1 (OO-4203)" }](https://track.frentix.com/issue/OO-4203) {: #usage_courses_groups}

If participants should only use a course or a group after payment, authors set up an offer with the offer type "PayPal Checkout" there. This offer type is available as soon as PayPal is enabled: in the form "Configure PayPal Checkout" with the checkbox "On" next to "Enable PayPal" (step 3 under ["In OpenOlat"](#paypal_in_openolat)) or in the [Access control](Core_functions/index.md#access_control) of the Core configuration under "Available offer types". Both checkboxes switch the same setting. For a course, authors find the offers under:<br>
`Course > Administration > Settings > Tab "Share"`<br>
For a group, they are under:<br>
`Group > Administration > Tab "Share"`<br>
You will find more information under [Access configuration](../../manual_user/learningresources/Access_configuration.md).

!!! info "Important"
    Depending on the currency, the country and the amount, PayPal charges a transaction fee. It is about 5 % of the amount. PayPal deducts it from the amount your organisation receives.

[To the top of the page ^](#PayPal)

---

## Create the API Credentials

For OpenOlat to process payments to your account, you first set up the connection in your PayPal business account and then enter the two values from it in OpenOlat.

### In the PayPal business account {: #paypal_in_business_account}

The following steps are meant for orientation. A step-by-step guide may be available in the PayPal help.

1. Log in to your PayPal business account.
2. Set up online payments in your business account.
3. Obtain API credentials.
4. Save the Client ID and the Client secret.
5. Make sure the correct currency is set.

Tips on the settings at PayPal:

* "Allow incoming payments in another currency and convert to Swiss francs"
* "Avoid duplicate payments"

### In OpenOlat {: #paypal_in_openolat}

1. Log in to OpenOlat with an account that has the system administrator role and click "Administration" in the main navigation.
2. Click on "Payment modules" in the navigation on the left, then on "PayPal". The segment "Account" with the "Configure PayPal Checkout" form is open.
3. Tick "On" next to "Enable PayPal". The form then shows the other fields.
4. Select the option "PayPal Smart Buttons" for "Integration". Only with this option can buyers pay by credit card without opening a PayPal account.
5. Select the "Currency" and then enter the "Client ID" and the "Client secret" (key) that you saved earlier.
6. Click "Save".

![Configure PayPal Checkout form with the currency, Client ID and Client secret framed: this is where you enter and save the two values from your PayPal business account](assets/payment_paypal_checkout_config_v1_en.png){ class="shadow lightbox" title="Configure PayPal Checkout form in the segment Account · 2026.11.02" }

### Further settings in the form {: #further_settings}

Two further fields in the form "Configure PayPal Checkout" of the system administration are optional. With them you define when buyers get access and for which country PayPal shows the payment:

* **Pending transactions**: PayPal reports some payments as pending at first, for example because PayPal is still checking them. With the checkbox "Accept per default (booking to course will be completed)", buyers get access to the course or group already in this state. Without the checkbox, they get access only when PayPal completes the payment. Until PayPal completes the payment, the buyer's booking order has the status "Accepted but pending" if the checkbox is ticked, otherwise "Pending", see [Offer types: Status of booking orders](../../manual_user/learningresources/Offer_Types.md#order_status). If a payment is cancelled in PayPal later, the membership remains. You end it in the members management of the course or in the "Members" tab of the group.
* **Preselected countries**: With "PayPal Smart Buttons", PayPal shows the payment in one language and for one country, for example German for Switzerland. OpenOlat takes the language from the buyer's language setting. OpenOlat takes the country from this list: the first country that matches the language. If the language setting already names a country, as with Portuguese for Brazil, that country applies. If the list is empty or no country matches, OpenOlat derives the country from the language. [:octicons-tag-16:{ title="from Release 15.3.8 (OO-5200)" }](https://track.frentix.com/issue/OO-5200)

Below the form is the section "Additional PayPal-related settings". Next to "VAT", the link "Payment modules" leads to the VAT information that applies to all payment modules, see [Payment modules: VAT](Payment_modules/index.md#payment_VAT).

[To the top of the page ^](#PayPal)

---

## Check transactions {: #transactions}

Whether a payment has arrived at PayPal and which booking order in OpenOlat belongs to it, you see in the segment "Transactions":<br>
`Administration > Payment modules > PayPal > Segment "Transactions"`

For each transaction, the table shows the "Status", the "Date", the "PayPal order ID", the "Price (PayPal)", the "OpenOlat order ID" and the "OpenOlat status". "Status" is the state of the payment at PayPal, "OpenOlat status" the state of the transaction in OpenOlat. The "OpenOlat order ID" is the booking number of the booking order. In addition, it shows the name, address and mobile phone number of the booking person, also in the export of the table, for example for accounting. [:octicons-tag-16:{ title="from Release 20.1.8 (OO-8970)" }](https://track.frentix.com/issue/OO-8970)

With the filters above the table, you narrow the list down by status, for example to "Error" or "Canceled". The search finds individual transactions. A click on the PayPal order ID or the OpenOlat order ID opens the details of the transaction, including "Buyer", "Capture ID" and "Invoice ID". PayPal keeps the payment under the Capture ID and the Invoice ID, so you can find it again in your PayPal account.

[To the top of the page ^](#PayPal)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Core configuration: Overview >](Core_functions/index.md)<br>
[Access configuration >](../../manual_user/learningresources/Access_configuration.md)<br>
[Offer types >](../../manual_user/learningresources/Offer_Types.md)<br>
[Payment modules: Overview >](Payment_modules/index.md)

**Further reading**<br>
[Offer concepts >](../../manual_user/basic_concepts/Offer_Concepts/index.md)<br>
[Payment modules: Invoice >](Payment_Invoice.md)

[To the top of the page ^](#PayPal)