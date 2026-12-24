# Course Element "CP learning content" {: #CP_learning_content}


## Profile

Name | CP learning content
---------|----------
Icon | :o_icon_o_cp_icon:
Available since | New edition with release 16.2
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Display learning content in IMS CP format
Assessable | no
Specialty / Note | 

Use the "CP learning content" course element to embed a content package (CP) in your course: a package of learning pages with its own structure in the IMS Content Packaging format (IMS CP 1.1). This is worthwhile if you want to reuse existing learning pages or use the same pages in several courses. You create the CP either directly in OpenOlat, as explained in the guide "[How do I create a Content Package?](../../manual_how-to/content_package/content_package.md)", or with another tool outside of OpenOlat. You upload an externally created CP in the "Learning content" tab as a ZIP file that contains the file "imsmanifest.xml".

In the course, participants read the CP page by page. With the icons at the top right of the content they print selected pages, download the CP as a PDF or open the search. The PDF icon only appears if PDF generation is switched on in your OpenOlat instance.

![Participants open the pages of the CP one by one in the course menu and read the content next to it on the right](assets/course_element_cp_learning_content_view_v1_en.png){ class="shadow lightbox" title="Course element CP learning content as seen by participants · 2026.12.24" }

You configure the course element in the course editor in the tabs "Learning content" and "Display content":<br>
`Course > Administration > Course editor > Course element "CP learning content"`

## Tab Learning content :octicons-tag-16:{ title="New edition from Release 16.2" } {: #tab_learning_content}

In the "Learning content" tab, you define which CP the course element shows. In OpenOlat, a CP is a learning resource of its own that you can use in several courses. As long as no CP is embedded, the tab shows the note "No CP learning content selected yet" and offers three ways:

* **Select**: You connect the course element with a CP that already exists as a learning resource.
* **Create**: You create a new learning resource "CP learning content", which OpenOlat connects with the course element right away. You then add its pages with "Edit learning resource", see [Create CP learning content](CP_Editor.md).
* **Import**: You upload a CP that exists as a ZIP file with the file "imsmanifest.xml".

With "Select", the dialog "Select CP learning content" opens. It first shows the view "My CP learning content" with all CPs you own. Click the row of a CP and then "Select" to assign the CP to the course element. Which CPs the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

Once a CP is embedded, the tab shows its title. With "Preview" you see the CP with the settings of this course element even before you publish the course.

With the button "Edit learning resource" you open the learning resource "CP learning content" and change the content of the CP there. The change applies to the learning resource and therefore in all courses that embed it. Owners of the CP, learning resource managers and administrators see the button.

With "Replace" you select a different CP. Via the arrow next to it, you create a new one with "Create" or upload one with "Import".

![Embedded CP learning content with the buttons "Preview" and "Replace" and the button "Edit learning resource", below it the switched-on checkbox "Show CP navigation within the course menu"](assets/course_element_cp_learning_content_tab_content1_v3_en.png){ class="shadow lightbox" title="Course editor, CP learning content, tab Learning content · 2026.12.17" }

A content package usually consists of several pages. If the option "Show CP navigation within the course menu" is switched on, OpenOlat shows the structure of these pages directly in the course menu. In a new course element, it is switched on.

![CP pages as separate entries in the course menu, because CP navigation is integrated](assets/course_element_cp_learning_content_tab_content2_v1_en.png){ class="shadow lightbox" title="Course menu with integrated CP navigation · 2026.11.09" }

If the option is switched off, participants page through the CP pages with the arrows at the top right of the content after opening the course element.

![Arrows at the top right of the content for paging through the CP pages, the option CP navigation in the course menu is switched off](assets/course_element_cp_learning_content_tab_content3_v1_en.png){ class="shadow lightbox" title="Course element CP learning content with CP navigation switched off · 2026.11.09" }

[To the top of the page ^](#CP_learning_content)


## Tab Display content [:octicons-tag-16:{ title="from Release 9.0.0 (OO-619)" }](https://track.frentix.com/issue/OO-619){:target="_blank"} {: #tab_display_content}

In the "Display content" tab, you define how OpenOlat displays the pages of the content package in the course, for example whether the course layout is applied to the pages and how high the display area is. This way, the CP learning content matches the course visually, or it appears unchanged as it was created.

If a [content domain](../basic_concepts/Content_Domain.md) (separate address for content) is set up, OpenOlat delivers the content through it. Scripts in the content therefore have no access to the OpenOlat session. [:octicons-tag-16:{ title="from Release 21.0 (OO-7612)" }](https://track.frentix.com/issue/OO-7612){:target="_blank"}

### Use standard configuration {: #use_standard_configuration}

You define the display of a CP learning content in two places: in the settings of the learning resource in the [tab "Layout"](CP_Administration/index.md#tab_layout) and here in the course element. With "Use standard configuration" you choose which settings apply in the course:

* **Use from learning resource layout configuration:** The course element shows the CP learning content as defined in the settings of the learning resource. The fields below show these values and cannot be changed here.
* **Modify:** You set the fields below yourself for this course element. The settings only apply here; the learning resource and other courses that use it remain unchanged.

If a CP learning content looks different in the course than when the learning resource is opened directly, check this selection: with "Modify", the course uses its own values. The field "Use standard configuration" appears as soon as the course element has embedded a CP learning content.

### Further fields {: #display_fields}

Below follow the same fields as in the "Display content" tab of the course element "HTML page": "Display mode", "Embed JavaScript library", "Embed glossary terms", "Display height", "Adapt layout", "Content character set" and "JavaScript character set". The fields are described in the section [Tab Display content](Course_Element_HTML_Page.md#layout).

[To the top of the page ^](#CP_learning_content)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[How do I create a content package? (Step-by-step instruction) >](../../manual_how-to/content_package/content_package.md)<br>
[Content domain >](../basic_concepts/Content_Domain.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[CP learning content >](CP_Administration/index.md)<br>
[Course Element "HTML page" >](Course_Element_HTML_Page.md)

**Further reading**<br>
[Create CP learning content >](CP_Editor.md)

[To the top of the page ^](#CP_learning_content)
