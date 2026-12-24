# Password and Authentication {: #password_and_authentication}

System administrators define here how account holders log in to OpenOlat, which rules a password must meet and when it has to be changed. The settings are located in the system administration under:<br>
`Administration > Login > Password and authentication`

Three buttons appear side by side at the top of the page: the segments "Authentication", "Password syntax" and "Password change policies". The active segment is highlighted, and a click on another one switches the view below.

## Authentication [:octicons-tag-16:{ title="from Release 18.1.2 (OO-7418)" }](https://track.frentix.com/issue/OO-7418) {: #tab-authentication}

In the segment "Authentication" you determine how the login page offers the OpenOlat login and with which second factor account holders additionally identify themselves. The segment is divided into the sections "Configuration", "One time code" and "Security levels / Passkey". Every change in this segment takes effect immediately.

![OpenOlat Login as input field, one time code off, passkey on, level 1 for all roles except user managers with level 2](assets/login_password_and_authentication_auth_v5_en.png){ class="shadow lightbox" title="Segment Authentication in the system administration · 2026.12.22" }

### Configuration [:octicons-tag-16:{ title="from Release 18.1.2 (OO-7394)" }](https://track.frentix.com/issue/OO-7394) {: #configuration}

#### OpenOlat Login {: #openolat_login}

With the options "As input field" and "As login button" you define how the login page displays the OpenOlat login. With "As login button", the login page shows a button instead of the input field for the username, which opens the input field.<br>
**Purpose:**<br>
If most persons log in with another login method, choose "As login button". An input field tempts users to enter their (incorrect) username immediately. If all login methods appear side by side as buttons, they choose the right one first.<br>
![Login page with the OpenOlat login as input field, next to it the same page with the button Login with an OpenOlat account above the other login methods](assets/login_password_and_authentication_login_v1_en.png){ class="shadow lightbox" title="OpenOlat login page · 2026.12.07" }

### One time code [:octicons-tag-16:{ title="from Release 21.0 (OO-9509)" }](https://track.frentix.com/issue/OO-9509) {: #one_time_code}

#### Use one time code {: #use_one_time_code}

With the "Use one time code" option, you activate a second factor by e-mail. After entering their username and password, account holders receive an 8-digit confirmation code by e-mail and complete the login with this code on a validation page.<br>
Without an active passkey, the one time code is the second factor for all logins with the OpenOlat password. If Passkey is also activated, the one time code serves as a fallback for account holders without a stored passkey.<br>
A valid e-mail address on the account and a functioning e-mail dispatch configured in OpenOlat are required so that the code can be delivered.

### Security levels / Passkey [:octicons-tag-16:{ title="from Release 18.1 (OO-7180)" }](https://track.frentix.com/issue/OO-7180) {: #security_levels_passkey}

You protect accounts with far-reaching rights better if you require a higher security level for their role. OpenOlat has a three-stage security concept:<br>
**Level 1 - Password**<br>
**Level 2 - Passkey**<br>
**Level 3 - Password & Passkey (2FA)**

A passkey is a digital key that is stored on the person's device and replaces the password, see [Passkey](../../manual_user/login_registration/Passkey.md). 2FA stands for two-factor authentication: the login requires password and passkey.

How account holders change their security level is described on the page [Security Levels](../../manual_user/login_registration/Security_levels.md).

#### Use security levels / Passkey {: #use_security_levels_passkey}

