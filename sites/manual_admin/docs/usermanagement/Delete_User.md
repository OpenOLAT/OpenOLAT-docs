# Delete user {: #delete_user}


## What happens when an account is deleted? [:octicons-tag-16:{ title="from Release 12.5 (OO-3476)" }](https://track.frentix.com/issue/OO-3476)

When a user's account is deleted, that person is no longer known as a registered user in OpenOlat and can no longer be found.

When an account is deleted, it is not removed from the database but anonymised: the login name is replaced by an anonymous identifier and the profile data is cleared. Objects that are linked to the account (e.g. posts, certificates, booking orders) therefore remain, but only refer to the anonymised account. The table below therefore distinguishes between "deleted", "anonymised" and "retained".

**Work results** created by that person are subject to their own rules when the account is deleted. See below: [What is deleted?](#del_properties)


## Who may delete user accounts?

Whoever wants to remove an account permanently needs the role administrator. Only for this role does user management show the "Delete users" button above the result list.

User management itself is reached by several roles:

* User manager
* Roles manager
* Principal
* Administrator
* System administrator

These roles search accounts. What they may change on an account is shown by the buttons above the result list as soon as an account is marked:

* Administrators get "Change user settings", "Change status" and "Delete users".
* Roles managers get "Change user settings" and "Change status".
* User managers get "Change user settings". They change the status of an account in the "Account" tab of the single account.
* Principals and system administrators without the role administrator get none of these buttons and see no "Status" field in the "Account" tab.

For accounts with the role administrator, system administrator or roles manager, the status cannot be changed in the "Account" tab.

In the standard version of OpenOlat, only administrators see the "Delete user" area. Some OpenOlat versions also show it to user managers and roles managers, limited to the organisations in which they hold this role. This is not a setting of the system administration. Even there they do not get the "Delete users" button, so they do not delete accounts themselves. System administrators additionally trigger deletions via the automatic user lifecycle.

[To the top of the page ^](#delete_user)

---


## Option 1: Via the user search {: #delete_user_var1}

**Step 1:**<br>
In the user search, find the accounts you want to delete:<br>
`User management > User search`

**Step 2:**<br>
In the search results, mark the users to be deleted using the checkbox at the beginning of the row. As soon as at least 1 person is marked, the "Delete users" button appears above the list, among others.

![Checkbox of a row ticked, above it the Delete users button appears](assets/delete_user_var1_step2_v2_en.png){ class="shadow lightbox" title="Result list of the user search · 2026.12.08" }

**Step 3:**<br>
After clicking this button, a confirmation dialog appears which you must confirm.

![Confirmation dialog Delete user with a warning and the Confirmation checkbox that must be ticked before deleting](assets/delete_user_var1_step3_v2_en.png){ class="shadow lightbox" title="Confirmation dialog above the user search · 2026.12.08" }

[To the top of the page ^](#delete_user)

---

## Option 2: Search for inactive / deactivated accounts [:octicons-tag-16:{ title="from Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460){:target="_blank"} {: #delete_user_var2}

**Step 1:**<br>
You can also select accounts and delete them via the link "Delete user":<br>
`User management > Delete user`

![Marked link Delete user in the toolbar above the search form, next to Create user, Import users and Create temp. users](assets/delete_user_var2_step1_v2_en.png){ class="shadow lightbox" title="Toolbar of the user search · 2026.12.08" }

**Step 2:**<br>
Candidates for deletion are pre-sorted into 3 tabs. They show the accounts before the deactivation, after the deactivation and before the deletion:

**Tab "Accounts without activity":** Users who have not logged in for a configured number of days and whose account is not inactive yet. System administrators set the number of days in the system administration in the field "Num. of days before deactivation": `Administration > Life cycles > User`. If the toggle "Deactivate accounts after inactivity" is switched off there, the accounts appear as soon as this number of days has passed. If it is switched on, they already appear at the start of the reaction time. The reaction time is the time between the warning by email and the deactivation. How many days before the deactivation the warning comes is set in the field "Num. of days before mail notification".

**Tab "Deactivated accounts":** Users whose account was deactivated automatically or manually and therefore has the status "Inactive".

**Tab "Ready to delete":** Users with an inactive account whose last login lies further back than the number of days in the field "Num. of days before deactivation". If the toggle "Delete inactive accounts" is switched on, the accounts appear here, too, earlier, namely by the reaction time of the deactivation. For this tab the last login counts, not the field "Num. of days before deletion": an account deactivated by the automatic user lifecycle is therefore usually listed here before the automatic deletion is due.

If you clean up throwaway or imported accounts, you find accounts that nobody has ever logged in with in the tab "Deactivated accounts" as soon as they are inactive, whether they were deactivated manually with "Change status" or automatically. The tabs "Accounts without activity" and "Ready to delete" select by the last login and therefore never show such accounts. The automatic user lifecycle still covers them: if "Deactivate accounts after inactivity" is switched on, it deactivates them, counted from the creation date of the account. If "Delete inactive accounts" is switched on, it deletes them as soon as they have been inactive for as many days as the field "Num. of days before deletion" specifies, counted from the inactivation date. When the deletion is due is then shown in the field "Days until deletion" in the "Account" tab of the single account.

On all three tabs, the filter "Inactivation" narrows the list by period. When you open a tab, the filter is hidden. It appears after a click on the arrow below the tabs, which shows "Open search filters" when you hover over it with the mouse. In the filter, select one of the two options, enter a number, choose days, weeks, months or years and click "Apply":

* "Account expiration in the next" shows accounts not yet deactivated with a stored expiry date whose deactivation falls within the selected period.
* "Inactive since the last" shows accounts that were deactivated within the selected period.

!!! info "Configuration of the automatic user lifecycle"
    The automatic user lifecycle runs in two steps: deactivation and deletion. Independently of this, the account expiration deactivates an account on its stored expiry date. The applicable deadlines and notifications are configured in the system administration: `Administration > Life cycles > User`<br>
    [Details on the automatic user lifecycle](../administration/Life_cycles_-_Administration/Account_Lifecycle.md)

![Marked tabs Accounts without activity, Deactivated accounts and Ready to delete, below them the opened filter Inactivation with Apply](assets/delete_user_var2_step2_v2_en.png){ class="shadow lightbox" title="View Delete user in the user search · 2026.12.08" }

**Step 3:**<br>
Mark the users to be deleted using the checkbox at the beginning of the row. As soon as at least 1 person is marked, the "Delete users" button appears above the list, among others.

![Marked row in the Deactivated accounts tab, above it the Delete users button next to Change user settings and Change status](assets/delete_user_var2_step3_v2_en.png){ class="shadow lightbox" title="View Delete user in the user search · 2026.12.08" }

**Step 4:**<br>
After clicking this button, a confirmation dialog appears which you must confirm.

[To the top of the page ^](#delete_user)

---

## Option 3: Automatic deletion {: #delete_user_var3}

If the toggle "Delete inactive accounts" is switched on in the automatic user lifecycle, OpenOlat deletes an inactive account without further action as soon as it has been inactive after the deactivation for as many days as the field "Num. of days before deletion" states.

[Details on the automatic user lifecycle >](../administration/Life_cycles_-_Administration/Account_Lifecycle.md)<br>
[How do I manage life cycles of groups, courses or user accounts? >](../../manual_how-to/lifecycle/lifecycle.md#user_account_lifecycle)

[To the top of the page ^](#delete_user)

---

## What is deleted? {: #del_properties}

When an account is deleted:

* some information must be irreversibly deleted (e.g. phone number)
* some information can/should be retained without a name (e.g. a forum post without which a discussion thread would lose its meaning)
* some information must be retained (e.g. billing address → retention obligation)

It must be taken into account that OpenOlat links the information to different objects:

:octicons-person-24: = Information is directly linked to the **person**<br>
:octicons-package-24: = Information is stored together with a **course/group/etc.**<br>
:octicons-infinity-24: = Information is stored in the **OpenOlat system**

The most frequent question concerns the media items in the Media Center. There, a single question decides the fate of a media item, and the diagram shows it with both of its outcomes.

![Decision tree from the account deletion to retained or permanently deleted](assets/delete_user_media_decision_v1_en.svg){ class="shadow lightbox" title="Media items when an account is deleted" }

|Information|What happens to it?|
|---| ---------------------------------------- |
|`User management > User profile` :octicons-person-24: |**Deleted:** Login name, first name, last name, email, email signature, date of birth, gender, private phone, mobile phone, business phone, Skype ID, XING profile name, ICQ, homepage, street, address supplement, PO box, postal code, region/canton, city, country, institution, institution number (matriculation number), institution email, organisational unit, study group, field of study, personal text "About me", personal profile picture. **Exception:** For persons with an administrative role, first name and last name are retained, see [Whose name is retained?](#name_retention).|
|`User management > Business card` :octicons-person-24:|All details on the business card are taken from the profile, so after the profile is deleted they are no longer available for the business card either. The person's business card is no longer displayed in OpenOlat (e.g. in forums or comments).|
|`User management > System settings` :octicons-person-24: |All system settings are deleted: general system settings (e.g. language), special system settings (e.g. the start page) and user tools.|
|`User management > Account` :octicons-person-24:| Account type, account creation date, last login and account expiry are deleted. The account is set to the status "deleted". |
|**Roles** :octicons-person-24: :octicons-package-24: | The roles and permissions assigned in user management are deleted. |
|`User management > Password` :octicons-person-24: | The password of deleted users is irreversibly deleted.|
|`User management > Authentications` :octicons-person-24: | All authentication options are deleted.|
|`User management > Properties` :octicons-person-24: | Properties are completely deleted.|
|`User management > GUI preferences` :octicons-person-24: | GUI preferences are completely deleted.|
|**Booking orders** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |Booking orders are retained, including those of the type "Invoice". The name is not stored separately in the booking order but comes from the profile; after deletion it is therefore anonymised.|
|**Billing address** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |To be able to trace payments (e.g. for tax authorities), billing addresses are retained, including the name lines of the address.|
|**Reasonable adjustments** :octicons-person-24: | Recorded reasonable adjustments are not deleted; they remain linked to the anonymised account. |
|**Subscriptions** :octicons-person-24: | All subscriptions are deleted.|
|**Relationships** :octicons-person-24: | Relationships to other users are not dissolved. They remain and refer to the anonymised account.|
|**Organisational membership** :octicons-person-24: | Membership in organisations is deleted. |
|**Quota** :octicons-person-24: | The personal storage space (quota) and its associated settings are deleted. |
|**Events / Absences** :octicons-person-24: | The attendance records and the absences of the person are deleted, as well as their attendance rate per course.|
|**Competences** :octicons-person-24: | Competences are deleted.|
|**Course Planner roles** :octicons-person-24: | The Course Planner roles are deleted together with the account, as they are memberships. |
|**Personal calendar** :octicons-person-24: | The personal calendar is deleted.|
|**Chat history** :octicons-person-24: | The chat messages of the person are deleted, as are their entry in the contact lists and the chat settings. Only the posts written by this person are removed. The posts of the other participants in the same conversations remain.|
|**Personal folder** :octicons-person-24: |The personal folder is deleted.|
|**Portfolio** :octicons-person-24: | Binders whose only owner is the deleted person are deleted together with their sections and entries. Binders with further owners remain. If deleted binders were shared with other users, they are no longer accessible there either. This row covers the deleted person's own binders, sections and entries. Comments that this person left on shared entries of other people are covered by the following row "Comments".|
|**Comments** :octicons-person-24: :octicons-package-24: | The comments of the deleted person are deleted together with their attached files: in courses, on videos, in the question bank, in blogs, in podcasts and in the Library. Two kinds of comments stay readable instead. First, the comments on ePortfolio entries. The other people involved use them to comment on and assess the portfolio work, so the text and the attached files remain unchanged. This also applies to comments the deleted person wrote on their own pages, and to comments on binders that still come from an earlier portfolio version. Second, every comment that someone has replied to, everywhere in OpenOlat and not only in the ePortfolio, because without it the replies lose their reference. The author of a retained comment is shown as "Unknown user", with the icon of a deleted account instead of the profile picture and without a link to the business card. If the deleted person holds an administrative role, first and last name stay visible. See [Whose name is retained?](#name_retention). Retained comments and their files disappear for good as soon as the corresponding page, section, binder or course is deleted. [:octicons-tag-16:{ title="from Release 20.3.10 (OO-9632)" }](https://track.frentix.com/issue/OO-9632)|
|**Personal to-dos** :octicons-person-24: | The assignment to the deleted account is removed; the to-do entry itself remains but is then no longer assigned to anyone. (to-dos in projects: see below) |
|**Mailbox** :octicons-person-24: |Emails listed in the mailbox of the personal menu are deleted. (The internal email inbox is completely deleted.)|
|**Recipient of a reminder email** :octicons-package-24: |If the deleted person was among the possible recipients of a reminder email, the email will no longer be sent to the deleted person. (The recipient list is created at the time the rules are checked, so a deleted person no longer appears on the mailing list.)|
|**Group membership** :octicons-person-24: :octicons-package-24: | Group memberships are deleted. (The groups themselves are not deleted, even if the deleted person created them and is their only member. Only the deleted person is removed as a group member. If they were the only group coach, the administrator account defined for this in the server configuration is entered as a substitute group coach. Groups that nobody visits any more are later inactivated and deleted by the group life cycle, provided it is switched on.)|
|**Project membership** :octicons-person-24: :octicons-package-24: |Project membership is deleted and the person is no longer found in the list of project members. (To-dos that the deleted person created in a project are retained, however.)|
|**To-dos in projects** :octicons-person-24: |In projects, the to-dos of a deleted person are retained but are no longer assigned to anyone. Completed to-dos are also retained (without specifying the person who was supposed to complete the to-do). The progress of projects remains visible. Uncompleted to-dos must be reassigned.|
|**Course membership** :octicons-person-24: | Course memberships are deleted, even if the role in that course was "Owner" or "Coach". If the deleted person was the sole owner, the administrator account defined for this in the server configuration is entered as a substitute owner of the course. The same account replaces them as the creator.|
|**Data in the course element Task** :octicons-person-24: :octicons-package-24: |Documents created and uploaded within a task by the deleted person are deleted (e.g. draw.io, Word, Excel, ppt).|
|**Peer review data in the course element Task** :octicons-person-24: :octicons-package-24: | The files submitted or uploaded by the person are deleted. The peer review records (assignments, assessments) are retained and refer to the anonymised account. |
|**Data in the course element Participant folder** :octicons-person-24: :octicons-package-24: | The person's files in the Participant folder course element are deleted. |
|**Data in the course element Forum** :octicons-person-24: :octicons-package-24: |Personal forum posts and comments are anonymised after the account is deleted and displayed as "unknown user".|
|**Data in the course element BBB** :octicons-person-24: :octicons-package-24: |The entries of the person as a participant of BBB meetings are deleted.|
|**Data in the course element Adobe Connect** :octicons-person-24: :octicons-package-24: |All data stored by OpenOlat in the background is deleted.|
|**Data in the course element Vitero** :octicons-person-24: :octicons-package-24: |All data stored by OpenOlat in the background is deleted.|
|**Office for the web** :octicons-person-24: :octicons-package-24: |All data stored by OpenOlat in the background is deleted.|
|**Test results** :octicons-person-24: | All test results (test sessions including answers and results) are deleted. |
|**Evidence of achievements** :octicons-person-24: | All evidence of achievements of the person is deleted. |
|**Certificates** :octicons-person-24: | Certificates are not deleted when an account is deleted, regardless of whether they carry a QR code or a verification URL. They are retained and refer to the anonymised account, so that their authenticity can still be confirmed. It is advisable to inform users whose accounts are to be deleted in advance so that they download their earned certificates under `Personal menu > Certificates`.|
|**Externally acquired certificates** :octicons-person-24: |OpenOlat users can also upload externally acquired certificates to OpenOlat to complete their profile. These certificates uploaded by the person themselves are likewise not deleted when the account is deleted and are retained.|
|`User management > Badges` :octicons-person-24: | Badges are retained so that their authenticity can still be confirmed, whether a badge was awarded with the verification "Hosted" or "Signed". It is nevertheless advisable to inform users whose accounts are to be deleted in advance so that they download their earned badges under `Personal menu > Badges`. If global badges were awarded, the recipient's name is replaced by "unknown user" in the list of awarded global badges. System administrators find this list in the system administration: `Administration > e-Assessment > OpenBadges > Awarded global badges`. It remains visible when and by whom a global badge was once awarded. Even if the badge is revoked by clicking "Revoke", it remains as a list entry with the status "Revoked" in the list of awarded global badges. |
|**Owner role in learning resources and courses** :octicons-package-24: | Learning resources and courses are not deleted when their owner is deleted, regardless of whether the learning resource was published, shared with other authors, or not referenced/used anywhere. If the deleted person was the sole owner, the administrator account defined for this in the server configuration is entered as a substitute owner. This also applies to test learning resources.|
|**Questions in the question bank** :octicons-person-24: :octicons-package-24:| Questions from the question bank are only deleted if the person is their sole author and the setting "Delete questions when author deleted" is enabled. Questions with additional authors, as well as all questions when the setting is disabled, are retained. |
|**Elements created in the Media Center** :octicons-person-24: :octicons-package-24: | What matters is whether the media item is embedded in a page. This applies to the "Page" course element as well as to ePortfolio pages. If the media item is embedded, it is retained and is no longer assigned to anyone. If it is not embedded anywhere, it is permanently deleted. Sharing a media item in the Media Center does not protect it. Please note: the person's own ePortfolio binders are deleted beforehand, provided that the person is their only owner. Media items that were embedded only there lose their embedding and are therefore deleted as well. Administrators and learning resource managers find the retained media items under `Personal menu > Media Center > "Media management" segment`.<br> It makes sense to ask the person concerned to download any media items they need before their account is deleted. If a media item is to remain in the system, it must be embedded in a page beforehand. |
|**External correctors** :octicons-package-24:| If accounts of external correctors are deleted, they no longer appear in the lists of grading assignments. Their first name and last name are retained, however, see [Whose name is retained?](#name_retention). The associated grading assignment records are removed; the data relevant for remuneration (correction time, "Close date") is retained in the "Archive" worksheet of the Excel report. [:octicons-tag-16:{ title="from Release 21.0 (OO-6914)" }](https://track.frentix.com/issue/OO-6914)|
|**Grading assignments** :octicons-person-24: :octicons-package-24: | If users who had grading assignments as external correctors are deleted, the following rules apply: 1) **Already completed grading assignments** appear accordingly assigned in the course owner's assessment tool. 2) **Not yet completed grading assignments** appear on the "Open assessments" list in the course owner's assessment tool. 3) Course owners can check in the **change log** (link at the bottom of the screen) who corrected after selecting the relevant test course element and a participant. The names of users who have since been deleted are still visible there.  The grading assignment records themselves are removed on deletion; the data relevant for remuneration (correction time, "Close date") is retained in the "Archive" worksheet of the Excel report (see [Test: Correction workflow, Report / Excel export](../../manual_user/learningresources/Test_correction_workflow.md#report_export)).|
|**Statistics** :octicons-infinity-24: |Deleted users are no longer included in the statistics of visited courses.|
|**Survey results from quality management** :octicons-infinity-24: |Forms completed as part of quality management are stored anonymously and therefore do not need to be deleted when a user account is deleted.|
|**Log tables** :octicons-infinity-24:| Log entries are not changed on deletion. They contain no name, only the internal number of the account; whether logging is personalised or anonymous is set by the server configuration for anonymous logging. |


### Whose name is retained? {: #name_retention}

After an account is deleted, the course log data and the assessments continue to show the first name and last name for some persons, and only the anonymous identifier for others. The following list states with binding effect for whom the name is retained, for example when answering a data protection request.

These persons act in an institutional function, not as private individuals. Their entries in the course log data, their assessments and similar actions should therefore remain readable and attributable even after deletion.

What counts are the roles the person holds at the time of deletion. The rule applies to all three deletion options on this page, including the automatic deletion by the automatic user lifecycle. There is no setting for it.

First name and last name are retained if the person holds at least one of these roles:

* System administrator
* Administrator
* User manager
* Learning resource manager
* Group manager
* Question bank manager
* Course planner
* Author
* Owner of a learning resource, for example of a course

Regardless of any role, the name of external correctors who were assigned a grading assignment is also retained. This is not a role in the strict sense. It is enough that the person was entered as a corrector in a grading assignment.

For all other roles, the name is anonymised. These include:

* Roles manager
* Absence manager
* Quality manager
* Project manager
* Selectus manager
* Line manager
* Education manager
* Principal
* Coach of a course or a group
* Participant
* User
* Invitee (invited person)
* Guest

"Administrative" is therefore defined more narrowly here than when roles are assigned in the user management. Roles managers and quality managers also lose their name on deletion.

Anyone who can access the user management finds the deleted accounts with first name, last name and roles in the [User search, status "Deleted users"](Search_Users.md#status). The "Roles" column shows which roles the account held when it was deleted. Use the "Clear" action to delete the first name and last name of these accounts afterwards as well.


[To the top of the page ^](#delete_user)

---



## When can an account not be deleted? {: #none_deleted_user}

Accounts with the status **"Active and not deletable"** cannot be deleted, neither manually nor automatically. They do appear in the user search and can also be marked, but OpenOlat removes them from the selection when deleting. This status is typically assigned to system accounts such as the administrator account.

For **automatic deletion** via the automatic user lifecycle, an additional safeguard applies: if the proportion of accounts to be deleted at once, measured against all active and inactive accounts, would reach or exceed a percentage, the automatic deletion is aborted completely. The percentage is part of the server configuration, the default is 50 percent.


[To the top of the page ^](#delete_user)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Automatic User Lifecycle >](../administration/Life_cycles_-_Administration/Account_Lifecycle.md)<br>
[How do I manage life cycles of groups, courses or user accounts? >](../../manual_how-to/lifecycle/lifecycle.md)<br>
[Test: Correction workflow >](../../manual_user/learningresources/Test_correction_workflow.md)<br>
[User search >](Search_Users.md)

**Further reading**<br>
[User management >](index.md)<br>
[Manage user settings >](Configure_User.md)<br>
[Data protection >](Data_protection.md)<br>
[Media Center Concept >](../../manual_user/basic_concepts/Media_Center_Concept/index.md)<br>
[Three steps to your binder >](../../manual_user/portfolio/Three_steps_to_your_portfolio_binder.md)

[To the top of the page ^](#delete_user)
