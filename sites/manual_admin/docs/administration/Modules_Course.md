# Module Course {: #course}

## Profile

Name | Course
---------|----------
Available since | Release 11.4.2 (2017)
Controls | Course options and presets of new courses, for example the [tab "Terms of use"](../../manual_user/learningresources/Course_Settings_Disclaimer.md) in the course settings, as well as the [color categories](#color_categories) for courses and course elements

## What is the "Course" module for? {: #purpose}

In the Module Course, you as a system administrator define which course options are available system-wide and with which presets new courses start. You find it in the system administration under:<br>
`Administration > Modules > Course`

Above the view there are four buttons side by side, the segments "Settings", "Implementation formats", "Color categories" and "Style images". The active segment is highlighted, a click on another one switches the view below.

## Settings {: #settings}

You set the course options under "Module settings" and the presets for new courses under "Default settings". The third section, "Course related configuration", contains links to other menus.

### Module settings {: #module_settings}

#### Enable course option {: #enable_course_option}

The option "Course related terms of use and privacy policy" gives course owners the ["Terms of use" tab](../../manual_user/learningresources/Course_Settings_Disclaimer.md) in the course settings. There they define terms of use and a privacy policy that participants confirm before visiting the course.

#### Enable assessment option {: #enable_assessment_option}

The [assessable course elements](../../manual_user/learningresources/Assessment_of_course_modules.md) have two common properties that you set system-wide here:<br>
**Show info box on start (only for test):** The course element "Test" shows an info box before the start.<br>
**Show assessment change log to user:** Participants see the history of their assessment in assessable course elements.

### Default settings [:octicons-tag-16:{ title="from Release 21.1 (OO-9756)" }](https://track.frentix.com/issue/OO-9756){:target="_blank"} {: #default_settings}

Anyone who creates new courses starts with the values set here and does not have to adjust them in every course. The default settings apply to courses that are newly created after the change. Existing courses keep their settings, and a copy adopts the settings of the original.

![Options under Display on info page and the roles that new courses display as teachers](assets/modules_course_settings_v2_en.png){ class="shadow lightbox" title="Segment Settings in the Module Course · 2026.10.09" }

#### Execution period {: #execution_period}

Here you define which execution period is preselected when a new course is created: "Anytime", "Time period", "Begin and end date" or "One-day".

!!! tip "Tip"

    If "Time period" is selected, you determine in the system administration under `Administration > Modules > Time periods` with "Set as default for courses" which time period is preselected.

#### Default course design {: #default_course_design}

Here you define which course design is preselected when a new course is created: "With learning path", "With learning progress" or "Classic".

#### Show evidence of achievement to participants {: #efficiency_statement}

Here you define whether the evidence of achievement is switched on in new courses. Course owners change the setting for each course in the ["Assessment" tab](../../manual_user/learningresources/Course_Settings_Assessment/index.md#section_evidence_of_achievements) of the course settings.

#### Display on info page {: #default_display_on_info_page}

Here you define which sections the info page of a new course shows: "Events", "Meet your teachers" and "Certificate". By default, all three options are selected. There is no default value for "Credit points", the option is selected in each course individually.<br>
"Meet your teachers" counts as selected for new courses as long as at least one role is selected under "Members displayed as teacher". If new courses are to start without this section, select no role there.

#### Members displayed as teacher {: #default_taught_by}

Here you define which roles a new course shows in the "Meet your teachers" section: "Teachers in events", "Coaches" or "Course owners". The same roles are preselected when someone selects "Meet your teachers" again in an existing course. By default, "Teachers in events" and "Coaches" are selected.<br>
How course owners change the display settings of an individual course is described in [Course Settings - Tab Info](../../manual_user/learningresources/Course_Settings_Info.md#display_settings). Separate default values apply to implementations in the Course Planner, see [Module Course Planner](Modules_Course_Planner.md#default_settings).

### Course related configuration {: #course_related_configuration}

Two links lead to settings that concern courses but are located in other menus of the system administration:

- **Invitation external users**: The link "Login > Anonymous and external users" opens the settings for [Anonymous guests and external users](Guest_and_invitation.md#externals).
- **Usage for new courses**: The link "Modules > Course Planner" opens the [Usage for new courses](Modules_Course_Planner.md#default_purpose_new_courses) in the Module Course Planner.

[To the top of the page ^](#course)

---


## Implementation formats [:octicons-tag-16:{ title="from Release 15.4 (OO-5236)" }](https://track.frentix.com/issue/OO-5236){:target="_blank"} {: #implementation_formats}

With implementation formats, course owners classify their courses, for example as "Lecture", "Self-study" or "Blended-learning". The formats you create here are available for selection in every course under:<br>
`Course > Administration > Settings > Tab "Metadata"`

![List of implementation formats with identifier, translation, CSS class and number of courses](assets/modules_course_implementation_formats_v1_en.png){ class="shadow lightbox" title="Segment Implementation formats in the Module Course" }

[To the top of the page ^](#course)

---


## Color categories [:octicons-tag-16:{ title="from Release 16.0 (OO-5544)" }](https://track.frentix.com/issue/OO-5544){:target="_blank"} {: #color_categories}

With color categories, authors mark course elements in color, for example so that course elements that belong together are recognizable as a group. A color category is a color with a name that you define here. Authors select it in the course editor in the ["Layout" tab](../../manual_user/learningresources/General_Configuration_of_Course_Elements.md#layout) of a course element under "Color category", and as the default for the whole course in the "Layout" tab of the course settings. A course element remembers its category: if you change the color of a category here, all course elements with this category show the new color.

The list shows "Identifier", "Translation", "Status", "Color" and "CSS class" for each category. The CSS class is the technical name under which the theme displays the color; OpenOlat sets it to match the selected color. With the arrows under "Position" you change the order of the categories. With "Edit" you open a category. You remove categories that you created yourself with "Delete".

![The eight supplied color categories with a color dot in the color of their name, CSS class o_swatch_… and an empty Delete column](assets/modules_course_color_categories_v2_en.png){ class="shadow lightbox" title="Segment Color categories in the Module Course · 2026.12.18" }

You create a new category with "Add category". The mandatory fields are "Identifier" and "Color". OpenOlat saves the category under the identifier; you define it once when you create the category. Under "Status" you switch the category on or off with "Enabled" or "Disabled". A disabled category disappears from the selection of the authors, and course elements with this category appear without color. In the "Translation" fields you enter the name for each language, for example under "Translation German (de)". The "Color" field opens a grid with each of the 14 colors of the [color chooser](../../manual_user/basic_concepts/Accessibility_Colors.md#color_chooser) and each theme color in five levels, for blue for example "Blue very light", "Blue light", "Blue medium", "Blue" and "Blue dark". The colors of the grid belong to every [theme](Customizing_Layout.md); the selected color therefore applies immediately. With "Edit" you open the same dialog as "Edit category". [:octicons-tag-16:{ title="from Release 21.2 (OO-9993)" }](https://track.frentix.com/issue/OO-9993)

![Color grid of the Color field with five levels for each color, from very light to dark, on the right the four theme colors; Red is selected](assets/modules_course_color_categories_edit_v1_en.png){ class="shadow lightbox" title="Edit category dialog · 2026.12.17" }

The eight supplied categories carry a color of the grid that matches their name: "Dark blue" the level "Blue dark", "Light blue" the level "Blue medium", "Light green" the level "Green medium", "Dark green" the level "Green dark". "Purple", "Red", "Orange" and "Yellow" carry the base tone of their color.

A category created by hand in a release before 21.2 can carry its own CSS class that is defined in the theme of your instance. The dialog shows this class under "CSS class" with the note "The category keeps this CSS class until you select a color." The category then shows the color that the theme defines for this class, and the "Color" field is optional. If you select a color, it replaces the class.

[To the top of the page ^](#course)

---

## Style images {: #style_images}

Authors use the images listed here in the course editor in the "Layout" tab for the header of a course element. With a color category, they color the image differently.

![Library of style images for designing the course elements](assets/modules_course_style_images_v1_en.png){ class="shadow lightbox" title="Segment Style images in the Module Course" }

[To the top of the page ^](#course)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Settings - Tab Terms of use >](../../manual_user/learningresources/Course_Settings_Disclaimer.md)<br>
[Assessment of course modules >](../../manual_user/learningresources/Assessment_of_course_modules.md)<br>
[Course Settings - Tab Assessment >](../../manual_user/learningresources/Course_Settings_Assessment/index.md)<br>
[Course Settings - Tab Info >](../../manual_user/learningresources/Course_Settings_Info.md)<br>
[Module Course Planner >](Modules_Course_Planner.md)<br>
[Anonymous guests and external users >](Guest_and_invitation.md)<br>
[Course elements in the Course editor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.md)<br>
[Accessibility: Colors >](../../manual_user/basic_concepts/Accessibility_Colors.md)<br>
[Customizing: Layout >](Customizing_Layout.md)

**Further reading**<br>
[Module Time periods >](Modules_Time_Period.md)<br>
[General Functions: Info Page >](../../manual_user/learningresources/General_Functions_Infopage/index.md)<br>
[Design possibilities of courses and course elements >](../../manual_user/learningresources/Design_possibilities_of_courses_and_course_elements.md)

[To the top of the page ^](#course)
