# e-Assessment Administration: Question bank {: #question_bank}

With the question bank settings, system administrators decide which functions authors use in the question bank: lists, pools, groups, subjects, levels and, if required, a review process for questions. The settings apply to the whole platform and are located in the system administration under:<br>
`Administration > e-Assessment > Question bank`

Above the view there are seven buttons side by side, the segments "Question bank", "Info page", "Review process", "Subjects", "Pools", "Question types" and "Levels". The active segment is highlighted, a click on another one switches the view below.

Question bank managers also edit some of the settings in the [administration of the question bank managers](../../manual_user/area_modules/Question_Bank_Administration.md).

![Highlighted segment Question bank with the function switches, below them the highlighted section Rights question bank manager, in which you release settings to question bank managers](assets/eassessment_question_bank_settings_v1_en.png){ class="shadow lightbox" title="Segment Question bank in the system administration · 2026.10.26" }

## Question bank {: #tab-question-bank}

In the first segment "Question bank", you define which functions the question bank offers: whether the review process is switched on and whether lists, pools, groups and subjects are available. By default, the review process is switched off, while lists, pools, groups and subjects are switched on.

For example, if you switch off the lists, the question bank no longer shows any lists, and questions can no longer be added to lists. Questions that were in lists remain visible to their authors under "My questions" and are not deleted. If you switch the lists on again, the same questions as before are linked to the lists. The same applies to pools and groups.

A subject assigns a question to a discipline, for example "English". If the switch "Subjects" is switched on, a subject can be assigned to every question: the metadata of a question then show the field "Subject", the question lists the columns "Subject" and "Subject path". The path names the parent subjects, because subjects can be nested. If you switch on the review process, OpenOlat switches on the subjects as well. As long as the review process is switched on, the switch "Subjects" cannot be switched off.

How the review process works is described on the page [Question Bank Review Process](../../manual_user/area_modules/Question_Bank_Review_Process.md).