Switching on activates the option for level 2 and 3. Only then does the section show the settings "Increase security level independently" and "Required switch can be skipped", the menu "Set all roles at level…" and the table of roles. Before you switch passkey off again, read [Switch passkey off again](#switch_off_passkey).

#### Increase security level independently {: #increase_security_level_independently}

With the "Users can increase the security level themselves" option, account holders can decide for themselves whether they want to switch to a higher security level. The minimum level of their role remains the lowest level they can choose.

#### Required switch can be skipped {: #required_switch_can_be_skipped}

If a system administrator has increased the security level, the persons concerned will be asked to set up a passkey when they log in. This setting determines how often the persons concerned can skip this prompt: "Never", "5 times", "10 times" or "Unlimited".

#### Set all roles at level… {: #set_all_roles_at_level}

The menu sets all roles of the table to the selected level in one step: "Level 1 - Password", "Level 2 - Passkey" or "Level 3 - Password & Passkey (2FA)". You then adjust individual roles in the table.

#### Role {: #role}

The table lists each role in a row and the three security levels as columns. The selected level defines the minimum requirement for the respective role.

### Switch passkey off again {: #switch_off_passkey}

After switching off, the login page asks for username and password. Accounts with level 2 have no password. This is how all account holders keep their access:

1. In the table under [Role](#role), set the roles concerned to "Level 1 - Password".
2. Leave the option "Users can increase the security level themselves" switched on, see [Increase security level independently](#increase_security_level_independently). Only then does OpenOlat show the button "Change security level" under `Personal menu > Password`.
3. Ask the persons with level 2 to switch to "Level 1 - Password" there. OpenOlat asks for a new password and then removes their passkeys.
4. Switch passkey off. If there are still accounts with level 2, the dialog "Disable passkey" names their number. Clear up these accounts first before you confirm with the button "Disable passkey".

If a person with level 2 no longer has access after switching off, the e-mail from "Forgot password?" refers them to their recovery keys and the support centre. Administrators or user managers then open their account in the user management in the "Password" tab, see [Manage user settings](../usermanagement/Configure_User.md#password). There are three ways there:

* **Create login credentials:** With "Create login credentials" you set a password. Pass it on to the person in a secure way. They change it after logging in under `Personal menu > Password`.
* **Delete passkeys:** In the "Passkeys" section, delete all passkeys of the person. Then send them a link with "Send invitation link to set login credentials", with which they set their password themselves.
* **Switch passkey on temporarily:** The person logs in with their passkey or a recovery key, a replacement key for one-time use, and switches to "Level 1 - Password". You send them a recovery key with "Send recovery key". Then switch passkey off again.

## Password syntax {: #tab-password-syntax}

As a system administrator, you define here which criteria a password must fulfill. The rules apply as soon as you click "Save".

![Minimum length 4 and maximum length 128, at least 1 letter and 1 digit or special sign, forbidden values not ticked](assets/login_password_and_authentication_syntax_v5_en.png){ class="shadow lightbox" title="Segment Password syntax in the system administration · 2026.12.23" }

#### Minimum length {: #minimum_length}

Required field. The smallest number of characters a password must have.

#### Maximum length {: #maximum_length}

Required field. The largest number of characters a password may have.

#### Letters {: #letters}

Defines how many letters a password must contain: "Permitted", "At least 1", "At least 2", "At least 3" or "Forbidden". With "Permitted", letters are optional. If you select "Separate definition of uppercase and lowercase letters" in the same list, the fields "Uppercase letters" and "Lowercase letters" appear with the same values.

#### Digits and special signs {: #digits_and_special_signs}

Defines how many digits or special signs a password must contain, with the same values as for "Letters". If you select "Separate definition of digits and special signs" in the same list, the fields "Digits" and "Special signs" appear.

#### Forbidden values {: #forbidden_values}

OpenOlat rejects a password that contains the ticked value of the account, in upper or lower case: "Username", "Firstname of user" or "Lastname of user".

#### Prevent reuse of previous passwords {: #prevent_reuse_of_previous_passwords}

Defines from how many earlier passwords a new password must differ: "disabled" or "for 1 changes" up to "for 15 changes".

#### Preview {: #preview}

The button opens the "Validation of password syntax" dialog. There you check a sample password with "Validate" against the rules set in the form, also before saving.

## Password change policies [:octicons-tag-16:{ title="from Release 12.4.1 (OO-3417)" }](https://track.frentix.com/issue/OO-3417) {: #tab-password-change-policy}

Here you define how often users have to change their password. The lifetime of the password can be defined for each role. Whether an earlier password can be reused is defined by the "Prevent reuse of previous passwords" field in the segment "Password syntax". With "Save" you apply the policy.

OpenOlat requires a password change from accounts that log in exclusively with the OpenOlat password. Accounts with LDAP, Shibboleth or cloud login and accounts with the role system administrator are exempt, even if a period is entered for this role.

![Validity period 30 minutes, password change on first login off, no period for a new password, also not per role](assets/login_password_and_authentication_pw_change_policies_v5_en.png){ class="shadow lightbox" title="Segment Password change policies in the system administration · 2026.12.22" }

#### Password change validity period in minutes {: #password_change_validity_period}

Required field. Defines for how many minutes the confirmation code remains valid that OpenOlat sends by e-mail in the "Forgot password?" wizard.

#### Change password on first login {: #change_password_on_first_login}

With "On", account holders must change a password that has never been changed since it was created when they log in.

#### Enforce new password after {: #enforce_new_password_after}

The number of days after which account holders must set a new password. If the field remains empty, the password is valid indefinitely. Below it you enter a separate period for individual roles, from "... for authors" to "... for system administrators". If an account has several roles, the shortest period entered applies.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Passkey >](../../manual_user/login_registration/Passkey.md)<br>
[Security Levels >](../../manual_user/login_registration/Security_levels.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)

**Further reading**<br>
[One Time Code >](../../manual_user/login_registration/One_Time_Code.md)<br>
[Login: Overview >](Login/index.md)<br>
[Email Settings >](E-Mail_Settings.md)

[To the top of the page ^](#password_and_authentication)
