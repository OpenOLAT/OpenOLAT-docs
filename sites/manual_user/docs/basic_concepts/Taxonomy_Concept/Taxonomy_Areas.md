# Taxonomy: Areas {: #areas}

Are you looking for the field "Subjects" in a course, or is a discipline missing in it? Usually a setting is missing: a taxonomy only takes effect where it is selected. Six areas of OpenOlat each have a setting of their own for this. This way, the catalog can be sorted by discipline and the ePortfolio by competence.


## Two steps to the subjects {: #two_steps}

To make subjects available for selection in an area, system administrators proceed as follows in the system administration:

1. Create a taxonomy under `Administration > Modules > Taxonomy` and create taxonomy levels in it.
2. Select the taxonomy in each area in which it is to apply. Each area has its own setting for this, see [Setting per area](#area_settings).

For the question bank, the taxonomy is already created and selected, see [Question bank](#question_pool).

[To the top of the page ^](#areas)


## If subjects are missing {: #missing_subjects}

If the subjects are missing in an area, there are two possible causes: no taxonomy is selected for the area yet, or the selected taxonomy is still empty. For courses, the relevant area is "Learning resources / Catalog". Contact your organisation so that system administrators select or complete the taxonomy.

System administrators check both in the system administration: the overview under `Administration > Modules > Taxonomy` shows for all six areas which taxonomy is selected in which areas. [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

[To the top of the page ^](#areas)


## Setting per area {: #area_settings}

These six areas have a setting of their own. An implementation in the Course Planner can consist of several elements, for example modules; these carry subjects as well.

| Area | What the taxonomy is used for | Where system administrators select it in the system administration |
|---|---|---|
| Learning resources / Catalog | Subjects of learning resources; launchers (sections of the catalog start page) and filters in the catalog | `Administration > Modules > Learning resource`, field "Taxonomy", several taxonomies possible |
| Course Planner | Subjects of implementations and elements | `Administration > Modules > Course Planner`, field "Linked taxonomies", several taxonomies possible |
| Question bank | Subjects of questions | `Administration > e-Assessment > Question bank`, switch "Subjects". The field "Taxonomy" shows the taxonomy "Question pool", it is permanently assigned. |
| ePortfolio | Competences in portfolio entries | `Administration > e-Assessment > ePortfolio`, switch "Enable taxonomy linking" and field "Linked taxonomies" |
| Media Center | Field "Subjects" of a media item | `Administration > Modules > Media Center`, field "Linked taxonomies"; without a selection, the taxonomies of Learning resources / Catalog apply |
| Document pool | Folder structure of the document pool, one folder per taxonomy level; the competences control the access | `Administration > Modules > Document pool`, field "Taxonomy", one taxonomy |

Each area has its own selection. Anyone who wants to sort courses, implementations and media by the same disciplines selects the same taxonomy in each of these areas. If OpenOlat reports when you deselect a taxonomy that a launcher of the catalog still uses it, the section [Deselect a taxonomy](Taxonomy_Catalog.md#deselect) helps.

Three further functions take over the taxonomy of an area from the table. Subjects are available there as soon as a taxonomy is selected for this area:

- **Events**: If an event belongs to a course, the taxonomies of Learning resources / Catalog apply. If it belongs to an implementation, the taxonomies of the Course Planner apply.
- **Course element "Practice"**: It uses the taxonomy of the question bank.
- **Quality management**: A data collection, i.e. a survey, takes over the subjects of the course or of the element in the Course Planner it belongs to.

![Six areas with their own taxonomy setting and three functions that take over their taxonomies: where a taxonomy takes effect once it is selected](../assets/taxonomy_concept_areas_v3_en.svg){ class="shadow lightbox" title="Areas that use a taxonomy · 2026.12.07" }

[To the top of the page ^](#areas)


## Question bank {: #question_pool}

OpenOlat itself creates an empty taxonomy for the question bank. It is called "Question pool" and is permanently assigned to the question bank. Every taxonomy level in it is a subject in the question bank. So that authors can assign subjects to their questions, system administrators switch on the switch "Subjects" in the system administration under `Administration > e-Assessment > Question bank`.

New subjects are created with "Create new taxonomy level" in three places:

- System administrators in the system administration under `Administration > Modules > Taxonomy` in the taxonomy "Question pool"
- System administrators in the system administration under `Administration > e-Assessment > Question bank` in the segment "Subjects"
- Administrators in the question bank under `Question bank > Administration > Subject`. [Question bank managers](../../../manual_admin/administration/eAssessment_Question_bank.md#pool_manager_rights) may also do this here if system administrators allow them to edit the settings "Subjects".

If the same disciplines are to apply in another area as in the question bank, system administrators select the taxonomy "Question pool" there.

[To the top of the page ^](#areas)


## Media Center {: #media_center}

Without a selection of its own, the Media Center uses the taxonomies of Learning resources / Catalog. Media then receive subjects even if the overview in the system administration under `Administration > Modules > Taxonomy` shows "disabled" for the Media Center. If other disciplines are to apply to media, system administrators select a taxonomy under `Administration > Modules > Media Center` in the field "Linked taxonomies".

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
