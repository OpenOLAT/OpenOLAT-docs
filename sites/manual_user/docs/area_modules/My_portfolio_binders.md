# My binders {: #my_portfolio_binders}

Under "My binders" you find all your binders in one place, those collected in a course as well as those you created yourself, and you also create new binders here. Every user reaches their own portfolio via the personal menu:<br>
`Personal menu > Portfolio 2.0 > Go to my binders`

![Area My binders with the link Create new binder, the box Create a new binder and the own binders as tiles with the last update, the number of sections and entries and the number of comments](assets/my_portfolio_binders_overview_v1_en.png){ class="shadow lightbox" title="My binders in the portfolio · 2026.10.26" }

## Two types of binders {: #binder_types}

Where a binder comes from determines what you can do in it. OpenOlat distinguishes two types of binders:

* Binders collected in a course
* Self-created, course-independent binders

### Collected, prepared binders [:octicons-tag-16:{ title="from Release 11.0 (OO-2305)" }](https://track.frentix.com/issue/OO-2305)

You can recognize binders collected from a portfolio task in a course by the red border and the reference to the corresponding course. These binders are based on a ["Portfolio 2.0 template"](../learningresources/Portfolio_template_Creation.md) and are usually created by another person, mostly the teacher. The binder is collected in the course via the course element "[Portfolio Task](../learningresources/Course_Element_Portfolio_Task.md)". Alternatively, it is also possible to book and collect portfolio templates independently of a course.

As soon as learners collect a binder, OpenOlat creates a copy of the template, and the collected binder appears in the personal portfolio area under "My binders". Whoever opens this binder selects the tasks stored there (free text or form type) and works on them: you add content such as texts, files and images or fill out a prepared form.

In the [Portfolio Editor](../area_modules/The_portfolio_editor_17_1.md), you always select a layout first and then fill it with content, optionally also from the [Media Center](../basic_concepts/Media_Center_Concept/index.md). You can also use several layouts for one task.

Alternatively, you link entries you have already created via the ["Link content"](Multiple_use_of_entries.md) button. A change to the content then takes effect in all places where it is referenced.

