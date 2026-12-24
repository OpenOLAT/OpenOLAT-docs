# e-Assessment Administration: Assessment management {: #assessment_mgmt}

Whoever looks after exams for the whole instance switches on assessment mode and assessment inspection here, keeps an eye on all assessment modes and provides the templates for the Safe Exam Browser. System administrators find the assessment management in the system administration under:<br>
`Administration > e-Assessment > Assessment management`

If assessment mode or assessment inspection is switched on, up to four buttons appear side by side above the view: the segments "Assessment management configuration", "Assessment modes", "Safe Exam Browser configuration" and "Safe Exam Browser versions". The active segment is highlighted, and a click on another one switches the view below.

## Assessment management configuration [:octicons-tag-16:{ title="from Release 18.2.2 (OO-7637)" }](https://track.frentix.com/issue/OO-7637)  {: #tab_config}

Assessment management includes configuring the **assessment mode** and setting up **assessment inspection**. Both can be enabled or disabled separately here.

The other segments depend on these two switches: The segment "Assessment modes" only appears when assessment mode is switched on. The segments "Safe Exam Browser configuration" and "Safe Exam Browser versions" appear as soon as assessment mode or assessment inspection is switched on. If both are switched off, the page shows the configuration directly.

![Switches Enable assessment mode and Enable assessment inspection, both switched on](assets/e-assessment_mgmt_tab_config_v2_en.png){ class="shadow lightbox" title="Segment Assessment management configuration in the system administration · 2026.12.24" }

