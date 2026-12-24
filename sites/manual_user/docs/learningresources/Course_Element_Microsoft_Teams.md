# Course Element "Microsoft Teams" {: #microsoft_teams}

## Profile

Name | Microsoft Teams
---------|----------
Icon | :o_icon_o_vc_icon:
Available since | Release 15.4
Functional group | [Communication and collaboration](Course_Elements/Communication_and_Collaboration/index.md)
Purpose | Integration of the Microsoft Teams web conferencing software 
Assessable | no
Specialty / Note | Microsoft Teams is commercial software. Your organisation needs a licence for it, and system administrators switch on the module "Microsoft Teams".


:octicons-device-camera-video-24: **Video Introduction (German)**: [Microsoft Teams](<https://www.youtube.com/embed/eyHOaF-ujuE>){:target="_blank"}

For an online meeting with Microsoft Teams, participants open the course element in the course. There they see the list of online meetings and open one of them with "Select":

![In the list of current and upcoming online meetings, participants see the name, start and end and open an online meeting with "Select"](assets/course_element_microsoft_teams_view_v1_en.png){ class="shadow lightbox" title="Course element Microsoft Teams in the course view · 2026.12.24" }

## Software functions {: #software_functions}

Microsoft Teams enables virtual rooms for synchronous online meetings with webcam and audio support.


## System requirements {: #system_requirements}

MS Teams runs as an app and in the browser. For online meetings in the browser, Microsoft supports the browsers Microsoft Edge, Google Chrome, Firefox and, with limitations, Safari. Firefox requires the OpenH264 plugin for this. In the browser, an online meeting shows only one video stream; on mobile devices, Microsoft recommends the app. Which versions apply is listed by Microsoft: [Microsoft Learn: Limits and specifications for Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/limits-specifications-teams){:target="_blank"}

!!! tip "Recommendation"

    For all features, in particular the breakout rooms, use the MS Teams **desktop app** on Windows or macOS. In the web browser and on Linux, iOS and Android, some features are missing.

## Roles in MS Teams {: #teams_roles}

There are three roles in an online meeting with MS Teams:

| Role | Who | Rights |
|------|-----|--------|
| **Organizer** | Exactly one account per online meeting, depending on who starts first:<br>Owner or coach starts: this person<br>Participant starts: not a coach | Create breakout rooms, settings in MS Teams, full control |
| **Presenter** | All persons according to the "Presenters" setting of the online meeting (see [Presenters options in detail](#moderator_options)) | Share screen, manage content |
| **Attendee** | All other participants | Listen and watch |

!!! warning "Attention: The first start decides on the Organizer role"

    If an owner or coach is the first to start the online meeting, they automatically receive the Organizer role, regardless of the "Presenters" setting in OpenOlat. If a participant is the first to start, no coach becomes Organizer. Coaches then cannot create breakout rooms in this online meeting. The Organizer role cannot be changed or reassigned afterwards, neither in OpenOlat nor in Microsoft Teams.

    This also applies to permanent meeting rooms (online meetings without a date): the owner or coach who starts first remains Organizer permanently. Only this person has access to advanced features such as breakout rooms, even if the coaches change. If a different person is to act as organizer, create a new online meeting.

## Create online meetings with closed course editor [:octicons-tag-16:{ title="from Release 15.4 (OO-5124)" }](https://track.frentix.com/issue/OO-5124) {: #closed_editor_configuration}

So that participants can enter an online meeting with Microsoft Teams directly from the course, course owners and coaches create online meetings for it. This is done in the running course, not in the course editor. When they open the course element "Microsoft Teams", two buttons appear side by side above its view: the segments "Online meetings" and "Meeting management". The active segment is highlighted, and a click on the other one switches the view below. The selection "Add online meeting" is in the segment "Meeting management":<br>
`Course element "Microsoft Teams" > Segment "Meeting management" > Add online meeting`

### Variants when creating online meetings {: #meeting_variants}

The selection "Add online meeting" offers four variants:

  * **Add online meeting**: a single online meeting with a start and an end.
  * **Add permanent meeting room**: an online meeting without a date that is permanently open. The variant only appears if the system administration has left the option [Online meetings without date/permanent](../../manual_admin/administration/Teams_module.md#permanent_meetings) set to "On". "On" is the default. [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9666)" }](https://track.frentix.com/issue/OO-9666)
  * **Add daily recurring meeting**: one online meeting per working day, Monday to Friday, in a selected period.
  * **Add weekly recurring meeting**: one online meeting per week in a selected period.

![Open selection Add online meeting with four variants, Add permanent meeting room is marked](assets/course_element_microsoft_teams_add_meeting_v1_en.png){ class="shadow lightbox" title="Segment Meeting management in the Microsoft Teams course element · 2026.10.05" }

Each variant creates separate online meetings, for recurring meetings one per date. In the segment "Meeting management", the link "Edit" opens each online meeting individually. Once an online meeting including its follow-up time is over, "View" appears there instead. The link "Delete" removes an online meeting after a confirmation. To delete several online meetings together, select them and then choose "Delete".

## Add online meeting: The settings in detail {: #add_meeting}

### Configuration Online Meeting

!!! info "Contact"

    The cards "Participants can open the meeting" only appear if your organisation has stored a Microsoft account in the server configuration for opening by participants. For a change, contact your organisation.

A single online meeting needs only four details: name, start, end and who presents. With the other fields, you adapt the online meeting, for example for external persons or for a recording. "Save" creates the online meeting in the course. The example also contains a description, access for external persons, and prep and follow-up times:

![Completed example of an online meeting with start, end, prep time and follow-up time, meeting recording is off and only coaches and owners are presenters](assets/course_element_microsoft_teams_config_v1_en.png){ class="shadow lightbox" title="Add online meeting dialog · 2026.12.24" }

  *  **Name**: The online meeting appears in the list under this name. Mandatory field.
  *  **Creator**: The name of the person who creates the online meeting is displayed automatically.
  *  **Description**: Participants read it in the detail view before they join the online meeting.
  *  **Main presenter**: Here you enter the name of a person. The name of the person who creates the online meeting is pre-filled. You assign the Presenter role in Microsoft Teams with the field "Presenters" (see [Roles in MS Teams](#teams_roles)).
  *  **Guests**: The checkbox "allowed" lets persons who are not logged in take part in the online meeting. This option appears as soon as the course is publicly accessible and guest access is enabled.
  *  **Access external users**: Here you open the online meeting to persons without an OpenOlat account. Enter a freely chosen reference, a word without special characters that no other online meeting carries yet. OpenOlat generates a link from it that you share with external persons, e.g. by e-mail. Owners and coaches find it on the page of the online meeting under "Link for external users" until the online meeting has ended. There you can also show it as a QR code, see [Copy links and pass them on as a QR code](../basic_concepts/Navigation.md#url_field). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982)
  *  **Show room bookings**: Opens a calendar with the online meetings of the instance, in which you check booked times.
  *  **Meeting recording**: Switches the recording on or off for this online meeting. The switch only appears if the system administration has switched the function on. What the setting does and which fields are added is described in the section [Meeting recording](#meeting_recording).
  *  **Participants can open the meeting** :octicons-tag-16:{ title="from Release 15.4.1 (OO-5250)" }: Determines whether participants may start the online meeting without a coach being present. Two cards are available. "Not allowed" is preselected. With "Allowed", participants can start too. "Allowed" is recommended only for meetings without a coach, for example of a study group; if a coach is planned, keep "Not allowed" and the coach starts the online meeting. To start, participants must be logged in to OpenOlat via "Microsoft Azure AD" with a Microsoft account of the organisation. The guide [How do participants start an online meeting with Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.md) describes this step by step. Four points are important here:
      * **Presenters:** The field must be set to "Organisation" or "Everyone". When you create or edit a single online meeting, it only offers these two with "Allowed". If "Role coach / owner" was selected, the selection switches to "Everyone".
      * **Breakout rooms:** If a participant opens the online meeting, no [breakout rooms](#breakout_rooms) are available to the coaches. The interface calls them "group rooms" here.
      * **Meeting recording:** If it is switched on, the selection is fixed to "Not allowed". If you switch meeting recording off, select "Allowed" again afterwards.
      * **Recurring online meetings:** Even with "Allowed", an owner or coach must start daily or weekly recurring online meetings. If a participant tries to, the error message "Organizer is missing" appears. If participants are to start, create individual online meetings or a permanent meeting room.
  *  **Presenters**: Determines who receives the Presenter role in MS Teams (see [Roles in MS Teams](#teams_roles)). Mandatory field.

!!! info "Contact"

    The cards "Participants can open the meeting" appear as soon as your organisation has stored a Microsoft account for this in the server configuration. For a change, contact your organisation.

#### Presenters options in detail {: #moderator_options}

| OO setting | Who becomes Presenter in Teams |
|---|---|
| **Role coach / owner** | Only course coaches and owners; all other participants become Attendees |
| **Organisation** | All users of the Azure organisation automatically receive the Presenter role when joining. This means the organisation at Microsoft, not an organisation in OpenOlat |
| **Everyone** | All participants become Presenters |

!!! info "Important"

    The settings of an online meeting can only be changed as long as it has not been started. After that, the form only displays the settings. To apply different presenter settings, create a new online meeting.

### For online meetings with a date {: #meeting_with_date}

  *  **Start**: Date and time at which the online meeting begins.
  *  **Prep time (min.)**: Time in minutes before the start during which owners and coaches can already start and enter the online meeting. For participants, the online meeting only opens at the start.
  *  **End**: Date and time at which the online meeting ends.
  *  **Follow-up (min.)**: Time in minutes after the end by which the online meeting can be extended for all persons.

!!! info "Important"

    For daily or weekly recurring online meetings, you also define "Start recurring date" and "End recurring date". In the next step, the wizard lists all dates of this period. There you can delete individual dates or add dates via "Add online meeting".

In the configuration of an online meeting, the link "Show room bookings" opens a calendar with all Microsoft Teams online meetings of the instance that have a date, both when creating and when editing. Permanent meeting rooms without a date do not appear in it. Despite its label, the calendar does not show room bookings from the "Rooms" module, only online meetings. For daily or weekly recurring online meetings, the button "Show room bookings" is in step 2 of the wizard, above the list of dates. This makes it easier to identify time bottlenecks or heavy system load at an early stage and, if necessary, to select another date.

## Meeting recording [:octicons-tag-16:{ title="from Release 21.1 (OO-9665)" }](https://track.frentix.com/issue/OO-9665) {: #meeting_recording}

Whoever records an online meeting wants to show the recording to the participants afterwards without sending files. With meeting recording, OpenOlat fetches the finished recording from Microsoft Teams, stores it with the online meeting and displays it there. You determine who may see it via roles. If a number of days is entered in the system administration under "Delete recordings automatically", OpenOlat then deletes the recording automatically.

Meeting recording belongs to the online meeting, not to the course element. It therefore works the same in all places where online meetings with Microsoft Teams are created: Course element "Microsoft Teams", "Course events", Course element "Appointment scheduling", Groups and Supervisor chat.

The prerequisite is that the system administration has switched on the function "Meeting recording", see [Microsoft Teams module](../../manual_admin/administration/Teams_module.md#meeting_recording). Otherwise the settings are missing in the online meeting, and OpenOlat does not fetch any recording. A recording that someone starts directly in Microsoft Teams then stays in Microsoft Teams.

### Settings in the online meeting {: #recording_settings}

When you create or edit an online meeting, you define whether and how it is recorded. The default values come from the system administration, and you can change them for each online meeting.

  *  **Meeting recording**: With "On", the online meeting may be recorded. All persons must then check "I agree" on the page of the online meeting before entering, and the selection "Participants can open the meeting" is fixed to "Not allowed". OpenOlat remembers the consent for this online meeting when the person joins and pre-checks it on the next visit. This does not apply to persons logged in as guest. With "Off", nothing is recorded, and the page of the online meeting shows no recordings.
  *  **Recording start**: "Automatically when the meeting starts" or "Manually by the meeting host". The setting takes effect at the first start of the online meeting. The person who starts it for the first time sees the checkbox "Start recording automatically" next to the button "Start the online meeting". It is pre-set according to this setting and can be changed before the start. After that, the page shows all persons the button "Join the online meeting" and no checkbox any more, even if the meeting in Microsoft Teams has already ended.
  *  **Automatically publish recording for**: The roles that see the recording after the online meeting: "Owners and coaches", "Course / group participants", "All meeting's attendees (without guests)" and "Guests". If no role is selected, OpenOlat does not publish the recording automatically. You then publish it manually after the online meeting.

The two fields "Recording start" and "Automatically publish recording for" only appear when meeting recording is switched on.

The image only shows the lower part of the form. The other fields, for example the link "Show room bookings", are described in the section [Add online meeting: The settings in detail](#add_meeting).

![Meeting recording on, below it Recording start and four roles for publishing, the card Not allowed fixed](assets/course_element_microsoft_teams_recording_settings_v2_en.png){ class="shadow lightbox" title="Lower part of the dialog Add online meeting · 2026.11.30" }

### Recordings after the online meeting {: #recordings_list}

If you want to view or release the recording after the online meeting, you find it on the page of the online meeting in the list "Recordings". OpenOlat fetches recordings from Microsoft Teams once per hour, at the earliest 15 minutes after the end of the online meeting. Online meetings without a date are included in every fetch. Until a recording is in the list, the list shows "There is no recording available for this online meeting at this time".

It is faster for the Organizer, that is the person who started the online meeting first (see [Roles in MS Teams](#teams_roles)). When they open the page with their Microsoft login, OpenOlat asks Microsoft Teams right away and enters existing recordings in the list immediately. A recording entered this way can only be opened after the hourly fetch, because OpenOlat stores the file at that point.

The list shows "Name", "Start", "End" and the link "Open" for each recording. "Open" displays the recording in OpenOlat, where it can also be downloaded. The link appears as soon as OpenOlat has fetched the file, and only if the recording is published for a role of the person. This also applies to owners and coaches.

The image shows the page of an online meeting shortly after the end: the recording is in the list, the column "Open" is still empty. Above it are the notice "Recordings" with "I agree" and the button "Join the online meeting". Next to the button, the name from your Microsoft account under which you join is shown in brackets, not your name in OpenOlat.

![Notice Recordings with I agree above the button Join the online meeting, below it a recording still without the link Open](assets/course_element_microsoft_teams_recording_start_page_v1_en.png){ class="shadow lightbox" title="Page of an online meeting with meeting recording · 2026.10.05" }

Owners and coaches additionally see the column "Publish" and, for each recording, the menu "More actions" at the end of the row. If a number of days is entered in the system administration under "Delete recordings automatically", the column "Will not be automatically deleted" (lock icon) shows them which recordings are excluded from it.

The link "Publish" in the row of a recording opens the window "Publish to:" with the same four roles as in the online meeting. The roles for which the recording is already published are selected. The button "Publish" applies the selection. This way you release a recording afterwards or withdraw the release.

![Four roles for publishing, only Owners and coaches checked, below it the button Publish](assets/course_element_microsoft_teams_recording_publish_v1_en.png){ class="shadow lightbox" title="Window Publish to in the list Recordings · 2026.10.05" }

The menu "More actions" of a recording offers three actions:

  *  **Open**: displays the recording as soon as OpenOlat has fetched the file. Before that, the action has no effect. Unlike the link in the list, it does not depend on the roles for which the recording is published.
  *  **Recording not deletable**: excludes the recording from automatic deletion, for example a lecture that is needed permanently. For a recording marked this way, "Recording deletable" appears in the same place, which removes the exception again.
  *  **Delete**: deletes the recording permanently after a confirmation. The online meeting remains.

![Three actions of a recording: Open, Recording not deletable and Delete](assets/course_element_microsoft_teams_recording_actions_v1_en.png){ class="shadow lightbox" title="Menu More actions in the list Recordings · 2026.10.05" }

## Breakout Rooms {: #breakout_rooms}

Only the Organizer of an online meeting creates and manages breakout rooms (see [Roles in MS Teams](#teams_roles)). So that you can use breakout rooms, start the online meeting yourself as owner or coach. If a participant has started it first, coaches cannot create breakout rooms in this online meeting. How to weigh this up before you create the meeting is described in the guide [How do participants start an online meeting with Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.md#step_2)

**Supported platforms:** Breakout rooms are only available in the Teams desktop app on Windows and macOS: not in the web browser and not on mobile devices.

**Restrictions on participant assignment:** The following persons cannot be assigned to breakout rooms:

  * Persons with a Teams Free account
  * Persons on unsupported devices (e.g. CVI conferencing devices)
  * Offline participants or persons with an outdated Teams version

**Further restrictions:** Breakout rooms are not available for cancelled or deleted online meetings, in private or shared channels, or when restricted by admin policies.

**Capacity:** A maximum of 300 participants per online meeting is supported. If there are more, Microsoft Teams switches the breakout room function off automatically. Rooms expire after 60 days of inactivity.

## Display in the course calendar {: #calender_view}

If you want to keep track of the online meetings of the course, you find them in the course calendar. OpenOlat automatically enters every online meeting with a date that is created in the course element there. The calendar entry contains a link that leads directly to the online meeting. Participants can subscribe to the course calendar.

!!! info "Important"
    Only appointments with a defined start and end date appear in the course calendar. Permanent meeting rooms without a date are not displayed in the calendar.

  :octicons-device-camera-video-24: **Video Introduction (German)**: [Subscriptions](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}

## Start the online meeting {: #start_meeting}

So that participants can join an online meeting, someone must start it first. An owner or coach of the course does this on the page of the online meeting: segment "Online meetings", then "Select". To do so, they must be logged in to OpenOlat with the Microsoft account of their organisation, see [Microsoft Teams module: Prerequisites](../../manual_admin/administration/Teams_module.md#prerequisites). The page then shows the button "Start the online meeting". It is active from the start minus the prep time, for online meetings without a date at any time. If the online meeting is already running, the button is called "Join the online meeting". Next to it is the name under which the person joins.

Participants start the online meeting on the same page if "Participants can open the meeting" is set to "Allowed" and they are logged in with the Microsoft account of their organisation. For them, the button "Start the online meeting" is active from the start, for online meetings without a date at any time. An owner or coach must start daily or weekly recurring online meetings. Step by step: [How do participants start an online meeting with Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.md)

Without a Microsoft login, the page also shows owners and coaches the warning "You need to log in with a Microsoft Azure account to create new online meetings." The button "Join the online meeting" then stays locked until someone with a Microsoft login has started the online meeting. Next to it is "(as guest)".

![How you recognise the missing Microsoft login: warning about logging in with a Microsoft Azure account, below it the locked button Join the online meeting with the addition as guest](assets/course_element_microsoft_teams_join_v2_en.png){ class="shadow lightbox" title="Online meeting from the owners' view · 2026.11.30" }

If participants may open the online meeting, they also see this warning without a Microsoft login.

## Participant view {: #participant_perspective}

When a participant opens the course element, the list "Current and upcoming online meetings" appears. If there are past online meetings, the list "Past online meetings" follows below it. Online meetings without a date are marked in the column "Without date" and always appear in the first list. A click on "Select" opens the page of the respective online meeting. Owners and coaches see the same lists in the segment "Online meetings", next to it the segment "Meeting management".

![List Current and upcoming online meetings with four online meetings, three of them without a date, each with the link Select](assets/course_element_microsoft_teams_overview_v1_en.png){ class="shadow lightbox" title="Segment Online meetings from the owners' view · 2026.10.05" }

Which button participants see on the page of the online meeting depends on whether the online meeting is already running:

| Button | Meaning |
|---|---|
| "Join the online meeting" | The online meeting has been started. A click opens it in Microsoft Teams in a new window. |
| "Join the online meeting", locked | Nobody has started the online meeting yet. |
| "Start the online meeting" | Nobody has started the online meeting yet, and the participant may start it themselves with their Microsoft login. |

Next to the button is the name under which the person joins. Without a Microsoft login in OpenOlat, it shows "(as guest)", regardless of the guest access of the course. Who starts the online meeting and when is described in the section [Start the online meeting](#start_meeting). Whether participants may also open it without a coach is determined by the setting "Participants can open the meeting" (see [Add online meeting: The settings in detail](#add_meeting)).

If meeting recording is switched on for the online meeting and the button is active, the section "Recordings" appears above the button: "This online meeting may be recorded. The recording may be published in OpenOlat after the online meeting." You only enter the online meeting once you have checked "I agree". After the online meeting, the recording appears on the same page in the list "Recordings". With "Open" you view it, provided it is published for your role. Guests only see a recording if the role "Guests" is selected. Details: [Meeting recording](#meeting_recording).

!!! info "Important"

    Joining is no longer possible for online meetings that have ended. The page of the online meeting then shows "The online meeting has already ended."

## Troubleshooting {: #troubleshooting}

For questions about using Microsoft Teams, the Microsoft help provides support:

[Microsoft Help: Troubleshoot in Microsoft Teams](https://support.microsoft.com/en-us/teams/platform/troubleshoot-in-microsoft-teams){:target="_blank"}

## Further information {: #further_information}

**Mentioned on this page**<br>
[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[Microsoft Learn: Limits and specifications for Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/limits-specifications-teams){:target="_blank"}<br>
[Microsoft Teams module >](../../manual_admin/administration/Teams_module.md)<br>
[Navigation >](../basic_concepts/Navigation.md)<br>
[How do participants start an online meeting with Microsoft Teams? >](../../manual_how-to/teams_participants_open/teams_participants_open.md)<br>
[Microsoft Help: Troubleshoot in Microsoft Teams](https://support.microsoft.com/en-us/teams/platform/troubleshoot-in-microsoft-teams){:target="_blank"}

**Further reading**<br>
[Virtual classrooms >](../basic_concepts/Virtual_classrooms.md)<br>
[Course Element "Zoom" >](zoom/index.md)<br>
[Events and Absences >](../basic_concepts/Events_and_Absences.md)<br>
[Group tools >](../groups/Using_Group_Tools.md)

**youtube**<br>
[Microsoft Teams](<https://www.youtube.com/embed/eyHOaF-ujuE>)<br>
[Subscriptions](<https://www.youtube.com/embed/h9gOqt7TR7Q>)

[To the top of the page ^](#microsoft_teams)
