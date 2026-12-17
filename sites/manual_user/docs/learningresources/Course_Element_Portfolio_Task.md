# Course Element "Portfolio task" {: #course_element_portfolio}


## Profile

Name | Portfolio task
---------|----------
Icon | :o_icon_o_ep_icon:
Available since | Release 7.1 or earlier
Functional group | [Assessment](Course_Elements/Assessment/index.md)
Purpose | Provision of a binder for each participant to work on
Assessable | yes
Specialty / Note |


### Functionality

* Authors use the "Portfolio task" course element to provide a prepared binder for all participants.
* Participants collect the portfolio task in the course and receive their own binder in their portfolio.
* In this binder, they work on the assignments with content in different formats.
* If they wish, they share the binder with their coaches or other persons. Depending on the access right, these persons comment on or assess the binder.

!!! tip "Tip"

    For the portfolio task you need a learning resource ["Portfolio 2.0 template"](../learningresources/Portfolio_template_Creation.md). You create the template directly in the course element in the [tab "Learning content"](#tab_learning_content) or beforehand in the authoring area.

---


## Author perspective (Create portfolio task) {: #view_author}

### Tab title and description {: #tab_title}

As with all course elements, you determine the page title, the title on the left in the course menu and the description in this tab.

![Tab "Title and description" of the portfolio task with the fields "Title", "Title in course menu" and "Description"](assets/course_element_portfolio_task_tab_title_v2_en.png){ class="shadow lightbox" title="Tab Title and description of the portfolio task in the course editor · 2026.11.02" }


### Tab Layout {: #tab_layout}

In this tab you define how the course element appears in the course. Under "Display" you choose whether the title and description are visible. With "Teaser image", "Teaser image style" and "Color category" you design the header of the course element. The "Preview" shows the result.

![Tab "Layout" of the portfolio task with the settings for display, teaser image and color category and the preview of the header](assets/course_element_portfolio_task_tab_layout_v2_en.png){ class="shadow lightbox" title="Tab Layout of the portfolio task in the course editor · 2026.11.02" }


### Tab Learning path {: #tab_learning_path}

In this tab you define, among other things, the completion criterion, that is, when the portfolio task is considered completed.

![Completion criterion in the tab "Learning path" of the course element Portfolio task with the options from "Visit course element" to "Execution done"](assets/course_element_portfolio_task_tab_learningpath_v2_en.png){ class="shadow lightbox" title="Tab Learning path of the portfolio task in the course editor · 2026.11.02" }


### Tab Learning content {: #tab_learning_content}

Once you have added a "Portfolio task" course element to the course, link it to a learning resource ["Portfolio 2.0 template"](../learningresources/Portfolio_template_Creation.md). To do this, open the "Learning content" tab in the course editor. As long as you have not selected a template, the tab shows the message "No portfolio template selected yet" and offers two ways:

* **Select**: You link the course element to a portfolio template that already exists as a learning resource.
* **Create**: You create a new learning resource "Portfolio 2.0 template", which OpenOlat links to the course element right away.

![Tab "Learning content" without a template: below "No portfolio template selected yet" are the buttons "Select" and "Create", with which you link the template](assets/course_element_portfolio_task_tab_learning_content_v3_en.png){ class="shadow lightbox" title="Course editor, portfolio task, tab Learning content without template · 2026.12.17" }

With "Select", the dialog "Select portfolio template" opens. It first shows the view "My portfolio templates" with all portfolio templates you own. Click the row of a template and then "Select" to assign the template to the course element. Which templates the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

If the template is to contain a form, create a learning resource "Form" for it in the authoring area. The instructions [How do I create a form learning resource?](../../manual_how-to/create_a_form/create_a_form.md) show how.

If a template is selected, the "Learning content" tab shows its title and, under "Collected for this course element", how many participants have collected the task in this course element. With "Preview" you view the template. With the button "Edit learning resource" you open the learning resource "Portfolio 2.0 template" and edit the template. In a newly created template, you add the sections and assignments there, see [Portfolio template: Administration and editing](Portfolio_template_Administration_and_editing.md). Owners of the template, learning resource managers and administrators see this button. With "Replace" you select another template; via the arrow next to it, you create a new one with "Create".

!!! info "Important"

    As soon as a participant has collected the portfolio task in this course element, the template stays firmly linked to the course element. The tab then only offers "Preview" and "Edit learning resource". This way, all participants work with the same template.

    If you later add a section to the template via "Edit learning resource", it also appears in the binders already collected, as soon as the participant opens their binder the next time. OpenOlat then reports "The binder is synchronized with its template.", and the new section with its assignments shows the status "not started" in the tab "Overview".

![Selected portfolio template with "Collected for this course element" 2, the button "Preview" and the link "Edit learning resource"; "Replace" is missing because the task has already been collected](assets/course_element_portfolio_task_tab_learning_content2_v3_en.png){ class="shadow lightbox" title="Course editor, portfolio task, tab Learning content with collected template · 2026.12.17" }


### Tab Assessment {: #tab_assessment}

If the portfolio task is to be assessed, also configure the "Assessment" tab in the course editor.

If assessments already exist for the portfolio task, OpenOlat displays the settings under "Grading configuration" in this tab as read-only. The area "Assessment form" remains editable. With "Enable edit mode" you make the settings editable again, see [Read-only assessment configuration](Course_Elements/index.md#assessment_config_read_only). [:octicons-tag-16:{ title="from Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

![Under "Grading configuration" a score from 0 to 10, levels with the rating scale Emojis and "Include in course assessment", below it the area "Assessment form"](assets/course_element_portfolio_task_tab_assessment_v2_en.png){ class="shadow lightbox" title="Tab Assessment of the portfolio task in the course editor · 2026.11.02" }

You can find out how coaches comment on and assess a portfolio task on the page [Portfolio assignment: Grading](../learningresources/Portfolio_assignment_Grading.md).


### Tab HighScore [:octicons-tag-16:{ title="from Release 11.3 (OO-2133)" }](https://track.frentix.com/issue/OO-2133) {: #tab_highscore}

With the "HighScore" tab you show participants how their points compare with those of the others. The tab only becomes active once the awarding of points has been switched on in the "Assessment" tab. You then switch on one by one what the participants see, for example the podium or the "Top results listing".

![Tab "HighScore" of the portfolio task, where you show the congratulations title, podium, histogram and "Top results listing" one by one](assets/course_element_portfolio_task_tab_highscore_v2_en.png){ class="shadow lightbox" title="Tab HighScore of the portfolio task in the course editor · 2026.11.02" }


### Tab Reminders {: #tab_reminders}

As with other course elements, you set up the automatic sending of [reminders](../learningresources/Course_Reminders.md) here. As a condition on the course element, "Score" and "Passed" are available, provided you have switched on score or passed/failed in the "Assessment" tab.


### Tab Badges {: #tab_badges}

If the owners of the course have switched on the awarding of badges under [`Course > Administration > Settings > Assessment > Badges`](Course_Settings_Assessment/index.md#section_badges), the course editor shows the tab "Badges" for this course element. There, the owners of the course create a badge specifically for this course element with "Create a new badge".

![Tab "Badges" of the portfolio task with the button "Create a new badge"](assets/course_element_portfolio_task_tab_badges_v2_en.png){ class="shadow lightbox" title="Tab Badges of the portfolio task in the course editor · 2026.11.02" }

[To the top of the page ^](#course_element_portfolio)

---

## Participant perspective {: #view_participant}

### Step 1: Collect portfolio task {: #collect_portfolio_task}

If an author has prepared a portfolio task in the course, open the course element in the course menu as a participant. With the "Collect portfolio task" button you receive a copy of the template for editing in your own portfolio.

![Button "Collect portfolio task" below the information on the maximum score and the portfolio template](assets/course_element_portfolio_task_get_task_v2_en.png){ class="shadow lightbox" title="Course element Portfolio task in the course · 2026.11.02" }


[To the top of the page ^](#course_element_portfolio)

---

### Step 2: Overview and access after collection [:octicons-tag-16:{ title="from Release 19.0 (OO-7482)" }](https://track.frentix.com/issue/OO-7482)

After collecting, the course element shows the status of your work in the "Performance summary": success status, score and the date of collection. With "Open portfolio" you open the binder for editing.

![Performance summary with success status, score and collection date, below it the button "Open portfolio" of the collected portfolio task](assets/course_element_portfolio_task_open_task_v2_en.png){ class="shadow lightbox" title="Collected portfolio task in the course · 2026.11.02" }

You also find the collected binder in your [personal menu](../personal_menu/Personal_Tools/index.md) under:<br>
`Portfolio > Go to my binders`

![Entry "Portfolio" under "User tools" in the personal menu, which opens your collected binders](assets/course_element_portfolio_task_pers_menu_v3_en.png){ width="250" class="shadow lightbox" title="Personal menu · 2026.12.17" }

!!! note "Note"

    Your other binders are also visible in your personal portfolio. All portfolio tasks collected from a course are marked with a red line in the left-hand margin and show the associated course below the title.

[To the top of the page ^](#course_element_portfolio)

---

### Step 3: Edit portfolio task {: #edit_portfolio_task}

**Step 3a:** Open the binder, in the course with "Open portfolio" or in the personal menu (step 2).

A binder is divided into sections, similar to chapters, and each section contains assignments. Depending on how the author has prepared the portfolio task, different sections with assignments are available to you as a participant:

* Has the author attached instructions and other documents for download? If so, you will find them with the assignment, see step 3d.
* Did the author intend for you to create new entries? If so, you edit the assignments with the [Portfolio Editor](../area_modules/The_portfolio_editor_17_1.md) and add suitable content, such as texts, images or videos. The author allows this in the template with the option "Users are allowed to create new entries" under `Portfolio 2.0 template > Administration > Settings > Options`, see [Portfolio template: Administration and editing](Portfolio_template_Administration_and_editing.md).
* Did the author intend for you to be able to delete a binder? If so, the toolbar in the tab "Overview" of your binder shows the button "Delete binder". The author allows this in the template with the option "Users are allowed to delete binders" in the same place. A deleted binder first goes to the trash, which you find in the personal menu under `Portfolio > Go to trash`. From there you can get it back.
* Did the author intend for you to fill out a form? If so, you will find it in the sections shown.

The template defines the sections of a collected binder. Which actions the toolbar above the tabs of a collected binder shows is described on the page [My binders](../area_modules/My_portfolio_binders.md#binder_toolbar).


**Example:**<br>

![Tab "Overview" of a collected binder with the sections "Praktikumswoche 1: Ankommen im Betrieb" and "Praktikumswoche 2: Eigene Projektarbeit" and one assignment below each](assets/course_element_portfolio_task_solve3a_v3_en.png){ class="shadow lightbox" title="Binder, tab Overview · 2026.12.17" }

**Step 3b:** In the "Overview" tab, click on a section or switch to the "Entries" tab.

![Tab "Entries" and the two section titles that take you to the assignments of the binder](assets/course_element_portfolio_task_solve3b_v3_en.png){ class="shadow lightbox" title="Binder, tab Overview · 2026.12.17" }

**Step 3c:** In the "Entries" tab, select a displayed assignment or look for the assignments in the other sections. When you select an assignment for the first time, OpenOlat creates an entry in which you answer the assignment. In the table view, click the assignment directly.

![Table view in the tab "Entries" with the assignment of the section and the buttons to go to the next section](assets/course_element_portfolio_task_solve3c_v3_en.png){ class="shadow lightbox" title="Binder, tab Entries · 2026.12.17" }

In the list view, select the assignment in the selection field "Choose an assignment for editing".

![List view in the tab "Entries" with the selection field "Choose an assignment for editing" in the section](assets/course_element_portfolio_task_solve3c_var_v3_en.png){ class="shadow lightbox" title="Binder, tab Entries · 2026.12.17" }

**Step 3d:** Follow the instructions. Authors design assignments very differently. In the following example, you can download a document and complete your answer.

![Assignment with the attached document for download, below it the buttons "Add a new layout", "Link content" and "Import" for the answer](assets/course_element_portfolio_task_solve3d_v3_en.png){ class="shadow lightbox" title="Binder, entry of the assignment · 2026.12.17" }

### Example: Answer in a layout block {: #answer_layout_block}

In the following example, you answer the assignment in a layout block that you fill with your own content.

**Step 3e:** With "Add a new layout" add a layout block and select the columns.

![Button "Add a new layout" with the selection "Select a layout" for the columns of the new layout block](assets/course_element_portfolio_task_solve3e_v3_en.png){ class="shadow lightbox" title="Binder, entry of the assignment · 2026.12.17" }


**Step 3f:** With "Add content" insert content into the columns of the layout block.

![Inserted layout block with two columns, each with the button "Add content"](assets/course_element_portfolio_task_solve3f_v3_en.png){ class="shadow lightbox" title="Binder, entry of the assignment · 2026.12.17" }


**Step 3g:** In the dialog "Add content", select the suitable type of content.

![Dialog "Add content" with the content elements for text, media and design](assets/course_element_portfolio_task_solve3g_v2_en.png){ class="shadow lightbox" title="Binder, dialog Add content · 2026.11.02" }


**Step 3h:** Here, the participant answers with a self-recorded video.

![Dialog "Media Center" with "Choose video" and the open menu next to "Add video", where "Record video" lets you record your answer directly](assets/course_element_portfolio_task_solve3h_v2_en.png){ class="shadow lightbox" title="Media Center in an entry · 2026.11.02" }

### Example: Link content {: #reference_content}

If you have already created suitable content in another entry, reference it instead of creating it again. The entry then includes the content as a link. The button "Link content" is shown below the assignment as long as the entry has no content yet.

![Dialog "Link content" with your previous entries, one of which you add to the empty entry with "Select"](assets/course_element_portfolio_task_solve3i_v2_en.png){ class="shadow lightbox" title="Dialog Link content · 2026.11.02" }


### Example: Fill in a form {: #fill_in_form}

If the portfolio task contains a form prepared by the author, fill it in directly in the entry. Click "Save" to keep your answers. The entry stays in the status "Draft" until you publish it.

![Completed form in an entry of the type "Form", with one rating per statement, below it the button "Save"](assets/course_element_portfolio_task_solve3j_v3_en.png){ class="shadow lightbox" title="Form in an entry · 2026.12.17" }

### How do I keep track of the editing status? {: #editing_status}

In both the "Overview" tab and the "Entries" tab, symbols and status show you how far you have got with the individual sections and entries.

![Tab "Overview" of a binder with the section status "in progress" and "not started" and the status "Draft" of an entry, below it the legend of the icons](assets/course_element_portfolio_task_solve3l_v3_en.png){ class="shadow lightbox" title="Binder, tab Overview · 2026.12.17" }


[To the top of the page ^](#course_element_portfolio)

---

### Step 4: Publish entry {: #publish}

Once an entry is finished, publish it with "Publish entry". Only then can the persons who have access to your binder see it and comment on it. Until then, the entry has the status "Draft".

![Entry with an answer in the status "Draft" and the button "Publish entry" next to the status](assets/course_element_portfolio_task_solve3k_v3_en.png){ class="shadow lightbox" title="Binder, entry before publishing · 2026.12.17" }

!!! warning "Attention"

    You can no longer change a published entry; the persons with access can only comment on it. It only becomes editable again when a coach returns it to you with "Request revision", see [Portfolio assignment: Grading](Portfolio_assignment_Grading.md#rework_request_rework). Therefore only publish an entry once it is finished.


[To the top of the page ^](#course_element_portfolio)

---

### Step 5: Assign access rights for the binder {: #binder_access_rights}

So that your coaches can assess your binder, give them an access right. The same applies to all other persons who are to see your binder. You assign access rights in two places; one of them is enough:

**A) Release of your binder in the course**

In the course element of the portfolio task, the section "Portfolio review" with the button "Add access rights" is at the bottom.

![Section "Portfolio review" in the course element Portfolio task with the open menu "Add access rights", from "Choose owner of course" to "Add invitation"](assets/course_element_portfolio_task_give_access1_v2_en.png){ class="shadow lightbox" title="Section Portfolio review in the course element Portfolio task · 2026.11.02" }

<br>

**B) Release of your binder in the tab "Sharing"**

Open the binder (step 2) and select the "Sharing" tab. The "Add access rights" button appears there.

![Tab "Sharing" of the binder with the open menu "Add access rights"](assets/course_element_portfolio_task_give_access2_v3_en.png){ class="shadow lightbox" title="Tab Sharing of a binder · 2026.12.17" }

<br>

**Release to external users**

To share with external persons without their own OpenOlat account, select the entry "Add invitation" in the menu "Add access rights". Enter the e-mail address of the person in the field "E-mail" and click "Validate e-mail". In the next step, in the column "Invitee", tick the binder and every section and entry the person should see. With "Select all" you share the whole binder. OpenOlat then sends an invitation by e-mail.

Invited persons read the shared parts of your binder and comment on your entries as soon as these have left the status "Draft". You grant the right to assess via the wizard further below, to persons with an OpenOlat account. By default, the access of external persons ends 180 days after the invitation.

<br>

**The wizard for setting up the release**

The button "Add access rights" opens a menu. The entries "Choose owner of course", "Choose coach of course", "Choose participant of course" and "Add member" guide you through a wizard. In it you define

* to whom you release your binder.
* whether the persons may comment, assess or both, separately for the sections of your binder.
* whether OpenOlat sends an e-mail with the link to the binder.

![First step "Choose a user" in the wizard "Add member" with the user search, followed by "Overview", "Access rights" and "Send mail"](assets/course_element_portfolio_task_give_access_wizard1_v2_en.png){ class="shadow lightbox" title="Wizard Add member · 2026.11.02" }


!!! tip "Tip"

    If you set up the release for your coaches at the beginning of your work, they accompany your work from the start: the coaches see every entry you publish. However, you can only edit a published entry again once a coach requests a revision.


[To the top of the page ^](#course_element_portfolio)

---


## Coach perspective {: #view_coach}

You can find out how coaches comment on and assess a portfolio task on the page [Portfolio assignment: Grading](../learningresources/Portfolio_assignment_Grading.md).

[To the top of the page ^](#course_element_portfolio)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment >](Course_Elements/Assessment/index.md)<br>
[Portfolio template: Creation >](Portfolio_template_Creation.md)<br>
[How do I create a form learning resource? >](../../manual_how-to/create_a_form/create_a_form.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Portfolio assignment: Grading >](Portfolio_assignment_Grading.md)<br>
[Course Reminders >](Course_Reminders.md)<br>
[Course Settings - Tab Assessment >](Course_Settings_Assessment/index.md)<br>
[User tools >](../personal_menu/Personal_Tools/index.md)<br>
[The Portfolio Editor >](../area_modules/The_portfolio_editor_17_1.md)<br>
[Portfolio template: Administration and editing >](Portfolio_template_Administration_and_editing.md)<br>
[My binders >](../area_modules/My_portfolio_binders.md)

**Further reading**<br>
[Portfolio - General Information >](../area_modules/Portfolio_General_Information.md)<br>
[Components of the portfolio >](../area_modules/Components_of_the_portfolio/index.md)<br>
[My entries >](../area_modules/My_entries.md)<br>
[Forms - Overview >](Form/index.md)<br>
[Form in the Portfolio 2.0 template >](Forms_in_the_ePortfolio_template.md)<br>
[The form editor >](Form_Editor/index.md)<br>
[Form elements >](Form_Elements/index.md)<br>
[Create and edit badges >](OpenBadges/Create_and_Edit_Badges.md)<br>
[Access configuration >](Access_configuration.md)

[To the top of the page ^](#course_element_portfolio)
