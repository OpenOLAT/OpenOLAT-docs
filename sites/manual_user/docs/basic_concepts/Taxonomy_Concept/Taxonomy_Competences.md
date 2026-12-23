# Taxonomy: Competences {: #competences}

Anyone who wants to know who teaches, manages or masters a discipline finds this in the competences. A competence links a person with a taxonomy level.


## Competence types {: #competence_types}

The competence type says in which relation the person stands to this level.

| Competence type | Meaning | Where OpenOlat evaluates it |
|---|---|---|
| Target | The person aims for the competence. | for the person under "Competences" |
| Have | The person has the competence. As soon as a person assigns a competence to an entry in their [ePortfolio](../../area_modules/Portfolio_General_Information.md) in the field "Competences", OpenOlat automatically enters this competence for them. | in the ePortfolio for the entries, for the person under "Competences" |
| Teach | The person teaches the discipline and passes on their knowledge. | Question bank: access to the subjects |
| Manage | The person manages this part of the taxonomy. | Question bank: access to the subjects and to final questions; catalog: editing the taxonomy level in the catalog management |

A competence can carry an expiry date. After this date, OpenOlat no longer counts the competence when it checks access rights.

[To the top of the page ^](#competences)


## Access to the question bank and the document pool {: #competence_access}

Which subjects a person sees in the question bank is determined by their Teach and Manage competences. Whether they can assign questions only to these subjects is controlled by the setting "Selectable subjects". Who sees final questions is controlled by the setting "Visibility of final questions". Both settings are described on the page [e-Assessment Administration: Question bank](../../../manual_admin/administration/eAssessment_Question_bank.md). If the review process is switched on, these subjects also appear in the menu of the question bank under "My question bank", "Review" and "Final".

![A person with the Teach competence on the subject Englisch sees it in the menu of the question bank, the list shows the questions of this subject](../assets/taxonomy_concept_question_bank_v1_en.png){ class="shadow lightbox" title="Question bank, My question bank · 2026.10.09" }

For the document pool, system administrators define per level type which competence types may read, edit or manage the documents of the taxonomy levels of this type. They do this in the system administration under `Administration > Modules > Document pool` in the tab "Access permissions". The blocks of this tab are called competence type there, each one stands for a level type. More about it: [Module Document pool](../../../manual_admin/administration/Modules_Document_pool.md#tab_permissions).

[To the top of the page ^](#competences)


## Assign competences {: #assign_competences}

Competences come about in three ways:

- System administrators assign them in the system administration on a taxonomy level, the Manage competence in the tab "Management", the others in the tab "Competences": `Administration > Modules > Taxonomy > "Taxonomy title" > "Taxonomy level"`. For the taxonomies of the catalog, administrators also do this in the [catalog management](../../area_modules/catalog2.0_mgmt.md), in the same tabs.
- User managers, role managers and administrators assign them to a person in the user management: `User management > "Person" > Tab "Competences"`.
- The Have competence comes about in the ePortfolio as soon as a person assigns a competence to one of their entries.

[To the top of the page ^](#competences)


## View your own competences {: #own_competences}

Each person sees their own competences in the user tools under [Competences](../../personal_menu/Competences.md).

![Under My competences, the column Type shows for each competence whether the person aims for it, has it, teaches it or manages it](../assets/taxonomy_concept_competences_v1_en.png){ class="shadow lightbox" title="User tools, Competences · 2026.10.09" }

[To the top of the page ^](#competences)


## Competences in the ePortfolio [:octicons-tag-16:{ title="from Release 15.5.0 (OO-5178)" }](https://track.frentix.com/issue/OO-5178){:target="_blank"} {: #eportfolio}

Anyone who wants to record in the ePortfolio which competences an entry belongs to assigns competences to it: in the header of the entry next to "Competences" via "Add" or "Edit", or under "Edit metadata" in the field "Competences". The selection list shows the taxonomy and the path of each taxonomy level. Available for selection from the linked taxonomies are the taxonomy levels whose level type carries the setting "Competences", as well as levels without a level type. The linking only takes effect once system administrators activate the switch "Enable taxonomy linking" in the system administration under `Administration > e-Assessment > ePortfolio` and select at least one taxonomy. If competences disappear from portfolio entries, administrators have switched off the setting "Competences" on their level type. OpenOlat then removes all levels of this type from the entries.

![In the dialog Edit metadata of a portfolio entry, English is selected in the field Competences, the selection list shows the taxonomy level under the taxonomy Fächer with the path SPRACHEN / ENGLISCH](../assets/taxonomy_concept_eportfolio_v1_en.png){ class="shadow lightbox" title="ePortfolio, metadata of an entry · 2026.10.09" }

[To the top of the page ^](#competences)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Portfolio - General Information >](../../area_modules/Portfolio_General_Information.md)<br>
[e-Assessment Administration: Question bank >](../../../manual_admin/administration/eAssessment_Question_bank.md)<br>
[Module Document pool >](../../../manual_admin/administration/Modules_Document_pool.md)<br>
[Catalog 2.0 - Management >](../../area_modules/catalog2.0_mgmt.md)<br>
[Personal achievements/successes: Competences >](../../personal_menu/Competences.md)

**Further reading**<br>
[Taxonomy >](index.md)<br>
[Taxonomy: Areas >](Taxonomy_Areas.md)<br>
[Taxonomy: Subjects >](Taxonomy_Subjects.md)<br>
[Taxonomy: Catalog >](Taxonomy_Catalog.md)<br>
[Module Taxonomy >](../../../manual_admin/administration/Modules_Taxonomy.md)<br>
[Question Bank: Overview >](../../area_modules/Question_Bank/index.md)<br>
[Competences tags >](../../area_modules/Competences_tags.md)

[To the top of the page ^](#competences)
