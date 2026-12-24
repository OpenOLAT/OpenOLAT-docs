# Coaching - Order management {: #order_management}


![The button Order management in the group Administration on the Coaching entry page leads to the management of the correctors, their grading assignments and the open coach assignments](assets/coaching_order_management1_v2_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

If several people correct tests by hand, or if participants are distributed among coaches, the Order management keeps track of who still has what to do. The menu combines two areas: the correction workflow for the manual assessment of OpenOlat tests, and the open assignments of coaches to participants.

The [Correction workflow](../learningresources/Test_correction_workflow.md) can be activated in the learning resource Test. You can then assign one or more people to a test as correctors.

In the Order management, three buttons appear side by side: the segments "Correctors", "Grading assignments" and "Open assignments". The active segment is highlighted, a click on another one switches the list below.

The first two segments belong to the correction workflow. They appear if the correction workflow is switched on in the system administration and you have one of these roles:

* Administrator or learning resource manager
* Owner of a test for which the correction workflow is activated

The segment "Open assignments" has its own requirements, they are described in [its section](#tab_open_grading_assignments). The section [Who sees which button?](Coaching/Who_Sees_What.md#visibility) shows who sees the "Order management" button on the entry page.

[To the top of the page ^](#order_management)

---


## Correctors [:octicons-tag-16:{ title="from Release 15.0 (OO-4446)" }](https://track.frentix.com/issue/OO-4446) {: #tab_correctors}

Here you get an overview of all your correctors and their assessment status. Use the fields "Status", "Corrector", "Test" and "Grading period" to narrow down the list.

![Per corrector Status, number Total, Done, Open and Overdue, the oldest assignment and Absence leave, plus filters and the button Add corrector](assets/coaching_order_management_tab_correctors_v2_en.png){ class="shadow lightbox" title="Segment Correctors of the Order management · 2026.12.09" }

The columns of the list show

* how many tests a corrector should assess in total,
* how many of them are already done,
* how many are open and which ones are overdue,
* since when the oldest open assignment has been assigned (column "Oldest"),
* whether an absence is recorded (column "Absence leave")
* and what correction time is planned.

The column "Status" shows whether a corrector is activated or deactivated. The column "Correction (real minutes)" shows the correction time actually recorded. Which roles see this column is defined by the system administration under `Administration > e-Assessment > Test` in the segment "Correction workflow".

Use the button "Add corrector" to add further correctors to a test. You can deactivate existing assignments.

It is also possible to add correctors directly to the respective [test learning resource](../learningresources/Test_correction_workflow.md#tab_correctors).

In the row menu of a corrector, open the entry "Download report" to generate an Excel file with the state of the grading assignments of this corrector. The structure and filters of the report are described in the section [Test: Correction workflow, Report / Excel export](../learningresources/Test_correction_workflow.md#report_export). [:octicons-tag-16:{ title="from Release 21.0 (OO-9569)" }](https://track.frentix.com/issue/OO-9569)

The same row menu leads to the further actions:

* "Show assignments" switches to the segment "Grading assignments" with the assignments of this person.
* "Contact corrector" opens an e-mail.
* "Set absence leave" records an absence which then appears in the column "Absence leave".
* "Remove" withdraws the person as a corrector and redistributes their assignments.

If a corrector is deactivated, the entry "Activate" is available instead of "Deactivate".

![Row menu with Show assignments, Contact corrector, Download report, Set absence leave, Deactivate and Remove.](assets/coaching_order_management_report_download_v1_en.png){ class="shadow lightbox" title="Row menu in the segment Correctors" }



[To the top of the page ^](#order_management)

---


## Grading assignments {: #tab_grading_assignments}

If you want to know which test is currently with whom and what is overdue, you find here all grading assignments of your tests with the responsible corrector and their state.

Use the button "Report" to generate the Excel report about the displayed grading assignments. The structure and filters of the report are described in the section [Test: Correction workflow, Report / Excel export](../learningresources/Test_correction_workflow.md#report_export).

![For two selected grading assignments the actions Assign corrector, Change corrector, Send e-mail, Extend deadline and Unassign, above them the button Report](assets/coaching_order_management_tab_grading_assignments_v2_en.png){ class="shadow lightbox" title="Segment Grading assignments of the Order management · 2026.12.09" }

If you select individual grading assignments, the actions "Assign corrector", "Change corrector", "Send e-mail", "Extend deadline" and "Unassign" appear. "Unassign" only removes the link to the corrector, the grading assignment itself remains.


You do not find your own grading assignments as a corrector here, but under `Coaching > Assessment orders`: [Coaching: Assessment orders](Coaching_Assessment_Orders.md#tab_grading_assignments).


[To the top of the page ^](#order_management)

---


## Open assignments [:octicons-tag-16:{ title="from Release 17.2.1 (OO-6698)" }](https://track.frentix.com/issue/OO-6698) {: #tab_open_grading_assignments}

If you distribute the participants of a task among several coaches, you see here across all your courses where this distribution is not yet complete.

The list shows the course elements "Task" for which the "Assignment coaches/participants" is switched on and participants are not yet assigned to a coach. The column "Open assignments" shows how many assignments are still open in this course element. Via the name of the course element or via the number you open it directly, via the link "Assign" you assign the coaches.

![Per course and course element the number of open assignments, here 4 for the course element Projektarbeit, and the link Assign](assets/coaching_order_management_tab_open_grading_assignments_v2_en.png){ class="shadow lightbox" title="Segment Open assignments of the Order management · 2026.12.09" }

Which courses the list contains depends on your role:

* Administrators, learning resource managers and principals see the courses of the organisations in which they have this role, and the courses they own.
* Owners of a test for which the correction workflow is activated see the courses they own.

Without the two segments of the correction workflow, the Order management shows this list directly.


[To the top of the page ^](#order_management)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](Coaching/Who_Sees_What.md)<br>
[Test: Correction workflow >](../learningresources/Test_correction_workflow.md)<br>
[Coaching: Assessment orders >](../area_modules/Coaching_Assessment_Orders.md)

**Further reading**<br>
[Coaching: People >](../area_modules/Coaching_People/index.md)<br>
[Coaching: Courses >](../area_modules/Coaching_Courses.md)<br>
[Coaching: Educational products >](../area_modules/Coaching_Educational_Products.md)<br>
[Coaching: Events / Absences >](../area_modules/Coaching_Events_Absences.md)<br>
[Coaching: Reports >](../area_modules/Coaching_Reports/index.md)<br>
[Coaching: Groups >](../area_modules/Coaching_Groups.md)<br>
[Roles >](../basic_concepts/Roles/index.md)<br>
[Assessment tool >](../learningresources/Assessment_tool_overview/index.md)

[To the top of the page ^](#order_management)
