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



## Tool-specific

By default, course owners and coaches are Adobe Connect administrators and participants are Connect participants with no other rights.

In the Connect room, various elements (pods) are available, which can be combined with each other and organized in "layouts". For example, presentation files can be uploaded and an event recording can be activated. Both the uploaded presentation files and the recordings are visible in OpenOlat for course owners and coaches and can be made available to course participants in full or in part.

![Button "Join the meeting", below it in the Content area the recordings with the "Share files" button](assets/AC_Files_EN.png){ class="shadow lightbox" title="Meeting in the Adobe Connect course element" }

## Configuration in the course editor

Here, the "Configuration" tab is available for further settings:<br>
`Course > Administration > Course editor > Course element "Adobe Connect" > Tab "Configuration"`

## Configuration in the course view {: #configuration-in-the-course-run-closed-editor}

After you have added the course element, create a meeting as a course owner in the course with the course editor closed. To do this, open the course element: two buttons appear side by side above its view, the segments "Meetings" and "Configuration". The active segment is highlighted, and a click on the other one switches the view below. Click the button "Add meeting" in the segment "Configuration":<br>
`Course > Course element "Adobe Connect" > Segment "Configuration" > Button "Add meeting"`

Then the following dialog appears:

![Fields Name, Description, Template, type "Permanent", start and end date with prep and follow-up time](assets/AC_Anlegen_EN.png){ class="shadow lightbox" title="Add meeting dialog" }

The meeting appears under the entered name in the segment "Meetings". The description is visible as soon as someone selects the meeting.

If your Adobe Connect server offers templates for rooms, choose one of them or "No template". Also define whether the meeting is available permanently or only on a certain date. To allow participants to join a scheduled meeting before it starts, enter a prep time in minutes. Add a follow-up time if necessary.

You control access to the course element in the course editor via the tabs "Visibility" and "Access", as with all other course elements.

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
