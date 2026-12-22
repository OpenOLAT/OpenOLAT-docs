# Module Document pool {: #module_document_pool}

## Profile

Name | Document pool
---------|----------
Available since | Release 12.2 (OO-3055)
Default setting | enabled
Controls | The [site](../../manual_user/area_modules/index.md) "Document pool" in the main navigation, with its folders from a taxonomy
Specialty / Note | For users to see the document pool, after the installation you select a taxonomy in the [tab "Document pool"](#tab_document_pool) and switch on the site "Document pool" under `Administration > Customizing > Sites`. On instances operated by frentix, the default setting may differ.

## What is the "Document pool" module for? {: #purpose}

With the "Document pool" module you provide documents centrally, organised by taxonomy levels, and define who reads them and who uploads documents. System administrators configure the document pool in the system administration under:<br>
`Administration > Modules > Document pool`

!!! info "What is the document pool?"

    The document pool is a library of documents whose folder structure is given by a
    taxonomy: the taxonomy levels form the folders. Competences define who sees which
    folders and who uploads documents. A competence links a person to a taxonomy
    level: the person has it (Have), aims for it (Target), teaches it (Teach) or
    manages it (Manage). For example, you can map the storage of learning material
    through the Teach competence. The tab "Access permissions" calls it "Teacher
    competence".

    The Document pool site is visible to:

    * administrators and principals (role with read access to the objects of their
      organisation)
    * people whose competence allows the access, including learners. You define which
      competences these are in the [tab "Access permissions"](#tab_permissions).

    The documents are available in the Document pool site and, when
    [WebDAV](WebDAV.md) is switched on, also via WebDAV. They cannot be added into a
    course.

    Further information can be found on the page
    [Module Taxonomy](Modules_Taxonomy.md). How the document pool and the other areas
    with a taxonomy use their taxonomy is explained on the page
    [Taxonomy](../../manual_user/basic_concepts/Taxonomy_Concept.md) in the user manual.

The document pool appears as a separate [site](../../manual_user/area_modules/index.md) in the main navigation, depending on the space in the menu "More", as soon as it is switched on and the site is activated under `Administration > Customizing > Sites` (see [Tab Document pool](#tab_document_pool)).

![Site Document pool with the taxonomy on the left and the folders of the selected taxonomy level on the right, here the folders Grammar and Texts: how people find the documents ordered by subject](assets/modules_document_pool_site_v1_en.png){ class="shadow lightbox" title="Site Document pool in the main navigation · 2026.12.07" }

## Tab Document pool {: #tab_document_pool}

In the "Document pool" tab, you switch the document pool on with the "Enable document pool" checkbox. The other fields of the tab then appear, together with the tabs "Access permissions" and "Info page". In the main navigation the document pool only becomes visible if the site "Document pool" is also activated. This is done in the system administration under:<br>
`Administration > Customizing > Sites`

In the "WebDAV mount point" field, you define the name under which the document pool can be reached via WebDAV. In the "Taxonomy" field, you choose the taxonomy whose taxonomy levels form the folder structure. Both fields are mandatory. The content of the taxonomy is defined in the system administration under `Administration > Modules > Taxonomy`. The documents belong to the taxonomy levels: if you choose another taxonomy later, the document pool shows its taxonomy levels with their documents.

With "Enable templates", the folder "Templates" appears in the document pool as the top entry of the navigation on the left. There administrators and system administrators upload documents that everyone who opens the document pool can read, independent of their competences.

![Checkbox Enable document pool, fields WebDAV mount point and Taxonomy, and checkbox Enable templates](assets/modules_document_pool_tab_document_pool_v1_en.png){ class="shadow lightbox" title="Tab Document pool in the system administration · 2026.10.09" }

## Tab Access permissions {: #tab_permissions}

You define who may read and upload which documents in the "Access permissions" tab, per level type. Each taxonomy level can carry a level type, for example "Fach"; the settings of a level type apply to all taxonomy levels of this type. For every level type of the chosen taxonomy the tab shows a block of its own. The user interface calls the level type a competence type here: the title of the block reads Competence type, followed by the title of the level type, for example Competence type "Fach". You create level types such as "Handlungsfeld" and "Fach" in the system administration under `Administration > Modules > Taxonomy` in the "Level types" tab.

Each block offers these settings:

* **Use in document pool:** Defines whether taxonomy levels of this type appear in the document pool. Without the checkmark, the document pool hides the level and shows its sublevels one step higher, and OpenOlat resets all other settings of the block when you save. The setting is the same as "Visible" at the level type in the Taxonomy module: a checkmark here also sets the checkmark there.
* **Documents enabled:** Only with the checkmark does a taxonomy level of this type get a folder into which documents can be uploaded. Without the checkmark, the level only structures the tree.
* **Manager competence:** With "Allow management", persons with the Manage competence read the documents of the taxonomy level and upload documents.
* **Teacher competence:** With "Allow read access", persons with the Teach competence read the documents of the taxonomy level. In the field between "Allow read access to" and "levels above", you enter a number: this many superordinate taxonomy levels these persons may read in addition; the number only applies to read access. With "Allow write access", they also upload documents. Set both checkmarks for this: the document pool only shows the folder with read access.
* **Have competence:** With "Allowed to read", persons with the Have competence read the documents of the taxonomy level.
* **Target competence:** With "Allowed to read", persons with the Target competence read the documents of the taxonomy level.

Rights that a person has on a taxonomy level also apply on all its sublevels, regardless of their level type. You apply the settings of all blocks with "Save".

If an external system manages a level type, these settings cannot be changed here: the managed flag "visibility" locks "Use in document pool", the flag "librarySettings" locks the other settings. More about it: [REST API: Externally managed objects](REST_API.md#managed)

A person gets access to the folders of a taxonomy level with a competence on this taxonomy level. You assign competences in the system administration under `Administration > Modules > Taxonomy` at the taxonomy level: the Teach, Have and Target competences in the "Competences" tab, the Manage competence in the "Management" tab. In the user management, you assign all four competences in the "Competences" tab of an account. An external system enters competences via the [REST API](REST_API.md).

![All settings in the block Competence type Top Level, with the Teacher competence additionally levels above and write access](assets/modules_document_pool_tab_permissions_v1_en.png){ class="shadow lightbox" title="Tab Access permissions in the system administration · 2026.10.09" }

## Tab Info page [:octicons-tag-16:{ title="from Release 12.3 (OO-3227)" }](https://track.frentix.com/issue/OO-3227) {: #tab_info_page}

Whoever opens the document pool sees the info page on the top level. Add, for example, instructions for using the document pool there. In the "Info page" tab, you create the page with "Create info page" and change it later with "Edit info page". If the info page is missing, the document pool shows in its place the notice to ask the system administrator for an info page.

![Info page with a welcome text to the right of the top level Taxonomy in the site Document pool: what people see first when they open the document pool](assets/modules_document_pool_info_page_v1_en.png){ class="shadow lightbox" title="Info page of the site Document pool · 2026.12.07" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[WebDAV >](WebDAV.md)<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Taxonomy >](../../manual_user/basic_concepts/Taxonomy_Concept.md)<br>
[Sites and modules >](../../manual_user/area_modules/index.md)<br>
[REST API >](REST_API.md)

**Further reading**<br>
[Customizing: Sites >](Customizing_Sites.md)

[To the top of the page ^](#module_document_pool)
