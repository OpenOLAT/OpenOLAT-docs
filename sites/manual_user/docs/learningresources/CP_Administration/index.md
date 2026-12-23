# CP learning content {: #cp_administration}

With CP learning content, you provide a learning module that consists of several pages with their own navigation. You create it once, then embed it in as many courses as you like and, if required, also use it in another learning platform.

## Profile

Name | CP learning content
---------|----------
Icon | :o_icon_o_FileResource-IMSCP_icon:
Available since | Release 7.1 or earlier
Purpose | Create a learning module from several pages and use it in several courses
In the course | Course element "CP learning content"
Specialty / Note | The learning resource "SCORM 1.2" has the same icon. If you point to the icon with the mouse in the authoring area, OpenOlat shows the name of the type.

CP stands for Content Packaging, a standardized e-learning format of the [IMS resp. 1EdTech Consortium](http://www.imsglobal.org/ "IMS resp. 1EdTech Consortium"). OpenOlat supports IMS CP 1.1. If you have a finished package from an authoring tool in the SCORM format, use the learning resource [SCORM 1.2](../SCORM_Administration.md) for it.

You create new CP learning content under `Authoring > Create > CP learning content` and fill it with pages in the [CP editor](../CP_Editor.md). You upload an existing CP package as a ZIP file: `Authoring > Import file`. You embed the CP learning content in a course with the [course element "CP learning content"](../Course_Element_CP_Learning_Content.md).

[To the top of the page ^](#cp_administration)

---


## Menu "Administration" {: #administration}

In the "Administration" menu of the CP learning content, you edit its pages and define how OpenOlat displays them and who may use the CP learning content. The menu is visible to owners of the learning resource and to people with the [organisational role](../../basic_concepts/Roles/index.md#org) learning resource manager or administrator. For "Copy" and "Delete", you also need the role author, learning resource manager or administrator as an owner, in the organisation the learning resource is assigned to. If the two menu items are missing for you, contact your organisation.

The tables follow the menu: each table corresponds to a group that the menu separates with a line. The titles above the tables are only used here in the manual.

**Set up the CP learning content and manage members**

Menu item | Purpose
---------|----------
[Settings](#settings) | Define title and description, access, storage space and display.
[Members management](../Members_management.md) | Add further owners. With standalone usage, you also manage coaches and participants here.

**Edit and share the content**

Menu item | Purpose
---------|----------
<a id="edit_content"></a>[Edit content](../CP_Editor.md) | Add, import, move and edit pages in the CP editor. If an external system manages the content, the menu item cannot be selected.
[Offer types](../Offer_Types.md) | See who booked the CP learning content via an offer. The menu item is active only if such an offer exists.
[Copy](../Course_Copy.md) | Create a copy of the CP learning content, for example as a starting point for a similar module.
[Export content](../Export_Content.md) | Download the CP learning content as a ZIP file, as a backup or for import into another OpenOlat instance.

**Look up details of the CP learning content**

Menu item | Purpose
---------|----------
[About this CP content](../Technical_Information_on_Resources_and_Usage.md) | Look up the ID of the CP learning content, who owns it and in which courses it is embedded.

**Delete the CP learning content**

Menu item | Purpose
---------|----------
[Delete](../Course_Delete.md) | Delete the CP learning content. It is then in the authoring area in the tab "Deleted" and its content can be restored from there.

[To the top of the page ^](#cp_administration)

---


## Settings {: #settings}

You open the settings under:<br>
`CP learning content > Administration > Settings`

The settings items follow the order of the tabs:

Settings item | Purpose
---------|----------
[Metadata](../Course_Settings_Metadata.md) | Record details such as authors, language, time required and licence.
[Info](../Course_Settings_Info.md) | Define title, description and image for the info page.
[Share](../Course_Settings_Share/index.md) | Define who may use the CP learning content and whether it is embedded in courses or offered standalone.
[Catalog](../Course_Settings_Catalog.md) | Add the CP learning content to the catalog. The tab only appears if the catalog in version 1 is enabled and the usage "Standalone" is selected.
[Quota](#tab_quota) | Limit the storage space (quota). Only some roles see the tab, see [Tab "Quota"](#tab_quota).
[Layout](#tab_layout) | Define how OpenOlat displays the pages.
[Options](../Course_Settings_Options.md) | Define whether participants still have access when the CP learning content has the status "Finished". The tab is missing if the usage "Embedding" is selected in the "Share" tab.

The links lead to the course settings. What is described there also applies to the CP learning content; fields that only exist for courses are marked there.

### Tab "Quota" {: #tab_quota}

Images, videos and PDF files make a CP learning content grow quickly. In the "Quota" tab, you define how much storage space it may occupy at most: "Quota (KB)" limits the whole learning content, "Upload limit (KB)" a single uploaded file.

The tab is visible to administrators, system administrators, learning resource managers, user managers and role managers. If you need more storage space as an author, contact your organisation.

Below the fields, the tab lists the system-wide "Default quotas" and highlights the row "Learning resources". Without a quota of its own, this default value applies to the CP learning content. With "Reset to default quota", you restore it. System administrators define the default values, see [Files and folders](../../../manual_admin/administration/Files_and_Folders.md#files_and_folders_quotas).

### Tab "Layout" {: #tab_layout}

In the "Layout" tab, you define how OpenOlat displays the pages of the CP learning content, for example whether the OpenOlat layout is applied to the pages and how high the display area is. The settings apply when you open the CP learning content directly. In addition, the course element "CP learning content" adopts them if the option "Use from learning resource layout configuration" is selected under "Use standard configuration" in its "Display content" tab.

The tab shows the same fields as the "Display content" tab in the course element "HTML page": "Display mode", "Embed Javascript library", "Embed glossary terms", "Display height", "Adapt layout", "Content character set" and "Javascript character set". The fields are described in the section [Tab Display content](../Course_Element_HTML_Page.md#layout).

[To the top of the page ^](#cp_administration)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Create CP learning content >](../CP_Editor.md)<br>
[Course Element "CP learning content" >](../Course_Element_CP_Learning_Content.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)<br>
[Members management >](../Members_management.md)<br>
[Offer types >](../Offer_Types.md)<br>
[Copy (a course) >](../Course_Copy.md)<br>
[Export content >](../Export_Content.md)<br>
[About this course: Technical information and usage >](../Technical_Information_on_Resources_and_Usage.md)<br>
[Delete (a course or learning resource) >](../Course_Delete.md)<br>
[Course Settings - Tab Metadata >](../Course_Settings_Metadata.md)<br>
[Course Settings - Tab Info >](../Course_Settings_Info.md)<br>
[Course Settings - Tab Share >](../Course_Settings_Share/index.md)<br>
[Course Settings - Tab Catalog >](../Course_Settings_Catalog.md)<br>
[Course Settings - Tab Options >](../Course_Settings_Options.md)<br>
[Files and folders >](../../../manual_admin/administration/Files_and_Folders.md)<br>
[Course Element "HTML page" >](../Course_Element_HTML_Page.md)

**Further reading**<br>
[SCORM 1.2 >](../SCORM_Administration.md)<br>
[How do I create a content package? >](../../../manual_how-to/content_package/content_package.md)

[To the top of the page ^](#cp_administration)
