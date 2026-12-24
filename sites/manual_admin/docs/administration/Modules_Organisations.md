# Module Organisations {: #organisations}

## Profile

Name | Organisations
---------|----------
Available since | Release 13.0 (OO-3297)
Default setting | enabled
Controls | Organisations and the roles that are limited to one organisation: [Organisation roles](../../manual_user/basic_concepts/Roles/index.md#org)

## What is the "Organisations" module for? {: #purpose}

With the "Organisations" module, you map the company structure in organisations. Roles, rights and the visibility of courses and content can then depend on the organisation an account belongs to.

System administrators find the module in the system administration and switch it on or off there with "Enable organisations":<br>
`Administration > Modules > Organisations`

When the module is switched on, three buttons appear side by side above the view: the segments "Configuration", "Organisations structures" and "Organisations types". A fourth one, "E-mail domains mappings", is added when you switch on the e-mail domain mapping. The active segment is highlighted, and a click on another one switches the view below. When you open a single organisation, its details and assignments are also divided into segments, for example "Metadata" and "User management".

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of the activation.

## Configuration {: #tab_configuration}

In the segment "Configuration" in the system administration, you switch on the module and the additional functions your organisation needs:<br>
`Administration > Modules > Organisations > Segment "Configuration"`

The segment contains

* the activation of the Organisations module
* the activation of the e-mail domain mapping (only visible if the Organisations module is activated)
* the activation of the folder for legal documents (only visible if the Organisations module is activated)
* the activation of the [customer number](#customer_number) (only visible if the Organisations module is activated)
* the "Status" section, which names the default organisation and warns if global roles (System administrator, Group manager, Question bank manager) are assigned outside the default organisation or if several organisations have the identifier "default-org". You move the roles there with the button "Move roles into default organisation".

The e-mail domain mapping determines into which organisation an account goes that a person creates themselves. If it is switched on, self-registration only accepts e-mail addresses whose domain is stored as an active [e-mail domain mapping](#tab_mail_domain_assignment) of an organisation. OpenOlat assigns the new account to this organisation. If several organisations match, the person selects one of them during registration. OpenOlat checks the domain in the same way when a person creates their account in the registration dialog at the first login via an identity provider such as Microsoft 365. If a person changes their e-mail address, their account can move to another organisation. If you create, import or assign accounts yourself, OpenOlat only warns, see [Where the mapping takes effect](#mail_domain_effect).

### Customer number [:octicons-tag-16:{ title="from Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"} {: #customer_number}

If your organisation invoices courses, the customer number links each booking to the person or organisation that your accounting keeps for it. The customer number is the number under which the accounting keeps a person or an organisation. If it is included in the export of the booking orders, the accounting assigns each booking to the right account without looking it up.

You switch on the customer number in the system administration in the "Customer number" section with the "Enable customer number" toggle:<br>
`Administration > Modules > Organisations > Segment "Configuration"`

The section only appears once the Organisations module is switched on. By default, the toggle is off.

![Customer number section highlighted, Enable customer number toggle switched on, between Legal documents and Status](assets/organisations_tab_config_v3_en.png){ class="shadow lightbox" title="Segment Configuration of the Organisations module · 2026.10.02" }

If the toggle is on, the "Customer number" field is available in three places:

* in the "User profile" tab of an account in User management, see [Manage user settings](../usermanagement/Configure_User.md#profile)
* in the segment [Metadata](#edit_metadata) of an organisation
* in a [billing address](#edit_billing_adresses) of an organisation

The field is optional and accepts any text. You display the numbers of the organisations in the segment [Organisations structures](#tab_structure) as the "Customer number" column with "Displayed columns". In the Course Planner, OpenOlat shows the number of a person in the [member list of an implementation](../../manual_user/area_modules/Course_Planner_Implementations/Members.md#tab_members) and the number of a billing address in the billing address of a booking order. The [Booking orders report](../../manual_user/area_modules/Reports_BookingOrders.md) contains three additional columns: the customer number of the person, that of the billing address and that of the organisation to which the billing address belongs. How the three numbers are labelled in tables, billing address and export is described in [Implementations: Three customer numbers](../../manual_user/area_modules/Course_Planner_Implementations/Members.md#customer_numbers).

If you switch the customer number off again, the field disappears from all forms, displays and exports. The recorded numbers remain stored and appear again as soon as you switch the customer number back on.

[To the top of the page ^](#organisations)

---

## Organisations structures {: #tab_structure}

In the segment "Organisations structures", you see all organisations with their sub-organisations as a tree structure. Here you create organisations, move them and open an organisation to edit its details and assignments.

### Creating and editing organisations [:octicons-tag-16:{ title="from Release 13.0 (OO-3298)" }](https://track.frentix.com/issue/OO-3298){:target="_blank"} {: #create_and_edit}

!!! info "frentix customers"
    An organisation cannot be moved directly into an organisation that is above it in the tree structure. For frentix customers, their customer advisor at frentix takes care of the change.

You create a new organisation with the "Create new organisation" button at the top right, and a sub-organisation by clicking the three dots of the parent organisation and "Add new organisation under this one". Both dialogs contain the same fields as the segment [Metadata](#edit_metadata).

![Tree structure of the organisations, in the three-dot menu the entries Move organisation and Add new organisation under this one](assets/organisations_tab_structure_v3_en.png){ class="shadow lightbox" title="Segment Organisations structures of the Organisations module · 2026.11.18" }

If the [customer number](#customer_number) is switched on, you show the "Customer number" column in the list of organisations via "Displayed columns". It is hidden by default.

To move an existing organisation, click the three dots and "Move organisation". Beforehand, note down the rights that you have set in it for [line managers](#edit_linemanager) and [education managers](#edit_education_manager): OpenOlat resets them during the move, and you set them again afterwards. In the window, select the organisation under which it is to be placed in future and confirm with "Move organisation". Its sub-organisations move along.

* **Target organisations**: The window offers the organisations under which the [organisation type](#tab_types) of the moved organisation is allowed.
* **Inherited roles**: Roles that the organisation inherited from its previous parent organisation are dropped; the inherited roles of the new parent organisation are added.
* **Locked move**: If "Move organisation" is missing under the three dots, moving is locked: always for the [default organisation](#edit_metadata), and for other organisations by an external system that manages the organisation.

!!! info "Moving upwards takes two steps"

    If an organisation is to go below an organisation that is above it in the tree structure, first move it into another branch of the tree structure, outside the target organisation, and from there into the target organisation. If you move it directly, OpenOlat reports "An organisation cannot be moved into a parent or sub-organisation of itself."

Select an organisation in the tree structure, or click "Edit" under its three dots, to adjust or supplement its metadata and other assignments.

You find the segment "Legal documents" in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "Legal documents"`<br>
If the folder is activated under `Administration > Modules > Organisations > Segment "Configuration"`, OpenOlat shows this segment for every organisation. The administrative roles of an organisation, except authors, can also open the folder in the [File Hub](../../manual_user/personal_menu/File_Hub.md) under "Legal documents". Administrators of the organisation can store documents on organisation-specific matters there. The other administrative roles only have read access. [:octicons-tag-16:{ title="from Release 20.0 (OO-8233)" }](https://track.frentix.com/issue/OO-8233){:target="_blank"}

![Empty Legal documents folder of a sub-organisation with the Upload files button](assets/organisations_tab_structure_legal_documents_v1_en.png){ class="shadow lightbox" title="Segment Legal documents of an organisation · 2026.11.18" }

### Metadata {: #edit_metadata}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "Metadata"`

In the segment "Metadata", you maintain the details by which an organisation is recognized in OpenOlat. In addition to the identifier and the name, you enter a location and a description. If the [customer number](#customer_number) is switched on, the additional field "Customer number" appears between location and description. OpenOlat displays two keys for information only: the ID, a number that OpenOlat assigns itself, and the External ID. In addition, you assign the organisation type here, as defined in the segment [Organisations types](#tab_types). Which types are available depends on the type of the parent organisation. Every organisation has at most one parent organisation.

People see the name in the tree structure and in every list in which an organisation can be selected. The identifier is the short code by which other systems find the organisation, for example the [import in the Course Planner](../../manual_user/area_modules/Course_Planner_Import_Export/index.md) or the [REST API](REST_API.md); in the list of the segment "Organisations structures", it appears in the "Org. ID" column. Assign each identifier only once, so that the import in the Course Planner finds the organisation.

If your organisation structure comes from another system, the External ID contains the key of the organisation in that system. The other system sets it via the REST API and finds the organisation again by it, even if the name or identifier changes. If your OpenOlat synchronizes the organisations with [LDAP](Login_LDAP.md) groups, the synchronization enters the name of the group for an organisation without an External ID.

For organisations that system administrators created themselves, the identifier and name can be changed at any time. If an external system manages the organisation, the two fields are locked and therefore greyed out. Via the [REST API](REST_API.md), such a system can also set the customer number of an organisation and lock the field in doing so.

On its first start, OpenOlat creates the default organisation with the name "OpenOLAT" and the identifier "default-org". OpenOlat recognizes it by this identifier, so its "Identifier" field is always locked. System administrators can change the name in the segment "Metadata" at any time, for example to the name of their own organisation. Courses, learning resources and roles keep their assignment. The default organisation permanently stays in its place in the tree structure. The image shows it with the name and the identifier from the first start.

![Marked field Identifier with the greyed-out value default-org, below it the fields Name, Organisation type, Location, Customer number and Description](assets/organisations_edit_tab_metadata_v2_en.png){ class="shadow lightbox" title="Segment Metadata of the default organisation · 2026.12.24" }

!!! note "Note"

    If your OpenOlat synchronizes the organisations with LDAP groups, it assigns each LDAP group the organisation whose identifier, name or External ID matches the name of the group. Upper and lower case do not matter. For this reason, do not choose a name for the default organisation that an LDAP group also has. Otherwise LDAP manages the members of the default organisation.

### User management [:octicons-tag-16:{ title="from Release 13.0 (OO-3299)" }](https://track.frentix.com/issue/OO-3299){:target="_blank"} {: #edit_account_managment}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "User management"`

![Open Add user menu with the roles from System administrator to User, next to it the users of the organisation with their role](assets/organisations_edit_tab_account_management_v2_en.png){ class="shadow lightbox" title="Segment User management of an organisation · 2026.11.18" }

In the segment "User management", you define who has which role in this organisation. The list shows the accounts of the organisation with their role. If a person has several roles, they appear in a separate row for each role. You also assign the roles of a single account in User management, see [Assign roles](../usermanagement/Assign_roles.md).

With "Add user", you first select the role. In the "Add user as" dialog, you then search for the accounts and add one or several of them. To withdraw a role again, select the rows and click "Remove". If a person is not a user in any other organisation, they keep the role User here, so that they remain assigned to an organisation. If an external system manages the members of the organisation, you maintain the roles there; both buttons are then hidden.

The icon in the "Inherited" column shows as a tooltip where a role applies: "Roles of this organisation", "Role propagated on the organisation under this one" or "Roles inherited from the organisations above". When you add an account, OpenOlat sets this itself. The role User only applies in this organisation, all other roles in the "Add user" menu also apply in the sub-organisations.

### Learning resources {: #edit_learning_resources}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "Learning resources"`

![List of the courses directly assigned to the organisation, above it the "Add courses" button](assets/organisations_edit_tab_learning_resources_v2_en.png){ class="shadow lightbox" title="Segment Learning resources of an organisation · 2026.11.18" }

In the segment "Learning resources", you see which learning resources are directly assigned to the organisation, and you adjust this assignment. You find the learning resources of a sub-organisation in its own segment "Learning resources".

With "Add courses", you open a dialog in which you find the courses via segments:

* **"My entries"** (preselected): the courses of which you are an owner
* **"All entries"**: additionally the courses of the organisations in which you are an administrator
* **"Search"** and **"Admin. search"**: one search form each for further courses. "Admin. search" is visible to administrators and to group managers with the required rights.

Select the courses and assign them to the organisation with "Add courses". To remove learning resources again, select the rows in the list and click "Remove". OpenOlat asks for confirmation in the dialog "Remove learning resources" before it removes the assignment.

"Add courses" only finds courses. You assign tests, videos and other learning resources to an organisation in the Administrative access of the learning resource, described under [Course settings - Tab Share](../../manual_user/learningresources/Course_Settings_Share/index.md#section_share). For several learning resources at once, use the [bulk action in Authoring](../../manual_user/area_modules/Authoring_BulkActions.md#bulk_administrative_access).

!!! warning "Warning"

    If you want to move a course to another organisation, first click "Add courses" in the new organisation. Only then remove the course from the previous organisation with "Remove". In the reverse order, the course can be left without an organisation, because OpenOlat does not check when removing it whether it is still assigned to another one.

You assign educational products to an organisation in the Course Planner, at the respective [implementation](../../manual_user/area_modules/Course_Planner_Implementations/index.md).

### Line managers [:octicons-tag-16:{ title="from Release 15.3 (OO-4915)" }](https://track.frentix.com/issue/OO-4915){:target="_blank"} {: #edit_linemanager}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "Line managers"`

![List of the rights for line managers from View courses and CPL products to View "Reset password" action, all still off, indented rights locked](assets/organisations_edit_tab_line_management_v3_en.png){ class="shadow lightbox" title="Segment Line managers of an organisation · 2026.12.24" }

Line managers see the learning progress of their staff in Coaching. In this segment, you use the rights to define which information and actions are available to them. The rights apply to an organisation at the top level of the tree structure and to all its sub-organisations. OpenOlat therefore only shows the segment for organisations at the top level.

### The rights in detail [:octicons-tag-16:{ title="from Release 21.1 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"} {: #rights_linemanager}

By default, no right is set. You can only set an indented right once the right above it is set; if you remove the upper right, OpenOlat also removes the indented ones. If a right is not set, the corresponding tab or button is missing completely in Coaching. What the tabs for line managers look like is shown in [Coaching - People: Person detail view](../../manual_user/area_modules/Coaching_People/Person_Detail_View.md#person_detail_view_tabs).

* **View courses and CPL products**: The tab "Courses" appears in the detail view of a person.
    * **View course progress and status**: The people list and the tab "Courses" additionally show progress and success status.
    * **View events and absences**: The tab "Events & Absences" appears if the module "Events and absences" is also switched on.
        * **Absence report**: The reports of the category "Absences" are available under `Coaching > Reports`.
    * **View evidence of achievement**: The tabs "Efficiency statements" and "Certificates" appear.
        * **Upload external certificates**: In the tab "Certificates", line managers can upload external certificates for the person.
* **View badges**: The tab "Badges" appears.
* **View credit points**: The tab "Credit points" appears, with the credit point balance and the transactions of the person, read-only. The right only takes effect if the [credit points module](e-Assessment_Credit_Points.md) is also switched on.
* **View bookings**: The tab "Bookings" appears if the module Catalog is also switched on.
    * **Pending course booking orders**: Line managers see pending memberships of the person and can accept or decline them. This applies to memberships from a booking via an offer with the option "With confirmation", see [Coaching - Pending memberships](../../manual_user/area_modules/Coaching_Pending_Memberships.md#linemanager_educationmanager_confirm_membership).
    * **Booking orders report**: The reports of the category "Booking orders" are available under `Coaching > Reports`.
    * **Create booking on behalf of**: The button "Book on behalf of" appears.
* **View groups**: The tab "Groups" appears.
* **View course calendar**: The tab "Calendar" appears.
* **View profile**: The tab "Profile" appears, read-only.
    * **Edit profile**: In the tab "Profile", line managers can edit the details of the person.
        * **Create accounts**: The button "Create account" appears in the people list.
        * **Edit administrative properties**: The tab "Profile" additionally shows the user properties that are marked with "Admin only" in the configuration of the user properties.
    * **Pending account activation**: The button "Activate pending accounts" appears in the people list as soon as there are pending accounts, see [Coaching - People: Line managers and education managers](../../manual_user/area_modules/Coaching_People/Line_Managers.md#linemanager_educationmanager_activate_accounts).
    * **Deactivate accounts**: The tab "Account" appears, in which the status of the account can be changed.
* **View "Contact" action**: "Contact" appears in the menu "More actions" of the detail view.
* **View "Reset password" action**: "Reset password" appears in the menu "More actions", except for people with the role author or a higher role.

People with an [own role](../../manual_user/basic_concepts/Assign_Roles.md#role_assignment_relations) receive the same rights via the role, not via the organisation.

### Education managers [:octicons-tag-16:{ title="from Release 20.0 (OO-7839)" }](https://track.frentix.com/issue/OO-7839){:target="_blank"} {: #edit_education_manager}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "Education managers"`

![The same list of rights for education managers, here all set except Absence report and View credit points](assets/organisations_edit_tab_education_manager_v2_en.png){ class="shadow lightbox" title="Segment Education managers of an organisation · 2026.10.26" }

Education managers see the same overview in Coaching as line managers and additionally take on administrative tasks. In this segment, you use the rights to define which information and actions are available to them. As with line managers, the rights apply to an organisation at the top level and to all its sub-organisations, and OpenOlat only shows the segment for organisations at the top level. It offers the same rights with the same effect as the segment "Line managers", described under [The rights in detail](#rights_linemanager). You set them separately for education managers.

### Billing addresses [:octicons-tag-16:{ title="from Release 20.0 (OO-8212)" }](https://track.frentix.com/issue/OO-8212){:target="_blank"} {: #edit_billing_adresses}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "Billing addresses"`

When a person books an offer with invoice, they select a billing address of their organisation instead of entering the address themselves. You store these billing addresses here for each organisation with "Create". The form opens in the "Edit billing address" dialog, also when you create a new address. The person can choose from the active billing addresses of the organisations in which they are a user.

The segment only appears if the offer type "Invoice" is enabled. You select it in the system administration under "Available offer types":<br>
`Administration > Core configuration > Access control`, see [Core configuration](Core_functions/index.md).

A billing address consists of the fields "Identifier", "Name / Company", "Addition / Department", "Address line 1" to "Address line 4", "P.O. box", "Region", "ZIP", "City" and "Country". Mandatory fields are "Identifier", "Name / Company", "Address line 1", "City" and "Country".

If the [customer number](#customer_number) is switched on, every billing address that you store here has the additional field "Customer number", directly below "Identifier". If a number is recorded, it appears as the first line of the billing address, labelled "Cust. no.:", wherever OpenOlat displays the address: in the detail view of a booking order in the Course Planner, when selecting the billing address during a booking with invoice, and in the participants' [own booking orders](../../manual_user/personal_menu/Bookings.md).

![Customer number field highlighted, directly below the mandatory Identifier field and above Name / Company](assets/organisations_edit_tab_billing_addresses_v2_en.png){ class="shadow lightbox" title="Edit billing address dialog in the segment Billing addresses · 2026.10.02" }

### E-mail domains mappings {: #edit_mail_domain}

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation name" > Segment "E-mail domains mappings"`

![Two e-mail domain mappings of an organisation with the columns Active, Subdomain allowed and Accounts with domain, above them the Create e-mail domain mapping button](assets/organisations_edit_tab_email_domain_v2_en.png){ class="shadow lightbox" title="Segment E-mail domains mappings of an organisation · 2026.11.18" }

If people create their account themselves via self-registration, the e-mail domain decides whether the registration is possible and to which organisation the new account belongs. Here you store the e-mail domains of this organisation. How you create a mapping and which rules apply is described in the section [E-mail domains mappings](#tab_mail_domain_assignment).

[To the top of the page ^](#organisations)

---

## Organisations types {: #tab_types}

![List of the organisation types with the columns Reference and Name, above it the Create organisation type button](assets/organisations_tab_types_v2_en.png){ class="shadow lightbox" title="Segment Organisations types of the Organisations module · 2026.11.18" }

With organisation types, you distinguish the kinds of organisations in your structure, for example company, division and department. You create them in the system administration under:<br>
`Administration > Modules > Organisations > Segment "Organisations types"`

A type gives each organisation to which you assign it in the segment [Metadata](#edit_metadata) a more specific meaning. Via the "Sub types" field, you can also map a hierarchy with the types, for example `Company --> Division --> Department`.

The list is empty at the start; you create the types yourself. With "Create organisation type", you create a type. Mandatory fields are "Reference", a short code for the type, and "Name", plus a description. The "CSS class" field is intended for external systems: OpenOlat saves the value with the type and provides it via the [REST API](REST_API.md).

In the "Sub types" field, you select the existing types that may be placed below an organisation of this type. In the segment "Metadata" of a sub-organisation, OpenOlat then only offers these types. The decisive organisation is the nearest parent organisation that has a type. All types are available if the organisation is at the top level, if all parent organisations are without a type or if the "Sub types" field is empty. A sub-organisation keeps its type, even if you later remove it from "Sub types".

When you [move](#create_and_edit) an organisation, OpenOlat only offers target organisations without a type and those whose type lists the type of the moved organisation under "Sub types". If the type of the moved organisation is not entered under "Sub types" anywhere, every organisation can be selected as a target.

[To the top of the page ^](#organisations)

---

## E-mail domains mappings [:octicons-tag-16:{ title="from Release 20.0 (OO-8178)" }](https://track.frentix.com/issue/OO-8178){:target="_blank"} {: #tab_mail_domain_assignment}

![E-mail domains per organisation with the columns Active, Subdomain allowed and Accounts with domain](assets/organisations_tab_mail_domains_v2_en.png){ class="shadow lightbox" title="Segment E-mail domains mappings of the Organisations module · 2026.11.18" }

With the e-mail domain mappings, you restrict [self-registration](Login_Self-Registration.md) to specific e-mail domains. OpenOlat then only accepts e-mail addresses whose domain is stored as an active mapping of an organisation, and assigns the new account to this organisation. If several organisations match, the person selects one of them during registration. The restriction applies as soon as the toggle is on. Therefore create the mappings right after switching the toggle on: self-registration needs at least one active mapping.

You find the segment in the system administration under:<br>
`Administration > Modules > Organisations > Segment "E-mail domains mappings"`

!!! info "Visibility"

    OpenOlat only shows this segment if the "E-mail domain mapping" toggle is on in the segment "Configuration".

With "Create e-mail domain mapping", you create a mapping: you select the organisation, enter the domain and define whether the mapping is active and whether subdomains are allowed. With "*" as the domain, every e-mail address matches for which no more specific mapping is stored. Under the three dots of a row, you switch a mapping off with "Deactivate" and on again with "Activate". Accounts that already belong to the organisation stay in it.

The list shows the mappings of all organisations. The "Subdomain allowed" column indicates whether e-mail addresses of a subdomain also match the organisation, for example "hr.example.com" for the domain "example.com". The "Accounts with domain" column counts the accounts of the organisation whose e-mail address matches the domain.

### Where the mapping takes effect {: #mail_domain_effect}

Apart from self-registration, OpenOlat uses the mappings in the following places, provided the "E-mail domain mapping" toggle is on. If a person creates their account themselves or changes their own e-mail address, the mappings determine the organisation. If you create accounts for others or assign them, OpenOlat only warns:

* **First login via an identity provider:** If a person creates their account in the registration dialog at the first login via an identity provider such as Microsoft 365 or Google, the same applies as for self-registration. You connect the identity providers in the [cloud login](Login_Cloud_Login.md#first_login). OpenOlat only offers organisations whose active mapping matches the e-mail address, and creates the account in the selected organisation. If no organisation matches, OpenOlat shows an error message, and the person can enter another e-mail address. If OpenOlat creates the account without registration dialog (option "Skip interactive registration dialog if possible" in the cloud login), it does not check the domain and creates the account in the default organisation.
* **New e-mail address in the own profile:** If a person changes their e-mail address to another domain, OpenOlat compares the new domain with the mappings. If the account already belongs to an organisation that matches the domain, only the address changes. If the domain matches another organisation, OpenOlat moves the account there after a confirmation in the "Edit organisation" dialog; if several match, the person selects one of them. The account leaves its previous organisations, and its roles there are removed. If no organisation matches, OpenOlat shows the "No associated organisation was found" dialog, and the address stays as it was. If you change the address of another account in the user management, OpenOlat compares nothing, and the account stays in its organisations.
* **Create account:** If, when [creating an account](../usermanagement/Create_User.md#create_account), the e-mail address does not match the active mappings of the selected organisation, the form shows the warning "This e-mail domain is not allowed in the selected organisation." The account can still be created.
* **Import accounts:** During the [import](../usermanagement/Create_User.md#import_accounts), OpenOlat marks every e-mail address in the preview with a warning symbol that does not match the active mappings of the organisation you are importing into. The import still creates these accounts.
* **Assign an account to an organisation:** With "Add organisation" in the roles of an account and when you give several accounts at once only the role User with "Change user settings" in the account list, OpenOlat also warns as soon as an e-mail address does not match the active mappings of the selected organisation. Likewise, the "Convert external user" dialog, with which you convert the account of an invited person into a registered account, warns if the address does not match the active mappings of the default organisation. The converted account goes into the default organisation. The assignment remains possible.

Unlike self-registration, an organisation without an active mapping restricts nothing here: for it, none of these warnings appears.

[To the top of the page ^](#organisations)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Roles and Rights: Which roles are available? >](../../manual_user/basic_concepts/Roles/index.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[Course Planner: Implementations >](../../manual_user/area_modules/Course_Planner_Implementations/index.md)<br>
[Implementations: Members >](../../manual_user/area_modules/Course_Planner_Implementations/Members.md)<br>
[Reports: Booking orders >](../../manual_user/area_modules/Reports_BookingOrders.md)<br>
[User tools: File Hub >](../../manual_user/personal_menu/File_Hub.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.md)<br>
[REST API >](REST_API.md)<br>
[LDAP >](Login_LDAP.md)<br>
[Assign roles >](../usermanagement/Assign_roles.md)<br>
[Course settings - Tab Share >](../../manual_user/learningresources/Course_Settings_Share/index.md)<br>
[Authoring - Bulk Actions >](../../manual_user/area_modules/Authoring_BulkActions.md)<br>
[Coaching - People >](../../manual_user/area_modules/Coaching_People/index.md)<br>
[Coaching - Pending memberships >](../../manual_user/area_modules/Coaching_Pending_Memberships.md)<br>
[e-Assessment Administration: Credit points >](e-Assessment_Credit_Points.md)<br>
[Roles and Rights: Assign roles >](../../manual_user/basic_concepts/Assign_Roles.md)<br>
[Core configuration: Overview >](Core_functions/index.md)<br>
[User tools: Booking orders >](../../manual_user/personal_menu/Bookings.md)<br>
[Self-registration >](Login_Self-Registration.md)<br>
[Cloud login >](Login_Cloud_Login.md)<br>
[Create user >](../usermanagement/Create_User.md)

**Further reading**<br>
[User management >](../usermanagement/index.md)<br>
[Module Course Planner >](Modules_Course_Planner.md)

[To the top of the page ^](#organisations)
