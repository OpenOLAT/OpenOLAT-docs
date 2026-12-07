# Test: Settings {: #test_settings}

How many attempts participants have, what is displayed to them during the test and what they see after submitting it, you define in the settings of the test. You open them under `Test > Administration > Settings`. Owners of the learning resource, learning resource managers and administrators see the entry "Settings". The other entries of the menu are described on the page [Test: Administration](Test_administration/index.md).

[To the top of the page ^](#test_settings)

---


## Tabs of the settings {: #settings}

The "Options" tab is particularly important for tests. This is where you configure the entire test.

![Tabs "Metadata", "Info", "Share" and "Options", with "Options" active, on the left the opened Administration menu with the entry "Settings"](assets/test_settings_menu_settings_v1_en.png){ class="shadow lightbox" title="Settings of a test learning resource · 2026.09.28" }

In the tabs "Metadata", "Info" and "Share" you define further settings of the learning resource. If the module "Catalog" is set to "Catalog V1", the tab "Catalog" appears as well. Check in particular in the "Metadata" tab whether the license information corresponds to your requirements.

### Tab Options [:octicons-tag-16:{ title="from Release 20.3.0 (OO-8321)" }](https://track.frentix.com/issue/OO-8321)

In the "Options" tab you define how participants work through the test: how many attempts they have, what is displayed to them during the test, and what they see after completion.

!!! info "Important"
    If you include the test in a [course](Tests_at_course_level.md), the course element Test takes over the settings from the "Options" tab. If needed, you adapt them in the course editor in the course element in the tabs "Test configuration" and "Options". If "Use configuration of the learning resource" is selected there, the settings of the test apply; with "Adjust configuration" the settings of the course element apply.

    Whether the results appear on the start page of the test in the course is also defined in the course, see [Show assessment on test homepage](Course_Element_Test/Test_Setup.md#show_results_on_homepage).

#### Standard settings {: #default_settings}

With the standard settings you set all options of this tab in one step to typical values for a summative or a formative test. In the "Choose a profile..." selection list, choose the entry "Summative (real test)" or "Formative (exercise test)" and click "Apply configuration". Afterwards you can still adapt individual options yourself. The values are only saved with "Save".<br>
!["Choose a profile..." selection list and "Apply configuration" button: with them you apply the default setting for summative or formative tests](assets/test_settings_default_settings_v1_en.png){ class="shadow lightbox" title="Standard settings in the Options tab · 2026.12.04" }

#### Limit number of test attempts {: #limit_attempts}

Activate this option to define how often participants may run through the test. Enter the desired number in the "Max. number of attempts" field. The field of the same name in the test editor counts something else: how often participants may save their answer to a single question, see [Configure tests](Configure_tests.md#expert).

#### First successful attempt counts {: #block_after_success}

Once participants have passed the test, they cannot perform it again.

#### Anonymous users (guests) allowed {: #guest}

People without an OpenOlat account can also take the test if the course has an offer of the type "Guest", see [Guest access](../basic_concepts/guest_access.md#course_level). If "Allow to suspend" is ticked, guests can suspend the test as well. They can only resume it as long as they stay logged in as a guest. After logging out, a new test run starts. Guests receive no assessment in the course and do not appear in the assessment tool. After completion they see no results and receive no test receipt. Their completed test runs appear in the test statistics of the course under `Course > Administration > Test statistics` when you switch on the "Anonymous users" switch there, see [Test statistics](Statistics_Test.md#counted_runs). For each guest login, only the last test run counts, and only if it is completed.

#### Display only module, hide LMS {: #hide_lms}

With this option you prevent participants from calling up other OpenOlat functions during the test. OpenOlat hides the rest of the user interface and only shows it again after the test has been finished.

#### Show question title {: #show_question_titles}

Select the checkbox to show participants the titles of the questions. If the titles are hidden but the menu navigation is shown, an anonymized title appears there.

#### Show menu navigation {: #show_menu}

If the checkbox is selected, the participants see the menu navigation with all questions of the test next to the questions. How the participants get to another question also depends on the "Navigation mode" setting in the [test editor](Configure_tests.md#expert):<br>
With "Non linear" the next question appears automatically after "Submit answer". If the question shows a feedback, it stays on screen, and the participants move on with the "Next question" button. They choose another question in the menu navigation. If the menu navigation is switched off, the "Test question menu" button below the question leads to an overview of the questions, from which they choose another question.<br>
With "Linear" the question stays on screen after "Submit answer". As long as the "Limit number of attempts" setting in the test editor allows further submissions, the participants can still change their answer there. With the "Next question" button they move on and cannot go back to earlier questions. The menu navigation then only shows the questions, a click on it does not open a question. Whether "Next question" appears before saving depends on the option "Allow skipping questions" in the test editor.

#### Personal notes {: #notes}

You can allow participants to create personal notes during the test, which are no longer available after the test has been completed.

#### Show number of questions and progress in test {: #question_progress}

Select the checkbox to show participants the number of questions.

#### Show points and score in test {: #score_progress}

Select the checkbox to show participants their current score in the test history.

#### Show questions max. points {: #max_score_question}

If the checkbox is marked, the maximum achievable points per question in the test are displayed.

#### Allow to suspend {: #allow_suspend}

If the checkbox is ticked, participants can interrupt the test. OpenOlat saves the previous answers, and the participants answer the remaining questions later.

#### Allow to cancel {: #allow_cancel}

If the checkbox is ticked, the participants see the "Cancel test" button. With it they end the test and discard all answers of this test run, including those already saved with "Submit answer". A cancelled test does not count as an attempt (see [Limit number of test attempts](#limit_attempts)), and the participants can start it again.

#### Generate a test receipt {: #digital_signature}

If the option is ticked, OpenOlat creates a test receipt as an XML file after the test has been finished. With it, the test result can be verified. The participants download it in the "Test receipt" row. The option only appears if system administrators have [switched on the test receipt](../../manual_admin/administration/e-Assessment_Test.md#tab_QTI). The test receipt is only created if a certificate for the signature is also stored there.<br>
If "Generate a test receipt" is ticked, the option "Send the test receipt per mail" appears as well. If it is also ticked, the participants additionally receive the test receipt as an attachment to an email.<br>
![Highlighted "Test receipt" row with the "Download" link and the creation date, above it the number of attempts, score and status](assets/Testquittung_DE.png){ class="shadow lightbox" title="Performance overview of a completed test" }

#### Show feedbacks {: #show_feedbacks}

If the checkbox is ticked, the participants see the feedbacks during the test. This applies to the feedbacks of all questions and to the feedback that you add at the level of the test. Without the tick, OpenOlat shows no feedbacks. You define the individual feedbacks in the test editor.

#### Show results after test has been submitted {: #results}

If the checkbox is ticked, the participants see their result after finishing the test. You select what they see below under "Overview results":<br>
**Test summary**: a summary of the entire test, with points and passed/failed.<br>
**Section summary**: a summary per section.<br>
**Question summary**: a summary per question.<br>
**Answer, submitted by participant**: each question together with the answer of the participant.<br>
**Solution**: each question together with the correct solution. If a correct solution is stored in the "Feedback" tab of a question, it appears as well.

[To the top of the page ^](#test_settings)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Test: Administration >](Test_administration/index.md)<br>
[Tests at course level >](Tests_at_course_level.md)<br>
[Set up a test >](Course_Element_Test/Test_Setup.md)<br>
[Configure tests >](Configure_tests.md)<br>
[Roles and Rights: Guest access >](../basic_concepts/guest_access.md)<br>
[Test statistics >](Statistics_Test.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.md)

**Further reading**<br>
[How do I proceed when I create a test? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)<br>
[Test editor >](Test_editor_QTI_2.1/index.md)

[To the top of the page ^](#test_settings)
