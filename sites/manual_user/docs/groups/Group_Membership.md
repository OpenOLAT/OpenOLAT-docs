# Become a group member {: #group_membership}

There are various ways in which people can become a member of a group. The following questions arise:

**Who adds the member to the group?**

Possible options are:

1)	The person adds themselves
2)	The group coach adds members
3)	Administrative roles such as user managers or group managers add people
4)	Automatic assignment via an external system

**Where does the assignment take place?**

Possible options are:

* a)	Directly in the group
* b)	In a course associated with the group
* c)	In other OpenOlat system areas
* d)	Outside OpenOlat

Both aspects can be combined as follows:

## 1a) The person adds themselves to the specific group {: #by_yourself}

![Highlighted "Join" button for a bookable group with access code in the list of published groups](assets/group_membership_offer_v1_de.png){ class="shadow lightbox" title="Published groups tab in the Groups area" }

For this, group coaches set up an offer in the group, under: `Group > Administration > Share`

![Button "Add offer" with the options Access code and Freely available, below it the notice that no offer has been created yet](assets/Gruppe_Freigabe.png){ class="shadow lightbox" title="Share tab of the group" }

Several options are available for the offer:

"Freely available" creates a booking without a password. Interested users join the group directly after booking. With the "Access code" option, a password is set for access and the user must enter the previously communicated password when booking. This is useful if not everyone should be given access to a group, but people should add themselves. Depending on the configuration by the system administrators, the "PayPal Checkout" option is also available. With this offer, the resource can be booked for a fee via PayPal.

![Choice between the offers Freely available and Access code and the paid PayPal Checkout](assets/Gruppe_Angebot_hinzufuegen.png){ class="shadow lightbox" title="Add offer dialog" }

**Where do users find groups they can book?**

Users find groups with offers in the "Published groups" tab. With a click on "Join" they book an offer and become members of the group.

![Highlighted "Join" button for a bookable group with access code in the list of published groups](assets/group_membership_offer_v1_de.png){ class="shadow lightbox" title="Published groups tab in the Groups area" }


### Overbooking {: #overbooking}