!!! info "Important"

    In a collected binder, users cannot create new sections. Creating their own entries is also switched off by default. Which actions you have in a collected binder is described under [The toolbar of a binder](#binder_toolbar).

### Individual binders [:octicons-tag-16:{ title="from Release 11.0 (OO-2297)" }](https://track.frentix.com/issue/OO-2297) {: #individual-portfolio-binders}

All OpenOlat users can create individual, independent, personal binders with sections, entries and various types of content, for example to document and support their own learning process without a course context or a formal instructional framework.

In the "My binders" area, there are two places where new binders can be created.

### a) Via the link "Create new binder" at the top right

This way, you quickly get a new, empty binder. In a binder you created yourself, all actions of the [toolbar](#binder_toolbar) are available to you, from structuring it into sections and editing the metadata to exporting and deleting it. You assign access rights in the tab "Sharing".

### b) Via the dropdown menu in the box "Create a new binder"

In the box "Create a new binder", the button "Create new binder" opens a dropdown menu with all ways to a new binder.

![Dropdown menu of the button Create new binder with four ways to a new binder: empty, from a template, from a portfolio task in a course, from entries](assets/my_portfolio_binders_create_menu_v1_en.png){ class="shadow lightbox" title="Box Create a new binder in My binders · 2026.10.26" }

Besides "New empty binder", which leads to the same result as the way under a), there are the following options:

* **"New binder from template"**: A Portfolio 2.0 template for which the user has permission can be used as the basis.
* **"New binder from course portfolio task"**: Here the portfolio tasks from the courses in which you are a participant appear, and you select one of them. This approach leads to the same result as collecting the portfolio task in the course.
* **"Create binder from entries"**: Previously created entries can be bundled into a new binder. A wizard guides you step by step through the selection.

A binder from the first two ways is based on a template. The same therefore applies to it as to a collected binder (see [Collected, prepared binders](#binder_types)): the template determines which actions you have in it.

!!! info "Important"

    The ability to create binders yourself can be restricted by your [system administrator](../../manual_admin/administration/eAssessment_ePortfolio.md).

## The toolbar of a binder {: #binder_toolbar}

When you open a binder, you manage it via the toolbar: on the left the binder as a whole, on the right its content. The toolbar sits above the tabs of the binder, such as "Overview" and "Entries", which the section [The tabs of a binder](#binder_tabs) describes. The following list shows the toolbar in the tab "Overview". Which actions you see depends on whether you created the binder yourself or collected it from a template. The toolbar shows these actions only to the person who owns the binder. Whoever reads a binder via an access right, for example as a coach, sees none of them.

![Toolbar with three actions on the left for the binder as a whole and three actions on the right for its content](assets/my_portfolio_binders_toolbar_v1_en.png){ class="shadow lightbox" title="Toolbar of a binder you created yourself in the tab Overview · 2026.11.11" }

* **Edit metadata**: Here you change "Title", "Summary", "Teaser Image (jpg, png, gif)" and "Categories" of the binder. In a binder from a template, the template sets these details and the action is missing.
* **Delete binder**: OpenOlat moves the binder to the trash, so the binder is not yet deleted permanently. You open the trash under `Personal menu > Portfolio 2.0 > Go to trash`. It first shows the deleted entries under the button "Pages", and the button "Binders" switches to the deleted binders. There you get the binder back with "Restore" or delete it permanently. The button for the permanent deletion is also called "Delete binder". Only this second deletion removes the binder with all its entries. You may delete a binder from a template only if the template has switched on "Users are allowed to delete binders".
* **Export binder**: With this you back up the binder or pass it on outside OpenOlat. The dropdown menu offers three forms:
    * "Export binder as CP" downloads the binder as a CP (Content Package).
    * "Export binder as PDF" downloads the binder as a PDF file. The option only appears if your system administrator has set up the [PDF Generator](../../manual_admin/administration/External_Tools_-_Administration/index.md#pdf_generator).
    * "Binder in one page" opens the whole binder as one page in a new browser window, for reading and printing.

    ![Dropdown menu Export binder with three forms to back up, pass on or print the binder; in this binder from a template, the export is the only action of the toolbar](assets/my_portfolio_binders_export_menu_v1_en.png){ class="shadow lightbox" title="Dropdown menu Export binder in a binder from a template · 2026.10.28" }

* **Create new section**: A section structures the binder like a chapter and holds the entries. The action exists only in binders you created yourself. In a binder from a template, the template defines the sections.
* **Create new entry**: Here you write a new entry in a section of the binder. The action only appears once the binder has at least one section. In a binder from a template, it only appears if the template has switched on "Users are allowed to create new entries" or if the binder shows the tab "Templates". This tab exists if the template has switched on "Add template folder" and contains templates. The templates in this tab are documents or forms for single new entries, not the portfolio template of the whole binder.
* **Import entry**: With this you take over entries you have already written, for example under [My entries](My_entries.md), into a section of this binder. The wizard "Import entries" guides you through the selection. The action only appears once the binder has at least one section. In a binder from a template, it only appears if the template has switched on "Users are allowed to create new entries".

In the tab "Entries", the toolbar only shows the export and the actions for the content. "Edit metadata" and "Delete binder" are missing there, and "Import entry" only appears in the toolbar in binders you created yourself. In a binder from a template that has switched on "Users are allowed to create new entries", you find "Import entry" instead at the end of each section that is not closed: there the box "Create a new portfolio entry" holds the buttons "Create new entry" and "Import entry". A section is closed once a coach has closed it with "Close section".

The same toolbar appears when you open the binder in the course element "Portfolio task" or under [Shared by me](Shared_by_me.md).

Which options a template switches on is set by its authors in the settings of the portfolio template, in the form "Portfolio template's options": `Portfolio template > Administration > Settings > Tab "Options"`. For more information, see [Portfolio template: Administration and editing](../learningresources/Portfolio_template_Administration_and_editing.md).

## The tabs of a binder {: #binder_tabs}

An opened binder shows the tabs "Overview", "Entries", "History" and "Sharing". With them you switch between the content of the binder, its history of changes and the access rights.

![Tabs Overview, Entries, History and Access control marked; in the table of contents each entry shows its status](assets/my_portfolio_binders_tabs_v1_en.png){ class="shadow lightbox" title="Overview tab of a binder · 2026.10.26" }

* **Overview**: The table of contents of the binder shows the sections with their entries, each with its status.
* **Entries**: Here the entries of the binder are listed by section, with the timeline as under [My entries](My_entries.md).
* **History**: Here all changes are listed in chronological order, with the most recent at the top. In the field "Changes" you set the date from which the list starts. The bell icon at the top right next to the heading lets you be informed about these changes instead of checking the tab yourself: click it and switch on "Subscribe" in the pop-up window. You are notified of new comments on entries with the name of the person who wrote them, as well as new and changed entries, sections and evaluations (assessments given via a form), in each case only for content you are allowed to see in the binder. The notifications are collected under [Subscriptions](../personal_menu/Subscriptions.md) in the personal menu and, depending on your settings, are also sent by e-mail.
* **Sharing**: Here you see who has which right on the binder, its sections and entries. With "Add access rights" you share sections and entries, and with "Edit" next to a person you change their right. For more information, see [Assign access rights for the binder](../learningresources/Course_Element_Portfolio_Task.md#binder_access_rights).

![Bell icon at the top right opens the pop-up window with the toggle Subscribe](assets/my_portfolio_binders_history_subscribe_v1_en.png){ class="shadow lightbox" title="History tab of a binder" }

![Button Add access rights at the top right; in the section Soil science one person has the right as reviewer (read / comment)](assets/my_portfolio_binders_access_control_v1_en.png){ class="shadow lightbox" title="Sharing tab of a binder · 2026.10.26" }

Two further tabs appear depending on the binder and your rights:

* **Templates**, if you can pick up a task from a template in this binder.
* **Grading**, if the binder is assessable and you are allowed to view the assessment.

!!! info "Important"

    Your [system administrator](../../manual_admin/administration/eAssessment_ePortfolio.md) can switch off the tabs "Overview", "Entries" and "History".

## Further information {: #further_information}

**Mentioned on this page**<br>
[Portfolio template: Creation >](../learningresources/Portfolio_template_Creation.md)<br>
[Course Element "Portfolio task" >](../learningresources/Course_Element_Portfolio_Task.md)<br>
[The Portfolio Editor >](The_portfolio_editor_17_1.md)<br>
[Media Center Concept >](../basic_concepts/Media_Center_Concept/index.md)<br>
[Multiple use of entries >](Multiple_use_of_entries.md)<br>
[e-Assessment Administration: ePortfolio >](../../manual_admin/administration/eAssessment_ePortfolio.md)<br>
[External Tools: Overview >](../../manual_admin/administration/External_Tools_-_Administration/index.md)<br>
[My entries >](My_entries.md)<br>
[Shared by me >](Shared_by_me.md)<br>
[Portfolio template: Administration and editing >](../learningresources/Portfolio_template_Administration_and_editing.md)<br>
[User tools: Subscriptions >](../personal_menu/Subscriptions.md)

**Further reading**<br>
[User tools: Portfolio 2.0 >](../personal_menu/Portfolio/index.md)<br>
[Shared with me >](Shared_with_me.md)

[To the top of the page ^](#my_portfolio_binders)
