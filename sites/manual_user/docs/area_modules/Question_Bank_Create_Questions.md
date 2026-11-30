# Question Bank: Create Questions {: #create_questions}

![The question items marked as favorites with type, format and status, above them the filters and the actions for test, lists, export and sharing, so you find marked questions again quickly](assets/question_create_favorites_v1_en.png){ class="shadow lightbox" title="My favorites area in the question bank · 2026.11.04" }

## Overview of available questions {: #question_list}

The table shows the questions stored in the question bank. You choose which columns it shows using the cogwheel symbol.

You can mark particularly relevant questions as favorites and find them again quickly. Another option is to organize several questions in lists and thus create an individual order for your questions.

You can create or import questions in the "My questions" area, in a list or in a group share. OpenOlat stores each question item under "My questions" and references it at the respective location.

An overview of the question types that can be created and imported can be found on the page [Question types](Question_Bank_Question_Types/index.md).

[To the top of the page ^](#create_questions)

## Create questions in the question bank [:octicons-tag-16:{ title="from Release 9.0.0 (OO-533)" }](https://track.frentix.com/issue/OO-533){:target="_blank"} {: #create}

With the "Create question" button you create a new question in QTI 2.1 format in the question bank. OpenOlat saves it directly for further use.

![Create question dialog with the fields Title, Type and Subject, so you see what a new question needs](assets/question_create_types_v1_en.png){ class="shadow lightbox" title="Create question dialog in the question bank · 2026.11.04" }

In the dialog "Create question" you enter a title and then select the question type and, if available, the subject. The "Type" field offers 16 question types in QTI 2.1 format, in this order: "Single choice", "Multiple choice", "Kprim", "Match", "Drag and Drop", "True/false", "Gap FIB text", "Gap FIB numerical", "Gap with dropdown", "Gap mixed", "Hotspot", "Essay", "Upload file", "Drawing", "Hottext" and "Order". You then take the questions created in this way into the learning resource "Test".

[To the top of the page ^](#create_questions)

## Create questions with AI [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7787)" }](https://track.frentix.com/issue/OO-7787){:target="_blank"} {: #create_with_AI}

Instead of writing every question yourself, you have questions generated in the question bank with AI (artificial intelligence). You open the dialog for this with the "AI questions" button above the table of your questions, for example under "My questions", next to "Create question".

!!! info "Important"

    OpenOlat shows the "AI questions" button if the AI feature "MC Question Generator" (for multiple-choice questions) is configured with an AI provider and a language model in the [AI module](../../manual_admin/administration/External_Tools_AI.md) of the system administration: `Administration > External tools > AI module > Tab "AI features"`. The dialog additionally generates essay questions with AI correction if the AI features "Essay Question Generator" and "Essay Grading" are also configured there. For the activation, contact your organisation.

The AI generates the questions from a source text: the text your learners work through, for example a script, a chapter or a fact sheet. The AI cannot ask about anything that is not in it.

You provide the source text in one of two modes:

* **"Upload file"**: you upload the source text as a Markdown, plain text or Word file (.docx), for example your script.
* **"Paste text"**: you paste the source text into the "Source text" field.

How long the source text may be is set by the system administration in the [AI module](../../manual_admin/administration/External_Tools_AI.md#ai_function_limits), 60000 characters by default [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9677)" }](https://track.frentix.com/issue/OO-9677){:target="_blank"}. If "MC Question Generator" and "Essay Question Generator" are both active, the smaller of the two values applies. The dialog states the applicable limit and rejects texts that are too long.

You then define how many questions are generated: "Multiple-choice questions" and, if the AI feature "Essay Grading" is configured, "Essay questions with AI correction", that is, free-text questions with AI feedback. The AI suggests sensible values based on the length of the source text, which you can adjust. With the fields "Bloom levels", "Target difficulty" and "Learning objectives (optional)" you steer which questions are created, as with the [import in the Content Editor](../basic_concepts/Content_Editor/Editor_Import.md#import_ai_quiz); the Bloom levels "Understand" and "Apply" are preselected. Start the process with "Generate questions".

Generation runs in the background. You can leave the dialog open or close it; the new questions appear under "My questions" once they are ready. Multiple-choice questions are created in the language of the source text [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9355)" }](https://track.frentix.com/issue/OO-9355){:target="_blank"}, essay questions with AI correction in the language of your user interface, as described in the section [Edit the AI feedback of an essay question](#ai_grading). Generated questions receive a status that marks them until they are checked for content: "Review" if the [review process](Question_Bank_Review_Process.md) is switched off, and "AI draft" if it is switched on.

Check each generated question for correctness of content before you use it.

[To the top of the page ^](#create_questions)

## Edit the AI feedback of an essay question [:octicons-tag-16:{ title="from Release 21.0 (OO-9498)" }](https://track.frentix.com/issue/OO-9498){:target="_blank"} {: #ai_grading}

For essay questions with AI correction, a grading kit defines how the AI assesses the answers in the quiz of a page. The AI prefills this grading kit during generation, including the learning objective and the reference excerpt; the learning objectives from the "AI questions" dialog steer which learning objectives it enters. You can adjust it by hand in the [detailed view](Item_Detailed_View.md) of the question in the "AI feedback" tab. The tab also appears on an essay question you created yourself. This lets you build the grading kit from the start.

!!! info "Important"

    OpenOlat shows the "AI feedback" tab as soon as the AI feature "Essay Grading" is enabled and configured with an AI provider and a language model in the [AI module](../../manual_admin/administration/External_Tools_AI.md) of the system administration: `Administration > External tools > AI module > Tab "AI features"`. For the activation, contact your organisation.

The AI writes generated essay questions and their grading kit in the language of your user interface. If your source text is in a different language, switch the language in your [personal settings](../personal_menu/Settings.md#language) to the language of the source text before generating. If you have already generated the questions, check the "Language (BCP-47)" field in the "AI feedback" tab and adjust the texts of the grading kit, including the reference excerpt.

OpenOlat names this feature for each role with the word that fits its task: "Essay Grading" for the system administration, "AI feedback" in the tab of the question for authors, "AI correction" in the dialog in which learners allow the check of their answer. When generating, you set in the "Essay questions with AI correction" field how many essay questions are created. Which goal who reaches where under which word is shown in the table in the section [What AI feedback does](../../manual_how-to/ai_essay/ai_essay.md#concept) of the instructions on AI feedback.

Five entries are mandatory and carry an asterisk: "Learning objective", "Reference excerpt", "Model answer", "Bloom level" and "Language (BCP-47)". All other entries are optional, including the key points and the rubric criteria.

* **"Learning objective"**: the learning objective the question tests.
* **"Reference excerpt"**: the passage from the source text the question is based on, for example a paragraph from the script. The AI uses it as a reference when it assesses an answer.
* **"Model answer"**: the expected reference answer.
* **"Grading hints"**: additional instructions for the AI.
* **"Bloom level"**: the cognitive level of the question.
* **"Language (BCP-47)"**: the language in which learners are to answer, as a language tag such as `de`, `en` or `fr`. Enter the language tag without region, that is `en` instead of `en-US`. OpenOlat prefills the empty field with the language of your user interface. If learners answer in a different language, the AI feedback points this out. The AI writes the feedback itself in the language the learner has selected in their [personal settings](../personal_menu/Settings.md#language).
* **"Difficulty (1–5)"**: the standard the AI applies when assessing, from 1 (very easy) to 5 (very hard).
* **"Key points"**: what a good answer must contain, each with a description, a weight from 0.0 to 1.0 and the "required" marker.
* **"Rubric criteria"**: the aspects by which the AI assesses the answer, each with "Name", "Descriptor", a "Scope" ("Content" or "Language") and a weight.
* **"Common misconceptions"**: typical false assumptions about the question, as a reference list in the grading kit. If the AI feedback should address a false assumption, also name it in the grading hints.

A row counts as filled in as soon as its description, or for rubric criteria its name, is entered. If rows are filled in under the key points or the rubric criteria, the sum of the weights must be 1.0 per table. OpenOlat shows the note on this below both tables.

If the grading kit cannot be saved, OpenOlat shows the error directly at the field or at the row of the table. If the weights do not add up to 1.0, the message "Weights must sum to 1.0 (±0.01)." appears at the weight of the first row.

With the "Test feedback" button you enter a sample answer and see in the preview which AI feedback learners would receive. The preview writes the feedback in the language from the "Language (BCP-47)" field. This lets you fine-tune the grading kit before use.

!!! info "Where learners receive the AI feedback"

    The grading kit only takes effect in the [quiz element of a page](../basic_concepts/Content_Editor/Editor_Quiz.md#ai_feedback). Add the essay question there with "Import questions from pool" in the "More actions" menu (3-dot symbol) of the quiz element. In the course elements "Test" and "Self-test" the grading kit is not executed. There the essay answer remains subject to manual correction in the assessment tool.

[To the top of the page ^](#create_questions)

## Assessment by expert colleagues [:octicons-tag-16:{ title="from Release 12.3 (OO-3111)" }](https://track.frentix.com/issue/OO-3111){:target="_blank"} {: #review}

Once a first version of a question is ready, you submit it to a review process in which expert colleagues check it.

[Details about the review process >](Question_Bank_Review_Process.md)<br>
[To the top of the page ^](#create_questions)

## Share question in the pool {: #share_in_pool}

![Open menu Share in the detail view of a question with Export, Share with pool and Share with group, so you find where you share your question with a pool](assets/question_create_share_in_pool_v1_en.png){ class="shadow lightbox" title="Share menu in the detail view of a question · 2026.10.29" }

The pools are created by administrators and [question bank managers](Question_Bank_Administration.md#pool), often several. As the author of a question, you decide in the [detailed view](Item_Detailed_View.md) of the question in which pool you share it. You open the detailed view with a click on the title of the question in the table. There you select in the toolbar: `Share > Share with pool`.

[Details about sharing >](Question_Pool_Sharing_Options.md)<br>
[To the top of the page ^](#create_questions)

## Share question in group {: #share_with_group}

If you are developing questions together, for example, you can create a [group](../groups/index.md) in advance. Other persons only see your questions after you share them. If you share a question with this group only, only the group members see it. To do so, select in the toolbar of the detailed view: `Share > Share with group`.

[Details about sharing >](Question_Pool_Sharing_Options.md)<br>
[To the top of the page ^](#create_questions)

## Further information {: #further_information}

**Mentioned on this page**<br>
[Question types >](Question_Bank_Question_Types/index.md)<br>
[External tools: AI module >](../../manual_admin/administration/External_Tools_AI.md)<br>
[Content Editor: Import >](../basic_concepts/Content_Editor/Editor_Import.md)<br>
[Question Bank Review Process >](Question_Bank_Review_Process.md)<br>
[Question bank: Details of a question and metadata >](Item_Detailed_View.md)<br>
[Personal Configuration: Settings >](../personal_menu/Settings.md)<br>
[How do I give learners AI feedback on free-text answers in a quiz? >](../../manual_how-to/ai_essay/ai_essay.md)<br>
[Content Editor: Quiz and AI feedback >](../basic_concepts/Content_Editor/Editor_Quiz.md)<br>
[Question Bank: Administration >](Question_Bank_Administration.md)<br>
[Question Bank: Sharing Options >](Question_Pool_Sharing_Options.md)<br>
[Groups >](../groups/index.md)

**Further reading**<br>
[Question Bank: Import Questions >](Question_Bank_Import_Questions.md)<br>
[How do I proceed when I create a test? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)

[To the top of the page ^](#create_questions)

