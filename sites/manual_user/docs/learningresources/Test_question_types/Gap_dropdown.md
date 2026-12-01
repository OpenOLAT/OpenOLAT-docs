# :o_icon_o_mi_qtiinlinechoice: Gap with dropdown [:octicons-tag-16:{ title="from Release 17.0.0 (OO-6270)" }](https://track.frentix.com/issue/OO-6270) {: #gap_dropdown}

With a gap with dropdown you check terms in the context of a text, and the participants select the answer from a list instead of typing it. The question type combines [Gap FIB text](Gap_text.md) and [Single choice](Single_choice.md). In the test, each gap contains a selection list that first shows "Select...".

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > Gap with dropdown`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![Gap with dropdown in a sentence about the federal city of Switzerland, the list still closed with the entry Select...](../assets/test_question_types_gap_dropdown_example_v1_en.png){ class="shadow lightbox" title="Gap with dropdown as seen by participants · 2026.11.23" }

In the "Gap with dropdown" tab, enter a short title under "Title" and the text under "Question". As with the Gap FIB text, you build gaps into the text, here with the icon with the triangle ("Gap with dropdown"). This opens the "Create gap" dialog. Click an existing gap to open the "Edit gap" dialog. At the top of the dialog, "Input method" shows the type of the gap, here "Gap with dropdown".

![Icon Gap with dropdown, a triangle, framed in the toolbar of the question, in the question text a gap with the solution Bern](../assets/test_question_types_gap_dropdown_toolbar_v1_en.png){ class="shadow lightbox" title="Gap with dropdown, toolbar in the test editor · 2026.11.23" }

In the dialog you assign several answers to each gap under "Answer options". You add further answers with "Add answer". In the "Solution" column you mark exactly one answer as correct.

Under "Display", you define with "Order of answer options" whether the participants see the answers in random order ("Shuffle") or in the order you entered ("Preset order"). With "Preset order" you move the answers up or down in the dialog with the arrows.

![Answers Bern, Zurich and Geneva, Bern marked as the solution, the option Order of answer options framed](../assets/test_question_types_dropdown_order_v1_en.png){ class="shadow lightbox" title="Dialog Create gap in gap with dropdown · 2026.11.23" }

For all gaps of a question you can use global answer options. To do so, switch on the toggle "Global answers for 'Gap with dropdown'" in the "Gap with dropdown" tab below the "Question" field. Then enter the answers directly below it, once per question. You add further global answers with the button :o_icon_o_icon_add: ("Add global answer"). OpenOlat shows the global answers in each gap of the question in addition to the answers of the gap, and the participants select the answer that fits the respective gap. In the dialog of a gap the global answers appear greyed out: there you only mark the solution, you change the text under the toggle. If you delete the last global answer, the toggle is set back to "Off".

![Switched-on toggle Global answers with the answers true and false, in the question text three gaps with true or false](../assets/test_question_types_gap_dropdown_global_answers_v1_en.png){ class="shadow lightbox" title="Global answers in the test editor · 2026.11.23" }

You award the points in the [Score tab](../Configure_test_questions.md#score) of the question. Under "Method of assessment", "All correct answers", "Score per answer" and "Partial score" are available. With "Score per answer" each answer of a gap receives its own points: under "Points per possible answer" you enter them for each gap in the "Points" column, also negative ones, but for no answer more than for the solution. Because a gap with dropdown has no alternatives, "Score per answer and alternatives" is not available here; the [Gap FIB text](Gap_text.md) offers this method for its alternatives.

## Further information {: #further_information}

[Gap FIB text >](Gap_text.md)<br>
[Single choice >](Single_choice.md)<br>
[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#gap_dropdown)
