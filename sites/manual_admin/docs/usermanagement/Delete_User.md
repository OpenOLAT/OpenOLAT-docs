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

**Tab "Accounts without activity":** Users who have not logged in for a configured number of days and whose account is not inactive yet. System administrators set the number of days in the system administration in the field "Num. of days before deactivation": `Administration > Lifecycles > User`. If the toggle "Deactivate accounts after inactivity" is switched off there, the accounts appear as soon as this number of days has passed. If it is switched on, they already appear at the start of the reaction time. The reaction time is the time between the warning by email and the deactivation. How many days before the deactivation the warning comes is set in the field "Num. of days before mail notification".

**Tab "Deactivated accounts":** Users whose account was deactivated automatically or manually and therefore has the status "Inactive".

**Tab "Ready to delete":** Users with an inactive account whose last login lies further back than the number of days in the field "Num. of days before deactivation". If the toggle "Delete inactive accounts" is switched on, the accounts appear here, too, earlier, namely by the reaction time of the deactivation. For this tab the last login counts, not the field "Num. of days before deletion": an account deactivated by the automatic user lifecycle is therefore usually listed here before the automatic deletion is due.

If you clean up throwaway or imported accounts, you find accounts that nobody has ever logged in with in the tab "Deactivated accounts" as soon as they are inactive, whether they were deactivated manually with "Change status" or automatically. The tabs "Accounts without activity" and "Ready to delete" select by the last login and therefore never show such accounts. The automatic user lifecycle still covers them: if "Deactivate accounts after inactivity" is switched on, it deactivates them, counted from the creation date of the account. If "Delete inactive accounts" is switched on, it deletes them as soon as they have been inactive for as many days as the field "Num. of days before deletion" specifies, counted from the inactivation date. When the deletion is due is then shown in the field "Days until deletion" in the "Account" tab of the single account.

On all three tabs, the filter "Inactivation" narrows the list by period. When you open a tab, the filter is hidden. It appears after a click on the arrow below the tabs, which shows "Open search filters" when you hover over it with the mouse. In the filter, select one of the two options, enter a number, choose days, weeks, months or years and click "Apply":

* "Account expiration in the next" shows accounts not yet deactivated with a stored expiry date whose deactivation falls within the selected period.
* "Inactive since the last" shows accounts that were deactivated within the selected period.

!!! info "Configuration of the automatic user lifecycle"
    The automatic user lifecycle runs in two steps: deactivation and deletion. Independently of this, the account expiration deactivates an account on its stored expiry date. The applicable deadlines and notifications are configured in the system administration: `Administration > Lifecycles > User`<br>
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

Before you delete an account, you can see here which information is lost and which is retained. The basic rules are:

* OpenOlat permanently deletes personal details, for example the phone number.
* Work results that others still need are retained without a name, for example a forum post without which a discussion loses its meaning.
* Details with a retention obligation are retained in full, for example the billing address.