Below the switches, these settings follow:

  * Taxonomy: Shows the taxonomy that provides the subjects of the question bank. A taxonomy is a centrally maintained order of terms, for example disciplines. OpenOlat creates a taxonomy for the question bank itself at the first start, by default with the title "Question pool". The field only shows it, the selection cannot be changed. In the question bank, every taxonomy level of this taxonomy, i.e. every single term in it, is a subject. You edit the subjects themselves in the segment "Subjects". What a taxonomy is and how subjects and competences are related is explained on the page [Taxonomy](../../manual_user/basic_concepts/Taxonomy_Concept/index.md) in the user manual. Where new subjects for the question bank are created is shown there on the page [Taxonomy: Areas](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md#question_pool).
  * Selectable subjects: A competence links a person to a subject, for example because the person teaches the discipline. If "All subjects" is selected, any subject can be assigned to a question, regardless of one's own competences. If "Subjects with competence "teach" or "manage"" is selected, users assign questions only to the subjects in which they themselves have one of these competences. This selection takes effect when the review process is switched on. You assign the competences either in the system administration on the taxonomy level or in the user management in the "Competences" tab of the person, which OpenOlat shows when the "Taxonomy" module is switched on, see [Manage user settings](../usermanagement/Configure_User.md#competences). In the system administration, you assign the competence type "Manage" in the "Management" tab of the taxonomy level and "Teach" in the "Competences" tab:<br>
  `Administration > Modules > Taxonomy > "Title of the taxonomy" > Tab "Levels" > "Title of the taxonomy level"`
  * Create subject when importing: Questions can be added to the question bank via Excel import. For each question, the subject can come along as metadata. If this option is switched on, the import creates subjects that do not yet exist. A typo in the subject also creates a new subject. If it is switched off, the import creates no subjects. Administrators find questions without a subject in the Question bank site under `Question bank > Questions > Without subject`.
  * Levels: Switches on the levels, for example difficulty levels, that are created in the segment "Levels" and selected in the metadata of a question.
  * Delete questions when author deleted: When an account is deleted, the person is removed as author from all questions. If this option is switched on and the person is the only author of a question, the question is deleted as well. If the option is switched off, such questions remain in the question bank without an author. Administrators find them in the Question bank site under `Question bank > Questions > Without author` and can assign new authors to them.

The entry `Question bank > Questions` is visible to administrators. Question bank managers see it with the right "see all questions and edit the metadata", see [Rights question bank manager](#pool_manager_rights).

!!! tip "Tip"

    If you use "Subjects with competence "teach" or "manage"", it is recommended *not* to switch on the "Create subject when importing" option. This is the only way to avoid a wild growth of subjects and to keep control over the structure.

### Rights question bank manager {: #pool_manager_rights}

In the section "Rights question bank manager", you define what question bank managers are allowed to do in the question bank. You assign the role Question bank manager in the user management under:<br>
`User management > "Name of the person" > Roles`

Depending on the options switched on, question bank managers are allowed to:

  * see all questions and edit the metadata
  * change the status of a question
  * edit the settings "Review process", "Subjects", "Pools", "Question types" and "Levels", i.e. the segments of the same name on this page

Question bank managers edit the released settings in the Question bank site under `Question bank > Administration`.

## Info page {: #tab-info-page}

In the segment "Info page", you use "Create info page" to create a page that users see in the Question bank site on the top level "My question bank". For example, store an explanation of your organisation's review process there.

## Review process [:octicons-tag-16:{ title="from Release 12.3 (OO-3111)" }](https://track.frentix.com/issue/OO-3111) {: #tab-review-process}

In the segment "Review process", you define when a question counts as reviewed and who sees reviewed questions. The settings take effect when the switch "Review process" in the segment "Question bank" is switched on.

![Decision method Lower limit, two ratings per question, lower limit of four stars and visibility of final questions for managers and teachers](assets/eassessment_question_bank_review_process_v1_en.png){ class="shadow lightbox" title="Segment Review process in the system administration · 2026.12.24" }

  * Decision method: The decision method "Lower limit" is available for selection. It sets a question to the status "Final" if the minimum number of ratings is reached and all ratings are equal to or higher than the lower limit. If a rating is below the lower limit, it immediately sets the question to the status "Revision", even if the minimum number of ratings has not yet been reached.
  * Number of ratings per question: This many people must rate a question positively, i.e. with at least as many stars as the lower limit, for the question to change to the status "Final".
  * Lower limit for positive decision (the stars below "Number of ratings per question"): Every rating must have at least this number of stars. If someone awards fewer stars, the question changes directly to the status "Revision".
  * Visibility of final questions: Defines who sees the entry "Final" in the question bank and thus the questions in the status "Final". With "Manager", these are only persons with the competence "Manage" in the corresponding subject. With "Manager, Teacher", these are all persons with the competence "Teach" or "Manage" in the corresponding subject.

## Subjects {: #tab-subjects}

In the segment "Subjects", you maintain the subjects of the question bank, i.e. the taxonomy levels of its taxonomy. With "Create new taxonomy level" you add a subject. For a subordinate subject, open the parent subject and click "Create new taxonomy level" in its "Levels" tab. Select taxonomy levels in the list to edit them with "Merge", "Assign level type", "Move" or "Delete". A level type is the kind of a taxonomy level, for example "Discipline". It is the same taxonomy as in the system administration under `Administration > Modules > Taxonomy`, a change here also applies there. How to edit taxonomy levels is described on the page [Module Taxonomy](Modules_Taxonomy.md).

## Pools {: #tab-pools}

In the segment "Pools", you create, edit and delete pools. Pools as well as groups allow you to share questions with other people. With the checkbox "Public" of a pool, you define who has access:

  * **Public switched on**: All authors have access to the pool.
  * **Public switched off**: Only the owners of the pool have access.

## Question types {: #tab-question-types}

The segment "Question types" lists the [question types](../../manual_user/area_modules/Question_Bank_Question_Types/index.md) of OpenOlat. The way a question is built sets its question type, and you cannot change it on the individual question. For more information, also on the question type in the import, see [Question Bank: Administration](../../manual_user/area_modules/Question_Bank_Administration.md#type).

## Levels {: #tab-levels}

In the segment "Levels", you use "Create level" to create the levels that are available for selection in the metadata of a question, for example difficulty levels or competence levels. The levels appear when the switch "Levels" in the segment "Question bank" is switched on.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Question Bank: Administration >](../../manual_user/area_modules/Question_Bank_Administration.md)<br>
[Question Bank Review Process >](../../manual_user/area_modules/Question_Bank_Review_Process.md)<br>
[Taxonomy >](../../manual_user/basic_concepts/Taxonomy_Concept/index.md)<br>
[Taxonomy: Areas >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Question types >](../../manual_user/area_modules/Question_Bank_Question_Types/index.md)

**Further reading**<br>
[Question Bank: Overview >](../../manual_user/area_modules/Question_Bank/index.md)<br>
[Roles and Rights: Overview >](../../manual_user/basic_concepts/Roles_Rights/index.md)<br>
[Assign roles >](../usermanagement/Assign_roles.md)

[To the top of the page ^](#question_bank)

