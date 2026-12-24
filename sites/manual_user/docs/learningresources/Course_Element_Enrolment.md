# Course Element "Enrollment" {: #enrolment}

## Profile

Name | Enrollment
---------|----------
Icon | :o_icon_o_en_icon:
Available since | Release 7.1 or earlier
Functional group | [Administration and organisation](Course_Elements/Administration_and_Organisation/index.md)
Purpose | self registration of participants in groups
Assessable | no
Specialty / Note |


With the course element "Enrollment" the participants enrol themselves in one or more groups of the course, for example in an exercise group. This saves you distributing the persons to the groups by hand.

![For each group, participants see the description, the places taken and the status and enrol directly in the row with "Enroll"](assets/course_element_enrolment_view_v1_en.png){ class="shadow lightbox" title="Course element Enrollment as seen by participants · 2026.12.24" }

In the tab "Configuration", under "Learning groups", you define between which groups the participants choose:<br>
`Course > Administration > Course editor > Course element "Enrollment" > Tab "Configuration"`

With "Select" you add existing groups, with "Create" you create new groups directly in the tab. At least one group or one [learning area](Learning_Areas.md) is required. With "Remove" you take a group out of the selection; it remains in the course. You edit existing and newly created groups in the [member management](../learningresources/Members_management.md).

If you switch on "Allow custom order", arrows appear in the table of the groups. With them you determine the order in which the participants see the groups.

With "Allow multiple enrollments" you define whether participants may enrol in several groups. Under "Number of groups" you then enter how many.

With "Delisting permitted" you define whether enrolled participants can delist from a group again. Save the settings with "Save". Participants see them as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.

![Two groups with a maximum of 12 places each are available; participants enrol in one of them and delist again themselves](assets/course_element_enrolment_config_v1_en.png){ class="shadow lightbox" title="Course editor, Enrollment, tab Configuration · 2026.12.24" }

How many places a group has, whether it keeps a waiting list and whether persons move up from the waiting list automatically, you define in the group itself: `Group > Administration > Description`, settings "Maximum number of participants", "Waiting list" and "Moving up automatically".

!!! tip "Tip"

    In the list of the enrolment, the participants open the visiting card of each group by clicking on its name, a page with the description of the group. A meaningful description helps them choose. If you wish, the visiting card also shows who is already in the group. To do so, switch on the options "All users can see coaches" and "All users can see participants". You find them in the group in the tab "Members": `Group > Administration > Members`, see [Group Administration](../groups/Group_Administration/index.md#display_members).

!!! tip "Tip"

    With learning areas you offer several groups at once: a learning area combines groups of the course, and the participants choose between all groups of the selected learning areas. You create learning areas under `Course > Administration > Learning areas` and assign groups to them there. The field "Learning areas", in which you select them, then appears in the tab "Configuration".

## Participant view

With "Enroll" you become a member of a group. Depending on the configuration, you enrol in only one group or in several groups. After enrolling, you find your groups on the right in the menu "My course".

Before enrolling, you take a closer look at each group: the name of the group in the list is a link and opens the visiting card of the group with the "Group information". If the display of members for all users is switched on in the group, the visiting card also shows the entry "Members" with the coaches, participants or the waiting list of the group. If you are already a coach or participant of the group, the link opens the group itself. [:octicons-tag-16:{ title="from Release 9.2 (OO-867)" }](https://track.frentix.com/issue/OO-867)

If a group is full, you put yourself on the waiting list, depending on the configuration of the group. If moving up automatically is switched on for the group, you move up into the group as soon as a member leaves the group.

If delisting is permitted in the course element, you delist at the same place with "Delist". If "Delist" is missing and you have enrolled by mistake, contact the owners or coaches of the course.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Learning areas >](Learning_Areas.md)<br>
[Members management >](../learningresources/Members_management.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Group Administration >](../groups/Group_Administration/index.md)

**Further reading**<br>
[Create Groups >](../groups/Create_Groups.md)<br>
[Become a group member >](../groups/Group_Membership.md)<br>
[Leave a group >](../groups/Leave_a_Group.md)

[To the top of the page ^](#enrolment)