Where a work result is retained without a name, "Unknown user" appears in place of the name, in German "Unbekannte:r Benutzer:in". OpenOlat sets this label by itself with every deletion, even when the automatic user lifecycle deletes the account. For certain persons, for example administrators, authors and external correctors, the name remains, see [Whose name is retained?](#name_retention).

In the forum, for badges and for comments, the label appears in the language that the reader has set. Other lists, for example a folder in the "Created by" column, show it in the default language of the OpenOlat instance. If the default language is German, the folder therefore shows "Unbekannte:r Benutzer:in", while the same person is called "Unknown user" in the forum. System administrators set the default language in the system administration: `Administration > Core configuration > Language and region`. [:octicons-tag-16:{ title="from Release 21.2 (OO-9819)" }](https://track.frentix.com/issue/OO-9819)

The most frequent question concerns the media items in the Media Center. OpenOlat first deletes the person's own ePortfolio binders. A media item is retained if it is still embedded in a page after that:

![Decision tree: a media item that is embedded in a page is retained after the account deletion, all other media items are permanently deleted](assets/delete_user_media_decision_v1_en.svg){ class="shadow lightbox" title="Media items when an account is deleted" }

The icons in the table show what OpenOlat links a piece of information to:

:octicons-person-24: = directly to the person<br>
:octicons-package-24: = to a course, a group or a similar object<br>
:octicons-infinity-24: = to the OpenOlat system

|Information|What happens to it?|
|---| ---------------------------------------- |
|`User management > User profile` :octicons-person-24: |**Deleted:** Login name, first name, last name, email, email signature, date of birth, gender, private phone, mobile phone, business phone, Skype ID, XING profile name, ICQ, homepage, street, address supplement, PO box, postal code, region/canton, city, country, institution, institution number (matriculation number), institution email, organisational unit, study group, field of study, personal text "About me", personal profile picture. **Exception:** For persons with an administrative role, first name and last name are retained, see [Whose name is retained?](#name_retention).|
|`User management > Visiting card` :octicons-person-24:|The visiting card disappears everywhere in OpenOlat, for example in the forum and in comments. Its details come from the profile and are deleted with it.|
|`User management > System settings` :octicons-person-24: |All system settings are deleted: general system settings (e.g. language), special system settings (e.g. the start page) and user tools.|
|`User management > Account` :octicons-person-24:| The account receives the status "Deleted". The creation date and the date of the last login are retained. You find them in the user search in the table [Deleted users](Search_Users.md#status). |
|**Roles** :octicons-person-24: :octicons-package-24: | The roles and permissions assigned in user management are deleted. |
|`User management > Password` :octicons-person-24: | The password of deleted users is irreversibly deleted.|
|`User management > Authentications` :octicons-person-24: | All authentication options are deleted.|
|`User management > Properties` :octicons-person-24: | Properties are completely deleted.|
|`User management > GUI preferences` :octicons-person-24: | GUI preferences are completely deleted.|
|**Booking orders** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |Booking orders are retained, including those of the type "Invoice". The name in the booking order comes from the profile and is anonymised with it. For exceptions, see [Whose name is retained?](#name_retention).|
|**Billing address** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |To be able to trace payments (e.g. for tax authorities), billing addresses are retained, including the name lines of the address.|
|**Disadvantage compensation** ("Compensation for disadvantages") :octicons-person-24: | Recorded disadvantage compensations are retained and refer to the anonymised account. |
|**Subscriptions** :octicons-person-24: | All subscriptions are deleted.|
|**Relationships** :octicons-person-24: | Relationships to other users are retained and refer to the anonymised account.|
|**Organisational membership** :octicons-person-24: | Membership in organisations is deleted. |
|**Quota** :octicons-person-24: | The personal storage space (quota) and its associated settings are deleted. |
|**Events and absences** :octicons-person-24: | The person's roll calls and the absences recorded in them are deleted, as well as their attendance rate per course. Notices of absence and dispensations are retained and refer to the anonymised account.|
|**Competences** :octicons-person-24: | Competences are deleted.|
|**Course Planner roles** :octicons-person-24: | The Course Planner roles are deleted together with the account, as they are memberships. |
|**Personal calendar** :octicons-person-24: | The personal calendar is deleted.|
|**Chat history** :octicons-person-24: | The chat messages of the person are deleted, as are their entry in the contact lists and the chat settings. The posts of the other participants in the same conversations remain.|
|**Personal folder** :octicons-person-24: |The personal folder is deleted.|
|**Portfolio** :octicons-person-24: | Binders whose only owner is the deleted person are deleted together with their sections and entries. They also disappear for the persons they were shared with. Binders with further owners and binder templates remain.|
|**Comments** :octicons-person-24: :octicons-package-24: | The comments of the deleted person are deleted together with their attached files: in courses, on videos, in the question bank, in blogs, in podcasts and in the Library. Two kinds of comments stay readable with their text and files:<br>1) Comments on ePortfolio entries, because they are part of the assessment of the portfolio work. This also applies to the person's comments on their own pages and on binders from an earlier portfolio version.<br>2) Comments that someone has replied to, everywhere in OpenOlat. Without them the replies lose their reference.<br>The author is shown there as "Unknown user", with the icon of a deleted account in place of the profile picture. If the person held an administrative role, first and last name stay visible, see [Whose name is retained?](#name_retention).<br>The retained comments and their files disappear as soon as the corresponding page, section, binder or course is deleted. [:octicons-tag-16:{ title="from Release 20.3.10 (OO-9632)" }](https://track.frentix.com/issue/OO-9632)|
|**Personal to-dos** :octicons-person-24: | The to-do entry is retained and is then no longer assigned to anyone. To-dos in projects: see below. |
|**Mailbox** :octicons-person-24: |All emails in the mailbox of the personal menu are deleted.|
|**Recipient of a reminder email** :octicons-package-24: |OpenOlat compiles the recipient list of a reminder email anew at every check of the rules. After the deletion, the emails only go to the remaining recipients.|
|**Group membership** :octicons-person-24: :octicons-package-24: | Group memberships are deleted. If the deleted person was the only group coach, the administrator account defined for this in the server configuration is entered as a substitute group coach.<br>The groups themselves remain, even if the deleted person was their only member. Groups that nobody visits any more are later inactivated and deleted by the group life cycle, provided it is switched on.|
|**Project membership** :octicons-person-24: :octicons-package-24: |Project membership is deleted.|
|**To-dos in projects** :octicons-person-24: |All to-dos of the person are retained, including completed ones and those they created for others. The progress of the project remains visible this way. The to-dos that were assigned to them are then no longer assigned to anyone. Reassign uncompleted to-dos.|
|**Course membership** :octicons-person-24: | Course memberships are deleted, even if the role in that course was "Owner" or "Coach". If the deleted person was the sole owner, the administrator account defined for this in the server configuration is entered as a substitute owner of the course. The same account replaces them as the creator.|
|**Data in the course element Task** :octicons-person-24: :octicons-package-24: |Documents created and uploaded within a task by the deleted person are deleted (e.g. draw.io, Word, Excel, PowerPoint).|
|**Peer review data in the course element Task** :octicons-person-24: :octicons-package-24: | The files submitted or uploaded by the person are deleted. The peer review records (assignments, assessments) are retained and refer to the anonymised account. |
|**Data in the course element Participant folder** :octicons-person-24: :octicons-package-24: | The person's files in the Participant folder course element are deleted. |
|**Data in the course element Forum** :octicons-person-24: :octicons-package-24: |The person's forum posts are retained, including their replies to other posts. "Unknown user" appears in place of the name. If the person held an administrative role, first and last name stay visible, see [Whose name is retained?](#name_retention).|
|**Data in the course element BBB** :octicons-person-24: :octicons-package-24: |The entries of the person as a participant of BBB meetings are deleted.|
|**Data in the course element Adobe Connect** :octicons-person-24: :octicons-package-24: |The link to the person's Adobe Connect account stored in OpenOlat is deleted.|
|**Data in the course element Vitero** :octicons-person-24: :octicons-package-24: |The person's account on the Vitero server is deleted. This deletion can be switched off in the server configuration.|
|**Office for the web** :octicons-person-24: :octicons-package-24: |The person's accesses to documents in the editor stored in OpenOlat are deleted.|
|**Test results** :octicons-person-24: | All test results (test sessions including answers and results) are deleted. |
|**Evidence of achievements** :octicons-person-24: | All evidence of achievements of the person is deleted. |
|**Certificates** :octicons-person-24: | Certificates are retained and refer to the anonymised account, with and without a QR code or verification URL. Their authenticity can therefore still be confirmed. Ask the person to download their certificates before you delete the account: `Personal menu > Certificates`.|
|**Externally acquired certificates** :octicons-person-24: |Certificates that the person uploaded to OpenOlat themselves are likewise retained.|
|`User management > Badges` :octicons-person-24: | Badges are retained so that their authenticity can still be confirmed. Ask the person to download their badges before you delete the account: `Personal menu > Badges`.<br>In the list of awarded global badges, "Unknown user" appears in place of the recipient's name. If the person held an administrative role, first and last name stay visible, see [Whose name is retained?](#name_retention). It remains visible when and by whom the badge was awarded. A badge that you withdraw with "Revoke" stays in the list with the status "Revoked". System administrators find the list in the system administration: `Administration > e-Assessment > OpenBadges > Awarded global badges`. |
|**Owner role in learning resources and courses** :octicons-package-24: | Learning resources and courses are retained, including tests and learning resources that are neither published nor used in a course. If the deleted person was the sole owner, the administrator account defined for this in the server configuration is entered as a substitute owner.|
|**Questions in the question bank** :octicons-person-24: :octicons-package-24:| Questions from the question bank are only deleted if the person is their sole author and the setting "Delete questions when author deleted" is enabled in the system administration under `Administration > e-Assessment > Question bank`. Questions with additional authors, as well as all questions when the setting is disabled, are retained. |
|**Elements created in the Media Center** :octicons-person-24: :octicons-package-24: | **Before the deletion:** Ask the person to download any media items they need. If a media item is to remain in the system, embed it in a page beforehand. Sharing a media item in the Media Center does not protect it.<br>**Is retained:** a media item that is embedded in the "Page" course element or in an ePortfolio page, including the page of another person. It is then no longer assigned to anyone. Administrators and learning resource managers find it under `Personal menu > Media Center > "Media management" segment`.<br>**Is permanently deleted:** a media item that is not embedded anywhere, or only in an ePortfolio binder that is deleted with the account. |
|**External correctors** :octicons-package-24:| OpenOlat removes the person from the lists of grading assignments. Their first name and last name are retained, see [Whose name is retained?](#name_retention). The next row shows what happens to their assignments. [:octicons-tag-16:{ title="from Release 21.0 (OO-6914)" }](https://track.frentix.com/issue/OO-6914)|
|**Grading assignments** :octicons-person-24: :octicons-package-24: | **Completed assignments** of the external corrector are deleted, the assessments of the participants are retained. Course owners see who corrected in the assessment tool, in the participant's test course element at the very bottom under "Modification log".<br>**Assignments not yet completed** are in the "Open reviews" list in the course owner's assessment tool.<br>**For remuneration**, the correction time and "Close date" are retained in the "Archive" worksheet of the Excel report (see [Test: Correction workflow, Report / Excel export](../../manual_user/learningresources/Test_correction_workflow.md#report_export)).|
|**Statistics** :octicons-infinity-24: |The course statistics count accesses without reference to a person. The accesses of the deleted person remain included in them.|
|**Survey results from quality management** :octicons-infinity-24: |OpenOlat stores forms completed as part of quality management anonymously. They are therefore retained.|
|**Log tables** :octicons-infinity-24:| Log entries are retained. They contain the internal number of the account instead of a name. When the course log data is downloaded, OpenOlat adds the first and last name as far as the account still contains them, see [Whose name is retained?](#name_retention). Whether logging is personalised or anonymous is set by the server configuration for anonymous logging. |


### Whose name is retained? {: #name_retention}

After an account is deleted, the forum, badges, assessments and course log data continue to show the first name and last name for some persons. For all others, "Unknown user" appears in this place, and in the course log data the anonymous identifier that replaces the login name on deletion. The following list states with binding effect for whom the name is retained, for example when answering a data protection request.

These persons act in an institutional function. Their entries in the course log data, their assessments and similar actions should therefore remain readable and attributable even after deletion.

What counts are the roles the person holds at the time of deletion. The rule is fixed and applies to all three deletion options on this page, including deletion by the automatic user lifecycle.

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

Regardless of any role, the name of external correctors is also retained. It is enough that the person was entered as a corrector in a grading assignment.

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

Anyone who can access the user management finds the deleted accounts in the [User search, status "Deleted users"](Search_Users.md#status). First name and last name are shown there for the accounts whose name was retained. The "Roles" column shows which roles the account held when it was deleted. Use the "Clear" action in the last column to permanently delete the first name and last name of these accounts as well.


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
[My binders >](../../manual_user/area_modules/My_portfolio_binders.md)

[To the top of the page ^](#delete_user)
