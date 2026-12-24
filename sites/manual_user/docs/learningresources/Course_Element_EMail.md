# Course Element "E-mail"  {: #mail}


## Profile

Name | E-mail
---------|----------
Icon | :o_icon_o_co_icon:
Available since | Release 7.1 or earlier
Functional group | [Administration and organisation](Course_Elements/Administration_and_Organisation/index.md)
Purpose | Contact form with e-mail sending
Assessable | no
Specialty / Note |



The course element "E-mail" serves as a contact form: participants use it to write an e-mail to recipients you define in the course editor. You also predefine the subject and message if needed.

If needed, the participants attach files in the form, by default up to 5 MB in total. With "Copy sent to addresser", they receive a copy of the e-mail themselves.

![Participants only complete the message in the form: recipients and subject are predefined and cannot be changed, the addresses remain hidden](assets/course_element_email_view_v1_en.png){ class="shadow lightbox" title="Course element E-mail as seen by participants · 2026.12.24" }

Name the group of recipients in the title of the course element (tab "Title and description", field "Title in course menu"), for example "Question to the coaches". The participants then already know in the course menu whom they are writing to. The e-mail addresses of the recipients remain hidden for privacy reasons.

The sender of the e-mail is the person who clicks "Send" in the form. Depending on the mail settings of OpenOlat, the e-mail shows the address of the system instead. In both cases, a reply from the recipients goes to the person who sent the form.

You define the recipients in the course editor in the tab "Recipient":<br>
`Course > Administration > Course editor > Course element "E-mail" > Tab "Recipient"`

There are two ways, which you can also combine:

* **Members of the course:** With "Distribution to owners", "Distribution to coaches" and "Distribution to participants", the e-mail goes to members of the course and its [groups](../groups/index.md). The next section describes the selection.
* **Any addresses:** If you check "Distribution to e-mail addresses", the field "E-mail addresses" appears in the same tab. There you enter the addresses the e-mail is to be sent to, including addresses of persons outside of OpenOlat. Each address is on a separate line.

## Distribution to owners, coaches and participants [:octicons-tag-16:{ title="from Release 15.4 (OO-5147)" }](https://track.frentix.com/issue/OO-5147){:target="_blank"}

Check the checkboxes of the members the e-mail is to be sent to. For "Distribution to coaches" and "Distribution to participants", a selection appears below, with which you determine which ones are meant:

* **All coaches** and **All participants:** the members of the course and of all groups that belong to the course. If the course is assigned to an implementation in the [Course Planner](../area_modules/Course_Planner/index.md), its members are added.
* **Assigned coaches** (only for coaches): the coaches who are in the same group or implementation as the writing person. If the person is entered directly in the course as a participant, these also include the coaches entered there. If assigned coaches are missing, the e-mail goes to the coaches entered directly in the course. If these are missing too, it goes to the course owners.
* **All coaches of the course** and **All participants of the course:** only the members of the course itself and of the implementation.
* **All coaches of the selected groups** and **All participants of the selected groups:** only the members of the groups you determine below with "Select group" or "Select learning area". A [learning area](Learning_Areas.md) combines several groups of the course.

![The checkmark at "Distribution to coaches" opens the selection of which coaches receive the e-mail](assets/course_element_email_config_v1_en.png){ class="shadow lightbox" title="Course editor, E-mail, tab Recipient · 2026.12.24" }

## Predefining subject and message {: #subject_message}

In the same tab, in the fields "Subject (template)" and "Message (template)", you predefine a text if needed:

* **Subject:** A predefined subject is fixed and applies to every e-mail. If you leave the field empty, the participants enter a subject themselves (mandatory field).
* **Message:** The participants adapt a predefined message as they like before sending.

In both fields you can also use variables, for example for the name of the writing person or the name of the course. The next section shows which ones there are.

Save the settings with "Save". For this, at least one of the checkboxes "Distribution to …" must be checked. Participants see the changes as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.

## Use of variables [:octicons-tag-16:{ title="from Release 15.4 (OO-5070)" }](https://track.frentix.com/issue/OO-5070){:target="_blank"}

The following variables can be used in the subject and text of the e-mail:

| Variable | Description |
| ---|--- |
| `$firstname` | The participant's first name | 
| `$lastname` | The participant's last name  |
| `$fullName` | The participant's full name  |
| `$username` | The username  |
| `$email` | The participant's e-mail address  |
| `$courseurl` | The internet address of the course  |
| `$coursename`| The name of the course as on the info page  |
| `$coursedescription` | The description of the course as on the info page  |

!!! note "Note"

    The user variables refer to the person who triggers and sends the e-mail via the button "Send".

!!! tip "Tip"

    An element "E-mail" with similar functions, but without specific configuration, can also be found in the [toolbar](Course_Settings_Toolbar.md).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Groups >](../groups/index.md)<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Learning areas >](Learning_Areas.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Toolbar >](Course_Settings_Toolbar.md)

**Further reading**<br>
[Course Element "Info messages" >](Course_Element_Notifications.md)<br>
[Members management >](Members_management.md)

[To the top of the page ^](#mail)
