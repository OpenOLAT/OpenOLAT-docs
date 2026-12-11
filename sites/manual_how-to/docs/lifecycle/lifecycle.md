# How do I manage life cycles of groups, courses or user accounts? {: #lifecycles}

??? abstract "Objectives and content of this instruction"

    With these instructions you should

    * know what is meant by life cycles in OpenOlat,
    * be able to set up the life cycles.

??? abstract "Target group"

    [ ] Authors [ ] Coaches  [ ] Participants  [x] Administrators [x] System administrators

    [ ] Beginners [x] Advanced users  [x] Experts


??? abstract "Expected previous knowledge"

    * Experience as administrator and/or system administrator

OpenOlat knows four life cycles. System administrators set up three of them in the system administration under `Administration > Life cycles`:

* **Group life cycle**
* **Course life cycle**
* **Automatic user lifecycle**

The fourth, the **implementation life cycle**, belongs to the Course Planner and is set up there, see [Implementation life cycle](#implementation_lifecycle).

OpenOlat monitors whether a group has not been visited for a long time, whether nobody has logged in to an account for a long time and whether the course end of a course has passed. For groups and accounts, OpenOlat can notify the affected persons by email before each step so that they can react. OpenOlat then carries out the step automatically, or an authorised person triggers it manually. OpenOlat finishes and deletes courses automatically according to the configured periods, as far as the steps are switched on. Authorised persons can also finish and delete a course by hand.


## Triggers and steps {: #lifecycle_stages}

Each life cycle has its own trigger and its own steps:

| Life cycle | Trigger | Steps |
|---|---|---|
| Group life cycle | Days without a visit by group coaches or group participants | Inactivation, Deletion, Permanent deletion |
| Course life cycle | Course end, i.e. the end date of the execution period | Status "Finished", status "Trash", "Delete permanently" |
| Automatic user lifecycle | Last login | Deactivation, Deletion |
| Implementation life cycle | Execution period or status change | Status change, for example to "Confirmed" or "Finished". Nothing is deleted. |

Using the group life cycle as an example:

- **Inactivation**<br>
When a group is inactivated, the status of the group changes from "Active" to "Inactive", and group members can only access the group in read-only mode. Inactive groups and inactive accounts can be fully reactivated. After that the grace period applies: a number of days during which the life cycle does not inactivate them again. For groups, system administrators set it in the system administration; for accounts, it is part of the server configuration.
- **Deletion**<br>
When a group is deleted, all members are removed from the group and any links to courses are removed. All other data is retained and remains viewable. The group can be restored.
- **Permanent deletion**<br>
When a group is permanently deleted, it is completely removed.

[To the top of the page ^](#lifecycles)

---


## Where and how are the life cycles set up? {: #lifecycle_setup}

### General activation and setting {: #lifecycle_activation}

System administrators activate the life cycles and define which notifications and steps OpenOlat carries out automatically. You find the settings in the system administration under:<br>
`Administration > Life cycles`

These presets apply to the whole system. Group coaches exclude individual groups with "Exclude from the automatic methods" under `Group > Administration > Group Life Cycle`, and the status "Active and not deletable" protects individual accounts from deletion.

The image shows as an example the area "Account expiration" on the page `Administration > Life cycles > User`.

![Marked area Account expiration with explanatory text and daily run time, below it the Yes/No choice for the notification](assets/lifecycle_user_admin_v2_en.png){ class="shadow lightbox" title="Area Account expiration on the page User" }

[To the top of the page ^](#lifecycles)

---


### Group life cycle [:octicons-tag-16:{ title="from Release 16.1 (OO-5190)" }](https://track.frentix.com/issue/OO-5190) {: #group_lifestyle}

Group managers manage the group life cycle based on the default settings in the system administration, under:<br>
`Groups > Tab "Group management"`

Under `Groups > Tab "Group management"`, click on the big arrows with the description of the steps. The descriptions on the arrows reflect the default settings from the system administration.

* In the first step, the arrow "I. Active groups", you will find all active groups listed.
* If the inactivation is set to manual, you will see the groups proposed for inactivation in the "To inactivate" filter of this arrow, according to the rules from the system administration.
* If you select one or more groups, buttons appear above the list.
* With the buttons above the list or the link at the end of a list line you can now inactivate specific individual groups or use "Start inactivation" to inform about the upcoming inactivation. You can withdraw a started inactivation with "Cancel inactivation".

![Three arrows for active, inactive and deleted groups with the configured periods, below them the marked tab To inactivate with the buttons for inactivating](assets/lifecycle_groups_active_v1_en.png){ class="shadow lightbox" title="Step Active groups in the tab Group management" }

<br>

* In the second step, the arrow "II. Inactive groups", you will find all already inactive groups listed.
* You activate inactive groups again here with "Reactivate", no matter whether OpenOlat or a person inactivated them. Coaches also reactivate their group themselves, in the tab "Group life cycle" in the administration of the group.

![Second arrow Inactive groups active, the list shows Inactivated on and Deletion date, the button Reactivate is on the right](assets/lifecycle_groups_inactive_v1_en.png){ class="shadow lightbox" title="Step Inactive groups in the tab Group management" }

<br>

* In the third step, the arrow "III. Deleted groups", you will find all deleted groups listed.
* This list corresponds to the "Trash". The groups are permanently deleted here, automatically or manually. With "Restore" you bring a group back to the status "Active" or "Inactive".

![Third arrow Deleted groups active, the list names Deleted on and Date of irrevocable deletion](assets/lifecycle_groups_deleted_v1_en.png){ class="shadow lightbox" title="Step Deleted groups in the tab Group management" }

[To the top of the page ^](#lifecycles)

---


### Course life cycle {: #course_lifecycle}

Anyone who has access to the authoring area can use the course life cycle.

The basis is the default settings in the system administration under `Administration > Life cycles > Courses`:

![The three steps Finished, Delete (Trash) and Delete permanently with period and unit, below them the enforced notification of the owners](assets/lifecycle_course_admin_v1_en.png){ class="shadow lightbox" title="Page Courses in the system administration" }

<br>

* Courses with the status "Trash" are collected in the "Deleted" tab of the authoring area.
* As soon as you have selected a course and marked the checkbox at the beginning of the line, further buttons appear above the list. Here you can restore a course. Administrators and learning resource managers can delete it permanently.
* Also by clicking on the 3 dots at the end of a line you will get to the options for restoring or permanently deleting.

!!! warning "Attention"

    "Restore" brings back the course with its content, with the status "Finished". Already when the course is moved to the trash, OpenOlat removes the members other than the owners, the links to groups and to elements in the Course Planner, the catalog entries, the "Offer for guests" and the offers "Without booking". These do not come back. The details are listed under [What deleting removes](../../manual_user/learningresources/Course_Delete.md#removed_on_delete).

![Tab Deleted with courses in the status Trash, the buttons Restore and Delete permanently and the same actions in the menu with the three dots](assets/lifecycle_course_authoring_v1_en.png){ class="shadow lightbox" title="Tab Deleted in the authoring area" }

How system administrators configure the periods, check the impacts in the confirmation dialog and follow the running process is described in the administration manual under [Automatic Course Life Cycle](../../manual_admin/administration/Automatic_Course_Lifecycle.md).

[To the top of the page ^](#lifecycles)

---


### Automatic user lifecycle [:octicons-tag-16:{ title="from Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460) {: #user_account_lifecycle}

Anyone who has access to the user administration can use the automatic user lifecycle.

The basis is the default settings in the system administration:

![Marked area Automatic user lifecycle with explanatory text and run time, below it the enabled toggle and the period](assets/lifecycle_user2_admin_v2_en.png){ class="shadow lightbox" title="Area Automatic user lifecycle on the page User" }

<br>

The configuration is held in two separate areas. The area "Account expiration" takes effect when an account reaches the expiry date stored for it. The area "Automatic user lifecycle" takes effect when nobody logs in to the account any more. Whichever occurs first takes effect. [:octicons-tag-16:{ title="from Release 21.1 (OO-8382)" }](https://track.frentix.com/issue/OO-8382)

The use of an account thus ends in three steps. The account expiration stands on its own, deactivation and deletion form the automatic user lifecycle:

* **Account expiration**: The expiry date is stored per account. Once it is reached, OpenOlat deactivates the account.
* **Deactivation**: If a person does not log in for the configured number of days, their account is deactivated automatically or manually.
* **Deletion**: If the account stays inactive for the configured number of days, it is deleted automatically or manually. Depending on the configuration, the deletion can also be triggered exclusively manually.

Notification emails can be configured for each step, before or after the step.

How far a single account has progressed through these steps is shown in the "Account" tab of the person, see [Manage user settings](../../manual_admin/usermanagement/Configure_User.md#automatic_user_lifecycle).

!!! info "Configuration in the system administration"

    The email notifications for all three steps as well as the periods and the automation of deactivation and deletion are configured in the system administration under:<br>
    `Administration > Life cycles > User`<br>
    [Details about the automatic user lifecycle](../../manual_admin/administration/Life_cycles_-_Administration/Account_Lifecycle.md)

[To the top of the page ^](#lifecycles)

---


### Implementation life cycle [:octicons-tag-16:{ title="from Release 20.0 (OO-8092)" }](https://track.frentix.com/issue/OO-8092) {: #implementation_lifecycle}

Anyone who plans implementations in the Course Planner wants an implementation to start and finish at the right time without setting every status change by hand. For this, an implementation passes through the status values "Preparation", "Provisional" and "Confirmed" to "Finished" or "Cancelled". For its elements, for example semesters or modules, the status "Active" is available instead of "Provisional" and "Confirmed". If you change the status of an implementation, you can change the contained elements in the same step. "Confirmed" then becomes "Active" for the elements. Both sequences together are the implementation life cycle. Unlike the other three life cycles, it does not delete anything, and it is not in the system administration under `Administration > Life cycles`.

You can set the status values manually or via the automation. Time-controlled rules of the automation refer to the begin or the end of the execution period, other rules take effect on a status change. System administrators store the rules per element type in the system administration under:<br>
`Administration > Modules > Course Planner > Tab Element types` [:octicons-tag-16:{ title="from Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

Each implementation takes over the rules of its element type or overrides them, see [Configure automation](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation). [:octicons-tag-16:{ title="from Release 21.0 (OO-9578)" }](https://track.frentix.com/issue/OO-9578)

[To the top of the page ^](#lifecycles)

---

## Notifications {: #lifecycle_messages}

So that nothing is deleted unintentionally, OpenOlat informs the affected persons before and after the individual steps, if configured.

**Notification Settings for Courses:**<br>
System administrators can enforce that owners receive an email when someone finishes or deletes their course by hand. The automatic course life cycle changes the status without sending an email.

**Notification Settings for Groups and Accounts:**<br>
For accounts, the first step is called deactivation. In addition, accounts have notifications before and after the account expiration.

- Email announcing the inactivation
- Reaction time following the announcement of the inactivation
- Customizable notification text announcing the inactivation
- Email with the information that the inactivation has been carried out
- Customizable notification text after the inactivation

- Email announcing the deletion
- Reaction time following the announcement of the deletion
- Customizable notification text announcing the deletion
- Email with the information that the deletion has been carried out
- Customizable notification text after the deletion

- Optional email copy to any address in each case

[To the top of the page ^](#lifecycles)

---


## Checklist {: #checklist}

**Group life cycle**

- [x] By system administrators: general activation and configuration in the system administration under `Administration > Life cycles > Groups`
- [x] By group managers: inactivate, reactivate, delete and restore groups under `Groups > Tab "Group management"`
- [x] Configure the notification of the affected persons

**Course life cycle**

- [x] By system administrators: general activation and configuration in the system administration under `Administration > Life cycles > Courses`
- [x] By administrators and learning resource managers: mark courses under `Authoring > Tab "Deleted"` and delete them permanently
- [x] Enforce the notification of the owners when someone finishes or deletes a course by hand

**Automatic user lifecycle**

- [x] By system administrators: general activation and configuration in the system administration under `Administration > Life cycles > User`
- [x] By anyone who has access to the user management: find accounts without a login under `User management > Delete user > Tab "Accounts without activity"`, deactivate them manually under `User management > "Account of the person" > Tab "Account"`, delete them manually under `User management > Delete user`
- [x] Configure the notification of the affected persons

**Implementation life cycle**

- [x] By system administrators: rules of the automation per element type in the system administration under `Administration > Modules > Course Planner > Tab Element types`
- [x] Per implementation: take over or override the rules of the element type under `Course Planner > Implementations > "your implementation" > Tab Settings > Automation`

[To the top of the page ^](#lifecycles)

## Further information {: #further_information}

**Mentioned on this page**<br>
[Delete (a course or learning resource) >](../../manual_user/learningresources/Course_Delete.md)<br>
[Automatic Course Life Cycle >](../../manual_admin/administration/Automatic_Course_Lifecycle.md)<br>
[Manage user settings >](../../manual_admin/usermanagement/Configure_User.md)<br>
[Automatic User Lifecycle >](../../manual_admin/administration/Life_cycles_-_Administration/Account_Lifecycle.md)<br>
[Implementations: Settings - Automation >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md)

**Further reading**<br>
[Automatic Group Life Cycle >](../../manual_admin/administration/Automatic_Group_Lifecycle.md)<br>
[Delete user >](../../manual_admin/usermanagement/Delete_User.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)

[To the top of the page ^](#lifecycles)
