# Import [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9290)" }](https://track.frentix.com/issue/OO-9290){:target="_blank"} {: #markdown}

You import Markdown files and Word documents directly into the Content Editor. This way you take over content from external tools, text files or AI applications without reformatting it by hand. OpenOlat automatically converts the content into content elements of the page, such as title, text and table. The import is offered by the course element ["Page"](../../learningresources/Course_Element_Page.md) and by the entries of a [binder](../../area_modules/My_portfolio_binders.md) in Portfolio 2.0, not by the learning resource "Form". Without importing, you build up a page piece by piece with ["Add content"](Editor_Add_Content.md). Where you open the Content Editor and who uses it is described on the page [Content Editor](index.md).

Markdown is a widely used text format that many tools and AI applications output. Headings, lists and tables are recorded in it as simple characters, so the structure of a text is preserved during import. If you have an AI application write the content, give it the [prompt for AI applications](#import_ai_prompt) as well.

To import, click the button "Import" at the bottom of the Content Editor.

![The Import button marked in turquoise at the bottom edge of the Content Editor.](../assets/content_editor_import_button_v1_en.png){ class="shadow lightbox" title="Import button in the Content Editor" }

In the dialog "Import" you choose between two modes:

![The modes Upload file and Paste text, a selected markdown file, highlighted the switches Add AI-generated quiz and Generate image metadata with AI](../assets/content_editor_import_dialog_v3_en.png){ class="shadow lightbox" title="Import dialog in the Content Editor · 2026.12.23" }

**A) Upload file:** The following are supported:

* Markdown files (.md, .markdown, .txt)
* ZIP archives (A ZIP archive must contain exactly one markdown file and can additionally include the image files that the markdown file refers to with a path inside the archive.)
* Word documents (.docx) [:octicons-tag-16:{ title="Word import from Release 21.0 (OO-9415)" }](https://track.frentix.com/issue/OO-9415){:target="_blank"}.

You can see how large the file may be in the dialog below the field "File": the "Maximum file size for upload" is shown there.

**B) Paste text:** You paste Markdown-formatted text directly into the input field, for example from the clipboard. This mode does not support local image paths: the import puts the alternative text in their place and reports them as a warning.

