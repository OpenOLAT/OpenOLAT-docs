# Three steps to your form {: #form_three_steps}

Here you will learn how to create a form, set it up and include it in a course. You create forms in the authoring area, for this you need the role Author.

## Step 1: Create learning resource form

1. In the [Authoring Area](../area_modules/Authoring/index.md), open the menu "Create" and select "Form": `Authoring > Create > Form`
2. Enter a title for the form and click "Create".
3. OpenOlat opens the [settings](../learningresources/Course_Settings/index.md) of the new form learning resource. You make further settings here right away or later, for example a license in the tab "Metadata".

!!! info "Important"

    For a [form in courses](../learningresources/Forms_in_Courses.md) that belong to you, the settings with which OpenOlat creates it are sufficient. You set up the tab "Share" if other authors are to integrate the form in their courses or if you use it as a standalone learning resource with its own member management.

!!! tip "Tip"

    A form learning resource can be used in very different ways. Consider its later use already in the title, for example with a suitable abbreviation at the beginning. This way you find the form faster later and assign it more easily.

## Step 2: Design and complete the form

1. In the menu "Administration" of the form learning resource, select the entry "Form editor": `Form > Administration > Form editor`. You will get to the [form editor](../learningresources/Form_Editor/index.md).
2. The new form already contains a layout with one column. If you need further areas, select "Add a new layout" and one of the displayed layout templates. Each area of a layout has its own button "Add content", with which you insert content in the next step. [:octicons-tag-16:{ title="from Release 20.2 (OO-9019)" }](https://track.frentix.com/issue/OO-9019)
3. Choose "Add content" and select the desired element. It is best to start with a "Title" and add a short introductory text with the "Text" element to inform the users accordingly.

    For the next element, click "Add content" again. Or click the 3 dots of an inserted element and select "Add before" or "Add after". You will see the selection of all elements again.

4. Then select the desired question types, for example "Rubric", "Single choice", "Multiple choice", "Upload file" or "Text block", and organisational elements if required. What the individual elements do is described under [Form elements](../learningresources/Form_Elements/index.md). You define the settings of an element in the [inspector](../learningresources/Form_Editor/index.md#edit_content_element).

5. Repeat the process until the form is complete. You copy recurring elements with "Duplicate" in the menu under the 3 dots of the element. To change the order, drag an element by its double cross to another position.

6. When you are done, close the editor by clicking the title of the form in the breadcrumb navigation. The form is now saved, and you see it the way users fill it out.

For more details on the form editor, see the page [The form editor](../learningresources/Form_Editor/index.md).

## Step 3: Embed form directly in course

1. Go to the [Authoring Area](../area_modules/Authoring/index.md). You find your courses in the tabs "My courses" and "My entries", courses marked as favorites in the tab "Favorites". Open the course in which you want to integrate the form.

2. Open the [course editor](../../manual_how-to/my_first_course/my_first_course.md): `Course > Administration > Course editor`

    Under "Insert course elements", select the [course element](../learningresources/Course_Elements/index.md) "Form", "Survey" or ["Assessment"](../learningresources/Course_Element_Assessment.md). Which course element suits which purpose is described on the page [Forms in courses](../learningresources/Forms_in_Courses.md) with links to the course elements.

3. In the course element, go to the tab "Form" or "Survey" and click "Select". For more information on the dialog, see [Selecting a learning resource](../learningresources/General_Configuration_of_Course_Elements.md#select_learning_resource).

    For the course element "Assessment", switch on "Rubric assessment" in the tab "Assessment" and click "Choose form".

4. The dialog "Select form" first shows your own forms. Click the row of the prepared form and then "Select". A newly created form has the status "Preparation". The dialog then recommends the status "Published" in a tip; with "Select" you take over the form anyway.

5. In the tab of the course element, "Preview" shows the integrated form. With "Edit learning resource" you open the form learning resource to edit it, see [The form editor](../learningresources/Form_Editor/index.md).

6. Set up the other tabs of the course element if required.

7. Finally, publish the course. Only then do the participants see the form and fill it out. For this, the course also needs the status "Published" and a suitable [access configuration](../learningresources/Access_configuration.md).

    To do so, click the title of the course in the breadcrumb navigation. The dialog "Unpublished changes" asks whether you want to publish the changes. "Publish automatically" publishes all changes. Select "Publish manually" to publish only some of the changes or to adjust the share or the course status. Or click "Publish" in the toolbar of the course editor.

!!! info "Important"

    You can also create a form learning resource directly in the course, in the course element "Form", "Survey" or "Assessment". This way, too, creates a new form learning resource, which you then find in the authoring area.

!!! tip "Tip"

    In a learning path course, check whether the settings of previous course elements or of the top course element restrict access to the form, for example through sequential learning steps or completion criteria in the [Learning path tab](../learningresources/Learning_path_course_Course_editor.md).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Course Settings >](../learningresources/Course_Settings/index.md)<br>
[Forms in courses >](../learningresources/Forms_in_Courses.md)<br>
[The form editor >](../learningresources/Form_Editor/index.md)<br>
[Form elements >](../learningresources/Form_Elements/index.md)<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)<br>
[Course elements at a glance >](../learningresources/Course_Elements/index.md)<br>
[Course Element "Assessment" >](../learningresources/Course_Element_Assessment.md)<br>
[Course elements in the Course editor >](../learningresources/General_Configuration_of_Course_Elements.md)<br>
[Access configuration >](../learningresources/Access_configuration.md)<br>
[Learning path course - Course editor >](../learningresources/Learning_path_course_Course_editor.md)

**Further reading**<br>
[Question rules in forms >](../learningresources/Form_Question_Rules.md)<br>
[Course Element "Form" >](../learningresources/Course_Element_Form.md)<br>
[Course Element "Survey" >](../learningresources/Course_Element_Survey.md)

[To the top of the page ^](#form_three_steps)
