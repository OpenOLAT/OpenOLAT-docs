# Creating Courses {: #creating_course}

:octicons-device-camera-video-24: **Video introduction (German)**: [Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>){:target="_blank"} <br>
:octicons-device-camera-video-24: **Video introduction (German)**: [Login](<https://www.youtube.com/embed/tI7ag7i6zXc>){:target="_blank"} <br>

![Starting point for creating a course: button Create, opened with the entries Course and Course from template](assets/creating_course_v1_de.png){ class="shadow lightbox" title="Authoring area" }

This chapter is written for course authors and shows you how to create, set up and configure a course.

There are two variants of OpenOlat courses: conventional courses and [learning path courses](Learning_path_course/index.md), which differ partly in the configuration options. Learning path courses have, among other things, a [progress indicator](Learning_path_course_Participant_view.md). In the authoring area, course owners can directly display whether a course is a learning path course or a conventional course by displaying the "Technical type" column.

## How can you get started? {: #how_to_start}

It is best to first get an overview of the entire [course cycle](General_Information/index.md) and then go on to look at the individual areas. The specific [course elements](Course_Elements/index.md) you can use to build courses are explained in detail in a separate chapter. You build the course structure in the course editor, for learning path courses as for conventional courses.

You choose the course design in the "Create course" dialog: "With learning path" and "With learning progress" result in a learning path course, "Classic" in a conventional course.

!!! tip "Creating a conventional course"

    In the "Create course" dialog, a course design is already selected in the "Course design" field. Administrators set this preselection. If they have not set one, "With learning path" is preselected. For a conventional course, click "Classic" before creating the course.

    You can later [duplicate a conventional course as a learning path](Creating_learning_path_courses.md#convert_course). If you have already built a learning path course, transfer its content into a new conventional course with [Import course elements](Deleting_Moving_and_Copying_Course_Elements.md#import_course_elements).

Additionally, a course can be created via "Create with course wizard" as a "Simple course" or an "Exam course". For most teaching scenarios, however, the "Create" button without course wizard is the appropriate choice.

![Opened button Create with course wizard with the options Simple course and Exam course, above it the three course designs, Classic preselected](assets/course_create_wizard_v1_en.png){ class="shadow lightbox" title="Dialog Create course" }

:octicons-device-camera-video-24: **Video introduction (German)**: [Kursbausteine einfügen](<https://www.youtube.com/embed/AJ76e3urdKA>){:target="_blank"}

[To the top of the page ^](#creating_course)

---


## Usage {: #purpose}

When you create a new course, you will be asked to specify a usage:

* **Standalone:** Such a course has its own member management.
* **Use in Course Planner:** If a course is used in the Course Planner, the Course Planner enters the memberships as soon as the course is assigned to an element in the Course Planner.
* **Template:** A template can be used both to create standalone courses and in the Course Planner. A template has no member management of its own.

!!! tip "Recommendation"

    If you are not yet familiar with the concept of the Course Planner, select the usage "Standalone".

The usage chosen when creating the course can be changed later under `Course > Administration > Settings > Tab "Share"` via "Change usage". Which change is possible depends on the current and the desired usage and requires the respective preconditions:

| from \ to | Standalone | Use in Course Planner | Template |
| --- | --- | --- | --- |
| **Standalone** |  | (a) | (a) and (b) |
| **Use in Course Planner** | (b) |  | (a) and (b) |
| **Template** | (b) | (a) |  |

(a) no members except owners, no groups that are also referenced by other courses, and access for participants set to "Private"<br>
(b) not used by the Course Planner

So if participants have already been assigned to a standalone course, and may even have achieved results, the usage can no longer be changed. Existing offers (bookings) are deleted when the usage is changed.

Independently of changing the usage, you can use the course's tools menu to create a template copy from an existing course with **"Save as template"** and a new course from a template with **"Instantiate as course"**. In each case a new learning resource is created; the original entry remains unchanged.

![Selection list Usage, opened with the values Standalone, Use in Course Planner and Template](assets/creating_course_purpose_v1_de.png){ class="shadow lightbox" title="Dialog Create course" }

[To the top of the page ^](#creating_course)

---

## Course from template [:octicons-tag-16:{ title="from Release 20.2 (OO-8897)" }](https://track.frentix.com/issue/OO-8897) {: #course_from_template}

If you or your organisation have prepared templates, you create a new course directly from one of them and save building it from scratch. You start in the authoring area with the entry "Course from template" in the "Create" menu:<br>
`Authoring > Create > Course from template`

A template is a course with the [usage](#purpose) "Template". A wizard guides you through two steps: in the step "Template" you select the template, in the step "Settings" you give the new course a title, a reference and an execution period, among other things. OpenOlat creates the course as a copy, the template itself remains unchanged. Available are the templates you own or manage and templates that are released to authors for copying (option "copy" in the [access configuration](Access_configuration.md)). You create a template of your own from an existing course, see [Save (a course) as template](Course_Copy_Template.md).

[To the top of the page ^](#creating_course)


---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Learning path course - Participant view >](Learning_path_course_Participant_view.md)<br>
[General Information >](General_Information/index.md)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Creating learning path courses >](Creating_learning_path_courses.md)<br>
[Deleting, Moving and Copying Course Elements >](Deleting_Moving_and_Copying_Course_Elements.md)<br>
[Access configuration >](Access_configuration.md)<br>
[Save (a course) as template >](Course_Copy_Template.md)

**Further reading**<br>
[Learning resources >](index.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)

**youtube**<br>
[Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>)<br>
[Login](<https://www.youtube.com/embed/tI7ag7i6zXc>)<br>
[Kursbausteine einfügen](<https://www.youtube.com/embed/AJ76e3urdKA>)

[To the top of the page ^](#creating_course)
