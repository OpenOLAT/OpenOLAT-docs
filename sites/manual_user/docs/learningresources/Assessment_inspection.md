# Assessment management: assessment inspection  {: #Assessment_inspection}

:octicons-tag-16:{ title="from Release 18.2" }

## What is an assessment inspection about?

Occasionally, exam participants not only want to know their exam results, but also to see the original exam again. It is a legitimate concern to be able to understand how the examination result (points/grades) came about.

However, this is contradicted by the fact that the participants should not be given the exam and should not receive a copy of it or create one themselves (screenshots).

That's why OpenOlat has a special tool for assessment. You define

* a specific time window,
* if the assessment mode is active during this time window.

## Configuration of a flowchart for an inspection [:octicons-tag-16:{ title="from Release 18.2 (OO-7425)" }](https://track.frentix.com/issue/OO-7425){:target="_blank"}

As **Course owner** you create a flowchart in which you define how exam inspections work. <br>
The **coaches** then schedule the inspections for the exam participants and select one of the predefined flowcharts (configurations).

As the course owner, you define an assessment (flowchart) under <br>
`Course administration > Assessment management > Tab "Configuration assessment inspection"`<br>
There you can click on the **button "Add assessment inspection"** to add a new configuration (flowchart) to the assessment management. Already defined flowcharts will be listed.

![Button "Add assessment inspection" marked](assets/assessment_management_tab_inspection_v1_en.png){ class="shadow lightbox" title="Tab Configuration assessment inspection in the assessment management" }

### Tab "General"

First, you define how long the assessment may last and what should be shown during the assessment: test summary, section summary, question summary, the answer submitted by the participants, and the solution. (Date and time will be determined by the coach if he/she organizes an inspection with exam participants.)

![Fields Name, Maximum duration of inspection and the five checkboxes of Overview results](assets/assessment_management_inspection_general2_v1_en.png){ class="shadow lightbox" title="Tab General of an assessment inspection" }

### Tab "Access"

In the "Access" tab, access can be restricted to very specific devices by specifying one or more IP addresses. (E.g. only one specific computer in one specific room).

![Toggle "Limit to IP address" switched on with the field "Admissible IP addresses"](assets/assessment_management_inspection_access_v1_en.png){ class="shadow lightbox" title="Tab Access of an assessment inspection" }

### Tab "Safe Exam Browser (SEB)" {: #seb_tab}

By using the SEB, all other activities on the computer can be blocked during viewing.

![Tab "Safe Exam Browser" marked with the switched-off toggle "Use Safe Exam Browser"](assets/assessment_management_create_exam_setting_tab_seb_v1_en.png){ class="shadow lightbox" title="Tab Safe Exam Browser of an assessment inspection" }

![Marked choice SEB configuration with From template (recommended), Customised and With manual keys, below it Template, Template type and assessment mode-specific configuration](assets/assessment_management_create_exam_setting_tab_seb_fields_v2_en.png){ class="shadow lightbox" title="Tab Safe Exam Browser in the exam dialog · 2026.10.02" }

#### SEB configuration [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9660)" }](https://track.frentix.com/issue/OO-9660){:target="_blank"} {: #seb_type_of_use}

