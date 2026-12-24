# Course Element "Selection" {: #selection}


## Profile {: #profile}

Name | Selection
---------|----------
Icon | :o_icon_o_icon_cns:
Available since | Release 19.1
Functional group | [Other](Course_Elements/Other/index.md)
Purpose | Selection of a certain number of course elements within the course structure (course menu) by the participants
Assessable | no
Specialty / Note | The course element can only be used in [learning path courses](Learning_path_course/index.md).



With the course element "Selection", participants put together part of their course themselves, for example two out of four focus topics. As the owner, you provide course elements to choose from and determine how many of them each person selects. Participants open the course element "Selection" and see what is available and how many course elements they still have to select.

![Before the choice, OpenOlat shows four course elements with "Select" and the message that two more are to be selected; none of them is in the course menu yet](assets/course_element_selection_view_v1_en.png){ class="shadow lightbox" title="Course element Selection as seen by participants · 2026.12.24" }


## Functionality {: #selection_functionality}

The available course elements are located below the course element "Selection" in the course, as with the course element "Structure". In the course menu, participants see those of them that they have selected. This makes the course menu at this point different for each person.

[To the top of the page ^](#selection)



## Selection (Participant) {: #selection_participant}

**Step 1:**<br>
Open the course element of the type "Selection" in the course menu. Under "Procedure and information", you see how many course elements you select. With "Details", you take a closer look at a course element before selecting it. With "Select" and by confirming the prompt, you add it to your course menu with binding effect. Under "My selection", you see how many course elements you still have to select.

![Course element "Selection" with four course elements offered for selection, one of them already selected](assets/course_element_selection_participant_choose_v1_de.png){ class="shadow lightbox" title="Course element Selection in the course view" }

**Step 2:**<br>
The selected course elements are now in your course menu, and you can work on them. Once you have selected the required number, the buttons "Select" disappear.

![Course menu with the course element "Selection" and the two selected course elements below it](assets/course_element_selection_participant_selected_v1_de.png){ class="shadow lightbox" title="Course menu after the selection" }


!!! info "Important"

    Your selection is binding. If you need a different course element, the owners or coaches of the course reset the selection for you.


### View in the learning path tool {: #selection_participant_view_in_learning_path_tool}

In the toolbar of the course, you open the overview of your course elements with "Learning path" and see what you have already done.

![Course toolbar with the "Learning path" icon highlighted](assets/course_element_selection_participant_learningpath_tool_v1_de.png){ class="shadow lightbox" title="Toolbar of the course" }

Before the selection, only the course element "Selection" itself is listed there. As soon as you have made a selection, your selected course elements appear below it.

![Learning path tool with the course element "Selection" and the two selected course elements below it](assets/course_element_selection_participant_learningpath_v1_de.png){ class="shadow lightbox" title="Learning path tool of a participant" }


[Up (Participant perspective) ^](#selection_participant)<br>
[To the top of the page ^](#selection)

---

## Set up selection (Perspective course owner) {: #selection_setup}

### Add course element {: #selection_setup_add_element}

In the course editor, click on "Insert course elements" and choose the course element "Selection" (see [Course editor tools](Using_additional_Course_Editor_Tools.md)).

### Add selectable course elements {: #selection_setup_capture_topics}

In the course editor, drag further course elements onto the course element "Selection" so that they are subordinate to it. The course elements directly below the course element "Selection" are available for selection.


### Tab "Learning path" {: #selection_setup_tab_learning_path}

Under "Execution", you determine whether the course element "Selection" is mandatory or optional for participants or remains hidden ("Excluded"). The same execution later applies to the course elements that a person selects. If needed, you define [exceptions](Learning_path_course_Course_editor.md#exceptions) for individual people or groups.

The course element "Selection" is done as soon as a person has selected and completed the required course elements. This "Completion criterion" is predefined.


### Tab "Learning path" of the subordinate course elements {: #selection_setup_tab_learning_path_assigned_elements}

In the course editor, the course elements below a course element "Selection" always have the execution "Excluded". This is why they are hidden in the course menu of the participants at the beginning.

!["Learning path" tab of a subordinate course element in the course editor with the execution set to "Excluded"](assets/course_element_selection_subordinate_path_v1_de.png){ class="shadow lightbox" title="Tab Learning path in the course editor" }

If a person selects a course element, OpenOlat automatically changes the execution for this person.


### Tab "Configuration" {: #selection_setup_tab_config}

Here you determine how many of the subordinate course elements each person selects.

`Course > Administration > Course editor > Course element "Selection" > Tab "Configuration"`

Enter the number in the mandatory field "Selections per participant" and click on "Save". In a new course element, the value there is 3. If there are fewer course elements below the selection than required, the course editor shows a warning. In this case, add further course elements or reduce the number. Participants see the change as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.

![With the value 2 in the field "Selections per participant", each person selects two of the subordinate course elements](assets/course_element_selection_config_v2_en.png){ class="shadow lightbox" title="Course editor, Selection, tab Configuration · 2026.12.24" }


[Up (Perspective course owner) ^](#selection_setup)<br>
[To the top of the page ^](#selection)

---

## Coaching (Perspective coach) {: #selection_coaching}

### View course elements {: #selection_coaching_view_elements}

As a coach, you see at a glance who has not finished selecting yet. To do so, open the course element "Selection" in the course menu. The segment "Participants" lists the participants. The column "Selected" shows how many course elements each person has selected. A yellow triangle next to the number means that course elements are still missing.

To see which course elements a person has selected, expand their row with the plus symbol. The column "Execution" shows the current state:

* **"Excluded":** The course element is on offer and has not been selected yet.
* **"Mandatory" or "Optional":** The person has selected the course element. Which value is shown depends on the execution of the course element "Selection".

![Participant list of the course element "Selection" with detail view of a participant and yellow triangle for a still missing selection](assets/course_element_selection_coach1_v1_de.png){ class="shadow lightbox" title="Course element Selection in the coach view" }

The segment "Preview" shows the course element as participants see it. In your own course menu, you always see all course elements that are available for selection.


### View of selected course elements in the learning path tool {: #selection_coaching_view_selected_elements}

In the toolbar of the course, you open the list of participants with "Learning path" and from there the learning path of an individual person.

![Course toolbar with the "Learning path" icon highlighted, from the coach perspective](assets/course_element_selection_coach2_v1_de.png){ class="shadow lightbox" title="Toolbar of the course in the coach view" }

Below the course element "Selection" are the course elements that this person has selected. With "Show all course elements", you also see those that were not selected.

![Learning path of a participant from the coach perspective with the course element "Selection" and the two selected course elements below it](assets/course_element_selection_coach3_v1_de.png){ class="shadow lightbox" title="Learning path tool in the coach view" }



[Up (Course coach) ^](#selection_coaching)<br>
[To the top of the page ^](#selection)


### Change or reset the selection of a person {: #selection_coaching_reset_selection}

If a person has made the wrong choice, coaches and owners can change the selection:

* Open the course element "Selection" in the course menu.
* Expand the row of the person with the plus symbol.
* For the desired course element, click on the entry in the column "Execution".
* To select a course element for the person, choose "Mandatory" or "Optional" and click on "Override".
* To reset the selection, click on "Reset change". The course element is then "Excluded" again, and the person can select anew. You reset the entire selection by repeating this for each selected course element.

![Pop-up for overwriting the execution of a course element with the options "Mandatory" and "Optional"](assets/course_element_selection_coach_modify1_v1_de.png){ class="shadow lightbox" title="Pop-up from the column Execution" }

**Alternative:**

* Open "Learning path" in the toolbar and select the person.
* Click on the 3 dots at the end of the row and choose "Edit execution". The same pop-up opens.

![Pop-up for overwriting the execution, opened via the 3 dots in the learning path tool](assets/course_element_selection_coach_modify2_v1_de.png){ class="shadow lightbox" title="Pop-up from the learning path tool" }


[Up (Course coach) ^](#selection_coaching)<br>
[To the top of the page ^](#selection)


---

## Further information {: #further_information}

[Other >](Course_Elements/Other/index.md)<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Learning path course - Course editor >](Learning_path_course_Course_editor.md)<br>
[How do I use the course element Selection? >](../../manual_how-to/course_element_selection/course_element_selection.md)<br>
[Course Element "Structure" >](../learningresources/Course_Element_Structure.md)

[To the top of the page ^](#selection)
