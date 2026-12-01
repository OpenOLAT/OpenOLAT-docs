# Quality Management: Overview {: #Quality_Management}

You obtain feedback on the quality of courses or teaching in OpenOlat with forms, either within a course or across courses.

You organise surveys (data collections) with these forms across several courses with the module "Quality management". There you determine in particular at which time or in which time window the survey runs.

In the same module, quality managers evaluate the completed forms. The module prepares the data in tables and diagrams.


## Profile

Name | Quality management
---------|----------
Available since | Release 13.0 (OO-3304)

## Case 1: Individual survey (several courses use the same form)

The "Quality management" module is not required for this simplest case.

A "Form" learning resource is integrated into a "Survey" course element in various courses. If the same form is used in the different courses, comparability of the survey results is guaranteed.

Course participants fill out the form once in each course.
Depending on the configuration, the results of the report may or may not be visible to the participants.

The report is part of the course element and therefore only summarizes the answers of the members of the respective course. The reports are therefore only available on a course-by-course basis.

![One form in two courses with the course element Survey, a separate report per course, survey period equals course duration](../assets/quality_management_case1_v1_de.png){ class="lightbox" title="Individual survey with one form in several courses" }

## Case 2: Ad hoc data collection (multiple surveys in several courses or course-independent)

The "Quality management" module is required for cross-course data collection and analysis.

With the "Quality management" module, form learning resources can also be used independently of courses for surveys (data collections). The benefit of the module is that the results can be compared in the case of multiple surveys using the same form.
The context of the survey is saved in each case.

A form learning resource is linked to a new data collection (= ad hoc survey).
The participants, survey topic and data collection period are then defined at the level of this data collection. The topic of the survey can vary between coach, course or curriculum/curriculum element, but also organization (or a unit thereof).

A cross-course report is then available in the "Quality management" module.

![A data collection in the Quality management module links one form to courses, coaches and curricula and delivers a report for the survey period](../assets/quality_management_case2_v1_de.png){ class="lightbox" title="Ad hoc data collection in the Quality management module" }

## Case 3: Automated data collection (in several courses/curricula or independent of courses)

In the Quality management module, data collections can also be created automatically according to specific rules.
These rules are described and set up in so-called **data collection generators**.

The cross-course report is then based on several data collections.

![A generator periodically creates data collections with one report each, the analysis combines all reports of one form](../assets/quality_management_case3_v1_de.png){ class="lightbox" title="Automated data collection with a generator" }

## The module "Quality management"

The **"Quality management"** module is used for ad hoc data collection (case 2) and regular data collection (case 3). It enables the results from various courses and surveys to be evaluated together. For this purpose it combines the answers to the forms from all courses involved.

The module can automatically send prompts with the link to a survey.

The results can be released for definable recipients, in the tab ["Report access"](../Quality_Management_Data_Collections.md#tab_permission_report) of a data collection.

Quality managers open the module via the entry "Quality management" in the main navigation. System administrators determine who sees this entry when [activating the site](../../../manual_admin/administration/Modules_Quality_Management.md#site_activation).

![Entry Quality management in the More menu of the main navigation highlighted, below it the start page of the quality management with its seven sections from My surveys to Analysis](../assets/quality_management_access_v1_de.png){ class="shadow lightbox" title="Start page of the quality management" }

## The role "Quality manager" {: #role_quality_manager}

The results concern several courses or a topic outside a course, for example an organisation. Course owners and coaches therefore do not evaluate them, because their rights only apply to their own course. The planning of the surveys and the cross-course evaluation is the task of a separate role, the quality manager. Quality managers create data collections and data collection generators, evaluate reports and analyses and create actions (to-dos). You find the role under this word in the user management as well, for example in the [account search](../../../manual_admin/usermanagement/Search_Users.md#organizational-roles). Administrators have the same rights in quality management.

The page [Roles and Rights](../../basic_concepts/Roles/index.md#org) describes which roles exist and how you limit a role to an organisation.

## Components of quality management

The "Quality management" module in OpenOlat is essentially based on six infrastructures:

1. Learning resources "Form"
2. Data collections
3. Data collection generator(s)
4. Analysis
5. Suggestions for improvement
6. To-dos (actions)

## Activation of the module

System administrators switch on the "Quality management" module in the system administration:<br>
`Administration > Modules > Quality management`

## Further information {: #further_information}

**Further reading**<br>
[Forms - Overview >](../../learningresources/Form/index.md)<br>
[Course Element "Survey" >](../../learningresources/Course_Element_Survey.md)

[To the top of the page ^](#Quality_Management)
