# Self-registration {: #self-registration}

With self-registration, persons create their account themselves on the login page. System administrators define whether and how this is possible in the system administration, under:<br>
`Administration > Login > Self-registration`

Three buttons appear side by side at the top of the page: the segments "Configuration", "Account Settings" and "External Embed". The active segment is highlighted, and a click on another one switches the view below.

## Configuration [:octicons-tag-16:{ title="from Release 20.0 (OO-8342)" }](https://track.frentix.com/issue/OO-8342) {: #tab_configuration}

In the segment "Configuration" you switch self-registration on and determine who may register and which steps the registration includes.

![Self-registration switched on and shown on the login page, e-mail validation and domains controlled by the organisation module](assets/login_self_registration_tab1_v2_en.png){ class="shadow lightbox" title="Segment Configuration of the self-registration in the system administration · 2026.10.31" }


### Section "Configuration"

With the switch "Activate self-registration" you allow self-registration. When it is switched on, the page additionally shows the sections "Self-registration" and "Domain limitation".

If the instance requires the minimum level "Level 2 - Passkey" for the role user, persons create a passkey instead of a password during self-registration, see [Password and Authentication](Login_Password_and_Authentication.md#use_security_levels_passkey).


### Section "Self-registration"

#### Display on login page {: #show_on_login_page }

If the option is ticked, the login page shows the link "Register here". Without the option, persons reach self-registration for example through an offer in the catalog or through the [Code for registration](#registration_code).


#### Step Account verification {: #account_check_step }

Anyone who already has an OpenOlat account should be able to continue using it instead of creating a second one. With "Ask for existing Accounts in registration process", OpenOlat shows the question "Have you already used our products?" in an additional step. Anyone who chooses "Yes, I have used them before" reaches the support through a form, and the support matches the details with the existing account. [:octicons-tag-16:{ title="from Release 20.0 (OO-8243)" }](https://track.frentix.com/issue/OO-8243)

#### Step E-mail validation {: #email_validation_step }

If the step is ticked, OpenOlat sends a confirmation code to the e-mail address entered during self-registration. With this code, the person continues the registration. If the e-mail domain mapping is switched on in the [Module Organisations](Modules_Organisations.md), the step is always switched on, and the option shows "Controlled by the organization module".


### Section "Domain limitation" [:octicons-tag-16:{ title="from Release 8.1.1 (OO-226)" }](https://track.frentix.com/issue/OO-226)

If only persons with an e-mail address of your organisation should register, switch on "Domain restriction" and enter the permitted domains in the "List of domains". If the e-mail domain mapping is switched on in the Module Organisations, you edit the domains there, see [Module Organisations](Modules_Organisations.md). Instead of the switch and the list of domains, the section then shows the link "Jump to organisation module" and a table with the domains of each organisation.


### Section "Validity period of the login data"

Here you limit how long confirmation codes and invitation links are valid:

* "Validity period in minutes (GUI)": applies to the confirmation code that OpenOlat sends by e-mail during self-registration.
* "Validity period in hours (REST)": applies to the invitation link to set login credentials that administrators, user managers and role managers send in the user management in the "Password" tab, see [Manage user settings](../usermanagement/Configure_User.md). The value also applies to registrations and password changes via the REST interface.

After expiry, the person needs a new code or a new link. [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9139)" }](https://track.frentix.com/issue/OO-9139)


[To the top of the page ^](#self-registration)

---

## Account Settings {: #tab_account_settings}

In the segment "Account Settings" you determine how OpenOlat creates a new account from self-registration, for example with which organisation, which status and which courses.

![Home organisation controlled by the organisation module, five empty conditions for pending accounts, empty course list with warning, default value selfreg for a user property](assets/login_self_registration_tab2_v2_en.png){ class="shadow lightbox" title="Segment Account Settings of the self-registration in the system administration · 2026.10.31" }


### Section "Account configuration"

OpenOlat applies what is entered here to every new account from self-registration:

#### "User home organisation" {: #home_organisation }

OpenOlat automatically assigns new users to the organisation specified here. You assign further organisations later in the user management.<br>
If the e-mail domain mapping is switched on in the [Module Organisations](Modules_Organisations.md), the field shows "Controlled by the organization module". OpenOlat then assigns the person to the organisation whose e-mail domain matches their address. If several organisations match, the person selects one of them during registration.

#### Account status {: #account_status }

**Active:** After self-registration, OpenOlat is immediately available.<br>
**Pending:** An administrator or user manager still activates the account after self-registration.<br>
**Pending if one of the following user properties matches:** If one of the conditions applies, the account receives the status "Pending", otherwise "Active". You define up to five conditions, each with "User property name" and "User property value". The user property of the new person must have exactly this value, in upper or lower case. For "E-mail" and "Institutional e-mail", it is enough if the address contains the value. With "E-mail" and the value `example.com`, for example, you check all accounts of this domain before activating them.

#### Pending user creation notification mail {: #pending_account_notification }

So that accounts with the status "Pending" are checked and activated quickly, enter the e-mail address of a responsible person here, preferably an administrator or user manager.

#### Book in courses {: #book_into_courses }

If the option is switched on, OpenOlat automatically makes the persons who register themselves members of the courses in the "Course list".

#### Course list {: #course_list }

With "Select courses" you add courses to the list, with "Remove" you take a course out. The list applies to the option "Book in courses". The prerequisite is the offer type "Automatic booking" in the Core configuration under [Access control](Core_functions/index.md#access_control). If it is switched off, the course list shows a warning.

#### Account expiration in days {: #account_expiration_days }

The number of days after which an account from self-registration expires. OpenOlat enters the date in the new account as "Account expiration", see [Manage user settings](../usermanagement/Configure_User.md#account_expiration). If the field remains empty, the account is valid indefinitely.


### Section "Account attributes" [:octicons-tag-16:{ title="from Release 8.1.2 (OO-261)" }](https://track.frentix.com/issue/OO-261)

After self-registration, OpenOlat assigns a default value to an account attribute if you wish. This lets you easily identify self-registered users and distinguish them from LDAP users, for example.

#### Activate user property mapping {: #enable_default_value }

If the option is switched on, OpenOlat automatically assigns the specified default value to the selected user property.

#### User property name {: #account_attribute }

User property that receives the default value.

#### User property value {: #default_value }

Value that OpenOlat assigns to the selected user property during self-registration.

[To the top of the page ^](#self-registration)

---

## External Embed {: #tab_external_integration}

If you want to invite specific persons to self-registration, you find the address for this in the segment "External Embed".

![Address for direct self-registration in the Code for registration field, with buttons to copy it and for a QR code](assets/login_self_registration_tab3_v2_en.png){ class="shadow lightbox" title="Segment External Embed of the self-registration in the system administration · 2026.10.31" }

### Section "External Embed"

#### Code for registration {: #registration_code }

With the address provided here, persons open self-registration directly, for example from a website or an e-mail. With the first icon behind the address ("Copy to clipboard") you copy it, with the second one ("Show QR code") you show it as a QR code. With "Download PNG" you save the QR code as an image, for example for a notice. More on this under [Copy links and pass them on as a QR code](../../manual_user/basic_concepts/Navigation.md#url_field). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982)<br>
Use case:<br>
If the option "Display on login page" is switched off, you invite persons to self-registration with this address.

!!! info "frentix customers"

    The field appears as long as the link to self-registration is switched on in the server configuration, the configuration file of the installation. This is the default. For frentix customers, their customer advisor at frentix takes care of changes to the server configuration.

[To the top of the page ^](#self-registration)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Password and Authentication >](Login_Password_and_Authentication.md)<br>
[Module Organisations >](Modules_Organisations.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[Core configuration: Overview >](Core_functions/index.md)<br>
[Navigation >](../../manual_user/basic_concepts/Navigation.md)

**Further reading**<br>
[Login: Overview >](Login/index.md)<br>
[Login Page >](../../manual_user/login_registration/Login_Page.md)

[To the top of the page ^](#self-registration)


