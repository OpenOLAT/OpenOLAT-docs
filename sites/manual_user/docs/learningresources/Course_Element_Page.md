# Course Element "Page" {: #course_element_page}

## Profile

Name | Page
---------|----------
Icon | :o_icon_o_page_icon:
Available since | Release 18
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Display of different content in a block-based layout
Assessable | no
Specialty / Note | Besides the course element Page, the block-based Content Editor is also available in the learning resource Form and in the entries of a binder in Portfolio 2.0.

## Example

=== "Course view"

    With the course element Page you put texts, images, tables, videos and other content elements together on one page in the course. Layouts arrange the content in columns and rows.

    ![Participants read the example page with title, text, table, image, citation and code example directly in the course](assets/course_element_page_view_v1_en.png){ class="shadow lightbox" title="Course element Page as seen by participants · 2026.12.24" }

=== "Edit mode"

    In edit mode you already see the page almost the way participants see it. OpenOlat saves changes automatically.

    ![Same example page in edit mode: each layout has its toolbar, each area the link Add content, below Add a new layout and Import](assets/course_element_page_edit_mode_v2_en.png){ class="shadow lightbox" title="Course element Page in edit mode · 2026.11.10" }



## Create page content [:octicons-tag-16:{ title="from Release 18.0.0 (OO-6966)" }](https://track.frentix.com/issue/OO-6966){:target="_blank"}

You build the content of the page in the Content Editor. You open it in the course editor via the tab "Page content" of the course element:<br>
`Course > Administration > Course editor > Course element "Page" > Tab "Page content" > Edit page`

![Tab Page content in the course editor with the button Edit page, which opens the Content Editor, below it the section User rights with the option Coaches](assets/course_element_page_tab_page_content_v2_en.png){ class="shadow lightbox" title="Course element Page in the course editor · 2026.12.07" }

With "Preview" in the same tab you check the page before you publish the course.

In the Content Editor you structure the page with layouts: click "Add a new layout" and select one of the nine layout templates. A layout divides the page into areas, for example into three columns. You add further layouts below in the same way.

![Add a new layout opens the selection with nine layout templates, next to it the Import button](assets/course_element_page_tab_layout1_v2_en.png){ class="shadow lightbox" title="Content Editor of the course element Page · 2026.11.10" }

You fill the page in two ways: you add content elements individually, or you import existing content in markdown or Word format in one step.

### Adding content elements individually {: #add_elements}

Each area of a layout holds one or more content elements, for example a title, a text and an image. The link "Add content" in the area opens the dialog of the same name. It sorts the content elements into four groups: "Text", "Media", "Knowledge" and "Other & design" [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7830)" }](https://track.frentix.com/issue/OO-7830){:target="_blank"}.

![Dialog Add content with the content elements in the groups Text, Media, Knowledge and Other & design and the buttons Media Center and Import](assets/course_element_page_add_content_v1_en.png){ class="shadow lightbox" title="Dialog Add content in the course element Page · 2026.11.10" }

In the course element Page the following content elements are available, ordered as in the dialog.

Under "Text":

