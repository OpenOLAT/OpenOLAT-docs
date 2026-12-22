# Members management {: #members_management}

Anyone who runs a course wants to know who takes part in it and decides who has which role and which rights in the course. You do all of this in the members management: it shows all members and groups of the course. Here you assign course roles and additional rights, contact members, organise the groups of the course, see the [booking orders](#section_booking_orders) and manage the consents to course-related terms of use and to the privacy policy. You open the members management under:<br>
`Course > Administration > Members management`

The members management can be opened by course owners, learning resource managers and administrators, [principals](../basic_concepts/Roles/index.md#org), and members with the right "Members management" or "Group management" (see [Assignment of additional rights](#additional_rights)). Which areas appear depends on the role: only course owners, learning resource managers, administrators and principals see the areas "Course Planner" and "Rights".

![Marked entry Members management in the Administration menu of a course](assets/members_management_open_v1_de.png){ class="shadow lightbox" title="Administration menu of a course" }


## Members {: #section_members}

When you open the members management, you find yourself in the "Members" area. Anyone who only has the right "Group management" lands in the "Groups" area. There you see a tabular overview of all persons who have access to the course or learning resource. With the tabs, you display all or selected course members, for example only coaches or only participants. With the filters, you additionally narrow down by role, user type or origin.

You can edit the role assignments of the persons, remove them from the course, or send them an e-mail. You can also export the member data as an Excel spreadsheet.

![Members area with preset filters by role and origin, and a table with role, institution, and last visit](assets/Mitglieder20.png){ class="shadow lightbox" title="Members area of the members management" }

If the course has many participants, you find a specific member with the search field.

You choose which columns the list shows via the cogwheel menu. Clicking on a column title sorts the list by this column.

### Preset filters [:octicons-tag-16:{ title="from Release 20.3 (OO-8514)" }](https://track.frentix.com/issue/OO-8514){:target="_blank"} {: #origin_filters}

The tabs above the table provide the following preset filters:

* **All**
* **Owners**
* **Coaches**
* **Participants**
* **Waiting list**
* **Origin: course**
* **Origin: group**
* **Origin: CPL** (CPL stands for Course Planner; visible if the course is linked to the Course Planner)
* **Search**: removes the preset filters, shows a large search field and displays all filters

In the extended filter panel (arrow icon), the selection can also be modified by:

* **Role**: Owner, Coach, Participant, Waiting list
* **User type**: Registered user, External user
* **Origin**: Course, Group, Course Planner
* **Group**: selection from the groups used in the course
* **CPL element**: selection from the Course Planner elements used in the course

The column "Origin" shows the way a person became a member of the course (course, group, or Course Planner).

### Registration, first and last visit [:octicons-tag-16:{ title="from Release 21.1.5 / 21.2.1 (OO-10226)" }](https://track.frentix.com/issue/OO-10226){:target="_blank"} {: #member_visits}

If you want to know who has never opened the course, for example to write to these people specifically, you see this directly in the list of members. Three columns show since when a person has been a member and whether they have already used the course:

* **Registration**: the date on which the person became a member.
* **First visit**: the date on which the person opened the course for the first time. The column is hidden by default; you show it via the cogwheel menu.
* **Last visit**: the date on which the person last opened the course. The column appears if one of your [organisation roles](../basic_concepts/Roles/index.md#org), that is a role of your account and independent of your role in the course, may see the last visit of other people, by default for example author. System administrators define which roles these are in the [Privacy module](../../manual_admin/administration/Modules_Privacy.md#settings).

This is how you find the members who have never been in the course: show "First visit" and click on the column title. The people without a date are then at the end of the list in both sort directions; they have never opened the course. To write to them, select them with the checkboxes at the start of the row and click on "E-mail" above the list.

Administrators see the same dates for all courses of a person in the user management, in the "Learning resources" tab of the account, see [Manage user settings](../../manual_admin/usermanagement/Configure_User.md).

### Detail view of a person {: #member_details}

If you want to know more about a member, for example since when they have been in the course or through which group they joined, open their detail view. To do so, click on the first or last name of the person or on the plus icon at the start of their row. The row expands and shows the detail view directly in the table.

At the top you see the profile picture and the name of the person, next to them small buttons, for example for the visiting card and for an e-mail. For people you coach as owner, coach or master coach, you also find the button "Open in Coaching" with the Coaching icon there. It opens the detail view of the person in Coaching, in a new browser tab. The conditions under which the button appears are described in [Coaching - People: Participants](../area_modules/Coaching_People/Participants.md#person_detail_view). [:octicons-tag-16:{ title="from Release 21.2 (OO-9951)" }](https://track.frentix.com/issue/OO-9951){:target="_blank"}

![Open in Coaching button in the expanded row of a person, next to the icons for visiting card, e-mail and chat](assets/members_management_detail_coaching_v1_en.png){ class="shadow lightbox" title="Detail view of a person in the members management of the course · 2026.12.10" }

The details of the person include the "User type". If the person has already opened the course, "First visit" is added: the date on which they opened the course for the first time, the same date as in the column "First visit". If your role may see the [last visit](#member_visits) of other people, "Last usage" (the same date as in the column "Last visit") and "Visits" are added as soon as the person has opened the course. With the button "Edit member" you change the course roles of the person, see [Edit member](#edit_user_info).

Below, a separate section follows for each way in which the person became a member. The column "Created" shows the date since when the person has been a member in this way:

* **Origin: Course**: columns Role, Created
* **Origin: Group**: columns Role, Group, Created
* **Origin: Course Planner**: columns Role, Element (the part of the offering in the Course Planner the course belongs to, for example an implementation), Reference, Product, Created

### Excel export of the origin [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9435)" }](https://track.frentix.com/issue/OO-9435){:target="_blank"} {: #origin_export}

In the Excel export of the member list, the "Origin" column lists all associated groups and Course Planner elements in full by name (comma-separated). Each person appears there in one row.

If you need the role of a person in each individual group and in each element of the Course Planner, for example to settle the work of the coaches, use the export "Memberships". It separates the roles into sheets of their own and has a column of its own with the role for each group and each element. More on this under [Memberships](Course_Archiving/index.md#memberships).


### Edit member {: #edit_user_info}

If a person in the course is to receive another role or give up a role, open the dialog of the same name in their [detail view](#member_details) with the button "Edit member". At the top it shows the details of the person with the small buttons next to the name, for a person you coach also with "Open in Coaching" (conditions see [Coaching - People: Participants](../area_modules/Coaching_People/Participants.md#person_detail_view)). Below, you set or remove the checkmarks for the course roles and confirm with "OK".

![User type, date of the first and the last opening and number of visits of the person, below them checkboxes for the course roles Owner, Coach and Participant](assets/members_management_edit_member_v1_en.png){ class="shadow lightbox" title="Edit member dialog in the members management of the course · 2026.12.10" }

There are three specific course roles:

  *  **Owner**<br>
Owners have all rights within a course and can access all menus of the [course administration](Administration/index.md). They create the course structure and usually create the OpenOlat course. The person who creates a course automatically becomes the course owner. Course owners can also add other owners to the course.

  *  **Coach**<br>
Coaches typically accompany the running course. Course coaches have access to the assessment tool, the to-dos, the statistics and the "Data collection preview", a list of the upcoming data collections for this course. If a document folder has been activated for coaches, they open it under `Course > Administration > Coach files`. Coaches also assess directly in the course. Depending on the configuration in the course editor, they may also have access to further options and functions of certain course elements.

  *  **Participant**<br>
Participants are usually the learners, or the persons who take part in an online course. They use what the owners provide for them. They open individual menus of the course administration if they receive an [additional right](#additional_rights) for this.
In [learning path courses](Learning_path_course/index.md), the [toolbar](Course_Settings_Toolbar.md) shows them their progress in percent in the top right corner.

A course member can hold multiple roles in a course at the same time. In this case, the person sees the option "Role" in the course toolbar, with which they switch roles and view the course from the perspective of the respective course role.

If the person has additional [organisation roles](../basic_concepts/Roles/index.md#org), such as learning resource manager, course planner or administrator, these are also available under "Role", and the person sees the course from the perspective of this role.

![Active role Participant, the open menu offers Owner, Coach and Course planner](assets/Rollenwechsel_20.jpg){ class="shadow lightbox" title="Role switch menu in the toolbar" }


### Adding members {: #add_members}

People can be added to a course in several ways:


* by manual entry by the course owners<br>
* by booking orders from learners (see [access configuration](../learningresources/Access_configuration.md))<br>
* by adding an OpenOlat group. All group members are then automatically added to the course.<br>
* via an implementation in the Course Planner that uses the course


### Manual entry by course owners {: #add_members_manually}

With the button "Add member", you search for specific people with an OpenOlat account or use the bulk search. A wizard guides you through the steps for adding new course members.

The bulk search is useful if you know the username, the e-mail address or the institution number of the people. This way, you also add many people to the course at once.

You add people without an OpenOlat account with the option "Invite external members" under the arrow next to "Add member". By default, the account of the invited people is valid for 180 days.

![Add member button with the additional option Invite external members in the members management](assets/Mitglieder_hinzufuegen_20.jpg){ class="shadow lightbox" title="Add member button in the members management" }

!!! tip "Tip"

    In the last step of the wizard, you compose an e-mail to the new members. In the e-mail text, you can also use variables:<br>
    ($courseDescription, $courseName, $courseRef, $courseUrl, $courseLocation, $email, $firstName, $lastName, $userName)

For system administrators: [System-wide configuration of the invitation (e-mail, accept membership) >](../../manual_admin/administration/Modules_Groups.md#data_privacy)

[To the top of the page ^](#members_management)

---


## Groups {: #section_groups}

Here you see the groups of the course and quickly get an overview of the number of participants, waiting list or access. You can add existing OpenOlat groups to the course or create new groups. Existing groups can also be removed from the course again.

Clicking on a group name or on "Edit" opens the group. This takes you directly to the administration of the group, where you edit the group.

Groups can have different functions in an OpenOlat course. Typical examples are:

  * bundling individual persons for selective releases
  * groups for group work (collaborative actions)
  * groups for organizing course-related rights management

Furthermore, certain course elements can automatically create groups, for example the [topic assignment](../learningresources/Course_Element_Topic_Assignment.md).

How groups are generally created and configured, and how group members are managed, is covered in the chapter "[Groups](../groups/index.md)".

[To the top of the page ^](#members_management)

---


## Course Planner {: #section_course_planner}

If an implementation in the [Course Planner](../area_modules/Course_Planner/index.md) uses the course, the area "Course Planner" shows the elements the course belongs to, each with its product and the number of course owners, coaches and participants. You manage the members of these elements in the Course Planner, not here.

![Course Planner area in the members management with elements and their number of owners, coaches, and participants](assets/Course_Planner_Mitgliederverwaltung.png){ class="shadow lightbox" title="Course Planner area of the members management" }

[To the top of the page ^](#members_management)

---


## Booking orders {: #section_booking_orders}

If a course has [offers](../learningresources/Access_configuration.md) with booking, that is "Freely available", "Access code" or "PayPal Checkout", the area "Booking orders" shows all booking orders of this course, each with its status. The tabs above the list narrow them down by status. What the statuses mean and which tab shows which statuses is described in [Offer types: Status of booking orders](Offer_Types.md#order_status). Whether you can change a status here is described in [Change the status manually](Offer_Types.md#order_status_change).

Booking orders exist only for a course with the usage "Standalone" that has such an offer. The members management shows the area only if access control is switched on.

![Tabs All, Open, Done, Paid, Canceled and Error, the filters Status, Offer type and Offer, below them a booking via Freely available with the status Done](assets/members_management_booking_orders_v1_de.png){ class="shadow lightbox" title="Booking orders area of the members management" }

[To the top of the page ^](#members_management)

---


## Invitations {: #section_invitations}

The area shows all people you invited to the course with the option "Invite external members" (see [Manual entry by course owners](#add_members_manually)). It appears as soon as the course has at least one invitation.

[To the top of the page ^](#members_management)

---


## Rights {: #section_rights}

Members often need additional rights without full ownership rights or another course role. You do this in the "Rights" area of the members management. There, you do not assign the rights per person, but per role in the course and per role in a group.

There, the course coaches and course participants are listed first, followed by all groups of the course, divided into coaches and participants. For each of these rows, you tick the rights.

A right never applies to a single function, but always to a whole tool, for example the course editor with all its options or the whole assessment tool.

All persons entered in the respective group in the corresponding role then use the tool with all its options in the whole course. The course rights of a group always apply to this one course only.

Instead of entering someone as an owner, you better assign individual rights in a targeted way; this is often useful or necessary for data protection reasons alone. If a person is only to use a specific tool and not coach otherwise, it is best to assign the right to the participants of a group, not to its coaches: As a group coach, the person receives further permissions.

!!! warning "Attention"

    Group coaches basically also get access to the [assessment tool](Assessment_tool_overview/index.md) and can also assess all members of the group. Furthermore, they may change the coached groups and have access to everything shared for coaches in the course.


### Assignment of additional rights {: #additional_rights}

What coaches may do in the course without these rights is described in the section [The role Coach](../basic_concepts/Roles/index.md#coach).

The following course rights can be assigned to course coaches, course participants and to the coaches or participants of a group:


#### Group management {: #right_group_management}

Anyone with this right also sees the "Administration" menu of the course. They have all actions from the "Groups" area of the members management, for example create groups, add them to or remove them from the course and send e-mails to groups, as well as the actions from the "Consents" area.

#### Members management {: #right_members_management}

Anyone with this right also sees the "Administration" menu of the course. They have all actions of the areas "Members", "Groups", "Booking orders", "Invitations" and "Consents" of the members management, but not the areas "Rights" and "Course Planner".

#### Course editor {: #right_course_editor}

Anyone with this right also sees the "Administration" menu of the course.<br>
With this right, even persons without the author role can use the course editor with all its associated functionalities. In addition, they have access to further menus such as "Files", "Reminder", "Assessment management" and "Learning area". In the assessment management, members with this right also start and finish an exam with manual start.

#### Archive tool {: #right_archiving}

Anyone with this right also sees the "Administration" menu of the course, with the entry "Archiving & Reporting": `Course > Administration > Archiving & Reporting`. Members have access to all areas of [Archiving](Course_Archiving/index.md) and thus to all course data. They can archive course content such as forum posts or test results of all participants.<br>
Weigh up granting this right carefully for data protection reasons.


#### Assessment tool {: #right_assessment_tool}

The "Administration" menu of the course with the [assessment tool](Assessment_tool_overview/index.md) also appears.<br>
Even without being entered as a coach in the course, members can assess and comment on all achievements of the participants this way. With this right, they also start and finish an exam with manual start in the assessment tool, see [Who can start and finish an exam manually](../learningresources/Assessment_mode.md#start_stop_rights).

!!! info "Important"

    However, they do not get access to the assessment in the course view this way.

    If group coaches receive this right, they see all participants of the course in the assessment tool, not only the participants of their group. They assess all of them and can reset assessment data.

#### Glossary tool {: #right_glossary_tool}

This right allows members to edit the glossary of the course. This only makes sense if a [glossary](Glossary/index.md) is assigned to the course. Members open it via the "Glossary" tool in the toolbar.

#### Statistics {: #right_statistics}

Anyone with this right also sees the "Administration" menu of the course.<br>
Members with this right get access to all statistics areas available for this course, i.e. course statistics, survey statistics, and test statistics. The data can be displayed and downloaded.

#### Assessment mode {: #right_assessment_mode}

Anyone with this right also sees the "Administration" menu of the course, with assessment management.<br>
Members may set up, edit, and delete new [assessment configurations](../learningresources/Assessment_mode.md). In the assessment management, they also start and finish an exam with manual start, see [Who can start and finish an exam manually](../learningresources/Assessment_mode.md#start_stop_rights).

#### Course database {: #right_course_db}

Anyone with this right also sees the "Administration" menu of the course.<br>
Members can create, reset, delete, and export course databases there.

[To the top of the page ^](#members_management)

---


## Consents [:octicons-tag-16:{ title="from Release 15.0 (OO-4455)" }](https://track.frentix.com/issue/OO-4455){:target="_blank"} {: #consent}

If course-related terms of use or the course-related privacy policy are [activated](Course_Settings_Disclaimer.md), this area lists the stored consents of the individual users. You revoke or delete selected consents here. When a consent is revoked, OpenOlat resets it, but the entry is retained. If someone deletes a user in OpenOlat, OpenOlat also removes all their course-related consents.

[To the top of the page ^](#members_management)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)<br>
[Module Privacy >](../../manual_admin/administration/Modules_Privacy.md)<br>
[Manage user settings >](../../manual_admin/usermanagement/Configure_User.md)<br>
[Coaching - People >](../area_modules/Coaching_People/index.md)<br>
[Course Administration: Archiving & Reporting >](Course_Archiving/index.md)<br>
[Course Administration: Overview >](Administration/index.md)<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Toolbar >](Course_Settings_Toolbar.md)<br>
[Access configuration >](../learningresources/Access_configuration.md)<br>
[Module Groups >](../../manual_admin/administration/Modules_Groups.md)<br>
[Course Element "Topic assignment" >](../learningresources/Course_Element_Topic_Assignment.md)<br>
[Groups >](../groups/index.md)<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Offer types >](Offer_Types.md)<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)<br>
[Assessment management: Assessment mode >](../learningresources/Assessment_mode.md)<br>
[Glossary >](Glossary/index.md)<br>
[Course Settings - Tab Terms of use >](Course_Settings_Disclaimer.md)

**Further reading**<br>
[Roles and Rights: Assign roles >](../basic_concepts/Assign_Roles.md)<br>
[Roles and Rights: Overview >](../basic_concepts/Roles_Rights/index.md)<br>
[Course Settings >](Course_Settings/index.md)<br>
[Course Settings - Tab Options >](../learningresources/Course_Settings_Options.md)

[To the top of the page ^](#members_management)
