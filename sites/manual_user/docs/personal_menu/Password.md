# Personal Configuration: Password {: #personal_configuration_password}

![Entry Password in the section Configuration of the personal menu, below the entries Profile and System settings](assets/pers_menu_password_v1_de.png){ class="aside-right lightbox"}

## Profile

Name | Password
---------|----------
Icon | :o_icon_o_icon_password:
Available since | Release 7.1 or earlier
Functional group | Configuration
Purpose | Change your OpenOlat password and manage your API keys for the REST API
Specialty / Note | For accounts whose password OpenOlat manages itself; also available to invited external persons

If your account is not controlled by an external user management system (see [Login Concept](../login_registration/Login_Concept.md)), you can change your password in the personal menu, section "Configuration". Enter your old OpenOlat password and then the new password twice. OpenOlat displays the criteria the new password must meet above the input fields.

![Current security level with button Change security level, criteria for the new password and the fields for the old, new and confirmed password](assets/Passwort_20_en.png){ class="shadow lightbox" title="Password page in the personal menu" }

* System administrators can force the renewal of the password at certain intervals.
* When assigning a new password, make sure not to use the old password again.
* The use of previous passwords can be prevented by system administrators.
* If you have forgotten your password, you can request a new one on the [login page](../login_registration/Login_Page.md) via "Forgot password?". OpenOlat sends you an 8-digit validation code by e-mail. [:octicons-tag-16:{ title="from Release 20.0 (OO-8189)" }](https://track.frentix.com/issue/OO-8189)
* If SMS authentication is possible in your system and you have stored a mobile phone number, the validation code can also be sent by SMS.
* If enabled by the system administrators, you can also change your [security level](../login_registration/Security_levels.md) yourself with "Change security level".


## API keys [:octicons-tag-16:{ title="from Release 18.1.0 (OO-7290)" }](https://track.frentix.com/issue/OO-7290) {: #api_keys}

With an API key, a program that you use yourself accesses OpenOlat with your account via the [REST API](../../manual_admin/administration/REST_API.md). You see the section "API-Keys" on this page if the system administrators have switched on the REST API and allowed users to generate API keys.

1. Click "Add API-Key".
2. The dialog "API-Key for REST API access" shows the "Client ID" and the "Client secret". Copy both and store them in a safe place. OpenOlat shows the client secret only this once.
3. Click "Save API-Key".

The table lists your API keys with "Client ID", "Created" and "Client Secret", which appears as `***`. With "Delete" you remove an API key. Programs that use it lose their access afterwards.

Above the table is the note "Fair use" [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912): Access through the REST API belongs to your personal account and counts like a login to OpenOlat. Automated mass queries, continuous polling in the background and passing an API key to other persons or systems are not permitted. OpenOlat limits the number of requests per minute, and the terms of use of your organisation apply.

For an AI client such as Claude Code, you create an MCP token instead of an API key in the [Settings in the segment "MCP"](Settings.md#tab_mcp).


## Further information {: #further_information}

[Login Concept >](../login_registration/Login_Concept.md)<br>
[Login Page >](../login_registration/Login_Page.md)<br>
[Security Levels >](../login_registration/Security_levels.md)<br>
[Password (login and registration) >](../login_registration/Password.md)<br>
[Passkey >](../login_registration/Passkey.md)<br>
[REST API >](../../manual_admin/administration/REST_API.md)<br>
[Personal Configuration: Settings >](Settings.md)

[To the top of the page ^](#personal_configuration_password)
