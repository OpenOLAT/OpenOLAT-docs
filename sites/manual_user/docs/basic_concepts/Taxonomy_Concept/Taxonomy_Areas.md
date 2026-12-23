# Taxonomy: Areas {: #areas}


## Two steps to the subjects {: #two_steps}

For subjects to be available for selection in an area, two steps are needed in the system administration:

1. Create a taxonomy and create taxonomy levels in it, under `Administration > Modules > Taxonomy`. The question bank is the exception: for it, OpenOlat has already created the taxonomy "Question pool", initially without taxonomy levels, see [Question bank](#question_pool).
2. Select the taxonomy in each area in which it is to apply. Each area has its own setting for this, see [Setting per area](#area_settings).

[To the top of the page ^](#areas)


## If subjects are missing {: #missing_subjects}

If you see no subjects for selection in an area, system administrators have not yet selected a taxonomy there, or the selected taxonomy does not have any taxonomy levels yet. For courses, this is the area "Learning resources / Catalog". In this case, contact your organisation. Which taxonomy is selected in which areas is shown in the overview in the system administration under `Administration > Modules > Taxonomy` for all six areas. [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

[To the top of the page ^](#areas)


## Setting per area {: #area_settings}

System administrators select the taxonomy individually in these six areas:

| Area | What the taxonomy is used for | Where system administrators select it in the system administration |
|---|---|---|
| Learning resources / Catalog | Subjects of learning resources; launchers (sections of the catalog start page) and filters in the catalog | `Administration > Modules > Learning resource`, field "Taxonomy", several taxonomies possible |
| Course Planner | Subjects of implementations and elements | `Administration > Modules > Course Planner`, field "Linked taxonomies", several taxonomies possible |
| Question bank | Subjects of questions | `Administration > e-Assessment > Question bank`, switch "Subjects". The field "Taxonomy" shows the taxonomy "Question pool", it is permanently assigned. |
| ePortfolio | Competences in portfolio entries | `Administration > e-Assessment > ePortfolio`, switch "Enable taxonomy linking" and field "Linked taxonomies" |
| Media Center | Field "Subjects" of a media item | `Administration > Modules > Media Center`, field "Linked taxonomies"; without a selection, the taxonomies of Learning resources / Catalog apply |
| Document pool | Folder structure of the document pool, one folder per taxonomy level; the competences control the access | `Administration > Modules > Document pool`, field "Taxonomy", one taxonomy |

The areas do not share their selection. What is selected for Learning resources / Catalog is not automatically available in the Course Planner. Anyone who wants to sort courses, implementations and media by the same disciplines selects the same taxonomy in each of these areas.

Three further functions have no setting of their own. They use the taxonomy of an area from the table. Subjects are therefore only available there if this area has selected a taxonomy:

- **Events**: If an event belongs to a course, the taxonomies of Learning resources / Catalog apply. If it belongs to an implementation, the taxonomies of the Course Planner apply.
- **Course element "Practice"**: It uses the taxonomy of the question bank.
- **Quality management**: A data collection takes over the subjects of the course or of the element in the Course Planner it belongs to.

![Six areas with their own taxonomy setting and three functions that take over their taxonomies: where a taxonomy takes effect once it is selected](../assets/taxonomy_concept_areas_v3_en.svg){ class="shadow lightbox" title="Areas that use a taxonomy · 2026.12.07" }

[To the top of the page ^](#areas)


## Question bank {: #question_pool}

OpenOlat creates the taxonomy "Question pool" for the question bank. It is initially empty and cannot be replaced by another one. Its taxonomy levels are called subjects in the question bank. With "Create new taxonomy level" they are created in three places: system administrators create them in the system administration under `Administration > Modules > Taxonomy` in the taxonomy "Question pool" and under `Administration > e-Assessment > Question bank` in the tab "Subjects", administrators in the question bank under `Question bank > Administration > Subject`. In the question bank, [question bank managers](../../../manual_admin/administration/eAssessment_Question_bank.md#pool_manager_rights) may also do this if system administrators allow them to edit the settings "Subjects". New subjects can be added at any time. In the other areas, the taxonomy "Question pool" is available for selection like any other taxonomy.

[To the top of the page ^](#areas)


## Media Center {: #media_center}

If the overview in the system administration under `Administration > Modules > Taxonomy` shows "disabled" for the Media Center, but media still receive subjects, no taxonomy is linked for the Media Center. It then uses the taxonomies of Learning resources / Catalog.

[To the top of the page ^](#areas)


## Setup {: #setup}

How system administrators create a taxonomy, create level types and taxonomy levels, assign competences and import taxonomies is described on the page [Module Taxonomy](../../../manual_admin/administration/Modules_Taxonomy.md) in the administration manual. The selection of the taxonomy per area is described on the pages of the individual modules:

- [Module Learning resource](../../../manual_admin/administration/Modules_Learning_Resource.md)
- [Module Course Planner](../../../manual_admin/administration/Modules_Course_Planner.md#linked_taxonomies)
- [e-Assessment Administration: Question bank](../../../manual_admin/administration/eAssessment_Question_bank.md)
- [e-Assessment Administration: ePortfolio](../../../manual_admin/administration/eAssessment_ePortfolio.md#taxonomy_linking)
- [Module Media Center](../../../manual_admin/administration/Modules_Media_Center.md#taxonomy)
- [Module Document pool](../../../manual_admin/administration/Modules_Document_pool.md#tab_document_pool)

System administrators set up the launchers and filters of the catalog in the system administration under `Administration > Modules > Catalog`, see [Module Catalog](../../../manual_admin/administration/Modules_Catalog_2.0.md).

[To the top of the page ^](#areas)


## Further information {: #further_information}

**Mentioned on this page**<br>
[e-Assessment Administration: Question bank >](../../../manual_admin/administration/eAssessment_Question_bank.md)<br>
[Module Taxonomy >](../../../manual_admin/administration/Modules_Taxonomy.md)<br>
[Module Learning resource >](../../../manual_admin/administration/Modules_Learning_Resource.md)<br>
[Module Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[e-Assessment Administration: ePortfolio >](../../../manual_admin/administration/eAssessment_ePortfolio.md)<br>
[Module Media Center >](../../../manual_admin/administration/Modules_Media_Center.md)<br>
[Module Document pool >](../../../manual_admin/administration/Modules_Document_pool.md)<br>
[Module Catalog >](../../../manual_admin/administration/Modules_Catalog_2.0.md)

**Further reading**<br>
[Taxonomy >](index.md)<br>
[Taxonomy: Subjects >](Taxonomy_Subjects.md)<br>
[Taxonomy: Catalog >](Taxonomy_Catalog.md)<br>
[Taxonomy: Competences >](Taxonomy_Competences.md)<br>
[Question Bank: Administration >](../../area_modules/Question_Bank_Administration.md)<br>
[Course Element "Practice" >](../../learningresources/Course_Element_Practice.md)

[To the top of the page ^](#areas)
