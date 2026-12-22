# Module Groups {: #groups}

## Profile

Name | Groups
---------|----------
Available since | Release 8.2 (OO-291)
Controls | Who may [create groups](../../manual_user/groups/Create_Groups.md), who links groups and courses, the data privacy when members are added and leaving a group

## What is the "Groups" module for? {: #purpose}

In the Groups module, system administrators define system-wide who is allowed to create groups, which rights group managers and learning resource managers receive in the group context, and which data privacy settings apply when members are added to groups and courses.

!!! note "Navigation"
    You find the Groups module in the system administration under:<br>
    `Administration > Modules > Groups`

!!! tip "Data privacy"
    Here you also define whether adding someone to a group or a course always triggers an e-mail, see [section Data privacy](#data_privacy).

## Create groups {: #create_groups}

System administrators and group managers can always create groups. For other roles, this permission can be activated under "May create group":

* **Users with no additional role**
* **Authors**

[To the top of the page ^](#groups)

---


## Group - Resource assignment [:octicons-tag-16:{ title="from Release 8.4 (OO-513)" }](https://track.frentix.com/issue/OO-513) {: #assign_learning_resources}

Course owners and group coaches can integrate their own groups into their own courses. The following options extend this right to other roles:

* **Group managers can search and assign all courses to groups**: tick "full course referencing right granted".
* **Learning resource managers can search and assign all groups to courses**: tick "full group referencing right granted".

[To the top of the page ^](#groups)

---


## Data privacy [:octicons-tag-16:{ title="from Release 8.3 (OO-377)" }](https://track.frentix.com/issue/OO-377){:target="_blank"} {: #data_privacy}

The data privacy settings apply **equally to courses and groups**. They control how the system reacts when users are manually added to a course or group. If people enrol themselves, these settings do not apply.


### Enforce e-mail notification when invited by [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9354)" }](https://track.frentix.com/issue/OO-9354){:target="_blank"} {: #mandatory_email}

Defines per role of the **inviting** person whether an email notification must be sent when manually adding someone to a course or group. If the option is not active for a role, sending the email is optional.

Configurable roles: Users with no additional role, Authors, Learning resource managers, Question bank managers, Line managers, Education managers, Course planners, Project managers, Absence managers, Quality managers, Selectus managers, User managers, Role managers, Group managers, Principals, Administrators, System administrators.

![Role lists for enforced e-mail notification and membership confirmation, 17 roles each](assets/module_groups_privacy_v2_en.png){ class="shadow lightbox" title="Data privacy section in the Groups module" }

### Require acceptance of membership when invited by {: #accept_membership}

Defines per role of the inviting person whether a new membership becomes active immediately or whether the invited person must first accept or decline the request (pending membership).

Pending membership requests appear in the course area, in the group area, and on the info page of the course or implementation as the notification box "Accept membership requests".

!!! note "Note"

    Pending memberships occupy places in the group. If a group has 5 places and 3 people have a pending invitation, only 2 places remain available for enrolment.

Configurable roles: Users with no additional role, Authors, Learning resource managers, Question bank managers, Line managers, Education managers, Course planners, Project managers, Absence managers, Quality managers, Selectus managers, User managers, Role managers, Group managers, Principals, Administrators, System administrators.

!!! tip "Example view for a corresponding configuration for a course"

    ![Pending membership request for a course with the buttons Details, Accept and Decline, below it Later](assets/module_groups_membership_request_v1_en.png){ class="shadow lightbox" title="Dialog at the first login" }

### Members can leave group [:octicons-tag-16:{ title="from Release 10.1 (OO-1284)" }](https://track.frentix.com/issue/OO-1284) {: #leave_group}

This function defines whether members are allowed to leave "their" groups on their own. The first two checkboxes distinguish by the role of the person who created the group:

* **Allow group exit by members of groups created by users with no additional role**: applies to all groups created by a person with no additional role.
* **Allow group exit by members of groups created by authors**: applies to all groups created by an author.
* **Allow group exit configuration override by authors**: authors may override both defaults in their own groups.

[To the top of the page ^](#groups)

---


## Further information {: #further_information}

[Create Groups >](../../manual_user/groups/Create_Groups.md)<br>
[Become a group member >](../../manual_user/groups/Group_Membership.md)<br>
[Leave a group >](../../manual_user/groups/Leave_a_Group.md)<br>
[Implementations: Members >](../../manual_user/area_modules/Course_Planner_Implementations/Members.md)<br>
[Module Learning resource >](Modules_Learning_Resource.md)

[To the top of the page ^](#groups)
