# Course Element "vitero" {: #vitero}

## Profile

Name | vitero
---------|----------
Icon | :o_icon_o_vitero_icon:
Available since | Release 8.0
Functional group | [Communication and collaboration](Course_Elements/Communication_and_Collaboration/index.md)
Purpose | Integration of the vitero web conferencing software
Assessable | no
Specialty / Note | Commercial software, licence and server hosting required



## Tool-specific

With the course element "vitero", you integrate the vitero system for web conferencing, e-collaboration, live e-learning and language learning into your course. vitero (virtual team room) provides virtual team rooms for which you create meetings in the course. The licence of the connected vitero server determines which room sizes are available.

In the virtual meeting room, participants communicate via text chat, audio and video and share documents and the desktop. The vitero system is suitable for virtual team sessions, but also, for example, for frontal lectures. Owners and coaches of the course whom you enter in a meeting receive the role "Team leader" in vitero. You can find out more about the functions of the vitero system on the [homepage of vitero GmbH](http://www.vitero.de/).

## Configuration in the course editor

So that participants can meet online from the course, you create meetings as course owner. Each meeting has a team room, the online room of vitero. You open the meeting administration for this in the course editor or in the course itself:<br>
`Course > Administration > Course editor > Course element "vitero" > Tab "Configuration"`<br>
`Course > Course element "vitero" > Segment "Meeting administration"`

The meeting administration lists the meetings of the course element. With "Team room utilisation", you see which meetings are already booked in the team rooms today and tomorrow, with start, end and room size. With "Create meeting", you create a new meeting.

![In the meeting administration the buttons Create meeting and Team room utilisation are highlighted, above them the meeting list, still empty](assets/course_element_vitero_config_v1_en.png){ class="shadow lightbox" title="Configuration tab in the course editor · 2026.12.24" }

## Create meeting {: #configuration-in-the-course-run-closed-editor}

Under "Title", enter the name of the meeting. Under "Start" and "End", enter the start and end date of the meeting and select the "Room size". Under "Start buffer (minutes)", you define how many minutes before the start the room opens. Under "End buffer (minutes)", you define how many minutes after the end vitero closes the meeting definitively.

With the option "User can sign in themselves", all participants with access to the course element can enter themselves, as long as places are available. If you want to enter the participants yourself as owner, leave the option switched off.

With the option "Inspire" client you define that participants enter the team room with "Inspire", a program from vitero. The option appears as soon as it is switched on in the system administration under `Administration > External tools > vitero`.

With "OK" you create the meeting. The dialog carries the title "Edit" for a new meeting too:

![Fields of a new meeting, above them the notice that the details can no longer be modified after saving](assets/course_element_vitero_create_meeting_v1_en.png){ class="shadow lightbox" title="Edit dialog in the course element vitero · 2026.11.03" }

!!! info "Important"

    For participants, meetings are only visible if they are entered in this meeting or if the meeting carries the option "User can sign in themselves".

!!! warning "Attention"

    Check the details before you save. As the notice "The meeting settings are final and can not be modified later!" in the dialog says, you cannot change them afterwards. Only the option "User can sign in themselves" can still be switched on or off later.

## Further information {: #further_information}

[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[vitero GmbH](http://www.vitero.de/)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "BigBlueButton" >](bigbluebutton/index.md)<br>
[External tools: vitero >](../../manual_admin/administration/External_Tools_vitero.md)

[To the top of the page ^](#vitero)

