# Evaluate and manage tests {: #test_results}

Participants have worked on a test, and now the results need to be corrected, assessed and secured, or an error in the test must be fixed. This page is intended for course owners and coaches. It describes what follows once a test is included in the [course element "Test"](index.md): changing and replacing tests, viewing and assessing test runs, tracing the test history and archiving test results. How you set up the course element in the course editor is described on the page [Set up a test](Test_Setup.md).


## Changes to tests and self-tests {: #changes}

!!! warning "Attention"

    As soon as someone has started a test or self-test as a participant, you can edit it only to a limited extent under "Edit learning resource". Therefore, finish a test completely before participants can start it.

You can still correct titles and the texts of questions and answers. Questions of the types "Hottext" and "Gap FIB text" are the exception: leave their text unchanged. From then on, the set of questions, the scores and the correct solutions are fixed. This way, all participants work on the same test, and every saved result belongs to a clearly identified version.

If you nevertheless need to change questions, scores or solutions, replace the test:

### Replacing tests that have already been edited [:octicons-tag-16:{ title="from Release 19.1.10 (OO-8400)" }](https://track.frentix.com/issue/OO-8400) {: #tab_replace_tests}

First copy the Test learning resource in the authoring area and edit the copy. There you add new questions, for example, or correct a wrong solution.

Then open the relevant course element in the course editor, switch to the "Test configuration" tab and click on "Replace". Select the prepared copy of the test.

In the next step, two options are available:

* **Controlled replacement**: All previous test runs become invalid, including ongoing and suspended ones, and OpenOlat deletes the existing assessments. You receive the previous results as a ZIP download.

* **Replace only**: OpenOlat replaces the test. Finished test runs remain valid, existing assessments remain unchanged. OpenOlat collects ongoing and suspended test runs and marks them as invalid.

!!! warning "Attention"

    Select "Replace only" if the same score can be achieved in the new test as before. If, for example, 10 points could be achieved before and 12 can be achieved now, the existing assessments still show a maximum of 10 points. You then correct these assessments by hand in the assessment tool.

Below the options, the dialog shows the impact, which you explicitly confirm. With "Replace and publish", OpenOlat replaces the test and publishes the course element immediately.

**Example of the controlled replacement:**
![Impact of the controlled replacement and comparison of the current and the new test with messages on question types and score](../assets/course_element_test_replace_resource1_v2_en.png){ class="shadow lightbox" title="Replace test dialog in the course editor, Test configuration tab · 2026.11.03" }

