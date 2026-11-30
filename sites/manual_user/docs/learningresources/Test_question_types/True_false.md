# :o_icon_o_mi_qtimatch_truefalse: True/false [:octicons-tag-16:{ title="from Release 12.4 (OO-3220)" }](https://track.frentix.com/issue/OO-3220) {: #true_false}

With a true/false question, the participants assess any number of statements as right or wrong. The question type is similar to [Kprim](Kprim.md) but has any number of rows. In each row, the participants assess one statement.

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > True/false`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![True/false question with four statements on the geography of Switzerland and the columns Unanswered, Right and Wrong, Unanswered is ticked in every row](../assets/test_question_types_true_false_example_v1_en.png){ class="shadow lightbox" title="True/false as seen by participants · 2026.11.23" }

Per row, the participants choose one of three answer options: "Unanswered", "Right" or "Wrong". At the start, "Unanswered" is always selected. OpenOlat specifies these three columns.

First enter a short title under "Title" and the question under "Question" in the "True/false" tab. Then define whether the statements appear in random order ("Shuffle answers") and whether the selection fields are on the left or on the right of the statements ("Check-box alignment"). Only the rows are shuffled, the columns stay in place.

Then enter one statement per row in the table. You add further rows with "Add row". You define in the same table which answer is correct in a row: in each row, select the option in the column "Right" or "Wrong". "Unanswered" can also be chosen as the correct answer: then the row counts as correct if the participants leave it open.

Finally, you define the points in the [Score tab](../Configure_test_questions.md#score). Unlike Kprim, whose assessment is fixed, "All correct answers" and "Score per answer" are available under "Method of assessment". With "All correct answers" the participants receive the "Max. score" only if every row is correct, otherwise 0 points or the "Min. score" if it is above 0. With "Score per answer" a table with the same rows and columns as in the "True/false" tab appears in the "Score" tab: enter points in each cell, if needed also for the answer option "Unanswered".

## Further information {: #further_information}

[Kprim >](Kprim.md)<br>
[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#true_false)
