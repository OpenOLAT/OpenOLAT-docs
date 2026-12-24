# How do I record an oral exam in OpenOlat? {: #oral_exam}


??? abstract "Objectives and content of this instruction"

    With the help of this guide, you should be able to conduct oral exams using OpenOlat. You will learn how to set up a course that allows you to efficiently record oral exams.


??? abstract "Target group"

    [x] Authors [x] Coaches  [ ] Participants

    [x] Beginners [x] Advanced users  [x] Experts


??? abstract "Expected previous knowledge"

    * ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)<br>
    * Familiarity with the [form element rubric >](../../manual_user/learningresources/Form_Element_Rubric.md)



---

## Oral exams in OpenOlat: Why? {: #why}

If learners have already taken OpenOlat courses and completed written exams in OpenOlat, this data and all information about the learners is already recorded in OpenOlat. To avoid having to re-enter participant data separately for the oral exam, it makes sense to conduct oral exams using OpenOlat as well. This way, all participant data and results can be managed together in OpenOlat. Overall results from both written and oral exams can also be calculated immediately in OpenOlat.

In OpenOlat, you can create forms, specifically with the [form element rubric](../../manual_user/learningresources/Form_Element_Rubric.md). With it, you prepare the structure and the questions of an oral exam.

[To the top of the page ^](#oral_exam)

---


## Step 1: Are all participants in the oral exam registered in OpenOlat? {: #step_1}

In most cases, all exam participants are already registered in OpenOlat. However, at the start of your preparations, please check whether all participants in the oral exam are already registered in OpenOlat. If not, they will need to be added in the user management.
To do this, go to the user management:<br>
`User management > Create user`

If you are not yet familiar with user management, you can find more information here:<br>
[Administration manual: User management >](../../manual_admin/usermanagement/index.md)

[To the top of the page ^](#oral_exam)

---


## Step 2: Creating a course for the oral exam {: #step_2}

Create a standalone course in the authoring area. Here's how to create a course:<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)


### Which course element? {: #step_2a}

Typically, the record of an oral exam includes a manually completed assessment. Either an online form or a printed version may be used. The [course element "Assessment"](../../manual_user/learningresources/Course_Element_Assessment.md) is particularly well-suited for both situations.


(In principle, a course element "Form" can also be used, but it does not issue a "Passed". Therefore, in this case, an additional course element "Assessment" is required.)


### Breakdown of oral exam topics {: #step_2b}

Depending on the subject matter of the exam, you usually examine different topic areas. The topic areas help determine how you divide up the forms in a logical manner.

**Example 1:**<br>
You can create a course with 1 course element "Assessment", which contains 1 form that, in turn, contains 10 rubric elements covering 10 topic areas.

**Example 2:**<br>
You can create 10 course elements of the type "Assessment", each with 1 form.


### Settings in the tab "Assessment"

![All settings of the tab Assessment at a glance: rubric assessment, score from the rubric form, grading with a rating scale and the options in the section Assessment form](assets/oral_exam_step2b_v1_en.png){ class="shadow lightbox" title="Tab Assessment of the course element Assessment · 2026.11.27" } 

#### Set status "To review" if accessible {: #initial_status}

During an oral exam, the examiners assess on the spot, a later review as with written exams is not needed. The option is available in learning path courses, and it is switched on in a newly inserted course element. Therefore, switch it off for the oral exam.

#### Rubric assessment {: #rubric_assessment}

The rubric element is a key component of the assessment of an oral exam. Switch on this switch, and then select, import, or create a rubric form.<br>
![Dialog for choosing the rubric form with the buttons Create and Import file above the list of entries](assets/oral_exam_step2_form_v1_de.png){ class="shadow lightbox" title="Dialog for choosing the rubric form" }<br>
If you don't want to create a form right away, you can do so later in the authoring area ([Step 3](#step_3)) and then embed it ([Step 4](#step_4)).

#### Score granted {: #score_granted}

Since we use a rubric form for the oral exams, OpenOlat takes the points from the rubric: under "Score", select the option "Transfer sum from rubric form" or "Transfer average from rubric form".<br>
If you use multiple course elements "Assessment" within an oral exam (a course), adjust separately assessed parts of the oral exam for the overall assessment with the "Scaling factor".<br>
**Example:**<br>
The oral exam consists of 3 parts, each of which accounts for one third of the overall assessment. If the form for one part of the exam allows for a maximum of 50 points, while the forms for the other parts allow for a maximum of 100 points each, the points for the first part must be doubled (scaling factor 2) so that it carries the same weight in the overall assessment.

#### Levels/Grading {: #grading}

Once "Score granted" has been switched on, you can also switch on and further configure the option "Levels/Grading".<br>
By default, results in OpenOlat are assessed using points. By enabling this option, the points are converted with a rating scale into a grade or a level of another rating system.<br>
[More about rating systems >](../../manual_admin/administration/Assessment_translate_points_in_grades_admin.md)

#### Rating scale {: #rating_scale}

Click "Edit rating scale" to select a scale and make further settings if required. The scale also specifies whether and from which point a rating scale is associated with a passed/not passed.<br>
Under "Assignment", you define who assigns the level of the rating scale: with "Manually by coach" the coaches, with "Automatically on score change" OpenOlat based on the score achieved.

#### Display passed / not passed or Success criterion {: #display_passed}

Which setting appears here depends on the option "Levels/Grading":<br>
**With levels/grading:** The field "Success criterion" shows from which grade or level on the exam is passed, e.g. "Passed with 4 (Grade)". The selected [rating scale](#rating_scale) sets the value, you cannot change it at this point. If the scale has no passing, the field is missing, and the course element does not award passed or not passed.<br>
**Without levels/grading:** With the switch "Display passed / not passed" you define whether the course element awards passed or not passed and displays it to the participants. Under "Type of display" you select "Manually by coach" or "Automatic (using cut value)". The automatic display requires that "Score granted" is switched on. You then enter the "Passed cut value".

#### Include in course assessment {: #course_assessment}

The option appears in learning path courses. If it is enabled, the points of this course element count toward the score threshold that is set under `Course > Administration > Settings > Assessment` for passing the course. Likewise, the course element counts among the course elements needed to pass the course.<br>
If you are using multiple course elements "Assessment" for the oral exam, please make sure this option is selected in all of them.

#### Individual comment {: #individual_comment}

If this checkbox is selected, the examiners (role "Coach") see a field where they can enter individual comments for the examinees.

#### Individual assessment documents {: #individual_assessment_documents}

Check this box to allow the examiners to provide individual documents, e.g. as feedback.

#### Instructions for the coach {: #instructions_for_coaches}

You store general information for the examiners (role Coach) in the tab "Title and description" of the course element under the link "Insert additional information (Objectives, instructions, instructions for the coach)". For example, you can use this to remind all examiners of the general guidelines for the oral exam.

#### Examiners' view {: #coach_view}

This is how the examiners later see the assessment of a person:<br>
![Assessment of a person with the section Rubric assessment and fields for score, passed, comments and assessment documents](assets/oral_exam_step2_result_v1_de.png){ class="shadow lightbox" title="Assessment of a participant as seen by the coaches" } 

---

### Setting the time

An execution period specified in the settings in the tab "Execution" applies only to participants. Since only the examiners (role coach or owner) access the course during the oral exam, this setting is irrelevant in this case.

[To the top of the page ^](#oral_exam)

---

## Step 3: Creating a form for the oral exam {: #step_3}

If you did not create a rubric form when setting up the course element in the previous step 2, you can create a new one (or a different form to replace the existing one) in the authoring area:<br>
`Authoring > Create > Form`

![Create menu in the authoring area with the entry Form highlighted](assets/oral_exam_step3a_v1_de.png){ class="shadow lightbox" title="Authoring area" } 

A newly created form does not yet contain a rubric element. You add it in the course editor: select the course element, open the tab "Assessment" and click "Edit" under "Rubric form". Alternatively, you edit the learning resource directly in the form editor. You choose a different form at the same place with "Replace". This button disappears as soon as the course element has used the form to assess a person.


### Layout and content of the form {: #step_3_layout_content}

Oral exams often consist of a combination of different formats, such as presentations, technical questions requiring explanation, brief content-based questions, as well as reflective and transfer questions. A good rubric reflects this diversity and makes it clear what is being assessed in each part and how the assessment is conducted.

In OpenOlat, you best create a freely definable assessment grid with the rubric element. A rubric is a grid of rows and columns: the rows hold the criteria or statements, the columns the levels of a shared rating scale.

![Assessment grid as a rubric element with four criteria in the rows and five levels from very bad to very good, on the right the window Rubric with its tabs](assets/oral_exam_step3b_v1_en.png){ class="shadow lightbox" title="Rubric element in the form editor · 2026.11.27" } 

In the newly created form learning resource, open the editor under `Form > Administration > Form editor` and create a rubric form that is appropriate for your oral exam.

![Menu Administration of a form learning resource expanded, the entry Form editor highlighted](assets/oral_exam_step3c_v2_en.png){ class="shadow lightbox" title="Menu Administration of the form learning resource · 2026.09.28" } 

!!! tip "Tip"

    Check **before** the first oral exam whether the examiners can provide all the necessary information in the form. Once the form has been used, it can only be changed to a limited extent. This way, all examinees are assessed according to the same criteria.

For detailed information on how to create a rubric form, see here:

[The form element rubric >](../../manual_user/learningresources/Form_Element_Rubric.md)<br>
[Forms in Rubric Scoring >](../../manual_user/learningresources/Forms_in_Rubric_Scoring.md)<br>
[Insert layout >](../../manual_user/learningresources/Form_Editor/index.md#insert_layout)<br>
[Insert content elements >](../../manual_user/learningresources/Form_Editor/index.md#insert_content_element)


### Information in the header {: #step_3_header}

!!! info "Contact"

    The general display of the user in the header applies to the whole OpenOlat instance. For a change, contact your organisation.

!!! note "Note"

    Participant data is shown in the header of the form and does not need to be included as a field in the form (otherwise, it would appear twice).


The header of the form uses the general display of the user.
This display is used in many other places in OpenOlat (events, coaching, tests, task, learning path overview, portfolio, project, ...). It is not possible to change it for the form alone.

In the form editor, add information for

- exam start
- exam end
- and the examiners involved

in a content element above the rubric element. This information is then displayed in the header.

![Window Add content with the elements Date / Time and Coach details highlighted, which record the exam time and the examiners in the header](assets/oral_exam_step3_header_v1_en.png){ class="shadow lightbox" title="Window Add content in the form editor · 2026.11.27" } 

[To the top of the page ^](#oral_exam)

---


## Step 4: Embedding the form in the course {: #step_4}

If the form was not created immediately when setting up the course element (Step 2), but separately in the authoring area (Step 3), you must reopen the course editor and embed the form in the course element "Assessment" in the tab "Assessment".

[To the top of the page ^](#oral_exam)

---


## Step 5: Add examinees and examiners {: #step_5}

Once the form and the course content are finalized, add the examinees to the course:

`Course > Administration > Members management > Add member`

Assign the course role "Coach" to the examiners.

If you are not yet familiar with the members management, you can find more information here:<br>
[Members management >](../../manual_user/learningresources/Members_management.md)


!!! tip "Tip"

    External examiners are often involved in oral exams. Keep in mind that, ideally, these examiners should also be set up as users in OpenOlat (see Step 1).<br>
    A tip if you're new to OpenOlat:<br>
    Note the difference between [User management](../../manual_admin/usermanagement/index.md) and [Members management](../../manual_user/learningresources/Members_management.md)

[To the top of the page ^](#oral_exam)

---


## Step 6, Method a): Conducting the oral exam using an online form {: #step_6a}

The prerequisite is that course owners have set the course to "Published".

Determine which examiner keeps the record in OpenOlat.<br>
As the recorder (OpenOlat role "Coach"), proceed as follows:

- Open the course.
- Select the relevant course element "Assessment".
- Select the segment "Participants". The segments are the buttons that appear side by side above the view of the course element, among them "Overview" and "Participants". The active segment is highlighted, and a click on another one switches the view below.
- Click the name of the examinee in the list.

![Segment Participants in the course element Assessment with the list of examinees highlighted](assets/oral_exam_step6a_v1_de.png){ class="shadow lightbox" title="Course element Assessment as seen by the coaches" } 

During the oral exam, you enter your assessment of this person:

- **Rubric assessment**: With the button "Edit", you open the rubric form that you created in [step 3](#step_3).
- **Score and Passed**: Enter the score and select whether the person has passed.
- **Comment for participants**: The comment is intended for people who access the course themselves after the exam.
- **Assessment documents**: Attach files if needed.
- **Comment for other coaches**: Note down, for example, key points from the discussion among the examiners.

![Button Edit in the section Rubric assessment, below it the fields of the performance overview](assets/oral_exam_step6b_v1_de.png){ class="shadow lightbox" title="Assessment of an examinee" } 

In the rubric form, you select a level for each question and add a comment if needed. With "Save and finish", you complete the form.

![Rubric form with three questions, levels from very good to insufficient and a comment field for each](assets/oral_exam_step6c_v1_de.png){ class="shadow lightbox" title="Dialog Rubric assessment" } 

You complete the oral exam in the assessment of the person with the button "Finalize assessment and release" at the bottom.

[To the top of the page ^](#oral_exam)

---


## Step 6, Method b): Conducting the oral exam with a printout (PDF) {: #step_6b}

If the record of the oral exam is to be on paper, OpenOlat creates a PDF. This way, for example, examiners who do not record online receive a printed form.

- Select the desired examinee; all information about the person is then already in the header of the PDF file.
- Under the icon with the 3 dots, you will find the option "Rubric form as PDF".
- Download this PDF file and print it out.

![Menu with the 3 dots of a row in the participant list with the entry Rubric form as PDF highlighted](assets/oral_exam_step6print1_v1_de.png){ class="shadow lightbox" title="Segment Participants in the course element Assessment" }  

[To the top of the page ^](#oral_exam)

---


## Step 7: Evaluation of the oral exam {: #step_7}

If you filled in the rubric form online (Step 6a), all entries are already in OpenOlat, and you can begin the evaluation immediately.<br>
If the rubric form was printed out, the relevant data must first be transferred into OpenOlat from the handwritten notes.

The score generated by the rubric form is automatically taken over as a sum or an average. If "Sum" is selected, the points assigned for each row are added up. If "Average" is selected, the average of all rubric rows is calculated. Alternatively, you can choose to assign points manually or not to use points at all.

Above the list of participants, you will find buttons for the options described below.

![Buttons Adjust grade scale, Start new bulk assessment, Export data and Statistic above the participant list](assets/oral_exam_step7a_v1_de.png){ class="shadow lightbox" title="Actions in the segment Participants" }  

### Adjust the rating scale {: #step_7_scale}

As long as no assessment has been completed yet, the rating scale can still be adjusted.

### Bulk assessment {: #step_7_bulk_action}

If several persons are to be assessed together, for example when the presentation of a group project is assessed, you can do so with the button "Start new bulk assessment".

### Export data (export of the exam results) {: #step_7_export}

You find the button "Export data" above the list of participants. It exports the results of all participants.<br>
If you want to export results of individual participants, select the relevant persons in the first column. An additional button "Export data" then appears above the selection.

![Button Export data above the list and, after selecting persons, a second button above the selection](assets/oral_exam_step7c_v1_de.png){ class="shadow lightbox" title="Export of the exam results" }

You receive a ZIP file with an Excel file: one row per person with the result of each rubric element and the total of the rubric form. With the option "Advanced – with PDF", a PDF of the filled-in rubric form is added for each person as soon as the form is completed. In its header, the PDF shows the course, the course element and the details of the person, below that the status of the rubric form and the form with all entries of the examiners: the selected level of each question of the rubric and the comments the examiners have entered. The page [Assessment of course modules](../../manual_user/learningresources/Assessment_of_course_modules.md#export_data) describes what the ZIP file contains.

More details on the exam, such as score, grade, "Passed", the comments for participants and coaches and the number of attempts, are provided by the additional report "Course results":<br>
`Course > Administration > Archiving & Reporting > Reports > Course results`<br>
The report is an Excel file (`Course_results.xlsx`) in a ZIP file, with one row per person and columns per assessable course element. More on this on the page [Course Administration: Archiving & Reporting](../../manual_user/learningresources/Course_Archiving/index.md#course-results).


### Statistic {: #step_7_statistics}

The button "Statistic" displays a table with the results of the rubric elements, both the points of individual questions and the total score of the participants and the averages.

![Highlighted button Statistic on the right above the participant list](assets/oral_exam_step7d_v1_de.png){ class="shadow lightbox" title="Button Statistic in the segment Participants" } 

Clicking the button "Statistic" opens the table with detailed information.

If you select the checkbox "Show questions", details of the rubric questions are also displayed in the table. Below the participants, you will find the averages in the table.

With the download button you get an Excel file of the results.

![Table with points per question, rubric sum, total and average, plus the checkbox Show questions and the download button](assets/oral_exam_step7e_v1_de.png){ class="shadow lightbox" title="Statistic of the course element Assessment" } 

### Assessment tool {: #step_7_assessment_tool}

Alternatively, the same buttons can also be found in the assessment tool:<br>
`Course > Administration > Assessment tool > "Course element Assessment" > Segment "Participants"`

![The same buttons in the assessment tool, reached via the course element Assessment in the navigation on the left](assets/oral_exam_step7f_v1_de.png){ class="shadow lightbox" title="Assessment tool of the course" }  

[To the top of the page ^](#oral_exam)

---


## Checklist {: #checklist}

- [x] Are all participants of the oral exam registered in OpenOlat?
- [x] Has a separate course been created for the oral exam?
- [x] Has a course element of the type "Assessment" been added to the course?
- [x] Has a rubric form been created and embedded in the course element "Assessment"?
- [x] Is the assessment element configured appropriately (points, passing threshold, comments enabled)?
- [x] Should multiple course elements "Assessment" and multiple rubric forms be embedded in the course?
- [x] Is the structure of the oral exam represented appropriately in the rubric forms?
- [x] Have the visibility rules been agreed upon (immediate display or release after completion)?
- [x] Are all examinees registered as members of the exam course?
- [x] Are all examiners (including external ones) registered as members of the exam course?
- [x] Do all examiners have the role "Coach" and can they open the assessment tool?
- [x] Has the course been published and is it accessible to the examiners?
- [x] Have the exam dates been set and communicated to everyone involved?
- [x] Was a test exam successfully conducted with a dummy participant?

[To the top of the page ^](#oral_exam)

---


## Frequently asked questions {: #faq}

**Can I correct the points later?**<br>
Yes. As a coach or owner, open the participant again in the assessment tool and overwrite the values. All changes are recorded in an audit log.

**How do I export the results?**<br>
Above the list of participants in the course element "Assessment" and in the assessment tool, you find the button "Export data". You receive an Excel file with the results of the rubric form and, if required, a PDF of the filled-in rubric form for each participant. The report "Course results" provides score, grade and "Passed" for archiving (see [Export data](#step_7_export)).

**What should I do if a participant doesn't show up?**<br>
Enter "0 points" and "Not passed" in the course element "Assessment" and note in the field "Comment for other coaches" that the person did not attend.

**Can participants download their assessment?**<br>
Participants see their results in the course under `My course > Evidence of achievement`, provided that the [evidence of achievement](../../manual_user/learningresources/Course_Settings_Assessment/index.md#section_evidence_of_achievements) is switched on in the course settings. They receive a file to download if the course issues a [PDF certificate](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.md#certificate) or if the examiners provide individual assessment documents.

**Is an online exam via video possible?**<br>
Yes. Combine the course with a video conferencing system (e.g. the integrated BigBlueButton element) to conduct the exam remotely. The assessment remains in the assessment element.


[To the top of the page ^](#oral_exam)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)<br>
[The form element rubric >](../../manual_user/learningresources/Form_Element_Rubric.md)<br>
[User management >](../../manual_admin/usermanagement/index.md)<br>
[Course Element "Assessment" >](../../manual_user/learningresources/Course_Element_Assessment.md)<br>
[e-Assessment Administration: Levels/Grading >](../../manual_admin/administration/Assessment_translate_points_in_grades_admin.md)<br>
[Forms in Rubric Scoring >](../../manual_user/learningresources/Forms_in_Rubric_Scoring.md)<br>
[The form editor >](../../manual_user/learningresources/Form_Editor/index.md)<br>
[Members management >](../../manual_user/learningresources/Members_management.md)<br>
[Assessment of course modules >](../../manual_user/learningresources/Assessment_of_course_modules.md)<br>
[Course Administration: Archiving & Reporting >](../../manual_user/learningresources/Course_Archiving/index.md)<br>
[Course Settings - Tab Assessment >](../../manual_user/learningresources/Course_Settings_Assessment/index.md)<br>
[Course Settings - Tab Assessment: Certificates and recertification >](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.md)

**Further reading**<br>
[Forms - Overview >](../../manual_user/learningresources/Form/index.md)<br>
[How do I create a form learning resource? >](../create_a_form/create_a_form.md)<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)

[To the top of the page ^](#oral_exam)
