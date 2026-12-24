# Course Element "Self-test" {: #course_element_self_test}


## Profile {: #profile}

Name | Self-test
---------|----------
Icon | :o_icon_o_iqself_icon:
Available since | Release 7.1 or earlier
Functional group | [Assessment](Course_Elements/Assessment/index.md)
Purpose | Course element for integration of a learning resource "test" into a course
Assessable | no
Specialty / Note | Pre-configured course element "Test"

With the course element "Self-test", participants practise the content of the course and check for themselves where they stand. By default, they repeat the self-test as often as they like.

Before the start, participants read that OpenOlat saves their entries anonymously. They begin with "Start self-test".

![Before the start, participants read that their entries are saved anonymously, and begin with Start self-test](assets/course_element_self_test_view_v1_en.png){ class="shadow lightbox" title="Course element Self-test as seen by participants · 2026.12.24" }

## Tab "Self-test configuration" {: #tab_configuration}

The self-test embeds a learning resource of the type Test. In the course editor, in the tab "Self-test configuration", you choose an existing test with "Select", create a new one with "Create" or load a test from a file with "Import".

The tab then shows the details of the test, for example question types, achievable score and the cut value from which the test is passed. With "Preview" you view the test, with "Edit learning resource" you add questions, and with "Replace" you select a different test.

![The embedded test with question types, score and cut value; with Replace you select a different test](assets/course_element_self_test_config_v1_en.png){ class="shadow lightbox" title="Course editor, self-test, tab Self-test configuration · 2026.12.24" }

If points should count towards the [course assessment](Course_Settings_Assessment/index.md), use the course element ["Test"](Course_Element_Test/index.md). The points of the self-test serve self-assessment only, even if the toggle "Include in course assessment" is switched on in learning path courses.

Further down in the tab, under "Report", you define what participants see after submission:

* **Directly after submission**: By default, OpenOlat shows the results, controlled with "Show results after test has been submitted".
* **Later on the start page of the self-test**, when participants open the course element again: "Show assessment on test homepage" displays the results there, "Show performance summary on test homepage" a summary with score and status.

If the test has a cut value, results and performance summary show the success status "Passed" or "Not passed".

Coaches and course owners receive the results anonymised when they export the data via the [archiving](Course_Archiving/index.md) of the course.

The other tabs correspond to those of the course element "Test". The page [Set up a test](Course_Element_Test/Test_Setup.md) describes them and shows for the tab "Options" how you limit the attempts. You find the tabs "HighScore", "Reminders" and "Badges" in the course element "Test".

## Create and use tests {: #create_and_use_tests}

If you have not yet created a test, follow the instructions [How do I proceed when I create a test?](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)

For more information on tests, see the page [Configure tests](../learningresources/Configure_tests.md). For the use in a course, the page [Tests at course level](../learningresources/Tests_at_course_level.md) is particularly important.

A more extensive alternative to the self-test is the [course element "Practice"](Course_Element_Practice.md).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment >](Course_Elements/Assessment/index.md)<br>
[Course Settings - Tab Assessment >](Course_Settings_Assessment/index.md)<br>
[Course Element "Test" >](Course_Element_Test/index.md)<br>
[Course Administration: Archiving & Reporting >](Course_Archiving/index.md)<br>
[Set up a test >](Course_Element_Test/Test_Setup.md)<br>
[How do I proceed when I create a test? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.md)<br>
[Configure tests >](../learningresources/Configure_tests.md)<br>
[Tests at course level >](../learningresources/Tests_at_course_level.md)<br>
[Course Element "Practice" >](Course_Element_Practice.md)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)

[To the top of the page ^](#course_element_self_test)
