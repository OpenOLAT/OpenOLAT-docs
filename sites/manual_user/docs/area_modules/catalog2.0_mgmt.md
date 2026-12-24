# Catalog 2.0 - Management {: #catalog_mgmt}


## Short description of catalog management {: #description}

With catalog management, you maintain the taxonomies by which Catalog 2.0 structures its offers, without being an administrator. Catalog management is not a role of its own but a right: the "Manage" competence on a taxonomy level.


## Where can I access the catalog management? [:octicons-tag-16:{ title="from Release 17.1 (OO-6201)" }](https://track.frentix.com/issue/OO-6201) {: #access}

You open catalog management directly in the catalog. Depending on your [role](#access_links), you find one or both links at the top right below the header:

- **Catalog management**
- **Jump to administration**

![Highlighted links Catalog management and Jump to administration below the catalog header](assets/catalog20_mgmt_access_v1_en.png){ class="shadow lightbox" title="Catalog overview · 2026.12.23" }

[To the top of the page ^](#catalog_mgmt)

---


## Who sees the access links in the catalog? {: #access_links}

The "Catalog management" link is visible to:

- Learning resource managers
- Administrators
- System administrators
- Users who hold the "Manage" competence on a taxonomy level

Whether learning resource managers get the link is set by system administrators in the system administration: `Administration > Modules > Catalog > Segment "Settings"`, field "Taxonomy editable by". In any case, the link requires the Taxonomy module to be enabled.

Only system administrators see the "Jump to administration" link. It opens the Catalog module in the system administration.

[To the top of the page ^](#catalog_mgmt)

---


## How do you obtain the right (the competence) for catalog management? [:octicons-tag-16:{ title="from Release 20.1 (OO-8544)" }](https://track.frentix.com/issue/OO-8544) {: #competence}

The "Manage" competence (the right to edit the taxonomies used in the catalog) can be granted in two ways:

**Option 1:**<br>
By system administrators in the system administration:<br>
`Administration > Modules > Taxonomy > "Taxonomy title" > "Taxonomy level" > Tab "Management" > Button "Add manager"`<br>
The taxonomy must be enabled for the catalog. Open it with "view / edit".

**Option 2:**<br>
By user managers:<br>
`User management > "Person" > Tab "Competences" > Button Add "Manage"`

Once the competence has been granted, the "Catalog management" link appears for that person in the top-right corner, below the catalog header.

!!! info "Important"

    Catalog management is not limited to a specific organizational unit, although the role of learning resource manager may be restricted to a specific organizational unit. (Taxonomies are also not limited to organizational units.)

[To the top of the page ^](#catalog_mgmt)

---


## What do you edit in catalog management? {: #functions}

In catalog management, you edit the taxonomy of the catalog, not the learning resources. You edit and delete courses and other learning resources [in the authoring area](../area_modules/Authoring/index.md), for example when they have ended.

Which tabs you see depends on your right:

- System administrators, administrators and authorized learning resource managers see the tabs "Levels", "Metadata", "Level types" and "Lost+found" and edit the entire taxonomy.
- Users who only hold the "Manage" competence see the tabs "Levels" and "Metadata". They edit only the taxonomy levels for which they hold the competence, and they see the metadata of the taxonomy without changing it.

### Tab Levels {: #tab_level}

The following actions are available for the subjects (taxonomy levels):

- Edit
- Move
- Merge
- Assign level type
- Delete
- Add new level under this one

![Buttons Assign level type, Move, Merge and Delete above the list, on the right the three-dot menu of a row: which actions apply to several levels and which to a single one](assets/catalog20_mgmt_edit_v2_en.png){ class="shadow lightbox" title="Levels tab of a taxonomy in the catalog management · 2026.12.23" }

With the right for the entire taxonomy, you also find a three-dot menu to the right of the "Create new taxonomy level" button. With "Export taxonomy" you download the taxonomy as a ZIP file, with "Import taxonomy" you extend and update its levels from a file. The module Taxonomy describes the steps under [Import taxonomy](../../manual_admin/administration/Modules_Taxonomy.md#import).


!!! info "Important"

    System administrators design the launch page, filters and layout of the catalog in the system administration under `Administration > Modules > Catalog`.


[To the top of the page ^](#catalog_mgmt)

---


### Tab Metadata {: #tab_metadata}

The "Metadata" tab holds the data of the taxonomy itself, not of its levels. You open the metadata of an individual taxonomy level through its row in the "Levels" tab.

![ID and External ID fixed, required fields Reference and Title, plus the description editor](assets/catalog20_mgmt_tab_metadata_v1_en.png){ class="shadow lightbox" title="Metadata tab of a taxonomy · 2026.12.23" }


**ID:** OpenOlat assigns the ID automatically. It identifies the taxonomy uniquely.

**External ID:** If an external management system created the taxonomy, its ID from that system is shown here.

**Reference:** (Required field) Choose a short, unique identifier for the taxonomy. It appears in the header above the title.

**Title:** (Required field) The title is used in various places (Catalog 2.0, Document Pool, ePortfolio, Question Bank). It should provide a brief and accurate description of the taxonomy.

**Description:** Here you describe the taxonomy in more detail if needed.

[To the top of the page ^](#catalog_mgmt)

---


### Tab Level types {: #tab_leveltype}

With level types you distinguish kinds of taxonomy levels, for example "Subject" and "Topic". Use the "Add new level type" button to add another one. Its fields are described briefly below, in detail under [Module Taxonomy: Level types](../../manual_admin/administration/Modules_Taxonomy.md#level_types).


![List of level types with their competence and evidence-of-achievement settings and the Add new level type button](assets/catalog20_mgmt_tab_leveltype_v1_en.png){ class="shadow lightbox" title="Level types tab of a taxonomy · 2026.12.23" }

![Reference and Title as required fields, plus CSS class, Visible, Competences, Evidence of achievement and Sub types](assets/catalog20_mgmt_tab_leveltype_edit_v1_en.png){ class="shadow lightbox" title="Edit dialog of a level type · 2026.12.23" }


**Reference:** (Required field) Enter a short identifier for the level type.

**Title:** (Required field) Name the level type, for example "Subject" or "Topic".

**CSS class:** If a corresponding CSS class is defined in the theme, enter its name here.

**Visible:** Here you define whether the taxonomy levels of this type appear in the document pool.

**Competences:** With this option, the taxonomy levels of this type can be assigned to an entry in the ePortfolio as a competence.

**Evidence of achievement:** With this option, evidence of achievement can be grouped by the taxonomy levels of this type.

**Description:** Here you describe the level type in more detail if needed.

**Sub types:** Tick the level types that may stand below this type. If you then edit a taxonomy level, the field "Type" only offers the types that the type of the superordinate level allows.


[To the top of the page ^](#catalog_mgmt)

---


### Tab Lost+found {: #tab_lost_found}

This is where the documents of deleted taxonomy levels are stored. If you delete a level without merging it, OpenOlat copies its documents into a subfolder. The folder name consists of the reference and the ID of the deleted level. If you merge the level with another level instead, the documents move to the target level.

Via the three-dot menu of a folder, you download, move or delete the documents.

![Folders of deleted taxonomy levels with the views Folder, Files and Trash](assets/catalog20_mgmt_tab_lost_found_v1_en.png){ class="shadow lightbox" title="Lost+found tab of a taxonomy · 2026.12.23" }


[To the top of the page ^](#catalog_mgmt)

---


## Further information {: #further_information}

[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Module Taxonomy >](../../manual_admin/administration/Modules_Taxonomy.md)<br>
[How do I present my courses in the OpenOlat catalog? >](../../manual_how-to/catalog/catalog.md)<br>
[Catalog 2.0 - Offers >](../area_modules/catalog2.0_angebote.md)<br>
[Catalog 2.0 - Design >](../area_modules/catalog2.0_design.md)<br>
[Externally available catalog >](../area_modules/catalog2.0_web.md)<br>
[Module Catalog >](../../manual_admin/administration/Modules_Catalog_2.0.md)

[To the top of the page ^](#catalog_mgmt)
