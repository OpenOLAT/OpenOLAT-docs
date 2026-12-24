# Course Element "Form" {: #course_element_form}

## Profile

Name | Form
---------|----------
Icon | :o_icon_o_icon_form:
Available since | Release 15.5 (OO-5338)
Functional group | [Assessment](Course_Elements/Assessment/index.md)
Purpose | Course element for integration of learning resource "Form"
Assessable | no
Specialty / Note | 



With the course element "Form" you add the learning resource form to a course. By default, participants fill out the form once (see [Filling out the form multiple times](#multiple_execution)). OpenOlat assigns the answers to the name of the person.

In the tab "Form" you set a deadline for filling out the form if required and complement it with a [course reminder](../learningresources/Course_Reminders.md). If the [confirmation e-mail](#confirmation_email) is switched on for them, participants receive a confirmation e-mail with the date and time of submission and their completed form as a PDF attachment when they submit.

In the course, coaches see in the overview table which participants have already completed the form. Coaches can reopen a submitted form so that the participant can continue editing it, or reset it completely. A click on a participant shows their completed form. The form data of all participants are available as Excel export.

The course element is suitable if participants have to fill out certain forms, for example before a laboratory internship or as confirmation that they performed a task independently.

## Integrate forms [:octicons-tag-16:{ title="from Release 15.5 (OO-5338)" }](https://track.frentix.com/issue/OO-5338){:target="_blank"}

You find out how to create forms and integrate them into courses in the [How-to section](../../manual_how-to/create_a_form/create_a_form.md).

After you have added the course element Form to the course, the following tabs are available in the course editor:

![The tabs Title and description, Layout, Learning path, Form and Reminders are marked: they hold all settings of the course element Form](assets/course_element_form_tabs_v1_en.png){ class="shadow lightbox" title="Course element Form in the course editor · 2026.11.03" }

In the tabs "Title and description" and "Layout" you enter general descriptions and information about the course element and define its presentation. In the [tab Learning path](../learningresources/Learning_path_course_Course_editor.md) you define the settings that only apply to learning path courses. Conventional courses have the tabs "Visibility" and "Access" instead. There you define who can see and use this course element.

### Tab "Form"

You configure the course element in the tab "Form": `Course > Administration > Course editor > Course element "Form" > Tab "Form"`. In the first step, you select an existing form or create a new one. As long as no form is selected, the tab offers three ways:

* **Select**: You connect the course element with a form that already exists as a learning resource.
* **Create**: You create a new learning resource "Form", which OpenOlat connects with the course element right away.
* **Import**: You import a form that is available as a file.

![As long as no form is selected, the tab Form offers the buttons Select, Create and Import](assets/course_element_form_empty_state_v2_en.png){ class="shadow lightbox" title="Form tab in the course editor · 2026.12.17" }

"Select" opens the dialog "Select form". It first shows the view "My forms" with all forms you own. Click the row of a form and then "Select" to add the form to the course. Which forms the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

![A click on the row selects the form, Select adds it to the course; the views at the top also show forms shared with you](assets/course_element_form_select_dialog_v2_en.png){ class="shadow lightbox" title="Select form dialog · 2026.12.17" }

A newly created form is empty. You add elements, questions and text fields in the [form editor](Form_Editor/index.md).

If you create a form in the course editor, OpenOlat automatically creates a new learning resource "Form". You also find it in the [Authoring area](../area_modules/Authoring/index.md) under "My entries" and can include it in further courses and course elements.

Once a form is selected, the tab shows its title and the number of "Responses in this course". It shows you whether the form is already in use in this course. With "Preview" you see the form the way participants fill it in. With the button "Edit learning resource" you open the learning resource "Form" and design the form in the form editor. Owners of the form, learning resource managers and administrators see the button. With "Replace" you select a different form, with the arrow next to it you import one with "Import".

![Marked are Filling out the form multiple times, Relative dates, Completion deadline and Confirmation e-mail, above them the assigned form with Preview, Replace and Edit learning resource](assets/course_element_form_tab_form_v2_en.png){ class="shadow lightbox" title="Form tab in the course editor · 2026.11.03" }

!!! warning "Attention"

    As soon as at least one person has opened the form in the course, it can no longer be replaced. The tab then only offers "Preview" and "Edit learning resource", and in the form editor you only change texts. If someone opens the form while you are editing the tab, OpenOlat shows the message "The form can not be replaced anymore." when you replace it. If you need a different form, add a new course element "Form" and embed the desired form there. If owners delete all form entries with "Reset all data" in the view outside the course editor, the form can be replaced again until someone opens it anew.

#### Filling out the form multiple times {: #multiple_execution}

In some cases, participants fill out a form only once, for example for feedback on a course. In other cases, the same person should fill out a form several times, for example for several orders. For this, switch on "Filling out the form multiple times".

#### Completion deadline {: #completion_deadline}

Under "Completion deadline" you define until when participants can fill out the form. You choose a fixed or a relative date, for example x days after the first course visit. As soon as an end date is set, the tab "[Reminders](../learningresources/Course_Reminders.md)" is also available. With it you remind participants by e-mail a few days before the deadline, for example, to fill out the form.

#### Confirmation e-mail {: #confirmation_email}

Under "Confirmation e-mail" you choose who receives a confirmation by e-mail after a submission: "Owners", "Coaches", "Participant" and "External e-mail addresses". Participants receive their completed form as a PDF attachment, the other recipients receive the respective completed form after each submission, also as a PDF.


## View: Owners and Coaches

Outside the course editor, owners and coaches see an overview of the participants with their status in the course element, for example "Not started". With the filters you narrow down the overview, for example to all persons who have not yet started the form. A click on a person shows their completed form.

With the button "Export data" at the top right you export the completed forms. The export creates an archive: an Excel file with all form data and one PDF file per submitted form. If a person has completed the form more than once, each submission appears as a separate entry with its own PDF file. If you select individual persons in the table, an additional button "Export data" appears that only exports the forms of the selected persons. For an individual person, the action "Form as PDF" is available in the three-dot menu at the end of the row. [:octicons-tag-16:{ title="from Release 20.2.1 (OO-9048)" }](https://track.frentix.com/issue/OO-9048){:target="_blank"}

You reopen a submitted form for editing with "Reopen" in the three-dot menu of the row. "Reset data" in the same menu deletes the form data of this person. With "Reset all data" in the three-dot menu at the top right, owners delete all form entries at once.

![Marked are the button Export data and the three-dot menu at the top right, the button Export data for the selected persons and the three-dot menu of a row with Form as PDF, Reopen and Reset data](assets/course_element_form_participant_list_v1_en.png){ class="shadow lightbox" title="Participant list of the course element Form · 2026.11.03" }

After "Reset data", the person appears in the overview with the status "Not started". To take a person off the list, remove them as a participant in the [member management](../learningresources/Members_management.md) of the course.

If the form submission has a [deadline](#completion_deadline), two buttons appear side by side above the view for owners, the segments "Participants" and "Reminders". The active segment is highlighted, and a click on the other one switches the view below. In the segment "Reminders", owners create new [reminders](../learningresources/Course_Reminders.md) and see which ones have already been sent.

## View: Participants

Participants see the form directly when they open the course element and fill it out there. With "Quick save" they save their entries before they are finished.

![Form with a choice question and a text field, below them the buttons Save and finish and Quick save: participants fill in the form directly in the course](assets/course_element_form_participant_view_v2_en.png){ class="shadow lightbox" title="Course element Form in the course view · 2026.11.06" }

With "Save and finish" participants submit the completed form. After that they can only view it.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment >](Course_Elements/Assessment/index.md)<br>
[Course Reminders >](../learningresources/Course_Reminders.md)<br>
[How do I create a form learning resource? >](../../manual_how-to/create_a_form/create_a_form.md)<br>
[Learning path course - Course editor >](../learningresources/Learning_path_course_Course_editor.md)<br>
[The form editor >](Form_Editor/index.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Members management >](../learningresources/Members_management.md)

**Further reading**<br>
[Course Element "Survey" >](../learningresources/Course_Element_Survey.md)<br>
[Forms in courses >](../learningresources/Forms_in_Courses.md)<br>
[Course Administration: Archiving & Reporting >](Course_Archiving/index.md)

[To the top of the page ^](#course_element_form)