[To the top of the page ^](#assessment_mgmt)

---

## Assessment modes  {: #tab_mode}

As a system administrator, you can view an overview of all assessment modes created in your OpenOlat instance.

The search filters by "ID", "Name", "Start date" and "End date". For each assessment mode, the table shows the columns "Status", "Course", "Title", "Start", "End", "Prep time", "Follow-up" and "For".

![Search fields ID, Name, Start date and End date, below them the table of all created assessment modes](assets/e-assessment_mgmt_tab_modes_v2_en.png){ class="shadow lightbox" title="Segment Assessment modes in the system administration · 2026.12.24" }

[To the top of the page ^](#assessment_mgmt)

---

## Safe Exam Browser configuration [:octicons-tag-16:{ title="from Release 20.3 (OO-9159)" }](https://track.frentix.com/issue/OO-9159) {: #tab_seb}

Manage Safe Exam Browser configuration templates that can be applied to assessment modes.

![Buttons Create template and Import SEB-File as well as the template list](assets/e-assessment_mgmt_tab_seb_v2_en.png){ class="shadow lightbox" title="Segment Safe Exam Browser configuration in the system administration · 2026.12.24" }

### Template list {: #template-list-in-the-safe-exam-browser-configuration-tab }

The template list shows all created SEB configuration templates. You select the columns you see via the gear icon.

The "Type" column shows whether a template is a "Form" (configured in OpenOlat) or an imported "SEB-File".

#### Adding / editing a template

Use the **"Create template"** button to create a new SEB configuration template. Open existing templates with **"Edit"** in the three-dot menu, the dialog is then titled "Edit template". The form contains the "Name" and "Status" of the template and the settings of the Safe Exam Browser, which the [Tab "Safe Exam Browser"](../../manual_user/learningresources/Assessment_mode.md#tab-safe-exam-browser) of the assessment mode explains.

#### Name {: #name }

Authors select the template in the assessment mode by this name.

#### Status {: #status }

Defines whether the template is selectable for authors: **Active** or **Inactive**.

### Import SEB-File [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9660)" }](https://track.frentix.com/issue/OO-9660)

We distinguish two types of templates:

- **Form**: The configuration is maintained via the individual fields of the form in OpenOlat (as described under **"Create template"**).
- **SEB-File**: A complete, unencrypted `.seb` configuration file is imported and covers the full range of Safe Exam Browser functionality.

For the import, use the **"Import SEB-File"** action. OpenOlat reads the configuration from the file, displays it read-only, and calculates the config key automatically. The file must not be encrypted or password-protected.

![Fields Name, Status, SEB source file and Information for authors, the SEB source file highlighted, below it the assessment mode-specific configuration](assets/e-assessment_mgmt_seb_import_v1_en.png){ class="shadow lightbox" title="Dialog Import SEB-File" }

For an SEB-File template, the following are additionally available:

#### SEB source file {: #seb_source_file }

The imported `.seb` file.

#### Information for authors {: #hint_for_authors }

An optional text shown to authors when using the template in the assessment mode.

#### Assessment mode-specific configuration {: #mode_specific_configuration }

The fields "Downloadable configuration file", "Information for participants", "Allow the exit of SEB" and "Password for quitting" act as default values. They can be overridden in each use of the template.

### Setting the default template

Exactly one template must be marked as the default. Use the **"Set as default"** action to define a different template as the default. The default template is automatically pre-selected as soon as the Safe Exam Browser is switched on in the assessment mode.

### Activating / deactivating templates

Deactivated templates are no longer available for selection when configuring an assessment mode.

!!! info "Deleting templates"
    A template can only be deleted if the column "#Uses" shows the value 0 and the template is not set as default. Instead, you can *deactivate* a template that is in use and is not the default.

[To the top of the page ^](#assessment_mgmt)

---


## Safe Exam Browser versions [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9660)" }](https://track.frentix.com/issue/OO-9660)  {: #tab_seb_versions}

In this segment, you can require a minimal version of the Safe Exam Browser instance-wide. This way, exams only run with SEB versions that you approve. To do this, switch on ["Enforce minimal SEB version"](#enforce_min_seb_version).

![Switch Enforce minimal SEB version switched off](assets/e-assessment_mgmt_tab_version_v2_en.png){ class="shadow lightbox" title="Segment Safe Exam Browser versions in the system administration · 2026.12.24" }

If participants open an exam or an assessment inspection with an older version, they see the message "Please update the Safe Exam Browser" instead of the start button.

### Enforce minimal SEB version {: #enforce_min_seb_version }

Activate **"Enforce minimal SEB version"**. Then set the required version separately per operating system, for example 3.10.1:

![Switch switched on, below it the fields Minimal version Windows, Mac and iOS, each with a version number](assets/e-assessment_mgmt_tab_version_on_v2_en.png){ class="shadow lightbox" title="Segment Safe Exam Browser versions, minimal version enforced · 2026.12.24" }

The message to the participants names the minimum version that you enter here for their operating system. If OpenOlat does not recognise the operating system, it names the highest of the three versions. What the participants then do is described under [Messages about the Safe Exam Browser](../../manual_user/learningresources/Assessment_mode.md#seb_dialogs).

#### Minimal version Windows {: #min_version_windows }

Required minimum version for participants who start the Safe Exam Browser on Windows.

#### Minimal version Mac {: #min_version_mac }

Required minimum version for participants who start the Safe Exam Browser on Mac.

#### Minimal version iOS {: #min_version_ios }

Required minimum version for participants who start the Safe Exam Browser on iOS.

[To the top of the page ^](#assessment_mgmt)

---

## Further information {: #further_information}

[Assessment management: Overview >](../../manual_user/learningresources/Assessment_Management/index.md)<br>
[Assessment management: Assessment mode >](../../manual_user/learningresources/Assessment_mode.md)<br>
[Assessment management: Assessment inspection >](../../manual_user/learningresources/Assessment_inspection.md)<br>
[As a system administrator, how do I set up the Safe Exam Browser (SEB) system-wide? >](../../manual_how-to/SEB_Admin/SEB_Admin.md)<br>
[Module Events and absences >](Modules_Events_and_Absences.md)


[To the top of the page ^](#assessment_mgmt)