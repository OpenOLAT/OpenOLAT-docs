# Course Element "Check list" {: #course_element_checklist}


## Profile

Name | Check list
---------|----------
Icon | :o_icon_o_cl_icon:
Available since | Release 9.4
Functional group | [Assessment](Course_Elements/Assessment/index.md)
Purpose | Check list with functions such as blocking the editing option after the deadline, grayed out checkboxes that only coaches can check off, etc.
Assessable | yes
Specialty / Note |



Achieved goals, missing tasks, correct or incorrect solutions - checklists make this visible and thus also assessable for coaches.

Participants use the checklist as a work aid, for example as a to-do list for smaller tasks or as a check list. Tasks outside of OpenOlat can also be recorded this way, for example a lab exercise whose completion coaches check off.

When participants open the checklist, they see all checkboxes one below the other: on the left the checkbox with its label, for example "Done", on the right the title, the description and, if available, a file to download.

![Participants tick each checkbox on the left as soon as the item is done; title and description are on the right](assets/course_element_checklist_view_v1_en.png){ class="shadow lightbox" title="Course element Check list as seen by participants · 2026.12.24" }

If the checklist is assessed, the assessment appears above the list, for example the score or the passed status. The deadline also appears there, if one is set. A checkbox is grayed out if only coaches can check it (setting ["Access"](#checkbox_release) of the checkbox) or if the deadline has passed.

If you need the same checklist several times, for example for different dates, create them in one go with the [wizard "Multiple checklists"](Course_Element_Multiple_Checklists.md).

## Create and configure a checklist [:octicons-tag-16:{ title="from Release 9.4 (OO-936)" }](https://track.frentix.com/issue/OO-936){:target="_blank"}

By means of the course element "Check list" you add a checklist to your course. For each course element, create a checklist with as many checkboxes as needed. Create individual checkboxes in the course editor in the tab "Checkboxes" via the button "Add checkbox". You can also assign points to the checkboxes and add files for download. Whether a deadline applies and how you assess, you define in the [tab "Configuration"](#tab_configuration).

In learning path courses, the [completion criterion](Learning_path_course_Course_editor.md#completion_criterion) defines when the checklist counts as done. For a new checklist, "Passed" is selected. This criterion requires that the checklist displays "Passed / Not passed".

If ["Display passed / not passed"](#display_passed) is switched off, select a different completion criterion in the tab "Learning path", for example "All checkboxes marked as completed". OpenOlat publishes the checklist only with a suitable criterion.

## Tab Configuration [:octicons-tag-16:{ title="from Release 17.0 (OO-6458)" }](https://track.frentix.com/issue/OO-6458){:target="_blank"} {: #tab_configuration}

In this tab, you determine whether a deadline should be effective for the checklist and if and how participants are assessed. Depending on the selected settings, you have different assessment options at your disposal. Later, you assess either in the course with the course editor closed or in the [Assessment tool](../learningresources/Assessment_of_course_modules.md) of the course.

The tab is divided into the areas "Checklist configuration", "Grading configuration" and "Assessment form". If assessments already exist for the checklist, OpenOlat displays the settings under "Grading configuration" as read-only. The deadline under "Checklist configuration" and the area "Assessment form" remain editable. With "Enable edit mode" you make the settings editable again, see [Read-only assessment configuration](Course_Elements/index.md#assessment_config_read_only). [:octicons-tag-16:{ title="from Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

### Checklist configuration {: #checklist_configuration}

#### Lock checklist for users on deadline {: #lock_checklist}

If this toggle is switched on, participants can no longer edit the checklist once the deadline has been reached.

#### Deadline {: #deadline}

The field appears if "Lock checklist for users on deadline" is switched on. Set the date by which participants must have completed the checklist.

### Grading configuration {: #grading_configuration}

#### Score granted {: #score_granted}

If you assign points to the individual checkboxes in the "Checkboxes" tab, participants receive these points for each marked checkbox, awarded manually or automatically. If the toggle is switched off, OpenOlat does not award any points.

#### Minimum score {: #min_score}

Enter the minimum score participants can achieve. The field appears if "Score granted" is switched on.

#### Maximum score {: #max_score}

Enter the maximum score participants can achieve. The field appears if "Score granted" is switched on.

#### Levels/Grading {: #grading}

If "Score granted" is switched on, you can additionally select a rating scale. OpenOlat then converts the points into a grade. More about this on the page [Levels/Grading](Assessment_translate_points_in_grades.md).

#### Display passed / not passed {: #display_passed}

If you switch on the toggle, participants see "Passed" or "Failed". If it is switched off, OpenOlat does not display a passed status. If "Levels/Grading" is switched on, the toggle does not appear: the rating scale then determines the passed status.

#### Type of display {: #output_type}

The field appears if "Display passed / not passed" is switched on. With "Automatic (using cut value)" or "Automatic (using number of checks)", OpenOlat allocates the passed status automatically, based on a cut value or on a certain number of marked checkboxes. With "Manually by coach", coaches allocate the status themselves.

#### Passed cut value {: #cut_value}

Enter the minimum number of points participants need to get "Passed". Below this cut value they get "Failed". The field appears if the option "Automatic (using cut value)" is selected under "Type of display".

#### Number of checks needed to pass {: #checks_to_pass}

Enter the minimum number of checkboxes participants must have marked to get "Passed". The field appears if the option "Automatic (using number of checks)" is selected under "Type of display".

#### Include in course assessment {: #include_in_course_assessment}

In learning path courses, the option appears as soon as "Score granted" or "Display passed / not passed" is switched on. If it is switched off, the checklist is not taken into account in the course assessment.

#### Scaling factor for course assessment {: #score_scaling}

The field appears if the course assessment adds up the points with weighting and "Score granted" as well as "Include in course assessment" are switched on. OpenOlat multiplies the points of the checklist by this factor for the course assessment. More about this under [Course assessment with points: Sum with weighting](Course_Settings_Assessment/index.md#evaluation_with_points_weighting).

### Assessment form {: #assessment_form}

#### Individual comment {: #individual_comment}

When checking this box, you have the possibility to give each participant an individual comment during the assessment.

#### Individual assessment documents {: #individual_assessment_documents}

When checking this box, you can provide documents to each participant during the assessment, for example as feedback.

## Tab Checkboxes [:octicons-tag-16:{ title="from Release 15.1 (OO-4758)" }](https://track.frentix.com/issue/OO-4758){:target="_blank"} {: #tab_checkboxes}

In this tab you create and edit the checkboxes that participants or coaches tick afterwards. The table shows all checkboxes at a glance. With the arrows in the columns "Up" and "Down" you change the order, with "Edit" you open an existing checkbox.

![The table shows all checkboxes with their access; here you edit each checkbox and change the order with Up and Down](assets/course_element_checklist_config_v1_en.png){ class="shadow lightbox" title="Course editor, check list, tab Checkboxes · 2026.12.24" }

With "Add checkbox" you create a new checkbox. The same form opens as when editing, with the following fields.

### Title {: #checkbox_title}

Enter a meaningful short title for the checkbox.

### Access {: #checkbox_release}

With this setting you define who can mark the checkbox. "Participant and coach" allows both participants and coaches to mark the checkbox. If you select "Coach only", participants see the checkbox but cannot mark it.

### Label {: #checkbox_label}

You can select from 11 different types of checkboxes: Achieved, Done, Processed, Fulfilled, Passed, Presented, Verified, Attendant, Read, Viewed and Confirmed. Choose the one most appropriate for your purpose.

### Score {: #checkbox_points}

Specify whether the marked checkbox earns points and how many. The field appears if the toggle ["Score granted"](#score_granted) is switched on in the tab "Configuration".

### Description {: #checkbox_description}

The description appears in the checklist to the right of the checkbox along with the title, the score (if configured) and the uploaded file, if applicable.

### File {: #checkbox_file}

If necessary, add a file for the participants to download here.

## Tab Badges [:octicons-tag-16:{ title="from Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003){:target="_blank"}

If course owners have activated the awarding of badges under `Course > Administration > Settings > Tab "Assessment" > Section "Badges"`, the course editor shows the tab "Badges" for this course element. There you create a badge specifically for this course element.

[To the top of the page ^](#course_element_checklist)


## Use and evaluate checklists [:octicons-tag-16:{ title="from Release 16.1 (OO-5946)" }](https://track.frentix.com/issue/OO-5946){:target="_blank"}

If you open the course element in the course as a course owner or coach, several buttons appear side by side above its view: the segments "Overview", "Participants" and "Preview". The active segment is highlighted, and a click on another one switches the view below. Depending on the configuration, course owners also see the segment "Reminders". If the awarding of badges (digital awards) is activated in the course, the segment "Badges" is added, for coaches only if they are allowed to award badges.

Participants see their checklist directly. If points are assigned to the individual checkboxes, they are visible to the learners in their checklist. This way, the learners see directly how an overall score is made up.

The segment "Participants" offers you as course owner or coach an overview of all checklists of the participants coached by you. If you coach several groups, you can filter the overview table by group. In the same segment, you assess the checklists of the individual learners, either per person or via the button "Edit per checkbox".

In addition, the button "PDF overview" prints the current state of the checklist across all participants as a PDF. In the PDF you find the column "Signature", with which participants confirm the correctness of the document.

The button "PDF marked checkboxes" creates a PDF containing a table per checkbox with the participants who have already marked this checkbox.

!!! warning "Attention"

    If possible, change the checkboxes in the course editor only after the deadline has expired. Changing the points can affect the results of participants who have already marked checkboxes.

Altogether you have four ways to edit the checklists of participants.

  1. **Edit in the row**: The link opens a dialog for the individual person with the two segments "Checklist" and "Assessment". In the segment "Checklist" you mark single checkboxes, in the segment "Assessment" you fill in the [assessment form](#assessment_form) or change the assessment.
  2. **Edit per checkbox**: The button opens a list of all participants, sorted by checkbox. Select the desired checkbox in the dropdown list. This reduces the error rate, especially for large checklists with many checkboxes.

      Filter by group beforehand in the table of the segment "Participants". You can sort the table by first or last name to match the participants list with the checklist more easily.

  3. **Edit above the table**: The button opens the overview table in edit mode, in which you edit all checkboxes of all participants.
  4. **Assessment tool**: And finally, you select or deselect checkboxes of individual participants in the [Assessment tool](../learningresources/Assessment_of_course_modules.md) as well.

## Creating multiple checklists at once {: #multi}

If you need the same checklist several times, the wizard "Multiple checklists" creates up to 12 checklists from a common template. You find it among the course elements:<br>
`Course > Administration > Course editor > Insert course elements > Assessment > Multiple checklists`

How to use it and what it creates is described under [Wizard "Multiple checklists"](Course_Element_Multiple_Checklists.md).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment >](Course_Elements/Assessment/index.md)<br>
[Wizard "Multiple checklists" >](Course_Element_Multiple_Checklists.md)<br>
[Learning path course - Course editor >](Learning_path_course_Course_editor.md)<br>
[Assessment of course modules >](../learningresources/Assessment_of_course_modules.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Levels/Grading >](../learningresources/Assessment_translate_points_in_grades.md)<br>
[Course Settings - Tab Assessment >](Course_Settings_Assessment/index.md)

**Further reading**<br>
[Create and edit badges >](../learningresources/OpenBadges/Create_and_Edit_Badges.md)<br>
[Course Element "Structure" >](Course_Element_Structure.md)

[To the top of the page ^](#course_element_checklist)

