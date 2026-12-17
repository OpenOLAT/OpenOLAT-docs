# User tools: Calendar {: #calendar}

![Entry point to the personal calendar: the Calendar entry heads the list of User tools, ahead of Subscriptions, File Hub, Notes and Evidence of achievement](assets/pers_menu_calendar_v3_de.png){ class="aside-right lightbox" }

## Profile

Name | Calendar
---------|----------
Icon | :o_icon_o_icon_calendar:
Available since | Release 7.1 or earlier
Functional group | User tools
Purpose | Events from courses, groups, topic brokers and your own calendar in one place
Specialty / Note | Appears when system administrators switch on the calendar module and the personal calendar

The calendar function is available in various places:

* In the [group](../groups/Using_Group_Tools.md): <br>Access to the group calendar and any external imported calendars.

* In the [course](../area_modules/Courses.md): <br>Access to course dates and access to all calendars of integrated groups. Course calendars can be integrated into a course element as well as into the toolbar.<br>

![The course calendar is reachable in two ways: as the highlighted calendar icon in the course toolbar and as the Calendar entry in the course menu, here in the course Excel-Grundlagen](assets/pers_menu_calendar_course_v1_de.png){ class="shadow lightbox" title="Toolbar and course menu of a course" }

<br>:octicons-device-camera-video-24: **Video Introduction (German)**: [Course calendar](<https://www.youtube.com/embed/tfx6UCYw8t8>){:target="_blank"}

* In the [personal menu](../personal_menu/index.md) [(User tools)](Personal_Tools/index.md):<br> In addition to your personal appointments, all appointments from the various courses and groups of which you are a member can be combined in your personal calendar. This gives you an overview. External calendars can also be imported according to individual requirements.

![The calendars are nested: the personal calendar encloses the course calendar, which in turn encloses two group calendars. The appointments of the inner calendars are combined outwards](assets/pers_menu_calendar_overview_v1_de.png){ class="shadow lightbox" title="Nesting of the calendars" }


!!! info "Important"

    System administrators switch on the calendar in the list of your user tools in the system administration:<br>
    `Administration > Core configuration > Calendar`


[To the top of the page ^](#calendar)

---


## Create / Edit entry {: #create_entry}

To add a new appointment, click in the "Week" or "Day" view on the time at which the appointment starts, in the "Month" view on the day. The "Event details" dialog opens. A click in the "Month" view creates an all-day appointment, the "All day" field is then already switched on.

![The nine entries of an appointment from top to bottom, from Calendar to Links, below them the Save and Cancel buttons](assets/pers_menu_calendar_details_v1_de.png){ class="shadow lightbox" title="Event details dialog" }

1. In the "Calendar" field at the top you select in which calendar you create the appointment. You can choose from the calendars in which you may create appointments, for example your personal calendar, a group calendar or a course calendar.

2. The "Event details" must include a subject.

3. A start and end date is also mandatory. With the "All day" toggle button you hide the time fields and create an all-day appointment.

4. In the "Recurrence" selection field you specify whether the appointment repeats, see [Recurring events](#recurring_events).

5. In the "Location" field you record where the appointment takes place.

6. With the "Color" selection field you give this appointment a color of its own. Which colors are available is shown in [Accessibility: Colors](../basic_concepts/Accessibility_Colors.md#color_chooser).

7. In the "Description" field you add further details about the appointment.

8. In the "Visibility" field you specify who sees the appointment with which details, see [Visibility](#visibility).

9. In the "Links" section you link the appointment via "Add link" to a web page ("External link") or to a document of the library ("Link to library document", if system administrators have switched on the library).


You edit or delete an appointment afterwards by clicking on the appointment and then on the "Edit" button. The "Event details" dialog then additionally shows the "Delete this entry" button.

In the "Month", "Week" and "Day" views you move an appointment by dragging it with the mouse to another day or another time.


!!! info "Important"

    In a course calendar, OpenOlat sets the "Link to course" itself in the "Links" section of a new appointment, in a group calendar the "Link to group".

    You add a link to a course element with `Add link > Link to course element`. The entry appears when you select a course calendar in the "Calendar" field. For a group calendar it appears when you open the calendar in the group or in the course and the group is assigned to a course.



!!! danger "Attention"

    The "Delete this entry" button in the event details deletes the appointment permanently. The appointment cannot be restored!

[To the top of the page ^](#calendar)

---


## Recurring events {: #recurring_events}

For an appointment that takes place regularly, you create a series instead of entering each appointment individually. To do this, select under "Recurrence" in the event details how often the appointment repeats. As soon as you select a recurrence, the mandatory field "ends on" appears for the end of the series.

![Highlighted are the Recurrence selection field with the value Monday - Friday and next to it the mandatory field ends on with the end date of the series, in the Event details dialogue](assets/pers_menu_calendar_recurrence_v1_de.png){ class="shadow lightbox" title="Event details dialog, Recurrence field" }

You can also edit recurring appointments. To do this, click on one of the appointments in the calendar. When saving, you select whether the change applies to all appointments in the series or only to the selected appointment. If it applies to all appointments, OpenOlat changes the appointments of the series that you have not adjusted individually before.

[To the top of the page ^](#calendar)

---


## Visibility {: #visibility}

With the "Visibility" field in the event details you specify who can see the calendar entry.

![Highlighted is the Visibility selection field with the value Private, directly below the Description field in the Event details dialogue](assets/pers_menu_calendar_visibility_v1_de.png){ class="shadow lightbox" title="Event details dialog, Visibility field" }

Depending on the type of calendar (Personal calendar, group calendar, course calendar) the three visibility levels "Private", "Only time information visible" and "Public" have different effects:

|| Personal calendar| Group calendar| Course calendar
---|---|---|---
**Private** | Only the person who owns the calendar sees the entry. Other persons who open the calendar via the person's visiting card do not see it.| Only members of the group to which this calendar is assigned are allowed to view the calendar entry.| Only members of the course to which this calendar is assigned are allowed to view the calendar entry.
**Only time information visible** | Other persons who open the calendar via the person's visiting card see the time of the entry but no further details. | All group and course members see the entry with all details. Additionally, all persons registered in OpenOlat or guests with access to the group/the course can see the time of the entry but no further details. | All group and course members see the entry with all details. Additionally, all persons registered in OpenOlat or guests with access to the group/the course can see the time of the entry but no further details.
**Public** | Other persons who open the calendar via the person's visiting card see the entry with all details. | All group and course members see the entry with all details. Additionally, all persons registered in OpenOlat or guests with access to the group/the course can see all details of the entry. | All group and course members see the entry with all details. Additionally, all persons registered in OpenOlat or guests with access to the group/the course can see all details of the entry.

[To the top of the page ^](#calendar)

---


## Content {: #content}

The personal calendar displays:

1. **Personal appointments**<br> The appointments that you enter in this calendar yourself.
2. **Appointments entered by OpenOlat**<br> The dates of the topics that you have prioritized in a [topic broker](../learningresources/Course_Element_Topic_Broker/Topic_Broker_Participants.md#topic_broker_participant_calendar) or are enrolled in (see [Managed calendar](#managed)).
3. **Selected calendars**<br> Group, course and imported calendars that you have switched on in the "Show" column of the [calendar list](#list).

Which calendars you see in another calendar program you select separately from the "Show" column, see [Share OpenOlat calendar](#share).

[To the top of the page ^](#calendar)

---


## Calendar list {: #list}

In the calendar list you determine which calendars you see together and in which color. You open it with the "Settings" icon :o_icon_o_icon_customize: in the calendar header.

![Highlighted is the cogwheel icon in the calendar header, between the print icon and the feed icon: it opens the calendar list](assets/pers_menu_calendar_list_open_v1_de.png){ class="shadow lightbox" title="Calendar header" }

In the calendar list you will find all calendars that can be displayed in the calendar currently open: personal, group, course and imported calendars.

![Column Type with an icon for personal, external, course and group calendars, next to it Color, Name, Identifier and Show](assets/pers_menu_calendar_list_v1_de.png){ class="shadow lightbox" title="Calendar list" }

The "Type" column shows with an icon which kind of calendar it is: personal calendar, group calendar, course calendar or imported calendar.

For better differentiation, you choose a color for each calendar from the color chooser in the "Color" column. The same colors are available as for an appointment, see [Accessibility: Colors](../basic_concepts/Accessibility_Colors.md#color_chooser).

For course calendars, the "Identifier" column shows the identifier of the course.

For each of these calendars, you set with a toggle button in the "Show" column whether its appointments appear in the calendar. With the "Show all" and "Hide all" buttons you switch all calendars of the list on or off together. [:octicons-tag-16:{ title="from Release 18.1 (OO-7314)" }](https://track.frentix.com/issue/OO-7314)

With the feed icon :o_icon_o_icon_rss: in the line of a calendar you get the URL with which you integrate this one calendar into another calendar program, see [Share OpenOlat calendar](#share).

Via the 3 dots :o_icon_o_icon_actions: at the end of a line you import appointments into this calendar, with "Import file" from a file or with "Import from URL" via a URL. With "Reset calendar" you permanently delete all appointments of the calendar, except the [managed appointments](#managed). These three entries appear for the personal calendar and for every course or group calendar in which you may create appointments.

"Delete imported calendar" appears for an imported calendar and removes the whole calendar from the list. For another calendar, "Delete imported calendars" appears as soon as you have imported appointments into it, and removes these appointments again.

If a calendar has an [iCal feed link](#share), you make the URL invalid with "Delete iCal feed link". If you then click the feed icon again, you get a new URL.

[To the top of the page ^](#calendar)

---


## Add calendars to the calendar list {: #add_to_list}

OpenOlat adds the calendars of your courses and groups to the calendar list of the personal calendar by default. You import another calendar, for example from another calendar program, in the calendar list of the personal calendar with the buttons above the list.

With the "Import file" button you import a calendar file (.ics).<br>
Clicking the small arrow next to it reveals the "Import from URL" entry. In its dialog you give the calendar a name, enter the URL under "Public calendar address (URL in iCal format)" and click "Save".

![Highlighted is the Import file button at the top right of the calendar list, next to it the opened arrow menu with the Import from URL entry](assets/pers_menu_calendar_list_add_v1_en.png){ class="shadow lightbox" title="Calendar list, Import file button · 2026.10.20" }

A calendar that you import from a URL must be reachable via the public internet. If the "SSRF mitigation" protection is switched on in the system administration, OpenOlat rejects addresses from the local network, for example a calendar server in the network of your organisation. When importing as a new calendar, the message "Data could not be written to that calendar file. Please try again later." then appears; when importing via the 3 dots into an existing calendar, the message "Calendar file format incorrect. Please check the URL" appears. The same messages also appear for a wrong address or a network error. An address from the local network can only be allowed through an exception in the server configuration, see [Security](../../manual_admin/administration/Login_Security.md#ssrf). Contact your organisation for a change. [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)


!!! info "Please note:"

    A calendar that you import with the buttons above the list gets a line of its own in the calendar list. You give it a color of its own and switch its appointments on or off in the "Show" column.

    With "Import file" or "Import from URL" under the 3 dots at the end of a line you take the appointments into this existing calendar. They then belong to it and appear when it is switched on in the "Show" column. With "Delete imported calendars" under the 3 dots you remove them again.

    **Recommendation:**<br> Import a calendar with the buttons above the list if you want to recognize its appointments separately and show or hide them.



!!! tip "Tip"

    The appointments of a calendar appear as soon as you switch it on in the "Show" column of the calendar list. If your calendar looks empty, check this column first.

[To the top of the page ^](#calendar)

---


## Print calendar [:octicons-tag-16:{ title="from Release 9.0 (OO-593)" }](https://track.frentix.com/issue/OO-593) {: #print}

To plan a week or to put up a notice, you need your appointments on paper or as a PDF. For this, OpenOlat compiles the appointments of a period that you choose as a list, day by day.

1. In the calendar header, click the "Print" icon :o_icon_o_icon_print:. It is located to the left of the "Settings" icon, see the image in the [Calendar list](#list) section.
2. In the "Print" window, choose the period with "From" and "To". The defaults are today and the same day next month.
3. Click "Print".

OpenOlat opens the list in a new browser window and opens your browser's print dialog in it. There you choose the printer or save the list as a PDF.

The list contains the appointments of all calendars that you have switched on in the "Show" column of the calendar list. For appointments of which you may only see the time information, "(Calendar details hidden)" appears instead of the subject.

You find the "Print" icon in the personal calendar, in the course calendar, in the group calendar and in the timetable of an [implementation](../area_modules/Course_Planner_Implementations/index.md) in the Course Planner. The calendars in the [Rooms](../area_modules/Course_Planner_Rooms.md) area of the Course Planner, the [schedule of a project](../area_modules/Project_Schedule.md) and the "Show room bookings" view of the [BigBlueButton](../learningresources/bigbluebutton/index.md) and [Microsoft Teams](../learningresources/Course_Element_Microsoft_Teams.md) course elements have no "Print" icon. [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9931)" }](https://track.frentix.com/issue/OO-9931)

[To the top of the page ^](#calendar)

---


## Share OpenOlat calendar {: #share}

If you want to see your OpenOlat appointments in another calendar program, for example in Google Calendar, integrate the OpenOlat calendars via iCal, a standard for exchanging appointments. To do this, you copy a URL from OpenOlat and paste it into your calendar program. The feed icon :o_icon_o_icon_rss: provides this URL in two places:

* **In the calendar header:** The "Personal aggregated iCal feed link" window shows one URL for several calendars at once and the number of calendars it contains. Which calendars belong to it you determine with "Customise calendar selection": in the "Selected calendars for iCal feed link" list you switch each calendar on or off in the "Aggregated" column. In the course and group calendar the window additionally shows the iCal feed link of this one calendar.
* **In the line of a calendar in the [calendar list](#list):** The URL contains only this one calendar.

[To the top of the page ^](#calendar)

---


## Managed calendar [:octicons-tag-16:{ title="from Release 10.4 (OO-1644)" }](https://track.frentix.com/issue/OO-1644) {: #managed}

Other systems, for example PerformX, can write appointments into OpenOlat calendars via the REST interface. Such appointments are called managed appointments, the other system manages them. In the calendar they carry a lock symbol.

OpenOlat itself also writes managed appointments, for example for the topics of a [topic broker](../learningresources/Course_Element_Topic_Broker/Topic_Broker_Participants.md#topic_broker_participant_calendar) in the personal calendar of the participants. These appointments can only be moved, changed or removed via the topic broker: if the selection, the enrolment or the topic changes, OpenOlat updates the appointments itself. [:octicons-tag-16:{ title="from Release 21.2 (OO-10086)" }](https://track.frentix.com/issue/OO-10086)


!!! info "Important"

    In course and group calendars, the editing options may differ from the personal calendar.

[To the top of the page ^](#calendar)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Group tools >](../groups/Using_Group_Tools.md)<br>
[Finding courses >](../area_modules/Courses.md)<br>
[Personal menu >](../personal_menu/index.md)<br>
[User tools >](Personal_Tools/index.md)<br>
[Accessibility: Colors >](../basic_concepts/Accessibility_Colors.md)<br>
[Course Element "Topic broker" >](../learningresources/Course_Element_Topic_Broker/index.md)<br>
[Security >](../../manual_admin/administration/Login_Security.md)<br>
[Course Planner: Implementations >](../area_modules/Course_Planner_Implementations/index.md)<br>
[Course Planner: Rooms >](../area_modules/Course_Planner_Rooms.md)<br>
[Projects - Schedule >](../area_modules/Project_Schedule.md)<br>
[Course Element "BigBlueButton" >](../learningresources/bigbluebutton/index.md)<br>
[Course Element "Microsoft Teams" >](../learningresources/Course_Element_Microsoft_Teams.md)

**Further reading**<br>
[Toolbar >](../learningresources/Course_Settings_Toolbar.md)<br>
[Group Administration >](../groups/Group_Administration/index.md)<br>
[Course Element "Calendar" >](../learningresources/Course_Element_Calendar.md)<br>
[Core configuration: Overview >](../../manual_admin/administration/Core_functions/index.md)

**youtube**<br>
[Course calendar](<https://www.youtube.com/embed/tfx6UCYw8t8>)


[To the top of the page ^](#calendar)
