# Add content {: #content_types}

You build a page piece by piece: you insert texts, images, videos, documents and other content one at a time with the dialog "Add content". In edit mode, you find the link "Add content" in every area of a layout. To take over a whole text from a Markdown or Word file instead, use [Import](Editor_Import.md). This page describes the content types by the groups of the dialog, "Text", "Media", "Knowledge" and "Other & design", and the button "Media Center".

Who uses the Content Editor depends on where it is used: in the course element "Page" the owners of the course and authorised coaches, in the learning resource "Form" its owners, in Portfolio 2.0 the owners of the binder. Where you open it is described on the page [Content Editor](index.md#content_editor_use).

You set the properties of a piece of content in the inspector, the window that opens when you click the content. How you arrange content in the layout and what the inspector offers for all content is described on the page [Layout](Editor_Layout.md#inspector).

Which elements are available depends on where you use the Content Editor. The image shows the dialog in the course element "Page". In Portfolio 2.0 the group "Knowledge" with the quiz is missing, in the form editor the dialog offers groups of its own ([Learning resource Form](index.md#form)).

![The Add content dialog with the content types by group, at the bottom Media Center and Import.](../assets/content_editor_content_types_v1_en.png){ class="shadow lightbox" title="Add content dialog in the course element Page · 2026.12.07" }


## Title {: #title}

For the element "Title" you select one of the predefined levels h1 to h6 under "Size" in the inspector.

Every title additionally receives an [anchor](Editor_Layout.md#anchors). It is used exclusively by the ["Table of contents"](#table_of_contents) element, which lists the titles and links them via their anchors. Outside the table of contents, the anchors cannot be addressed.

![Highlighted in the inspector of a title block the selection Size with the level h3, with which you set the size of the title](../assets/content_editor_content_title_v2_en.png){ class="shadow lightbox" title="Inspector of a title block in the course element Page · 2026.11.10" }

## Text {: #text}

With the element "Text" you insert formatted running text. The formatting bar offers, among other things, font style, alignment, font size, colours, lists, links and formulas. In the inspector you define under "Columns" in how many columns the text appears.

![The formatting bar of a selected text block offers font style, alignment, size, colours, lists, link and formula, the inspector sets the columns.](../assets/content_editor_content_text_v1_en.png){ class="shadow lightbox" title="Text block in the course element Page · 2026.12.07" }

## Table [:octicons-tag-16:{ title="from Release 13.0 (OO-3619)" }](https://track.frentix.com/issue/OO-3619){:target="_blank"} {: #table}

With the element "Table" you present content in rows and columns. In the inspector you define the number of rows and columns under "Row" and "Column" and under "Data grid" whether the table has a "Row header" or a "Column header". Under "Row style" you choose "Striped" or "Bordered", under "Color" the colour of the table. Above and below the table you can enter a table title and a table caption. The table is also available in the form editor.

![In the inspector of the selected table you set rows and columns, the header row or column, the row style and the color.](../assets/content_editor_content_table_v1_en.png){ class="shadow lightbox" title="Inspector of a table block in the course element Page · 2026.12.07" }

## Math formula [:octicons-tag-16:{ title="from Release 16.2.0 (OO-6070)" }](https://track.frentix.com/issue/OO-6070){:target="_blank"} {: #formula}

A special small editor is available for mathematical formulas.

![You enter the formula in the block, the formula keyboard below offers numbers, operators, symbols and Greek letters in its registers.](../assets/content_editor_content_math_v1_en.png){ class="shadow lightbox" title="Formula editor in the course element Page · 2026.12.07" }

This element does not exist in the form editor.

## Code example [:octicons-tag-16:{ title="from Release 18.2.0 (OO-7140)" }](https://track.frentix.com/issue/OO-7140){:target="_blank"} {: #code}

The block "Code example" shows text in a font with fixed spacing, numbered lines on request. This helps with technical learning content such as programming examples. In the inspector you select the programming language in the tab "Style" under "Code language", the preset is "Automatic". There you also switch on the "Line numbers" and limit the "Number of lines to display". Participants copy the code with "Copy to clipboard" to reuse it.

![A code block in Python with line numbers and syntax colours, at the top right the language and the symbol for copying the code.](../assets/content_editor_content_code_v1_en.png){ class="shadow lightbox" title="Code example in the course element Page · 2026.12.07" }

This element does not exist in the form editor.

## Citation [:octicons-tag-16:{ title="from Release 11.0 (OO-2300)" }](https://track.frentix.com/issue/OO-2300){:target="_blank"} {: #quote}

A citation automatically receives a predefined formatting. OpenOlat saves citations as reusable objects in the Media Center, just like audio and videos.

This element does not exist in the form editor.

[To the top of the page ^](#content_types)

---

!!! info "Group Media"

    In the [form editor](../../learningresources/Form_Editor/index.md), the group "Media" contains only the element "Image". In return, the dialog there offers the groups "Question type" and "Organisational" with the elements of a form as well as the group "Content" with the element "HTML text code".


## Image [:octicons-tag-16:{ title="from Release 11.0 (OO-2298)" }](https://track.frentix.com/issue/OO-2298){:target="_blank"} {: #image}

You embed any image from the Media Center or upload a new one. OpenOlat stores new images automatically in the Media Center. The image formats png, jpg, gif and svg are supported [:octicons-tag-16:{ title="svg from Release 20.3.0 (OO-9350)" }](https://track.frentix.com/issue/OO-9350){:target="_blank"}.

OpenOlat adds title, description, alternative text and tags of a newly uploaded image in the background with AI. Two settings are needed for this: the AI image descriptions are switched on for you, see [segment "AI settings"](../../personal_menu/Settings.md#tab_ai_settings) of your personal settings. And the AI feature "Image Description Generator" is switched on in the [AI module](../../../manual_admin/administration/External_Tools_AI.md) of the system administration: `Administration > External tools > AI module > Segment "AI features"`. More about this: [Generate metadata with AI](../Media_Center_Items.md#metadata_ai)

## Gallery [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7142)" }](https://track.frentix.com/issue/OO-7142){:target="_blank"} {: #gallery}

The gallery element shows several images as a slideshow to scroll through, in a grid (authors define the columns and rows) or with preview (one image large, the others as reduced preview images). You choose the appearance of the gallery in the inspector under "Type": "Slideshow", "Grid" or "Preview". You select the images from the Media Center and upload new images with "Add image".

![The same image series as a slideshow, as a preview with thumbnails and as a grid.](../assets/content_editor_content_galerie_v2_de.png){ class="shadow lightbox" title="Gallery in three display modes" }

## Image comparison [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7143)" }](https://track.frentix.com/issue/OO-7143){:target="_blank"} {: #image_comparison}

The image comparison places two images on top of each other. A slider cross-fades between them.

![Two image comparisons, the slider fades horizontally on the left and vertically on the right.](../assets/content_editor_content_compare_images_v2_de.png){ class="shadow lightbox" title="Image comparison on a page" }



## Audio [:octicons-tag-16:{ title="from Release 18.1.1 (OO-7366)" }](https://track.frentix.com/issue/OO-7366){:target="_blank"} {: #audio}

You record an audio directly in OpenOlat, upload it or select an existing audio.

![With Record audio or Add audio at the top you create a new audio, below it you select an existing audio from the Media Center.](../assets/content_editor_content_audio_v1_en.png){ class="shadow lightbox" title="Choose audio dialog in the course element Page · 2026.12.07" }

## Video [:octicons-tag-16:{ title="from Release 18.0 (OO-7001)" }](https://track.frentix.com/issue/OO-7001){:target="_blank"} {: #video}

In the block "Video" you also embed videos via URL.<br>
OpenOlat supports the video formats MP4 and m3u8 as well as the platforms YouTube, Vimeo, Panopto and nanoo.tv. You record new videos directly in OpenOlat.


## Document [:octicons-tag-16:{ title="from Release 14.0 (OO-3943)" }](https://track.frentix.com/issue/OO-3943){:target="_blank"} {: #document}

You upload documents in various formats, for example PDF or Word files, via drag-and-drop, select them from the Media Center or create them directly in specific formats. OpenOlat stores the media automatically in the Media Center.

You can also access the Media Center via the Inspector menu to add additional information to documents and define further sharing options. This allows a file that was initially intended for a single content block to be used for other purposes or edited by other OpenOlat users.

In addition, the "Share" section allows you to share newly created or uploaded documents directly.


![You drop the file into the field at the top, then enter title, tags, subjects, description and license and share the document under Share.](../assets/content_editor_content_document_upload_v1_en.png){ class="shadow lightbox" title="Add document dialog in the course element Page · 2026.12.07" }

## Diagram (draw.io) [:octicons-tag-16:{ title="from Release 18.1.0 (OO-7092)" }](https://track.frentix.com/issue/OO-7092){:target="_blank"} {: #diagram}

You load an existing diagram from the Media Center or create a new one directly with draw.io. If you edit the file as an individual, the editing takes place on the OpenOlat server, in collaboration mode on an external server. 

![Shape library, drawing area with a flow chart and style templates.](../assets/content_editor_content_drawio_v1_de.png){ class="shadow lightbox" title="draw.io editor" }

[To the top of the page ^](#content_types)

---

!!! info "Group Knowledge"

    This group is available only in the Content Editor of the course element "Page".

## Quiz [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7145)" }](https://track.frentix.com/issue/OO-7145){:target="_blank"} {: #quiz}

With the element "Quiz" you embed questions that OpenOlat evaluates immediately into a page. How you create questions and give learners AI feedback on free-text answers is described on the page [Quiz and AI feedback](Editor_Quiz.md).

[To the top of the page ^](#content_types)

---

## Separator {: #separator}

A separator is a line (visual design element) used to separate content.

## Table of contents {: #table_of_contents}

The "Table of contents" element makes long pages easy to navigate: it lists the titles of the page as clickable jump marks and takes you directly to the respective section with one click [:octicons-tag-16:{ title="from Release 21.0 (OO-9411)" }](https://track.frentix.com/issue/OO-9411){:target="_blank"}. It captures the titles that follow the table of contents on the page, up to the next title of the same or a higher level. This allows you to create a table of contents for the whole page or for a single chapter only. In the inspector, "Title sizes" defines which title levels (H1 to H5) appear in the list; H1 to H4 are selected by default. If the table of contents is displayed as an alert box, its title serves as the box title.

![The table of contents lists the following titles as jump marks, H1 to H4 are ticked in the inspector.](../assets/content_editor_content_toc_v1_en.png){ class="shadow lightbox" title="Table of contents on a page" }

You insert the element via "Add content" in the group "Other & design". When inserted, it carries the title "Contents", which you can overwrite in the Inspector.

If the table of contents stays empty, the hint "No titles found after this position" appears. The element is then placed below the titles it is meant to list, or the selected title sizes do not match the existing titles. Move it before the titles you want, or adjust the title sizes in the Inspector.

This element does not exist in the form editor.

## HTML text code {: #html}

The element "HTML text code" works similarly to the element "Text" and offers additional menus and options. You find it in the group "Other & design", in the form editor in the group "Content".

[To the top of the page ^](#content_types)

---


## Media Center [:octicons-tag-16:{ title="from Release 11.0 (OO-2299)" }](https://track.frentix.com/issue/OO-2299){:target="_blank"} {: #media_center}

In the Content Editor of the course element "Page" and of Portfolio 2.0, a separate button "Media Center" in the dialog "Add content" leads to your media. It is an additional way besides the elements of the group "Media": with it you access the files of your Media Center regardless of the type of media.

Click the button to open the files in your Media Center. Here you select a file, and OpenOlat inserts it as a content element at the place where you clicked "Add content". Via the menu "Add media file" you create new media or upload them.

![The open menu Add media file uploads a file or creates a video, audio, document, draw.io diagram, text or citation directly in the Media Center.](../assets/content_editor_content_media_center_v2_en.png){ class="shadow lightbox" title="Add media file menu in the Media Center dialog · 2026.12.07" }

[Media Center (User tools) >](../../personal_menu/Media_Center.md)<br>
[Detailed information about the Media Center (Basic concept) >](../Media_Center_Concept/index.md)

[To the top of the page ^](#content_types)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Import >](Editor_Import.md)<br>
[Content Editor >](index.md)<br>
[Layout >](Editor_Layout.md)<br>
[The form editor >](../../learningresources/Form_Editor/index.md)<br>
[External tools: AI module >](../../../manual_admin/administration/External_Tools_AI.md)<br>
[Personal Configuration: Settings >](../../personal_menu/Settings.md)<br>
[Information and settings for items in the Media Center >](../Media_Center_Items.md)<br>
[Quiz and AI feedback >](Editor_Quiz.md)<br>
[User tools: Media Center >](../../personal_menu/Media_Center.md)<br>
[Media Center Concept >](../Media_Center_Concept/index.md)

**Further reading**<br>
[Working with tables >](../Table_Concept.md)<br>
[Math formula >](../Math_formula.md)

[To the top of the page ^](#content_types)
