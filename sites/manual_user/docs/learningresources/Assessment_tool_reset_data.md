# Assessment tool - reset data {: #reset_data}

If participants are to work through a course or individual course elements again from the start, you reset their data. A wizard guides you step by step: you reset the data for the entire course or only for selected course elements, for all or only for selected participants.

You can also reset the data of [specific participants](#members) or [course elements](#course_elements) without using the wizard.

Depending on the course element and the course configuration, OpenOlat resets, for example, the progress, the number of attempts, points, the success status, the release of the assessment and reminders.


## Back up your data before resetting {: #backup}

Before the data is permanently reset, the old results can be downloaded and saved. 

### Securing the entire course {: #backup_course}

Under `Course > Administration > Archiving & Reporting` you can generate reports of the course results. 

![Course archiving with the options "All archives", "Complete archives" and "Partial archives"](assets/assessment_tool_reset_data_backup_course_v1_de.png){ class="shadow lightbox" title="Archiving in the course administration" }

### Saving a course element "Test" {: #backup_test}

The data for a course element "Test" can be downloaded and saved as a zip file in the assessment tool.

![Button "Export results" in the toolbar above the list of participants](assets/assessment_tool_reset_data_backup_course_element_test1_v1_de.png){ class="shadow lightbox" title="Course element Test in the assessment tool" }

The generated zip files are then listed at the bottom of the screen and can be downloaded.

![Export options "Standard" and "Advanced - with PDF" plus a list of already generated export files for download](assets/assessment_tool_reset_data_backup_course_element_test2_v1_de.png){ class="shadow lightbox" title="Dialog Export results" }

[To the top of the page ^](#reset_data)

---

## Prerequisite/authorization for reset {: #authorization}

**Course owners** can always reset data.

**Coaches** can only reset data if they have been granted permission to do so. To do this, a course owner must:

1. Open course → Administration → Settings
2. Call up "Assessment" tab
3. Under "Administrators can," activate the "Reset data" option.
4. Save

[To the top of the page  ^](#reset_data)

---


## Reset data with Wizard {: #wizard}

With the wizard, you reset the data of several participants and course elements in one go. You start it in the assessment tool with the "Reset data" button at the top right: `Course > Administration > Assessment tool`. The button of the same name above the table of participants only appears once you have selected people, and resets without the wizard, see [below](#members).

![Assessment tool with the "Reset data" button at the top right, which starts the wizard](assets/assessment_tool_reset_data_wizard1_v2_en.png){ class="shadow lightbox" title="Assessment tool > Overview · 2026.12.18" }

![Step "General selection" with the preselected options "Entire course" and "All participants", which you can narrow down to selected course elements or participants](assets/assessment_tool_reset_data_wizard2_v2_en.png){ class="shadow lightbox" title="Reset data wizard, step General selection · 2026.12.18" }

In the first step "General selection", "Entire course" and "All participants" are preselected. If you select "Selected course elements" or "Selected participants", the wizard also guides you through the steps "Selection of course elements" or "Selection of participants". In the last step "Confirmation", you tick the box to confirm that you understand the consequences. Only then does OpenOlat reset the data.

![Step "Selection of course elements" with the list in which you tick the course elements whose data OpenOlat resets](assets/assessment_tool_reset_data_wizard3_v2_en.png){ class="shadow lightbox" title="Reset data wizard, step Selection of course elements · 2026.12.18" }

[To the top of the page  ^](#reset_data)

---


## Reset data for specific participants without using the wizard {: #members}

### Reset in the assessment tool {: #members_assessment_tool}

![Course element in the assessment tool with the "Participants" tab, two selected persons and the "Reset data" button above the table](assets/assessment_tool_reset_data_member1_v2_en.png){ class="shadow lightbox" title="Assessment tool > Course element > Participants · 2026.12.18" }

1. Open the assessment tool under `Course > Administration > Assessment tool` and select the course element.<br>
If you select the root element of the course (top level), the following steps apply to all course elements.
2. Select tab participants
3. In the first column, tick the checkboxes of the participants whose data you want to reset.
4. As soon as at least one person is selected, additional buttons appear above the table.
After clicking on the "Reset data" button, the data of the selected persons will be reset after a security prompt.


### Reset in the Learning Path Tool {: #members_learning_path}

1. In the course, click "Learning path" in the toolbar. This entry only exists in [learning path courses](Learning_path_course/index.md).

![Toolbar of a learning path course with the "Learning path" entry, which opens the learning path tool](assets/assessment_tool_reset_data_member2_v2_en.png){ class="shadow lightbox" title="Course > Toolbar · 2026.12.18" }

2. A list of participants will open. Select a participant from the table.

![List of participants in the learning path tool with completion and passed status, from which you open a person](assets/assessment_tool_reset_data_member3_v2_en.png){ class="shadow lightbox" title="Course > Learning path · 2026.12.18" }

3. Click on the three-dot icon at the end of a line. There you will find the option "Reset data". You can reset this person's data for individual course elements or for the course as a whole by selecting the top icon for the entire course.

![Learning path of a person with the three-dot menu of a course element and the "Reset data" option](assets/assessment_tool_reset_data_member4_v2_en.png){ class="shadow lightbox" title="Course > Learning path > Person · 2026.12.18" }

[To the top of the page  ^](#reset_data)

---


## Reset data for specific course elements without using the wizard {: #course_elements}

Depending on the course element, the following data will be reset or canceled:

* Progress
* Number of tries
* Test runs
* Points and success status
* Share rating
* Reminders

When resetting, a corresponding archive file containing the relevant data is created and then downloaded. The archive is also available for download in the participants' performance records.

[To the top of the page  ^](#reset_data)

---


## Impact of resetting {: #impact}

### Impact in the assessment form {: #impact_on_assessment_form}

Attribute | Impact
---------|----------
Status | Set to "Not started"
Release assessment status | Set to "Not released"
Number of attempts | Reset to 0
Score | Reset
Success status | Set to "Undefined"
Comment for other coaches | Reset; Export "assessment_coach_comment.txt" to archive
Individual comment / comment for participant | Reset; Export "assessment_comment.txt" to archive
Individual assessment documents | Reset

[To the top of the page  ^](#reset_data)

---


### Impact on comments & ratings {: #impact_on_comments_ratings}

Comments and ratings on course elements and the course are retained.

[To the top of the page  ^](#reset_data)

---


### Impact on course reminders {: #impact_on_reminders}

The information about sent reminders will be deleted. (Applies only if the entire course is reset).

[To the top of the page  ^](#reset_data)

---


### Impact on evidence of achievement {: #impact_on_evidence_of_achievements}

The performance record is versioned at the time of the reset. It remains visible in the personal menu.

[To the top of the page  ^](#reset_data)

---


### Impact on certificates {: #impact_on_certificates}

If the entire course is reset, the certificate will be reissued after successful completion of the course. 

Once acquired, certificates are stored with the participant's data and can still be viewed in the personal menu, even if a certificate has expired or a course has been deleted entirely. 

[To the top of the page  ^](#reset_data)

---


### Impact on course elements {: #impact_on_course_elements}

Resetting the data has an individual effect on the course elements.

If the course element triggers an export to the archive, this will always be created even if no data is available.

Course element | Impact
---------|----------
Appointment scheduling | Registrations retained
Assessment | Form reset; Export of results to archive
Blog | Entries retained
Check list | All checkboxes reset; Export results to archive
Enrollment | Enrollments in groups are removed
File dialog | Files, topics and posts are preserved
Folder | Contents are preserved
Form | Form reset; Export results to archive
Forum | Topics and posts are preserved
Group task | When entire group is reset: All workflow data (assignment, documents, extensions) reset; Export of all documents for each participant to archive
LTI page | Assessment form reset
Podcast | Entries are preserved
Portfolio task | Link to portfolio task removed
SCORM 1.2 | Attempts reset; Export of trials (csv file) to archive
Self-test | All executions reset
Structure | Score reset (conventional course only)
Participant folder | Folder reset; Export of all submitted and returned files to archive
Practice | Exercise data and attempts reset; Test executions remain and are marked as invalid; Export of test results to archive
Survey | Reset for all participants: Reset and export to archive; Reset for individual participants: No reset and export, because surveys are anonymous
Task | All workflow data (assignment, documents, extensions) reset; Export of all documents to archive
Test | All attempts reset; Test executions remain and are marked as invalid; Export of test results to archive
Topic assignment | Topic assignments are removed
Topic broker | Assignments and enrollments are reset
Video task | All attempts reset; Executions remain and are marked as invalid; Export test results to archive
Wiki | Entries remain

[To the top of the page  ^](#reset_data)

---


## Data that will not be reset {: #no_reset}

The following items will not be deleted during the reset process:

* Membership data (exception: group membership from the course element "Enrollment")
* Logging data
* Notification subscriptions
* Chat logs
* Uploaded files in a public area (e.g., folder module)
* Forum posts and other comments
* Created blog or podcast entries by users
* Added wiki entries by users
* Added glossary entries by users

[To the top of the page  ^](#reset_data)

---


## Difference: "Reset data" - "Delete all data" {: #reset_vs_delete}


If you have selected a course element "Test" in the assessment tool, you have the option to either reset or delete the data. What are the differences?

![Course element "Test" in the assessment tool with "Reset data" at the top right, "Reset data" above the table and "Delete all data" in the three-dot menu](assets/assessment_tool_reset_data_distinguish_v2_en.png){ class="shadow lightbox" title="Assessment tool > Course element Test · 2026.12.18" }


| Reset data<br>with wizard<br>(top right) | Reset data of selected participants without wizard<br>(above the table) | Delete all data<br>(three-dot menu) |
| ----------------- | ----------------- | ----------------- |
| With this button you open the wizard.<br>According to the instructions provided there, the data will then be reset. | This button resets only the data for the selected participants.<br>&nbsp; | Clicking this button will completely delete all entries made so far in this course element by all participants. |
|<b>Example: |<b>Everyone has three chances to pass the test.| |
| In the wizard, "Entire course" and "All participants" are preselected. Without further selection, the number of attempts is reset to 0 for all participants in all course elements. "Passed" and the other values from [this list](#course_elements) are also reset. However, the data from previous attempts ("test runs") will be retained and will remain visible in the assessment tool. | You select one person in the list and click "Reset data". The number of attempts is reset to 0 only for this person and only in this course element. "Passed" and the other values from [this list](#course_elements) are also reset. The other participants and the other course elements keep their data. The test runs are retained here as well. | All data from previous attempts to solve the test ("test runs") will be deleted for all participants. OpenOlat resets the score, "Passed" and the number of attempts. Beforehand, OpenOlat creates an archive of the data, which your browser downloads as a ZIP file.<br>&nbsp;<br>&nbsp; |


[To the top of the page ^](#reset_data)

---


## Further information {: #further_information}

[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Assessment tool: Participants >](Assessment_tool_tab_Users.md)<br>
[Delete course >](Course_Delete.md)<br>
[Delete user >](../../manual_admin/usermanagement/Delete_User.md)

[To the top of the page ^](#reset_data)



