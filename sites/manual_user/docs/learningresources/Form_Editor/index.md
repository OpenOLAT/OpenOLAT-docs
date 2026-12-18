# The form editor {: #editor}

## Calling up the editor {: #open_editor}

In the form editor you create and edit a form learning resource. You open the form editor as owner of the form learning resource, as learning resource manager or as administrator. The following three ways lead into the editor.

<h3> Option 1: Create a new form in the authoring area</h3>

For a new form learning resource, open the menu "Create" in the authoring area and select "Form":

`Authoring > Create > Form`

![Menu Create expanded, highlighted are the button Create and the entry Form below Course, Course from template and Test, followed by Resource folder and the other learning resource types](../assets/form_open_editor1_v2_en.png){ class="shadow lightbox" title="Menu Create in the authoring area · 2026.10.21" }

Enter a title and click "Create". OpenOlat then opens the settings of the new form learning resource. You switch to the form editor via `Form > Administration > Form editor`.

<h3> Option 2: Open an existing form in the authoring area</h3>

You find an existing form learning resource in the list of the authoring area, for example with the filter "Type" above the list and the entry "Form".

![Filter Type expanded, highlighted are the filter Type, the ticked entry Form and the button Apply](../assets/form_open_editor2_v1_en.png){ class="shadow lightbox" title="Tab Search form in the authoring area · 2026.10.21" }

In the search result, click on the 3 dots at the end of the line and select the entry "Form editor" in the menu.

`Authoring > Search for form learning resource > Menu under the 3 dots > Form editor`


<h3> Option 3: Select or create a form in a course element</h3>

