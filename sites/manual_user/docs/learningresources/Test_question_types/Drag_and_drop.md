# :o_icon_o_mi_qtimatch_draganddrop: Drag and Drop [:octicons-tag-16:{ title="from Release 11.5 (OO-2732)" }](https://track.frentix.com/issue/OO-2732) {: #drag_drop}

With a drag and drop question you check assignments as with a [match question](Match.md). The participants do not tick boxes but drag the items into the matching categories.

In the test editor, owners of the test, administrators and learning resource managers add the question under `Test > Administration > Test editor > Add elements > Drag and Drop`. In the [question bank](../../area_modules/Question_Bank_Create_Questions.md) you choose the type under `Question bank > My questions > Create question` in the "Type" field.

![Drag and drop question with the four items Apple, Carrot, Pear and Leek on the left and the empty categories Fruit and Vegetables on the right](../assets/test_question_types_drag_and_drop_example_v1_en.png){ class="shadow lightbox" title="Drag and Drop as seen by participants · 2026.11.23" }

In the "Drag and drop" tab, first enter the title under "Title" and the question under "Question".

Under "Shuffle answers" you define whether items and categories appear in random order.

Under "Type" you choose "Single choice" or "Multiple choice". With "Single choice", the participants assign each item to at most one category. With "Multiple choice", they can also assign an item to several categories, to each category at most once. The item stays in the list. In both cases, a category accepts any number of items. A limit of one item per category cannot be set.

Under "Alignment of answers" you define where the items to be assigned are placed in relation to the categories: left, top, right or bottom.

Below, enter the categories as columns ("Drop-Categories") in a table. These are the fixed fields into which the participants drag the items. In the rows ("Items") you enter the items. You add a further column with "Add column" and a further row with "Add row". Finally, tick in the table which item belongs to which category.

You define the points in the [Score tab](../Configure_test_questions.md#score) of the question. Each assignment of an item to a category counts as an answer. Under "Method of assessment", three methods are available for this question type:

* **All correct answers**<br>
The participants receive the "Max. score" only if they assign all items correctly and none incorrectly. If a correct assignment is missing or an incorrect one is set, they receive 0 points or the "Min. score" if it is above 0.

* **Score per answer**<br>
A table with the same items and categories as in the "Drag and drop" tab appears in the "Score" tab. Each cell stands for the assignment of an item to a category. Enter points in each cell, also negative ones. The participants receive the sum of the points of all assignments they make.

* **Partial score**<br>
OpenOlat adds a weighted score for each correctly marked answer and subtracts a weighted score for each incorrectly marked answer. The formula is, with the "Max. score" as maximum score:<br>
Score = maximum score * (number of correctly marked answers / number of correct answers) - maximum score * (number of incorrectly marked answers / number of incorrect answers)

The "Min. score" in the same tab limits the result downwards, to 0 for new questions: if the assessment results in less, the participants receive this value.

!!! info "Note: Use on mobile devices"

    The participants operate this question type by dragging the items. It is not optimized for touch operation. It is best suited for tests that the participants work on at a desktop computer or laptop.

## Further information {: #further_information}

[Match >](Match.md)<br>
[Question Bank: Create Questions >](../../area_modules/Question_Bank_Create_Questions.md)<br>
[Configure test questions >](../Configure_test_questions.md)<br>
[Question types >](index.md)<br>
[Test editor >](../Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#drag_drop)
