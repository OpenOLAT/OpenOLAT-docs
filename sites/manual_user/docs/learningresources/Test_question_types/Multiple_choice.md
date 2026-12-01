# :o_icon_o_mi_qtimc: Multiple choice {: #mc}

With a multiple-choice question you check whether the participants recognise all applicable answers. The question has at least two answers, one or more of them are correct, and the participants select all those they consider correct.

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > Multiple choice`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![Multiple-choice question asking which cities are in Switzerland, with the five answers Bern, Lyon, Basel, Milan and Geneva, each with a checkbox in front, none selected yet](../assets/test_question_types_multiple_choice_example_v2_en.png){ class="shadow lightbox" title="Multiple choice as seen by participants · 2026.11.23" }

In the "Choice" tab, first enter a short title under "Title" and the question under "Question".

Then define whether the answers appear in random order ("Shuffle answers"), whether they are arranged vertically or horizontally ("Alignment of answers") and whether the selection fields are on the left or on the right ("Check-box alignment").

Then enter the answer texts. With the button :o_icon_o_icon_add: you add an answer, with the button :o_icon_o_icon_delete: you remove one.

Mark all correct answers in the "Correct" column. Use the arrows to change the order of the answers.

Finally, define the score in the [Score tab](../Configure_test_questions.md#score) of the question. Under "Method of assessment", three methods are available for multiple-choice questions:

* **All correct answers**<br>
The participants receive the "Max. score" only if they select all correct answers and no incorrect one. If a correct answer is missing or an incorrect one is selected, they receive 0 points or the "Min. score" if it is above 0.

* **Score per answer**<br>
A table of the answers appears in the "Score" tab. In the "Points" column, enter separate points for each answer, also negative ones. The participants receive the sum of the points of the answers they select.

* **Partial score**<br>
OpenOlat adds a weighted score for each correctly marked answer and subtracts a weighted score for each incorrectly marked answer. The formula is, with the "Max. score" as maximum score:<br>
Score = maximum score * (number of correctly marked answers / number of correct answers) - maximum score * (number of incorrectly marked answers / number of incorrect answers)<br>
If all answers are correct, there is no deduction.

With "Min. number of possible answers" and "Max. number of possible answers" you define in the same tab how many answers the participants select at least and at most. Once the maximum is reached, OpenOlat locks the remaining answers until the participants remove a checkmark.

The "Min. score" in the same tab limits the result downwards, to 0 for new questions: if the assessment results in less, the participants receive this value.

## Further information {: #further_information}

[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#mc)
