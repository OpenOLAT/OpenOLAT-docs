# Quality Management: Surveys {: #Quality_Management_Surveys}


## How are surveys created?

A survey in quality management is based on a form learning resource. You do not integrate the form into a course element (course element "Form", "Survey" or "Assessment"), but directly in the Quality management module. At the configured time, OpenOlat sends a link from there to the target group, which you also define in the module. Via this link, the recipients find the questions.


!!! note "Note"

    Please differentiate:

    * **Learning resource "Form"** (corresponds to a sheet of paper with questions)
    * **[Course element "Form"](../learningresources/Course_Element_Form.md)**<br>
    A form learning resource is integrated into this course element.
    * **[Course element "Survey"](../learningresources/Course_Element_Survey.md)**<br>
    A form learning resource is also integrated into this course element. In contrast to the course element "Form", however, the participants' entries in the form learning resource can be made anonymously. A report with statistics is also generated.



## Where are the forms created?

You create the form learning resources for quality management [in the authoring area](../area_modules/Authoring/index.md), just like all other learning resources.

When creating a data collection or a data collection generator, it is also possible to switch to the authoring area and create a form learning resource there.



## Who creates the forms for quality management?

All authors create form learning resources for quality management, not only persons with the role Quality manager. Every form an author creates can be used in quality management as soon as it is shared for this.

Quality managers often formulate their quality control questions themselves and create the form learning resource for this themselves. They do not need the role Author for this: in the dialog for selecting the form ("Select form" for a data collection, "Select" for a generator), the buttons "Create" and "Import file" are available to them.

Quality managers can also integrate existing form learning resources of other authors into their data collections. Such a form only appears in the selection dialog if it has the status "Published" and its owners have set the option "embed". If quality managers also have the role Author, they see such forms from the status "Review" onwards.

Conversely, other authors only find the forms of the quality managers once their owners grant them at least one right. Owners of a learning resource set these shares here:<br>
`Learning resource > Administration > Settings > Tab "Share" > Options under "Authors can ..."`<br>
What the options "embed", "copy" and "export content" allow is described in the section [Administrative access](../learningresources/Access_configuration.md#administrative-release).


## What should a quality management form incorporate?

You create learning resources of the type "Form" in the authoring area and build them in the [form editor](../learningresources/Form_Editor/index.md). Every element the form editor offers can be inserted into the form.

A rubric element with a Likert scale is often used. Fields for free text entries can be used to enable personal comments. If no fields for entering the name are created, the survey remains anonymous.

![Rubric element with a five-step scale from not at all to very good and a question on lesson preparation, on the right the inspector Rubric with the tabs General and Advanced](assets/quality_management_rubric_v1_de.png){ class="shadow lightbox" title="Form editor of a form learning resource" }

If a form is used for surveys as part of quality management, a uniform form is required for all participants and courses. The questions included should be formulated in general terms accordingly and adapted to the respective purpose, e.g.

* Start survey
* Lecturer evaluation
* Interim survey
* Final survey
* Ad hoc surveys

This means that relatively few standard questionnaires are used, and one questionnaire corresponds to one analysis.


## Modification of forms for quality management

Once form learning resources have been used, they can only be edited minimally. Changes would distort the result because the newly surveyed persons would answer different questions than those surveyed before the change.

If you want to work with new form learning resources, you can copy the previous learning resource in the authoring area and modify the copy. The form learning resource should then be replaced for the further data collections at a convenient date.


## Further information {: #further_information}

[Course Element "Form" >](../learningresources/Course_Element_Form.md)<br>
[Course Element "Survey" >](../learningresources/Course_Element_Survey.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[The form editor >](../learningresources/Form_Editor/index.md)<br>
[Quality Management: Overview >](../area_modules/Quality_Management/index.md)<br>
[Quality Management: Data collections >](../area_modules/Quality_Management_Data_Collections.md)<br>
[Quality Management: Data Collection Generators >](../area_modules/Quality_Management_Data_Collection_Generators.md)

[To the top of the page ^](#Quality_Management_Surveys)
