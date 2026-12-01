# :o_icon_o_mi_qtifib: Gap FIB text {: #gap}

With a gap FIB text question you check whether the participants type in missing terms in a text themselves. The text contains gaps into which the participants write their answer.

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > Gap FIB text`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![Gap text on the capitals of the cantons of Ticino, Valais and Graubünden with three empty gaps in the sentence](../assets/test_question_types_gap_text_example_v1_en.png){ class="shadow lightbox" title="Gap FIB text as seen by participants · 2026.11.23" }

In the "Gap FIB text" tab, enter a short title under "Title" and the text under "Question". You insert gaps with the icon with the three dots ("Gap FIB text") in the toolbar of the "Question" field; this opens the "Create gap" dialog. If a word is selected in the text, OpenOlat takes it as the "Solution". Click an existing gap to open the "Edit gap" dialog. At the top of the dialog, "Input method" shows the type of the gap, here "Gap FIB text". The type is set by the icon with which you inserted the gap.

For each gap you define the following settings:

* "Solution": Enter the correct solution here.
* <a id="alternatives"></a>"Alternative answers": With this toggle you enter further accepted solutions as alternatives. "Add answer" adds one field at a time. "Add multiple" enters several alternatives at once, separated by a selectable "Delimiter".
* "Display":
    * "Placeholder": Here you enter, if needed, a text that the participants see in the empty gap.
    * "Gap size": Here you enter a length in characters for the gap field, for example for formatting. It does not limit the length of the entry.
    * "Preview": Shows directly in the dialog, using an example sentence, how the gap appears with placeholder and gap size.
* <a id="corrections"></a>"Options": With the checkboxes under "Correction" you define how strictly OpenOlat corrects the answers automatically:
    * "Consider upper/lower case": If the option is selected, upper and lower case counts. Otherwise it plays no role in the correction.
    * "Ignore spaces": Spaces, tabs and line breaks in the answer do not matter, missing ones included. With the solution "log in", "login" and an entry with a double space thus count as correct. [:octicons-tag-16:{ title="from Release 21.0 (OO-9560)" }](https://track.frentix.com/issue/OO-9560)
    * "Wildcard (*)": The character * stands for "something or nothing" in the solution and also works in the alternatives. The solution "col*r" thus covers the spellings "color", "colour" and "colr". If the participants type a * themselves, it counts as a normal character. OpenOlat does not accept a solution that consists only of wildcards when saving. [:octicons-tag-16:{ title="from Release 21.0 (OO-9384)" }](https://track.frentix.com/issue/OO-9384)

![Solution "col*r" and the ticked option Wildcard (*) under Correction, both framed](../assets/test_question_types_gap_wildcard_v1_en.png){ class="shadow lightbox" title="Dialog Edit gap in gap FIB text · 2026.11.10" }

You award the points in the [Score tab](../Configure_test_questions.md#score) of the question. Under "Method of assessment", "All correct answers", "Score per answer", "Score per answer and alternatives" and "Partial score" are available. With "Score per answer" each gap receives its own points: under "Points per possible answer" you enter them for each gap in the "Points" column. The alternatives of a gap count as much as its solution. With "Score per answer and alternatives" you additionally award separate points for each alternative, at most as many as for the solution.

If at least two gaps have the same solution or the same alternative, the option "Allow twice the same input" additionally appears in the "Score" tab. If it is set to "No", OpenOlat counts an answer that the participants enter in several gaps as correct in only one of these gaps. With "Yes" it counts in every gap.

## Further information {: #further_information}

[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#gap)
