# Course Element "Video task" {: #video_task}


## Profile

Name | Video Task
---------|----------
Icon | ![Video Task Icon](assets/course_element_videotask_icon.png){ class=size24 }
Available since | Release 17.2
Functional group | [Assessment](Course_Elements/Assessment/index.md)
Purpose | Enables assessment tasks in a video
Assessable | yes
Specialty / Note | Additional quizzes included in the video are not assessable


With the course element "Video task" you use learning resources "Video" for interactive exercises (formative) or for tasks with assessment (summative). Participants identify relevant situations in the video and assign terms to them. You define the sections in the video (segments) and the terms in the video editor of the learning resource "Video". Two practices and one test are available. Only the test can be assessed.

Before the start, participants see the task, the terms used, the number of video segments and, depending on the mode, of answer attempts. With "Start video task" they open the video.

![Before the start, participants see the task, the terms used and the number of answer attempts; Start video task opens the video](assets/course_element_video_task_view_v1_en.png){ class="shadow lightbox" title="Course element Video task as seen by participants · 2026.12.24" }

[To the top of the page ^](#video_task)

---


## Tasks [:octicons-tag-16:{ title="from Release 17.2 (OO-6643)" }](https://track.frentix.com/issue/OO-6643) {: #task_modes}

### Practice: Assign terms

![Mode Practice: Assign terms selected, terms must be assigned to the video segments](assets/course_element_video_task_mode_practice_assign_terms_v1_en.png){ width="272" class="shadow lightbox" title="Mode Practice: Assign terms in the Configuration tab · 2026.11.02" }

In this mode, the segments (video sections) in the video are marked.

**Example:**

* The video shows the process of a medical care treatment.
* In the lower area of the video, steps of the treatment are shown.
* While the video is playing, participants click the appropriate name of the measure (term) during the recognised step.
* Participants receive the feedback directly after selecting a term.
* There is no manual assessment by coaches, so that participants practise without control.

---

### Practice: Identify situations

![Mode Practice: Identify situations selected, participants identify the video segments in which the matching term occurs](assets/course_element_video_task_mode_practice_identify_situations_v1_en.png){ width="272" class="shadow lightbox" title="Mode Practice: Identify situations in the Configuration tab · 2026.11.02" }

In this mode, the segments (video sections) in the video are not marked.

**Example:**

* The video shows a counselling session.
* No segments (video sections) are marked in the lower area of the video.
* While the video is playing, the student has to identify which phase of the conversation it is.
* Participants receive the feedback directly after selecting a term.
* There is no manual assessment by coaches, so that participants practise without control.

---

### Test: Identify situations [:octicons-tag-16:{ title="from Release 17.2 (OO-6686)" }](https://track.frentix.com/issue/OO-6686)

![Mode Test: Identify situations selected, as in the practice but assessable](assets/course_element_video_task_mode_test_identify_situations_v1_en.png){ width="272" class="shadow lightbox" title="Mode Test: Identify situations in the Configuration tab · 2026.11.02" }

In this mode, the segments (video sections) in the video are not marked. Unlike the exercise, the test is assessable.

**Example:**

* The video shows a counselling session.
* No segments (video sections) are marked in the lower part of the video.
* While the video is playing, the learner has to identify which phase of the conversation it is.
* During a test, the participants do not receive any feedback.
* At the end, the performance summary shows the status "Assessed" and, depending on the settings in the "Assessment" tab, also the score and the success status. Only owners and coaches see the detailed evaluation result.


!!! info "Important"

    In the two practices, the video can also show quiz questions at different times. The evaluation does not take them into account.

[To the top of the page ^](#video_task)

---

## Practice mode - Test mode

When practicing, the results should remain anonymous. Coaches therefore only see anonymously presented results. In the test, owners and coaches see the results of each person.

With "Limit the number of attempts" you limit the number of attempts to 1 to 9999.

In the practice "Assign terms" you can additionally limit the "Number of answer attempts per segment" to 1 to 5.

---

## Required Learning Resource

Each course element "Video task" needs a learning resource "Video".

This is an MP4 file that you upload in the authoring area or directly in the course element, or a link to a video on the internet, for example on YouTube.

In OpenOlat you add the elements in the table to the video. The video together with these elements forms the learning resource "Video", which is listed in the authoring area.

In order to assign segments (video sections), the video task needs a learning resource "Video" in which segments have been created.

| Elements of the Learning resource:                  |                                    |
| ----------------- | ---------------------------------- |
| Chapter           | optional                           |
| Annotations | optional                           |
| Segments          | Required for a video task |
| Comments        | optional                           |
| Quiz              | optional (not assessed)       | 


!!! tip "Tip"

    If the learning resource "Video" refers to a link, for example on YouTube, the video task becomes unusable as soon as the link is no longer valid. Upload an MP4 file to OpenOlat if possible.

[To the top of the page ^](#video_task)

---


## Create Video task

### Step 1

Add a learning resource "Video" in the authoring area: with "Import file" from a video file, or via the arrow "More actions" next to "Import file" with "Embed via URL". Open the video editor and add segments and terms. [Find out more >](Learning_resource_Video.md#video_segments)

### Step 2

Add a course element "Video task" to the course.

### Step 3

Open the tab "Configuration" of the course element and select the learning resource "Video" with the prepared segments. As long as no video is selected, the tab shows the note "No video selected yet" and offers three ways:

* **Select**: You connect the course element with a video that already exists as a learning resource.
* **Import**: You upload a video file. OpenOlat creates a new learning resource "Video" from it, whose segments you then create in the video editor.
* **Embed via URL**: You embed a video by its address on the internet, for example from YouTube. OpenOlat creates a new learning resource "Video" from it, whose segments you then create in the video editor.

With "Select", the dialog "Select video" opens. It first shows the view "My videos" with all videos you own. Click the row of a video and then "Select" to assign the video to the video task. Which videos the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

Once a video is selected, the tab shows its title and the number of "Terms" and "Segments". Then select the desired [task](#task_modes) under "Modes".

![The selected learning resource Video shows the number of terms and segments; under Modes you select one of the three tasks](assets/course_element_video_task_config_v1_en.png){ class="shadow lightbox" title="Course editor, video task, tab Configuration · 2026.12.24" }

If "Segments" shows 0, the video lacks the segments for the video task. How to add them is described in the tip under step 4.

### Step 4

Check in the tab "Configuration":

* Under "Terms used" the correct terms are selected, at least one.
* Under "Order of terms in the video task" the order is correct: "Preset order" takes it from the video editor, "Alphabetical" sorts alphabetically.
* Under "Display video elements" the elements are selected that participants additionally see in the video: "Annotations", "Comments" and, in the two practices, "Quiz". "Segments" is permanently selected.

!!! tip "Tip"

    With the button "Edit learning resource" you open the learning resource "Video". There you edit the segments under `Administration > Video editor`. Owners of the video, learning resource managers and administrators see the button.

### Replace the video {: #replace_video}

In the tab "Configuration", you play the selected video with "Preview". With "Replace" you select a different video; via the arrow next to it, you import one with "Import" or embed one with "Embed via URL". Before OpenOlat replaces the previous video, you confirm the change in the dialog "Replace video". If participants have already worked on the video in a video task, the tab shows the note "The learning resource is already used for the assessment. Editing is limited." You can then no longer change the start, end and term of the segments.

### Tab "Assessment" [:octicons-tag-16:{ title="from Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647){:target="_blank"} {: #tab_assessment}

You can only open the tab "Assessment" in the mode "Test: Identify situations", because only the test is assessed. The tab is divided into two areas:

* **Grading configuration**: Here you define how OpenOlat assesses the test. With "Score granted", "Minimum score", "Maximum score", "Digits after comma" and "Weighting wrong answer" appear. "Minimum score" is always 0 and cannot be changed. In addition there are "Levels/Grading", "Display passed / not passed" with "Display success status" and "Passed cut value" as well as, in learning path courses, "Include in course assessment".
* **Assessment form**: With "Individual comment" and "Individual assessment documents", coaches provide participants with comments or documents during the assessment.

If assessments already exist for the video task, OpenOlat displays all settings under "Grading configuration" as read-only. The area "Assessment form" remains editable. With "Enable edit mode" you make the settings editable again, see [Read-only assessment configuration](Course_Elements/index.md#assessment_config_read_only).


[To the top of the page ^](#video_task)

---

## Assessment

### Principles

* OpenOlat assesses exercises automatically. Coaches cannot change this assessment.
* OpenOlat also assesses tests automatically. Coaches see all solution attempts in the assessment tool and decide on the release of the assessment.
* Quiz questions of the learning resource "Video" do not count towards the evaluation. In the course element "Video task" the evaluation refers exclusively to the segments.
* In exercises, the results should remain anonymous. Coaches therefore only see anonymously presented results.
* OpenOlat weights incorrect answers using this formula:<br>
    t = number of segments with the terms used<br>
    c = number of correctly identified segments<br>
    w = number of wrong clicks<br>
    g = "Weighting wrong answer"<br>
    Result in % = (c / t) - (w / t * g)<br>
    Score = "Maximum score" * result, at least 0 points


### Result for participants

In exercises, participants receive feedback directly while solving the task.

At the end of the exercise, OpenOlat shows a summary, and with "Show solution" participants see the solution.

![Result after an exercise attempt with the number of correctly matched video segments per answer attempt, buttons for another attempt, showing the solution and finishing the task](assets/course_element_video_task_practice_result_v1_en.png){ class="shadow lightbox" title="Result of a practice attempt · 2026.11.02" }

During a test, on the other hand, the participants do not receive any feedback. At the end, the performance summary shows the number of attempts and, depending on the settings in the "Assessment" tab, also the score and the success status. (If further attempts are allowed, the task definition and the button for starting the video task will also appear again.)

![Performance summary after a test attempt with success status, score and attempts, below it the task definition again with the button Start video task](assets/course_element_video_task_test_result_v2_en.png){ class="shadow lightbox" title="Final view of the video task in test mode · 2026.12.24" }

### Results for coaches in exercises

If coaches open the course element of an exercise in the course, two buttons appear side by side above the view: the segments "Participants" and "Preview". The active segment is highlighted, and a click on the other one switches the view below. These buttons share only the name with the segments in the video, that is, the video sections.

* **Participants**: A list shows the processing status of the coached participants.
* **Preview**: The video appears as participants see it.

In the menu with three dots in the row of a participant, coaches find these entries, depending on the status of the assessment and on the course settings:

* **Show details / assess** opens the assessment of the person.
* **Finalize assessment** or **Reopen assessment** changes the status of the assessment.
* **Release** or **Withdraw release** defines whether the person sees their result.
* **Reset number of attempts** resets the attempts of the person.

Course owners delete the data of all participants with the entry "Delete all data", see below.

![Menu with three dots in the row of a participant opened with the entries Show details / assess, Reopen assessment, Release and Reset number of attempts](assets/course_element_video_task_row_menu_v2_en.png){ class="shadow lightbox" title="Segment Participants of the coach view · 2026.12.24" }


### "Play all attempts" button

Coaches see the answers from exercises collectively and anonymously: a common display shows the attempts of all participants as strokes. OpenOlat shows the answers of an individual person only in the [test](#results-for-test-coaches).

To do this, click the button "Play all attempts".

![Button Play all attempts marked, next to it the menu with three dots](assets/course_element_video_task_play_all_attempts_v2_en.png){ class="shadow lightbox" title="Segment Participants of the coach view of a video task · 2026.12.24" }

In the timeline of the video, correct answers appear as green lines, wrong answers as red lines. In this way coaches recognise, for example, knowledge gaps that many participants share, or a task that should be adapted.

![Timeline with green lines for correct and red lines for wrong answers of all participants](assets/course_element_video_task_play_all_timeline_v2_en.png){ class="shadow lightbox" title="Play all attempts view of a video task · 2026.12.24" }


### "Delete all data"

Course owners find the entry "Delete all data" in the segment "Participants", in the menu with three dots next to the buttons. Coaches see it if they have the [right "Assessment tool"](Members_management.md#right_assessment_tool) in the course.

![Menu with three dots next to the Play all attempts button opened, entry Delete all data marked](assets/course_element_video_task_delete_all_menu_v2_en.png){ class="shadow lightbox" title="Segment Participants of a video task · 2026.12.24" }

After clicking on the entry, the dialog "Delete data of video task" appears. It names the number of persons whose results are permanently deleted. You confirm the checkbox "I understand that the data will be definitely deleted." and click "Delete all data". Before deleting, OpenOlat stores the previous data as a ZIP file in your [personal files](../personal_menu/File_Hub.md#personal_files).

![Dialog Delete data of video task with the number of affected users, the confirmation checkbox and the Delete all data button](assets/course_element_video_task_delete_all_dialog_v2_en.png){ class="shadow lightbox" title="Confirmation prompt before deleting all data of a video task · 2026.12.24" }

If you still need the results later, open the ZIP file in the folder of your course. It has the course title as its name, with underscores instead of spaces:<br>
`File Hub > Personal files > private > archive > "Course title"`

If the folder "archive" or the ZIP file is missing, open the folder "private" and select the entry "Update metadata" in the [menu with three dots on the right above the file list](../basic_concepts/Folder_Concept/Folder_Files.md#more_menu). OpenOlat then compares the display with the stored files and shows the folder and the ZIP file.


### Results for coaches in tests {: #results-for-test-coaches}

If the mode "Test: Identify situations" is selected for the video task, further segments are added to "Participants" and "Preview":

* **Overview**: Coaches and course owners see the pass rate and the score distribution here.
* **Reminders**: Course owners set up automatic emails to course members here, for example one day before a test that has not yet been completed, see [Reminders](Course_Reminders.md#create).

![Segments Overview and Reminders marked, segment Overview open with pass rate and score distribution](assets/course_element_video_task_test_coach_tabs_v2_en.png){ class="shadow lightbox" title="Video task in test mode from the owners' view · 2026.12.24" }

In the segment "Participants", owners and coaches of the course see the results of each person in detail. Instead of the button "Play all attempts", the test mode shows two other buttons above the list:

* **Export results** downloads an Excel file with all attempts in this video task.
* **Video task statistics** opens the evaluation of the test: the area "Key figures" with, among other things, the number of participants, passed and not passed, arithmetic average, median, standard deviation and average completion time, below it the area "Attempts".

[To the top of the page ^](#video_task)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Assessment >](Course_Elements/Assessment/index.md)<br>
[Learning resource: Video >](Learning_resource_Video.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Members management >](Members_management.md)<br>
[User tools: File Hub >](../personal_menu/File_Hub.md)<br>
[Files in folders >](../basic_concepts/Folder_Concept/Folder_Files.md)<br>
[Course Reminders >](Course_Reminders.md)

**Further reading**<br>
[Course Element "Video" >](Course_Element_Video.md)<br>
[Assessment tool - overview >](Assessment_tool_overview/index.md)

[To the top of the page ^](#video_task)

