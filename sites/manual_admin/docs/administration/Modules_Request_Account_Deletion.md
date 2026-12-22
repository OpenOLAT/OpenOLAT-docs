# Module Request account deletion {: #request_account_deletion}

## Profile

Name | Request account deletion
---------|----------
Available since | Release 13.2 (OO-3520)
Default setting | disabled
Controls | The button "Ask to delete your account" in the [tab "Terms of use"](../../manual_user/personal_menu/Settings.md#tab_terms_of_use) of the personal settings and the question about deleting the data if a person does not accept the terms of use
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Request account deletion" module for? {: #purpose}

If users are to be able to request the deletion of their own account, you allow this here. As a system administrator, you find the settings in the system administration under:<br>
`Administration > Modules > Request account deletion`

In the section "Request user account deletion", you select with "Allow request to delete user account" when users can request the deletion of their account:<br>
**Anytime**: The tab "Terms of use" of the personal settings shows the button "Ask to delete your account".<br>
**If the user doesn't accept the disclaimers**: If a person does not accept the terms of use, OpenOlat asks whether their data is to be deleted. If they confirm the deletion, there are two cases: If they have logged in before, OpenOlat opens the form for the request. If they are logging in for the first time, OpenOlat deletes their account at once and without any further message. A later login attempt ends with "Username or password wrong".

By default, OpenOlat shows the dialog "Terms of use" to all users at their first login ([Terms of use of the OpenOlat platform](../../manual_user/basic_concepts/Terms_Of_Use.md#terms_of_use_platform)). You adapt its text with the [language adaptation tool](Customizing_Language_Adaption_Tool.md).

The module is switched on as soon as at least one of the two options is selected. After a new installation, none is selected, so the module is switched off. If an option is selected, the field "E-mail for requests" is mandatory. The person sends their request to this address with a pre-filled form.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Personal Configuration: Settings >](../../manual_user/personal_menu/Settings.md)

**Further reading**<br>
[Data protection >](../usermanagement/Data_protection.md)<br>
[Delete user >](../usermanagement/Delete_User.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#request_account_deletion)
