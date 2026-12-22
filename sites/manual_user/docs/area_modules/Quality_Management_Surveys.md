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

You create the form learning resources for quality management with the role Author [in the authoring area](../area_modules/Authoring/index.md), just like all other learning resources: `Authoring > Create > Form`. You then select the form in quality management:

* **[Data collection](../area_modules/Quality_Management_Data_Collections.md):** in the dialog "Select form"<br>
`Quality management > Data collections > Button "Create data collection"`
* **[Data collection generator](../area_modules/Quality_Management_Data_Collection_Generators.md):** in the dialog "Select"<br>
`Quality management > Data collection generators > "Your generator" > Tab "Configuration" > Button "Select"`<br>
In this dialog, with the role Author you can also create a new form directly, with "Create" or "Import file".



## Who creates the forms for quality management?

Authors create the form learning resources for quality management. Every form an author creates can be used in quality management as soon as it is [shared](#forms_of_other_owners) for this.

With the role Quality manager, you select existing forms in quality management. If you want to formulate the questions yourself and create the form for them, you additionally need the role Author.


### Using forms of other persons {: #forms_of_other_owners}

In the dialog "Select form" of a data collection, you find the form of another person under "Shared with me" and "All" if all three conditions are met: [:octicons-tag-16:{ title="from Release 21.2.1 (OO-10204)" }](https://track.frentix.com/issue/OO-10204)

* The owners have set the option "embed".
* The form belongs to an organisation in which you are a quality manager. If you are only an administrator, the organisation in which you have this role applies.
* The form has the [status](../learningresources/Access_configuration.md#access-configuration) "Review", "Access for coach" or "Published".

In the dialog "Select" of a data collection generator, quality managers see such a form if the option "embed" is set and it has the status "Published". If they also have the role Author, they see it from the status "Review" onwards.

The owners of the form set the option "embed" here:<br>
`Learning resource > Administration > Settings > Tab "Share" > Options under "Authors can ..."`<br>
You share your own forms in the same way. Other authors find a form as soon as at least one of the options is set. What the options "embed", "copy" and "export content" allow is described in the section [Administrative access](../learningresources/Access_configuration.md#administrative-release).


## What should a quality management form incorporate?

You create learning resources of the type "Form" in the authoring area and build them in the [form editor](../learningresources/Form_Editor/index.md). Every element the form editor offers can be inserted into the form.

A rubric element with a Likert scale is often used. Fields for free text entries can be used to enable personal comments. If no fields for entering the name are created, the survey remains anonymous.

![A rubric element combines a question with a five-step scale, here on the preparation of the class, on the right the inspector with type and number of steps](assets/quality_management_rubric_v2_en.png){ class="shadow lightbox" title="Form editor of a form learning resource · 2026.12.22" }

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

**Mentioned on this page**<br>
[Course Element "Form" >](../learningresources/Course_Element_Form.md)<br>
[Course Element "Survey" >](../learningresources/Course_Element_Survey.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Quality Management: Data collections >](../area_modules/Quality_Management_Data_Collections.md)<br>
[Quality Management: Data Collection Generators >](../area_modules/Quality_Management_Data_Collection_Generators.md)<br>
[Access configuration >](../learningresources/Access_configuration.md)<br>
[The form editor >](../learningresources/Form_Editor/index.md)

**Further reading**<br>
[Quality Management: Overview >](../area_modules/Quality_Management/index.md)

[To the top of the page ^](#Quality_Management_Surveys)
