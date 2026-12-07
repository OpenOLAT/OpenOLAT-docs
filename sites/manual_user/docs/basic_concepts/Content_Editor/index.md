# Content Editor

## What is the Content Editor? {: #content_editor}

With the Content Editor you design a page from various content elements, arranged according to a layout you choose yourself. The page is optimised for mobile devices. OpenOlat saves your changes automatically.

The Content Editor is used in several places in OpenOlat. Who uses it depends on the place: in the course element "Page" the owners of the course and authorised coaches, in the learning resource "Form" its owners, in the portfolio the owners of the binder.

![A page in edit mode: selected title block with its toolbar, on the right the inspector with the tabs Style and Layout, below further blocks and the link Add content](../assets/content_editor_v2_en.png){ class="shadow lightbox" title="Content Editor in the course element Page · 2026.11.10" }

!!! note "Note"

    Besides the Content Editor, OpenOlat also has the HTML editor "TinyMCE", which is used in the [course element "HTML page"](../../learningresources/Course_Element_HTML_Page.md), for example.


## Tasks in the Content Editor {: #tasks}

Each task in the Content Editor has its own page:

| Topic | Purpose |
|---|---|
| [Layout](Editor_Layout.md) | Divide a page into areas, arrange content in them and set spacing, background and alert boxes. |
| [Add content](Editor_Add_Content.md) | Insert texts, images, videos, documents and other content, also from your Media Center, the store for your media files. |
| [Quiz and AI feedback](Editor_Quiz.md) | Ask learners questions about the content in the course element "Page" and give them AI feedback on free-text answers. |
| [Import](Editor_Import.md) | Take over a Markdown or Word file into a page and, if the AI feature is set up, let the AI generate questions. |

[To the top of the page ^](#content_editor)

---


## Where is the Content Editor used? {: #content_editor_use}

The Content Editor is used in the [course element Page](../../learningresources/Course_Element_Page.md), in the [learning resource "Form"](../../learningresources/Form/index.md) and in the ["Portfolio 2.0"](../../area_modules/The_portfolio_editor_17_1.md).

### Course element page [:octicons-tag-16:{ title="from Release 18.0.0 (OO-6966)" }](https://track.frentix.com/issue/OO-6966){:target="_blank"} {: #course_element_page}

In the course element "Page" you open the Content Editor in two ways: in the course editor in the tab "Page content" with "Edit page", or with the course editor closed directly in the course element by switching on the edit mode. You reach the course editor under: `Course > Administration > Course editor`.

**When the course editor is closed:**

![The framed switch Edit mode is set to Off, use it to switch on editing of the page](../assets/content_editor_page_run_mode_v2_en.png){ class="shadow lightbox" title="Course element Page in the course · 2026.12.04" }

The switch "Edit mode" on the right above the page content turns editing of the page on and off. The button with the three dots to the right of it opens the "Course - Media Center" with the media shared with this course.

**In the course editor:**

![Tab Page content in the course editor with the button Edit page, below it the section User rights with the option Coaches, where you decide who else may edit the page](../../learningresources/assets/course_element_page_tab_page_content_v2_en.png){ class="shadow lightbox" title="Course element Page in the course editor · 2026.12.07" }

In the tab "Page content" you define under "User rights" whether, in addition to course owners, coaches may also edit the page when the course editor is closed: option "Edit page" for "Coaches". With "Show advanced configuration" you additionally grant the right to individual roles, groups or users, optionally with a start and end.

![Tab Page content in the course editor: under User rights, Edit page is ticked for Coaches, so coaches can also edit the page when the course editor is closed](../assets/content_editor_page_edit_right_coach_v2_en.png){ class="shadow lightbox" title="Page content tab of the course element Page in the course editor · 2026.12.07" }

OpenOlat stores the media content of the [course element "Page"](../../learningresources/Course_Element_Page.md) (images, audio, video, diagrams, citations, documents, etc.) in the [Media Center](../../personal_menu/Media_Center.md), not in the course’s storage folder as with the [course element "HTML page"](../../learningresources/Course_Element_HTML_Page.md).

The media of a binder in Portfolio 2.0 are also stored in the Media Center. The learning resource "Form", by contrast, stores images in the learning resource itself.

[To the top of the page ^](#content_editor)

---


### Learning resource form {: #form}

You also put together the questions and texts of a [learning resource Form](../../learningresources/Form/index.md) in the Content Editor, under: `Form > Administration > Form editor`. This applies to every form, including one you later embed in a [course element "Form"](../../learningresources/Course_Element_Form.md) or ["Survey"](../../learningresources/Course_Element_Survey.md).

The dialog "Add content" is adapted to the form: besides "Text", "Media" and "Other & design" it offers the groups "Question types" and "Organisational". Which elements a form holds is described on the page [Form elements](../../learningresources/Form_Elements/index.md).

![Dialog Add content with the groups Question types and Organisational framed, so you see which elements only a form offers, for example Rubric, Single choice and Terms of use](../../learningresources/assets/form_content_types_v3_en.png){ class="shadow lightbox" title="Add content dialog in the form editor · 2026.12.07" }

[To the top of the page ^](#content_editor)

---


### Portfolio 2.0 [:octicons-tag-16:{ title="from Release 11.0 (OO-2057)" }](https://track.frentix.com/issue/OO-2057){:target="_blank"} {: #portfolio}

In Portfolio 2.0, where you keep your binders, you design the entries in your [binders](../../area_modules/My_portfolio_binders.md) with the Content Editor. This applies to binders independent of a course as well as to binders from a [portfolio template](../../learningresources/Portfolio_template_Creation.md) or a [portfolio task](../../learningresources/Course_Element_Portfolio_Task.md). Like every page in the Content Editor, an entry starts with a [layout](Editor_Layout.md) that you select via "Add a new layout".

![Add a new layout in the empty entry opens the framed selection Select a layout with nine grids](../assets/content_editor_layout_portfolio_v2_en.png){ class="shadow lightbox" title="Entry in a binder in Portfolio 2.0 · 2026.12.04" }

!!! tip "Take over existing content"

    Next to "Add a new layout" there are two buttons with which you take over existing content:

    * "Link content" embeds the content of an entry you have already written. The button only appears for an empty entry. The content stays linked to the other entry, so a change shows in both places ([Multiple use of entries](../../area_modules/Multiple_use_of_entries.md)).
    * "Import" takes over a Markdown or Word file, also into an entry that already has content ([Import](Editor_Import.md)).

[The Portfolio Editor >](../../area_modules/The_portfolio_editor_17_1.md)

[To the top of the page ^](#content_editor)

---


## Further information {: #further_information}

**Further reading**<br>
[Media Center Concept >](../Media_Center_Concept/index.md)<br>
[Accessibility: Basic principles >](../Accessibility_Principals.md)

[To the top of the page ^](#content_editor)
