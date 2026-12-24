# Assessment management: Assessment mode {: #Assessment_mode}

!!! note "Note"

    You find the configuration of the assessment mode in the assessment management of the course: `Course > Administration > Assessment management > Segment "Configuration assessment mode"`.

## What is meant by "Assessment mode"? [:octicons-tag-16:{ title="from Release 10.2 (OO-1349)" }](https://track.frentix.com/issue/OO-1349)

An assessment mode is an assessment configuration with which participants take tests and exams during a specified time in a protected mode.

During this time, participants can only reach the course of the exam in OpenOlat. If the toggle "Restrict access to single course elements" is switched on in the tab "Element restriction", they only see the course elements selected there. If it is switched off, they see the whole course. OpenOlat hides all other functions in OpenOlat, such as other courses, groups, notes, etc., during the duration of the assessment mode. Only a logout is possible during the test.

The assessment mode only acts within OpenOlat. The computer itself is locked by the Safe Exam Browser: it puts the computer into the so-called kiosk mode, in which participants cannot use unauthorized sources. Whether an exam requires the Safe Exam Browser, you define in the [tab "Safe Exam Browser"](#tab-safe-exam-browser).

---


## Add assessment mode {: #add_assessment_mode}

You create and configure an assessment mode in the assessment management of the course:

1. Open the course in which the exam takes place.
2. Select `Course > Administration > Assessment management > Segment "Configuration assessment mode"`.
3. Click on "Add assessment mode".
4. In the dialog "Create assessment mode", fill in title, start, end, prep time, follow-up and start / end mode, and click on "Create". What the fields mean is described in the section [Tab "General"](#tab_general). OpenOlat then opens the settings of the exam in tabs that the following sections describe.

If the course runs events, you can also turn an event directly into an exam: [Assessment mode from an event](#exam_from_event)

![Segment "Configuration assessment mode" and button "Add assessment mode" marked](assets/assessment_management_create_exam_setting_v3_en.png){ class="shadow lightbox" title="Assessment management page of a course · 2026.10.22" }

In the segment "Configuration assessment mode", you can see all exams that have already been held, are in progress or are planned for a course. For each exam, the list shows title, start, end, status, "Start / End mode", prep time and follow-up, and in the column "For" the participants. At first, the filter "Relevant" is active, which hides ended exams. You find these with the filters "End" or "All".

You change the settings of an exam until the exam has ended. OpenOlat locks some fields in the tab "General" earlier: "Start" and "Prep time" as soon as the exam is running, "Title" and "Description" from the follow-up on. Whether and with which configuration the exam requires the Safe Exam Browser, you define in the [tab "Safe Exam Browser"](#tab-safe-exam-browser) as long as the exam has the status "Scheduled".

![List of the assessment modes with filters by status, showing a scheduled exam with the button "Start" and an exam in the follow-up, each with prep time, follow-up and target group](assets/assessment_management_exam_settings_overview_v2_en.png){ class="shadow lightbox" title="Segment Configuration assessment mode · 2026.10.22" }

You create an assessment mode before the exam. It contains

* a start and end time,
* prep and follow-up times if desired,
* the participants the exam applies to.

One assessment mode may apply

* only for the participants of the course,
* only for the participants of selected groups,
* only for the participants of selected products of the [Course Planner](../area_modules/Course_Planner/index.md), if the Course Planner module is enabled; in the Course Planner, your organisation plans its educational offering as products with implementations,
* or for the participants of the course and of the selected groups or products.

This makes it possible to hold differently configured exams for different groups of the same course at the same time.

In addition to the participants, you define in the tab "Element restriction" whether the participants only see selected course elements during the exam and which course element they see first at the start ("First element shown").<br>
Furthermore, access to the exam can be restricted to specific IP addresses or the use of the [Safe Exam Browser](http://www.safeexambrowser.org) can be required.

!!! tip "Tip"

    A conventional course is preferably recommended for the assessment mode. You recognise a learning path course in the course editor by the fact that a course element shows the tab "Learning path" instead of the tabs "Visibility" and "Access". If you use a learning path course, check in the tab "Learning path" of the course elements of the exam that they are open at the time of the exam: the "Release date" is before the exam, the "Due date" after it, and with a sequential order of the learning steps the mandatory course elements before them are completed. More on this under [Learning path course - Course editor](Learning_path_course_Course_editor.md#tab_learning_path).

    In conventional courses, you also have the option of selecting the option "Only in assessment mode" for a course element in the course editor, in the tabs "Visibility" and "Access": `Course > Administration > Course editor`. The course element is then only visible or accessible while an exam is running for the person. This option is not available in learning path courses.

!!! info "Set prep time and follow-up to 0"

    When creating a new assessment mode, prep time and follow-up are preset to 10 minutes each. Both fields are mandatory. You can freely override this default value for each assessment mode: also with 0, if OpenOlat is not to be locked before or after the exam. The 10 minutes are fixed; therefore, enter the 0 individually in each assessment mode. Only an assessment mode from an event takes a different default value: it gets prep time and follow-up from the default values of the course or the system administration, see [Assessment mode from an event](#exam_from_event).

---


## Tab "General" {: #tab_general}

![Tab "General" with the framed fields Title, Description, Start, Prep time, End, Follow-up and Start / End mode, where you set the time frame and procedure of the exam](assets/assessment_management_create_exam_setting_tab_general_v2_en.png){ class="shadow lightbox" title="Tab General of an exam setting · 2026.12.02" }

Participants see the title and description in the window "Current exam", which informs them about the exam. In addition, you define in this tab:

**Start**: Specify the date and time for the start of the exam here.

**Prep time**: The prep time in minutes locks OpenOlat for the specified duration before the exam starts for the persons the exam applies to. They then only see the window "Current exam"; they can click the button "Go to exam" in it only from the start.

**End**: Specify the date and time for the end of the exam here.

**Follow-up**: If you specify a follow-up time in minutes, OpenOlat remains locked for this duration after the exam.

Prep time and follow-up time control how long OpenOlat is locked, not how long the test lasts. How assessment mode, test period, time limit and extension work together is shown in [How do the times of an exam fit together?](../../manual_how-to/exam_preparation/exam_preparation.md#exam_times)

**Start / End mode**: Choose whether the exam starts and ends "Automatic" at the configured time or "Manual". With "Manual", a person starts and ends the exam on the day of the exam themselves. Who may do this is described in the section [Who can start and finish an exam manually](#start_stop_rights).

---


## Tab "Element restriction"

![Switched-on toggle "Restrict access to single course elements" with the selected course element and the first element shown](assets/assessment_management_create_exam_setting_tab_element_restriction_v2_en.png){ class="shadow lightbox" title="Tab Element restriction of an exam setting · 2026.10.22" }

**Restrict access to single course elements**: To restrict the exam to selected course elements of the relevant course, switch on the toggle here and then click on the "Select course element" button. A list of all course elements of the course opens. Select the course elements that you want to be displayed to the participants during the exam. OpenOlat hides all other course elements for the duration of the exam. If the toggle is switched on, select at least one course element; otherwise OpenOlat reports on saving "Please select the relevant course elements."

Whether you restrict access, you decide per exam. If the toggle is switched off, participants reach the whole course during the exam as usual: all course elements that are also open to them outside the exam. Outside the course, OpenOlat remains locked in both cases, and during the prep time and follow-up participants only see the window "Current exam". To show individual course elements only during the exam without hiding the others, you can also use the option "Only in assessment mode" in a conventional course, see the tip in the section [Add assessment mode](#add_assessment_mode).

**First element shown**: If you want a specific course element to be displayed to the participants directly at the start, click on "Select course element" and select a course element. If "Restrict access to single course elements" is switched on, only the course elements you selected there are available, because the others are hidden during the exam. If the toggle is switched off, you can choose any course element of the course. If the toggle is switched on and you then select other course elements so that the first element shown is no longer among them, OpenOlat reports on saving below the first element shown: The first element shown must be selected under "Restrict access to single course elements". [:octicons-tag-16:{ title="from Release 20.2.1 (OO-9147)" }](https://track.frentix.com/issue/OO-9147)

Without a first element shown, the button "Go to exam" in the window "Current exam" opens the course without heading for a specific course element. Participants then choose the course element themselves in the course.

---


## Tab "Access"

![Checkbox "Limit to IP address", the four options under "Participants" and the checkbox "Apply exam setting for coach"](assets/assessment_management_create_exam_setting_tab_access_v2_en.png){ class="shadow lightbox" title="Tab Access of an exam setting · 2026.10.22" }

**Limit to IP address**: To only allow the exam to be taken on certain computers or locations, select the checkbox here and then enter one entry per line in the field "Admissible IP addresses": a single address such as 192.168.1.20, a range such as 192.168.1.1-192.168.1.50 or a network such as 192.168.1.0/24. You should be able to obtain the addresses from your IT department. For example, you can use it to prevent participants from taking an exam from home.

**Participants**: Here you define for which participants the exam is valid. Select from the following options:

* "Course participants only": the participants of the course, also if they are enrolled via the Course Planner. Members of groups of the course only belong to it if they are also participants of the course.
* "Group participants only"
* "CPL participants only", if the Course Planner module is enabled. CPL stands for Course Planner.
* "Participants of courses and selected groups", with the Course Planner enabled "Participants from course and selected groups or products"

If an option with groups is selected, select the relevant groups with the buttons "Select groups" or "Select learning areas". A learning area groups several groups of the course; if you select it, the exam applies to all groups in it. If the exam applies to participants of the Course Planner, select the products with the "Select product" button. With "Group participants only", at least one group or learning area is mandatory, with "CPL participants only" at least one product, and with the option for course and groups at least one group, learning area or product.

**Apply exam setting for coach**: If this option is selected, the assessment mode also applies to the coaches of the selected participants: to the coaches of the course, of the selected groups or of the selected products, depending on the option under "Participants". Like the participants, they only reach the exam in OpenOlat during the exam. If a coach is to start the exam manually as supervisor, leave the option switched off: [Who can start and finish an exam manually](#start_stop_rights)

!!! note "Note"

    The assessment mode does not apply to course owners. They continue to work normally in OpenOlat during the exam, also in their course.

---


## Tab "Safe Exam Browser" [:octicons-tag-16:{ title="from Release 20.3 (OO-9159)" }](https://track.frentix.com/issue/OO-9159) {: #tab-safe-exam-browser}

![Tab "Safe Exam Browser" with the framed, switched-off toggle "Use Safe Exam Browser"; further fields only appear after switching it on](assets/assessment_management_create_exam_setting_tab_seb_v2_en.png){ class="shadow lightbox" title="Tab Safe Exam Browser of an exam setting · 2026.12.02" }

**Use Safe Exam Browser**: The assessment mode alone restricts what participants can reach in OpenOlat. The [Safe Exam Browser](http://www.safeexambrowser.org) (SEB) additionally secures the computer by putting it into the so-called kiosk mode. This way, participants cannot use unauthorized sources during the exam. If participants open the exam without the SEB, OpenOlat tells them that the exam requires the SEB and what to do next: [Messages about the Safe Exam Browser](#seb_dialogs). Only once OpenOlat is open in the Safe Exam Browser can they take the exam. If you set up an exam with the SEB for the first time, the guide to [preparing an exam with the Safe Exam Browser](../../manual_how-to/SEB/SEB.md) takes you through the whole procedure, from installing the SEB on the participants' computers to ending the exam.

![Marked choice SEB configuration with From template (recommended), Customised and With manual keys, below it Template, Template type and assessment mode-specific configuration](assets/assessment_management_create_exam_setting_tab_seb_fields_v2_en.png){ class="shadow lightbox" title="Tab Safe Exam Browser of an exam setting · 2026.10.02" }

**SEB configuration** [:octicons-tag-16:{ title="from Release 20.3.10 / 21.0.4 (OO-9730)" }](https://track.frentix.com/issue/OO-9730): Define where the Safe Exam Browser takes its settings for this exam from. Three types are available:

- **From template (recommended)**: The settings come from a template. Via the config key, an identifier calculated from the settings, OpenOlat checks whether the participants' Safe Exam Browser runs with exactly this configuration.
- **Customised**: You create your own configuration for this exam. If the template marked as default is a form (see "Template type" below), its values are prefilled, otherwise the default values of OpenOlat.
- **With manual keys**: You use your own SEB-File that is maintained outside of OpenOlat and enter its Safe Exam Browser Keys in the field "Safe Exam Browser Keys". The key of a file, the Browser Exam Key, is shown by the Safe Exam Browser in its settings in the pane "Exam": on Windows in the configuration tool of the SEB, on macOS in the settings of the SEB. The key changes with every setting of the file and with the version of the SEB. Separate several keys with a line break.

The choice only applies to this exam. The setting "Safe Exam Browser - Type of use" of the system administration does not affect it, but only exams created from an event: [Assessment mode from an event](#exam_from_event)

**Template**: Appears with "From template (recommended)". With the two buttons you choose the source of the template:

- **System**: Select one of the active configuration templates that system administrators provide in the system administration from the dropdown. The template they marked there with "Set as default" is preselected. If a saved template is subsequently deactivated, it remains selected until another template is chosen. The exam continues to run with the settings of this template; the template is only deactivated for the selection in further exams.
- **Custom**: Upload your own SEB-File with "Upload". You create a SEB-File with the Safe Exam Browser itself: on Windows with its configuration tool, on macOS in its settings. OpenOlat reads the settings from the file, calculates the config key and displays the settings read-only. The file must not be encrypted. If it is encrypted or password-protected, OpenOlat reports on upload: "The configuration file cannot be read. Please ensure that the file is not encrypted or password-protected."

!!! tip "Prerequisite"
    The template selection "System" is only available if at least one active template exists in the System Administration under `Administration > e-Assessment > Assessment management > Segment "Safe Exam Browser configuration"`.

**Template type**: Shows whether the template is a "Form" or a "SEB-File". System administrators fill in a form field by field in OpenOlat; a SEB-File they upload. For a form, the button "Create a copy and customise it" appears next to it: it takes the values of the template into a "Customised" configuration that you can change for this exam.

**Information for authors**: If system administrators have stored a note in the selected template for the persons who set up exams, it is displayed here.

Under the heading "Assessment mode-specific configuration" you find the settings that apply to this specific exam:

**Downloadable configuration file**: Defines whether participants can download the SEB configuration file for this exam themselves. If they open the file, the Safe Exam Browser starts directly with the exam. The field appears with "From template (recommended)" and "Customised".

- **"Yes"**: The window "Current exam", in which OpenOlat informs the participants about the exam, shows them the button "Download configuration file". It appears if they open OpenOlat without the Safe Exam Browser, and with the message "The Safe Exam Browser uses a different configuration".
- **"No"**: The participants receive the file from you or from the supervision. If their Safe Exam Browser runs with a different configuration, the message refers them to the exam supervision.

What the participants see in the window and what they do in each case is described in the section [Messages about the Safe Exam Browser](#seb_dialogs).

Persons with access to the assessment management download the configuration file of the exam in the list of exams in the column "SEB": `Course > Administration > Assessment management > Segment "Configuration assessment mode"`. You send the file to the participants, or the supervision uses it to start the Safe Exam Browser on the exam computers.

**Information for participants**: A text that the participants see in the window "Current exam", above the button "Go to exam" and below each of the [messages about the Safe Exam Browser](#seb_dialogs). Use it, for example, to tell the participants how to reach the supervision.

**Allow the exit of SEB**: Allows exam participants to quit the Safe Exam Browser after submitting the exam. If the option is switched off, they leave the Safe Exam Browser after the end of the exam with the button "Close SafeExamBrowser" in the window "Current exam". OpenOlat shows this button if "Link to quit SEB after exam" is switched on in the detailed settings of the configuration. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9740)" }](https://track.frentix.com/issue/OO-9740)

**Password for quitting**: Appears if "Allow the exit of SEB" is switched on. With this password, participants quit the Safe Exam Browser. You or the supervision tell them the password, for example when they leave the exam room. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9743)" }](https://track.frentix.com/issue/OO-9743)

- **With "Customised"**: The password belongs to the exam's own configuration.
- **For a SEB-File, from the system or uploaded**: The password overwrites the password of the file for this specific exam. The note "Overwrites the template's password. The config key is automatically recalculated." then appears below the field. The participants then need the configuration file with the new password. If their Safe Exam Browser still runs with the old file, OpenOlat reports ["The Safe Exam Browser uses a different configuration"](#seb_dialogs).
- **Look up the password during the exam**: For a SEB-File, the supervision sees the password in the assessment tool under `Course > Administration > Assessment tool`. The area "Assessment mode" shows "Exit password available" next to the exam, and the eye icon ("View password") reveals the password. For a form and with "Customised", give the supervision the password before the exam.

Which value applies depends on the template:

- **Form from the system**: The exam takes "Information for participants", "Allow the exit of SEB" and the password from the template. These fields cannot be changed. Per exam, you only set "Downloadable configuration file".
- **SEB-File and "Customised"**: The exam saves its own values. When you reopen the exam and after switching tabs, the fields show these saved values, not the values of the template.

If you select another template, its values replace the values in the fields. Save your entries before you switch tabs: when switching, OpenOlat reloads the tab, and unsaved entries are lost. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9741)" }](https://track.frentix.com/issue/OO-9741)

With "With manual keys", the part "Assessment mode-specific configuration" only shows "Information for participants". Below it, the mandatory field "Safe Exam Browser Keys" appears.

Under the heading "Configuration from the template", a form and "Customised" show the detailed settings of the Safe Exam Browser, below them the "Config-Key of the saved configuration". They can only be changed with "Customised". For a SEB-File, the section "Configuration from the SEB-File template" shows the settings of the file read-only instead.

![Detailed SEB settings taken from the template, such as browser view mode, task bar and config key, read-only](assets/assessment_management_create_exam_setting_tab_seb_config_v1_en.png){ class="shadow lightbox" title="Section Configuration from the template" }

---


## Assessment mode from an event [:octicons-tag-16:{ title="from Release 14.0 (OO-4045)" }](https://track.frentix.com/issue/OO-4045) {: #exam_from_event}

If an exam takes place at an event of the course, you turn the event directly into an exam, without creating an assessment mode from scratch. An event is a schedulable teaching unit with a date, a room and lecturers. A course runs events if the event & absence management is switched on there. Course owners do this in the course settings: [Configuration of Event & Absence management in course](Course_Settings_Execution.md#config_event_and_absence_management). Coaches find the events in the tool "Events" in the toolbar of the course.

If coaches or course owners choose "Mark as exam" in the 3-dot menu of an event, OpenOlat creates an assessment mode and opens the dialog "Exam setting". OpenOlat only shows the entry if the option "Event can be marked as an exam" is switched on: in the course settings or, if the course does not override the default configuration, in the system administration. The page on the toolbar describes who receives the entry and why it can be missing: [Mark an event as an exam](../learningresources/Toolbar_Events.md#mark_event_as_exam)

The dialog is shorter than that of a directly created assessment mode and has no tabs:

![Dialog with title, description, date and time including prep and follow-up time, participants, course elements and the toggle Use Safe Exam Browser](assets/assessment_mode_event_exam_dialog_v2_en.png){ class="shadow lightbox" title="Dialog Exam setting for an event · 2026.10.02" }

- **Title** and **Description**: The title is a mandatory field.
- **Date and time**: taken from the event. The prep time and follow-up in minutes are shown in brackets, for example "(-10/+10 Min.)". Where they come from is described below this list.
- **Participants**: taken from the event.
- **Select course element**: Mandatory field. With "Select course element" you define which course elements the participants access during the exam. Unlike a directly created assessment mode, the restriction to course elements is always switched on here.
- **Use Safe Exam Browser**: switches on the Safe Exam Browser for this exam.
- **Admissible IP addresses**: appears if the default values contain admissible IP addresses, and cannot be changed.

OpenOlat takes the prep time, the follow-up and the admissible IP addresses from the default values when the event is marked. Where these are located depends on the setting "Override default configuration". It is located in the course settings in the section "Configuration of Event & Absence management in course" under `Course > Administration > Settings > Tab "Execution"`:

- **"Yes"**: The fields "Prep time", "Follow-up" and "Admissible IP addresses" in the same section apply. More on this under [Event can be marked as an exam](Course_Settings_Execution.md#event_as_exam).
- **"No"**: The defaults of the system administration apply, under `Administration > Modules > Events and absences`, see [Module Events and absences](../../manual_admin/administration/Modules_Events_and_Absences.md#event_as_exam).

If you change the default values later, exams already created keep their values.

After switching on "Use Safe Exam Browser", the dialog shows no choice "SEB configuration". The system administration defines the type with the setting ["Safe Exam Browser - Type of use"](../../manual_admin/administration/Modules_Events_and_Absences.md#seb_type_of_use) for all exams from events:

- **From template (recommended)**: In the field "Configuration" you select one of the active templates, the one marked as default is preselected. "Show the provided configuration" shows the settings of the selected template. The system administration defines whether participants can download the configuration file.
- **With manual keys**: The field "Safe Exam Browser Keys" shows the keys from the default values: with "Override default configuration" set to "Yes" from the field "Safe Exam Browser Keys" of the course settings, otherwise from the default of the system administration. They cannot be changed in the dialog.

![Switched-on toggle Use Safe Exam Browser with the field Configuration and the link Show the provided configuration](assets/assessment_mode_event_exam_seb_template_v1_en.png){ class="shadow lightbox" title="Dialog Exam setting for an event · 2026.10.02" }

![Switched-on toggle Use Safe Exam Browser with the read-only field Safe Exam Browser Keys](assets/assessment_mode_event_exam_seb_keys_v1_en.png){ class="shadow lightbox" title="Dialog Exam setting for an event · 2026.10.02" }

An exam from an event also appears in the assessment management of the course and opens the same dialog there. Assessment modes created directly in the assessment management, in contrast, choose the type per exam in the field "SEB configuration", see [Tab "Safe Exam Browser"](#tab-safe-exam-browser).

---


## Perform exam

Participants who are assigned to an exam are informed about the start of the exam at the beginning of the exam or at the beginning of the prep time: OpenOlat shows them the window "Current exam". If the exam requires the Safe Exam Browser, OpenOlat checks it in this window, see [Messages about the Safe Exam Browser](#seb_dialogs). If OpenOlat is still blocked at the end of the exam due to a follow-up time, the participants are also informed of this.

![Window "Current exam" in the prep time: course, time period and lock notices, plus the countdown to the start of the exam and the not yet clickable button "Go to exam"](assets/assessment_management_exam_info1_v2_en.png){ class="shadow lightbox" title="Window Current exam for participants · 2026.12.07" }

If the option "Manual" is selected under "Start / End mode", a person starts the exam themselves, for example the supervisor in the exam room as soon as everyone is ready. For this, the overview of the [assessment tool](Assessment_tool_overview/index.md) shows the button "Start exam" next to the exam in the area "Assessment mode". You open the assessment tool under: `Course > Administration > Assessment tool`. The button appears from the day on which the exam begins, not only at the configured time. Who sees it is described in the section [Who can start and finish an exam manually](#start_stop_rights).

![Assessment tool and area Assessment mode in the prep time marked, in it the line "3 of at most 3 participants are waiting for assessment start." above the button "Start exam"](assets/assessment_management_exam_coach_v3_en.png){ class="shadow lightbox" title="Overview of the assessment tool · 2026.12.07" }

With manual start, the exam begins as soon as someone clicks "Start exam", also before or after the planned time. OpenOlat moves the end by the same time, so the configured exam duration remains the same. If nobody clicks earlier, the prep time begins at the planned time before the configured start and lasts until someone clicks "Start exam". Until then, the participants see the window "Current exam", and they cannot click the button "Go to exam" in it yet. Without prep time, OpenOlat remains open until someone clicks "Start exam": the exam keeps the status "Scheduled", and the participants continue to work normally, also after the planned time. An exam with manual end only ends when someone clicks "Finish exam".

During the exam, coaches follow the assessment mode in the overview of the assessment tool.

In the assessment tool, they also assess tasks and essay questions of tests directly and release the assessment for the participants. This allows the exam to be discussed right afterwards.


### Messages about the Safe Exam Browser [:octicons-tag-16:{ title="from Release 21.2 (OO-10023)" }](https://track.frentix.com/issue/OO-10023) {: #seb_dialogs}

If an exam requires the Safe Exam Browser (SEB), OpenOlat checks in the window "Current exam" whether the participants use the SEB in the right version and with the configuration of this exam. If everything is right, the button "Go to exam" appears. Otherwise, a message tells the participants exactly what to do. This way, they solve the problem themselves, and the supervision recognises the cause by the title of the message.

OpenOlat asks three questions in turn. The first No determines the message:

1. Is OpenOlat open in the SEB?
2. Does the SEB have the required minimum version? OpenOlat asks this question if system administrators [enforce a minimum version](../../manual_admin/administration/e-Assessment_AssessmentMgmt.md#enforce_min_seb_version) in the system administration.
3. Does the SEB run with the configuration of this exam?

![Safe Exam Browser, minimum version, configuration: three questions, one message per No, then "Go to exam"](assets/assessment_mode_seb_check_v1_en.svg){ class="shadow lightbox" title="Check of the Safe Exam Browser in the window Current exam · 2026.12.22" }

| Message | Meaning | Next step for participants |
| :--- | :--- | :--- |
| "Checking the exam environment." | OpenOlat is checking the browser. This takes five seconds at most. | Wait a moment until the button "Go to exam" or a message appears. |
| "This exam requires the Safe Exam Browser" | OpenOlat is open in another browser. The message also appears there if the SEB is installed on the computer. | **Install the SEB**: click "Download Safe Exam Browser" if it is still missing.<br>**Start the exam**: click "Download configuration file" and open the file. The SEB starts directly with the exam. If the button is missing, the supervision hands out the file. |
| "Please update the Safe Exam Browser" | The SEB is too old. The text names the minimum version for the operating system of the computer. | Update the SEB from the [manufacturer's website](http://www.safeexambrowser.org) and start the exam again with the configuration file. |
| "The Safe Exam Browser uses a different configuration" | The SEB is running, but with a different configuration file, for example that of an earlier exam. | Click "Download configuration file" and open the file. If the SEB rejects it, the paragraph below this table helps. If the button is missing, the supervision hands out the file. |

![Message "This exam requires the Safe Exam Browser" with the buttons "Download Safe Exam Browser" and "Download configuration file": how participants get into the exam](assets/assessment_mode_seb_required_v1_en.png){ class="shadow lightbox" title="Window Current exam without Safe Exam Browser · 2026.12.23" }

**Where the configuration file comes from**: OpenOlat shows the button "Download configuration file" if "Downloadable configuration file" is set to "Yes" in the [tab "Safe Exam Browser"](#tab-safe-exam-browser) of the exam. With "No", the participants receive the file from you or from the supervision. With "With manual keys", too, the start requires a file: the participants start the SEB with your own SEB-File, which you give them before the exam. The button never appears with this type.

**The running SEB rejects the new configuration file**: The participants quit the SEB, open OpenOlat in another browser and download the file there. When they open the file, the SEB starts with the right configuration. If the SEB asks for a password when quitting or the download button is missing, the supervision helps.

**Limit to IP address**: If the exam is limited to certain IP addresses, OpenOlat checks the network before the three questions. In the wrong network, the window shows "You are not in the right network.", a message about the SEB only follows in the right network.


### How many participants have already been in OpenOlat [:octicons-tag-16:{ title="from Release 15.2 (OO-4766)" }](https://track.frentix.com/issue/OO-4766) {: #participant_count}

Before and during an exam, you want to know whether all participants are there. For this, the area "Assessment mode" of the assessment tool shows a line such as "3 of at most 20 participants are waiting for assessment start." next to the exam. In the image of the assessment tool overview above, it is directly above the button "Start exam", there with "3 of at most 3": all three persons the exam applies to are counted. When the assessment tool shows the area "Assessment mode" at all is described on the page [Assessment tool - overview](Assessment_tool_overview/index.md).

* The second number, after "at most", counts all persons the exam applies to: the participants you defined in the tab "Access" under "Participants", and with the option "Apply exam setting for coach" switched on also their coaches. For an exam from an [event](#exam_from_event), these are the participants of the event.
* The first number counts how many of them have already been in OpenOlat. As long as the exam has the status "Scheduled", it counts each of these persons who is currently logged in to OpenOlat, also outside the course. The exam has the status "Scheduled" before the [prep time](#tab_general), without prep time until the start, and with manual start without prep time until someone clicks "Start exam". From the prep time on, it counts who waits for the start in the window "Current exam" or has already opened the exam with the button "Go to exam" in this window. If the exam requires the Safe Exam Browser, from the prep time on only those wait who have opened OpenOlat in the Safe Exam Browser with the configuration of the exam.
* The first number does not drop when a counted person logs out again: once counted, a person stays in the number. Whoever was logged in before the prep time therefore also counts from the prep time on, without waiting in the window "Current exam".

If both numbers match, all persons the exam applies to are counted. Before the prep time, this only means that all of them have logged in to OpenOlat once. If the second number is higher than the number of members of your group, the exam also applies to further participants of the course or of further groups, or the coaches are counted (next paragraph). Which reason applies is shown in the tab "Access" of the exam: the option under "Participants" and the option "Apply exam setting for coach". The line updates itself while the page is open.

If the option "Apply exam setting for coach" is switched on in the tab "Access", both numbers also count the coaches, although the line says "participants". Owners are not counted. The numbers are the same for everyone who sees the line: coaches who only see the participants of their groups in the assessment tool also see all persons the exam applies to in the line.

After the start, the line reads, for example, "18 of at most 20 participants are currently taking the exam." The first number still contains everyone counted so far: also those who have not yet opened the exam with "Go to exam", those who have already submitted it and those who have logged out again. So the line says who was there, not who is currently writing. How far the individual participants are with the test is shown by the assessment tool at the course element "Test" in the segment "Participants", in the column "Status", for example "Started": [View and assess tests](Course_Element_Test/Test_Results.md#assess)

When the line appears depends on whether you may start the exam ([Who can start and finish an exam manually](#start_stop_rights)):

* You may start an exam with manual start: the line appears from the day of the exam together with the button "Start exam", after the start together with "Finish exam".
* The exam starts automatically, or you do not have the right to start: the line appears from the prep time, without prep time from the start, and remains until the end of the follow-up time.

The same line is also shown in:

* the segment "Assessment mode" of the [course element "Test"](Course_Element_Test/Test_Results.md#assess), if you open the course element in the course itself, for owners and all coaches of the course
* the banner of the exam, if you click the info icon next to the title of the exam: a window opens with the time period, the prep time and follow-up, and the line.

The banner is at the top of the course while the exam is running or in the prep or follow-up time. Persons with access to the assessment tool see it, i.e. owners, coaches and members with the right "Assessment tool". If only one exam is active in the course, the banner also shows persons with the right to start the button "Start exam" and, after the start, "Finish exam".


### Who can start and finish an exam manually {: #start_stop_rights}

Coaches see an exam with manual start in the area "Assessment mode" of the assessment tool, but the button "Start exam" only with an additional right. Therefore, decide before the day of the exam who starts the exam, and give this person the appropriate right.

The buttons "Start exam" and then "Finish exam" in the assessment tool are shown to:

* persons with owner rights in the course, i.e. owners, learning resource managers and administrators, as well as principals, course planners and master coaches. What else these roles allow is described in [Roles and Rights: Which roles are available?](../basic_concepts/Roles/index.md)
* members with the right "Assessment tool"
* coaches who are selected under "Teacher" in the event of the exam (see [Assessment mode from an event](#exam_from_event))

Members with the right "Assessment tool" and teachers of the event also find the same button in the [course element "Test"](Course_Element_Test/Test_Results.md#assess) in the segment "Assessment mode".

In the assessment management, persons with owner rights and members with the right "Assessment mode" or "Course editor" start and finish the exam with the buttons "Start" and "Finish" in the list of exams:<br>
`Course > Administration > Assessment management > Segment "Configuration assessment mode"`

Owners assign the rights in the members management, for all course coaches or specifically for the coaches of a group, for example a group "Supervision":<br>
`Course > Administration > Members management > Rights`<br>
The three rights for starting the exam grant different amounts of access. What else each right allows is described in the members management under [Assignment of additional rights](Members_management.md#additional_rights).

* **Assessment tool**: The person starts and finishes the exam in the assessment tool and works there with all functions of the tool.
* **Assessment mode**: The person starts and finishes the exam in the assessment management. There, they also create, edit and delete assessment modes.
* **Course editor**: The person manages the exams in the assessment management as with the right "Assessment mode" and additionally edits the course in the course editor.

!!! info "Important"

    With the right "Assessment tool", a coach sees all participants of the course in the assessment tool, not only the participants of their group. They assess all of them and can reset assessment data. Therefore, consider whether the supervisor needs this access or whether the right "Assessment mode" is sufficient.

If a coach is to start the exam, leave the option "Apply exam setting for coach" switched off in the tab "Access". Otherwise, the assessment mode also applies to them, and they only reach the exam in OpenOlat.

---


## End exam {: #end_exam}

At the end of the exam, the answers of all participants should be secured, and those with extra time should be able to use it. How OpenOlat handles this depends on whether the assessment mode ends automatically or manually, depending on the setting under "Start / End mode" in the [tab "General"](#tab_general).

Two groups of persons have extra time: persons with a disadvantage compensation, i.e. additional time for a test to which they are entitled, for example because of an impairment ([Assessment of course modules](Assessment_of_course_modules.md)), and persons with an extension: coaches have extended their running test in the assessment tool by a number of minutes ([Assessing tests](Assessing_tests.md)).

If the exam ends automatically, OpenOlat does not close running tests. If someone has started a test and not submitted it, the person can continue it after the end in the course element with "Start test": it is the same attempt, the answers given are kept, and a time limit of the test keeps running. In the assessment tool, the detail view of the person lists the attempt under "Test runs" with the status "Ongoing" until the person submits it or you pull it: in the assessment tool of the course at the course element "Test" with "Pull tests". Persons with extra time remain in the exam beyond the end until their extra time has expired. OpenOlat does not pull their tests then either. [:octicons-tag-16:{ title="from Release 17.0 (OO-6259)" }](https://track.frentix.com/issue/OO-6259)

If the exam ends manually, the persons who may also start the exam end it ([Who can start and finish an exam manually](#start_stop_rights)). There are three buttons for this:

- **"Finish exam" in the assessment tool**: in the area "Assessment mode" of the overview, `Course > Administration > Assessment tool`
- **"Finish exam" in the banner**: in the banner of the running exam at the top of the course
- **"Finish" in the assessment management**: in the list of exams, `Course > Administration > Assessment management > Segment "Configuration assessment mode"`

All three open the same dialog "End the exam", described in the next section.

![Banner of the running exam with button "Finish exam" and area Assessment mode with status In progress, the line "3 of at most 3 participants are currently taking the exam." and the same button marked](assets/assessment_management_exam_stop_v2_en.png){ class="shadow lightbox" title="Overview of the assessment tool · 2026.12.07" }

If the exam has a follow-up, the follow-up starts with the click on "End" in the dialog when the exam is ended manually. OpenOlat sets the end of the exam to the time of the click. The overview of the assessment tool then shows the status "Follow-up" and "Ends at" with the end of the follow-up. In the window "Current exam", participants see the period of the exam up to the click and the note that they must wait until the follow-up has expired. Without a follow-up, OpenOlat does not change the scheduled end.

The assessment mode is also ended when the corresponding course is ended or deleted.


### Dialog "End the exam" {: #stop_dialog}

Before you click "End", the dialog shows for whom the exam ends and what happens to running tests.

![Dialog "End the exam" with the framed, unselected option for participants with disadvantage compensations and the preselected option "Pull tests": who continues with extra time](assets/assessment_mode_stop_dialog_v1_en.png){ class="shadow lightbox" title="Dialog End the exam · 2026.12.02" }

The text at the top of the dialog names the exam and a number, for example "2 participants are currently taking the exam." The number counts all persons the exam applies to, also those who are not currently logged in to OpenOlat. Under "Participants", the dialog lists the persons without extra time; for them, the exam ends with the click on "End".

The line "Pull tests" with the checkbox "Automatically pull tests for completed exams" appears if at least one person is still working on a test of the exam. The checkbox is preselected. If it remains selected, OpenOlat pulls the running tests of the persons whose exam ends about 30 seconds after the click on "End". The answers given up to then count as submitted. If you clear the checkbox, the tests remain open; they can be pulled later in the assessment tool at the course element "Test".

If persons have extra time, the dialog shows them in separate areas: "Participants with extension" and "Participants with disadvantage compensations". Each area carries an option such as "Also finish 1 exam" or "Also finish 3 exams", which is not preselected. The number names the persons in the area, their names are listed below. The text at the top of the dialog points out that the exam for persons with extra time only ends if explicitly selected. [:octicons-tag-16:{ title="from Release 19.1.23 / 20.1.8 (OO-7253)" }](https://track.frentix.com/issue/OO-7253)

If you leave the option empty, these persons continue writing while the exam ends for everyone else. OpenOlat does not end their exam by itself, not even after their extra time has expired. They remain in the window "Current exam" until you end their exam later with the same button that opened this dialog. The button remains visible as long as persons with extra time are still in the exam. The dialog then only shows the persons with extra time, and the number at the top only counts them.

If you select the option, the exam also ends for the persons in this area. If the checkbox at "Pull tests" is selected, OpenOlat also pulls their tests.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: Overview >](../area_modules/Course_Planner/index.md)<br>
[Safe Exam Browser >](http://www.safeexambrowser.org)<br>
[Learning path course - Course editor >](Learning_path_course_Course_editor.md)<br>
[How do I prepare an online exam? >](../../manual_how-to/exam_preparation/exam_preparation.md)<br>
[How do I prepare an exam with the Safe Exam Browser (SEB)? >](../../manual_how-to/SEB/SEB.md)<br>
[Toolbar: Events >](../learningresources/Toolbar_Events.md)<br>
[Course Settings - Tab Execution >](Course_Settings_Execution.md)<br>
[Module Events and absences >](../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)<br>
[e-Assessment Administration: Assessment management >](../../manual_admin/administration/e-Assessment_AssessmentMgmt.md)<br>
[Evaluate and manage tests >](Course_Element_Test/Test_Results.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)<br>
[Members management >](Members_management.md)<br>
[Assessment of course modules >](Assessment_of_course_modules.md)<br>
[Assessing tests >](Assessing_tests.md)

**Further reading**<br>
[Assessment management: assessment inspection >](Assessment_inspection.md)<br>
[Test: Settings >](Test_settings.md)<br>
[Course Element "Test" >](Course_Element_Test/index.md)

[To the top of the page ^](#Assessment_mode)


