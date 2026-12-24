# Test statistics {: #test_statistics}


The test statistics allow you to perform a course-related, anonymous statistical assessment of the OpenOlat tests of a course. All tests included in the course are displayed.

You open the test statistics in the course administration under:<br>`Course > Administration > Test statistics`

You can also open the evaluation of a single test with the "Test Statistics" button in the segment "Participants" of the "Test" course element, see [Export tests](Test_export.md#export_results). For a test learning resource with the usage "Standalone", the menu item in its administration is called "Test statistics", see [Test: Administration](Test_administration/index.md).

![Test statistics menu item marked in the open Administration menu of a course](assets/statistics_test_v2_en.png){ class="shadow lightbox" title="Administration menu of a course · 2026.10.07" }


Both the key figures for a test and further analyses of the completion time, average points per question and the percentage of correct answers per question are displayed. Furthermore, key figures such as the number of participants who have completed the question, the average number of points and processing time etc. are displayed and visualized for each question. Using key values for test assessment and item analysis, you can assess a test in terms of difficulty and suitability, for example.

A download of the raw data and a print version are also available here. The Excel file from "Download raw data" contains the sheet "Export information", which records which course and course element the data comes from, and when and by whom it was downloaded, see [Export tests](Test_export.md#export_information). [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9812)" }](https://track.frentix.com/issue/OO-9812)

Access to the test statistics is not only available to the course owners but also to all coaches of the course. Other members see the menu item if they have been granted the right "Statistics", see [Assignment of additional rights](Members_management.md#additional_rights).

## Which test runs count {: #counted_runs}

Anyone comparing the results of a test sees each person once: the test statistics count only the last test run of each person, and only if it is completed. Under `Course > Administration > Test statistics`, course owners choose whose test runs are included with the switches in the "Participants:" row above the key figures: "Member" for members of the course, "Non-member" for all other persons with a test run. Coaches see the statistics without these switches. If the test allows guests, the row also contains the "Anonymous users" switch. It is switched off at the start. When it is switched on, the test runs of guests count as well, again only the last one per guest login, if it is completed. The statistics you open with the "Test Statistics" button in the "Test" course element do not show these switches. How you admit guests to the test is described under [Anonymous users (guests) allowed](Test_settings.md#guest).

## Key figures on score adjustments [:octicons-tag-16:{ title="from Release 21.1 (OO-9599)" }](https://track.frentix.com/issue/OO-9599) {: #adjustment_figures}

Whether a question works as a question also shows in how often its points had to be corrected afterwards. For an automatically corrected question, the key figures of the question therefore contain two additional values as soon as at least one answer has been adjusted. You find the key figures of a question by expanding the section on the left in the test statistics and selecting the question.

* **Number of adjustments**: for how many answers the automatically calculated score was adjusted afterwards.
* **Average adjustment**: by how many points the score was adjusted on average, with sign, for example "+0.8".

Both values also take into account questions that the person did not read or did not answer, as soon as points were adjusted there, for example with the action "Set score for all participants". The number of adjustments therefore matches the column "#Adjusted" of the correction tool. [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9825)" }](https://track.frentix.com/issue/OO-9825)

A high number of adjustments indicates that the question or its solution should be revised. Without an adjustment, the two values are missing, as they are for questions that are corrected by hand, because there is no adjustment there. How to adjust the score is described on the page [Assessing tests](Assessing_tests.md#adjust_score).

[To the top of the page ^](#test_statistics)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Export tests >](Test_export.md)<br>
[Test: Administration >](Test_administration/index.md)<br>
[Members management >](Members_management.md)<br>
[Test: Settings >](Test_settings.md)<br>
[Assessing tests >](Assessing_tests.md)

**Further reading**<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)<br>
[Course statistics >](Statistics_Course.md)<br>
[Survey statistics >](Statistics_Survey.md)

[To the top of the page ^](#test_statistics)
