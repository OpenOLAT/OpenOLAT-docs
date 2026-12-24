# e-Assessment Administration: Test {: #test}

Here, system administrators define the defaults that apply to all tests: the signed test receipt, anonymous correction, the release of the assessment, the correction workflow and the additional sheet for the tests export. The settings are located in the System Administration under `Administration > e-Assessment > Test`.

Above the view there are four buttons side by side, the segments "QTI", "Correction", "Correction workflow" and "Tests export". The active segment is highlighted, a click on another one switches the view below.

## QTI [:octicons-tag-16:{ title="from Release 11.3 (OO-2535)" }](https://track.frentix.com/issue/OO-2535) {: #tab_QTI}

The test receipt confirms to participants that they completed the test at the stated time. In this segment, you enable the digitally signed test receipt with "Receipt of test results". For the signature, upload a certificate in .pfx format with a private key under "Certificate" and enter the corresponding password in the field "Certificate password". QTI (Question and Test Interoperability) is the standard in which OpenOlat stores tests.

The test receipt is an XML file. Participants download it after the test in the course element or receive it by e-mail if the test provides for this. With "Validate test receipt" you upload such a file, and OpenOlat checks whether the test receipt is valid.

![Receipt of test results ticked, below it the fields for certificate and password highlighted: here you enable the signed test receipt](assets/e-assessment_test_tab_QTI_v2_en.png){ class="shadow lightbox" title="Segment QTI on the Test page · 2026.11.18" }

[To the top of the page ^](#test)

---

## Correction {: #tab_correction}

With "Anonymous" under "Correction tool", system administrators specify that the correction tool hides the names of the participants.

Under "Release assessment" they also specify whether an assessment is released after the manual correction and participants can view it: "Not released" or "Released". This setting is the default for the course element Test; in the course element, it can be changed for the individual test under "Release assessment".

![Correction tool with Anonymous and Release assessment with Not released and Released highlighted: here you set anonymous correction and the release of the assessment](assets/e-assessment_test_tab_correction_v2_en.png){ class="shadow lightbox" title="Segment Correction on the Test page · 2026.11.18" }

[To the top of the page ^](#test)

---

## Correction workflow {: #tab_correction-workflow}

With the correction workflow, defined correctors receive personal grading assignments for tests. These can also be persons with an OpenOlat account who are not members of the course. You switch it on with the tick at "Enable correction workflow".

If the correction of a test is set to "Manual by correctors", coaches no longer correct it via the assessment tool in the course. How you set up the correction workflow for a test is described in [Test: Correction workflow](../../manual_user/learningresources/Test_correction_workflow.md).

The correction workflow informs the people involved by e-mail. Correctors receive a message when they are appointed and on each new assignment, plus two reminders. Participants receive a message as soon as their results are visible. Under "E-mail templates" you pre-write these e-mails, with "Translate" also in other languages.

Under "Visibility of correction's real minutes" you specify which roles see the correction time actually spent. The choices are administrator, learning resource manager, author and corrector.

![Enable correction workflow, Visibility of correction's real minutes and the E-mail templates highlighted: here you enable the workflow and adapt the e-mails](assets/e-assessment_test_tab_correction_workflow_v2_en.png){ class="shadow lightbox" title="Segment Correction workflow on the Test page · 2026.11.18" }

[To the top of the page ^](#test)

---

## Tests export [:octicons-tag-16:{ title="from Release 16.1 (OO-5648)" }](https://track.frentix.com/issue/OO-5648) {: #tab_tests_export}

If authors export a test as a handwritten exam, an additional page can be attached. You define the text of this page here under "Additional sheet" with "Edit". How authors export a test as a handwritten exam is described in [Test: Export handwritten exams](../../manual_user/learningresources/Test_handwritten_exams.md).

![Additional sheet with the Edit button highlighted: here you define the text of the attached page](assets/e-assessment_test_tab_tests_export_v2_en.png){ class="shadow lightbox" title="Segment Tests export on the Test page · 2026.11.18" }

[To the top of the page ^](#test)

---

## Further information {: #further_information}

[Test: Correction workflow >](../../manual_user/learningresources/Test_correction_workflow.md)<br>
[Test: Export handwritten exams >](../../manual_user/learningresources/Test_handwritten_exams.md)<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)<br>
[Coaching - Overview >](../../manual_user/area_modules/Coaching/index.md)<br>
[Test: Settings >](../../manual_user/learningresources/Test_settings.md)

[To the top of the page ^](#test)