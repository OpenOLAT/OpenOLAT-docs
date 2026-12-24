# Course Element "File dialog" {: #file_dialog}


## Profile

Name | File dialog
---------|----------
Icon | ![File dialog icon](assets/file_dialog_icon.png){ class=size24  }
Available since | New edition with Release 18.0
Functional group | [Communication and collaboration](Course_Elements/Communication_and_Collaboration/index.md)
Purpose | Combination of forum and folder for discussing documents
Assessable | no
Specialty / Note |


## Operating principle / Usage

With the course element "File dialog", participants and coaches discuss a document directly at the file. For each file, they open one or more discussion topics and reply to posts as in a forum.

The element is suitable when learners are meant to engage with a specific document: for example an article, a graphic, a lecture script or a concept paper. If you only want to provide files, use the course element ["Folder"](Course_Element_Folder.md). For a discussion without a file, the course element ["Forum"](Course_Element_Forum.md) is suitable.

In the course, each file has its own card. It shows how many topics and contributions there are for the file, what is new and when the last activity took place. A click on the card opens the file with its discussion topics. With the two icons above the cards, you switch between cards and table.

![Each file has its own card: participants see how many topics and contributions there are and what is new](assets/course_element_file_dialog_view_v1_en.png){ class="shadow lightbox" title="Course element File dialog in the course view · 2026.12.24" }

In the course editor, add the "File dialog" element. In the "Files" tab you upload the documents, in the "Configuration" tab you define who may upload files, take part in the discussion and moderate.

## Creating a file dialog
Owners and other authorised persons can click the "Create file dialog" button. The button is available both in the course editor and in the course with the course editor closed.

![In the "Files" tab, you use "Create file dialog" to set up a separate discussion for each document, the table below shows all files](assets/course_element_file_dialog_create_v1_en.png){ class="shadow lightbox" title="Files tab in the course editor · 2026.12.24" }

After clicking "Create file dialog", you upload a file as the basis for discussion. Course owners and people with the right "Course editor" can instead select a file from the storage folder of the course.

In most cases, it makes sense for the owner or coach to initially provide a file as the basis for discussion.

