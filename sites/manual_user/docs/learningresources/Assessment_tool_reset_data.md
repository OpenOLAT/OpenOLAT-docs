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

Course owners reset data in the assessment tool and in the learning path tool until the course is given the status "Finished".

If coaches are to reset data as well, a course owner grants them permission to do so, separately for each of the two tools.

**Permission for the assessment tool**

1. In the course, open the rights: `Course > Administration > Members management > Rights`.
2. Tick the right "Assessment tool" in the row of the course coaches or of the coaches of a group. It applies to all people in this role.
3. Click "Save".

With this right, the coaches see and assess all participants of the course and can also delete all data in tests. More about this: [Right "Assessment tool" >](Members_management.md#right_assessment_tool)

**Permission for the learning path tool**

In learning path courses, you also reset data via the "Learning path" entry in the toolbar, see [Reset in the Learning Path Tool](#members_learning_path). To give coaches this option:

1. In the course, open the assessment settings: `Course > Administration > Settings > Tab "Assessment"`.
2. In the [section "User rights"](Course_Settings_Assessment/index.md#section_assessment_rights), under "Coaches can", select the option "reset participant data".
3. Click "Save".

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

If specific people are to repeat a course element or the entire course, you reset the data of these people together in the assessment tool.

1. Open the assessment tool under `Course > Administration > Assessment tool` and select the course element on the left. To reset the data of the entire course, select the course title on the left.
2. Select the segment "Participants" at the top.
3. In the first column, tick the checkboxes of the participants whose data you want to reset.
4. Click "Reset data" above the table. The button appears as soon as you have selected at least one person.
5. In the dialog, tick the box to confirm that you understand the [consequences](#impact), and confirm with "Reset data".

![Course element in the assessment tool with the segment "Participants", two selected persons and the "Reset data" button above the table](assets/assessment_tool_reset_data_member1_v2_en.png){ class="shadow lightbox" title="Assessment tool > Course element > Participants · 2026.12.18" }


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

If a single course element is to start again for everyone, select it in the assessment tool and select all participants with the checkbox in the table header. The steps are the same as for the [reset in the assessment tool](#members_assessment_tool).

Depending on the course element, OpenOlat resets the following data:

* Progress
* Number of attempts
* Test runs (in the course element "Test", they are kept, marked as invalid)
* Points and success status
* Release of the assessment for the participants
* Information about sent reminders (when the entire course is reset)

Beforehand, OpenOlat creates an archive with the evidence of achievement and the exported data of the course elements, which your browser downloads as a ZIP file. If you reset the entire course, the archive is also available for download in the participants' evidence of achievement.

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

If you reset the entire course, OpenOlat keeps the previous evidence of achievement as a separate version. The participants still see it in their personal menu under [Evidence of achievement](../personal_menu/Evidence_of_Achievements.md). If you reset only individual course elements, the current evidence of achievement remains valid.

[To the top of the page  ^](#reset_data)

---


### Impact on certificates {: #impact_on_certificates}

If the entire course is reset, the certificate will be reissued after successful completion of the course. 

Once acquired, certificates are stored with the participant's data and can still be viewed in the personal menu, even if a certificate has expired or a course has been deleted entirely. 

[To the top of the page  ^](#reset_data)

---


### Impact on course elements {: #impact_on_course_elements}

What OpenOlat resets and what it exports to the archive beforehand depends on the course element.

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
Group task | When the entire group is reset: All workflow data (assignment, documents, deadline extensions) reset; Export of all documents for each participant to archive
LTI page | Assessment form reset
Podcast | Entries are preserved
Portfolio task | Link to portfolio task removed
SCORM 1.2 | Attempts reset; Export of trials (csv file) to archive
Self-test | Number of attempts reset; Test runs remain
Structure | Score reset (conventional course only)
Participant folder | Folder reset; Export of all submitted and returned files to archive
Practice | Practice data and runs are permanently deleted
Survey | Participation reset, the survey can be filled in again; Previous answers are retained
Task | All workflow data (assignment, documents, deadline extensions) reset; Export of all documents to archive
Test | All attempts reset; Test runs remain and are marked as invalid; Export of test results to archive
Topic assignment | Topic assignments are retained
Topic broker | Assignments and enrollments are retained
Video task | All attempts reset; Runs remain and are marked as invalid
Wiki | Entries remain

OpenOlat creates the export to the archive with every reset, even if it is empty.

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

If participants are to repeat a test, you reset the data. The previous test runs, that is the saved answers and results of each attempt, are kept for you, marked as invalid. With "Delete all data", you remove the test runs permanently, for example after a trial run.

You find both in the assessment tool for the course element "Test" in the segment "Participants":

* **"Reset data" at the top right:** opens the wizard.
* **"Reset data" above the table:** appears as soon as you have selected a person.
* **"Delete all data":** is in the three-dot menu in the button bar below the segments.

![Course element "Test" in the assessment tool with "Reset data" at the top right, "Reset data" above the table and "Delete all data" in the three-dot menu](assets/assessment_tool_reset_data_distinguish_v2_en.png){ class="shadow lightbox" title="Assessment tool > Course element Test · 2026.12.18" }

The table compares the three controls using the example of a test that allows a maximum of three attempts.

| Question | "Reset data"<br>at the top right | "Reset data"<br>above the table | "Delete all data"<br>in the three-dot menu |
| ----------------- | ----------------- | ----------------- | ----------------- |
| What do you do? | You select course elements and participants in the wizard. | You select the people in the table and click the button. | You select the entry in the menu and confirm that OpenOlat permanently deletes the data. |
| For whom and where does it apply? | Without further selection, for all participants and all course elements: "Entire course" and "All participants" are preselected. | Only for the selected people and only in this course element. | For all participants, only in this course element. |
| What does OpenOlat reset? | The number of attempts to 0, plus "Passed" and the other values from [this list](#course_elements). Everyone has three attempts again. | The number of attempts to 0, plus "Passed" and the other values from [this list](#course_elements). The selected people have three attempts again. | The score, "Passed" and the number of attempts. Everyone has three attempts again. |
| What happens to the previous test runs? | They remain visible in the assessment tool and are marked as invalid. | They remain visible in the assessment tool and are marked as invalid. | OpenOlat deletes them permanently. |
| Is there an archive? | Yes, your browser downloads it as a ZIP file. | Yes, your browser downloads it as a ZIP file. | Yes, your browser downloads it as a ZIP file. |


[To the top of the page ^](#reset_data)

---


## Further information {: #further_information}

[Members management >](Members_management.md)<br>
[Course Settings - Tab Assessment >](Course_Settings_Assessment/index.md)<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Personal achievements/successes: Evidence of Achievements >](../personal_menu/Evidence_of_Achievements.md)<br>
[Assessment tool: Participants >](Assessment_tool_tab_Users.md)<br>
[Delete course >](Course_Delete.md)<br>
[Delete user >](../../manual_admin/usermanagement/Delete_User.md)

[To the top of the page ^](#reset_data)



