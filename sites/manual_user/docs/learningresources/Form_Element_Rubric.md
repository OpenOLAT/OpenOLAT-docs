# The form element rubric

With a rubric, people answer or rate several questions on the same rating scale. The rubric is an element of the learning resource "Form" and is available wherever OpenOlat uses forms:

* [Course element "Survey"](../learningresources/Course_Element_Survey.md)
* [Course element "Form"](../learningresources/Course_Element_Form.md)
* [Course element "Assessment"](Forms_in_Rubric_Scoring.md)
* [Course element "Task" with peer review](Course_Element_Task/Task_Peer_Review.md#peer_review_rubric)
* [Portfolio 2.0 template](Forms_in_the_ePortfolio_template.md)

## Examples of use for rubrics

In OpenOlat, you use rubrics, for example,

* to query the degree of agreement on a question

  ![Rubric with radio buttons rates statements on a five-point scale from Agree to Strongly disagree](assets/rubric_Beispiel1_EN.png){ class="shadow lightbox" title="Rubric when filling in, example degree of agreement" }

<br>

* to query characteristics between two extreme scales

  ![Rubric with sliders between two scale ends, e.g. "In person" versus "Online" and "Alone" versus "With others"](assets/Rubrik_Beispiel2_EN.png){ class="shadow lightbox" title="Rubric when filling in, example two scale ends" }

<br>

* to create a grading grid for the work of participants

  ![Rubric grades a project on Content, Innovation and Technology, each on a scale of 1 to 5 points](assets/Rubrik_Beispiel3_EN.png){ class="shadow lightbox" title="Rubric when filling in, example grading grid" }

<br>

* to let participants assess their own strengths and weaknesses

  ![Self-assessment with sliders between Strength and Weakness for criteria such as Creativity, Problem solving and Spontaneity](assets/Rubrik_Beispiel4_EN.png){ class="shadow lightbox" title="Rubric when filling in, example self-assessment" }

<br>

* to award points per criterion

  ![Rubric awards 0 to 4 points per criterion, column labels combine a number and a rating word, e.g. "3 good"](assets/Rubrik_Beispiel5_EN.png){ class="shadow lightbox" title="Rubric when filling in, example points per criterion" }

<br>

* to assess other participants in a peer review or to have work assessed by coaches

  ![Rubric in a peer review form rates thesis and argumentation on a scale from -- to ++, with a comment field per question](assets/form_element_rubric_peer_review_v1_en.png){ class="shadow lightbox" title="Rubric when filling in, example peer review · 2026.11.10" }

<br>

You add a rubric to the form in the [form editor](Form_Editor/index.md) via "Add content" and then configure it.


## Rubric configuration in the form editor {: #rubric_configuration}

A rubric consists of rows and columns: the rows hold the criteria, statements or questions, the columns the levels of the rating scale.

![The selected rubric in the form editor shows the column label with the value per column, and per row One line, Multi-line and Formatted, the weight, the move arrows and the bin](assets/form_element_rubric_add_v1_en.png){ class="shadow lightbox" title="Rubric in the form editor · 2026.11.27" }

Under "Column label", enter the level of the rating scale for each column, for example very good, good, medium, bad, very bad. Each column has a value, which you set in the "Extended" tab of the rubric inspector under "[Scale type](#rubric_scale_type)". The inspector is the movable window with the settings of the selected rubric.

Enter the criteria, statements or questions in the rows. You add further rows with "Add question". Above each text field, you choose with "One line", "Multi-line" or "Formatted" whether the text is single-line, multi-line or formatted. With the up and down double arrows, you move a row, with the bin you delete it. The last remaining row cannot be deleted. In the "Weight" field, you give a row more importance: a criterion with double or triple weight counts correspondingly more when points are awarded. With the weight 0, a question does not count towards the score, and the maximum achievable score decreases accordingly. In the statistics of the course element "Assessment", a question with the weight 0 remains visible.

In a course, a rubric can automatically result in a score. The course element "[Assessment](../learningresources/Course_Element_Assessment.md)" and the peer reviews in the course element "[Task](../learningresources/Course_Element_Task/index.md)" use this.

If people are to choose between two opposites, click the horizontal double arrow "Show end" to the right of the column label. Each row then has its own label on the left and on the right, for example "In person" and "Online", and the scale lies in between. With "Hide end" you remove the right label again.

![Horizontal double arrow button highlighted at the top right of the column label, used to give each row a label at both ends](assets/Rubric_scale_EN.png){ class="shadow lightbox" title="Configuration of a rubric with labels at both ends" }

!!! info "Important"

    You can change the weight of a row as long as the form has not yet been used for an assessment, even if it is already included in a course element. As soon as a course element "Assessment" or "Task" has used the form to assess a person, the weight is locked. The form editor then shows the message "The resource is already used. Editing is limited."

## Rubric inspector settings {: #rubric_inspector}

In the rubric inspector, you set in the tabs "General", "Extended", "Style" and "Layout" how the rubric looks and how OpenOlat evaluates it.

![Type, steps, criteria description, comment per question, obligation and no-answer settings](assets/Rubrik_Inspector_20_en.png){ class="shadow lightbox" title="Tab General of the rubric inspector" }

You drag the rubric inspector by its header to another place in the form. This way, it does not cover any elements you are working on.

### General {: #rubric_general}

In the "General" tab, you set how the person rates each row and which information they have to provide. You choose the form of rating under "Type".

#### Type {: #rubric_type}

* **Discrete with radio**: In each row, the person selects exactly one radio button. The column label is displayed. Only with this type can you describe the criteria for individual rating fields in more detail.
* **Discrete with stars**: In each row, the person awards stars. The column label only appears if "No answer" is also switched on.
* **Discrete with slider**: The person moves a slider to a level of the scale. The column label is displayed. This type is particularly suitable for rows with a label at both ends.
* **Continuous**: Like "Discrete with slider", but without levels. There is no column label.

#### Steps {: #rubric_steps}

The "Steps" field sets the number of columns, for the type "Discrete with stars" the maximum number of stars. A continuous rubric has no steps.

#### Criteria description {: #rubric_criteria_description}

The switch "Criteria description" is only available for the type "Discrete with radio". If it is switched on, the pencil symbol opens an input field in which you enter a more detailed description for each criterion. This way, the person filling in the form sees what a level means.<br>
![The pencil icon of the row opens an input field in which you describe, per value of the scale, what the level means](assets/form_element_rubric_criteria_description_v1_en.png){ class="shadow lightbox" title="Rubric with criteria description · 2026.11.09" }

#### Comment per question {: #rubric_comment_per_question}

With the switch "Comment per question", each row gets a free text field in which the person comments on their rating.

#### Obligation {: #rubric_obligation}

Under "Obligation", you set whether the rubric is "Mandatory" or "Optional".

#### No answer {: #rubric_no_answer}

The switch "No answer" adds the column "No answer". This way, a row counts as answered even without a rating, for example if a criterion does not apply to a person.

### Extended {: #rubric_extended}

In the "Extended" tab, you set under which name the rubric appears and which values the reports and the analysis of the form calculate with.

#### Name {: #rubric_name}

Under "Name", you give the rubric a name. The report numbers rubrics without a name consecutively.

!!! tip "Tip"

    If you are planning to create a form with [Branches and question rules](../learningresources/Form_Question_Rules.md), you should always assign a meaningful name for single selection and multiple selection elements. This will make it easier for you to assign them later.

#### Show name {: #rubric_name_display}

Under "Show name", you choose whether the name appears "In execution" and "In reports".

#### Scale type {: #rubric_scale_type}

Under "Scale type", you choose the values of the columns: an ascending, descending or balanced Likert scale, for example "Ascending Likert scale (1 to x)". The reports and the analysis of the form use these values.

#### Positive rating {: #rubric_positive_rating}

Under "Positive rating", you set with "Left" or "Right" at which end of the scale the positive rating lies. The trend diagram aligns its display accordingly.

#### Insufficient, Neutral, Good {: #rubric_rating_ranges}

In the fields "Insufficient", "Neutral" and "Good", you set with a lower and an upper limit which values count as insufficient, neutral or good. The reports and the analysis of the form use these ranges.

### Style {: #rubric_style}

In the "Style" tab, you place the rubric in an [alert box](Form_Elements/index.md#form_element_alert_box), for example to highlight a particularly important rubric.

### Layout {: #rubric_layout}

In the "Layout" tab, you set the distance between the rubric and the other elements of the form.


## Compare ratings in the radar diagram {: #rubric_radar}

If several people have filled in the same rubric, the radar diagram shows at a glance where their ratings agree and where they differ. For example, you see on which criterion one person judges much more strictly than the others. In the peer review, the ratings are called "ratings", in the portfolio "evaluations".

Each criterion of the rubric, that is each row, forms an axis of the diagram and is labelled with the text of the row. The further out a point lies on the axis, the further to the right on the scale the person has chosen. If a row has [a text at both ends](#rubric_configuration), for example "In person" on the left and "Online" on the right, the axis is called "Online": a point far out means a rating close to "Online". Each rating appears as a coloured area; the legend names the person. The scale goes up to the number in the "Steps" field, for the type "Continuous" up to 100.

The diagram needs at least three rows. If the rubric has only one or two, OpenOlat shows the ratings instead as coloured dots on the scale of each row.

![Radar diagram with four criteria as axes and one coloured area per reviewer. Where the points on an axis lie apart, the two judge differently](assets/form_element_rubric_radar_v1_en.png){ class="shadow lightbox" title="Peer review, window Rating - All reviewers · 2026.12.09" }

The radar diagram is available in two places:

* **Peer review in the course element "Task"**: Participants click "View all assessments" in the step "Peer review - Received ratings". Coaches open a person in the segment "Participants" and, in the step "Peer review", in the segment "Ratings received", select "Show ratings" in the three-dot menu. The window "Rating - All reviewers" first shows each rubric as a table. Above the table on the right, you switch with the button "Radar diagram" :o_icon_o_icon_radar_chart: to the diagram and with "Table view" :o_icon_o_icon_table: back. Both buttons show only an icon; you see their name when you point at them with the mouse. More on this under [View results of a peer review](Course_Element_Task/Task_Peer_Review.md#process_task_view_reviews).
* **Form in a Portfolio 2.0 template**, if the author has selected the evaluation "Self and external evaluation" in the assignment: Buttons appear side by side above the form: one segment for the self evaluation, one for each external evaluation and the segment "Evaluation". The segment "Evaluation" shows each rubric of the form as a radar diagram. More on this under [Form in the Portfolio 2.0 template](Forms_in_the_ePortfolio_template.md). When you see the segments depends on your role:
    * **Owner of the portfolio**: as soon as you have published the entry with the form and released people for the external evaluation.
    * **Coaches and other people who give an external evaluation**: as soon as you have completed your own evaluation. The prerequisite is that the author has switched on the option "Invitee can see self evaluation" in the assignment. The diagram shows your evaluation next to the self evaluation; coaches also see the other external evaluations.



## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "Survey"](../learningresources/Course_Element_Survey.md)<br>
[Course Element "Form"](../learningresources/Course_Element_Form.md)<br>
[Forms in Rubric Scoring](Forms_in_Rubric_Scoring.md)<br>
[Task with peer review](Course_Element_Task/Task_Peer_Review.md)<br>
[Form in the Portfolio 2.0 template](Forms_in_the_ePortfolio_template.md)<br>
[The form editor](Form_Editor/index.md)<br>
[Course Element "Assessment"](../learningresources/Course_Element_Assessment.md)<br>
[Course Element "Task"](Course_Element_Task/index.md)<br>
[Question rules in forms](../learningresources/Form_Question_Rules.md)<br>
[Form elements](Form_Elements/index.md)

**Further reading**<br>
[Forms - Overview](Form/index.md)<br>
[How do I create a form learning resource?](../../manual_how-to/create_a_form/create_a_form.md)

[To the top of the page ^](#the-form-element-rubric)