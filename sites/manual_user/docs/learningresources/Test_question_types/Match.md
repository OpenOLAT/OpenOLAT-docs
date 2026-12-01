# :o_icon_o_mi_qtimatch: Match [:octicons-tag-16:{ title="from Release 11.2 (OO-2343)" }](https://track.frentix.com/issue/OO-2343) {: #matrix}

With a match question you check several assignments at once in a table. Per row, the participants tick which column applies, either as single choice or as multiple choice per row.

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > Match`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![Match question with four cantons as rows, the four national languages from German to Romansh as columns and an empty checkbox in each cell](../assets/test_question_types_match_example_v1_en.png){ class="shadow lightbox" title="Match as seen by participants · 2026.11.23" }

In the "Match" tab, first enter the title under "Title" and the question under "Question".

Then define under "Shuffle answers" whether rows and columns appear in random order. Under "Type" you choose whether single choice or multiple choice applies per row. In both cases the participants see a checkbox in each cell.

Then enter the labels of the columns and the rows in the table. You add further columns and rows with "Add column" and "Add row". Finally, select the correct answers per row: one answer per row for single choice, one or more for multiple choice.

You define the points in the [Score tab](../Configure_test_questions.md#score) of the question. Each ticked cell counts as an answer. Under "Method of assessment", three methods are available for this question type:

* **All correct answers**<br>
The participants receive the "Max. score" only if they select all correct answers and no incorrect one. If a correct answer is missing or an incorrect one is selected, they receive 0 points or the "Min. score" if it is above 0.

* **Score per answer**<br>
A table with the same rows and columns as in the "Match" tab appears in the "Score" tab. Enter points in each cell, also negative ones. The participants receive the sum of the points of all cells they tick.

* **Partial score**<br>
OpenOlat adds a weighted score for each correctly marked answer and subtracts a weighted score for each incorrectly marked answer. The formula is, with the "Max. score" as maximum score:<br>
Score = maximum score * (number of correctly marked answers / number of correct answers) - maximum score * (number of incorrectly marked answers / number of incorrect answers)

The "Min. score" in the same tab limits the result downwards, to 0 for new questions: if the assessment results in less, the participants receive this value.

## Further information {: #further_information}

[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#matrix)
