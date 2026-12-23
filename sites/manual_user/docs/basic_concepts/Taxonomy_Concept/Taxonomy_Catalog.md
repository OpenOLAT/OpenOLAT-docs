# Taxonomy: Catalog {: #taxonomy_catalog}


## Launcher and microsite [:octicons-tag-16:{ title="from Release 17.0.0 (OO-6146)" }](https://track.frentix.com/issue/OO-6146){:target="_blank"} {: #launcher}

In the catalog, the taxonomy becomes a navigation through which people find offers by discipline. The start page of the catalog consists of sections, the launchers. A launcher of the type "Taxonomy level" shows taxonomy levels as tiles. In the field "Type", system administrators choose whether the launcher refers to a whole taxonomy or to a single taxonomy level. The launcher shows their direct sublevels, see [Module Catalog: Tab Launch page](../../../manual_admin/administration/Modules_Catalog_2.0.md#tab_start_page).

![The launcher Disciplines shows the taxonomy levels Languages and STEM as tiles with their teaser image](../assets/taxonomy_concept_launcher_v1_en.png){ class="shadow lightbox" title="Start page of the catalog · 2026.10.09" }

Clicking a tile opens the microsite of this taxonomy level. Its header shows the background image, the title of the level and, if the level has one, its level type. Below follow the description of the level, the tiles of its sublevels and the offers with this subject.

![The microsite STEM shows the background image in the header, below it the description and the tile of the sublevel Mathematics](../assets/taxonomy_concept_microsite_v1_en.png){ class="shadow lightbox" title="Microsite of the taxonomy level STEM in the catalog · 2026.10.09" }

![A taxonomy with subjects on courses becomes tiles on the catalog start page and microsites](../assets/taxonomy_concept_catalog_v1_en.svg){ class="shadow lightbox" title="From the taxonomy tree to the catalog page · 2026.10.08" }

Three rules determine what the launcher shows:

- **Only levels with offers**: If you do not see a taxonomy level as a tile in the launcher or on a microsite, neither it nor any of its sublevels has an offer in the catalog. The tile appears as soon as an offer carries this subject.
- **Sequence**: The tiles appear in the order of the field "Order" of the taxonomy levels. Levels without an order follow alphabetically by title.
- **Images**: The tile shows the teaser image of the taxonomy level, the header of the microsite its background image. Both images belong to the taxonomy level, see [Module Taxonomy](../../../manual_admin/administration/Modules_Taxonomy.md).

[To the top of the page ^](#taxonomy_catalog)


## Implementations in the catalog [:octicons-tag-16:{ title="from Release 20.0.0 (OO-8301)" }](https://track.frentix.com/issue/OO-8301){:target="_blank"} {: #catalog_course_planner}

Anyone who wants to make courses and implementations findable in the catalog by the same subjects selects the same taxonomy in both areas. Implementations appear as offers in the catalog; their subjects come from the taxonomies of the Course Planner. Launchers and filters of the catalog only offer taxonomy levels from the taxonomies that are selected for Learning resources / Catalog. If you cannot set up a launcher or a filter in the catalog for the subjects of implementations, the taxonomy is only selected in the Course Planner. Select it additionally for Learning resources / Catalog.

![On the microsite English, the implementation Englisch Intensivwoche Herbst 2026 with its subject English appears next to a course with the same subject](../assets/taxonomy_concept_catalog_course_planner_v1_en.png){ class="shadow lightbox" title="Microsite of the taxonomy level English in the catalog · 2026.10.09" }

[To the top of the page ^](#taxonomy_catalog)


## Filters in the catalog [:octicons-tag-16:{ title="from Release 17.2.0 (OO-6326)" }](https://track.frentix.com/issue/OO-6326){:target="_blank"} {: #filters_catalog}

In the catalog, people narrow the offers down to a subject with filters. Which filters the catalog shows is defined by system administrators in the system administration under `Administration > Modules > Catalog` in the tab "Filters". For taxonomies, there are two filter types:

- **Taxonomy level**: The filter carries the title of a selected taxonomy level and offers all its sublevels for selection, including sublevels without an offer.
- **Subjects**: The filter appears on a microsite as "Taxonomy sublevels" as soon as a sublevel of the opened taxonomy level has an offer. It offers the opened taxonomy level and the sublevels to which at least one offer is assigned. With the option "Show learning resources of taxonomy sublevels" in the field "Default", system administrators define whether the microsite shows the offers of the sublevels from the start.

![On the microsite Languages, the filter Subjects is open and offers Languages, English and German, next to it is the filter Languages of the type Taxonomy level](../assets/taxonomy_concept_filter_catalog_v1_en.png){ class="shadow lightbox" title="Microsite of the taxonomy level Languages in the catalog · 2026.10.09" }

[To the top of the page ^](#taxonomy_catalog)


## Deselect a taxonomy [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9214)" }](https://track.frentix.com/issue/OO-9214){:target="_blank"} {: #deselect}

If you see the message "The taxonomy is still used in a launcher of the catalog and therefore cannot be deselected." in the system administration, this taxonomy is set in a launcher of the type "Taxonomy level" on the start page of the catalog. Delete this launcher or set another taxonomy in it, see [Module Catalog: Tab Launch page](../../../manual_admin/administration/Modules_Catalog_2.0.md#tab_start_page). Afterwards, the taxonomy can be deselected in the system administration under `Administration > Modules > Learning resource`. Switching a launcher off or leaving it without tiles is not enough.

[To the top of the page ^](#taxonomy_catalog)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Module Catalog >](../../../manual_admin/administration/Modules_Catalog_2.0.md)<br>
[Module Taxonomy >](../../../manual_admin/administration/Modules_Taxonomy.md)

**Further reading**<br>
[Taxonomy >](index.md)<br>
[Taxonomy: Areas >](Taxonomy_Areas.md)<br>
[Taxonomy: Subjects >](Taxonomy_Subjects.md)<br>
[Taxonomy: Competences >](Taxonomy_Competences.md)<br>
[Catalog 2.0: Overview >](../../area_modules/catalog2.0/index.md)<br>
[Catalog 2.0 - Offers >](../../area_modules/catalog2.0_angebote.md)<br>
[Catalog 2.0 - Management >](../../area_modules/catalog2.0_mgmt.md)

[To the top of the page ^](#taxonomy_catalog)
