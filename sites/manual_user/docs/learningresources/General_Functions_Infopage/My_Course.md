# Info page: My course {: #my_course}

As a member, you see your own progress in the box "My course" on the right of the info page without opening the course. At the bottom of the box, you leave the course.

![On the right of the info page of a learning path course, participants see progress, status, score, groups and "Leave course" in the box "My course"](../assets/general_functions_infopage_my_course_v2_en.png){ class="shadow lightbox" title="Info page of a learning path course as a participant · 2026.12.09" }

The box only shows the details that exist for you:

- **Progress:** your progress in percent. Only in a [learning path course](../Learning_path_course/index.md) and only once OpenOlat has recorded progress.
- **Status, score and grade:** your result in the course. For this, the switch "Show evidence of achievement to participants" must be switched on under `Course > Administration > Settings > Tab "Assessment"`, see [Course Settings - Tab Assessment](../Course_Settings_Assessment/index.md#section_evidence_of_achievements). The status appears if the course assesses "Passed" or "Not passed", the score if it awards points. The grade additionally requires system administrators to have switched on grades in the system administration: `Administration > e-Assessment > Levels/Grading`.
- **Groups:** the groups of the course in which you are a member. A click on the name opens the group.

At the bottom of the box is the button "Leave course", see [Leave course](#leave_course). Which button you see after booking in the catalog is shown in [Get started, My course and My educational product](index.md#get_started_my_course).

For learning resources other than courses, the box only shows the groups and the button to leave. If none of these details exist, the box "My course" is missing completely.


## Leave course [:octicons-tag-16:{ title="from Release 10.2 (OO-1405)" }](https://track.frentix.com/issue/OO-1405){:target="_blank"} {: #leave_course}

If you no longer need a course, you remove yourself from it. You leave the course on its info page:<br>
`Courses > My courses > Active > "Your course" > Learn more > Box "My course" > Leave Course`

In the opened course, the link "Info page" in the toolbar leads to the same page. The entry "Leave course" in the menu "My course" of the course toolbar offers the same way, see [Toolbar: My Course](../Toolbar_My_Course.md#leave_course). For other learning resources, the button carries the type in its name, for example "Leave Wiki".

A click on the button opens a dialog with the same title. It names the consequence: you lose your course or group membership and access to the course. Tick the checkbox "Leave course" and click "Leave". OpenOlat confirms your leaving with a message.

The button only appears for participants and only if the owners of the course allow leaving. They set it under:<br>
`Course > Administration > Settings > Tab "Share" > Participants can leave`

If the setting is "Never", the button is missing. If it is "After course end date or status "Finished"", the button is greyed out until the course end date has passed or the course has the status "Finished". The options are described in [Access configuration](../Access_configuration.md#leave_learning_resource). Which option a new course has is preset by system administrators in the system administration: `Administration > Modules > Learning resource`, see [Module Learning resource](../../../manual_admin/administration/Modules_Learning_Resource.md#allow_leaving_courses).

**Did you book the course together with other courses in the catalog?** Then it belongs to an educational product (called "implementation" in the Course Planner), and you cancel the whole booking with all courses on the info page of the educational product:<br>
`Catalog > "Your offer" > Learn more > Box "My educational product" > Cancel booking`

If the offer is no longer in the catalog, for example because the offer period has expired, open the educational product under `Courses > Educational products`, see [Cancel booking](My_Educational_Product.md#cancel_booking).

The button "Leave course" is also missing in these cases:

- Someone enrolled you in an educational product that the course belongs to. Contact your coaches.
- A group enrolled you that does not allow leaving or is linked to several courses.
- An assessment mode is running.


## Further information {: #further_information}

**Mentioned on this page**<br>
[Learning path course - Overview >](../Learning_path_course/index.md)<br>
[Course Settings - Tab Assessment >](../Course_Settings_Assessment/index.md)<br>
[General Functions: Info Page >](index.md)<br>
[Toolbar: My Course >](../Toolbar_My_Course.md)<br>
[Access configuration >](../Access_configuration.md)<br>
[Module Learning resource >](../../../manual_admin/administration/Modules_Learning_Resource.md)

**Further reading**<br>
[Info page: Get started >](Get_Started.md)<br>
[Info page: My educational product >](My_Educational_Product.md)<br>
[Course settings - Tab Share >](../Course_Settings_Share/index.md)

[To the top of the page ^](#my_course)
