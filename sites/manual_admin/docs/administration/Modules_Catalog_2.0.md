# Module Catalog {: #modul_catalog}

## Profile

Name | Catalog
---------|----------
Available since | Release 17.0 (OO-6145)
Default setting | Catalog V2
Controls | Which catalog users see: [Catalog 2.0](../../manual_user/area_modules/catalog2.0/index.md)

## What is the "Catalog" module for? {: #purpose}

System administrators define here whether users see a catalog and which one. The setting is located in the system administration under:<br>
`Administration > Modules > Catalog > Segment "Settings"`

## Settings {: #tab_settings}

Under Module "Catalog" three options are available: "No catalog", "Catalog V1" and "Catalog V2". As soon as a catalog is selected, there are several buttons side by side above the view, the segments. With "Catalog V1" these are "Settings" and "Configuration", with "Catalog V2" these are "Settings", "Launch page", "Filters" and "Layout". The active segment is highlighted, a click on another one switches the view below. With "No catalog", the page only shows the settings.

On a new installation, Catalog V2 is preset, and Catalog V1 including its catalog administration is switched off. After an update from an older version, the previous setting continues to apply. [:octicons-tag-16:{ title="from Release 21.0 (OO-9562)" }](https://track.frentix.com/issue/OO-9562)

If [Catalog V2](#config_catalog_v2) is activated, additional settings appear:

- **Taxonomy:** the [taxonomies](Modules_Taxonomy.md) of the catalog as links. You select them in the [Learning resource module](Modules_Learning_Resource.md#taxonomy).
- **Taxonomy editable by:** the option with the role Learning resource manager, see [Management of catalog V2](#v2_admin).
- **Sorting by priority:** the switch for the sort button in the lists.
- **Web catalog:** the switch for the [web catalog](#config_web-catalog).

The switch "Sorting by priority" adds the sort button to the lists of the catalog, as described in [Working with tables](../../manual_user/basic_concepts/Table_Concept.md#sorting). Its default criterion "Relevance" orders the offers first by their priority, then by start date, end date and title. The page [Catalog 2.0 - Sorting/order](../../manual_user/area_modules/catalog2.0_sort_offers.md#sorting_microsites_by_priority) describes the effect. [:octicons-tag-16:{ title="from Release 20.2 (OO-9039)" }](https://track.frentix.com/issue/OO-9039)

![Highlighted switch Sorting by priority with Catalog V2 active, web catalog switched on](assets/modules_catalog_tab_settings_v2_en.png){ class="shadow lightbox" title="Segment Settings in the Catalog module" }

### Migration from Catalog V1 to V2 [:octicons-tag-16:{ title="from Release 17.0 (OO-6148)" }](https://track.frentix.com/issue/OO-6148) {: #migration_v1_v2}

Whoever switches from Catalog V1 to Catalog V2 takes over the existing catalog structure with the migration. As long as the migration has not run, the segment "Settings" shows, with Catalog V2 active, a second section below the settings with the title "Migration". It consists of an explanatory text listing the objects to be migrated and the button "Start migration".

The button opens the confirmation dialog "Catalog 2.0 migration" with the question "Do you really want to start the migration?" and the buttons "Yes" and "No". After "Yes", OpenOlat migrates in the background:

- The catalog structure becomes a new taxonomy: title, short title and description of the catalog become the taxonomy, each category becomes a taxonomy level. The taxonomy then appears in the segment "Settings" under "Taxonomy" and in the system administration under `Administration > Modules > Taxonomy`.
- Titles, short titles and descriptions of the subcategories are shown on the microsites, the pages of the taxonomy levels in the catalog.
- Catalog images are displayed as rectangular tiles; the shape can be changed in the segment "Layout".
- The image of the top catalog level becomes the background image of the header of the launch page.
- [Launchers](#tab_start_page), the sections of the launch page, are created on the launch page: a launcher "Taxonomy level" for the new taxonomy, a launcher "Static text" with the description of the top catalog level and, if learning resources were placed directly on the top level, a launcher "Selected learning resources" with these learning resources.
- In the segment "Filters", the filter for the taxonomy levels is created if it does not exist yet.

While the migration runs, the notice "The migration is in progress." replaces the button. After completion, the "Migration" section disappears permanently; the migration can only be run once.


[To the top of the page ^](#modul_catalog)

---


## Configuration of Catalog V1 {: #config_catalog_v1}

Whoever works with Catalog V1 sets in the segment "Configuration" where the catalog appears and where new categories and entries are placed. It appears as soon as Catalog V1 is selected in the segment "Settings":

- **Catalog in its own site:** The catalog appears as a separate [site](../../manual_user/area_modules/index.md) in the main navigation.
- **Add multiple entries at once:** When you add learning resources to a category, you can select several learning resources at once.
- **Add new categories** and **Add new entries:** These drop-down lists set where new categories and new entries are placed. "Automatic sorting - Alphabetical" sorts them alphabetically, "Manual sorting - At the beginning" and "Manual sorting - At the end" place them at the beginning or at the end. With manual sorting, you can change the order by hand afterwards. A single category can deviate from this default in its own settings.

[To the top of the page ^](#modul_catalog)

---


## Configuration of Catalog V2 {: #config_catalog_v2}

### Launch page {: #tab_start_page}

What people see first on the launch page of the catalog, you put together from launchers in the segment "Launch page". Launchers are the configurable sections of the launch page, for example a row with the most recently published courses. With "Add launcher" you choose the launcher type.

OpenOlat selects the content of a launcher automatically according to the launcher type. The available launcher types are described below. By default, a launcher of the type "Recently published" is activated. The launcher types "Popular courses", "Recently published" and "Random" exist only once. If one of them has already been created, it is missing from the menu "Add launcher".

All launchers can be given a name in different languages. The name then appears as a header above the tiles. Launchers can also be released only for specific organizations. To do this, select "Restriction to organizations". In addition, you can specify separately whether a launcher is displayed in the internal and/or external catalog.

![Highlighted, opened menu Add launcher with all available launcher types in the segment Launch page, beside it the list of three configured launchers: where you choose the type of a new launcher](assets/modules_catalog_tab_settings_add_launcher_v1_en.png){ class="shadow lightbox" title="Segment Launch page in the Catalog module · 2026.12.07" }


#### Launcher type "Static text"

Static text can be added manually in this launcher.

#### Launcher type "Popular courses"

The order of the offers in this launcher is determined by the number of clicks on course elements during the last 28 days. Only courses with the status "Published" are taken into account.

#### Launcher type "Recently published"

The offers are sorted by publication date.

#### Launcher type "Random"

The offers of this launcher appear in random order.

#### Launcher type "Taxonomy level"

Taxonomy launchers use the subjects of the catalog. A subject is a taxonomy level that is assigned to a learning resource in its metadata ([Metadata, subject](../../manual_user/area_modules/catalog2.0_angebote.md#offer_metadata)). A click on a taxonomy level in the launcher opens its microsite, a page of the catalog of its own for this level. The microsite shows the sublevels and all courses assigned to this taxonomy level. OpenOlat selects the offers automatically according to the taxonomy level and sorts them alphabetically.<br>
When configuring this launcher, you use the "Type" field to define what the launcher refers to: [:octicons-tag-16:{ title="from Release 21.0 (OO-9431)" }](https://track.frentix.com/issue/OO-9431){:target="_blank"}<br>
**Taxonomy level:** Selection of a specific taxonomy level. The launcher shows the levels directly below the selected level.<br>
**Taxonomy:** Selection of a taxonomy from the taxonomies available for the catalog. The launcher shows the top levels of the selected taxonomy.

#### Launcher type "Selected learning resources"

The manually added learning resources can be sorted by clicking on the double arrows in front of the entries.

#### Launcher type "Selected implementations"

The manually added implementations can be sorted by clicking on the double arrows in front of the entries.

[To the top of the page ^](#modul_catalog)

---


### Filters [:octicons-tag-16:{ title="from Release 17.2 (OO-6326)" }](https://track.frentix.com/issue/OO-6326) {: #tab_filter}

So that people quickly find the right offer in a long list, they refine the list with filters or the search. In the segment "Filters" you define which filters are available on the microsites (the pages of the taxonomy levels) and the search results page. Depending on the configuration of OpenOlat, these filters are available: "Subjects", "Taxonomy level", "Offer type", "Implementation format", "Time period", "Execution period", "Location", "License", "Main language", "Learning resource type", "Author" and "Expenditure of work".

### Layout {: #tab_layout}

In the segment "Layout" you set the appearance of Catalog V2. In the "Header" section you adjust the "Title catalog" and upload the "Background image" for the header of the launch page.

Under "Style taxonomy level launchers" you choose the shape of the tiles of the microsites.

Under "Information displayed in card" you choose which details from the metadata appear on the cards of the launch page. You fill in the metadata in the respective learning resource:<br>
`Learning resource > Administration > Settings > Tab "Metadata"`

![Header with catalog title and background image upload (1324 x 240 px, maximum 2.0 MB), below the shape choice for the taxonomy tiles and the checklist of card information](assets/modules_catalog_tab_layout_v1_en.png){ class="shadow lightbox" title="Segment Layout in the Catalog module · 2026.11.03" }

[To the top of the page ^](#modul_catalog)

---

### Management of catalog V2 [:octicons-tag-16:{ title="from Release 17.1 (OO-6201)" }](https://track.frentix.com/issue/OO-6201) {: #v2_admin}

Catalog V2 is structured by the subjects of a taxonomy. Whoever maintains this structure opens it on the launch page of the catalog with the link "Catalog management". The [Module Taxonomy](Modules_Taxonomy.md) must be switched on. The link is visible to:

- administrators
- people with the management right for a subject
- people with the role [Learning resource manager](../../manual_user/basic_concepts/Roles/index.md#org), if this role is selected in the segment "Settings" under "Taxonomy editable by"

In the catalog management you select the current taxonomy, create and import new taxonomy levels and delete levels. The actions "Import taxonomy" and "Export taxonomy" are available to administrators and to the roles selected under "Taxonomy editable by".

If you delete a taxonomy level, OpenOlat removes its assignment from the learning resources. The learning resources are kept; for them to appear on a microsite again, assign another taxonomy level to them.

!!! warning "Attention"

    Changes to subjects, keywording and taxonomy can also affect other areas in which the taxonomy is used, for example ePortfolio entries, products and implementations in the Course Planner and the document pool.

![List of subjects with reference, creation date and number of sublevels](assets/modules_catalog_management2_v1_en.png){ class="shadow lightbox" title="Catalog management page · 2026.11.03" }

The right to manage a catalog or subject area section can be granted to different persons. Initially, administrators assign this right. In the catalog management, select the desired subject area section and then the "Management" tab. [:octicons-tag-16:{ title="from Release 20.1 (OO-8544)" }](https://track.frentix.com/issue/OO-8544)

![Management tab and Add manager button highlighted, no managers entered yet](assets/modules_catalog_management4_v1_en.png){ class="shadow lightbox" title="Taxonomy level Ski Jumping in the catalog management · 2026.11.03" }

The following applies to users with this right:

- **Editing:** They can edit, move or delete elements within the taxonomy levels or create new sub-levels.
- **Inheritance:** Anyone who has rights at a higher level (e.g. at institute level) may automatically edit the levels below (e.g. study programs).
- **Passing on:** These rights can be passed on from top to bottom.<br>
Example: An administrator gives a person the rights for a taxonomy level below (e.g. faculty). This person can then give similar rights to others within this faculty: even for subordinate areas.


Taxonomies, level types (kinds of taxonomy levels, for example "Subject") and competences (links between people and taxonomy levels) are managed in the system administration, see [Module Taxonomy](Modules_Taxonomy.md):<br>
`Administration > Modules > Taxonomy`

[To the top of the page ^](#modul_catalog)

---


## Creation of suitable image material for the catalog {: #pictures_for_the_catalog}

So that images in the catalog are not cropped in the wrong place, choose size and crop to match their place. The following sections give the image sizes and show what OpenOlat does with other dimensions. Place the schemas as a guide over your image in your graphics program to choose the right crop.

### Background images {: #background_images}

Image dimensions of 1324 x 240 px are recommended for the backgrounds of the taxonomy subpages and the launch page. The maximum file size for the upload is 2.0 MB for the launch page and 5.0 MB for a taxonomy level. If the image is higher than 240 px, OpenOlat takes a suitable section from the centre. You upload the background image of a taxonomy level in the catalog management at the level in the "Metadata" tab in the "Background image" field. The background image for the launch page is in the segment "Layout".

The crop guides show which section of the image OpenOlat displays on a mobile phone and on a laptop:

**Background for the launch page**

![Crop guide for the background image: full width 1324x240 px, mobile crop 340x240 px, laptop crop 1024x240 px, search and title text zone approx. 500x60 px](assets/catalog_background_start.png){ class="shadow lightbox" title="Background image of the launch page" }

**Background for the taxonomy levels**

![Crop guide for the taxonomy background image: full width 1324x240 px, mobile crop 340x240 px, laptop crop 1024x240 px, semi-transparent text bar top left](assets/catalog_background_taxonomy.png){ class="shadow lightbox" title="Background image of a taxonomy level" }

### Taxonomy launcher images {: #taxonomy_launcher_images}

Whether the tiles of a taxonomy launcher are rectangular or square, you define in the segment "Layout" under "Style taxonomy level launchers". Rectangular tiles have an aspect ratio of 2.4 to 1, an image of 240 x 100 px gives the best results. Square tiles have an aspect ratio of 1 to 1. You upload the image of a taxonomy level in the catalog management at the level in the "Metadata" tab in the "Teaser image" field. A semi-transparent bar with the title of the level lies over the bottom edge of the image.

**Rectangle**

![Schema of the rectangular tile: teaser image 240 x 100 px, at the bottom a semi-transparent title bar of approx. 36 px](assets/catalog_taxteaser_en.png){ class="shadow lightbox" title="Rectangular tile of a taxonomy level · 2026.11.03" }

**Square**

![Schema of the square tile with semi-transparent title bar at the bottom](assets/catalog_taxteaser_square.png){ class="shadow lightbox" title="Square tile of a taxonomy level" }

### Course images {: #course_images}

You set course images directly in the course. They should not exceed the dimensions 570 x 380 px, otherwise OpenOlat also takes a suitable section from the centre here.

![Schema of the course image with the recommended size of 570x380 px](assets/catalog_course.png){ class="shadow lightbox" title="Course image in the catalog" }

[To the top of the page ^](#modul_catalog)

---

## Configuration of the Web catalog [:octicons-tag-16:{ title="from Release 20.0 (OO-8002)" }](https://track.frentix.com/issue/OO-8002) {: #config_web-catalog}

The web catalog is a catalog mirrored to the outside, which can also be accessed by persons who are not yet registered in OpenOlat. OpenOlat only guides visitors through the registration process when they book a course.

You switch on the web catalog in the segment "Settings" with the switch "Web catalog". The switch appears when Catalog V2 is selected there. With the switch "Link on login site", a link appears on the login page through which the web catalog can be reached without logging in.

With the switch "Web catalog temporarily disabled" you switch off the web catalog temporarily. Visitors then see the message "Catalog temporarily not available" instead of the offers.

You enter the name of your organisation for the page titles of the web catalog in the module "SEO / OAI-PMH metadata". Which page titles, descriptions and preview images the web catalog passes on to search engines and shows when a link is shared is described under [Module SEO / OAI-PMH metadata: Page titles and link preview in the web catalog](Modules_OAI.md#web_catalog_preview). [:octicons-tag-16:{ title="from Release 21.1.3 (OO-10078)" }](https://track.frentix.com/issue/OO-10078)

![With Catalog V2 selected, highlighted: the switches Web catalog, Web catalog temporarily disabled and Link on login site](assets/modules_catalog_web-catalog_v2_en.png){ class="shadow lightbox" title="Web catalog in the segment Settings · 2026.11.03" }

[To the top of the page ^](#modul_catalog)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Catalog 2.0: Overview >](../../manual_user/area_modules/catalog2.0/index.md)<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Catalog 2.0 - Sorting/order >](../../manual_user/area_modules/catalog2.0_sort_offers.md)<br>
[Sites and modules >](../../manual_user/area_modules/index.md)<br>
[Roles and Rights: Which roles are available? >](../../manual_user/basic_concepts/Roles/index.md)<br>
[Module SEO / OAI-PMH metadata >](Modules_OAI.md)<br>
[Module Learning resource >](Modules_Learning_Resource.md)<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Working with tables >](../../manual_user/basic_concepts/Table_Concept.md)

**Further reading**<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#modul_catalog)