In a course, you integrate a form learning resource via the course element "Form". Insert the course element in the course editor. As long as no form is selected, the tab "Form" offers three buttons: with "Select" you integrate an existing form learning resource from the authoring area, with "Create" you create a new one, and with "Import" you load one from a file. How the dialog "Select form" sorts the forms is described under [Selecting a learning resource](../General_Configuration_of_Course_Elements.md#select_learning_resource).

`Course > Administration > Course editor > Insert course elements > Form > Tab "Form"`

![Course element Form still without a form: in the tab Form, Select, Create and Import lead to the form, on the left in the course menu the new course element](../assets/form_open_editor3_v3_en.png){ class="shadow lightbox" title="Tab Form of a course element in the course editor · 2026.12.17" }

Once a form is integrated, the button "Edit learning resource" in the tab "Form" opens the form learning resource in the view for filling it out. Owners of the form learning resource, learning resource managers and administrators see the button. In the opened form learning resource, select the entry "Form editor" in the menu "Administration": `Form > Administration > Form editor`. For the [course element "Survey"](../Course_Element_Survey.md), you find the button in the tab "Survey".

You recognise the open form editor by the hatched header, the toolbar with "Administration" and "[Question rules](../Form_Question_Rules.md)" below the bread-crumb navigation. The hatching shows that you are editing the form. The course editor, the test editor and the editor of a CP learning content carry the same marking. [:octicons-tag-16:{ title="from Release 21.1 (OO-9789)" }](https://track.frentix.com/issue/OO-9789){:target="_blank"}

!!! tip "Tip"

    A form learning resource can be used in very different ways. Consider its later use already in the title, for example with a suitable abbreviation at the beginning. This way you find the form faster later and assign it more easily.

[To the top of the page ^](#editor)

---

## Creating a form learning resource {: #create}

A new form already contains a layout with one column. You can insert the first content elements there directly. You add further layouts with the button "Add a new layout". [:octicons-tag-16:{ title="from Release 20.2 (OO-9019)" }](https://track.frentix.com/issue/OO-9019)

![New form in the form editor with the default one-column layout, the entry Form editor in the breadcrumb navigation and the button Add a new layout highlighted](../assets/form_edit_new_layout_v2_en.png){ class="shadow lightbox" title="Form editor · 2026.09.28" }

---

### Insert layout {: #insert_layout}

A form is structured in layouts that reflect the page structure.

A layout is a superordinate block that structures the content in columns and rows. You insert any number of content elements into each column and row.

You add a further layout with the button "Add a new layout". The following layout templates are available:

![Nine layout templates with one to three columns and rows in various combinations](../assets/form_layoutblock_template_V1.jpg){ class="shadow lightbox" title="Layout templates in the form editor" }

[To the top of the page ^](#editor)

---

### Edit layout {: #edit_layout}

You define the settings of a layout in the inspector, a window that opens for the marked layout or content element. To do so, select the layout and click the gear icon :material-cog: at the top right of the selection frame.

The icons next to it duplicate, delete or move the layout.

![Gear icon on the layout highlighted, the inspector with the tabs Layout, Name and Style offers nine layout templates to choose from](../assets/form_layout_inspector_v2_en.png){ class="shadow lightbox" title="Inspector of a layout in the form editor · 2026.10.21" }


!!! info "Can I change an already existing layout?"

    Yes. If you select a layout template with fewer columns in the inspector, OpenOlat moves the content elements of the dropped columns into the last remaining column. If you delete a layout with content, OpenOlat asks in the dialog "Delete layout" whether you delete the content as well ("Delete everything") or move it to the layout above ("Only delete the layout and move the content"). For the first layout, the content moves to the layout below.


[To the top of the page ^](#editor)

---

### Insert content elements {: #insert_content_element}

Each area of a layout has its own button "Add content". The new content element appears in the area in which you click the button. An area holds any number of content elements.

![Layout with three areas that already contain a title, text and questions, the button Add content highlighted in each area](../assets/form_content_add_v2_en.png){ class="shadow lightbox" title="Layout with three areas in the form editor · 2026.10.21" }


[To the top of the page ^](#editor)

---

### Available content elements {: #content_elements}

The dialog "Add content" arranges the content elements in the groups Text, Question types, Organisational, Media and Other & design.

![Content elements in the groups Text, Question types, Organisational, Media and Other & design, the groups only a form offers framed](../assets/form_content_types_v3_en.png){ class="shadow lightbox" title="Dialog Add content in the form editor · 2026.12.07" }

What the individual content elements can do and how you configure them is described on the page [Form elements](../Form_Elements/index.md).

[To the top of the page ^](#editor)

---

### Edit content elements {: #edit_content_element}

As with the layout, you define the settings of a content element in the inspector. On larger screens, it opens to the right of the selected content element. The gear icon :material-cog: shows and hides it.

You can move the inspector by its title bar. If you select another content element, it jumps back to its initial position.

![Inspector of a text element to the right of the block, in the tab Style the selection Columns and the switch Alert box](../assets/form_content_inspector_v2_en.png){ class="shadow lightbox" title="Inspector of a text element · 2026.10.21" }

Which options the inspector shows depends on the content element.

**Example inspector for the title, "Style" tab**

Here you can select a predefined font size for the title.

![Drop-down Size with the value h3 for the font size of the title](../assets/form_content_title_style_v2_en.png){ class="shadow lightbox" title="Inspector of a title, tab Style · 2026.10.21" }

**Example inspector for the title, "Layout" tab**

Here you select under "Spacing" how much room the content element keeps to its neighbours, comparable to an empty frame around the content element.

![Drop-down Spacing with Default, No spacing, S to XL and Custom](../assets/form_content_title_layout_v2_en.png){ class="shadow lightbox" title="Inspector of a title, tab Layout · 2026.10.21" }


[To the top of the page ^](#editor)

---

### Move content elements {: #move_content_element}

When you select a content element, some icons appear at the top left, among them a double cross. Use the double cross to drag the content element with the mouse button held down to another place in the layout, also into another area.

![Double cross in the toolbar above the selected text element highlighted](../assets/form_content_move_v2_en.png){ class="shadow lightbox" title="Selected content element in the form editor · 2026.10.21" }


[To the top of the page ^](#editor)

---

## Configure Form {: #config}

You define settings for the form learning resource as a whole, such as title, description or sharing, in the settings of the learning resource. The menu "Administration" in the toolbar of the form editor leads there:<br>
`Form > Administration > Settings`

![Menu Administration in the form editor expanded, the entry Settings highlighted, below it the entry Form editor](../assets/form_config_v2_en.png){ class="shadow lightbox" title="Menu Administration in the form editor · 2026.09.28" }

In the same menu, the entry "Form editor" opens the editor again at any time: `Form > Administration > Form editor`. What this entry is called for other learning resources is described under [Editor entry](../Detailed_View_of_Learning_Resources.md#editor_entry). [:octicons-tag-16:{ title="from Release 21.1 (OO-9780)" }](https://track.frentix.com/issue/OO-9780){:target="_blank"}

As with other learning resources, the settings are organised in tabs, among others:

* Tab "Metadata", for example title, reference and license
* Tab "Info", for example cover image, description and main language
* Tab "Share", for example the [usage](../Course_Settings_Share/index.md#section_usage) "Embedding" or "Standalone" and what other authors may do with the form

!!! info "Important"

    For a form in your own courses, the settings with which OpenOlat creates it are sufficient. You set up the tab "Share" when other authors are to integrate the form into their courses or when you use it as a standalone learning resource with its own member management.


[To the top of the page ^](#editor)

---


## Tips for using the form editor {: #hints}

Three hints make it easier to build a form:

* In the content element "Rubric" you enter questions and answers together. For the other question types, you write the question in a content element "Text" and add the answers with the appropriate question type.
* With [Question rules](../Form_Question_Rules.md) you build branches into a form: a layout only appears if a certain answer was selected.
* In the inspector, give a name to the layouts, single choices and multiple choices that you use in question rules. This way you recognise them when you create the rules.


[To the top of the page ^](#editor)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course elements in the Course editor >](../General_Configuration_of_Course_Elements.md)<br>
[Course Element "Survey" >](../Course_Element_Survey.md)<br>
[Question rules in forms >](../Form_Question_Rules.md)<br>
[Form elements >](../Form_Elements/index.md)<br>
[Detailed View of Learning Resources >](../Detailed_View_of_Learning_Resources.md)<br>
[Course settings - Tab Share >](../Course_Settings_Share/index.md)

**Further reading**<br>
[How do I create a form learning resource? >](../../../manual_how-to/create_a_form/create_a_form.md)<br>
[The form element rubric >](../Form_Element_Rubric.md)<br>
[Three steps to your form >](../../forms/Three_Steps_to_your_Form.md)

[To the top of the page ^](#editor)

