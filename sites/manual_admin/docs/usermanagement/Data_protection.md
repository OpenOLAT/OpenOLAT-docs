# Data protection {: #data_protection}

The EU General Data Protection Regulation (GDPR), which has been in force
since May 25, 2018, regulates the protection of user data. You meet two of its
requirements in OpenOlat with tools of their own: you export the stored data
of a person, and you delete accounts together with their data.

## Deleting users and user data [:octicons-tag-16:{ title="from Release 12.5 (OO-3476)" }](https://track.frentix.com/issue/OO-3476) {: #deletion_overview}

Accounts are deleted by administrators via the [user management](index.md). In addition, OpenOlat deletes accounts itself if system administrators have set this in the automatic user lifecycle.

When an account is deleted, it is not removed from the database but anonymised. The login name is replaced by an anonymous identifier and the profile data is cleared. For persons with an administrative role, first name and last name are retained so that their actions remain traceable. The page [Delete user](Delete_User.md#name_retention) lists which roles these are.

Which data is deleted, anonymised or retained in the process is shown in detail in the table on the page [Delete user](Delete_User.md#del_properties).

Entries in the audit log of the REST API that concern a deleted person are kept until the retention configured there deletes them, see [REST API: Audit log](../administration/REST_API.md#audit-log).

[To the top of the page ^](#data_protection)

---


## Automatic user lifecycle [:octicons-tag-16:{ title="from Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460) {: #account_lifecycle}

The automatic user lifecycle is the instrument for deletion within a defined period. It runs in two steps: deactivation and deletion. The deactivation depends on the last login, the deletion on the time since the deactivation. Independently of this, the account expiration deactivates an account on its stored expiry date. The deadlines and the notifications for each step are configured in the system administration:<br>
`Administration > Lifecycles > User`

Deactivation only blocks the login. The account is retained with all its data and can be reactivated. Only deletion anonymises the account and removes data. Whether OpenOlat also carries out the deletion automatically or administrators trigger it manually is set by the toggle "Delete inactive accounts". How the manual deletion works is described on the page [Delete user](Delete_User.md#delete_user_var2).

[Details on the automatic user lifecycle >](../administration/Life_cycles_-_Administration/Account_Lifecycle.md)

[To the top of the page ^](#data_protection)

---


## Export of user data [:octicons-tag-16:{ title="from Release 12.5 (OO-3489)" }](https://track.frentix.com/issue/OO-3489) {: #export_user_data}

The user data stored in OpenOlat can be exported for every account. The export serves solely to inform which data OpenOlat stores and processes about the person. A deleted account cannot be restored with it.

Two persons with their own actions are involved in the export: whoever triggers it, and the person whose data is exported. The diagram shows who does what and where the file ends up.

![Sequence across three lanes: triggering in the user management, creation in the background, download in the segment User data](assets/user_data_export_flow_v1_en.svg){ class="shadow lightbox" title="Sequence of the user data export by role" }

### Trigger the export {: #export_trigger}

The export is triggered by administrators, user managers, role managers and principals, each for the accounts they are allowed to manage. Open the account and select "Export data" in the toolbar:<br>
`User management > "Account of the person" > toolbar "Export data"`

In the dialog «Export user data of "First name Last name"» select under "Export elements" what the export is to contain. At least one element is mandatory. Start the run with "Start export".

The export runs in the background and can take several hours. While it is running, no second export is possible for the same account. There is at most one export per account: a new request replaces the previous one.

### Notification and link {: #export_notification}

As soon as the export is ready, you as the triggering person receive an email with the subject «The export for "First name Last name" is ready». It contains the link to the data, which is also shown in the dialog under "Link to the data".

The link takes the person concerned directly to the segment "User data" of their settings. Forward the link to that person. The person concerned does not receive an email.

### Download the export {: #export_download}

The person concerned finds the file under:<br>
`Personal menu > Settings > Segment "User data"`

The "Download the data" button is available there. The file is called "Archive.zip" and contains one folder per selected element. More about this segment: [Personal Configuration: Settings](../../manual_user/personal_menu/Settings.md#tab_user_data)

!!! info "Important"
    Only the person concerned can download the file. Whoever triggered the export has no access to it, not even in the role of user manager.

The export stays available for one month. After that OpenOlat deletes the file automatically, and a new export is required.

Users cannot trigger the export themselves. In the segment "User data" there is a link that opens an email to the support address of the instance. With it they request an overview of their data in accordance with Article 15 GDPR.

### Data that can be exported {: #exportable_data}

These elements are available for selection in the dialog:

* All documents in private and public folders
* All profile data, including invisible ones
* Blogs and podcasts
* Booking orders
* Calendars
* Certificates
* Chat messages
* Comments and ratings
* Disclaimer
* Emails
* ePortfolio binders
* Evidence of achievement
* File dialog
* Forums
* Logs
* Membership to courses
* Membership to groups
* Notes
* Participant folders
* Profile image
* Subscriptions
* Tasks

![Mandatory field Export elements with 22 check boxes, above it the link to the data, below it Start export](assets/data_protection_export_dialog_v2_en.png){ class="shadow lightbox" title="Export user data dialog · 2026.12.07" }

[To the top of the page ^](#data_protection)

---



## Further data protection options

### Printing the Terms of Use [:octicons-tag-16:{ title="from Release 12.5 (OO-3521)" }](https://track.frentix.com/issue/OO-3521) {: #print_terms_of_use}

Users print the terms of use in two places: when signing in, in the "Terms of use" dialog, as long as their consent is pending, and afterwards at any time in the personal settings:<br>
`Personal menu > Settings > Segment "Terms of use"`

The link «Print "Terms of use"» is shown in both places on the right below the text of the terms of use.

![Highlighted print link below the terms text on the right, below it the date of consent and the Ask to delete your account button](assets/data_protection_terms_settings_v1_en.png){ class="shadow lightbox" title="Segment Terms of use of the personal settings" }

### Ask to delete your own account [:octicons-tag-16:{ title="from Release 13.2 (OO-3520)" }](https://track.frentix.com/issue/OO-3520) {: #request_account_deletion}

Users who no longer agree to the terms of use request the deletion of their account with the "Ask to delete your account" button. The button is below the date of consent in the personal settings:<br>
`Personal menu > Settings > Segment "Terms of use"`

After the click, OpenOlat confirms with "The request was sent successfully." The request is sent as an email to a configured address and states the account ID, the login name and the name. Administrators then delete the account in the user management; the request itself does not trigger an automatic deletion.

The button only appears if the system administration has enabled this option and configured a recipient address:<br>
`Administration > Modules > Request account deletion`

The segment itself is described on the page [Personal Configuration: Settings](../../manual_user/personal_menu/Settings.md#tab_terms_of_use).

### Visibility of email addresses in OpenOlat [:octicons-tag-16:{ title="from Release 12.5 (OO-3518)" }](https://track.frentix.com/issue/OO-3518) {: #visibility_of_e-mail}

Email addresses of other users are only visible in OpenOlat for administrative users, not for normal users.

[To the top of the page ^](#data_protection)

---


## Further information {: #further_information}

[User management >](index.md)<br>
[Delete user >](Delete_User.md)<br>
[REST API >](../administration/REST_API.md)<br>
[Automatic User Lifecycle >](../administration/Life_cycles_-_Administration/Account_Lifecycle.md)<br>
[Personal Configuration: Settings >](../../manual_user/personal_menu/Settings.md)<br>
[Terms of Use >](../../manual_user/basic_concepts/Terms_Of_Use.md)<br>
[Media Center Concept >](../../manual_user/basic_concepts/Media_Center_Concept/index.md)

[To the top of the page ^](#data_protection)