!!! note "Note"

    If you are not shown a "Create file dialog" button, you do not have the required permission. See section [Who may upload files, take part in the discussion and moderate?](#uploading-files)


!!! tip "Tip"

    If there is no compelling connection between the files, it is advisable to use several course elements of the type "File dialog" to separate the discussion topics and make them clearer. The course elements can already be labelled and distinguished with helpful titles in the menu.


## Organising files

### Who may upload files, take part in the discussion and moderate? [:octicons-tag-16:{ title="from Release 15.5 (OO-5256)" }](https://track.frentix.com/issue/OO-5256) {: #uploading-files}

You define who may do what in the course editor, in the "Configuration" tab. For each of the three rights, checkboxes show which course roles have it. By default, all checkboxes are selected:

* **Moderator** (coaches): reply to posts, edit, delete and move posts by others, close or hide discussions.
* **Upload file and create discussion topic** (coaches, participants): add new files and new discussion topics.
* **Create forum posts** (coaches, participants): reply to posts.

If participants are only to reply, remove the checkmark "Participants" for "Upload file and create discussion topic". Coaches and course owners then add the files and discussion topics. Course owners always have all rights. Changed rights apply as soon as you [publish](Using_additional_Course_Editor_Tools.md#publish) the course.

![For each permission, checkboxes define which course roles moderate, upload files and create forum posts, on the right the switch for the advanced configuration](assets/course_element_file_dialog_config_v2_en.png){ class="shadow lightbox" title="Configuration tab in the course editor · 2026.12.24" }

With the switch "Show advanced configuration", you also give a right to individual people or groups, or you limit it in time, for example the upload until a certain date. Instead of the checkboxes, a table then appears with one row per role, person or group and the columns "Start date" and "End date". If you switch the advanced configuration off again, OpenOlat deletes the settings of this table after a confirmation prompt.


### Which file formats are possible?

In principle, all file formats can be uploaded (Word, Excel, images, videos, audio, etc.).

However, a corresponding tool must be available in OpenOlat to open the file. For example, a licence for Microsoft Office or ONLYOFFICE. Other, special file formats (e.g. .log or .psd) can also be uploaded but not opened in OpenOlat. In that case, the open button is not displayed at all.

!!! tip "Tip for special file formats"

    If, for example, graphics are to be exchanged via a Photoshop file (.psd), the file can be downloaded from OpenOlat and then opened locally with suitable software (outside OpenOlat).


### Where are these files located?

The files uploaded to the course element "File dialog" are stored in a path within the file storage of OpenOlat, not in the storage folder. Access to these files is therefore only possible via the course element "File dialog".

## Leading a discussion

!!! note "Note"

    A discussion can only begin once a file has been uploaded as the basis for discussion.


### How is a discussion topic opened?

Open the file in the course element. Below the file is the "Overview of topics". With the button "Open new topic", you start a new topic. You can open several topics for each file.

![The overview of topics shows the number of posts per topic and what is new, with the button above it you open another topic](assets/course_element_file_dialog_topic_overview_v1_en.png){ class="shadow lightbox" title="Overview of topics for a file · 2026.12.24" }

### Opening or downloading files to be discussed

When participants or coaches select the course element "File dialog", they first see all file dialogs already created, or the files behind which a file dialog exists. Selecting an element takes them to the corresponding file dialog.

### How is a contribution added to the discussion?

Discussion participants can write replies with or without quoting the previous post.
If a post is edited afterwards, this is shown in the header; the last editing step is displayed in each case.
Files can also be attached when creating or editing a post.

![A post shows the last edit in the header, below it the buttons for replying and the attached file](assets/course_element_file_dialog_post_v1_en.png){ class="shadow lightbox" title="Discussion post in the course view · 2026.12.24" }

!!! tip "Tip"

    You can also set up a subscription via the bell icon to be informed of new posts.

### What is the role of moderators?

Moderators usually have three tasks:

* They get the discussion going, for example with a file as the basis for discussion.
* They monitor and steer the content of the discussion.
* They step in when needed.

You hide a discussion topic with offensive or inappropriate posts as follows: Open the discussion topic and select "Hide discussion" in the 3-dot menu above the posts. The menu is shown in the image under [Closing a discussion topic](#close_topic). If moderators edit a post, the change is shown in the header of the post.

!!! note "Note"

    You define who moderates in the course editor, in the "Configuration" tab: all coaches or individual people (see [Who may upload files, take part in the discussion and moderate?](#uploading-files)).


### Searching posts, appearance of the discussion

Above the posts of a file dialog, several buttons allow you to change how the posts are displayed. For example, discussion posts can be shown nested (replies indented). Or you can display only the most recent posts. This makes it easier to search extensive discussions.

![With the five buttons above the posts, you change how they are displayed, here the replies are indented](assets/course_element_file_dialog_display_v1_en.png){ class="shadow lightbox" title="Post display options in the course view · 2026.12.24" }


### Moving posts

Moderators and course owners can move discussion posts to another place. The target can also be in another course element or in another course.

You move a single post, part of a discussion topic with all replies below it, or an entire discussion topic.

You open the wizard for moving in the menu of the post with "Move to another forum".

![The 3-dot menu below the post contains "Move to another forum"](assets/course_element_file_dialog_move_menu_v1_en.png){ class="shadow lightbox" title="Menu of a post in the course view · 2026.12.24" }

In the wizard, you select the course, the forum and the discussion topic at the target one after the other. The wizard calls the discussion topic "thread".

![In the first step of the wizard, you select whether the target is in the same course or in another course](assets/course_element_file_dialog_move_wizard_v1_en.png){ class="shadow lightbox" title="Move thread wizard · 2026.12.24" }

In the step "Send mail", you decide whether the discussion participants affected receive a mail about the moving of their posts.


!!! note "Note"

    Because the file dialog is a special type of forum, posts and discussion topics can also be moved to a course element of the type "Forum".


### Deleting

You delete a single post or the entire discussion for a file:

* **Deleting a single post**: You delete your own post as long as no one has replied to it. Moderators and course owners delete any post. OpenOlat also deletes the replies to the post, so the discussion topic ends at this point.

* **Deleting the entire discussion for a file**:
Open the file and select "Delete" in the 3-dot menu at the top right. The menu is visible to moderators, course owners and the person who uploaded the file. If the course element shows the files as a table, moderators and course owners also delete via the 3-dot menu at the end of the row.

![The 3-dot menu at the top right of the file contains "Delete" for the entire discussion](assets/course_element_file_dialog_delete_menu_v1_en.png){ class="shadow lightbox" title="Menu of a file in the course view · 2026.12.24" }


## Closing and archiving discussions

You close a single discussion topic by hand, or you close all discussion topics of the course element with a deadline. You save the posts as a ZIP file.

### Closing a discussion topic {: #close_topic}

Moderators and course owners close a discussion topic as follows:

1. In the course element, open the file and click the discussion topic under "Overview of topics".
2. Above the posts, open the 3-dot menu next to the button "Archive thread".
3. Select "Close discussion".

![The 3-dot menu next to "Archive thread" contains "Close discussion", "Hide discussion" and "Prioritize thread (sticky)"](assets/course_element_file_dialog_close_topic_v1_en.png){ class="shadow lightbox" title="Menu of a discussion topic in the course view · 2026.12.24" }

In the "Overview of topics", the closed discussion topic has a red prohibition sign at the start of the row with the note "Status: Closed". Everyone can still read the posts. Replying, editing and deleting are locked, for moderators as well. With "Open discussion" in the same menu, you remove the lock again. You can open further discussion topics for the same file at any time.

### Closing all discussion topics with a deadline {: #deadline}

If the discussion is to end at a certain time, limit the rights in the course editor in the "Configuration" tab. Two rights are important for this:

* **Create forum posts**: the right to reply to posts. It has this name because OpenOlat manages the discussion for each file as a forum.
* **Upload file and create discussion topic**: the right to create new files and new discussion topics.

Proceed in the same way for both rights: next to the right, switch on "Show advanced configuration". A table appears instead of the checkboxes. Enter the date and time there in the column "End date". Each role has its own row, so participants and coaches can have different deadlines.

After the deadline has passed, the following applies depending on the role:

* **Participants** can still read the posts. They edit and delete their own posts as long as no one has replied to them.
* **Moderators** can still reply, and they edit and delete all posts. Coaches have the right "Moderator" by default. If the deadline is to apply to them too, also enter the end date for the right "Moderator".
* **Course owners** keep all rights.

### Archiving discussions as a ZIP file {: #archive}

With a ZIP file, you keep the posts outside the course. Depending on the scope, there are three ways, and each of them provides a ZIP file:

* **One discussion topic**: Open the discussion topic and click "Archive thread" above the posts.
* **All discussion topics of a file**: Open the file. In the 3-dot menu above the table of discussion topics, select "Export to Word".
* **All files of the course element**: As a course owner, create a [partial archive](Course_Archiving/index.md#partial_archive) of the course and select the file dialog in the step "Select course elements".

The first two ways are open to everyone who can open the course element, except guests. Their browser downloads the file "Forum.zip". It contains the posts as the Word file "Forum.docx" and the attachments in the folder "attachments"; attached images are placed directly in the Word file.

For each file of the file dialog, the partial archive contains a folder with the file itself and its posts in the Word file "Dialogs.docx".

## Further information {: #further_information}

**Mentioned on this page**<br>
[Communication and collaboration >](Course_Elements/Communication_and_Collaboration/index.md)<br>
[Course Element "Folder" >](Course_Element_Folder.md)<br>
[Course Element "Forum" >](Course_Element_Forum.md)<br>
[Course editor tools >](Using_additional_Course_Editor_Tools.md)<br>
[Course Administration: Archiving & Reporting >](Course_Archiving/index.md)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Storage folder >](Storage_folder.md)

[To the top of the page ^](#file_dialog)
