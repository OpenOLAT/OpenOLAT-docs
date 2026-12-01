# :o_icon_o_mi_qtigapmixed: Gap mixed [:octicons-tag-16:{ title="from Release 21.0 (OO-9385)" }](https://track.frentix.com/issue/OO-9385) {: #gap_mixed}

With a gap mixed question you check text, numbers and selection in a single question. Text gaps, numerical gaps and gaps with dropdown stand together in the same running text. For example, you ask for a number, a term to select and a term to type in on the same topic in one question instead of creating several individual questions.

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > Gap mixed`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![Gap mixed with an empty numerical gap, a closed dropdown gap and an empty text gap in the same sentence about Switzerland](../assets/test_question_types_gap_mixed_example_v2_en.png){ class="shadow lightbox" title="Gap mixed as seen by participants · 2026.11.23" }

In the "Gap mixed" tab, enter a short title under "Title" and the text under "Question". When inserting a gap, you choose the input method with the matching icon in the toolbar: three dots for "Gap FIB text", calculator for "Gap FIB numerical", triangle for "Gap with dropdown". You then configure each gap in the "Create gap" or "Edit gap" dialog, which shows the same fields as for the respective individual question type: [Gap FIB text](Gap_text.md), [Gap FIB numerical](Gap_numerical.md) or [Gap with dropdown](Gap_dropdown.md). At the top of the dialog, "Input method" shows the type of the gap.

![The three icons Gap FIB text, Gap FIB numerical and Gap with dropdown framed in the toolbar of the question, in the question text one gap of each kind](../assets/test_question_types_gap_mixed_toolbar_v1_en.png){ class="shadow lightbox" title="Gap mixed, toolbar in the test editor · 2026.11.23" }

If the question contains gaps with dropdown, you can also define global answer options (see [Gap with dropdown](Gap_dropdown.md)).

You award the points in the [Score tab](../Configure_test_questions.md#score) of the question. Under "Method of assessment", "All correct answers", "Score per answer", "Score per answer and alternatives" and "Partial score" are available. With "Score per answer" you enter separate points under "Points per possible answer" in the "Points" column: one value for each text gap and numerical gap, and for a gap with dropdown one value for each of its answers. With "Score per answer and alternatives" you additionally award separate points for the alternatives of the text gaps. If at least two text gaps have the same solution or the same alternative, the option "Allow twice the same input" appears as with the [Gap FIB text](Gap_text.md).

New questions of the types Gap FIB text and Gap FIB numerical only take their own kind of gap. Existing questions of these types that already contain text and numerical gaps together show a message at the top of the tab of the question type. With the action "Convert to 'Gap mixed'" you convert such a question into the question type Gap mixed.

## Further information {: #further_information}

[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Gap FIB text >](Gap_text.md)<br>
[Gap FIB numerical >](Gap_numerical.md)<br>
[Gap with dropdown >](Gap_dropdown.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#gap_mixed)
