# Course Element "Practice" {: #course_element_uebung}


## Profile {: #profile}

Name | Practice
---------|----------
Icon | :o_icon_o_practice_icon:
Available since | Release 17.0
Functional group | [Assessment](Course_Elements/Assessment/index.md)
Purpose | Knowledge transfer and self-examination. A defined number of questions must be answered. Questions that are not answered correctly are asked again and repeated according to the flashcard principle. 
Assessable | no
Specialty / Note | Practice questions can be managed in the question bank

---

## Operating principle {: #operating_principle}

:octicons-device-camera-video-24: **Video Introduction (German)**: [The course element Practice](<https://www.youtube.com/embed/ljbqzYLn0Zs>){:target="_blank"}

The course element "Practice" works according to the principle of a flashcard box. The compartments correspond to levels.

![Flashcard box with three compartments for levels 1 to 3](assets/course_element_practice_flashcardfile_v1_en.svg){ class="shadow lightbox" title="Flashcard box with compartments for the levels · 2026.12.23" }

!!! info "Important"

    All questions must be automatically correctable. Therefore, no question types are allowed that require mandatory manual assessment, such as "Essay" or "Drawing".

---

### Level {: #level}

In order to be able to assess one's own performance even without evaluation (points), a learning level is displayed for each question. A level indicates how successfully a question was answered.

**Downgrading**<br>
For example, if a question was answered correctly 3 times in a row, it is in level 3. If it is then answered incorrectly once, it drops back to level 2.

**System wide availability**<br>
The results (personal level for a question) are stored with the respective participant. They are thus available globally throughout the system. Even if the participant takes part in another course.

This means, for example, that if a question has already been answered correctly twice and is therefore classified in level 2, OpenOlat remembers: Learner A has question y in level 2. If this question comes up again in another course element Practice or in a completely different course, Learner A does not start there from 0, but builds on his/her already achieved level.

This can even mean that someone enters a course for the first time and discovers there in the learning status display of a course element Practice that a certain percentage has already been reached.

---

### Practice series {: #exercise_series}

Questions are always asked in practice series of, for example, 10 questions. The number of questions can be set per practice series.

Questions for the practice series can be compiled

* from several learning resources (different test learning resources) 
* or from shares (shared questions from a question bank) 


The learning resources and shares that should be available for the creation of the practice series have to be specified by the author in the configuration of the course element.

It is also possible for participants to compile their own series of questions. Learners can thus focus individually on specific subject areas and filter out questions relevant to them on the basis of the taxonomy.

---

### Challenges {: #challenge}

A challenge is an intermediate goal made up of several practice series. You define how many series make up a challenge and how many challenges it takes to complete the practice in the [practice settings](#practice_settings). There you also switch on the ranking list.

Under "Your learning status" in the practice, participants see what share of the questions is at which level.

[To the top of the page ^](#course_element_uebung)

---

## Configuration tab {: #configuration}

You set up the practice in the course editor. Select the course element in the course structure and open the "Configuration" tab. It has four sections: "Resources", "Criteria", "Practice settings" and "Questions used".

![Configuration tab of the Practice with Resources, Criteria, Practice settings and Questions used, so that you see before saving how many questions the practice uses](assets/course_element_practice_config_v3_en.png){ class="shadow lightbox" title="Course editor, course element Practice, Configuration tab · 2026.12.16" }


### Resources {: #resources}

The questions of the practice come from one or more tests and from the question bank. You integrate them with two buttons:

* With "Add learning resource test" you integrate the questions of a test.

* With "Add from question bank" you integrate questions from the question bank, from your lists, shares and group shares (see [Question bank sharing options](../area_modules/Question_Pool_Sharing_Options.md)).

The table shows each integrated resource with the number of its questions. With the trash can icon you remove a resource again.


### Criteria {: #criteria}

With criteria you select specific questions from the integrated resources, by the subject and by the metadata of the questions. A question is used if it meets all criteria you set.

* Under "Subject" you select one or more subjects from the list or with "Browse". The practice then uses the questions of these subjects and of their subordinate subjects. Without a selected subject it uses the questions of all subjects.
* With "Include questions without subject" the practice uses, in addition to the selected subjects, the questions that are not assigned to any subject.
* Under "Metadata" you use "Choose a new criterion" to select one of these criteria: Test type, Keyword, Language or Level. Then you select "=" or "!=" and the value the questions should or should not have.


### Practice settings {: #practice_settings}

In the practice settings you define how the practice runs:

* Number of levels: how many times a question should be answered correctly (see [Level](#level))
* Number of questions per series: how many questions a [practice series](#exercise_series) has
* Number of practice series per challenge: how many practice series make up a [challenge](#challenge)
* Number of challenges for completion (criterion): how many challenges participants complete until the course element counts as done
* Ranking list of participants: When switched on, the practice shows participants a ranking list. Participants see it in their view of the practice as soon as they share their own position there with "Show my position to all participants".

With "Save" you apply the criteria and the practice settings.


### Questions used {: #questions}

This section shows how many questions the practice uses according to your criteria, grouped by subject. Questions without a subject are listed in the row "Not assigned". The practice only uses automatically evaluable questions.


!!! info "Please note:"

    The practice links the questions from the test and the question bank. If you modify or delete a question there, it is also modified or removed in the practice.

[To the top of the page ^](#course_element_uebung)

---


## Practicing {: #practice_practically}

### Practice series and practice by subject {: #given_practices}

OpenOlat automatically puts together a practice series from the questions of the practice. Participants start it in the "Practice series" section with "Play".

![Completed challenges and progress of the current one, so that participants see how much practice is left](assets/course_element_practice_series_v1_en.png){ class="shadow lightbox" title="Course element Practice in the course view, Practice series section · 2026.12.23" }

You define which questions the practice series contain in the course editor in the "Configuration" tab, with the [resources](#resources) and the [criteria](#criteria). You find the course editor under `Course > Administration > Course editor`. Owners of the course, learning resource managers and administrators as well as persons with the right "Course editor" can open it.

In the "Per taxonomy subject" section, participants practice specifically the questions of one subject. The colored bar shows how the questions are distributed across the [levels](#level). They see which color stands for which level under "Your learning status". The arrow in the "Play" column starts a series on this subject.

![Status of the questions per level, so that participants see which subject they still need to practice](assets/course_element_practice_by_subject_v1_en.png){ class="shadow lightbox" title="Course element Practice in the course view, Per taxonomy subject section · 2026.12.23" }


### Individual practice {: #self_compiled_exercises}

In the "Individual practice" section, participants choose for themselves which questions they practice with. These series do not count towards the challenge, nor do the series per subject. Only the series from the "Practice series" section count. Three modes are available:

* **New questions**: questions they have never answered before
* **My errors**: questions they have already answered incorrectly
* **Own series**: questions they put together into a series themselves

![Modes New questions, My errors and Own series, so that participants work specifically on their gaps](assets/course_element_practice_individual_v1_en.png){ class="shadow lightbox" title="Course element Practice in the course view, Individual practice section · 2026.12.23" }

For "Own series", participants open the list of questions with "Play" and narrow it down with the "Not practiced yet" tab or the "Level" and "Correctly answered" filters. They select the questions they want and click "Make a series and play it".

![Selected questions of an own series, so that participants practice exactly the questions they have not yet mastered](assets/course_element_practice_own_series_v1_en.png){ class="shadow lightbox" title="Course element Practice in the course view, Own series · 2026.12.23" }


### Feedbacks {: #feedbacks}

Feedback to the learner on whether he or she answered a question correctly or incorrectly is provided immediately following the completion of a question.

For the entire practice, the learner can, for example, retrieve information about their learning time.

Rankings are also possible, if desired.

When selecting a course element, coaches can see from a list which participants have already started practicing or how far they are in practicing.

Since no manual evaluations are carried out by coaches, no feedbacks by coaches are available.

[To the top of the page ^](#course_element_uebung)

---

## Comparison: Test - Self-test - Practice {: #comparison}


Course element Test | Course element Self-test | Course element Practice
---------|----------|----------
 :o_icon_o_iqtest_icon: | :o_icon_o_iqself_icon: | :o_icon_o_practice_icon:
with score | with score  | without score 
visible for coaches|  not visible for coaches | visible levels<br>learning status per level<br> focus set by the participant
1 test learning resource | 1 test learning resource | multiple learning resources<br>shares from the question bank<br>filter with use of taxonomy

[To the top of the page ^](#course_element_uebung)

---

## Further information {: #further_information}

[Assessment >](Course_Elements/Assessment/index.md)

**youtube**<br>
[The course element Practice](<https://www.youtube.com/embed/ljbqzYLn0Zs>)

[To the top of the page ^](#course_element_uebung)
