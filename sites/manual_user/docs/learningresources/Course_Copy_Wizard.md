# Copy a course with wizard {: #course_copy_wizard}

If you prepare a learning path course for a new run, copy it with the wizard. It guides you step by step through the copy, and you select which course objects the copy takes over.

![Menu item Copy with wizard highlighted, directly above it the menu item Copy](assets/course_copy_with_wizard_v1_de.png){ class="shadow lightbox" title="Administration menu of a course" }

You can find this option in the course under `Course > Administration > Copy with wizard`. It is available to course owners with the role Author, learning resource managers and administrators. Other authors get it if "copy" is checked under "Authors can" in `Course > Administration > Settings > Tab "Share"`.

In the first step "General settings" you choose the copy mode "Automatic" or "Custom". In the copy mode "Custom", you select the course objects the copy takes over and define further settings, for example for member management and individual course elements.

This function is only available for [learning path courses](Learning_path_course/index.md). To copy a conventional course for the next run, use `Course > Administration > Copy`, see [Copy (a course)](Course_Copy.md).


!!! tip "Tip"

    Always create a course copy if you want to repeat a course instead of just removing the people from the member list. This will also remove all entries in the assessment tool and you will receive a completely clean course.

!!! tip "Tip"

    A course copy is also useful as a backup: create it when the course is finished and before the run begins.

!!! tip "Tip"

    You can also start the wizard in the list of the authoring area: click the 3 dots at the end of the course's row and select "Copy with wizard".


## Events and room bookings [:octicons-tag-16:{ title="from Release 16.0 (OO-4416)" }](https://track.frentix.com/issue/OO-4416){:target="_blank"} {: #events_rooms}

!!! info "Contact"

    The default setting for events in the copy mode "Automatic" is part of the server configuration. For a change, contact your organisation.

If you copy a course for the next run, you can copy the events along with it instead of recording them again. The "Events" selection appears if the course has events and you choose the copy mode "Custom" in the "General settings" step. The "Copy options" step then shows it under "Further options" with "Copy", "Customize" and "Don't copy". With "Customize", the "Events" step follows, in which you change the date and location of each event and reassign the teachers.

In the copy mode "Automatic", the default setting of your OpenOlat instance applies; by default, no events are copied. The help at the "Copy mode" field shows which setting applies.

If the ["Rooms" module](../../manual_admin/administration/Modules_Rooms.md) is activated, every copied event also adopts the room bookings of the original event, as far as you can book the rooms yourself. These are active rooms in buildings without an [organisational restriction](../../manual_admin/administration/Modules_Rooms.md#building_org_restriction) and in buildings whose organisational restriction contains an organisation you belong to. If system administrators copy, the copy takes over the active rooms of all buildings. [:octicons-tag-16:{ title="from Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} The period of the room booking follows the copied event. The room booking always adopts the room from the original event, even if you change the "Location" field in the "Events" step. OpenOlat does not check during copying whether the room is still free in the new period. An overlap is shown as a warning in the [room scheduling in the Course Planner](../area_modules/Course_Planner_Rooms.md#warnings). [:octicons-tag-16:{ title="from Release 21.0 (OO-9459)" }](https://track.frentix.com/issue/OO-9459){:target="_blank"}


## Further information {: #further_information}

**Mentioned on this page**<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Copy (a course) >](Course_Copy.md)<br>
[Module Rooms (Administration manual) >](../../manual_admin/administration/Modules_Rooms.md)<br>
[Course Planner: Room management >](../area_modules/Course_Planner_Rooms.md)

**Further reading**<br>
[Save (a course) as template >](Course_Copy_Template.md)<br>
[Events and absences >](Events_and_absences.md)

[To the top of the page ^](#course_copy_wizard)