Below, depending on the configuration of the AI module in the system administration, the switches "Add AI-generated quiz" and "Generate image metadata with AI" appear. What they do is described in the sections [Generate AI questions on import](#import_ai_quiz) and [Images during import](#import_images).

!!! info "Importing Word documents"
    OpenOlat automatically converts Word documents to Markdown during import. After that, they are processed in the same way as Markdown files. Formatting such as superscript, subscript, underlined and highlighted text is preserved, as are tables and embedded images. When uploading a .docx file, OpenOlat points out that not all Word features are imported and that the conversion of images may not be complete. Therefore, please review the imported content carefully.

## Conversion of the elements {: #import_conversion}

During import, OpenOlat converts the markdown elements into content elements of the Content Editor as follows:

| Markdown element | Content element in the Content Editor |
|------------------|-----------------------------|
| Heading (level 1 to 6, `#` to `######`) | [Title](Editor_Add_Content.md#title) in the corresponding size (H1 to H6), as plain text without formatting and links |
| Paragraph | [Text](Editor_Add_Content.md#text) |
| Horizontal rule (`---`) | [Separator](Editor_Add_Content.md#separator) |
| Code block | [Code example](Editor_Add_Content.md#code) (with detected programming language) |
| Blockquote `>` | Text with [alert box](Editor_Layout.md#alert_box) without an icon |
| Admonition (box for notes), e.g. `> [!WARNING]` from GitHub or `!!! info "Title"` from MkDocs | Text with alert box of the matching type |
| List (bulleted or numbered) | Text with list |
| Table | [Table](Editor_Add_Content.md#table) with plain text in the cells: bold, italics and links are lost, for an image only the alternative text remains |
| Table whose first row or first column is entirely bold | Table with "Row header" or "Column header" |
| Image that stands alone in its own paragraph | [Image](Editor_Add_Content.md#image) (stored in the [Media Center](Editor_Add_Content.md#media_center)) |
| Image width in pixels directly after the image, e.g. `{width=300}` | Image in a size step instead of exact pixels, see [Images during import](#import_images) |
| Formula between two lines that contain only `$$` | [Math formula](Editor_Add_Content.md#formula) |
| Formula with a single `$` in running text | Text, the formula appears as raw text |
| Inline formatting `<sup>`, `<sub>`, `<u>`, `<mark>` or `==text==` | Text with preserved formatting [:octicons-tag-16:{ title="from Release 21.0 (OO-9400)" }](https://track.frentix.com/issue/OO-9400){:target="_blank"} |
| Block with details about the file (YAML front matter) at the very top, between two `---` lines | Detected and removed, the page starts directly with the content [:octicons-tag-16:{ title="from Release 21.0 (OO-9402)" }](https://track.frentix.com/issue/OO-9402){:target="_blank"} |

The title size also determines which imported titles the ["Table of contents"](Editor_Add_Content.md#table_of_contents) element links as jump marks: H1 to H4 by default.

!!! note "Markdown extensions"
    The import also takes over strikethrough text (`~~text~~`) and task lists (`- [ ]`). With footnotes (`[^1]`), the footnote text is lost during the import without a warning, only the marker `[^1]` remains. Write the content into the text before the import and delete the marker.

    **Admonitions** receive an alert box with a matching icon in OpenOlat. The common types are NOTE, TIP, IMPORTANT, WARNING, CAUTION, INFO, SUCCESS and ERROR. The import also recognises further types such as ABSTRACT, HINT, QUESTION or DANGER, in both the GitHub and the MkDocs notation. You define the title of the box as follows:

    * Without a title, the default label of the type appears.
    * Your own title: `> [!TIP|Title]` (GitHub) or `!!! tip "Title"` (MkDocs)
    * Box without a title line: `> [!TIP|]` (GitHub) or `!!! tip ""` (MkDocs)

    **HTML** in running text only works with the tags `<u>`, `<sup>`, `<sub>` and `<mark>`, other tags appear as text. The import leaves out whole HTML blocks, which start for example with `<div>` or `<table>`, for security reasons and reports them as a warning.

## Prompt for AI applications {: #import_ai_prompt}

With this prompt, an AI application writes its result in the Markdown that the import knows. This way titles, tables, formulas, alert boxes and images arrive on your page as content elements. Copy the prompt with the icon at the top right of the block and paste it at the end of your own request to the AI.

``` { .text .oo-wrap }
Format your result as one Markdown file that I will import into the content editor of OpenOlat. The importer reads CommonMark with a few extensions and turns each Markdown block into its own content element, so use only the syntax described here and nothing else. Headings from # to ###### become title elements of the same level; write them as plain text, because bold, italics or links inside a heading are dropped. Normal paragraphs become text elements, and consecutive paragraphs are combined into one text element. Inside text you can use **bold**, *italic*, ~~strikethrough~~, ==highlight==, `inline code`, links written as [text](https://...) (only http, https and mailto links are kept), bare URLs (they become links automatically), and hard line breaks. Do not use footnotes ([^1]), because their text is lost during the import; put the note into the running text instead. The only HTML allowed is the inline tags <u>, <sup>, <sub> and <mark>; HTML blocks are removed completely and any other inline tag appears as literal text, so do not use HTML for anything else. Bullet lists, numbered lists, nested lists and task lists (- [ ] and - [x]) are supported and each list becomes a text element. A line containing only --- becomes a spacer element, but do not start the file with ---, because a block at the very top between two --- lines is read as YAML front matter and ignored. Tables use GitHub syntax with a header row and a |---| separator row. Table cells hold plain text only, and any formatting, links or images inside a cell are lost. To mark the first row as a header row, make every non-empty cell of that row bold; to mark the first column as a header column, make every non-empty cell of that column bold. Code goes into fenced code blocks with three backticks and a language name, which become code elements with syntax highlighting; recognised names are bash, sh, shell, c, cpp, csharp, css, go, java, javascript, json, kotlin, lua, markdown, objectivec, perl, php, python, r, ruby, rust, scss, sql, swift, typescript, vbnet, wasm, xml, html, yaml and text, and any other name falls back to automatic detection. Use code blocks only for real code, such as program code, commands or configuration files, and never as a frame for normal text; for notes, hints, summaries or other highlighted text use a callout box as described below. Mermaid or other diagram code is shown as code, not drawn, so deliver diagrams as images instead. Mathematical formulas are written in LaTeX as display blocks, with $$ alone on the line before and $$ alone on the line after; each block becomes a formula element. Inline math with single $ signs is not supported and stays visible as raw text, so put every formula in its own $$ block. Callout boxes are blockquotes whose first line is a type marker, for example "> [!WARNING]" followed by "> " lines of content. The available types are NOTE, TIP, IMPORTANT, WARNING, CAUTION, ERROR, INFO and SUCCESS. Each box gets an icon and a default title in the user's language. You can set your own title with "> [!TIP|Your title]" or remove the title with "> [!TIP|]". The MkDocs form also works: a line like !!! warning "Your title" followed by content lines indented by four spaces. A blockquote without a type marker becomes a neutral note box without an icon. Inside a box, use text formatting and lists, but no images. Each image must stand alone in its own paragraph, with an empty line before and after it, written as ![alternative text](source "optional title"). Only then is the image imported into the media center as an image element. An image inside a sentence, a list, a table or a callout box is not imported. Always write a meaningful alternative text, because it becomes the alternative text of the image in OpenOlat; the optional title becomes the media title. Supported formats are PNG, JPEG, GIF and SVG, up to 50 MB per image. SVG is a good choice for diagrams, charts and schematic drawings that you create yourself. You can set the display size by adding a width in pixels directly after the image, for example ![Diagram](images/flow.svg){width=300}. A width up to about 210 px becomes small, up to about 330 px medium, up to about 485 px large, and anything wider fills the full column; without a width the image keeps the default size. There are three ways to give the image source. First, an absolute https URL; OpenOlat downloads the image, but the administrator can restrict which domains are allowed. Second, a base64 data URI such as data:image/png;base64,... or data:image/svg+xml;base64,..., which keeps everything inside the one Markdown file. Third, a relative path such as images/flow.svg. Relative paths only work when the Markdown file and the image files are uploaded together as one ZIP archive that contains exactly one .md file, with the paths relative to that .md file and never pointing outside the archive with ../. Relative paths do not work when the Markdown is pasted as text or uploaded as a single .md file. All imported elements are placed in a single-column layout, so do not try to build columns, tabs, collapsible sections, embedded videos, iframes or other layouts; those can be added later in the editor. Return the complete Markdown as raw text in one code block. If you use relative image paths, also deliver each image file with its exact path, so that I can pack the .md file and the images into one ZIP archive.
```

The language of the AI's answer follows your request, not the English prompt. It is best to name the language you want in the request.

Copy the content of the code block from the AI's answer and paste it in the dialog "Import" in the mode "Paste text".

If the AI delivers images as separate files with relative paths such as `images/flow.svg`, save the content of the code block as a file with the extension `.md`. Pack this file and the images with the same folders into a ZIP archive and upload it in the mode "Upload file".

## Images during import {: #import_images}

Put each image in its own paragraph, with an empty line before and after it. Only then does it become the content element "Image" and appear in the [Media Center](Editor_Add_Content.md#media_center) after the import. An image in running text, in a list, a table or an alert box does not end up in the Media Center. If you import the same image several times, it is still stored only once in the Media Center.

The image formats PNG, JPEG, GIF and SVG are supported, up to 50 MB per image. The import takes over images from three sources:

* **Absolute URL**, e.g. `https://www.example.com/flow.png`: OpenOlat downloads the image during import. The administration can enable individual domains for this, see [segment "Media server"](../../../manual_admin/administration/Login_Security.md#tab_mediaserver). The import then reports an image from another domain as a warning. Include it as a file in a ZIP archive instead.
* **Relative path**, e.g. `images/flow.svg`: Upload the markdown file and the images together as a ZIP archive. In it, the images are in the same folder as the markdown file or in a subfolder. If you upload the markdown file alone, the import reports "Image not found" and puts the alternative text in place of the image.
* **Data URI**, e.g. `data:image/svg+xml;base64,…`: The image is contained directly in the markdown as a character string and is therefore also imported in the mode "Paste text". The character string must be Base64-encoded, also for SVG. It counts towards the maximum length of the pasted text (default: 60000 characters). This is enough for an image of just under 45 KB. Include larger images as files in a ZIP archive.

OpenOlat takes over the alternative text of a newly stored image as the alternative text in the Media Center, and the optional title in quotation marks as the title of the medium: `![Alternative text](https://www.example.com/flow.png "Title")`.

With a width in pixels directly after the image, e.g. `![Alternative text](https://www.example.com/flow.png){width=300}`, you choose the "Image size" on the page:

| Width in the markdown | Image size |
|------------------|-------------------------|
| up to approx. 210 px | "Small" |
| up to approx. 330 px | "Medium" |
| up to approx. 485 px | "Large" |
| above that | "Fill the full width" |

Only the width counts, the import ignores a height (`height`).

With the switch "Generate image metadata with AI" in the dialog "Import", OpenOlat generates title, description, alternative text and tags for the imported images in the background with AI [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9356)" }](https://track.frentix.com/issue/OO-9356){:target="_blank"}. These details replace the alternative text and the title from the markdown. For this, OpenOlat transmits a reduced version of each image to the AI service. If you do not want this, turn the switch off before the import. The switch appears if the AI feature "Image Description Generator" is switched on in the [AI module](../../../manual_admin/administration/External_Tools_AI.md) of the system administration: `Administration > External tools > AI module > Segment "AI features"`.

When the dialog opens, the switch matches your choice in the [segment "AI settings"](../../personal_menu/Settings.md#tab_ai_settings). If you have not chosen anything there, the default of the administration applies. A change in the dialog only applies to this import.<br>
[Details on metadata with AI >](../Media_Center_Items.md#metadata_ai)

## Importing at a specific position {: #import_position}

The "Import" button is additionally available in the dialog "Add content" [:octicons-tag-16:{ title="from Release 21.0 (OO-9423)" }](https://track.frentix.com/issue/OO-9423){:target="_blank"}. Via this dialog, the import inserts the content exactly where you are working: in the respective area of the layout, or before or after the content element from which you opened the dialog. Via the button at the bottom of the Content Editor, the content ends up at the end of the page.

![The marked Import button in the Add content dialog.](../assets/content_editor_import_add_content_v1_en.png){ class="shadow lightbox" title="Add content dialog" }


## Generate AI questions on import [:octicons-tag-16:{ title="from Release 21.0 (OO-9497)" }](https://track.frentix.com/issue/OO-9497){:target="_blank"} {: #import_ai_quiz}

If the AI feature "Essay Question Generator" is configured in the [AI module](../../../manual_admin/administration/External_Tools_AI.md) of the system administration, the dialog "Import" additionally shows the switch "Add AI-generated quiz". It is switched on when the dialog opens. The AI then generates the questions from the imported text, the source text: the text your learners work through. OpenOlat inserts the questions as a [quiz element](Editor_Quiz.md#quiz) directly after the imported content. If you do not want questions to be generated, turn the switch off before the import. Via the "MC question" (multiple-choice questions) and "Essay question with AI correction" (essay questions) fields you define how many questions of each type are generated: two each are preset, up to five per type are possible. One of the two fields may be set to 0, the dialog does not accept 0 in both. The multiple-choice questions are only created if the AI feature "MC Question Generator" is configured as well. For the switch, the "Essay Question Generator" is enough. For learners to receive AI feedback on the essay questions, the AI feature "Essay Grading" is needed as well. All three AI features are located under: `Administration > External tools > AI module > Segment "AI features"`.

Three further fields steer which questions are created. Under "Bloom levels" you choose which cognitive levels the questions should cover: "Remember", "Understand", "Apply", "Analyse", "Evaluate" and "Create"; "Understand" and "Apply" are preselected. The "Target difficulty" ranges from "1 - Very easy (Quiz mode)", where a short answer is enough, to "5 - Very hard", "1 - Very easy (Quiz mode)" is preselected; with "No preference" OpenOlat chooses the difficulty at random per question. In the "Learning objectives (optional)" field you enter one learning objective per line to focus the questions in terms of content.

![Switch Add AI-generated quiz switched on, highlighted the fields from MC question to Learning objectives with their presets](../assets/content_editor_import_ai_quiz_v3_en.png){ class="shadow lightbox" title="Import dialog with AI-generated quiz · 2026.12.23" }

How long the imported source text for question generation may be is set by the system administration in the [AI module](../../../manual_admin/administration/External_Tools_AI.md#ai_function_limits), 60000 characters by default. Each of the two AI features has its own maximum length there; if "MC Question Generator" and "Essay Question Generator" are both active, the smaller one applies. If the text is longer, the dialog states the permitted number of characters and imports nothing until you have shortened the text. This maximum length also applies if you switch off "Add AI-generated quiz".

Generation runs in the background and can take a minute. Until then, a quiz element with the title "Please wait, quiz questions are being generated by AI." stands at this position; after that, the questions appear in it. Check the generated questions for correctness afterwards. The import generates AI questions only in the course element "Page", not in the entries of a binder in Portfolio 2.0.

[To the top of the page ^](#markdown)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "Page" >](../../learningresources/Course_Element_Page.md)<br>
[My binders >](../../area_modules/My_portfolio_binders.md)<br>
[Add content >](Editor_Add_Content.md)<br>
[Content Editor >](index.md)<br>
[Layout >](Editor_Layout.md)<br>
[Security >](../../../manual_admin/administration/Login_Security.md)<br>
[External tools: AI module >](../../../manual_admin/administration/External_Tools_AI.md)<br>
[Personal Configuration: Settings >](../../personal_menu/Settings.md)<br>
[Information and settings for items in the Media Center >](../Media_Center_Items.md)<br>
[Quiz and AI feedback >](Editor_Quiz.md)

**Further reading**<br>
[Media Center Concept >](../Media_Center_Concept/index.md)

[To the top of the page ^](#markdown)
