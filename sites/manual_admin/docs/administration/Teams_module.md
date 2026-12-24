# Microsoft Teams module {: #teams_module}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of this configuration.

Microsoft Teams is the web conferencing solution from Microsoft. In courses and groups, owners and coaches use it to create online meetings that participants join from within OpenOlat. System administrators define for the whole instance which types of online meetings are available, for example whether every meeting needs a date and therefore appears in the calendar.

You configure the module in the system administration under:<br>
`Administration > External tools > Microsoft Teams`

Above the view there are three buttons side by side, the segments "Configuration", "Online-meetings" and "Calendar". The active segment is highlighted, a click on another one switches the view below.

![Menu item Microsoft Teams under External tools: module switched on, enabled for five places, Online-Meetings without date/permanent set to Off, fields for access data made unreadable](assets/teams_module_overview_v1_en.png){ class="shadow lightbox" title="Microsoft Teams module in the system administration · 2026.11.27" }

The section [Prerequisites](#prerequisites) describes the prerequisites for the connection to Microsoft 365. How owners and coaches create individual online meetings is described in the user manual in the chapter [Course Element "Microsoft Teams"](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md). How the roles Organizer, Presenter and Attendee are assigned in a Teams meeting and what the moderator setting does is described there in the section [Roles in MS Teams](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md#teams_roles).

---

## Prerequisites {: #prerequisites}

Before you switch on the module, your organisation needs a tenant at Microsoft with the required Microsoft Teams licenses. The tenant is the Microsoft 365 environment of your organisation in Microsoft Entra ID, formerly Azure Active Directory.

Microsoft Teams uses the same app at Microsoft as the login with the Microsoft account. The app is the registration of OpenOlat in the Microsoft Entra admin center, often called the Azure app. You set it up for the cloud login: in the system administration under `Administration > Login > Cloud login`, this connection is called "Microsoft Azure Active Directory", on the login page the entry is called "Microsoft Azure AD", see [Cloud login: Microsoft Azure Active Directory](Login_Cloud_Login.md#azure). OpenOlat needs no separate access data for Microsoft Teams, even if the segment "Configuration" shows such fields, see [Application (client) ID, Client secret, Tenant GUID](#tenant_credentials).

So that persons can open online meetings, they log in to OpenOlat with the Microsoft account of their organisation (login via "Microsoft Azure AD"). OpenOlat creates the online meetings via the programming interface of Microsoft (Microsoft Graph API) on behalf of the logged-in person. Anyone who logs in another way, for example with OpenOlat username and password, sees a notice at the online meeting that opening it requires the login with the Microsoft account.

If participants are to start online meetings too, for example a study group without a coach, OpenOlat additionally needs a Microsoft account from the tenant of your organisation. It is the prerequisite for participants to be able to open online meetings. The ID that the account has at Microsoft (Object ID) is stored. Have it entered by the person who manages your server configuration, because the account can only be stored there. Without this entry, the setting "Participants can open the meeting" is missing in the online meetings, and only persons who may manage online meetings start them, in courses therefore owners and coaches. What they set and what applies to participants is described in the guide [How do participants start an online meeting with Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.md)

Which permissions OpenOlat requests from Microsoft at this login depends on the module and on meeting recording:

- **Always:** the basic permissions of every login, that is profile, e-mail address and reading the own account.
- **Module "Microsoft Teams" switched on:** additionally the permission to create online meetings (`OnlineMeetings.ReadWrite`). According to [Microsoft](https://learn.microsoft.com/en-us/graph/permissions-reference), this permission does not need admin consent.
- **Feature "Meeting recording" switched on as well:** in addition the permission to read recordings (`OnlineMeetingRecording.Read.All`). According to [Microsoft](https://learn.microsoft.com/en-us/graph/permissions-reference), it needs the consent of the administration of your tenant. If it is missing, the login fails for persons without administrator rights in the tenant, see [Set up permission and consent at Microsoft](#recording_permission).

If the module stays switched off because your organisation does not use Microsoft Teams in OpenOlat, the login only requests the basic permissions.

[To the top of the page ^](#teams_module)

---

## Configuration [:octicons-tag-16:{ title="from Release 15.4 (OO-5124)" }](https://track.frentix.com/issue/OO-5124) {: #tab_config}

In the segment "Configuration", you switch Microsoft Teams on for the instance. You define where and with which variants online meetings may be created. You also define whether OpenOlat takes over their recordings.

### Configuration of Microsoft Teams integration {: #teams_config}

The fields "Activate for" and "Online-Meetings without date/permanent" only appear when the module is switched on.

![Module switched on, marked are Activate for with five places and Online-Meetings without date/permanent set to On, access data made unreadable](assets/teams_module_config_v1_en.png){ class="shadow lightbox" title="Segment Configuration in the Microsoft Teams module · 2026.10.02" }

#### Module "Microsoft Teams" {: #module_enabled}

Switches Microsoft Teams on or off for the whole instance. If the module is switched off, the course element "Microsoft Teams" is not available for selection in the course editor.

#### Activate for {: #activate_for}

Enables Microsoft Teams individually for the places where online meetings are created: Course element "Microsoft Teams", "Course events", Course element "Appointment scheduling", "Groups" and "Supervisor chat".

#### Online-Meetings without date/permanent [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9666)" }](https://track.frentix.com/issue/OO-9666) {: #permanent_meetings}

Determines whether permanent reservations may be created in courses and groups. A permanent reservation is an online meeting without a start and an end. It is permanently open, but it does not appear in any calendar.<br>
With "On" (default), the selection "Add online-meeting" offers the variant "Add permanent meeting room". With "Off", this variant is missing in the course element "Microsoft Teams", in the group tool "Microsoft Teams" and in the course tool "Teams". Every new online meeting then needs a start and an end and appears in the calendar. This helps organisations that want to plan all online meetings and keep track of them in the calendar.<br>
Existing permanent reservations are kept when you set the option to "Off". They can still be opened, edited and saved without a date.<br>
The BigBlueButton module has the same setting under the name "Online-Meetings without date", see [BigBlueButton module](BigBlueButton_module.md#tab_config).

#### Application (client) ID, Client secret, Tenant GUID {: #tenant_credentials}

The segment only shows these three fields if access data for a tenant is stored in the server configuration. OpenOlat only displays them. Online meetings are created via the login of the person with their Microsoft account and the app from the cloud login, see [Prerequisites](#prerequisites). The app from the cloud login is decisive, even if these fields show a different application ID. The fields can only be changed in the server configuration.

### Meeting recording [:octicons-tag-16:{ title="from Release 21.1 (OO-9665)" }](https://track.frentix.com/issue/OO-9665) {: #meeting_recording}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of switching the function on and off. The administration of your tenant at Microsoft grants the permission and the consent in Azure.

If recordings of online meetings are to be available in OpenOlat and deleted again according to plan, switch on meeting recording here. OpenOlat then fetches the finished recordings from Microsoft Teams, stores them with the online meeting and shows them to the selected roles. Without the function, a recording stays in Microsoft Teams. What owners and coaches set for each online meeting is described in the user manual in the section [Meeting recording](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md#meeting_recording).

The section only appears when the module is switched on. The four settings after the switch only appear when the function "Meeting recording" is switched on.

![Meeting recording section with the function switched on, highlighting the four default settings for recording, recording start, automatic publishing and deletion period](assets/teams_module_recording_v2_en.png){ class="shadow lightbox" title="Section Meeting recording in the segment Configuration · 2026.12.23" }

#### Feature "Meeting recording" {: #recording_enabled}

Switches meeting recording on or off for the whole instance. If it is switched off, the recording settings are missing in every online meeting, and OpenOlat does not fetch any recording. This also applies to online meetings that were saved earlier with meeting recording switched on. Recordings that were already fetched stay stored, but the online meetings do not show them, and the automatic deletion pauses until the function is switched on again. By default, the function is switched off. [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9953)" }](https://track.frentix.com/issue/OO-9953)<br>
To switch it on, OpenOlat needs a key which protects the access tokens in the server configuration. If the key is missing, the section shows a warning, the switch cannot be switched on, and OpenOlat does not download any recordings.<br>
Before you switch it on, permission and consent are needed at Microsoft, see [Set up permission and consent at Microsoft](#recording_permission).

#### Meeting recording (default) {: #recording_default}

Default value for new online meetings, "On" or "Off". "Off" is selected by default. Owners and coaches can change the default value for each online meeting.

#### Recording start (default) {: #recording_auto_start}

Default value for when the recording begins: "Automatically when the meeting starts" or "Manually by the meeting host". The meeting host is the person who opens the online meeting. "Manually by the meeting host" is selected by default.

#### Automatically publish recording for (default) {: #recording_publishing}

Default value for the roles to which a recording is visible after the online meeting: "Owners and coaches", "Course / group participants", "All meeting's attendees (without guests)" and "Guests". If no role is checked, OpenOlat does not publish new recordings automatically. Owners and coaches then publish them manually after the online meeting with "Publish".

#### Delete recordings automatically {: #recording_deletion}

Number of days after which OpenOlat deletes a recording. The interface calls the period "days after meeting end", OpenOlat counts the days from the end of the recording. So the period also applies to recordings from permanent reservations, which have no meeting end. OpenOlat checks this once a day during the night. If the field remains empty or contains 0, OpenOlat does not delete any recording automatically.<br>
Only the recording is deleted, never the online meeting. Recordings that owners or coaches have marked as "Recording not deletable" are kept.

### Set up permission and consent at Microsoft {: #recording_permission}

The function "Meeting recording" changes the login via "Microsoft Azure AD". If the module "Microsoft Teams" and the function "Meeting recording" are switched on, OpenOlat additionally requests from Microsoft at every such login the permission to read recordings of online meetings. The administration of your tenant at Microsoft adds this permission in the app through which OpenOlat logs in to Microsoft (Azure app). It is the app whose "Client ID" is entered in the system administration under `Administration > Login > Cloud login` for "Microsoft Azure Active Directory", see [Cloud login: Microsoft Azure Active Directory](Login_Cloud_Login.md#azure).

According to [Microsoft](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis), the permission is found in the Microsoft Entra admin center under:<br>
`Entra ID > App registrations > "Your app" > API permissions > Add a permission > Microsoft Graph > Delegated permissions`<br>
There, `OnlineMeetingRecording.Read.All` is selected and confirmed with "Add permissions". With this delegated permission, OpenOlat reads the recordings on behalf of the logged-in person.

The permission only takes effect once the administration of your tenant at Microsoft grants consent to it. According to [Microsoft](https://learn.microsoft.com/en-us/graph/permissions-reference), `OnlineMeetingRecording.Read.All` needs this admin consent. According to [Microsoft](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent), a person with the role "Cloud Application Administrator" or "Application Administrator" at Microsoft may grant it. This person opens the same app and clicks the button for admin consent under "API permissions". If the consent is missing, Microsoft asks for the approval of an administrator at login. The login via "Microsoft Azure AD" then fails for persons without administrator rights in the tenant. [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9888)" }](https://track.frentix.com/issue/OO-9888)

![Three levels of permissions at the login via Azure AD, the third one needs consent in the tenant](assets/teams_module_azure_permissions_v1_en.svg){ class="shadow lightbox" title="Permissions of the login via Microsoft Azure AD · 2026.11.12" }

Therefore proceed in this order as soon as the key is stored in the server configuration:

1. Have the permission added in Azure and consent granted to it.
2. Have an account of the system administration ready that can log in with OpenOlat username and password: it is the way back if the consent is missing.
3. Switch on the function "Meeting recording" in OpenOlat and save. From the next login via "Microsoft Azure AD" on, OpenOlat requests the permission.

If Microsoft unexpectedly asks for the approval of an administrator at the login via "Microsoft Azure AD", first check whether the function "Meeting recording" is switched on. If the login fails because the consent is missing, there are two ways back: The administration of your tenant at Microsoft grants the consent, or a system administrator switches off the function "Meeting recording" and saves. The second way requires a login to OpenOlat without Azure AD, for example with OpenOlat username and password. If OpenOlat automatically redirects to Microsoft when it is called, you reach this login via the address of your installation with the addition `/maintenance/`, see [Cloud login: Automatic redirect](Login_Cloud_Login.md#automatic_redirect).

---

## Online-meetings {: #tab_online-meetings}

In the segment "Online-meetings", you keep track of all Microsoft Teams online meetings in the instance and clean up meetings that are no longer needed.

The table shows "Name", "Without date", "Start", "End" and "Context" for each meeting. Use the search to find individual meetings. With "Delete" you remove one meeting, or several selected meetings at once. OpenOlat then also deletes the calendar entry and the recordings it has taken over.

A click on the context opens the group or the course in which the meeting was created. For a meeting from a course element, it opens this course element directly. For online meetings that are created via the option "Course events", the column "Context" remains empty.

![All online meetings of the instance with the context as a link to the course or group and Delete in each row, for some of the meetings the context remains empty](assets/teams_module_meetings_v1_en.png){ class="shadow lightbox" title="Segment Online-meetings in the Microsoft Teams module · 2026.10.02" }

---

## Calendar {: #tab_calendar}

In the segment "Calendar", you see when many online meetings take place at the same time and detect bottlenecks early. The view opens in the week view and shows all Microsoft Teams online meetings with start and end. Permanent reservations do not appear here because they have no date.

With "Month", "Week", "Day" and "Year" you switch the view. "Year" lists the online meetings of the year one below the other.

![Week view with all Microsoft Teams online meetings, simultaneous meetings are shown side by side](assets/teams_module_calendar_v1_en.png){ class="shadow lightbox" title="Segment Calendar in the Microsoft Teams module · 2026.10.02" }

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "Microsoft Teams" >](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md)<br>
[Cloud login >](Login_Cloud_Login.md)<br>
[How do participants start an online meeting with Microsoft Teams? >](../../manual_how-to/teams_participants_open/teams_participants_open.md)<br>
[Microsoft: Microsoft Graph permissions reference >](https://learn.microsoft.com/en-us/graph/permissions-reference)<br>
[BigBlueButton module >](BigBlueButton_module.md)<br>
[Microsoft: App registration and API permissions >](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis)<br>
[Microsoft: Grant tenant-wide admin consent >](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent)

**Further reading**<br>
[Group tools >](../../manual_user/groups/Using_Group_Tools.md)<br>
[Virtual classrooms >](../../manual_user/basic_concepts/Virtual_classrooms.md)

[To the top of the page ^](#teams_module)