After the replacement, the link "Show history" also appears next to the "Replace" button. What it shows is described in the section [Test history](#history).

[To the top of the page ^](#test_results)

---


## View and assess tests {: #assess}

Anyone who wants to correct and assess completed tests finds all test runs of the course in the [assessment tool](../Assessment_tool_overview/index.md). Coaches and owners of the course as well as members with the right ["Assessment tool"](../Members_management.md#right_assessment_tool) have access to it: `Course > Administration > Assessment tool`.

Select the desired course element "Test" in the menu on the left. Buttons appear side by side above its view: the segments, among them "Overview" and "Participants". The active segment is highlighted, and a click on another one switches the view below. The segment "Participants" shows all participants with their processing status for this course element, and in the "Status" column you see whether an assessment is required. The overview of the assessment tool already shows open assessments in the area "Open reviews".

Alternatively, you view and manage the results of a specific test in the course itself, outside the course editor, directly at the respective course element "Test". To do this, switch to the segment "Participants". Next to it, the segments "Overview", "Preview" and "Communication" are available to you as an owner or coach, as an owner also "Reminders". The segment "Badges" exists if badges are awarded in the course; coaches see it if the course allows them to award badges.

![Participants with attempts, score and status as well as an open row menu with the assessment actions](../assets/course_element_test_run_participants_v1_en.png){ class="shadow lightbox" title="Segment Participants of the course element Test · 2026.10.01" }

In the assessment tool and in the course, the segment "Assessment inspection" is added if the course has at least one configuration for the [assessment inspection](../Assessment_inspection.md): `Course > Administration > Assessment management > Segment "Configuration assessment inspection"`. This requires that system administrators have switched on the assessment inspection in the system administration: `Administration > e-Assessment > Assessment management > Segment "Assessment management configuration"`.

If the course has an exam in [assessment mode](../Assessment_mode.md), owners and coaches also see the segment "Assessment mode". It is there for every course element "Test" of the course, also for tests outside the exam. It remains until the exam has ended and the day of its planned end including follow-up is over. The segment shows all exams of the course as in the area "Assessment mode" of the assessment tool, with the line showing how many participants have already been in OpenOlat: [How many participants have already been in OpenOlat](../Assessment_mode.md#participant_count)<br>
Who can start and finish the exam in this segment is described in the section [Who can start and finish an exam manually](../Assessment_mode.md#start_stop_rights).

If the option "Manual by correctors" is selected under "Correction" in the course element, the correctors registered in the learning resource Test assess the test runs: [Correction](Test_Setup.md#correction_mode). They find their orders across courses in [Coaching](../../area_modules/Coaching/index.md) under ["Assessment orders"](../../area_modules/Coaching_Assessment_Orders.md#tab_grading_assignments). If they coach courses themselves, the orders are there in the segment "Grading assignments". If they manage the correction workflow, for example as owner of the test, they find their orders under `Coaching > Order management`.


[To the top of the page ^](#test_results)

---


## Test history {: #history}

Anyone who has replaced the test learning resource of a course element keeps the previous results, sees the history of the assignments and can still open the statistics of every test learning resource used.

**A)** If you replace the test learning resource with the option ["Controlled replacement"](#tab_replace_tests), OpenOlat automatically saves the test results achieved so far with this course element and exports them as a ZIP file. The export also contains an Excel file with the test results of the individual participants.

**B)** An overview at the "Replace" button in the course editor, in the tab "Test configuration", shows when which test learning resource was replaced in the course element. Click on the small arrow next to the button and then on "Show history".

![Link "Show history" in the drop-down menu of the "Replace" button](../assets/course_element_test_replace_resource2_v1_en.png){ class="shadow lightbox" title="Test configuration tab in the course editor · 2026.10.01" }


The dialog "History of the test resources" shows for each test learning resource:

* **Assigned on**: when the test learning resource was assigned to the course element.
* **Assigned by**: who assigned it.
* **Runs in this course**: how often the test learning resource was completed in this course. The runs can come from different people who have each taken the test once, or from one person who has completed it several times. Each completion counts as a run.

![Columns Assigned on, Assigned by and Runs in this course marked, one row per assignment of a test learning resource](../assets/course_element_test_replace_resource3_v2_en.png){ class="shadow lightbox" title="History of the test resources dialog · 2026.10.01" }


**C)** If you replace the test learning resource, OpenOlat also creates new test statistics with the new test learning resource. As an owner or coach, select the course element "Test" and the segment "Participants" when the course editor is closed. There you find the "Test Statistics" button.

![Course element Test in the course menu, segment Participants and the "Test Statistics" button above the list of participants marked](../assets/course_element_test_replace_statistic1_v2_en.png){ class="shadow lightbox" title="Segment Participants of the course element Test · 2026.11.03" }

If participants in this course have worked on more than one of the test learning resources used, a selection appears at the top right of the test statistics with which you switch between the statistics of the different test versions (test learning resources used).

![Open selection of the test version at the top right of the test statistics, with the current and the previously used test learning resource](../assets/course_element_test_replace_statistic2_v2_en.png){ class="shadow lightbox" title="Test statistics in the course element Test · 2026.11.03" }


[To the top of the page ^](#test_results)

---


## Archiving test results [:octicons-tag-16:{ title="from Release 17.1.0 (OO-6466)" }](https://track.frentix.com/issue/OO-6466) {: #archive}

Anyone who wants to back up the test results of a course collectively, for example together with the results of other assessable course elements, archives them in the [course archiving](../Course_Archiving/index.md): `Course > Administration > Archiving & Reporting`.

There you download the course results of all assessable course elements (including tests). Alternatively, you select only the results of specific tests and save only those. To do this, select `Course > Administration > Archiving & Reporting > Course archiving > Create archive`. In the wizard, select the archive type "Partial archive" and select the desired test elements in the step "Select course elements". In the step "Settings", choose either "Standard settings" or "Customised" for "Course elements" to adjust the archiving options.

With "Customised" you choose between two variants for the course element "Test" under "Export":

* **Standard**: The export contains detailed test results for each participant in the form of an HTML document and an Excel file with the raw data.
* **"Advanced – with PDF"**: The option creates the same ZIP file and also adds PDF files with the detailed results for each participant.<br>Please note: Depending on the number of PDF files, creating this ZIP file may take some time.

If the test contains essay questions and the option "Advanced – with PDF" is selected, you can activate the setting "Separate PDF file for each essay question" below under "Additional option". OpenOlat then places the answer to each essay question in the archive as a separate PDF file. [:octicons-tag-16:{ title="from Release 19.1.27 (OO-8964)" }](https://track.frentix.com/issue/OO-8964)

![Export as Standard or Advanced with PDF, plus a separate PDF file for each essay question](../assets/course_element_test_archive_export_v1_en.png){ class="shadow lightbox" title="Settings step in the Archive course dialog · 2026.10.01" }

After the wizard, OpenOlat creates a ZIP file. It is available in the course archiving area for a limited time, 10 days by default. There you download, copy or delete the file.

In the archive, each PDF file is located in the folder of the participant, named after the person, course element and test. You get the PDF files collected in one folder via the "Export results" button in the segment "Participants" of the course element with the option "All PDF files in one folder". How the files are named and stored there is described on the page [Export tests](../Test_export.md#pdf_files). [:octicons-tag-16:{ title="from Release 21.1 (OO-9600)" }](https://track.frentix.com/issue/OO-9600)

You can also download the raw data of tests via the [test statistics](../Statistics_Test.md): `Course > Administration > Test statistics`. There you will also find the graphical evaluation.

[To the top of the page ^](#test_results)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "Test" >](index.md)<br>
[Set up a test >](Test_Setup.md)<br>
[Assessment tool - overview >](../Assessment_tool_overview/index.md)<br>
[Assessment management: Assessment inspection >](../Assessment_inspection.md)<br>
[Assessment management: Assessment mode >](../Assessment_mode.md)<br>
[Coaching - Overview >](../../area_modules/Coaching/index.md)<br>
[Coaching - Assessment Orders >](../../area_modules/Coaching_Assessment_Orders.md)<br>
[Course Administration: Archiving & Reporting >](../Course_Archiving/index.md)<br>
[Export tests >](../Test_export.md)<br>
[Test statistics >](../Statistics_Test.md)

**Further reading**<br>
[Assessing tests >](../Assessing_tests.md)

[To the top of the page ^](#test_results)
