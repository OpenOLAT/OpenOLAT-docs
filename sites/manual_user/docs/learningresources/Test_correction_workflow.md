# Test: Correction workflow [:octicons-tag-16:{ title="from Release 15.0 (OO-4442)" }](https://track.frentix.com/issue/OO-4442) {: #correction-workflow}

If specific persons are to correct a test, also across several courses, switch on the correction workflow in the learning resource "Test": `Test > Administration > Correction workflow`. You then add correctors, and OpenOlat distributes the completed tests to them as grading assignments.

Above the view there are three buttons side by side, the segments "Configuration", "Correctors" and "Assignments". The active segment is highlighted, a click on another one switches the view below.

Owners of the learning resource, learning resource managers and administrators see the entry "Correction workflow". The other entries of the menu are described on the page [Test: Administration](Test_administration/index.md).

The correction workflow governs the manual correction of a test: who corrects, whether the correction is anonymous and in which period. The correctors award the points, and the assessment results from them. The difference between assessment, correction and levels/grading is explained under [Assessment, correction and levels/grading](../area_modules/Coaching_Assessment_Orders.md#assessment_terms).

[To the top of the page ^](#correction-workflow)

---


## Configuration {: #tab_configuration}

Here you switch on the correction workflow with the checkbox "On" at "Correction workflow" and define how the test is corrected. Under "Identity of examinees", you choose whether the correctors see the names of the examinees or correct anonymously. The "Grading period" states how many working days a corrector has for an assignment.

OpenOlat notifies the correctors by e-mail when they receive a new assignment: immediately after test submission or once a day at night. You write the text of the e-mail yourself, or you use a template with "Choose language template". If an assignment is still open, OpenOlat sends up to two reminders. Under "1st reminder after" and "2nd reminder after", you define after how many working days they are sent.

[To the top of the page ^](#correction-workflow)

---


## Correctors {: #tab_correctors}

Here you add the persons who are to correct the test with "Add corrector". The role "User" in OpenOlat is sufficient for this.

![Button "Add corrector" highlighted, above it the segments "Configuration", "Correctors" and "Assignments"](assets/grading_workflow_tab_correctors_v2_en.png){ class="shadow lightbox" title="Segment Correctors in the Correction workflow menu · 2026.10.02" }

In the row menu of a corrector, further actions are available: "Show assignments", "Send e-mail", "Download report", "Deactivate" or "Activate", "Set absence leave" and "Remove".

The entered correctors find their orders under `Coaching > Assessment orders` in the segment [Grading assignments](../area_modules/Coaching_Assessment_Orders.md#tab_grading_assignments). Two further steps are needed for this: at the course element Test the correction is set to "Manual by correctors" (see [Set up a test](Course_Element_Test/Test_Setup.md#section_correction)), and a participant completes the test. Only then is the order created.

If all correctors are deactivated or absent at that moment, the assignment carries the status "Unassigned" and waits in the [Order management](../area_modules/Coaching_Order_Management.md). There, learning resource managers assign it to a person, and it appears in their list.

[To the top of the page ^](#correction-workflow)

---


## Assignments {: #tab_assignments}

Here you see how far the correction of the test has progressed: the list shows the grading assignments of all correctors. At first, it shows the open and the unassigned assignments. With the fields above the list, for example "Status / Deadline", "Course" or "Grading period", you search for other assignments, for example with the status "Closed" for the completed ones.

[To the top of the page ^](#correction-workflow)

---


## Report / Excel export [:octicons-tag-16:{ title="from Release 21.0 (OO-9569)" }](https://track.frentix.com/issue/OO-9569) {: #report_export}

Owners of the test learning resource, learning resource managers and administrators download the report, either here or across courses under `Coaching > Order management`.

In the segment "Correctors", open the "Download report" entry in the row menu of a corrector. OpenOlat generates an Excel file with the state of that corrector's grading assignments. Before the download, you define the scope:

* The "Only completed orders" switch is turned on and limits the report to completed grading assignments. If you turn it off, the report covers all grading assignments of the entire time.
* As long as the switch is turned on, you narrow down the period with the "Predefined time periods" "Last month" and "Last year" or with the mandatory field "Close date". Both date fields must be filled in.

Then click "Export".

![Switch "Only completed orders" turned on, the buttons "Last month" and "Last year" and the mandatory field "Close date" with two date fields](assets/grading_report_export_dialog_v1_en.png){ class="shadow lightbox" title="Dialog for downloading the report" }

In the segment "Assignments", the "Report" button generates the same report for the grading assignments displayed there.

For each grading assignment, the report shows the status ("Unassigned", "Assigned", "Done"), the "Due date", the "Close date" and the "Missed deadline" flag.

The correction time is shown in two columns: "Correction (minutes)" is the time specified in the metadata of the questions, "Correction (real minutes)" is the time that OpenOlat recorded during the correction.

The Excel file contains three worksheets:

* "Correctors": for each corrector, the number of assignments and the correction time
* "Assignments": for each grading assignment, the status, the dates, the points and the correction time
* "Archive": grading assignments whose examinee, corrector or test learning resource has since been deleted. The correction time and the "Close date" are thus kept for remuneration. [:octicons-tag-16:{ title="from Release 21.0 (OO-6914)" }](https://track.frentix.com/issue/OO-6914)

![Columns "Course", "Reference", "Correction (minutes)", "Correction (real minutes)" and "Close date", preceded by name and username of corrector and examinee](assets/grading_report_archive_v1_de.png){ class="shadow lightbox" title="Archive worksheet of the Excel file" }

!!! note "Coaching"
    More information on cross-course correction.<br>
    [Coaching - Overview](../area_modules/Coaching/index.md)

[To the top of the page ^](#correction-workflow)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Test: Administration >](Test_administration/index.md)<br>
[Coaching - Assessment Orders >](../area_modules/Coaching_Assessment_Orders.md)<br>
[Set up a test >](Course_Element_Test/Test_Setup.md)<br>
[Coaching - Order management >](../area_modules/Coaching_Order_Management.md)<br>
[Coaching - Overview >](../area_modules/Coaching/index.md)

**Further reading**<br>
[How do I assess a test? >](../../manual_how-to/assessing_tests/assessing_tests.md)<br>
[How do I correct a test anonymously in OpenOlat? >](../../manual_how-to/assessing_tests_anonymously/assessing_tests_anonymously.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.md)

[To the top of the page ^](#correction-workflow)
