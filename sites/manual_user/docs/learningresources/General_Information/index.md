# General Information {: #general_information}

:octicons-device-camera-video-24: **Video introduction (German)**: [OpenOlat Funktionsprinzipien](<https://www.youtube.com/embed/M-JkSAFN298>){:target="_blank"}

With OpenOlat courses you map different event formats, for example lectures, seminars, online tutorials or group puzzles. You also implement different types of learning, for example problem-based, cooperative or self-organized learning. For this you use any number of [course elements](../Course_Elements/index.md) in any order and align the course with your didactic concept.

## Profile

Name | Course
---------|----------
Icon | :o_icon_o_CourseModule_icon:
Available since | Release 7.1 or earlier
Purpose | Bring learning content, activities and assessments together in a structure of course elements

To create courses, you need the [role](../../basic_concepts/Roles/index.md) "Author". If you do not have it, contact your organisation.

## The course cycle at a glance {: #course_lifecycle}

A course goes through seven steps, from creating to deleting. Each step names the place where you act in OpenOlat and the page with the details.

### 1. Create course {: #stage1}

Everything starts with the learning resource Course. You create it in the authoring area via `Authoring > Create > Course` and choose the course design. "With learning path" guides the participants through the course in a fixed sequence, "With learning progress" shows their progress without a fixed sequence. Both result in a [learning path course](../Learning_path_course/index.md). "Classic" results in a conventional course, without learning progress and without a fixed sequence. If you or your organisation have prepared templates, choose "Course from template" in the same menu instead. A template is a prepared course with the usage "Template", a template for course content without its own members management. You choose the usage when you create a course, in the same dialog as the course design. OpenOlat creates your course as a copy of it, and the template itself remains unchanged. [:octicons-tag-16:{ title="from Release 20.2 (OO-8897)" }](https://track.frentix.com/issue/OO-8897)

![Entry Course as the first entry in the opened Create menu](../assets/create_course_v1_en.png){ class="shadow lightbox" title="Create menu in the authoring area · 2026.11.18" }

For more information, see the pages [Creating Courses](../Creating_Course.md), [My first course](../../../manual_how-to/my_first_course/my_first_course.md), [Creating learning path courses](../Creating_learning_path_courses.md) and [Learning resources](../index.md).

### 2. Set up, design, publish course {: #stage2}

You implement your course in the course editor: you select the suitable course elements, create learning resources if necessary and configure everything as desired. You open the course editor via `Course > Administration > Course editor`. With "Publish" in the toolbar of the course editor, you transfer your changes to the course. Participants see them as soon as the course has the status "Published" (step 4).

![Entry Course editor below Settings and Members management, followed by Files](../assets/course_editor_open_v1_en.png){ class="shadow lightbox" title="Administration menu in the course toolbar · 2026.11.18" }

For more information, see the pages [Course elements at a glance](../Course_Elements/index.md), [Course editor tools](../Using_additional_Course_Editor_Tools.md), [Learning path course - Course editor](../Learning_path_course_Course_editor.md), [Learning resources](../index.md), [Course elements in the Course editor](../General_Configuration_of_Course_Elements.md) and [Course Settings](../Course_Settings/index.md).

### 3. Set up access {: #stage3}

Who may open your course is defined in the settings of the course, above all in the "Share" tab:<br>
`Course > Administration > Settings > Tab "Share"`

![Entry Settings as the first entry in the opened Administration menu, next to it the status Published](../assets/course_settings_open_v1_en.png){ class="shadow lightbox" title="Administration menu in the course toolbar · 2026.11.30" }

In learning path courses, you release individual course elements for a limited time: select the course element in the course editor and set a "Release date" and a "Due date" in its "Learning path" tab. With the checkbox "Relative dates", you set both dates in days after an event, for example after the first course visit or after the enrolment of the participants. You find the tab as soon as you have clicked the course element in the course editor:<br>
`Course > Administration > Course editor > "Title of the course element" > Tab "Learning path"`<br>
The date fields are available for the individual course elements, not for the course element "Structure". The top entry in the course editor is also a course element "Structure" and has no date fields.

For more information, see the pages [Access configuration](../Access_configuration.md) and [Course Settings](../Course_Settings/index.md).

### 4. Publish course [:octicons-tag-16:{ title="from Release 13.0 (OO-3584)" }](https://track.frentix.com/issue/OO-3584) {: #stage4}

When the course is ready, set the status to "Published" in the course toolbar, the bar above the course content. All members then open the course, that is owners, coaches and participants. A newly created course has the status "Preparation". In this status and in the status "Review", only the owners among the members have access, for example you as the person who created the course. You set the status "Review" when the preparation is complete and the content is being checked. In the status "Access for coach", the coaches have access as well. You define who becomes a member in the "Share" tab (step 3) and in the [members management](../Members_management.md).

![Values Preparation, Review, Access for coach and Finished, current status Published](../assets/course_state_v1_en.png){ class="shadow lightbox" title="Status menu in the course toolbar · 2026.11.30" }

For more information, see the page [Access configuration](../Access_configuration.md).

### 5. Run and assess the course {: #stage5}

While the course is running, you assess the participants in the assessment tool and give them feedback: `Course > Administration > Assessment tool`. In addition, you coach the course, for example with posts in the forum. You manage the events and absences of the participants in the same menu under "Events and absences". The menu shows this entry as soon as you have switched on the "Event & absence management" in the course:<br>
`Course > Administration > Settings > Tab "Execution"`

![Entry Assessment tool below Course editor and Files, further down Events and Absences](../assets/course_assessment_tool_v1_en.png){ class="shadow lightbox" title="Administration menu in the course toolbar · 2026.11.18" }

For more information, see the pages [Course Operation](../Administration/index.md) and [Events and absences](../Events_and_absences.md).

### 6. End course [:octicons-tag-16:{ title="from Release 11.2 (OO-2043)" }](https://track.frentix.com/issue/OO-2043) {: #stage6}

Once the course is over, set the status to "Finished" in the course toolbar. After that, everyone opens the course read-only, including owners, coaches and people with an administrative role such as administrator. Changes are no longer possible. Whoever opens the course sees the note "This course is finished and can therefore no longer be edited or updated." below the toolbar. If you need the course again, set the status back in the same menu, for example to "Published".

What the participants see depends on the setting "Access for participants in status "Finished"": with "Read-only", they also open the course read-only; with "No access", they no longer open it. By default, "Read-only" applies. System administrators define a different default for all courses in the system administration, in the [module Learning resource](../../../manual_admin/administration/Modules_Learning_Resource.md#tab_accesss): `Administration > Modules > Learning resource > Tab "Access"`<br>
You change this setting for your course also in the status "Finished", although the course is otherwise only open read-only:<br>
`Course > Administration > Settings > Tab "Options"` [:octicons-tag-16:{ title="from Release 21.0 (OO-9298)" }](https://track.frentix.com/issue/OO-9298)<br>
Select "Override" there and then "Read-only" or "No access". With "Adopt system default", your course adopts the default for all courses, which OpenOlat shows in brackets after the option.

![Status Finished, below it the note that the course can no longer be edited](../assets/course_state_finished_v1_en.png){ class="shadow lightbox" title="Status in the course toolbar · 2026.11.30" }

For more information, see the pages [Access configuration](../Access_configuration.md) and [Course Settings - Tab Options](../Course_Settings_Options.md).

### 7. Delete course {: #stage7}

If you no longer need a course, delete it via `Course > Administration > Delete`. OpenOlat removes the coaches, participants and persons on the waiting list. Afterwards, only the owners as well as learning resource managers and administrators have access. Deleted courses have the status "Deleted" and are in the "Deleted" tab of the authoring area. There [you restore a course if necessary](../Course_Delete.md#restore). In the other tabs, the "Status" filter with the option "Deleted" shows the deleted courses.

![Find deleted courses: the option Deleted in the opened Status filter or the tab Deleted](../assets/authoring_filter_status_trash_v2_en.png){ class="shadow lightbox" title="Tab My courses in the authoring area · 2026.12.23" }

For more information, see the pages [Delete (a course or learning resource)](../Course_Delete.md) and [Authoring - Overview](../../area_modules/Authoring/index.md#authoring-deleted).

## Plan the course {: #tip}

!!! tip "Before you create your OpenOlat course"

    First think about what you want to achieve with the course.

    The structure of your course depends on your didactic concept, the goals and the framework conditions. On this basis, you decide whether a conventional course or a learning path course is the right choice for you. If in doubt, choose the conventional course: via `Course > Administration > Duplicate as learning path` you later create a copy of it as a learning path course, provided that the learning path course supports all course elements it contains. The conventional course remains unchanged. This copy only works in one direction: from the conventional course to the learning path course.

    After deciding on a course design, choose the course elements with which you reach your goal and implement your course concept. Bundle content that belongs together so that participants find their way around the course easily. When the structure is clear, prepare the learning content, additional files (HTML pages, PDF files, [CP learning content](../CP_Administration/index.md), etc.) and everything else you need for use in the learning platform.

[To the top of the page ^](#general_information)

---

## Role change [:octicons-tag-16:{ title="from Release 15.0 (OO-4285)" }](https://track.frentix.com/issue/OO-4285) {: #role_change}

With the role change, you check for yourself how participants experience your course: you see the course from their point of view, for example the flow of the course elements "Task", "Group task", "Check list" or "Participant folder". The "Role" menu on the right of the toolbar, the bar above the course content, shows the role in which you are currently viewing the course. If you created the course, this is the "Owner" role. As owner, coach or CPL master coach, that is as master coach of an implementation in the Course Planner (CPL), you switch in the same menu under "Switch to" to the "Participant view", as long as you are not a participant in the course yourself. If you are also a participant, choose the role "Participant" under "Roles" instead. With the button "Leave participant view" below the toolbar, you return to your previous role.

![Role Owner, opened with the entry Participant view below Switch to](../assets/course_role_switch_v1_en.png){ class="shadow lightbox" title="Role menu in the course toolbar · 2026.11.18" }

In the participant view, you are not entered as participant. What you work on in the course elements, for example a test, OpenOlat still saves under your name. In the assessment tool, these entries appear when you switch on "From participant view" under "Participants" (see [Assessment tool: Participants](../Assessment_tool_tab_Users.md)). Coaches only see their own entries from the participant view there. If you later give up your membership in the course, the entries remain and appear under "Non-member".

If you have other roles for the course, as member or in an administrative role such as administrator (see section [Initial role when opening a course](#initial_role)), they are in the same menu under "Roles", and you switch to the corresponding view.

You are a member of a course as owner, coach or participant. You are entered directly in the course or via an implementation in the [Course Planner](../../area_modules/Course_Planner/index.md), as coach or participant also via a [group](../../groups/index.md). An implementation is the concrete run of an educational offering with a period, members and courses. The menu shows one entry "Coach" and one entry "Participant", regardless of which of these ways you are entered.

### Initial role when opening a course [:octicons-tag-16:{ title="from Release 19.1 (OO-8231)" }](https://track.frentix.com/issue/OO-8231) {: #initial_role}

When you open a course, OpenOlat chooses your role itself. Your roles as member take precedence over all other roles, by default in the order owner, coach, participant. Anyone who owns or coaches a course therefore sees it in this role when opening it and switches to the participant view if necessary. If you are entered in the course only as participant, OpenOlat opens it in the "Participant" role, even if you also have an administrative role. This way you experience the course as it is intended for you as participant.

System administrators define the order of the three member roles for all courses, in the system administration in the [module Learning resource](../../../manual_admin/administration/Modules_Learning_Resource.md), section "Default role priority":<br>
`Administration > Modules > Learning resource > Tab "Settings"`

Without a membership, you open a course if you have one of the following administrative roles for it. The organisation roles apply to the courses that are assigned to the organisation in which you have the role. Which organisations a course is assigned to is shown in its settings in the "Share" tab under [Administrative access](../Course_Settings_Share/index.md#section_share_admin_access). If you have several of these roles, OpenOlat chooses the first one in this order. This order is fixed, the "Default role priority" only orders the member roles.

1. **Principal**: Organisation role with the same reach as administrator, but read only.
2. **Course planner**: Organisation role for the Course Planner, the tool with which an organisation plans its educational offering in products and implementations. Product owners and element owners of the Course Planner also open the course in this role if the course belongs to their product or element.
3. **Learning resource manager**: Organisation role for managing the courses and learning resources of the organisation.
4. **CPL master coach**: Role from the Course Planner (CPL). Master coaches look after a whole implementation, across all courses of the implementation. They open the course from the status "Access for coach" (see [step 4](#stage4)).
5. **Administrator**: Organisation role with access to all areas of the organisation.

For example, if you are learning resource manager and administrator, OpenOlat opens the course in the role "Learning resource manager". In the course, both roles have the same rights as owners. In the roles "Principal", "Course planner" and "CPL master coach", you see the contents and members of the course, but change nothing. Settings and course editor are opened by owners, learning resource managers and administrators. You switch to another of your roles via the "Role" menu. What the individual roles may do is described on the pages [Roles](../../basic_concepts/Roles/index.md#org) and [Course Planner](../../area_modules/Course_Planner/index.md#roles_rights).

The "Role" menu offers the "Participant view" only to owners, coaches and CPL master coaches. If you open a course as administrator or learning resource manager without a membership, it is therefore not in the menu. To see such a course as participants see it, enter yourself as owner or coach:

1. If the "Role" menu shows a role that opens read-only, for example "Principal", first switch there to the role "Administrator" or "Learning resource manager". Of your administrative roles, only these two add members. If you have neither of these two roles, ask an owner of the course to enter you.
2. Enter yourself as owner or coach in the members management with "Add member": `Course > Administration > Members management`<br>
   "Add member" opens a wizard with several steps. If the course has a [usage](../Course_Settings_Share/index.md#section_usage) other than "Standalone", for example "Use in Course Planner", the wizard only offers the role "Owner".<br>
   In the last step of the wizard, the "E-mail notification" is switched on, and the mail goes to yourself. If you do not need it, switch it off. If you are entered as coach, participants see you in the course element "Participant list" under "Coach". The course element lists owners under the label "Course administrator" if this is switched on in its configuration.
3. Close the course with the cross on the right in the line of the course title and open it again. OpenOlat now shows it in your new member role, and the "Role" menu offers the "Participant view" under "Switch to".

If you no longer need the membership, remove yourself again in the members management. Here, too, a notification is preselected; here it is called "Notify member". If you are the only owner, OpenOlat does not allow the removal, because every course needs at least one owner.


<details>
    <summary>Special case: Behaviour when enrolling in a group (course element "Enrollment")</summary>

    <b>Situation:</b> <br>
    - Your course contains the course element "Enrollment". As owner, you switch to the participant view via the "Role" menu. Below the toolbar, the note "You are in the participant view. Activities in the course elements are saved." then appears with the button "Leave participant view".<br>
    - You enrol in a group in the course element "Enrollment" and thereby take a place in the group.<br>
    <b>-></b> OpenOlat immediately switches to the "Owner" role, and the note disappears (explanation below). The "Role" menu now shows the role "Participant" instead of the participant view. If you switch to this role, no note appears, because you are now actually a participant of the course.<br>
    - If you call up the course again, nothing changes: OpenOlat opens it in the "Owner" role, and the participant view is missing from the "Role" menu.<br>
    - The participant view is only available again when you are no longer a member of the group and call up the course again. You leave the group in the course element "Enrollment" with "Delist", provided that the checkbox "Delisting permitted" is selected: <code>Course > Administration > Course editor > Course element "Enrollment" > Tab "Configuration"</code><br>
    Otherwise, you remove your membership in the group in the members management of the course: <code>Course > Administration > Members management</code><br>
    If the number of participants of a group is limited and the group is full, further persons enter themselves on its waiting list, provided that the group offers a waiting list. Whether someone then moves up from the waiting list is defined by the group itself, with the options "Waiting list" and "Moving up automatically": <code>Course > Administration > Members management > Groups > "Group name" > Administration > Tab "Description"</code><br>
    In the table of groups, the link "Edit" in the row of the group opens the tab "Description" directly.
    <br><br>
    <b>Explanation:</b> <br>
    In the participant view, you see the course like participants without being entered as participant in the members management. With the enrolment, you become a participant of the group and are therefore listed in the members management of the course. However, the participant view is only available as long as you are not a participant in the course, neither directly nor via a group or an implementation in the Course Planner. This is why OpenOlat switches after the enrolment to the role in which you also see the course when you open it, by default "Owner" (see section <a href="#initial_role">Initial role when opening a course</a>).<br><br>

</details>

## Further information {: #further_information}

**Further reading**<br>
[Learning path course - Overview >](../Learning_path_course/index.md)<br>
[Members management >](../Members_management.md)<br>
[Course Element "Enrollment" >](../Course_Element_Enrolment.md)<br>
[Course Administration: Overview >](../Administration/index.md)<br>
[General functions of all learning resources >](../General_Functions/index.md)<br>
[Toolbar of a course: Overview >](../Toolbar/index.md)

[To the top of the page ^](#general_information)
