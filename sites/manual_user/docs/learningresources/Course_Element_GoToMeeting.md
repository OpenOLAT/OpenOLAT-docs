# Course Element "GoToMeeting" {: #gotomeeting}


## Profile

Name | GoToMeeting
---------|----------
Icon | :o_icon_o_gotomeeting_icon:
Available since | Release 10.5 (OO-1944)
Functional group | [Communication and collaboration](Course_Elements/Communication_and_Collaboration/index.md)
Purpose | Integration of the virtual training platform GoToMeeting (GoToTraining)
Assessable | no
Specialty / Note | GoToMeeting (GoToTraining) is commercial software. To use the course element, your organisation needs a separate license for GoToTraining.


## Tool-specific {: #tool_specific}

!!! note "Link to further information"

    Tool Website: <https://www.goto.com/training>

## Configuration in the course editor {: #editor_config}

In the course editor, you add the course element and publish the course. You create the trainings afterwards directly in the course.

## Configuration in the course view {: #closed_editor_config}

To meet the participants online, you create a training as course owner; this is what OpenOlat calls a meeting with GoToMeeting. To do this, open the course element with the course editor closed. Two buttons appear side by side above its view, the segments "Trainings" and "Configuration":<br>
`Course > Course element "GoToMeeting" > Segment "Configuration" > Button "Add new training"`

In the dialog, you define under which account and when the training takes place:

* **Organizers**: The GoToMeeting account under which the training runs. You can choose from the accounts that system administrators have stored and your own. If two trainings overlap, select a different account for each.
* **I have an account**: With this button, you store your own account with username and password. Under "Label", you give it the name that it carries in the field "Organizers".
* **Name** and **Description**: Participants see both when they open the training.
* **Start training** and **End**: In these two date fields, you define the start and end of the training.

All fields except the description are mandatory. With "OK" you create the training. The example shows the dialog before an account is selected:

![Completed example with name, description, start and end of the training, above them the still empty required field Organizers and the "I have an account" button](assets/course_element_gotomeeting_config_v1_en.png){ class="shadow lightbox" title="Add new training dialog · 2026.12.24" }

The training then appears in the segment "Trainings". Coaches and participants see this list directly when they open the course element. "Select" opens the training:

* **Owners and coaches** start it with the button "Start training", at the earliest 60 minutes before the start.
* **Participants** register with "Register" until the start. From the start, they enter the meeting room with "Join", even without prior registration.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[Website GoToTraining >](https://www.goto.com/training)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "Adobe Connect" >](Course_Element_Adobe_Connect.md)<br>
[Virtual classrooms >](../basic_concepts/Virtual_classrooms.md)<br>
[External tools: GoToMeeting >](../../manual_admin/administration/External_Tools_GoToMeeting.md)

[To the top of the page ^](#gotomeeting)

