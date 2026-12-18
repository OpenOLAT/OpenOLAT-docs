# How do I use the course element Selection? {: #how_do_i_use_course_element_selection}


This guide shows you how to give participants in your course the option of choosing between different compulsory course elements.

!!! tip "Tip"

    If you do not want participants to complete any compulsory course elements, but rather have a free choice, select the option "Optional" under "Execution" in the tab "Learning path". The tab "Learning path" and the course element "Selection" exist only in learning path courses:<br>
    `Course > Administration > Course editor > "Course element" > Tab "Learning path"`

## What kind of choices should course participants be able to make? {: #examples}

* Choice between various mandatory tasks
    - The participants have to complete x out of y tasks.
    - Typically, the same task type (course element type) should be offered several times.
    - With the same type of task, each with the same number of points, the individual choice of task can be taken into account in a fair way for the overall assessment of the course.
* Choice between various in-depth topics
    - Course participants are required to work on one or more topics, but can choose one or more topics from a given selection.
    - Once the specialization topic has been selected, it can no longer be changed by the course participants. (Only coaches can still do this.)
* Choice between various more complex assignments (project work) within a course
    - Below the "Selection" course element, entire packages with work assignments and material are provided in structure elements or with "Task" course elements.
    - Course participants can choose a topic that they then have to work on.
    - Each course participant will then **only** be shown those course elements in the course menu that belong to the selected topic. 



##  Requirement

The course element "Selection" is integrated within an OpenOlat course. If you have not yet created a course, the chapter explains "[How do I create my first OpenOlat course?](../my_first_course/my_first_course.md)" how to proceed before you insert this course element with the help of the following instructions.


## Step 1: Open course editor and insert "Selection" course element 

a) Go to the **Author area** and search for the course in which the course element "Selection" is to be inserted.


b) Open the desired course in the course editor: `Course > Administration > Course editor`. In the course editor, you edit the structure of the course, that is its course elements and their configuration. Participants only see your changes once you publish the course, see step 4.

c) Select the position in the course menu where the course element should be added. Course elements are always inserted below the currently selected course element. 

d) Click on **"Insert course elements"** in the header of the editor and select the course element "Selection" in the pop-up with the selection list. Alternatively, type the name of the course element in the field "Quick-Add" next to it and select it from the list of suggestions.

This means that the course element has already been added to the course.

e) Now assign a suitable **title** in the "Title and description" tab and save the course element.  

!!! tip "Tip"

    If you close the course editor now, the course element will be displayed in the course menu, but it will still be incomplete. The course elements from which the course participants are to choose are still missing. As the author, you still have to provide these course elements. A corresponding warning will appear.

[To the top of the page ^](#how_do_i_use_course_element_selection)

---

## Step 2: Provide the selectable course elements  

a) Insert the course elements you want to display for selection one by one: click on **"Insert course elements"** in the header of the editor and select a course element in the pop-up with the selection list, or use the field "Quick-Add". Repeat this step for each further course element.

b) In the course menu, hold down the mouse button and drag the course elements one after the other onto the selection course element. This makes them subordinate to the selection course element. The selection available to participants later refers to these subordinate course elements.

**Example: Participants will later be able to choose from 4 course elements**

![Course menu with the course element Selection "Elective modules" and the four subordinate course elements File discussion 1 to 4](assets/selection_authoring2_v1_en.png){ class="shadow lightbox" title="Course menu in the course editor · 2026.12.18" }  

[To the top of the page ^](#how_do_i_use_course_element_selection)

---

## Step 3: Configuration of the "Selection" course element  

a) Select the course element "Selection" in the course menu on the left and determine the configuration in the corresponding tabs one after the other.

b) In the "Configuration" tab, you determine how many of the subordinate course elements the course participants have to select later.

**Example: Course participants must select and complete 2 of the 4 "File dialog" course elements offered**

![Field "Selections per participant" with the value 2 in the course element Selection](assets/selection_authoring_tab_config_v1_en.png){ class="shadow lightbox" title="Configuration tab in the course editor · 2026.12.18" }  

In the course, participants select their two course elements in the course element "Selection". After the selection, OpenOlat adds the selected course elements to their course menu. The course menu below the course element "Selection" is therefore individual for each person: it only shows the course elements that the person has selected.<br> 
See [Course element "Selection", Section "Make a selection"](../../manual_user/learningresources/Course_Element_Selection.md#selection_participant) 


!!! info "Note on the configuration of the subordinate course elements"

    In the subordinate course elements, the option "Excluded" is preset under "Execution" in the "Learning path" tab and cannot be changed. An excluded course element does not appear in the course menu of the participants. Only when a person selects it in the course element "Selection" does OpenOlat add it to their course menu.
    See [The course element "Selection", Section "Set up selection"](../../manual_user/learningresources/Course_Element_Selection.md#selection_setup)


c) Finally, the course must be **published** and the course editor closed so that the changes are visible. 

[To the top of the page ^](#how_do_i_use_course_element_selection)

---

## Step 4: Publish course and change course status to "Published"  

To do this, proceed as described in ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md).

The course element "Selection" is now integrated and course participants can choose compulsory elements from several course elements.

[To the top of the page ^](#how_do_i_use_course_element_selection)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[Course Element "Selection" >](../../manual_user/learningresources/Course_Element_Selection.md)

[To the top of the page ^](#how_do_i_use_course_element_selection)

---

