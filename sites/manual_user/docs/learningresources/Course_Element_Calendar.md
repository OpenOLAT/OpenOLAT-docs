# Course Element "Calendar"  {: #cal}

## Profile

Name | Calendar
---------|----------
Icon | :o_icon_o_cal_icon:
Available since | Release 7.1 or earlier
Functional group | [Administration and organisation](Course_Elements/Administration_and_Organisation/index.md)
Purpose | Embedding the course calendar into the course structure (course menu)
Assessable | no
Specialty / Note |



With the course element "Calendar" you show the [course calendar](Course_Settings_Toolbar.md#calendar) directly in the course structure, for example at the place where the participants find the materials of a week. You can also insert the course element several times. Every course element "Calendar" shows the same course calendar.

![Participants see the events of the course in the month view and switch to week, day or year if needed](assets/course_element_calendar_view_v1_en.png){ class="shadow lightbox" title="Course element Calendar as seen by participants · 2026.12.24" }

In many courses, especially in [learning path courses](Learning_path_course/index.md), the calendar in the toolbar is the simpler choice. You switch it on with the checkbox "Course calendar":<br>
`Course > Administration > Settings > Tab "Toolbar"`<br>
[More about the calendar in the toolbar >](Course_Settings_Toolbar.md#calendar)

!!! info "Important"

    If the course element "Calendar" is missing in the course editor, contact your organisation. System administrators switch it on in the system administration with the checkbox "Enable course element": `Administration > Core configuration > Calendar`.

You define in the course editor which date the calendar shows when it opens and who edits events:<br>
`Course > Administration > Course editor > Course element "Calendar" > Tab "Calendar configuration"`

Under "Date displayed" you choose between "Current date" and "Select fixed date": the calendar then opens at today's date or at the date you set.

Under "Edit events" you define with checkmarks whether coaches and participants may create and edit events in addition to the owners. By default, the coaches have this right, participants read the events. OpenOlat saves changes in this tab immediately. Participants see them as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.

![With "Select fixed date" and 01/11/27, the calendar opens in January 2027; besides the owners, only the coaches edit events](assets/course_element_calendar_config_v1_en.png){ class="shadow lightbox" title="Course editor, Calendar, tab Calendar configuration · 2026.12.24" }

With the switch "Show advanced configuration", you also give the right to individual people or groups and limit it in time if needed, for example to one semester. Instead of the checkboxes, a table then appears with one row per role, person or group and the columns "Start date" and "End date". You add further rows with "Add users" and "Add groups". If you switch the advanced configuration off again, OpenOlat deletes the settings of this table after a confirmation prompt.

The members of the course automatically also see the course calendar in their [personal calendar](../personal_menu/Calendar.md).

The setting "Edit events" applies to this course element. In the calendar of the toolbar, coaches edit events if the option "Coaches can edit the calendar" is switched on: `Course > Administration > Settings > Tab "Toolbar"`. Both ways show the same events, and you set the rights for each way. [:octicons-tag-16:{ title="from Release 21.2 (OO-9968)" }](https://track.frentix.com/issue/OO-9968)

The calendar serves as an overview of a semester week if you select a fixed date and link the events to course elements. The page [Toolbar](Course_Settings_Toolbar.md#calendar) shows how to do this.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Toolbar >](Course_Settings_Toolbar.md)<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[User tools: Calendar >](../personal_menu/Calendar.md)

**Further reading**<br>
[Course Settings >](Course_Settings/index.md)<br>
[Course Element "Appointment scheduling" >](../learningresources/Course_Element_Appointment_Scheduling.md)<br>
[Course elements at a glance >](Course_Elements/index.md)

[To the top of the page ^](#cal)
