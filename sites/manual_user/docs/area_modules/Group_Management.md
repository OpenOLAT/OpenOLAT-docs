# Group Management {: #group_management}

In the Groups menu, you find all groups in which you are a coach or participant, and the groups you can join. You open it by clicking "Groups" in the main navigation.

![Tabs Favorites, My groups, Inactive groups, Published groups and Search, plus the button Create group](assets/group_management_menu_participants_v1_en.png){ class="shadow lightbox" title="Groups menu in the main navigation · 2026.12.07" }


With the tabs, you display your groups, your favorite groups, your inactive groups and all published groups, or search for a specific group. With the button "Create group" you create a new group, provided you are allowed to create groups, see [Who can create a group?](../groups/Create_Groups.md#found_a_group)

* **Favorites**: Here you find the groups you have marked as a favorite.

* **My groups**: Here you find all active groups you are a member of, regardless of the role.

* **Inactive groups**: Here you find your groups with the status "Inactive". An inactive group is read-only: the members still see it, but can no longer change anything in its tools. A group becomes inactive when a coach inactivates it or when the [group life cycle](../../manual_admin/administration/Automatic_Group_Lifecycle.md) inactivates it after a certain period without activity. System administrators set up the group life cycle and its periods in the system administration.

* **Published groups**: All groups that have been published with an offer can be viewed and selected here. The table provides an overview of the number of free places, the type of offer and, where specified, the booking costs. Groups can be booked directly from the table by clicking on the links "Join" or "Add to waiting list". The coaches of a group set up an offer in the group administration, see [Tab Share](../groups/Share/index.md#booking).

* **Search**: Here you can search for a specific group.

## Management tools

You open a single group in every list by clicking its name.

If several groups are to be edited together, the relevant checkboxes can be selected in the first column. Click on the checkbox in the title row to select or deselect all groups. Buttons for joint editing then appear directly above the list.

![Two selected groups and above them the buttons Duplicate, Merge, Manage members, Configure, Send E-mail, Inactivate and Delete](assets/group_management_my_groups_v1_en.png){ class="shadow lightbox" title="My groups tab in the Groups menu · 2026.12.07" }

After selecting one or more groups, you can perform the following actions:

* **Duplicate**: Duplicating groups spares you the individual manual configuration of the [group tools](../groups/Using_Group_Tools.md) if these are to be identical in all groups.
* **Merge**: Selected groups are merged into one group after you have selected the target group in the following dialog. The members of the other groups are added to the target group, and the other groups are deleted. At least 2 groups must be selected for this.
* **Manage members**: You remove members from the selected groups, add users as coaches or participants, or put them on the waiting list.
* **Configure**: Define which tools are used in the selected groups. In a next step, you can also link the groups to courses. The members of a linked group are then also members of the course.
* **Send E-mail**: Send e-mails to several groups at the same time in this way.
* **Inactivate**: The group receives the status "Inactive" and is read-only. The group life cycle also performs this step when a group is not used for a longer time.
* **Delete**: The group receives the status "Deleted". Group managers find it in the segment "Group management" under "III. Deleted groups". There they can reactivate the group or delete it permanently, or the group life cycle deletes it permanently after its period. If the group is linked to a course, only the group is deleted, not the course.

!!! info "Important"

    The actions only apply to the selected groups in which you are a coach. OpenOlat skips a selected group in which you are only a participant. In addition, the buttons "Duplicate", "Merge", "Inactivate" and "Delete" only appear if you are allowed to create groups.

---

## Group management for group managers

If you have the role group manager or administrator, two buttons appear side by side at the top of the Groups menu: the segments "Groups" and "Group management". The active segment is highlighted, and a click on the other one switches the view below. The role group manager applies organisation-wide and is assigned in the user management, see [Assign roles](../basic_concepts/Assign_Roles.md).

The three arrows at the top of the segment "Group management" show the three steps of the group life cycle: active, inactive and deleted groups. Each arrow names the configured method and the period until the next step. The method is automatic or manual, with or without reaction time. The reaction time is the number of days between the warning by e-mail and the step. Tabs such as "Longer without activity" or "To inactivate" narrow down the list below further.

![The three steps of the group life cycle, Active, Inactive and Deleted groups, each with method and period](assets/group_management_menu2_groupmanager_v1_en.png){ class="shadow lightbox" title="Group management segment in the Groups menu · 2026.12.07" }

Here, group managers additionally see all groups of the system, published and unpublished, and can manage these groups to the same extent as group coaches manage their own groups.

Group managers can also find and delete groups without members and without a linked course. They can also start the steps of the group life cycle manually, for example the inactivation or the deletion, and reactivate inactive or deleted groups. You can find more information on the page [Automatic Group Life Cycle](../../manual_admin/administration/Automatic_Group_Lifecycle.md) in the administration manual.

In addition, group managers can also change the quota, i.e. the maximum storage space, of the "Folder" tool of a group, provided the tool is switched on in the group:<br>
`Group > Folder > Menu with the three dots > "Edit quota"`

![Entry Edit quota in the three-dot menu of the folder toolbar](assets/Grupppe_Ordner_Gruppenverwalter_en.jpg){ class="shadow lightbox" title="Folder tool of a group" }

[To the top of the page ^](#group_management)

---


## Further information {: #further_information}

[Create Groups >](../groups/Create_Groups.md)<br>
[Automatic Group Life Cycle >](../../manual_admin/administration/Automatic_Group_Lifecycle.md)<br>
[Group Administration >](../groups/Group_Administration/index.md)<br>
[Share a group >](../groups/Share/index.md)<br>
[Group tools >](../groups/Using_Group_Tools.md)<br>
[Roles and Rights: Assign roles >](../basic_concepts/Assign_Roles.md)<br>
[Life cycles: Overview >](../../manual_admin/administration/Life_cycles_-_Administration/index.md)

[To the top of the page ^](#group_management)
