# Delete (a course or learning resource) {: #course_delete}

If you no longer need a course or another learning resource, delete it in the "Administration" menu, a course for example under `Course > Administration > Delete`. In the authoring area, "Delete" is also available in the 3-dot menu of the table row.

![Marked menu item "Delete" at the end of the Administration menu of a course](assets/course_delete_v1_en.png){ class="shadow lightbox" title="Administration menu of a course" }

For a course, the "Administration" menu first opens the page "Delete" with the consequences, click the button "Delete" there. A dialog then opens. For the other learning resources and in the authoring area, it opens directly. In the dialog, select the checkbox under "Confirmation" and click "Delete". If the owners are to be informed by e-mail, also select the checkbox under "E-mail notification" beforehand. System administrators can preset this notification. It is then already selected, and only system administrators can deselect it.

The deleted learning resource gets the status "Deleted" (formerly "Trash") and is in the tab "Deleted":<br>
`Authoring > Tab "Deleted"`<br>
The tab is the trash for learning resources: until the final deletion, the learning resource can be [restored from here](#restore). During this time, only the owners as well as learning resource managers and administrators have access.

![Delete, restore, delete permanently: which status a learning resource gets in each case](assets/course_delete_restore_v1_en.svg){ class="shadow lightbox" title="Deleting and restoring a learning resource · 2026.12.23" }

You see the tab "Deleted" in the authoring area if you have the role author, learning resource manager or administrator. If it is missing, contact your administrators to have the learning resource restored.

If required, system administrators set up that OpenOlat finishes and deletes courses automatically after the course end, see [Automatic Course Life Cycle](../../manual_admin/administration/Automatic_Course_Lifecycle.md).


## What deleting removes {: #removed_on_delete}

In the status "Deleted", the learning resource keeps its content and its data. OpenOlat, however, already removes the connections to people and to other areas when the resource is deleted:

* Coaches, participants and persons on the waiting list are removed. The owners remain registered.
* The links to groups and to elements in the [Course Planner](../area_modules/Course_Planner/index.md) are removed.
* The catalog entries that refer to the learning resource are deleted.
* The "Offer for guests" and the [offers](Access_configuration.md#offer) "Without booking" are deleted. The other offers remain.
* Pending memberships, i.e. admissions that are still waiting for a confirmation, are deleted.
* The subscriptions of coaches, participants and persons on the waiting list to this learning resource are deleted. The subscriptions of the owners remain.

!!! warning "Attention"

    "Restore" brings back the learning resource with its content, but not the members, links, catalog entries and offers listed above.


## Restore {: #restore}

If you deleted a learning resource by mistake or need it again, bring it back as owner, learning resource manager or administrator. There are two ways to do this:

* **In the tab "Deleted"**: Select "Restore" in the 3-dot menu of the table row. For several learning resources, select the rows and click the button "Restore" above the table. You stay in the authoring area.
* **In the learning resource**: Select the menu item "Restore" in the "Administration" menu, it appears there in place of "Delete". OpenOlat then closes the learning resource and takes you back to where you opened it, usually the authoring area. [:octicons-tag-16:{ title="from Release 21.2 (OO-9941)" }](https://track.frentix.com/issue/OO-9941)

![Recognize deleted courses by their status and restore or permanently delete them with the buttons or the 3-dot menu](assets/course_delete_restore_tab_v1_en.png){ class="shadow lightbox" title="Tab Deleted in the authoring area, view for administrators · 2026.12.23" }

In both cases you confirm with "Restore", and OpenOlat reports "Entry restored."

A course then has the status "Finished", every other learning resource the status "Preparation". You find the course in the tab "My courses" and every other learning resource in the tab "My entries" if you are an owner there. If the course is to run again, set its status to "Published", for example, and add the members again.

!!! warning "Attention"

    If the automatic course life cycle deleted the course, adjust the end date under [Course Settings - Tab Execution](Course_Settings_Execution.md#execution_period) after restoring it. Otherwise the next run deletes the course again.


## Delete permanently {: #delete_permanently}

Administrators and learning resource managers delete a learning resource for good in the tab "Deleted", with the button "Delete permanently". After that it can no longer be restored.

For a course, OpenOlat first archives the user data, e.g. test results, as an Excel file. The archive is in the [personal files](../personal_menu/File_Hub.md#personal_files) of the person who deletes the course permanently. If the automatic course life cycle deletes the course, it is in the personal files of an administrator.


## Further information {: #further_information}

[User tools: File Hub >](../personal_menu/File_Hub.md)<br>
[Automatic Course Life Cycle >](../../manual_admin/administration/Automatic_Course_Lifecycle.md)<br>
[How do I manage life cycles of groups, courses or user accounts? >](../../manual_how-to/lifecycle/lifecycle.md)

[To the top of the page ^](#course_delete)

