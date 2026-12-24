# Course Element "Adobe Connect" {: #adobe_connect}

## Profile

Name | Adobe Connect
---------|----------
Icon | :o_icon_o_vc_icon:
Available since | Release 14.0 (OO-3888)
Functional group | [Communication and collaboration](Course_Elements/Communication_and_Collaboration/index.md)
Purpose | Integration of the Adobe Connect web conferencing software 
Assessable | no
Specialty / Note | Adobe Connect is commercial software. To use the course element, a separate license and server hosting is required.

For a lecture, office hours or another meeting with Adobe Connect, participants open the course element in the course. There they see the list of meetings and open one of them with "Select":

![In the list "Upcoming meetings", participants see the name, start date and end date and open a meeting with "Select"](assets/course_element_adobe_connect_view_v1_en.png){ class="shadow lightbox" title="Course element Adobe Connect in the course view · 2026.12.24" }



## Tool-specific

By default, course owners and coaches are Adobe Connect administrators and participants are Connect participants with no other rights.

In the Connect room, various elements (pods) are available, which can be combined with each other and organized in "layouts". For example, presentation files can be uploaded and an event recording can be activated. Both the uploaded presentation files and the recordings are visible in OpenOlat for course owners and coaches and can be made available to course participants in full or in part.

![Button "Join the meeting", below it in the Content area the recordings with the "Share files" button](assets/AC_Files_EN.png){ class="shadow lightbox" title="Meeting in the Adobe Connect course element" }

## Configuration in the course editor

Before you create meetings, you define as course owner how participants enter the room of a meeting ("virtual classroom"): at any time or only at the scheduled date, on their own or only once a moderator is present. The moderators are the owners and coaches of the course. You find the settings in the tab "Configuration":<br>
`Course > Administration > Course editor > Course element "Adobe Connect" > Tab "Configuration"`

The field "Access authorisation" offers three checkboxes:

* **Virtual classroom shall only be available at defined dates**: The room opens for participants at the start of the meeting. With the prep time that you enter when creating the meeting, it opens earlier. Leave the checkbox empty if participants are to enter the room any time before the scheduled date.
* **Moderator must be in classroom to grant access to users**: A moderator grants access in the room. This checkbox is ticked by default. Leave it empty if everyone who has the link to the room in Adobe Connect is to enter directly. The setting applies to meetings that you create afterwards.
* **Only moderators are allowed to open this virtual classroom**: The room opens for participants as soon as a moderator has clicked "Start the meeting" in the course.

Apply your selection with "Save". It takes effect in the course as soon as you publish the course.

![Three checkboxes in the field "Access authorisation": entry only at the date, confirmed by a moderator, opened only by them](assets/course_element_adobe_connect_config_v1_en.png){ class="shadow lightbox" title="Configuration tab in the course editor · 2026.12.24" }

## Configuration in the course view {: #configuration-in-the-course-run-closed-editor}

After you have added the course element, create a meeting as a course owner in the course with the course editor closed. To do this, open the course element: two buttons appear side by side above its view, the segments "Meetings" and "Configuration". The active segment is highlighted, and a click on the other one switches the view below. Click the button "Add meeting" in the segment "Configuration":<br>
`Course > Course element "Adobe Connect" > Segment "Configuration" > Button "Add meeting"`

In the dialog, you name the meeting and define when it is available:

* **Name** and **Description**: The name appears in the list in the segment "Meetings". The description is visible as soon as someone selects the meeting.
* **Start date** and **End date**: Both are mandatory if the meeting has a date.
* **Prep time (min.)** and **Follow-up (min.)**: If access is restricted to defined dates in the course editor, participants enter the room earlier by the prep time. Add a follow-up time if necessary.
* **Type**: With "Permanent", the meeting is available without a date. All permanent meetings of a course element share the same room.
* **Template**: If your Adobe Connect server offers templates for rooms, select one of them or "No template".

With "OK" you create the meeting.

![Fields Name, Description, Template, type "Permanent", start and end date with prep and follow-up time](assets/AC_Anlegen_EN.png){ class="shadow lightbox" title="Add meeting dialog" }

You control access to the course element in the course editor, as with all other course elements: in a conventional course via the tabs "Visibility" and "Access", in a learning path course via the tab "Learning path".

A course element "Adobe Connect" can contain several differently configured meetings. System administrators define whether all meetings lead to the same or to different Adobe Connect rooms: `Administration > External Tools > Adobe Connect`.

The segment "Meetings" shows the meetings set up in the same overview that coaches and participants also see. Upcoming and permanent meetings are in the list "Upcoming meetings", past ones in the list "Old meetings".

![Lists Upcoming meetings and Old meetings with start and end date, a "Select" link in each row](assets/AC_overview_EN.png){ class="shadow lightbox" title="Segment Meetings in the Adobe Connect course element" }

"Select" opens the meeting. As a course owner or coach, you go from there to the virtual classroom with all tools of the room. Depending on the state of the meeting, the button is called "Start the meeting", "Join the meeting" or "Go to the meeting room". Participants register for the meeting with "Register" the first time, and OpenOlat sets up their account on the Adobe Connect server if necessary. After that, "Join the meeting" takes them to the virtual classroom.

!!! note "Link to further information"

    Adobe Connect Provider Website: <https://www.adobe.com/de/products/adobeconnect.html>

    If your university uses the [DFN server](https://www.conf.dfn.de/anleitungen-und-dokumentation/adobe-connect) of the German National Research and Education Network for Adobe Connect, you will find instructions there.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[Adobe Connect (provider website)](https://www.adobe.com/de/products/adobeconnect.html)<br>
[DFN server](https://www.conf.dfn.de/anleitungen-und-dokumentation/adobe-connect)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "GoToMeeting" >](Course_Element_GoToMeeting.md)<br>
[Virtual classrooms >](../basic_concepts/Virtual_classrooms.md)<br>
[External tools: Adobe Connect >](../../manual_admin/administration/External_Tools_Adobe_Connect.md)

[To the top of the page ^](#adobe_connect)
