# Anonymous guests and external users {: #guests_and_externals}

Not every person who is to use OpenOlat has an account of their own. In addition to registered users, OpenOlat knows two further [user types](../../manual_user/basic_concepts/User_Types.md) for this:

* **Guests** open OpenOlat anonymously, without an account, and only use the offers that are released for guests.
* **External users** receive an invitation by email to a specific course, group, portfolio or project. If the person does not yet have an account, it is created with the invitation. Such an account is valid for 180 days from the day of the invitation and then becomes inactive. A new invitation sets a new "Account expiration". If the person already has an account with the same email address, the invitation uses this account.

Here you determine whether and for which areas OpenOlat allows these accesses. You find the settings with the role system administrator in the system administration under:<br>
`Administration > Login > Anonymous and external users`

Above the view there are two buttons side by side, the segments "Anonymous user (guest)" and "External users". The active segment is highlighted, a click on the other one switches the view below.

## Anonymous guests [:octicons-tag-16:{ title="from Release 10.2 (OO-1362)" }](https://track.frentix.com/issue/OO-1362) {: #guests}

In the segment "Anonymous user (guest)" you decide on which ways guests enter OpenOlat without an account and whether they may search. Guests come in on two ways: via the button "Guest access" on the login page and via the link "External link - Guest" of a course. Each way has its own checkbox. Which courses guests open is determined by each course with its offer, see [Guest access](../../manual_user/basic_concepts/guest_access.md).

![Three checkboxes decide whether guests can log in on the login page, open course links and use the full-text search](assets/login_anonymous_external_user_tab1_v1_en.png){ class="shadow lightbox" title="Segment Anonymous user (guest) in the Login menu · 2026.12.01" }

#### Guest login on login page {: #guest_login}

With this checkbox, the login page shows the button "Guest access". Guests log in with it without an account.

#### Links for guests {: #guest_links}

A course with the offer "Guest access" shows the link "External link - Guest" in the box "Offer for guests". With this checkbox, this link opens the published course directly for guests, even without the button on the login page.

#### Full-text search for guest {: #guest_search}

With this checkbox, guests search system-wide in the courses that are released for them.

[To the top of the page ^](#guests_and_externals)

---


## External users [:octicons-tag-16:{ title="from Release 17.0.0 (OO-5208)" }](https://track.frentix.com/issue/OO-5208) {: #externals}

!!! info "frentix customers"

    The validity of 180 days for the account of external users is part of the server configuration. For frentix customers, their customer advisor at frentix takes care of the change.

In the segment "External users" you switch on the invitation for each area separately: course, groups, portfolio and project. For courses and groups, you also determine when course owners and group coaches with the author role send invitations themselves. This segment is also opened by the link "Login > Anonymous and external users" in the [Module Course](Modules_Course.md#course_related_configuration) under `Administration > Modules > Course`.

![Invitations are allowed separately for course, groups, portfolio and project; course and groups also have fields for role and author role](assets/login_anonymous_external_user_tab2_v1_en.png){ class="shadow lightbox" title="Segment External users in the Login menu · 2026.12.01" }

!!! tip "Tip"

    You find a list of all external users from all areas under `User management > User type > External user`, see [User search](../usermanagement/Search_Users.md#account-types).

### Course

External users take part in a course as soon as someone invites them in the [members management](../../manual_user/learningresources/Members_management.md#add_members_manually) of the course with "Invite external members". Here you determine whether invitations to courses are allowed and when course owners send invitations themselves.

#### Invitation external users {: #course_invitation}

With this checkbox, invitations to courses are allowed. Only then do the two following fields appear.

#### Role can invite {: #course_role_invite}

As soon as invitations to courses are allowed, administrators and learning resource managers invite external users to the courses of their organisation. The right belongs to these two roles, the checkbox "Learning resource manager" does not change this.

#### Owner with author role can invite {: #course_owner_invite}

Here you determine when course owners with the author role send invitations themselves:<br>
**For all courses activated**: in every course they own.<br>
**Must be activated per course**: only in courses in which an administrator or learning resource manager first switches on the option "Activate invitation of external users for course owners with authoring rights". It is located under `Course > Administration > Settings > Options`, see [Course Settings - Tab Options](../../manual_user/learningresources/Course_Settings_Options.md).

### Groups

External users become members of a group as soon as someone invites them in the tab "Members" of the [group administration](../../manual_user/groups/Group_Administration/index.md#members) with "Invite external members". Here you determine whether invitations to groups are allowed and when group coaches send invitations themselves.

#### Invitation external users {: #group_invitation}

With this checkbox, invitations to groups are allowed. Only then do the two following fields appear.

#### Role can invite {: #group_role_invite}

As soon as invitations to groups are allowed, administrators and group managers invite external users to groups. The right belongs to these two roles, the checkbox "Group manager" does not change this.

#### Coach with author role can invite {: #group_coach_invite}

Here you determine when group coaches with the author role send invitations themselves:<br>
**Activate for all groups**: in every group they coach.<br>
**Must be activated per group**: only in groups in which an administrator or group manager first switches on the option "Activate invitation of external users for group coaches with authoring rights". It is located under `Groups > "Group name" > Administration > Options`, see [Group Administration](../../manual_user/groups/Group_Administration/index.md#options).

### Portfolio [:octicons-tag-16:{ title="from Release 11.2.3 (OO-2549)" }](https://track.frentix.com/issue/OO-2549)

#### Invitation external users {: #portfolio_invitation}

With this checkbox, invitations in the area "Portfolio" are allowed. A binder, that is the collection in which a person organises their portfolio work, can then be shared with external persons via "Add invitation", see [Assign roles](../../manual_user/basic_concepts/Assign_Roles.md#role_assignment_invitee).

### Project

#### Invitation external users {: #project_invitation}

With this checkbox, invitations to projects are allowed. External persons then join via "Invite external members" in the [member management of the project](../../manual_user/area_modules/Project_Member_Management.md).

[To the top of the page ^](#guests_and_externals)

## Further information {: #further_information}

**Mentioned on this page**<br>
[Roles and Rights: User Types >](../../manual_user/basic_concepts/User_Types.md)<br>
[Roles and Rights: Guest access >](../../manual_user/basic_concepts/guest_access.md)<br>
[Module Course >](Modules_Course.md)<br>
[User search >](../usermanagement/Search_Users.md)<br>
[Members management >](../../manual_user/learningresources/Members_management.md)<br>
[Course Settings - Tab Options >](../../manual_user/learningresources/Course_Settings_Options.md)<br>
[Group Administration >](../../manual_user/groups/Group_Administration/index.md)<br>
[Roles and Rights: Assign roles >](../../manual_user/basic_concepts/Assign_Roles.md)<br>
[Projects: Member Management >](../../manual_user/area_modules/Project_Member_Management.md)

**Further reading**<br>
[Login: Overview >](Login/index.md)<br>
[Self-registration >](Login_Self-Registration.md)

[To the top of the page ^](#guests_and_externals)