* **Title:** A heading in one of the predefined sizes from h1 (largest) to h6 (smallest).
* **Text:** Running text that you design with a small HTML editor.
* **Table:** Content in rows and columns. You set the number of rows and columns in the inspector, the settings panel to the right of the page that the gear icon on the selected content element opens.
* **Math formula:** A formula that you build in a [graphical formula editor](../basic_concepts/Math_formula.md#insert_formula), without having to master LaTeX.
* **Code example:** Program code that the page displays without running it. In the inspector you select one of 28 programming languages under "Code language", or "Automatic" and "Plain text" [:octicons-tag-16:{ title="from Release 18.2.0 (OO-7140)" }](https://track.frentix.com/issue/OO-7140){:target="_blank"}.<br>
  ![Code example with line numbers, in the inspector the selection Code language with Python](assets/course_element_page_code_v2_en.png){ class="shadow lightbox" title="Content Editor of the course element Page · 2026.11.10" }
* **Citation:** A citation with source. Stored in the Media Center, it can be reused as a standalone content element.

Under "Media":

* **Image:** An image from the Media Center or a newly uploaded image.
* **Gallery:** Several images as a slideshow, in a grid or with small thumbnails [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7142)" }](https://track.frentix.com/issue/OO-7142){:target="_blank"}
* **Image comparison:** Two superimposed images that a slider blends into each other [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7143)" }](https://track.frentix.com/issue/OO-7143){:target="_blank"}
* **Video:** A video file from the Media Center, newly uploaded or newly recorded.
* **Audio:** Select audio from the Media Center, record it or add it as an MP3 or M4A file [:octicons-tag-16:{ title="from Release 18.1.1 (OO-7366)" }](https://track.frentix.com/issue/OO-7366){:target="_blank"}
* **Document:** You upload Word, PowerPoint or Excel documents. If the administration has set up a document editor, you can also create them directly with "Create document". You upload PDF and other files or take them from the Media Center.
* **Diagram:** A diagram that you create with the drawing tool draw.io or select from your Media Center [:octicons-tag-16:{ title="from Release 18.1.0 (OO-7092)" }](https://track.frentix.com/issue/OO-7092){:target="_blank"}

Under "Knowledge":

* **Quiz:** Embeds quiz questions into the page, newly created or imported from the [question bank](../area_modules/Question_Bank/index.md) [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7145)" }](https://track.frentix.com/issue/OO-7145){:target="_blank"}. If the administration has set up the AI feature "Essay Grading", learners receive [AI feedback on their answer](../basic_concepts/Content_Editor/Editor_Quiz.md#ai_feedback) here for essay questions [:octicons-tag-16:{ title="from Release 21.0 (OO-9497)" }](https://track.frentix.com/issue/OO-9497){:target="_blank"}

Under "Other & design":

* **Separator:** A line that visually separates content.
* **Table of contents:** Lists the titles of the page as clickable jump marks [:octicons-tag-16:{ title="from Release 21.0 (OO-9411)" }](https://track.frentix.com/issue/OO-9411){:target="_blank"}
* **HTML text code:** Text that you design with the larger HTML editor, with more options than in the content element "Text".

At the bottom of the dialog there are two buttons. "Media Center" adds an element from your Media Center to the page; there you can also create new elements for the Media Center. "Import" takes over existing content at this position, as described in the next section. The same button is also available at the bottom of the Content Editor; there the content ends up at the end of the page.

### Importing existing content from markdown or Word [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9290)" }](https://track.frentix.com/issue/OO-9290){:target="_blank"} {: #markdown_import}

If content already exists in markdown format or as a Word document (.docx), you import it directly instead of building the page element by element: as a file upload or as pasted text, e.g. from the clipboard [:octicons-tag-16:{ title="Word import from Release 21.0 (OO-9415)" }](https://track.frentix.com/issue/OO-9415){:target="_blank"}. OpenOlat automatically converts the content into the matching content elements (Title, Text, Table, Code example, Image, etc.) and stores referenced images in the Media Center.

This allows content from external tools, plain text files or AI applications to be adopted as a page in the course without manual reformatting.

[Details on the import >](../basic_concepts/Content_Editor/Editor_Import.md#markdown)


## Edit page (Edit mode)

You can also change an existing page without the course editor, directly in the course: open the course element and switch on "Edit mode" above the page. The switch is visible to course owners, and to coaches if the checkbox "Coaches" is selected for "Edit page" under "User rights" in the tab "Page content" of the course editor. With "Show advanced configuration" you also grant this right to individual roles, groups or users. You then work in the same Content Editor as in the course editor. The page can be edited as long as the course does not have the status "Finished".

### Edit layout

If the arrangement of the areas no longer fits, you change the layout template without creating the content again. To do so, click into the layout. OpenOlat shows a frame around the layout and, in the upper right corner, its toolbar: gear icon ("Edit settings"), "Duplicate", 3 dots ("More actions") and the arrows "Move down" and "Move up".

The gear icon opens the inspector "Layout", where you select a different layout template. As long as the inspector is open, it covers the toolbar of the layout. With the X ("Close inspector") you hide it again.

Existing content elements are preserved and can be moved to the new areas.

![Selected layout with three areas, on the right the inspector Layout with the layout templates, the selected one is marked](assets/course_element_page_layout_edit_v2_en.png){ class="shadow lightbox" title="Inspector of a layout in the course element Page · 2026.11.10" }


### Edit content elements

To change, copy or move a content element, click it. Its toolbar with four icons appears in the upper left corner of the element.

![Gear icon, Duplicate, 3 dots and arrow cross on the selected content element Title, on the right the inspector of the title](assets/course_element_page_contentelement_title_v2_en.png){ class="shadow lightbox" title="Toolbar of a content element in the course element Page · 2026.11.10" }

* **Gear icon ("Edit settings"):** shows and hides the [inspector](../basic_concepts/Content_Editor/Editor_Layout.md#inspector) with the settings of the element.
* **Duplicate:** copies the element [:octicons-tag-16:{ title="from Release 20.1.0 (OO-7709)" }](https://track.frentix.com/issue/OO-7709){:target="_blank"}.
* **3 dots ("More actions"):** opens a menu with "Add before", "Add after", "Duplicate" and "Delete".
* **Arrow cross ("Drag content"):** moves the element by drag & drop to another position, also to another area or layout.


## Media storage

Images, videos, documents and other media that you insert into a page are stored by OpenOlat in the [Media Center](../personal_menu/Media_Center.md), not, as with the [course element "HTML page"](../learningresources/Course_Element_HTML_Page.md), in the [storage folder](../learningresources/Storage_folder.md) of the course. In the Media Center you find all inserted media again and manage and share them there.

You upload media under `Personal menu > Media Center` or directly in the Content Editor when you create a new content element.



## Differences: Page - HTML-Page

Both course elements bring your own content into the course as a page. With "Page" you put content together from ready-made elements, without knowledge of HTML. "HTML page" is suitable if you want to embed an existing HTML file or design the source code yourself. The table shows the differences in detail.

|                        | Page                                      | HTML page                                 |
| -----------------------| ------------------------------ | ------------------------------ |
| Content creation | in Content Editor              | in HTML Editor                 |
| Layout             | content elements in layouts   | an HTML file                  |
| Creation effort     | lower, since pre-structured   | possibly higher                 |
| Preview               | directly in editor and button "Preview" in the tab "Page content" | button "Preview" in the tab "Page content" |
| Media                 | in Media Center               | in storage folder                |
| Editing by coaches possible | :material-check: | :material-check:      |
| Editing right for roles, groups or individual persons | :material-check: | :material-cancel:     |
| Integration pdf        | :material-check:               | :material-check:               |
| Integration Office-Documents | :material-check:         | :material-cancel:              |
| Integration draw.io Diagrams        | :material-check: | :material-cancel:     |



!!! tip "Tip"

    If you only want to include Office documents, you do not need a page: the course element ["Document"](Course_Element_Document.md) shows exactly one file directly in the course, the course element ["Folder"](Course_Element_Folder.md) provides several files for download.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[Math formula >](../basic_concepts/Math_formula.md)<br>
[Question Bank: Overview >](../area_modules/Question_Bank/index.md)<br>
[Content Editor: Quiz and AI feedback >](../basic_concepts/Content_Editor/Editor_Quiz.md)<br>
[Content Editor: Import >](../basic_concepts/Content_Editor/Editor_Import.md)<br>
[Content Editor: Layout >](../basic_concepts/Content_Editor/Editor_Layout.md)<br>
[User tools: Media Center >](../personal_menu/Media_Center.md)<br>
[Course Element "HTML page" >](../learningresources/Course_Element_HTML_Page.md)<br>
[Storage folder >](../learningresources/Storage_folder.md)<br>
[Course Element "Document" >](Course_Element_Document.md)<br>
[Course Element "Folder" >](Course_Element_Folder.md)

**Further reading**<br>
[Content Editor >](../basic_concepts/Content_Editor/index.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "Portfolio task" >](../learningresources/Course_Element_Portfolio_Task.md)

[To the top of the page ^](#course_element_page)

