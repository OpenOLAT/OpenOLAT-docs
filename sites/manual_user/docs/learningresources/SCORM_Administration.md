# SCORM 1.2 {: #scorm_administration}

You bring a SCORM package that you have bought or created with an authoring tool into OpenOlat as a learning resource "SCORM 1.2". You import it once and then embed it in courses. The same package also runs in other learning platforms that support SCORM 1.2.

## Profile

Name | SCORM 1.2
---------|----------
Icon | :o_icon_o_FileResource-SCORMCP_icon:
Available since | Release 7.1 or earlier
Purpose | Import a finished learning package and use it in several courses
In the course | Course element "SCORM 1.2"
Specialty / Note | The learning resource "CP learning content" has the same icon. If you point to the icon with the mouse in the authoring area, OpenOlat shows the name of the type.

SCORM stands for "Sharable Content Object Reference Model", a standardized e-learning format of the ["Advanced Distributed Learning Initiative" (ADL)](http://www.adlnet.gov/). OpenOlat supports version 1.2. If you want to edit the learning content directly in OpenOlat, use [CP learning content](CP_Administration/index.md) instead.

You upload the package as a ZIP file: `Authoring > Import file`. You embed it in a course with the [course element "SCORM 1.2"](Course_Element_SCORM_Learning_Content.md). You change the content of a SCORM package in the authoring tool, that is outside OpenOlat, and upload the new version with [Replace SCORM](#replace_scorm).

[To the top of the page ^](#scorm_administration)

---


## Menu "Administration" {: #administration}

In the "Administration" menu of the learning resource, you replace the SCORM package with a new version and define how OpenOlat displays it and who may use it. The menu is visible to owners of the learning resource and to people with the [organisational role](../basic_concepts/Roles/index.md#org) learning resource manager or administrator. For "Copy" and "Delete", you also need the role author, learning resource manager or administrator as an owner, in the organisation the learning resource is assigned to. If the two menu items are missing for you, contact your organisation.

The tables follow the menu: each table corresponds to a group that the menu separates with a line. The titles above the tables are only used here in the manual.

**Set up the learning resource, replace and share the package**

Menu item | Purpose
---------|----------
[Settings](#settings) | Define title and description, access and display.
[Members management](Members_management.md) | Add further owners. With standalone usage, you also manage coaches and participants here.
[Offer types](Offer_Types.md) | See who booked the learning resource via an offer. The menu item is active only if such an offer exists.
[Replace SCORM](#replace_scorm) | Upload a new version of the SCORM package. All courses that embed it show the new version afterwards.
[Copy](Course_Copy.md) | Create a copy of the learning resource, for example to try out a new version of the package separately first.
[Export content](Export_Content.md) | Download the SCORM package as a ZIP file, as a backup or for import into another OpenOlat instance.

**Look up details of the learning resource**

Menu item | Purpose
---------|----------
[About this SCORM 1.2](Technical_Information_on_Resources_and_Usage.md) | Look up the ID of the learning resource, who owns it and in which courses it is embedded.

**Delete the learning resource**

Menu item | Purpose
---------|----------
[Delete](Course_Delete.md) | Delete the learning resource. It is then in the authoring area in the tab "Deleted" and its content can be restored from there.

[To the top of the page ^](#scorm_administration)

---


## Replace SCORM [:octicons-tag-16:{ title="from Release 18.1.1 (OO-7096)" }](https://track.frentix.com/issue/OO-7096) {: #replace_scorm}

If you have revised a SCORM package, replace it in the existing learning resource. The learning resource stays the same, and the courses that integrate it show the new package afterwards. You open the dialog under:<br>
`SCORM 1.2 > Administration > Replace SCORM`

In the field "SCORM file upload", select the ZIP file of the new SCORM package. OpenOlat checks the file right after you select it. If it is a valid SCORM package, the button "Replace SCORM" becomes active, and a click on it replaces the previous package. If OpenOlat does not recognise the file, the dialog reports that the format or the version is not supported.

If the learning resource is already integrated into courses, the dialog states the number of these courses. Replacing a package that is already in use can lead to inconsistencies. Afterwards, check the configuration of the course elements "SCORM 1.2" that integrate the package, see [Course Element "SCORM 1.2"](Course_Element_SCORM_Learning_Content.md#editor_tab_learning_content).

[To the top of the page ^](#scorm_administration)

---


## Settings {: #settings}

You open the settings under:<br>
`SCORM 1.2 > Administration > Settings`

The settings items follow the order of the tabs:

Settings item | Purpose
---------|----------
[Metadata](Course_Settings_Metadata.md) | Record details such as authors, language, time required and licence.
[Info](Course_Settings_Info.md) | Define title, description and image for the info page.
[Share](Course_Settings_Share/index.md) | Define who may use the learning resource and whether it is embedded in courses or offered standalone.
[Catalog](Course_Settings_Catalog.md) | Add the learning resource to the catalog. The tab only appears if the catalog in version 1 is enabled and the usage "Standalone" is selected.
[Layout](#tab_layout) | Define how OpenOlat displays the package.
[Options](Course_Settings_Options.md) | Define whether participants still have access when the learning resource has the status "Finished". The tab is missing if the usage "Embedding" is selected in the "Share" tab.

The links lead to the course settings. What is described there also applies to the learning resource; fields that only exist for courses are marked there.

### Tab "Layout" {: #tab_layout}

In the "Layout" tab, you define how OpenOlat displays the SCORM package, for example unchanged in the display mode "Standard" or with the OpenOlat layout. The settings apply when you open the learning resource directly. In addition, the course element "SCORM 1.2" adopts them if the option "Use from learning resource layout configuration" is selected under "Use standard configuration" in its "Display content" tab.

The tab shows the same fields as the "Display content" tab of the course element: "Display mode", "Embed Javascript library", "Embed glossary terms", "Display height", "Adapt layout", "Content character set" and "Javascript character set". The fields are described in the section [Tab "Display content"](Course_Element_SCORM_Learning_Content.md#editor_tab_display_content). For SCORM packages, the display mode "Standard" is recommended because the package brings its own design.

[To the top of the page ^](#scorm_administration)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "SCORM 1.2" >](Course_Element_SCORM_Learning_Content.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)<br>
[Members management >](Members_management.md)<br>
[Offer types >](Offer_Types.md)<br>
[Copy (a course) >](Course_Copy.md)<br>
[Export content >](Export_Content.md)<br>
[About this course: Technical information and usage >](Technical_Information_on_Resources_and_Usage.md)<br>
[Delete (a course or learning resource) >](Course_Delete.md)<br>
[Course Settings - Tab Metadata >](Course_Settings_Metadata.md)<br>
[Course Settings - Tab Info >](Course_Settings_Info.md)<br>
[Course Settings - Tab Share >](Course_Settings_Share/index.md)<br>
[Course Settings - Tab Catalog >](Course_Settings_Catalog.md)<br>
[Course Settings - Tab Options >](Course_Settings_Options.md)

**Further reading**<br>
[CP learning content >](CP_Administration/index.md)<br>
[Assessment of course modules >](Assessment_of_course_modules.md)

[To the top of the page ^](#scorm_administration)
