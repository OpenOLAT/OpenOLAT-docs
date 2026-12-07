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



The course element "E-mail" serves as a contact form: participants use it to write an e-mail to recipients you define in the course editor. The e-mail is sent by the person who fills in the form and clicks "Send". Depending on the mail settings of the instance, the address of the OpenOlat instance appears as the sender instead, so that the e-mail is not rejected or sorted out as spam. A reply from the recipients still goes to the person who sent the form.

You define the recipients in the course editor in the tab "Recipient". There are two ways, which you can also combine:

* **Members of the course:** With "Distribution to owners", "Distribution to coaches" and "Distribution to participants", the e-mail goes to members of the course and its [groups](../groups/index.md). The next section describes the selection.
* **Any addresses:** If you check "Distribution to e-mail addresses", the field "E-mail addresses" appears in the same tab. There you enter the addresses the e-mail is to be sent to, including addresses of persons outside of OpenOlat. Each address is on a separate line.

## Distribution to owners, coaches and participants [:octicons-tag-16:{ title="from Release 15.4 (OO-5147)" }](https://track.frentix.com/issue/OO-5147){:target="_blank"}

Check the checkboxes of the members you want to write to. If you check "Distribution to coaches" or "Distribution to participants", a selection appears below it, with which you determine which ones are meant:

* **All coaches** and **All participants:** the members of the course and of all groups that belong to the course.
* **All coaches of the course** and **All participants of the course:** only the members entered directly in the course, without the groups.
* **All coaches of the selected groups** and **All participants of the selected groups:** only the members of the groups you determine below with "Select group" or "Select learning area". A [learning area](Learning_Areas.md) combines several groups of the course. The groups of the course are available for selection.
* **Assigned coaches** (only for coaches): the coaches where the writing person is a participant: in the course itself, in a group of the course or in an implementation the course belongs to. If there are none, the e-mail goes to the coaches entered directly in the course, and if there are none either, to the course owners.

Without selected recipients, the tab cannot be saved.

In the same tab "Recipient", you can optionally specify default values in the fields "Subject (template)" and "Message (template)".

 * **Subject:** If the subject is predefined, it cannot be changed by the participants. If the subject is left empty in the template, the participants have to define their own subject (mandatory field).
 * **Message:** The predefined message can be edited by the participants when sending an e-mail.

In addition, the message / subject can be designed with the use of variables
personal and course-related.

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

By means of a suitable short title for the course element "E-mail", you can provide your course participants with information to whom they can send messages. For privacy reasons they will not be able to see the recipients' addresses in your e-mail form.

!!! tip "Tip"

    An element "E-mail" with similar functions, but without specific configuration, can also be found in the [toolbar](Course_Settings_Toolbar.md).

## Further information {: #further_information}

[Administration and organisation >](Course_Elements/Administration_and_Organisation/index.md)<br>
[Groups >](../groups/index.md)<br>
[Learning areas >](Learning_Areas.md)<br>
[Toolbar >](Course_Settings_Toolbar.md)

[To the top of the page ^](#mail)