As in the assessment mode, you choose between "From template (recommended)", "Customised" and "With manual keys". The page on the assessment mode describes the three types: [Tab "Safe Exam Browser"](../learningresources/Assessment_mode.md#tab-safe-exam-browser)

#### Template [:octicons-tag-16:{ title="from Release 20.3 (OO-9159)" }](https://track.frentix.com/issue/OO-9159){:target="_blank"} {: #seb_template}

With "From template (recommended)", you select with "System" one of the active SEB configuration templates provided by the administration from the dropdown, or upload your own SEB-File with "Custom". The template marked as default is preselected. If a saved template is subsequently deactivated, it remains as the selected item in the list until another template is chosen.

#### Template type {: #seb_configuration}

Shows whether the template is a "Form" or a "SEB-File". For a form, the button "Create a copy and customise it" takes the values of the template into a "Customised" configuration that you can change for this inspection.

#### Assessment mode-specific configuration {: #seb_assessment_mode_configuration}

Under this legend you find the "Downloadable configuration file", the "Information for participants", "Allow the exit of SEB" and the "Password for quitting" for this inspection.<br>
If "Downloadable configuration file" is set to "Yes", the participants download the configuration file themselves with a button in the [messages about the Safe Exam Browser](Assessment_mode.md#seb_dialogs). With "No", they receive the file from you or from the supervision.<br>
With a form from the system, the information, the exit and the password come from the template. With a SEB-File, the password overwrites the one of the file, and the config key is automatically recalculated.

#### Configuration from the template {: #seb_template_configuration}

Under this legend, the detailed settings taken from the selected template are displayed.<br>
![Detailed SEB settings taken from the template, such as browser view mode, task bar and config key, read-only](assets/assessment_management_create_exam_setting_tab_seb_config_v1_en.png){ class="shadow lightbox" title="Legend Configuration from the template" }

!!! tip "Prerequisite"
    The template selection is only available if at least one active template has been created in the System Administration under `Administration > e-Assessment > Assessment management > Tab "Safe Exam Browser Configuration"`.


## Planning of inspections by coaches

As a coach, you use the assessment tool under "Assessment inspection" to organize the inspections for individual or multiple exam participants, for example only for those who expressly wish to inspect the documents.

![In the assessment tool, the menu entry Assessment inspection opens the list of inspections, and the button Add members starts the planning](assets/assessment_management_inspection_new_v2_en.png){ class="shadow lightbox" title="Assessment inspection in the assessment tool · 2026.12.18" }

The button "Add members" opens the wizard "Grant assessment inspection", which guides you through the steps. For example, you determine the date and select one of the flowcharts (configuration) that course owners have prepared, as described in the section «Configuration of a flowchart for an inspection» above. This way, the same conditions apply to everyone who inspects.

![In the step Assessment inspection you select the configuration and the inspection period, below it a box summarises the conditions of the selected configuration](assets/assessment_management_inspection_select_config_v2_en.png){ class="shadow lightbox" title="Grant assessment inspection wizard, Assessment inspection step · 2026.12.18" }

The inspection dates can be scheduled before the audit is carried out.

## Carrying out inspections as coach

It is advisable to accompany the inspection as a coach on the scheduled dates.

The maximum viewing time specified in the configuration (by the course owner) does not necessarily have to be used until the end. As a coach, you can terminate the inspection prematurely if you notice unauthorized behavior, for example. (For example, if someone takes unauthorized photos with the mobile). You can also increase the inspection duration afterwards or withdraw an inspection that has not yet started.

![Buttons "Cancel inspection", "Extend duration of inspection" and "Withdraw" marked](assets/assessment_management_inspection_coach1_v1_en.png){ class="shadow lightbox" title="Assessment inspection list in the assessment tool" }

## Inspection from the perspective of the exam participants

As an exam participant, you will receive a notification with the date and time for viewing your exam and, if applicable, an access code.

Once the time slot for inspection has elapsed, the inspection is terminated. Anyone who does not start viewing their examination on time will lose time accordingly.

![Dialog "Assessment inspection" with test, course, inspection period and duration, and button "Start inspection"](assets/assessment_management_inspection_participant1_v1_en.png){ class="shadow lightbox" title="Exam participants' view" }

If the inspection requires the Safe Exam Browser (SEB), OpenOlat first checks whether you use it in the right version and with the configuration of this inspection. If everything is right, the button "Start inspection" appears. Otherwise, a message tells you what to do, for example "This assessment inspection requires the Safe Exam Browser". The messages are the same as for an exam: [Messages about the Safe Exam Browser](Assessment_mode.md#seb_dialogs)

## Documentation of the inspections

All inspection appointments scheduled by coaches are recorded in OpenOlat.
It can therefore be proven that examination candidates who had an appointment for inspection did not attend this appointment. The start, duration and end of the inspections are also recorded.

You can use the **tabs above the table** for several people.
You can find everything per person in the **activity log** under the 3 points at the end of a line.

![Status tabs above the table and menu item "Show activity log" in the row menu marked](assets/assessment_management_inspection_log_v1_en.png){ class="shadow lightbox" title="Assessment inspection list in the assessment tool" }

## Difference: Report - Assessment

| Report                                    | Assessment view                          |
| :----------------------------------------- | :----------------------------------------- |
| **Overview** of the participants' results | **Detailed view** of the examination of certain participants |
| Defined **results view for all** course participants | The assessment is particularly suitable for **inspection by individuals** (e.g. if there are doubts in individual cases). |
| repeatable               | one-time                    |
| at any time, as long as the course is accessible       | only on fixed dates         |
| Access for owners:<br>`Course administration > Course editor > Select course element "Test" > Tab "Test configuration" > Section "Report"`| Access for owners:<br>`Course administration > Assessment management > Tab "Configuration assessment inspection"` |
| Access for coaches:<br> `Assessment tool`  | Access for coaches:<br> `Assessment tool > Assessment inspections` |

## Further information {: #further_information}

**Further information**<br>
[Assessment management: Assessment mode >](Assessment_mode.md)<br>
[Test: Settings >](Test_settings.md)<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)<br>
[How do I prepare an exam with the Safe Exam Browser (SEB)? >](../../manual_how-to/SEB/SEB.md)

[To the top of the page ^](#Assessment_inspection)


