# Course Element "Info messages" [:octicons-tag-16:{ title="from Release 21.1 (OO-9761)" }](https://track.frentix.com/issue/OO-9761){:target="_blank"} {: #notification}


## Profile

Name | Info messages
---------|----------
Icon | :o_icon_o_infomsg_icon:
Available since | New edition with release 18
Functional group | [Administration and organisation](Course_Elements/Administration_and_Organisation/index.md)
Purpose | Info messages in the course structure (course menu)
Assessable | no
Specialty / Note | Called "Mitteilungen" in the German interface



:octicons-device-camera-video-24: **Video Introduction (German)**: [Info messages](<https://www.youtube.com/embed/3tAj19Avfkk>){:target="_blank"}

With the course element "Info messages", you inform the members of a course at a fixed place in the course menu, for example about a change of date or new documents. The info messages appear in the course. Everyone who has subscribed to them additionally receives a notification under `Personal menu > Subscriptions`: it reports a new or changed info message and leads to the info message in the course with one click. The participants manage the subscription via the bell at the top right in the course element. The megaphone icon next to the title is also used by the tool of the same name in the toolbar, the row of tools at the top of the course (see tip below). An info message can be a short text or bring more extensive information as a file attachment (by default, max. 5 MB).

![Participants read the info message with title, date and author directly in the course and manage their subscription via the bell](assets/course_element_notifications_view_v1_en.png){ class="shadow lightbox" title="Course element Info messages as seen by participants · 2026.12.24" }

An info message can be published immediately or at a later point in time and additionally sent by e-mail. How to choose the recipients is described in the section [Writing and sending an info message](#create_notification).

## Configuration in the course editor Tab "Info messages configuration" {: #configuration_notification}

In the tab "Info messages configuration", you determine how long and how many info messages the course element shows, whether the members of the course subscribe to them automatically and who creates them:<br>
`Course > Administration > Course editor > Course element "Info messages" > Tab "Info messages configuration"`

![With the default values, the course element shows a maximum of 10 info messages, each for up to 90 days, and whoever opens it subscribes to them automatically](assets/course_element_notifications_config_v1_en.png){ class="shadow lightbox" title="Course editor, Info messages, tab Info messages configuration · 2026.12.24" }

### Display {: #display}

The maximum number of days determines how long an info message remains visible in the course. The maximum number of info messages determines how many info messages the course element shows at the same time. By default, these are 90 days and 10 info messages.

### Subscribe automatically {: #auto_subscribe}

If "Subscribe to these info messages automatically after reading" is switched on (default), the members of the course subscribe to the info messages as soon as they open the course element. If you switch the option off, participants subscribe to the info messages themselves if needed.<br>
The page [Subscriptions](../personal_menu/Subscriptions.md) shows how the members of the course read their notifications and manage their subscriptions.<br>
:octicons-device-camera-video-24: **Video Introduction (German)**: [Subscriptions](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}

### User rights {: #user_rights}

With checkmarks, you grant two rights. "Manage info messages" is available for coaches: with it, they also edit the info messages of others and delete info messages. "Create info messages" is available for coaches and participants: with it, they write new info messages and edit their own. By default, the coaches have both rights, participants read the info messages. Owners always have both rights. OpenOlat saves changes in this tab immediately. Participants see them as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.<br>
With the switch "Show advanced configuration" next to a right, you also give it to individual people or groups and limit it in time if needed. This way, a project group, for example, creates info messages as long as its project is running. Instead of the checkboxes, a table then appears with one row per role, person or group and the columns "Start date" and "End date". You add further rows with "Add users" and "Add groups". If you switch the advanced configuration off again, OpenOlat deletes the settings of this table after a confirmation prompt.

!!! info "Important"

    An info message is limited to 32,000 characters. In the lower right corner of the text field of the info message, OpenOlat shows how many characters are already used and reports on saving if the limit is exceeded. The HTML code of the info message is counted, which is why the number is higher than the number of visible characters.

!!! tip "Tip"

    For an announcement to the entire course, the tool of the same name "[Info messages](Course_Settings_Toolbar.md#notifications)" in the toolbar is also suitable. Owners and coaches always create the info messages there, participants subscribe to them themselves if needed. You switch the tool on under `Course > Administration > Settings > Tab "Toolbar"`: activate the checkbox "On" for "Toolbar visible for participants" and for "Info messages". Use the course element if the info messages should appear at a specific place in the course menu or if you want to define display, user rights and automatic subscription yourself. In a conventional course, you additionally determine in the tab "Access" of the course element who can open it.

## Writing and sending an info message [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9594)" }](https://track.frentix.com/issue/OO-9594) {: #create_notification}

Whoever writes an info message decides in the same process who learns about it: only the subscribers or, in addition, selected members by e-mail, down to a single group.

The button "Create info message" opens a wizard with two steps. In the first step, you write the info message and define under "Publication" whether it appears immediately ("Immediately") or only at a chosen point in time ("Individual date"). [:octicons-tag-16:{ title="from Release 18.0 (OO-6920)" }](https://track.frentix.com/issue/OO-6920)

In the second and last step, you choose between two options under "Notification":

- **Subscription**: OpenOlat notifies only the subscribers of the info messages.
- **Subscription & E-Mail**: OpenOlat also notifies the subscribers and additionally sends an e-mail on publication.

The selection "E-mail recipients" only appears with "Subscription & E-Mail":

- **All members**: The e-mail goes to all owners, coaches and participants of the course, including the members of assigned groups and elements of the Course Planner (CPL). The number in brackets shows how many people that is.
- **Individual members**: You select the recipients yourself. The selection "Subscribers" stands on its own: with "All subscribers", everyone who has subscribed to the info messages receives the e-mail, regardless of their role in the course.

Which selection appears under "Individual members" depends on whether groups or elements of the Course Planner are assigned to the course. If the course has neither an active group nor an element of the Course Planner, a single selection "Members" appears with the options "All owners", "All coaches" and "All participants".

If at least one active group or one element of the Course Planner is assigned to the course, the selection is structured by roles:

- **Owners**: "All owners".
- **Coaches**: "All coaches" reaches the coaches of the course and of all assigned groups and elements. "All course coaches" reaches only the coaches enrolled directly in the course. In addition, there is one option "All group coaches" per group and one option "All CPL coaches" per element, each with the name of the group or element.
- **Participants**: the same structure with "All participants", "All course participants", "All group participants" and "All CPL participants".

This way, an announcement that only concerns the course goes with "All course participants" to the participants enrolled directly in the course, without also sending the e-mail to the participants of the assigned groups. The same selection is available in the toolbar tool "Info messages".

## Further information {: #further_information}

**Mentioned on this page**<br>
[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Subscriptions >](../personal_menu/Subscriptions.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Toolbar >](Course_Settings_Toolbar.md)

**Further reading**<br>
[Members management >](../learningresources/Members_management.md)<br>
[Group tools >](../groups/Using_Group_Tools.md)<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)

**youtube**<br>
[Info messages](<https://www.youtube.com/embed/3tAj19Avfkk>)<br>
[Subscriptions](<https://www.youtube.com/embed/h9gOqt7TR7Q>)

[To the top of the page ^](#notification)
