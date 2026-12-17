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

To add a new appointment, click in the corresponding calendar field. A pop-up opens for the event details.

![The nine entries of an appointment from top to bottom, from Calendar to Links, below them the Save and Cancel buttons](assets/pers_menu_calendar_details_v1_de.png){ class="shadow lightbox" title="Event details dialog" }

1. If you are a group member, first select in the "Calendar" field at the top in which calendar you create the appointment (personal calendar or group calendar).

2. The "Event details" must include a subject.

3. A start and end date is also mandatory. The toggle button can be used to hide the time fields and create all-day appointments.

4. For recurrences, select one of the options in the selection field.

5. In the "Location" field you record where the appointment takes place.

6. With the "Color" selection field you give this appointment a color of its own.

7. In the "Description" field you add further details about the appointment.

8. Which details of an appointment are displayed for whom is described in the [Visibility](#visibility) section.

9. You can only add links after the appointment has been created. Simply save the existing appointment and edit it again. You will then see an "Add link" button under "Links".


You edit or delete an appointment afterwards by clicking on the appointment and then on the "Edit" button.

An appointment can also be moved using drag & drop.


!!! info "Important"

    Links to course elements can only be created within the course calendar. All other calendars will display the message "Link not possible."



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
3. **Selected calendars**<br> Other standalone calendars that you have selected in the calendar list for the shared view, e.g. a group or course calendar.
4. **Aggregated calendars**<br> Aggregated calendars, for their part, have combined appointments from several different calendars. An integrated aggregated calendar only provides which calendars it contains, without the origin of the individual appointments.

!!! info "Aggregated calendar"

    An aggregated calendar is a collective feed that contains all calendars and their appointments that you have access to. You can use this feed from other applications to add or display all your OpenOlat appointments there. This saves you the work of having to insert each calendar individually (see [Share OpenOlat calendar](#share)). You can also use the 3 dots at the end of a line of the calendar list to import files and calendars and reset the appointments of an entire calendar.

[To the top of the page ^](#calendar)

---


## Calendar list {: #list}

In the calendar list you determine which calendars you see together and in which color. You open it with the "Settings" icon :o_icon_o_icon_customize: in the calendar header.

![Highlighted is the cogwheel icon in the calendar header, between the print icon and the feed icon: it opens the calendar list](assets/pers_menu_calendar_list_open_v1_de.png){ class="shadow lightbox" title="Calendar header" }

In the calendar list you will find all calendars that can be displayed in the current calendar (group, course, external and personal).

![Column Type with an icon for personal, external, course and group calendars, next to it Color, Name, Identifier and Show](assets/pers_menu_calendar_list_v1_de.png){ class="shadow lightbox" title="Calendar list" }

The "Type" column shows with an icon which kind of calendar it is: personal calendar, group calendar, course calendar or imported external calendar.

You can give the calendars different colors for better differentiation.

For course calendars, the "Identifier" column shows the identifier of the course. For personal and group calendars the column stays empty.

For each of these independent calendars, a toggle button in the "Show" column can be used to set whether the appointments are also displayed in your personal calendar. With the "Show all" and "Hide all" buttons you switch all calendars of the list on or off together. [:octicons-tag-16:{ title="from Release 18.1 (OO-7314)" }](https://track.frentix.com/issue/OO-7314)

Under the feed symbol you will find the URL with which this calendar can be integrated elsewhere.

Editing options are displayed under the icon with the 3 dots at the end of a line if they are independent calendars. (Editing is limited/not possible for aggregated calendars).

[To the top of the page ^](#calendar)

---


## Add calendars to the calendar list {: #add_to_list}

OpenOlat adds the course and group calendars to the calendar list of the personal calendar by default. You add another independent calendar with the buttons above the list.

Calendar files (.ics) can be added using the "Import file" button.<br>
Clicking the small arrow next to it reveals the "Import from URL" entry.

![Highlighted is the Import file button at the top right of the calendar list, next to it the opened arrow menu with the Import from URL entry](assets/pers_menu_calendar_list_add_v1_en.png){ class="shadow lightbox" title="Calendar list, Import file button · 2026.10.20" }

A calendar that you import from a URL must be reachable via the public internet. If the "SSRF mitigation" protection is switched on in the system administration, OpenOlat rejects addresses from the local network, for example a calendar server in the network of your organisation. When importing as a new calendar, the message "Data could not be written to that calendar file. Please try again later." then appears; when importing via the 3 dots into an existing calendar, the message "Calendar file format incorrect. Please check the URL" appears. The same messages also appear for a wrong address or a network error. An address from the local network can only be allowed through an exception in the server configuration, see [Security](../../manual_admin/administration/Login_Security.md#ssrf). Contact your organisation for a change. [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)


!!! info "Please note:"

    Use the buttons above the calendar list to add further independent calendars to the calendar list.

    * Another line appears, that is, another independent calendar.
    * You can specify in the calendar list whether the appointments in this calendar should be transferred to your personal calendar (activate the toggle button).
    * You can give the calendars different colors.

    The options to add or delete under the 3 dots at the end of a line, on the other hand, only edit this single (aggregated) calendar.

    * The calendars imported here do *not* appear in the calendar list, but are included in the now aggregated calendar.
    * You can *not* differentiate by color.

    **Recommendation:**<br> For a better overview, import calendars as independent calendars, with the buttons in the header of the calendar list.



!!! tip "Tip"

    If your calendar appears empty or certain appointments are not displayed despite having been entered, the desired calendar may not be selected in the calendar list. (Toggle button not switched on.)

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

If you want to see your OpenOlat appointments in another calendar program, for example in Google Calendar, integrate the OpenOlat calendars via iCal, a standard for exchanging appointments. To do this, click the iCal icon :o_icon_o_icon_rss: in the calendar header or in the corresponding line of the calendar list and copy the iCal link.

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
