# Taxonomy: Catalog {: #taxonomy_catalog}

Anyone looking for an offer in the catalog often knows the discipline, but not the title of the course. With a taxonomy, you structure the catalog by discipline: people click their discipline or filter by it and see the matching offers. The prerequisite is that the taxonomy is selected for Learning resources / Catalog, see [Taxonomy: Areas](Taxonomy_Areas.md#area_settings), and that the courses and implementations carry [subjects](Taxonomy_Subjects.md#assign_subjects). They enter the catalog as soon as you create an [offer](../../area_modules/catalog2.0_angebote.md) for them.


## Launcher and microsite [:octicons-tag-16:{ title="from Release 17.0.0 (OO-6146)" }](https://track.frentix.com/issue/OO-6146){:target="_blank"} {: #launcher}

The start page of the catalog consists of sections, the launchers. A launcher of the type "Taxonomy level" shows taxonomy levels as tiles. System administrators define for the launcher which tiles these are. If they select a whole taxonomy, it shows the top step, in the example «Languages» and «STEM». If they select a single taxonomy level, it shows the levels directly below it, so for «Languages» it shows «German» and «English». How to set up the launcher is described in [Module Catalog: Launch page](../../../manual_admin/administration/Modules_Catalog_2.0.md#tab_start_page).

![The launcher Disciplines shows the taxonomy levels Languages and STEM as tiles with their teaser image](../assets/taxonomy_concept_launcher_v1_en.png){ class="shadow lightbox" title="Start page of the catalog · 2026.10.09" }

Clicking a tile opens the microsite of this taxonomy level. Its header shows the background image, the title of the level and, if the level has one, its level type. Below follow the description of the level and the tiles of its sublevels:

![The microsite STEM shows the background image in the header, below it the description and the tile of the sublevel Mathematics](../assets/taxonomy_concept_microsite_v1_en.png){ class="shadow lightbox" title="Microsite of the taxonomy level STEM in the catalog · 2026.10.09" }

Below the tiles, the microsite shows the offers with this subject and its sublevels. A [filter](#filters_catalog) can narrow them down to the subject itself. The diagram shows the whole path from the taxonomy tree to the offers.

![A taxonomy with subjects on courses becomes tiles on the catalog start page and microsites](../assets/taxonomy_concept_catalog_v2_en.svg){ class="shadow lightbox" title="From the taxonomy tree to the catalog page · 2026.12.23" }

Three rules determine what the launcher shows:

- **Only levels with offers**: A taxonomy level appears as a tile as soon as it or one of its sublevels has an offer in the catalog. If a tile is missing, assign this subject to a course with an offer.
- **Sequence**: The tiles appear in the order of the field "Order" of the taxonomy levels. Levels without an order follow alphabetically by title.
- **Images**: The tile shows the teaser image of the taxonomy level, the header of the microsite its background image. System administrators upload both images at the taxonomy level, see [Module Taxonomy: Teaser image](../../../manual_admin/administration/Modules_Taxonomy.md#level_teaser_image).

[To the top of the page ^](#taxonomy_catalog)


## Implementations in the catalog [:octicons-tag-16:{ title="from Release 20.0.0 (OO-8301)" }](https://track.frentix.com/issue/OO-8301){:target="_blank"} {: #catalog_course_planner}

Are courses and implementations to appear side by side on the microsite of a discipline? The subjects of the implementations come from the taxonomies of the Course Planner, whereas launchers and filters use the taxonomies of Learning resources / Catalog. Both sides therefore need the same taxonomy:

1. System administrators select the same taxonomy for the Course Planner and for Learning resources / Catalog, see [Setting per area](Taxonomy_Areas.md#area_settings).
2. Course planners assign the subject to the implementation, see [Assign a subject](Taxonomy_Subjects.md#assign_subjects).
3. Course planners create an offer for the implementation, see [Implementations: Catalog](../../area_modules/Course_Planner_Implementations/Catalog.md).

System administrators set up launchers and filters for these subjects as soon as the taxonomy is selected for Learning resources / Catalog.

![On the microsite English, the implementation Englisch Intensivwoche Herbst 2026 with its subject English appears above a course with the same subject](../assets/taxonomy_concept_catalog_course_planner_v1_en.png){ class="shadow lightbox" title="Microsite of the taxonomy level English in the catalog · 2026.10.09" }

[To the top of the page ^](#taxonomy_catalog)


## Filters in the catalog [:octicons-tag-16:{ title="from Release 17.2.0 (OO-6326)" }](https://track.frentix.com/issue/OO-6326){:target="_blank"} {: #filters_catalog}

In the catalog, people narrow the offers down to a subject with filters. Which filters the catalog shows is defined by system administrators in the system administration under `Administration > Modules > Catalog` in the segment "Filters". For taxonomies, there are two filter types:

- **Taxonomy level**: System administrators select a taxonomy level, for example «Languages». The filter is then called "Languages" in the catalog and offers all sublevels of it, with and without an offer.
- **Subjects**: This filter is called "Taxonomy sublevels" in the catalog and appears on a microsite as soon as one of its sublevels has an offer. On the microsite «Languages», people use it to choose between «Languages», «German» and «English». Available for selection are the level of the microsite and its sublevels with at least one offer. System administrators define whether the microsite shows the offers of the sublevels from the start when they set up the filter: in the field "Default" with the option "Show learning resources of taxonomy sublevels".

![On the microsite Languages, the filter Taxonomy sublevels is open and offers Languages, English and German, next to it is the filter Languages of the type Taxonomy level](../assets/taxonomy_concept_filter_catalog_v2_en.png){ class="shadow lightbox" title="Microsite of the taxonomy level Languages in the catalog · 2026.12.23" }

[To the top of the page ^](#taxonomy_catalog)


## Deselect a taxonomy [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9214)" }](https://track.frentix.com/issue/OO-9214){:target="_blank"} {: #deselect}

As long as a launcher of the type "Taxonomy level" on the start page of the catalog uses a taxonomy, it cannot be deselected in the system administration. OpenOlat then reports: "The taxonomy is still used in a launcher of the catalog and therefore cannot be deselected." Delete the launcher or set another taxonomy in it, see [Module Catalog: Launch page](../../../manual_admin/administration/Modules_Catalog_2.0.md#tab_start_page). This also applies to a launcher that is switched off or shows no tiles. Afterwards, the taxonomy can be deselected in the system administration under `Administration > Modules > Learning resource`.

[To the top of the page ^](#taxonomy_catalog)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Taxonomy: Areas >](Taxonomy_Areas.md)<br>
[Taxonomy: Subjects >](Taxonomy_Subjects.md)<br>
[Catalog 2.0 - Offers >](../../area_modules/catalog2.0_angebote.md)<br>
[Module Catalog >](../../../manual_admin/administration/Modules_Catalog_2.0.md)<br>
[Module Taxonomy >](../../../manual_admin/administration/Modules_Taxonomy.md)<br>
[Implementations: Catalog >](../../area_modules/Course_Planner_Implementations/Catalog.md)

**Further reading**<br>
[Taxonomy >](index.md)<br>
[Taxonomy: Competences >](Taxonomy_Competences.md)<br>
[Catalog 2.0: Overview >](../../area_modules/catalog2.0/index.md)<br>
[Catalog 2.0 - Management >](../../area_modules/catalog2.0_mgmt.md)

[To the top of the page ^](#taxonomy_catalog)
