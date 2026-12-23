# Taxonomy: Competences {: #competences}

Do you want to record who teaches English, or open the questions and documents of a discipline to a person? Competences control both. A competence links a person with a taxonomy level, for example with the discipline "English".


## Competence types {: #competence_types}

The competence type says in which relation the person stands to the taxonomy level:

| Competence type | Meaning | Where OpenOlat evaluates it |
|---|---|---|
| Target | The person aims for the competence. | for the person under "Competences", depending on the setting access to documents in the document pool |
| Have | The person has the competence. As soon as a person assigns a competence to an entry in their [ePortfolio](../../area_modules/Portfolio_General_Information.md) in the field "Competences", OpenOlat automatically enters this competence for them. | in the ePortfolio for the entries, for the person under "Competences", depending on the setting access to documents in the document pool |
| Teach (in some settings "Teacher") | The person teaches the discipline and passes on their knowledge. | access to subjects in the question bank, depending on the setting to documents in the document pool |
| Manage | The person manages this part of the taxonomy. | access to subjects in the question bank, depending on the setting to documents in the document pool, editing the taxonomy level in the catalog management |

A competence can carry an expiration date. It opens access up to this date.

For access, a competence on a taxonomy level also applies to its sublevels: anyone who teaches «Languages» also teaches «German» and «English».

[To the top of the page ^](#competences)


## Access to the question bank and the document pool {: #competence_access}

In the **question bank**, competences take effect as soon as the review process is switched on, in which authors review each other's questions. People with the Teach or Manage competence then see their subjects in the menu under "My question bank" and "Review". The questions that have passed the review are listed under "Final". Two settings in the system administration control the details, see [e-Assessment Administration: Question bank](../../../manual_admin/administration/eAssessment_Question_bank.md):

- **"Selectable subjects"**: whether people assign their questions to all subjects or only to those they teach or manage
- **"Visibility of final questions"**: whether "Final" only appears with the Manage competence or also with Teach

![A person with the Teach competence on the subject Englisch sees it in the menu of the question bank when the review process is switched on, the list shows the questions of this subject](../assets/taxonomy_concept_question_bank_v1_en.png){ class="shadow lightbox" title="Question bank, My question bank · 2026.10.09" }

If the review process is switched off, everyone can assign their questions to any subject.

In the **document pool**, competences open the access to the documents of a taxonomy level. System administrators define per level type which competence type may read documents and which may also upload them, in the system administration under `Administration > Modules > Document pool` in the tab "Access permissions". Each block of this tab belongs to a level type. More about it: [Module Document pool](../../../manual_admin/administration/Modules_Document_pool.md#tab_permissions).

[To the top of the page ^](#competences)


## Assign competences {: #assign_competences}

Who assigns competences depends on where you work. Three of the four ways work without system administrators:

- **In the user management, on the person:** User managers, role managers and administrators open `User management > "Person" > Tab "Competences"` and click the button of the competence type, for example Add "Teach".
- **In the system administration, on the taxonomy level:** System administrators open `Administration > Modules > Taxonomy > "Taxonomy title" > "Taxonomy level"`. They assign the Manage competence in the tab "Management", the others in the tab "Competences".
- **In the [catalog management](../../area_modules/catalog2.0_mgmt.md), on the taxonomy level:** Administrators and learning resource managers authorized to do so use the same tabs, for the taxonomies that are selected for Learning resources / Catalog.
- **In the ePortfolio, by the person themselves:** The Have competence comes about as soon as a person assigns a competence to one of their entries, see [Competences in the ePortfolio](#eportfolio).

[To the top of the page ^](#competences)


## View your own competences {: #own_competences}

Each person sees their own competences in the user tools under [Competences](../../personal_menu/Competences.md).

![Under My competences, the column Type shows for each competence whether the person aims for it, has it, teaches it or manages it](../assets/taxonomy_concept_competences_v1_en.png){ class="shadow lightbox" title="User tools, Competences · 2026.10.09" }

[To the top of the page ^](#competences)


## Competences in the ePortfolio [:octicons-tag-16:{ title="from Release 15.5.0 (OO-5178)" }](https://track.frentix.com/issue/OO-5178){:target="_blank"} {: #eportfolio}

Prerequisite: System administrators have activated the switch "Enable taxonomy linking" in the system administration under `Administration > e-Assessment > ePortfolio` and selected at least one taxonomy.

Anyone who wants to record in the ePortfolio which competences an entry belongs to assigns competences to it:

- in the header of the entry next to "Competences" via "Add" or "Edit"
- under "Edit metadata" in the field "Competences", as in the image

The selection list shows the taxonomy and the path of each taxonomy level. Available for selection are taxonomy levels whose level type carries the setting "Competences", and taxonomy levels without a level type.

![In the dialog Edit metadata of a portfolio entry, English is selected in the field Competences, the selection list shows the taxonomy level under the taxonomy Fächer with the path SPRACHEN / ENGLISCH](../assets/taxonomy_concept_eportfolio_v1_en.png){ class="shadow lightbox" title="ePortfolio, metadata of an entry · 2026.10.09" }

!!! warning "Attention"

    If administrators switch off the setting "Competences" on a level type, OpenOlat removes all taxonomy levels of this type from the existing portfolio entries.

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
