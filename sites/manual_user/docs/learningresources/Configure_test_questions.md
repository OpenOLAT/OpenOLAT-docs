# Configure test questions {: #configure_test_questions}

In the test editor, you set up each test question in several tabs: you write the question and the answers, define the score, add feedback and check the result in the preview. Each [question type](Test_question_types/index.md) has the tabs "Choice" (or the name of the question type), "Score", "Feedback", "Preview", "Preview solution" and "Metadata". In the question bank, you edit a question in its [detailed view](../area_modules/Item_Detailed_View.md) with the same tabs, only without "Metadata": there the metadata are to the right of the editor.

Owners of the test, administrators and learning resource managers open the test editor under `Test > Administration > Test editor`. You assess the question types marked with an * in the list of [question types](Test_question_types/index.md) manually: Essay, Upload file and Drawing.

!!! tip "Import questions"

    Besides creating questions directly, you can also import questions from the [question bank](../area_modules/Question_Bank/index.md) or via the [Excel import](../area_modules/Question_Bank_Import_Questions.md#excelimport) from a table in Excel. Questions from the question bank come into the test as a copy, see [Using questions from the question bank](Test_editor_QTI_2.1/index.md#questions_from_pool).

![Tabs Choice, Score, Feedback, Preview, Preview solution and Metadata of a single choice question](assets/question_editor_tabs.png){ class="shadow lightbox" title="Tabs of a test question in the test editor" }

## Tab Choice

In the first tab, "Choice" or the name of the question type, you enter the actual question and the alternative answers. Depending on the question type, you define further settings here, for example whether the answers appear in random order or how they are aligned. For the answers of the question types Single choice, Multiple choice, Order and Kprim, the tabs "Choice" and "Feedback" offer three formatting options:

![Tab Choice of a single choice question: above each answer field the three formatting options One line, Multi-line and Formatted, so you choose the format per answer](assets/test_question_configure_formats_v1_en.png){ class="shadow lightbox" title="Test editor, test question, tab Choice · 2026.12.01" }

Use the option "One line" (default setting) if the answer takes up only one line and needs no formatting. Use the option "Multi-line" if the answer consists of two or more lines and needs no formatting. Choose "Formatted" if the answer should contain images, audios, videos, links, mathematical formulas or other formatting that you create with the HTML editor of OpenOlat.

![HTML editor with formatting toolbar for answer text in Formatted mode](assets/formatted.jpg){ class="shadow lightbox" title="Answer field in Formatted mode" }

## Tab Score [:octicons-tag-16:{ title="from Release 20.3.0 (OO-8321)" }](https://track.frentix.com/issue/OO-8321) {: #score}

In the "Score" tab, you define how often participants may answer a question, which minimum and maximum score can be reached and which method OpenOlat uses to assign the score.

The following settings are available:

* **Limit number of attempts:**

    * **Yes**: Specify in the field "Max. number of attempts" how often participants may edit and save this question. The maximum number also appears during the test. If you enter 1, for example, participants edit and save the question only once. Changes are no longer possible afterwards. This is especially important if participants see a feedback on their answer after saving but should not revise their answer based on this feedback.
    * **No**: Participants save and correct their answer to this question as often as they like, even if the section or the test limits the attempts. Independently of this, you set how often participants may run through the whole test in the [settings of the test](Test_settings.md#limit_attempts).
    * **Inherit**: The question takes over the setting of its section. If the section is also set to "Inherit", the setting of the parent section, of the "Expert" tab of the test level or, with several test parts, of the "Test part" form applies, see [Configure tests](Configure_tests.md#expert).

* **Min. score:** the lower limit for the result of the question. If the assessment results in less, OpenOlat sets the result to this value. New questions start with 0. You can define the lower limit yourself, also as a negative value, for Single choice, Multiple choice, Match, Drag and Drop, True/false, Hottext, Hotspot and Order. It matters when the method of assessment (below) deducts points: with 0, the result of the question does not become negative even then. For Kprim, Gap FIB text, Gap FIB numerical, Gap with dropdown, Gap mixed, Essay, Upload file and Drawing, the value is fixed at 0 and cannot be changed.

* **Max. score:** the highest score that can be reached in this question.

* **Min. number of possible answers** and **Max. number of possible answers:** With these two settings, you define how many answers participants must select at least and may select at most. They appear for Multiple choice and Hottext as soon as the question has more than one answer. By default, they are set to "Not limited" (min.) and "Unlimited" (max.).

* **Method of assessment:** For most question types, you also define how OpenOlat assigns the score.

    * If you choose "All correct answers", OpenOlat assigns points only if all answers are correct.
    * If you choose "Score per answer", you assign the desired score to each answer in the column "Points" and weight them individually. Negative points are also possible. However, the maximum score is never exceeded when the points are added up.
    * **Partial score** can be used for Multiple choice, Hotspot, Hottext, Drag and Drop, Match, Gap FIB text, Gap FIB numerical, Gap mixed and Gap with dropdown. In the calculation, a weighted score is added for each correctly selected answer, while a weighted score is subtracted for each incorrectly selected answer. OpenOlat calculates as follows: score = max. score × (correctly marked answers / correct answers) − max. score × (wrongly marked answers / wrong answers). For the gap types, the correctly and the wrongly answered gaps count, each divided by the number of all gaps. [:octicons-tag-16:{ title="from Release 18.1 (OO-7231)" }](https://track.frentix.com/issue/OO-7231)
    * For the question types Gap FIB text, Gap FIB numerical and Gap mixed, you can also assign separate points for each gap with "Score per answer and alternatives". For text gaps, you also score the "Alternative answers" individually this way, for example with a reduced score for another spelling of the solution.
    * The method of assessment is not available for Kprim, Order, Essay, Upload file and Drawing. For [Kprim](Test_question_types/Kprim.md) and [Order](Test_question_types/Order.md), the scoring is fixed; the pages of the two types describe it. For Essay, Upload file and Drawing, you assign the points during the correction.

    "Partial score" and "Score per answer and alternatives" in comparison:

    |  | Partial score | Score per answer and alternatives |
    |---|------------|----------------------------------|
    | **Scoring** | Automatic, based on a weighted formula | Manual, per answer or alternative |
    | **Configuration effort** | None | Each answer and alternative individually |
    | **Negative points** | Automatic deduction for incorrect answers | Freely configurable |
    | **Available for** | Multiple choice, Hotspot, Hottext, Drag and Drop, Match, all gap types | Gap FIB text, Gap FIB numerical, Gap mixed |

## Tab Feedback {: #feedback}

With feedback, you support participants in a targeted way while they learn, especially if you use a test as a formative assessment or self-test. For each question, you add different types of feedback via the "Add feedback" menu, from a hint to the correct solution under certain conditions. In a self-test, hint, correct solution and the other feedbacks give participants tips on how to find the right answer after a wrong one. Such feedback is also helpful in self-learning tutorials.

These types of feedback are available, also in combination:

* **Hint:** The hint appears as a question mark under the question. Participants click the question mark and receive the stored hint. This variant is suitable, for example, for additional links or texts, but not necessarily for the correct solution.
* **Correct solution:** OpenOlat shows this solution automatically if the answer is wrong.

    !!! info "Special Cases: Essay, Upload file, Drawing"
        For these question types, OpenOlat does not show the correct solution during the test. Store the sample solution in the "Correct solution" field instead. It then appears during the correction in the [correction workflow](Test_correction_workflow.md) and in the assessment tool as well as in the results of the test.

* **Feedback for all correct answers:** This feedback appears only if all answers are correct. A special praise or a graphic fits here, for example.
* **Feedback for wrong answer:** This feedback appears if at least one answer is wrong. Example: For a multiple choice or Kprim question or an extensive gap text with 50 gaps, the feedback appears as soon as at least one answer is wrong. With this variant, you encourage participants to keep working, for example, even if not everything is correct yet.
* **Feedback with conditions:** With this variant, you give individual feedback. Depending on the question type, the feedback depends on the conditions "Score", "Attempts" or "Answer". This way, you give targeted feedback on a specific answer and address typical errors, for example. Depending on the condition, comparison operators such as equal to (=), not equal to (!=), greater than (>) or less than (<) are available. You can combine several conditions.

    ![Three feedbacks with the conditions Score, Attempts and Answer: how condition, comparison operator and value work together](assets/test_question_configure_conditional_feedback_v1_en.png){ class="shadow lightbox" title="Test editor, test question, tab Feedback · 2026.12.01" }

For Single choice, "Feedback for all correct answers" is called "Feedback for correct answer" in the menu. For Essay, Upload file and Drawing, the menu offers "Add feedback by answer" and "Add feedback by empty answer" instead of the feedbacks for correct and wrong answers.

For each feedback, you enter a "Title" and the text in the "Feedback" field. The title is optional. A feedback without text does not appear: OpenOlat removes the empty entry when saving. If no feedback is stored, participants go directly to the next question with "Submit answer".

As soon as participants have started the test, you can still edit the stored feedback, but you can no longer add new feedback.

With the scoring method "All correct answers", an incomplete answer in a multiple choice question also counts as wrong: if no wrong answers are ticked but not all correct answers are ticked either, "Feedback for wrong answer" appears.

At test level, you set up the overall feedback of a test in the test editor in the "Feedback" tab. Whether feedback appears in the test at all is defined with the option "Show feedbacks":<br>
`Test > Administration > Settings > Tab "Options"`

The page [Configure tests](Configure_tests.md) describes what you set up in the test editor for the whole test.

## Tab Preview

The preview shows the question the way participants see it. Here you check whether all settings are correct, for example the feedback, and whether the display fits.

## Tab Preview solution [:octicons-tag-16:{ title="from Release 11.3 (OO-2517)" }](https://track.frentix.com/issue/OO-2517)

This tab shows the question with the (sample) solution. This solution can later also appear in the test as the correct solution. Especially for gap text questions, this preview helps, for example to check a suitable gap length. The solution is shown in the gap. Alternative answers are additionally listed next to the gap, unless they are scored with 0 or negative points. [:octicons-tag-16:{ title="from Release 21.0 (OO-9385)" }](https://track.frentix.com/issue/OO-9385)

## Tab Metadata

In the "Metadata" tab, you store further information on each question. In the "General" section, this includes information on the topic, subject area, language, type of test and similar.

In the "Item analysis" section, you enter the average processing time of the question, the difficulty, the selectivity, the required correction time and similar.

The "Technical" section shows information such as "ID", "Editor", "Format", "Created" and "Last modified".

The page [Question bank: Details of a question and metadata](../area_modules/Item_Detailed_View.md) describes the metadata of a question in the question bank, the page [Question Bank: Overview](../area_modules/Question_Bank/index.md) the question bank itself.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Question types >](Test_question_types/index.md)<br>
[Question bank: Details of a question and metadata >](../area_modules/Item_Detailed_View.md)<br>
[Question Bank: Overview >](../area_modules/Question_Bank/index.md)<br>
[Question Bank: Import Questions >](../area_modules/Question_Bank_Import_Questions.md)<br>
[Test editor >](Test_editor_QTI_2.1/index.md)<br>
[Test: Settings >](Test_settings.md)<br>
[Configure tests >](Configure_tests.md)<br>
[Kprim >](Test_question_types/Kprim.md)<br>
[Order >](Test_question_types/Order.md)<br>
[Test: Correction workflow >](Test_correction_workflow.md)

**Further reading**<br>
[Creating Tests >](Test/index.md)<br>
[Course Element "Self-test" >](Course_Element_Self_Test.md)

[To the top of the page ^](#configure_test_questions)
