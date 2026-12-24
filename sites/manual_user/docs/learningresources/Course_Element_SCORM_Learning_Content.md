# Course Element "SCORM 1.2" {: #course_element_scorm}

## Profile {: #profile}

Name | SCORM 1.2
---------|----------
Icon | :o_icon_o_scorm_icon:
Available since | Release 7.1 or earlier
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Integration of SCORM packages, created with other authoring tools
Assessable | yes
Specialty / Note | 

With the course element "SCORM 1.2", you embed interactive learning content in a course that was created with another authoring tool. SCORM stands for "Sharable Content Object Reference Model" and is a standardized format for interactive e-learning modules. OpenOlat supports the version SCORM 1.2. You create the SCORM package outside of OpenOlat. The learning resource with the learning content is also called "SCORM 1.2". [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9345)" }](https://track.frentix.com/issue/OO-9345){:target="_blank"}

In the course, participants open the learning content with "Start learning module". If it should start without this click, switch on the option [Skip launch page](#skip_launch_page) in the course editor.

![Before the first attempt, participants see that they have no score yet and open the SCORM package with "Start learning module"](assets/course_element_scorm_view_v1_en.png){ class="shadow lightbox" title="Course element SCORM 1.2 as seen by participants · 2026.12.24" }

!!! warning "SCORM for learning, the Test course element for exams"
    SCORM is suited for knowledge transfer and for exercises that participants work on alone. The result from SCORM, that is the score or "Passed", reflects the learning status. The SCORM package runs entirely in the participants' browser, so a person with technical skills can view answers there and change the transferred result. We therefore recommend conducting exams and certifications exclusively with the [Course Element "Test"](Course_Element_Test/index.md).

## Coach view {: #coach_view}

As a coach, you see in the course how far the participants have progressed. If you open the course element, several buttons appear side by side above its view: the segments "Overview", "Participants" and "Preview". The active segment is highlighted, and a click on another one switches the view below. "Overview" and "Participants" show the progress of the participants, "Preview" opens the learning content.

![Role Coach selected, segments Overview, Participants and Preview, the overview shows Passed, Not passed and the distribution of the score](assets/course_element_scorm_coach_v2_en.png){ class="shadow lightbox" title="Course view of the SCORM 1.2 course element · 2026.10.08" }

In the segment "Participants", a click on a person opens their assessment. Above the assessment, a list shows which data the SCORM package has transmitted for this person, with the current state of each chapter (SCO, Sharable Content Object). The section [Details of a SCORM course element](Assessment_of_course_modules.md#scorm_details) describes what the list shows. [:octicons-tag-16:{ title="from Release 20.3.11 / 21.0.6 / 21.1.1 (OO-9935)" }](https://track.frentix.com/issue/OO-9935)

If the option "Don't transfer scoring information" is selected under "Transfer score from SCORM" in the course editor, the course element opens the learning content directly.

[To the top of the page ^](#course_element_scorm)

---

## Owner view {: #owner_view}

As an owner, you set up reminders directly in the course view. If you open the course element in the course, the segment "Reminders" is available for this in addition to the segments of the coaches.

![Role Owner selected, additional segment Reminders next to Overview, Participants and Preview](assets/course_element_scorm_owner_v2_en.png){ class="shadow lightbox" title="Course view of the SCORM 1.2 course element · 2026.10.08" }

[To the top of the page ^](#course_element_scorm)

---

## Editing in the editor {: #editor}

As an owner of the course, you create and edit the "SCORM 1.2" course element just like any other course element in the course editor: `Course > Administration > Course editor`. You then configure it in the tabs.


### Tab "Learning content" {: #editor_tab_learning_content}

In the "Learning content" tab, you select the SCORM package and determine how it appears to participants and whether its results count towards the assessment. The tab is divided into the areas "SCORM", "Settings" and "Grading configuration".

![Embedded SCORM package with the buttons "Preview" and "Replace", "Achievable score" shows the value 20 from the area "Grading configuration", in between the area "Settings"](assets/course_element_scorm_tab_learning_content_v5_en.png){ class="shadow lightbox" title="Course editor, SCORM 1.2, tab Learning content · 2026.12.24" }

#### SCORM {: #scorm }

As long as you have not selected a SCORM package, the area "SCORM" shows the note "No SCORM package selected yet" and offers two ways:<br>
**Select:** You connect the course element with a SCORM package that already exists as a learning resource.<br>
**Import:** You upload a new SCORM package as a ZIP file directly in the course element. OpenOlat creates a new learning resource "SCORM 1.2" from it.<br>
With "Select", the dialog "Select SCORM package" opens. It first shows the view "My SCORM packages" with all SCORM packages you own. Click the row of a SCORM package and then "Select" to assign the package to the course element. Which SCORM packages the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).<br>
Once a SCORM package is selected, the area shows its title. If you have entered a [Maximum score](#maximum_score) under "Grading configuration", this value appears under "Achievable score". "Preview" opens the package as participants see it. With "Replace" you select a different SCORM package; via the arrow next to it, you upload one with "Import".

!!! note "Import"
    You can also import SCORM packages in the authoring area, see [Actions in Authoring > Import](../area_modules/authoring_new_course.md#import-learning-resources).

#### Display module {: #display_module }

You have 4 options to choose from:<br>
**Show module within OpenOlat:**<br>
OpenOlat shows the main navigation at the top in addition to the SCORM module.<br>
**Show only module:**<br>
OpenOlat hides the main navigation when the course element opens and shows the SCORM module in the entire browser window.<br>
**Show module in full screen mode:**<br>
\- The module takes up the entire space<br>
\- All navigation elements, except for the "Back" link to the course, are hidden<br>
\- Suitable for modules with a single "Sharable Content Object"<br>
**Show module in full screen mode, without "Back" link:** <br>
\- The module takes up the entire space<br>
\- All navigation elements are hidden<br>
\- The "Back" link to the course is not available<br>
\- Suitable for modules with a single "Sharable Content Object" and their own navigation<br>
A "Sharable Content Object" (SCO) is a chapter of the package. The module menu shows how many SCOs a package contains. The fields "Show module menu" and "Show module navigation buttons" appear for the first two variants.

#### Show module menu {: #show_module_menu }

If this checkbox is selected, OpenOlat displays the menu of the SCORM package on the left. This menu lists the SCOs of the package and replaces the course menu while the SCORM content is open. Many SCORM contents come with their own navigation. In this case, you can hide the module menu to give the SCORM content more room. When participants leave the SCORM content with "Back", the course menu reappears.

#### Show module navigation buttons {: #show_module_navigation_buttons }

If a SCORM learning content consists of several SCOs, participants switch between the SCOs with two buttons. With this option, OpenOlat shows the buttons at the right above and below the content as arrow icons with the tooltips "Previous" and "Next".

#### Skip launch page {: #skip_launch_page }

With this option, the SCORM content launches immediately as soon as participants select the course element in the course menu. Without this option, OpenOlat first shows a launch page on which participants open the content with "Start learning module".

#### Close module automatically on finish {: #close_module_on_finish }

OpenOlat closes the SCORM learning content automatically as soon as the SCORM package reports the end of the session, and the participants return to the course view.

#### Grading configuration {: #assessment_configuration }

Here you determine whether the result from the SCORM package counts towards the assessment and how many attempts participants have.<br>
If assessments already exist for the course element, OpenOlat displays the settings under "Grading configuration" that change the assessment result as read-only. "Prevent the score from decreasing on subsequent attempts", "Count attempts only if score is transferred" and "Maximum number of attempts" remain editable, as do the areas "SCORM" and "Settings". With "Enable edit mode" you make the other settings editable again, see [Read-only assessment configuration](Course_Elements/index.md#assessment_config_read_only). [:octicons-tag-16:{ title="from Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

#### Transfer score from SCORM {: #transfer_score }

SCORM packages can transfer a result to OpenOlat, for example a score or the status "passed". Here you determine which result OpenOlat takes over into the assessment. With "Transfer score value" or "Transfer passed value", the list [Details of a SCORM course element](Assessment_of_course_modules.md#scorm_details) shows which data your package has transmitted after a run.<br>
**Don't transfer scoring information:** The course element runs as pure learning content. On the launch page, participants choose between "Remember learning status in module" and "Preview mode, learning status not stored" and open the content with "Start learning module". Under "Grading configuration", only the field "Maximum number of attempts" follows.<br>
**Transfer score value:** OpenOlat adds up the scores of all SCOs of the package and takes over the sum into the assessment.<br>
**Transfer passed value:** The course element shows only the status. "Passed" applies as soon as every SCO of the package has reported the status "passed". If the package transfers a different status, for example "completed", "Not passed" applies. Only the fields "Include in course assessment" (in learning path courses) and "Maximum number of attempts" follow. The fields "Maximum score", "Score needed to pass", "Prevent the score from decreasing on subsequent attempts" and "Count attempts only if score is transferred" belong to the option "Transfer score value".

#### Maximum score {: #maximum_score }

So that participants can put their result into context, OpenOlat shows the maximum next to the score achieved. Enter here, as an integer between 0 and 100, the highest score the SCORM package awards. Without an entry, 100 applies. If the package transfers a higher score than this maximum, OpenOlat takes it over unchanged, also into the course assessment. If the package awards far more points than the other course elements, balance its weight with the [Scaling factor for course assessment](#score_scaling).

#### Score needed to pass {: #score_needed_to_pass }

If the SCORM package transfers a score to OpenOlat, you define here with an integer value how many points are needed to pass the course element.

#### Prevent the score from decreasing on subsequent attempts {: #prevent_decreasing_score }

With this option, the best result counts: OpenOlat takes over the score of a new attempt if it is higher than the stored one. Otherwise, the previous result remains valid. If the checkbox is not selected, the last attempt counts: its score replaces the previous result, even if it is lower. By default, the checkbox is selected. The field appears if the option "Transfer score value" is selected under "Transfer score from SCORM".

#### Include in course assessment {: #include_in_course_assessment }

This switch determines whether passing the course element and any points earned here are included in the overall assessment of the course. In learning path courses, the switch appears as soon as the option "Transfer score value" or "Transfer passed value" is selected under "Transfer score from SCORM". In conventional courses, you define in the [Course Element "Structure"](Course_Element_Structure.md) which course elements count towards the overall assessment.

#### Scaling factor for course assessment [:octicons-tag-16:{ title="from Release 18.2.0 (OO-7378)" }](https://track.frentix.com/issue/OO-7378) {: #score_scaling }

With the scaling factor, you determine how strongly the score from the SCORM package counts compared to the other course elements. For the course assessment, OpenOlat multiplies the score by this factor: with the factor 0.5, 80 points count as 40 points. Enter the factor as a fraction or a number, for example 1/2, 1/3, 2 or 0.5. The field appears in learning path courses if the scoring "Sum with weighting" is selected in the course settings. In the course element, "Transfer score value" must also be selected and "Include in course assessment" switched on. More about this under [Course assessment with points: Sum with weighting](Course_Settings_Assessment/index.md#evaluation_with_points_weighting).

#### Count attempts only if score is transferred {: #count_attempts_if_score_transferred }

By default, OpenOlat counts every start of the SCORM learning content as an attempt. This option works together with "Prevent the score from decreasing on subsequent attempts": if both checkboxes are selected, an attempt only counts when the SCORM package transfers a higher score than the stored one. Participants thus keep their permitted attempts if they only open the learning content briefly. If only this checkbox is selected, every start counts. The SCORM package determines whether the score arrives during the session or only at the end. The field appears if the option "Transfer score value" is selected under "Transfer score from SCORM".

#### Maximum number of attempts {: #max_attempts }

In the drop-down menu, you define how many attempts are allowed for this SCORM course element (unlimited or a number between 1 and 20). Once participants have used up all attempts, the launch page shows the note "Maximum number of attempts is reached." instead of the button "Start learning module". If "Skip launch page" is selected, the launch page with the note opens in this case as well.

[To the top of the page ^](#course_element_scorm)

---


<a id="layout"></a>

### Tab "Display content" [:octicons-tag-16:{ title="from Release 9.0.0 (OO-619)" }](https://track.frentix.com/issue/OO-619) {: #editor_tab_display_content}

In the "Display content" tab, you determine how OpenOlat presents the SCORM content in the course. In the display mode "Standard", the fields "Embed JavaScript library", "Embed glossary terms" and "Adapt layout" cannot be selected; they only take effect in the mode "Optimized for OpenOlat".

If a [content domain](../basic_concepts/Content_Domain.md) (separate address for content) is set up in the server configuration, OpenOlat delivers the content through it, in both display modes. You do not set anything for this in this tab. Scripts in the content therefore have no access to the OpenOlat session, that is the login of the person who opens the content. The SCORM package works with all its scripts. [:octicons-tag-16:{ title="from Release 21.0 (OO-7612)" }](https://track.frentix.com/issue/OO-7612){:target="_blank"}

![Display mode Standard selected, JavaScript, glossary and layout therefore not selectable, display height and content character set set to automatic](assets/course_element_scorm_tab_display_content_v3_en.png){ class="shadow lightbox" title="Tab Display content in the course editor · 2026.10.08" }

#### Use standard configuration {: #use_standard_configuration }

You define the display of a SCORM package in two places: in the settings of the learning resource in the [tab "Layout"](SCORM_Administration.md#tab_layout) and here in the course element. With "Use standard configuration" you choose which settings apply in the course:<br>
**Use from learning resource layout configuration:** The course element shows the SCORM package as defined in the settings of the learning resource. The fields below show these values and cannot be changed here.<br>
**Modify:** You set the fields below yourself for this course element. The settings only apply here; the learning resource and other courses that use it remain unchanged.<br>
If a SCORM content looks different in the course than when the learning resource is opened directly, check this selection: with "Modify", the course uses its own values. The field "Use standard configuration" appears if layout settings of the learning resource are stored for the embedded SCORM package, for example after saving in the "Layout" tab of the learning resource. If the field is missing, the fields of the course element apply.

#### Display mode {: #display_mode }

Select "Standard" mode to display the resource as is. This mode is suitable for resources that experience display issues in "Optimized for OpenOlat" mode. For SCORM learning content, "Standard" mode is recommended, as OpenOlat has no control over the layout of the SCORM content (aspect ratio, etc.).<br>
Select the "Optimized for OpenOlat" mode if you<br>
\- want to embed the course layout in the page and apply it to the SCORM content,<br>
\- want to use a JavaScript library,<br>
\- want to use the OpenOlat glossary on this page<br>
\- or want the page height to be calculated automatically.

#### Embed JavaScript library {: #embed_javascript }

To use the features of the "Optimized for OpenOlat" display mode, the "jQuery" JavaScript library must be enabled. If you experience display issues with your content, do not select a library.

#### Embed glossary terms {: #embed_glossary_terms }

Select this option so that OpenOlat can highlight glossary terms in the content if you have configured a glossary in your course. This option requires the use of the "jQuery" JavaScript library.

#### Display height {: #display_height }

In this drop-down menu, you set the height of the content display area: "Automatic" adjusts it to the current window height, or you select a fixed value. The setting "Automatic" works better when JavaScript is embedded.

#### Adapt layout {: #adapt_layout }

Select the "OpenOlat stylesheets" option to apply the layout defined in OpenOlat and in the course to your page (font, colors, size, etc.). If you do not want this customization, select the "None" option.

#### Content character set {: #content_character_set }

OpenOlat attempts to automatically detect the character set. If the "Automatically" option does not produce the desired display, select a predefined character set for the content. If no encoding is specified, OpenOlat uses the ISO-8859-1 character set by default.

#### JavaScript character set {: #javascript_character_set }

Here you select a predefined character set for the JavaScript code. By default, the same character set applies as for the content.

!!! note "Note"

    OpenOlat usually shows SCORM learning content with a launch page. If the SCORM learning content includes assignments and tests, this launch page shows the score achieved and the remaining attempts to complete the learning content successfully.

[To the top of the page ^](#course_element_scorm)

---


### Tab "HighScore" [:octicons-tag-16:{ title="from Release 11.3 (OO-2133)" }](https://track.frentix.com/issue/OO-2133) {: #editor_tab_highscore}

In the "HighScore" tab, you activate and configure the highscore for this course element. The highscore compares the results of the participants and ranks the individual result in comparison. The tab is only active if the option "Transfer score value" or "Transfer passed value" is selected under "Transfer score from SCORM" in the "Learning content" tab. With "Transfer passed value", OpenOlat does not take over any points from the SCORM package, so participants do not see a highscore in this case.

!!! note "Highscore"
    The highscore settings are described in the section [Course elements > Highscore](Course_Elements/index.md#highscore).

[To the top of the page ^](#course_element_scorm)

---

### Tab "Reminders" [:octicons-tag-16:{ title="from Release 16.0.0 (OO-5447)" }](https://track.frentix.com/issue/OO-5447) {: #editor_tab_reminders}

Owners of the course create reminders in the course editor in the tab "Reminders" or directly in the course: if they open the course element outside of the editor, the segment "Reminders" is available to them there.

Both ways let you create a new reminder with "Add reminder". In the three-dot menu next to it, "Show preview" shows which persons the rules currently apply to, and "Show sent reminders" lists the ones already sent. Created reminders appear in a list. A click on the plus sign at the start of a row shows the rules of the reminder. In the expanded row, "Show e-mail message" shows the e-mail that is sent. With "Send reminders now" you trigger the dispatch immediately.

![Add reminder button and menu with preview and sent reminders, below it one reminder with its rules](assets/course_element_scorm_tab_reminders_v3_en.png){ class="shadow lightbox" title="Tab Reminders in the course editor · 2026.10.08" }

[To the top of the page ^](#course_element_scorm)

---


### Tab "Badges" [:octicons-tag-16:{ title="from Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #badges}

If the awarding of badges is enabled in the course settings, the course editor shows the tab "Badges" for this course element. There you create a badge specifically for this course element. Owners of the course enable the awarding under:<br>
`Course > Administration > Settings > Tab "Assessment" > Section "Badges"`

[To the top of the page ^](#course_element_scorm)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[Course Element "Test" >](Course_Element_Test/index.md)<br>
[Assessment of course modules >](Assessment_of_course_modules.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Authoring - Create courses and learning resources >](../area_modules/authoring_new_course.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "Structure" >](Course_Element_Structure.md)<br>
[Course Settings - Tab Assessment >](Course_Settings_Assessment/index.md)<br>
[Content domain >](../basic_concepts/Content_Domain.md)<br>
[SCORM 1.2 >](SCORM_Administration.md)

**Further reading**<br>
[Course Reminders >](Course_Reminders.md)<br>
[Create and edit badges >](OpenBadges/Create_and_Edit_Badges.md)

[To the top of the page ^](#course_element_scorm)
