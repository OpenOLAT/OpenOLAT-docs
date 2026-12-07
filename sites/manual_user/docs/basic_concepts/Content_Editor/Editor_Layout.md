# Layout [:octicons-tag-16:{ title="from Release 17.1.0 (OO-6199)" }](https://track.frentix.com/issue/OO-6199){:target="_blank"} {: #content_editor_layout}

Before you can insert content on an empty page in the Content Editor, you add a layout with "Add a new layout". The layout serves as a grid: it divides the page into areas into which you insert the content elements. You find the button "Add a new layout" in edit mode at the bottom of the Content Editor.

Who uses the Content Editor depends on where it is used: in the course element "Page" the owners of the course and authorised coaches, in the learning resource "Form" its owners, in Portfolio 2.0 the owners of the binder. What the Content Editor is, where you open it and how you switch on edit mode is described on the page [Content Editor](index.md#content_editor_use).

After clicking "Add a new layout", you choose a layout template. The templates arrange the areas differently, for example "1 column", "2 columns" or "1 row on top, 3 columns below". For a page with two columns, choose "2 columns". You can also combine several layouts on one page.

If necessary, the layout can be changed later at any time. To do this, click on the gear icon (Edit settings) of the layout. It opens the inspector, the settings window of the Content Editor. Select a different template there in the tab "Layout".

![In the tab Layout of the inspector you choose a different layout template, the current template with two columns is highlighted in colour.](../assets/content_editor_layout_inspector_v1_en.png){ class="shadow lightbox" title="Inspector of a layout in the course element Page · 2026.12.07" }

If several layouts exist, you can change the order of the layouts. Use the arrows to move an entire layout.

![With the framed arrows on the right of the bar of a layout you move the whole layout with its content up or down.](../assets/content_editor_layout_move_v2_en.png){ class="shadow lightbox" title="Layouts of a page in edit mode · 2026.12.07" }

## Deleting a layout [:octicons-tag-16:{ title="from Release 21.0 (OO-9407)" }](https://track.frentix.com/issue/OO-9407){:target="_blank"} {: #delete_layout}

Every layout on a page can be deleted via the layout's three-dot menu and "Delete", including the first one. When deleting, you decide what happens to the content: "Delete everything" removes the layout together with its content, "Only delete the layout and move the content" moves the content to the layout above, or for the topmost layout to the layout below. If it is the only layout of the page, the dialog offers only "Delete everything" and points out that the layout and all its content will be deleted; the page then automatically receives an empty default layout again. If only a single empty layout is left, the "Delete" action is disabled.

[To the top of the page ^](#content_editor_layout)

---

## Organizing content in the layout {: #organize_content}

### Areas and content elements {: #content_blocks}

Every layout consists of areas: the template "3 columns", for example, has three areas side by side. Into each area you insert one or more content elements, for example a title, a text and an image. This manual also calls a content element a block, for example image block.

### Adding, positioning and configuring content in an area {: #add_content}

With "Add content" you insert content and media into an area. The link appears in every area of a layout, so you can insert the content exactly where it belongs.

![The Add content link in every area of the layout, the arrow points to the area on the right.](../assets/content_editor_add_content_page_v5_en.png){ class="shadow lightbox" title="Areas of a layout in the Content Editor" }

The "Add content" dialog lists the available content types in groups, in the course element "Page" in the groups "Text", "Media", "Knowledge" and "Other & design". In Portfolio 2.0 the group "Knowledge" is missing, the form editor offers groups of its own ([Learning resource Form](index.md#form)). In the course element "Page" and in Portfolio 2.0, two buttons at the bottom lead directly to the [Media Center](Editor_Add_Content.md#media_center) and to the [import](Editor_Import.md#import_position).

When you hover over a block with the mouse in edit mode, that block is highlighted [:octicons-tag-16:{ title="from Release 20.2.0 (OO-8966)" }](https://track.frentix.com/issue/OO-8966){:target="_blank"}. This helps you tell blocks apart when several similar elements follow one another.

If you click on a piece of content, a pop-up window appears in which you set its properties: the ["Inspector"](#inspector).

You can also show or hide the Inspector pop-up using the gear icon next to the content.

![The highlighted gear in the toolbar opens the highlighted inspector of the image block, in which you set the properties of the image via the tabs Style, Title, Display, Media and Layout](../assets/content_editor_inspector_v2_en.png){ class="shadow lightbox" title="Inspector of an image block in the course element Page · 2026.11.10" }

**Menus**

The toolbar of a selected block comprises four icons: the gear for the Inspector, an icon to duplicate, a three-dot menu and an arrow cross ("Drag content"). The three-dot menu lets you add further content elements before or after the element, duplicate the element, and delete it. The arrow cross lets you drag and drop the selected element to a different position, into a different area, or into a different layout.

A block can be copied with the "Duplicate" action, both as a short action on the block itself and via the three-dot menu [:octicons-tag-16:{ title="from Release 20.1.0 (OO-7709)" }](https://track.frentix.com/issue/OO-7709){:target="_blank"}.

![Highlighted toolbar above a selected image block with the four icons gear, Duplicate, three-dot menu and arrow cross, with which you configure, copy, extend or move the block](../assets/content_editor_content_move_v2_en.png){ class="shadow lightbox" title="Toolbar of a content block in the course element Page · 2026.11.10" }

[To the top of the page ^](#content_editor_layout)

---


## Formatting layouts and content elements: the Inspector [:octicons-tag-16:{ title="from Release 17.1.0 (OO-6198)" }](https://track.frentix.com/issue/OO-6198){:target="_blank"} {: #inspector}

The inspector is the settings window of the Content Editor. It opens when you click a content element or the gear icon of a layout. Here you define how layouts and content elements appear.

### Spacing {: #spacing}

Consistent spacing makes a page easy to read. How much space a content element leaves around itself is defined in its inspector in the tab "Layout" under "Spacing" [:octicons-tag-16:{ title="from Release 18.2.0 (OO-7505)" }](https://track.frentix.com/issue/OO-7505){:target="_blank"}. You can choose:

* Default (the predefined spacing)
* No spacing
* S (small)
* M (medium)
* L (large)
* XL (extra large)
* Custom (spacing "Top", "Right", "Bottom" and "Left" individually)

For a whole layout in the course element "Page" and in Portfolio 2.0, switch on the option "Show spacing between content blocks" in the inspector of the layout in the tab "Style". The content elements of this layout then receive spacing between each other.

=== "S (small spacing)"

    ![Image, text and form elements sit close together. Example page with the spacing S.](../assets/content_editor_layout_spacing_small.jpg){ class="shadow lightbox" title="small spacing" }


=== "M (medium spacing)"

    ![Visible spacing between image, text and form elements. Same example page with the spacing M.](../assets/content_editor_layout_spacing_medium.jpg){ class="shadow lightbox" title="medium spacing" }


=== "XL (extra large spacing)"

    ![Image, text and form elements are set far apart. Same example page with the spacing XL.](../assets/content_editor_layout_spacing_extra-large.jpg){ class="shadow lightbox" title="extra large spacing" }


### Background {: #background}

In the course element "Page" and in Portfolio 2.0 you define the background of a layout in its inspector in the tab "Style" under "Background" [:octicons-tag-16:{ title="from Release 18.2.5 (OO-7641)" }](https://track.frentix.com/issue/OO-7641){:target="_blank"}. Besides "None", a predefined colour list is available, letting you set individual layouts apart visually.


### Alert box {: #alert_box}

Layouts and various content elements, for example text, image, code example or table of contents, can be displayed as a formatted alert box [:octicons-tag-16:{ title="from Release 18.2.3 (OO-7138)" }](https://track.frentix.com/issue/OO-7138){:target="_blank"}. You switch it on in the inspector in the tab "Style" with the toggle "Alert box". When a predefined type is selected, the box highlights information with the matching colour and the matching icon. The types "Note", "Info", "Tip", "Important", "Warning", "Error" and "Success" are available. With the type "Custom" you design the colour and icon of the box yourself. In the field "Title" you give the box a heading, "With icon" shows the icon, and "Collapsible" makes the box collapsible.

![In the tab Style you switch on the alert box and set type, title, icon and whether it is collapsible, here a box of the type Tip.](../assets/content_editor_box_inspector_v2_en.png){ class="shadow lightbox" title="Style tab in the inspector of a layout · 2026.12.07" }

Example:

![Two finished alert boxes with icon, title and coloured frame in the text of a page.](../assets/content_editor_box_v1_de.png){ class="shadow lightbox" title="Alert boxes on a page" }

[To the top of the page ^](#content_editor_layout)

---

## Anchors [:octicons-tag-16:{ title="from Release 21.0 (OO-9411)" }](https://track.frentix.com/issue/OO-9411){:target="_blank"} {: #anchors}

To let readers jump directly to a section, start the section with a "Title" element from the group "Text" in the dialog "Add content". OpenOlat automatically gives every title element an anchor, that is a jump target. Other content types do not receive an anchor.

OpenOlat sets the anchors itself, they do not appear on the page and cannot be copied individually. They are used by the ["Table of contents"](Editor_Add_Content.md#table_of_contents) element, which lists the titles of the page and links them via these anchors as jump marks. The more title elements structure a page, the more useful the table of contents becomes.<br>
[To the table of contents >](Editor_Add_Content.md#table_of_contents)

[To the top of the page ^](#content_editor_layout)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Content Editor >](index.md)<br>
[Add content >](Editor_Add_Content.md)<br>
[Import >](Editor_Import.md)

**Further reading**<br>
[Quiz and AI feedback >](Editor_Quiz.md)<br>
[Accessibility: Basic principles >](../Accessibility_Principals.md)

[To the top of the page ^](#content_editor_layout)
