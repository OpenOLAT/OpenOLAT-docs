# Course Element "Topic assignment" {: #topic_assignment}


## Profile

Name | Topic assignment
---------|----------
Icon | :o_icon_o_projectbroker_icon:
Available since | Release 7.1 or earlier
Functional group | [Other](Course_Elements/Other/index.md)
Purpose | Announcement, selection and supervision of topics to be worked on by the course participants
Assessable | no
Specialty / Note |



With the course element "Topic assignment", you announce topics, for example for term papers, and participants apply for them in the course. You can share the supervision: Topic authors, for example coaches, announce their own topics and supervise the people who receive a topic.

As an owner of the course, you determine who may announce topics, which details describe the topics and how many topics each person can select. You enter topic authors in the course editor in the tab "Persons in charge", if desired also participants (see [Further settings for topic assignment](#persons)). Participants see the topics in a table and apply there with "Select".

![For each topic, participants see the person in charge, the length and the status "Vacancies" and apply for one topic at most with "Select"](assets/course_element_topic_assignment_view_v1_en.png){ class="shadow lightbox" title="Course element Topic assignment as seen by participants · 2026.12.24" }

## Editor view

###  How to configure topic assignments

In the tab "Configuration", you determine how many topics participants select, whether their selection applies immediately, which details a topic has and whether there are deadlines.

`Course > Administration > Course editor > Course element "Topic assignment" > Tab "Configuration"`

The tab has the three sections "Configuration", "Additional fields" and "Dates". Each section has its own button "Save". Therefore save one section before you move on to the next. The changes apply in the course as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) it.

![One topic per person at most, acceptance by the topic authors, additional field "Length" with two values, registration deadline and due date switched on under "Dates"](assets/course_element_topic_assignment_config_v2_en.png){ class="shadow lightbox" title="Course editor, Topic assignment, tab Configuration · 2026.12.24" }

#### Do you want to limit the number of topics per participant? {: #topics_per_participant}

With this option, you specify how many topics a person selects at most in this course element.

#### Topic authors have to accept participants {: #accept_participants}

With this option, participants first apply as candidates, and the topic authors decide who receives the topic. Without this option, the selection applies immediately as long as there are free places. If you switch the option off later, OpenOlat accepts all existing candidates immediately. This cannot be undone.

#### Only one Topic allowed (participants accepted will be signed out automatically from other Topics) {: #one_topic_only}

With this option, participants apply for several topics and receive one of them: As soon as they are accepted for one topic, OpenOlat signs them out of the others. The option appears as soon as "Topic authors have to accept participants" is switched on.

#### Additional fields {: #additional_fields}

With "Add field", you add up to five details of your own to the topics, for example the length of the paper. "Name" contains the label of the field. Under "Value", you enter the options, separated by semicolons or line breaks. Topic authors then select one value. If "Value" remains empty, they enter a text themselves. With "Appears in table", participants already see the detail in the topic overview, otherwise only in the description of the topic.

#### Registration deadline {: #registration_deadline}

With this option, topic authors define for each topic the period in which participants select and deselect it. Topic authors can also sign participants in and out outside this period. With "Appears in table", the date is shown in the topic overview.

#### Due date {: #due_date}

With this option, topic authors define for each topic the period in which participants upload files to the [drop box](#persons). With "Appears in table", this date is shown in the topic overview, too.

---

### Further settings for topic assignment  {: #persons}

**How to appoint topic authors - Tab "Persons in charge"**

  In the tab "Persons in charge", you add the persons who may announce and supervise topics. These persons do not need author rights.

  The added persons appear in the group "Responsible for the topic". Use the "Add user" :o_icon_o_icon_add_member: action to open the dialog for adding another person [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9307)" }](https://track.frentix.com/issue/OO-9307){:target="_blank"}.

  If you remove topic authors who have already announced topics, they continue to supervise them but cannot announce new topics.

  If you import the course element "Topic assignment" from another course, OpenOlat automatically enters the importing person as the person in charge of the imported topics, provided they are a member of the target course. If the importing person is not a member of the target course, the imported topics have no person in charge [:octicons-tag-16:{ title="from Release 20.2.2 (OO-9184)" }](https://track.frentix.com/issue/OO-9184){:target="_blank"}.

* **Role of topic authors**

  If the owner of the course enters you in the tab "Persons in charge", you announce and supervise topics yourself. Open the course view and navigate to the topic assignment. As a person in charge, you have access to the associated folders. You also edit the topic, manage the participants of the topic and add further topic authors.

* **Folders - Tab "Partial elements"**

  Here you switch on the drop box and the return box individually. Participants upload their files to the drop box, where they are accessible to the topic authors. In the return box, the topic authors place files for the participants.

* **Confirmation of submission - Tab "Due date"**

  The tab is active if the drop box is switched on. Optionally, you enter a text that OpenOlat shows the participant in a window after successfully handing in a file. Without your own text, OpenOlat shows something like: This is to confirm that John Miller (jmiller) has sent the file "test.html" on 21-09-04 at 00:14:42.

  If you select the option _Send text additionally as e-mail_, OpenOlat additionally sends the participant an e-mail with the confirmation text after a successful submission.

##  Course view {: #topic_assignment_runtime}

### Create topic

As an owner of the course or as a topic author, you set up new topics. If you enter participants as topic authors, they put topic suggestions in the course themselves, for example for the further design of the course or for potential term papers and presentations.

Click on "Create Topic" and enter the title and description of the topic. Depending on the configuration of the topic assignment, you describe the topic with further details, set the registration and due dates, determine how many participants may select your topic and upload files as attachments if required. You also define whether participants may deselect a topic again and whether the topic authors receive an e-mail on selection and deselection.

!!! tip "Hint"

    If you want to change the configuration later, click on the title of the topic. There you edit or delete the topic. If you accept the participants manually, you also change the topic status there from "Vacancies" to "Filled" or vice versa.

### Create and edit topic in detail

* **Title:**

  Here you enter the title of the topic. Topic authors can change it later.

* **In charge:**

  Here are the topic authors. A click on a name opens the visiting card of the person, via which you contact them.

!!! info "Important"

    If you create a topic, you automatically appear as the person in charge. In the tab "Administration of users", you transfer this role to another person or appoint further topic authors.

* **Description:**

  In the field "Description", you enter detailed information about the topic.

* **Topic status:**

  In this field, OpenOlat automatically shows the topic status.

  If you accept participants manually, you see a status of your own as a topic author: "Check participants" means that applications are open, "No participants to check" that there are none at the moment. "Participants accepted" is shown as soon as all places are assigned or you have set the topic to "Filled".

* **Limit number of candidates? / Do you want to limit the vacancies?:**

  If the topic authors accept the participants manually, they limit here how many people apply. If the selection applies immediately, they limit the number of places.

* **Allow deselection of topic?:**

  If the option is activated, participants can deselect a topic again, with manual acceptance until they are accepted. After the registration deadline, deselection is blocked in any case.

* **Additional fields:**

  If the owner of the course has set up additional fields in the course editor (see above), they are available to the topic authors here. Depending on the field, the topic authors select a value from a drop-down menu or enter text themselves.

* **Registration deadline:**

  If the date is set up in the editor, topic authors define a registration deadline here. Only within this period can a topic be selected or deselected. Before and after the deadline, the links "Select" and "Deselect" are deactivated, and participants cannot sign in or out of your topic. Topic authors can sign participants in or out manually before and after the deadline.

* **Due date:**

  If the date is set up in the editor, topic authors define a due date. Only within this period can documents be uploaded to the drop box.

* **Attachment:**

  In the field "Attachment", the topic authors upload a file, for example an extensive document on the topic. You upload multiple files as a ZIP file.

* **E-mail notification when selecting/deselecting Topics:**

  With this option, you receive an e-mail when participants select or deselect your topic.

![Topic status "Check participants", below it the buttons Edit Topic, Delete Topic and Set topic status to "Filled" marked](assets/course_element_topic_assignment_topic_description_v1_en.png){ class="shadow lightbox" title="Tab Description of a topic · 2026.11.03" }

Via "Edit Topic", you get to the editing mode and change the listed fields.

Click on "Delete Topic" to remove your topic from the topic assignment.

Select "Set topic status to "Filled"" if no further participants should select the topic.

Via "Reset Topic status to "Vacancies"", you open a topic for selection again, even if participants have already registered and you have accepted them.

!!! info "Important"

    The last two buttons only appear if the owner of the course has configured the topic assignment so that topic authors accept the participants manually.

## "Folder" and "Administration of users" tabs [:octicons-tag-16:{ title="from Release 20.3.1 (OO-9307)" }](https://track.frentix.com/issue/OO-9307){:target="_blank"} {: #folder_user_management}

###  Managing participants

If the option ["Topic authors have to accept participants"](#accept_participants) is switched on in the course editor, you decide as a topic author who receives your topic. If somebody applies, the topic is set to "Check participants" on the home page of the topic assignment.

![Marked column Topic status: one topic with "Check participants", two topics without applications with "No participants to check"](assets/course_element_topic_assignment_check_participants_v1_en.png){ class="shadow lightbox" title="Home page of the topic assignment · 2026.12.24" }

Click on the title of the topic and open the tab "Administration of users". It is divided into groups: "Responsible for the topic" contains the topic authors, "Participants accepted" the people who have received the topic. If the option is switched on, there is also the group "Candidates" with the applications.

![Under "Candidates" there are two applications, below them the buttons "Transfer as participant" and "Remove"; the group "Participants accepted" is still empty](assets/course_element_topic_assignment_user_management_v2_en.png){ class="shadow lightbox" title="Topic, tab Administration of users · 2026.12.24" }

Under "Candidates", select the people to whom you assign the topic and click on "Transfer as participant". OpenOlat moves them to the group "Participants accepted". Then select the remaining candidates and click on "Remove". In both steps, you choose whether OpenOlat notifies the people by e-mail.

You can repeat the procedure until all places are assigned. If you want to end the applications earlier, set the topic status to "Filled" with the button in the tab "Description".

You can also enter people yourself: In the group "Participants accepted", you add one person with "Add participant" :o_icon_o_icon_add_member: and several at once with "Import". In the group "Responsible for the topic", you add further topic authors with "Add user" and sign them out again with "Remove".

### How to upload and return files

In the tab "Folder", section "Drop box", you find all files that participants have submitted. In the section "Return box", you return corrected files. There is one subfolder for each participant.

Subscribe to the drop box of your topic so that OpenOlat notifies you about newly submitted files and you do not have to check yourself. [:octicons-tag-16:{ title="from Release 10.3 (OO-1404)" }](https://track.frentix.com/issue/OO-1404)

## Managing Topics of Topic Assignments

The course element "Topic assignment" is used within an OpenOlat course. The owner of a course configures the course element as needed and determines the topic authors. As a person in charge, you offer the participants topics to choose from and manage the participants of your topics. The participants submit written work via the drop box, and you return the corrected work to them via the return box.

## :o_icon_o_projectbroker_icon: Working with topic assignment

### Select topic {: #select}

In the topic assignment, topic authors provide topics, for example for term papers, presentations, webinars or projects. Depending on the configuration, you select one or more topics, upload files and see the files that the topic authors have returned to you.

### Table overview Topic assignment

As a participant, you see the announced topics in the table and further information, such as the names of the persons in charge, the registration and submission period or the number of free places. You select your desired topic with "Select". Depending on the configuration, you select one or more topics.

**Topic status**: If the topic status is "Vacancies", you sign up for a topic, as long as you have not yet selected the maximum possible number of topics. This is possible until the maximum number of places or the end of the registration deadline is reached. If the topic status is "Filled", no further participants can sign up for this topic. If you have already selected a topic and the topic authors still have to accept you, the topic status is "Temporary assignment". As soon as the topic authors accept you, the topic status changes to "Definite assignment". If the topic assignment is configured without manual acceptance, your selection applies immediately and the topic status is "Assigned".

As soon as your selection is final, you see the entry in the table and find the link to the group with the title of your topic in the upper right corner (the entry may only appear after your next login). You can only deselect a topic if the topic authors allow it for this topic. If they have to accept the participants, this is only possible as long as you have not been accepted yet and the topic is not set to "Filled". If there is a registration deadline, you can no longer sign out after it has passed.

You may not see all of the listed information, because the topic authors do not use all functions.

Click on a topic to get more information about it.

### Topic details

**Topic**: Here is the name of the topic.

**In charge**: Here are the topic authors. A click on a name opens the visiting card of the person, via which you contact them.

**Description**: In the field "Description", you find detailed information about the topic, if specified.

**Additional fields**: You may find further information in additional fields.

**Registration deadline** (shown as "Registration date"): If the topic authors have defined a registration deadline, you only select or deselect a topic within this period. Before and after the registration deadline, the topic authors can sign you in or out manually.

**Due date**: Until this date, you submit files in the folder of the topic assignment.

**Attachment**: In the field "Attachment", the topic authors provide a file.

### Submission process

Optionally, the topic assignment also manages submissions.

**Upload files to the submission folder of the topic assignment**

Click on the title of the topic. In the "Folder" tab, you find the drop box. Depending on the configuration, the submission is bound to a deadline, and you only upload files within the due date. You find detailed information about the dates in the tab "Description".

**Download files from the return folder**

In the "Folder" tab, in the "Return box" section, you find the files that the topic authors have returned to you.

If you are entered as a person in charge, you announce topics yourself. You can read more about this under [Further settings for topic assignment](#persons), and about accepting and coaching participants under ["Folder" and "Administration of users" tabs](#folder_user_management).

## Further information {: #further_information}

[Other >](Course_Elements/Other/index.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "Topic broker" >](Course_Element_Topic_Broker/index.md)<br>
[Course Element "Task" >](Course_Element_Task/index.md)

[To the top of the page ^](#topic_assignment)