If the group size has been limited, participants who want to join a group in which all places are already taken can be placed on a waiting list. (See [Create groups](Create_Groups.md#foreseen-number-of-participants)).

In the event of overbooking, corresponding notices appear, e.g.:

![Notice "Free places for group participants: -1 of 3 (overbooked)" above the member list](assets/group_membership_overbooking1_v1_de.png){ class="shadow lightbox" title="Members tab of the group" }

[To the top of the page ^](#group_membership)

## 2a) Group coaches add people directly to the group {: #add_groupmember}

As a group coach, select or create the desired group and open in it: `Group > Administration > Members`. There you add further participants and coaches with "Add member".

![Button "Add member" with the entry "Invite external members" above the member list of the group](assets/group_membership_add_member_group_v1_en.png){ class="shadow lightbox" title="Members tab of the group · 2026.12.18" }

OpenOlat authors additionally have the "bulk search" available when adding members. This way, people whose OpenOlat ID or e-mail address is known can be added directly and quickly.
Authors also have the option of inviting "external members" who do not yet have an OpenOlat account into the group. To do this, the specific e-mail addresses of the persons must be entered.

### Adding a person to several groups at once {: #add_several_groupmembers}

Group coaches can also add a person directly to several groups, e.g. if an assignment to several groups is necessary for a study programme. To do this, go to the group area and select all groups to which the person is to be added. The prerequisite is that you are also a coach of the respective groups. Several buttons appear.

![Three selected groups, above them the buttons for the selection, among them "Manage members"](assets/group_membership_select_several_groups_v1_en.png){ class="shadow lightbox" title="My groups tab in the Groups area · 2026.12.18" }

Select "Manage members" here. A pop-up menu opens in which the members of all selected groups are listed together. Use "Add coach" and "Add participant" to add further people to all selected groups. Use "Add to waiting list" to place them on the waiting list of these groups instead.

![Buttons "Add coach", "Add participant" and "Add to waiting list" above the members of the selected groups](assets/group_membership_manage_members_v1_en.png){ class="shadow lightbox" title="Manage members dialog · 2026.12.18" }

If a new member still has to accept the membership, you see this under `Group > Administration > Members`. The column "Role" then shows, for example, "Group member (Acceptance pending)". If the group is linked to a course, the same information also appears under `Course > Administration > Members management`. Whether an acceptance is required depends on your system-wide role, for example author or group manager. System administrators determine this for each of these roles in the [Module Groups](../../manual_admin/administration/Modules_Groups.md#accept_membership).

![Highlighted role "Group member (Acceptance pending)" for a newly added member](assets/group_membership_confirm_when_several_members_added_v1_en.png){ class="shadow lightbox" title="Members tab of the group · 2026.12.22" }

[To the top of the page ^](#group_membership)

## 1b) The person adds themselves to a group within a course

Courses and groups can be linked to each other. Linked means that the group is assigned to the course. In the course, you link a group in the [members management](../learningresources/Members_management.md#section_groups) under `Course > Administration > Members management > Groups` with "Create group" or "Add group". In the group, it works the other way round under `Group > Administration > Courses` with "Add course", described in the [Group Administration](Group_Administration/index.md#courses). The member list of the course shows the members of a linked group with the role "Group participant" or "Group coach".

If a group is linked to a course, people can also add themselves to a group at certain points within the course.

Specifically, this works via the course elements ["Enrollment"](../learningresources/Course_Element_Enrolment.md) and ["Topic assignment"](../learningresources/Course_Element_Topic_Assignment.md). The two course elements work differently:

- **Enrollment**: Participants choose from groups that already exist before the enrolment. The author selects them from the groups of the course in the tab "Configuration" of the course element or creates new ones there. Participants enrol in one of these groups with "Enroll" and are then members.
- **Topic assignment**: OpenOlat automatically creates a group for each new topic. Whoever receives a topic becomes a member of this group, depending on the configuration either immediately or only when the topic authors accept the person. Topic authors are the people who are responsible for a topic and accept the applications for it.

![List of learning groups with occupied places, status and the links "Enroll" and "Delist" per group](assets/group_membership_course_enrollment_v1_en.png){ class="shadow lightbox" title="Enrollment course element in the course · 2026.12.18" }

[To the top of the page ^](#group_membership)




## 2b) Course owners add people to a course-related group

As described under 1b), course owners link a group to the course in the members management of the course. Persons with the right ["Members management"](../learningresources/Members_management.md#right_members_management), which course owners grant in the section "Rights" of the members management, may do the same. There, under `Course > Administration > Members management > Groups`, they create a new group with "Create group" or link an existing group with "Add group".

![Buttons "Create group" and "Add group" above the list of the course's groups](assets/group_membership_course_members_management_groups_v1_en.png){ class="shadow lightbox" title="Groups submenu of the members management · 2026.12.18" }

Via the displayed group name, you can access the group and then, as described under 2a), add people as a group coach.

Another option in the course is via the course's member list: `Course > Administration > Members management > Members`. Here you can assign one or more course members to the groups linked to the course.

![Course roles of a member and below them the groups of the course, each with a checkbox for coach, participant and waiting list](assets/group_membership_edit_member_groups_v1_en.png){ class="shadow lightbox" title="Edit member dialog in the members management · 2026.12.18" }

If you select several course members, for example, they can be assigned as participants or coaches to all groups available in the course via the "Edit" button that appears.

![Group memberships of several selected course members with "Add" and "Remove" for all groups at once, below them each group with a tick and a cross for coach, participant and waiting list](assets/group_membership_edit_several_members_v1_en.png){ class="shadow lightbox" title="Edit member dialog for several course members · 2026.12.18" }

The changes are then displayed again for review and an e-mail notification can also be sent.


[To the top of the page ^](#group_membership)

## 3c) Assigned by persons with OpenOlat system roles

Certain people who are not group coaches of a group themselves can also add group members at an administrative level. This includes people with the OpenOlat role of group manager, user manager or administrator.

### Adding group membership in the user administration {: #add_groupmembers_in_usermanagement}

User managers can view existing group memberships and add new ones after opening the profile of a specific person in the "Groups" tab.

![Tab "Groups" of a person in the user management with the existing group memberships and the button for adding the person to further groups](assets/group_membership_by_user_management_v1_en.png){ class="shadow lightbox" title="Account profile in the user management · 2026.12.18" }

### Adding group membership in the group administration

In the "Groups" area, group managers and administrators additionally see the segment "Group management" with all groups. Select the groups there and click "Manage members". How to add people afterwards is described in [Adding a person to several groups at once](#add_several_groupmembers).

![Three phases of the group life cycle, below them the groups with the number of coaches and participants](assets/group_membership_group_management_v1_en.png){ class="shadow lightbox" title="Segment Group management in the Groups area · 2026.12.18" }

[To the top of the page ^](#group_membership)


## 4d) Automatically created group memberships - managed {: #add_groupmembers_automatically}

!!! info "Contact"

    If you have questions, contact your organisation.

If certain people are already grouped together in another system (e.g. HR software), these group memberships can also be mapped in OpenOlat. However, this requires middleware (Syncher), which can then automatically assign users to specific OpenOlat groups.

[To the top of the page ^](#group_membership)


---


## Accept or decline membership requests [:octicons-tag-16:{ title="from Release 20.3 (OO-9156)" }](https://track.frentix.com/issue/OO-9156){:target="_blank"} {: #reservation}

If you have been assigned to a course, group or educational product with a reservation requirement, the notification box **"Accept membership requests"** automatically appears in the group area. The box is collapsible and shows a card view with one entry per group.

The notification box is displayed as long as there are pending requests. It informs you that you have been invited to a group and prompts you to accept or decline the membership request.

**Example view** of the notification box for an invited user:
![Notification box "Accept membership requests" with the "Accept" and "Decline" buttons](assets/groups_membership_request_v1_en.png){ class="shadow lightbox" title="Dialog when logging in the first time" }

The following actions are available for each pending request:

- **Accept** (checkmark icon): Accepts the membership request. You are added as a member of the group.
- **Decline** (X icon, red): Declines the membership request.
- **Details**: Opens a lightbox with the description and the membership list of the group.

!!! note "Note"

    The notification box also appears on first login if both course and group requests are pending. In this case you see both panels (course and group) at the same time. Use the "Later" action to postpone processing to a later time.

Membership requests can also be accepted or declined directly on the info page of a course or educational product. There, the notification box is not collapsible.

For system administrators: [System-wide configuration of the invitation >](../../manual_admin/administration/Modules_Groups.md#data_privacy)

[To the top of the page ^](#group_membership)


---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Create Groups >](Create_Groups.md)<br>
[Members management >](../learningresources/Members_management.md)<br>
[Group Administration >](Group_Administration/index.md)<br>
[Course Element "Enrollment" >](../learningresources/Course_Element_Enrolment.md)<br>
[Course Element "Topic assignment" >](../learningresources/Course_Element_Topic_Assignment.md)<br>
[Module Groups >](../../manual_admin/administration/Modules_Groups.md)

**Further reading**<br>
[Group tools >](Using_Group_Tools.md)<br>
[Leave a group >](Leave_a_Group.md)<br>
[Configure LTI access to a group >](LTI_Share_groups.md)

[To the top of the page ^](#group_membership)
