# Module Privacy {: #data_privacy}

## Profile

Name | Privacy
---------|----------
Available since | Release 9.0 (2013)
Controls | Which system roles see the administrative user properties and the last visit, plus the sharing of account data by the [course element "External page"](../../manual_user/learningresources/Course_Element_External_Page.md)

## What is the "Privacy" module for? {: #purpose}

Personal details of a person should only be visible to the roles that need them for their work. Here you define which system roles see such details and whether the course element "External page" passes on account data. System administrators find the settings in the system administration under:<br>
`Administration > Modules > Privacy`

## Settings {: #settings}

You can define which system roles are allowed to see the administrative user properties, for example in the account search or in lists. Which user properties are considered administrative is configured in the user properties, see [Customizing: User Properties](Customizing_User_Properties.md#user_properties_context_edit).

You can also determine which system roles are allowed to see the user's last visit.

The course element "External page" can transmit data about the current account to the external system in the HTTP header of the request to implement certain learning scenarios (login name, email, first name, last name, current IP address of the user). Define here whether OpenOlat transmits this data. frentix recommends to leave the sharing switched off. OpenOlat only sends the data if the course element displays the page with "Embedded (source hidden)", see [Module External page](Modules_External_Page.md#data_transfer).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "External page" >](../../manual_user/learningresources/Course_Element_External_Page.md)<br>
[Customizing: User Properties >](Customizing_User_Properties.md)<br>
[Module External page >](Modules_External_Page.md)

**Further reading**<br>
[How do I comply with legal consent requirements? >](../../manual_how-to/legal_consents/legal_consents.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#data_privacy)
