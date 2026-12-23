# Module Taxonomy {: #module_taxonomy}

## Profile

Name | Taxonomy
---------|----------
Available since | Release 12.2 (OO-3047)
Controls | The taxonomies that the catalog, question bank, document pool, ePortfolio, Course Planner and Media Center use, see [Taxonomy: Areas](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md)

## What is the "Taxonomy" module for? {: #purpose}

In the Taxonomy module you build the taxonomies that the catalog, question bank, document pool, ePortfolio, Course Planner and Media Center use to organise their content. System administrators open the module in the system administration under:<br>
`Administration > Modules > Taxonomy`

!!! note "What is a taxonomy?"

    In OpenOlat, a taxonomy is a hierarchical tree of terms, for example of disciplines or competences.

    A taxonomy can be activated and used in six OpenOlat areas:

    * [Document pool](Modules_Document_pool.md)
    * [Question bank](../../manual_user/area_modules/Question_Bank/index.md)
    * [ePortfolio](eAssessment_ePortfolio.md)
    * [Catalog](Modules_Catalog_2.0.md)
    * [Course Planner](Modules_Course_Planner.md#linked_taxonomies)
    * [Media Center](Modules_Media_Center.md#taxonomy)

    How the areas choose their taxonomy and how they differ is explained on the page [Taxonomy: Areas](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md) in the user manual.

On the overview page you create an empty taxonomy with "Create new taxonomy". With "Import taxonomy" you create a taxonomy from a file. This is how you bring in the taxonomy of another OpenOlat instance or copy an existing one, see [Import taxonomy](#import).

You can create several taxonomies and activate them for different purposes. The overview shows per taxonomy for which areas it is activated. [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

![Cards of the taxonomies with activation status per area, below them the buttons Create new taxonomy and Import taxonomy: which area uses which taxonomy and where you create one](assets/modules_taxonomy_entry_v3_en.png){ class="shadow lightbox" title="Taxonomy page in the Modules menu · 2026.12.23" }

A taxonomy represents, for example, a structure of disciplines, fields of action or competences. In addition, you assign competences to users. In the document pool and, when the review process is switched on, in the question bank, the competences determine which taxonomy levels a person can access, see [Taxonomy: Competences](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Competences.md).

An example is the taxonomy by discipline from the page [Taxonomy](../../manual_user/basic_concepts/Taxonomy_Concept/index.md#what_is_a_taxonomy), here with the title "Fächer" in the tab "Levels" and with the column "Level type" switched on (see [Level types](#level_types)):

![Taxonomy Fächer in the Levels tab, Languages and STEM of the level type HANDLUNGSFELD, the subjects below of the level type FACH: what a subject structure looks like in OpenOlat](assets/modules_taxonomy_structure_example_v1_en.png){ class="shadow lightbox" title="Levels tab of the taxonomy Fächer · 2026.12.07" }

## Metadata {: #metadata}

When you create a taxonomy, you enter a reference and a title; the description is optional. You edit these entries later in the tab "Metadata". It also shows the ID that OpenOlat assigns automatically, and the External ID if an external management system has created the taxonomy.

![Metadata tab of a taxonomy with the fields ID, External ID, Reference, Title and Description](assets/modules_taxonomy_metadata_v1_en.png){ class="shadow lightbox" title="Metadata tab of a taxonomy" }

## Level types {: #level_types}

With level types you distinguish kinds of taxonomy levels and control how levels of one kind are used in the document pool, in the ePortfolio and in the evidence of achievement. For example, you create the level types «Field of action» and «Discipline» and assign «Discipline» to «Field of action» as a sub type. A level type does not have to be at the same place or on the same step of the taxonomy structure every time.

In the tab "Level types" you create a new type with "Add new level type". Each level type carries the following entries.

![Level types tab of the taxonomy Fächer with the level types FACH and HANDLUNGSFELD and the button Add new level type: where you create level types and see their settings at a glance](assets/modules_taxonomy_level_types_v1_en.png){ class="shadow lightbox" title="Level types tab of a taxonomy · 2026.12.07" }

#### Reference {: #level_type_identifier}

Mandatory field, abbreviation for the level type. The reference is shown in the table in the tab "Levels" in the column "Level type". The column is not shown by default, you switch it on with the gear icon above the table under "Displayed columns". Choose a unique and logical reference.

#### Title {: #level_type_display_name}

The title of the level type applies to all languages and is used in different places: Catalog 2.0, document pool, ePortfolio.

#### CSS class {: #level_type_css_class}

If a matching CSS class is stored in the theme, enter it here. The CSS class defines the icon with which taxonomy levels of this type appear in the document pool. You get the name of the class from whoever maintains the theme of your instance. Without an entry, the document pool shows its default icon.

#### Visible {: #level_type_visible}

Defines whether taxonomy levels of this type appear in the document pool. Without the checkmark, the document pool hides the level and shows its sublevels one step higher. In the module Document pool, the same setting is called "Use in document pool".

#### Competences {: #level_type_competences}

If activated, taxonomy levels of this type can be assigned to an entry in the ePortfolio as a competence.

#### Evidence of achievement {: #level_type_achievements}

If activated, taxonomy levels of this type group the evidence of achievement in the user tools by subjects, see [Taxonomy: Subjects in the evidence of achievement](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Subjects.md#evidence_of_achievements).

#### Description {: #level_type_description}

A short description of the level type (optional).

#### Sub types {: #level_type_sub_types}

Here you select the sub types from the existing level types. The sub types take effect when you edit an existing taxonomy level: the field "Type" then only offers the sub types that the level type of the next superordinate level allows. If a level lies below a level of the type «Field of action», for example, the type «Discipline» is available for it. When you create a taxonomy level, all level types are available.

## Create taxonomy levels {: #taxonomy}

In the tab "Levels" you create, import and export the individual taxonomy levels and see their structure. "Create new taxonomy level" opens the dialog of the same name with these entries:

![Dialog "Create new taxonomy level" with the fields Path, Reference, Type, Order, Title and Description and the section Images with Teaser image and Background image](assets/modules_taxonomy_level_create_v1_en.png){ class="shadow lightbox" title="Dialog Create new taxonomy level" }

#### Path {: #level_path}

In the field "Path" you select from a list under which taxonomy level the new taxonomy level is placed.

#### Reference {: #level_identifier}

Mandatory field, abbreviation for the level.

#### Type {: #level_type}

Optionally, you select a level type created beforehand here.

#### Order {: #level_sort_order}

Whole number by which OpenOlat sorts the taxonomy levels in ascending order, for example 1, 2, 3, 4.

#### Title {: #level_display_name}

The title depends on the language, you enter it per language in a tab of its own. It is used in different places: Catalog 2.0, document pool, ePortfolio.

#### Description {: #level_description}

Description of the taxonomy level, also per language. The catalog displays it below the level.

#### Teaser image {: #level_teaser_image}

The catalog shows the teaser image on the tile of the taxonomy level. In the section "Images" you upload the image as a file. Best results with size 240x100px, maximum 2 MB.

#### Background image {: #level_background_image}

The catalog shows the background image in the header of the microsite of the taxonomy level. In the section "Images" you upload the image as a file. Best results with size 1324x240px, maximum 5 MB.

### Structure in the tab Levels {: #levels_structure}

The tab "Levels" then shows the hierarchical structure.

![Expanded list of the taxonomy ABC in the tab "Levels" with the columns Level, Reference, External ID and Sublevels](assets/modules_taxonomy_levels_overview_v1_en.png){ class="shadow lightbox" title="Levels tab of a taxonomy" }

### Competences {: #competences}

!!! tip "Competences"
    Open a taxonomy level and assign competences to users: the Teach, Have and Target competences in the tab "Competences", the Manage competence in the tab "Management". Which rights a competence opens is described in the list below.

OpenOlat distinguishes four competence types:

* **Teach**: Users with the Teach competence are qualified for this taxonomy level. Mostly this means they have expert knowledge that they can pass on. You assign the Teach competence manually, or an external management system enters it. This competence controls the access both in the [document pool](Modules_Document_pool.md) and, when the review process is switched on, in the question bank.
* **Manage**: Users with the Manage competence manage this part of the taxonomy. They do not need the Teach competence for this. In the question bank, the Manage competence opens the access to the subjects and to final questions when the review process is switched on, in the catalog management the editing of the taxonomy level.
* **Have**: As soon as a person assigns a competence to an entry in their [ePortfolio](../../manual_user/area_modules/Portfolio_General_Information.md) via "Add competences", OpenOlat automatically enters the Have competence for them. You assign the Have competence manually in the "Competences" tab of the taxonomy level.
* **Target**: The person aims for this competence. They see the Target competence in the user tools under "Competences".


[To the top of the page ^](#module_taxonomy)

## Export taxonomy [:octicons-tag-16:{ title="from Release 17.2.0 (OO-6417)" }](https://track.frentix.com/issue/OO-6417){:target="_blank"} {: #export}

The export writes a taxonomy with its level types, taxonomy levels, translations and images to a ZIP file. With it, you move the taxonomy from the test instance to production, see [Import taxonomy](#import). You change many titles and translations at once in the Excel file inside the ZIP file, see [Edit the import file](#import_edit_file).

In the tab "Levels", open the three-dot menu to the right of the button "Create new taxonomy level" and select "Export taxonomy". OpenOlat downloads the ZIP file. Its name contains the reference of the taxonomy and the date, for example "Taxonomy_FAECHER_20261222.zip".

![Opened three-dot menu on the right above the list of taxonomy levels with the entries Export taxonomy and Import taxonomy: where you start export and import](assets/modules_taxonomy_export_v2_en.png){ class="shadow lightbox" title="Three-dot menu in the Levels tab · 2026.12.23" }

The ZIP file contains:

- **taxonomy.xlsx:** the taxonomy as an Excel file with three sheets. The sheet "Levels" has one row per taxonomy level, with title and description in every language entered. The sheet "Level types" contains the level types with their settings, the sheet "Information" the metadata of the taxonomy and details of the export. The names of the sheets and columns appear in the language of your user interface. The import reads sheets and columns by their order and accepts the file in every language.
- **media:** a folder with all teaser and background images.
- **readme.md:** instructions in English for editing the file.

The following data is not part of the export. On another instance, you enter it again:

- [competences](#competences) of the users and managers of the taxonomy levels
- assignments of the taxonomy levels to courses, questions and other objects
- documents of the document pool and the content of the tab ["Lost+found"](#lost_found)

### Export and import in question bank and catalog management {: #import_export_access}

If you maintain the subjects of the question bank or the catalog, you also find the three-dot menu with "Export taxonomy" and "Import taxonomy" there:

- **Question bank:** `Question bank > Administration > Subject`, see [Question Bank: Administration](../../manual_user/area_modules/Question_Bank_Administration.md#subject).
- **Catalog management:** `Catalog > Catalog management > "your taxonomy" > Tab Levels`, for administrators and the roles selected in the [module Catalog](Modules_Catalog_2.0.md#v2_admin) under "Taxonomy editable by". The three-dot menu requires the right for the entire taxonomy. People with the Manage competence edit the taxonomy levels assigned to them one by one.

[To the top of the page ^](#module_taxonomy)

## Import taxonomy [:octicons-tag-16:{ title="from Release 21.2 (OO-9860)" }](https://track.frentix.com/issue/OO-9860){:target="_blank"} {: #import}

With the import you create or change many taxonomy levels at once. You use it to move a taxonomy from the test instance to production, to duplicate a taxonomy, to bring in titles and translations edited in Excel or to read in a list from another system.

"Import taxonomy" is available in two places. The place decides what the import does:

- **New taxonomy:** The button "Import taxonomy" on the overview page under `Administration > Modules > Taxonomy` creates a new taxonomy from the file. This is also how you duplicate a taxonomy: you export it and import the ZIP file here.
- **Existing taxonomy:** The entry "Import taxonomy" in the three-dot menu of the tab "Levels" extends and updates the level types and taxonomy levels of the open taxonomy. You edit the title, description and External ID of the taxonomy itself in the tab "Metadata".

![The import on the overview page creates a taxonomy, the one in the Levels tab changes the open one](assets/modules_taxonomy_import_steps_v1_en.svg){ class="shadow lightbox" title="Two entry points to the taxonomy import and their steps · 2026.12.22" }

### Suitable files {: #import_files}

Which file you upload depends on where the data comes from and whether images belong to it:

File | What is imported | Suitable for
---|---|---
ZIP file of an export | level types, taxonomy levels and images | move to another instance, copy, new images
taxonomy.xlsx | level types and taxonomy levels | changed titles, translations and new levels
CSV file | taxonomy levels | lists from another system

The CSV file needs the same columns in the same order as the sheet "Levels", the header row is optional. You see the structure in the example file from the first step of the wizard. Save the CSV file with the character encoding UTF-8 and with semicolon, comma or tab as separator.

A teaser image may be at most 2 MB, a background image at most 5 MB and the table in the ZIP file at most 100 MB. The import also reads ZIP files that you exported with Release 21.1 or earlier.

### Steps of the import {: #import_steps}

Before the import, the wizard shows what will change. OpenOlat only writes the data to the taxonomy when you click "Finish".

1. **Upload file:** Upload the file in the field "File". The link "Download example" next to "Example" downloads the Excel file taxonomy_example.xlsx as a template. It shows the structure with two level types and three taxonomy levels with German and English titles.

    ![Step Upload file with the link Download example above the field for the file: how you get a template with the right columns before you fill it in](assets/modules_taxonomy_import_upload_v1_en.png){ class="shadow lightbox" title="Upload file step in the Import taxonomy wizard · 2026.12.23" }

2. **Taxonomy** (only for a new taxonomy): Check the reference and the title. OpenOlat suggests the values from the file. If another taxonomy already uses the reference, OpenOlat appends a number, for example "-2". You can enter a different reference.
3. **Review level types:** Check which level types are new and which ones change.
4. **Review taxonomy levels:** Check the taxonomy levels in the same way.
5. **Import mode** (only for an existing taxonomy): Choose whether the import creates new entries, updates existing ones or both, see [Import mode](#import_mode).

In the two review steps, each row has a status:

- **New:** So far, the entry is only in the file.
- **Changed:** The number in brackets states how many values change. "Changed (3)" stands for three values. A click on it shows the current value and the value of the file for each of them.
- **Unchanged:** File and taxonomy match.
- **Error:** The import skips this row and all levels below it and imports the other rows. The column "Messages" states the reason, for example a missing parent level, a path with the wrong reference at the end or a new level without a title. Correct the file and upload it again.

![Taxonomy levels with the statuses Unchanged, Changed, Error and New, for Changed (3) the current value next to the value of the file: how you see before the import what will change](assets/modules_taxonomy_import_review_v1_en.png){ class="shadow lightbox" title="Review taxonomy levels step in the Import taxonomy wizard · 2026.12.23" }

The import recognizes existing taxonomy levels by their path and existing level types by their reference. If the file contains a different path or a different reference, the row counts as new. Therefore change the reference and position of existing levels in the tab "Levels".

A taxonomy level can name a level type in the column "Type" that does not exist yet. The import creates this level type and uses the reference as its title. The wizard points this out with a warning. You change the title afterwards in the tab "Level types".

To exclude a row from the import, delete it from the file before you upload it.

### Import mode {: #import_mode}

When you import into an existing taxonomy, the import mode determines what happens to new and existing level types and taxonomy levels:

- **Update only:** Existing entries get the values of the file, the import skips new rows. Suitable if you only update titles, translations or images.
- **Add new only:** The import creates the new entries. Suitable if the values in the taxonomy are more recent than those in the file.
- **Add new and update existing:** Both together. This mode is preselected.

![Step Import mode with the three cards Update only, Add new only and Add new and update existing: the description on the card helps you choose](assets/modules_taxonomy_import_mode_cards_v1_en.png){ class="shadow lightbox" title="Import mode step in the Import taxonomy wizard · 2026.12.23" }

![Two of the three modes create new entries, two update changed ones, none deletes anything](assets/modules_taxonomy_import_mode_v1_en.svg){ class="shadow lightbox" title="Effect of the three import modes · 2026.12.22" }

A taxonomy level or a level type without a row in the file stays in the taxonomy in every mode. Delete levels that are no longer needed in the tab "Levels".

!!! warning "Attention"

    During an update, empty cells delete the existing value, for example the description, the type or the order. Therefore start from a current export and only change the cells you want to change. Only under "Teaser image" and "Background image" does an empty cell keep the existing image.

If an external system manages parts of the taxonomy, it locks individual fields with [managed flags](REST_API.md#managed). For existing entries, you change locked fields in the external system. New entries get the managed flags from the file.

### After the import {: #import_result}

OpenOlat reports how many level types and taxonomy levels the import created and updated. If the message "The import failed." appears, the taxonomy is in the state before the import.

You then activate a new taxonomy in every area that is to use it. The catalog uses the taxonomies of the learning resources: select the new taxonomy in the system administration under `Administration > Modules > Learning resource` in the field "Taxonomy". A taxonomy level appears in the catalog as soon as an offer has it as its subject, see [Launcher and microsite in the catalog](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Catalog.md#launcher). The page [Taxonomy: Areas](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md#area_settings) lists the settings of the other areas.

[To the top of the page ^](#module_taxonomy)

## Edit the import file {: #import_edit_file}

You edit many titles, translations, taxonomy levels or images at once in the file taxonomy.xlsx. To do so, export the taxonomy and unpack the ZIP file. If you build a taxonomy from scratch in Excel, start with the example file from the step "Upload file".

In Excel, first format all cells as text. Otherwise the reference "0042" becomes the number "42". Keep the header row and the order of the columns. You overwrite existing titles and descriptions directly in their cell.

The following extract from the sheet "Levels" shows a level with its sublevel in two languages. In the file, there are further columns in between, for example for order and description:

Path | Reference | Type | Language | Title | Language | Title
---|---|---|---|---|---|---
/MATH/ | MATH | S | de | Mathematik | en | Mathematics
/MATH/GEO/ | GEO | T | de | Geometrie | en | Geometry

### Add levels and translations {: #import_add_structure}

1. In the sheet "Levels", insert a row for each new taxonomy level.
2. Under "Path", enter the references from the top level down to the new level, for example "/MATH/GEO/" for the level "GEO" below "MATH". The parent level is in the taxonomy or in another row of the file.
3. Under "Reference", enter the last part of the path, in the example "GEO".
4. Fill in "Language" and "Title", for example "en" and "Geometry". A new level needs a title in at least one language.
5. For a further language, add the three columns "Language", "Title" and "Description" at the end of the table. Use the code of a language that is activated on your instance, such as "de" or "fr".
6. Save the file and upload it in the import.

### Add images {: #import_add_media}

The [Catalog 2.0](../../manual_user/area_modules/catalog2.0/index.md) shows teaser and background images with the taxonomy level. You import many images at once with the ZIP file:

1. Copy the images into the folder "media" of the unpacked export.
2. In the sheet "Levels", enter the path of the image under "Teaser image" or "Background image", for example "media/geometry.png". Several taxonomy levels can use the same image.
3. Save the file taxonomy.xlsx and pack it together with the folder "media" as a ZIP file again.
4. Upload the ZIP file in the import. For images of existing taxonomy levels, choose an import mode that updates existing entries.

[To the top of the page ^](#module_taxonomy)

## Automatic assignment by AI [:octicons-tag-16:{ title="from Release 21.0 (OO-9428)" }](https://track.frentix.com/issue/OO-9428){:target="_blank"} {: #ai_matching}

The AI works out what an image or a text is about and assigns the result to a taxonomy level on its own. It compares the meaning, not the exact wording. An English text therefore also finds a level with a German name, a synonym finds the intended level, and a related term finds the one that is closest in content.

The assignment takes effect when you upload an image in the [Media Center](../../manual_user/basic_concepts/Media_Center_Items.md#metadata_ai) and when you [import Markdown files into the Content Editor](../../manual_user/basic_concepts/Content_Editor/Editor_Import.md#markdown). The result appears in the field "Subjects" of the metadata and can be changed there. A taxonomy level that hangs on a media item or on a learning resource is called a subject there.

OpenOlat searches the taxonomies that are selected for the Media Center. You set these in the system administration under `Administration > Modules > Media Center` in the field "Linked taxonomies", see [Module Media Center: Taxonomy](Modules_Media_Center.md#taxonomy). If no taxonomy is selected there, OpenOlat searches the taxonomies that are selected under `Administration > Modules > Learning resource`. The overview under `Administration > Modules > Taxonomy` shows per taxonomy for which areas it is activated; in this case it shows "disabled" for the Media Center.

### Requirements {: #ai_matching_requirements}

The assignment via embedding model needs three settings in the AI module, see [External tools: AI module](External_Tools_AI.md#ai_functions):

* The AI feature "Taxonomy Matching (Embeddings)" is activated.
* An AI provider is selected that offers an embedding model.
* An embedding model is selected.

If one of these settings is missing, OpenOlat only assigns a level when the result of the AI is identical to the title or to the reference of the level. Upper and lower case does not matter.


### What the AI compares {: #ai_matching_maintenance}

The title and the description of a taxonomy level decide whether the AI finds it. You maintain both in the system administration under `Administration > Modules > Taxonomy` in the tab "Levels", not in the Media Center.

OpenOlat compares the result of the AI with three entries per taxonomy level, in German and in English:

* the title,
* the title together with the parent levels,
* the title, the parent levels and the description together.

The third entry is dropped when the level has no description. A level with a meaningful title and a description is therefore found more reliably than a level that only carries an abbreviation. Maintain both entries in the second language as well.

### Interplay of AI and subjects {: #ai_matching_interplay}

Which subject a media item receives depends on the trigger:

| Trigger | What OpenOlat assigns | What is needed for it |
|---|---|---|
| Button "Generate metadata with AI" when uploading an image | the best matching subject, exactly one | The AI feature "Image Description Generator" supplies what the image is about. |
| Import of a Markdown file into the Content Editor | all matching subjects, up to three per taxonomy | The same AI feature. The assignment runs in the background after saving. |
| Enter metadata manually | nothing | You select the subject yourself in the field "Subjects". |

The AI therefore supplies what the media item is about, and the taxonomy matching looks for the matching subject. Without the AI feature "Image Description Generator" this entry stays empty, and the taxonomy matching has nothing to compare. The assigned subject is a suggestion and can be changed in the metadata at any time.

If the field "Subjects" stays empty although the AI has generated title, description and tags, first check whether a taxonomy is selected for the Media Center, or, if none is selected there, in the system administration under `Administration > Modules > Learning resource`.

[To the top of the page ^](#module_taxonomy)

## Lost+found {: #lost_found}

"Lost+found" is the last tab of a taxonomy. If you delete a taxonomy level and do not select another level under "Merge in", OpenOlat places the documents from its folder in the document pool here, in a folder with the reference of the level.

!!! note "Note"
    A deleted taxonomy level cannot be restored.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Module Document pool >](Modules_Document_pool.md)<br>
[Question Bank: Overview >](../../manual_user/area_modules/Question_Bank/index.md)<br>
[e-Assessment Administration: ePortfolio >](eAssessment_ePortfolio.md)<br>
[Module Catalog >](Modules_Catalog_2.0.md)<br>
[Module Course Planner >](Modules_Course_Planner.md)<br>
[Module Media Center >](Modules_Media_Center.md)<br>
[Taxonomy: Areas >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md)<br>
[Taxonomy: Competences >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Competences.md)<br>
[Taxonomy >](../../manual_user/basic_concepts/Taxonomy_Concept/index.md)<br>
[Taxonomy: Subjects >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Subjects.md)<br>
[Portfolio - General Information >](../../manual_user/area_modules/Portfolio_General_Information.md)<br>
[Question Bank: Administration >](../../manual_user/area_modules/Question_Bank_Administration.md)<br>
[REST API >](REST_API.md)<br>
[Taxonomy: Catalog >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Catalog.md)<br>
[Catalog 2.0: Overview >](../../manual_user/area_modules/catalog2.0/index.md)<br>
[Information and settings for items in the Media Center >](../../manual_user/basic_concepts/Media_Center_Items.md)<br>
[Content Editor: Import >](../../manual_user/basic_concepts/Content_Editor/Editor_Import.md)<br>
[External tools: AI module >](External_Tools_AI.md)

**Further reading**<br>
[Import templates >](../../manual_user/basic_concepts/Import_Templates.md)

[To the top of the page ^](#module_taxonomy)