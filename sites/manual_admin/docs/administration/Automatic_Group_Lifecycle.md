# Automatic Group Life Cycle {: #group_lifecycle}

The group life cycle cleans up groups that nobody visits any more: after periods that system administrators define, it inactivates them and then deletes them, automatically or manually. A group passes through five stations: creation, "Active" status, inactivation, deletion and permanent deletion. The last three are the steps of the group life cycle. Accounts and courses each have their own life cycle with a different trigger: the [automatic user lifecycle](Life_cycles_-_Administration/Account_Lifecycle.md) and the [course life cycle](Automatic_Course_Lifecycle.md).

![Five stations of the group life cycle, from creation to permanent deletion](assets/automatic_grouplifecycle_v1_en.png){ class="lightbox" title="Life cycle of a group" }



## Check group status [:octicons-tag-16:{ title="from Release 16.1 (OO-5190)" }](https://track.frentix.com/issue/OO-5190)

Group managers and administrators see which groups will soon be inactivated or deleted under "Groups" in the main navigation. Above their view there are two buttons side by side, the segments "Groups" and "Group management". The active segment is highlighted, a click on the other one switches the view below. The segment "Group management" shows the status of the groups.

![Three status arrows with method and deadline, below them the filters Active, Longer without activity, To inactivate and Within reaction time](assets/automatic_group_lifecycle_groupmanagement_v1_en.png){ class="shadow lightbox" title="Segment Group management in the Groups area · 2026.12.07" }

A click on one of the three arrows lists the groups of the respective status:

* "I. Active groups"
* "II. Inactive groups"
* "III. Deleted groups"

Below the arrows, filters narrow the list down further. For active groups these are:

* "Longer without activity": groups that are due for inactivation within the next 30 days or are already due. If a reaction time is set, the 30 days count up to its start.
* "To inactivate": groups that someone is to inactivate manually. The filter only appears with manual inactivation.
* "Within reaction time": groups whose responsible persons have already been notified. The filter only appears if a reaction time is set.

The reaction time is the configured number of days between the notification and the inactivation. If it is set with manual inactivation, the filter "To inactivate" shows "Start inactivation" in the row of each group. A click on it sends the notification, after that the reaction time runs.

For inactive and deleted groups, "Longer inactive" and "Longer deleted" show in the same way the groups whose next step is due within the next 30 days or is already due.

The additional information in the three arrows describes the configuration set up by the system administrators for this step.


## Configuration

System administrators can configure the progress of the group life cycle in the system administration under:<br>
`Administration > Lifecycles > Groups`

![Menu item Groups under Life cycles highlighted, on the right the three status arrows that summarize the configuration](assets/automatic_group_lifecycle_admin_v1_en.png){ class="shadow lightbox" title="Life cycles menu of the system administration · 2026.12.07" }

The three arrows at the top of the configuration page summarize the settings. Group managers and administrators see the same arrows in the segment "Group management" under "Groups" in the main navigation.

**Example: View for group managers**

![Three status arrows with example values: inactivation after 660 days without visit, deletion after 6 days, permanent deletion after 2 days](assets/automatic_group_lifecycle_example1_v1_en.png){ class="shadow lightbox" title="Segment Group management with example values · 2026.12.07" }

  *  **active:** The group is used and someone has visited it within the set period. In the example it is 660 days without a visit, the default value is 400 days.

  *  **inactive:** The group is inactive. An email is sent (if configured). If nobody reactivates the group, it is deleted after the configured number of days in the "Inactive" status, in the example after 6 days.

  *  **deleted:** In the "Deleted" status, the group can be restored. OpenOlat restores the coaches, participants and links to courses, but not the waiting list or the assignments to learning areas and assessment modes. In the example, the group is permanently deleted after 2 days.

The configuration comprises four sections.

### Configuration automatic methods {: #automatic_methods}

Here you can define groups that are included or explicitly excluded from the automatic methods.

**Options:**

* "Considered groups": "All groups" or "Only groups without linked courses"
* "Explicitly excluded groups": "Externally managed groups"

### Inactivation {: #inactivation}

Upon inactivation, the status of the group is set from "Active" to "Inactive" and members can only access the group in read-only mode. Inactive groups can be fully reactivated. Besides the group managers in the segment "Group management", the coaches of a group also reactivate it themselves: `Groups > "Your group" > Administration > Tab "Group lifecycle" > "Reactivate"`.

**Options:**

* "Inactivation after": Number of days that a group remains in the "Active" status without a visit until it is inactivated
* "Grace period after reactivation": the grace period, i.e. the number of days after a reactivation during which the group life cycle does not inactivate the group again (default value: 30 days)
* "Method": Automatic or manual inactivation, each with or without reaction time
* "Reaction time": Number of days between the notification about the upcoming inactivation and the inactivation
* Notifications about upcoming inactivation
* Notifications about completed inactivation

Reaction time and grace period lie at different points in the process. The reaction time runs before the inactivation: during this time the notified persons can react before OpenOlat inactivates the group. The grace period only starts after a reactivation and protects the group from a renewed inactivation for that long.

### Deletion {: #soft_deletion}

When deleting, all members of the group and the links to courses are removed. All remaining data is retained and can be viewed. The group can be restored.

**Options:**

* "Deletion after": Number of days a group remains in "Inactive" status until it is deleted
* "Method": Automatic or manual deletion, each with or without reaction time
* "Reaction time": Number of days between the notification about the upcoming deletion and the deletion
* Notifications about upcoming deletion
* Notifications about completed deletion

### Permanent deletion {: #permanent_deletion}

Permanent deletion removes the group completely.

**Options:**

* "Permanent deletion after": Number of days a group remains in "Deleted" status until it is permanently deleted
* "Method": Automatic or manual deletion

## Examples of the chronological sequence of a status change

The four examples show the status change automatically or manually, each without and with a reaction time. With a reaction time, a notification is sent at the start of the period; in all cases one is sent at the status change, if configured.

The examples use 720 days until the status change and a reaction time of 10 days. The yellow phase covers the 30 days before the status change or before the start of the reaction time: during this time, depending on the status, the filter "Longer without activity", "Longer inactive" or "Longer deleted" lists the group. The red phase is the time until someone triggers the step by hand. With a manual method with reaction time, the reaction time starts when someone selects "Start inactivation" or "Start deletion".

![Four timelines of a status change, automatic or manual, each without and with a reaction time](assets/automatic_group_lifecycle_example_config_v1_en.svg){ class="lightbox" title="Timelines of a status change · 2026.12.01" }



## Exclusion of a group from the group life cycle [:octicons-tag-16:{ title="from Release 17.1 (OO-5887)" }](https://track.frentix.com/issue/OO-5887)

Group coaches have the option of explicitly excluding their group from the automatic methods. This means that all actions in the group life cycle must be triggered manually. You will find the option under:<br>
`Group > Administration > Group lifecycle`

![Highlighted checkbox Exclude from the automatic methods, below it status, method and inactivation date, Group lifecycle tab](assets/automatic_group_lifecycle_groupcoach_v1_en.png){ class="shadow lightbox" title="Group lifecycle tab of a group · 2026.12.07" }

!!! info "Important"

    If the option is already activated and read-only, the group belongs to a specific group type (externally managed or with included courses), which has already been globally excluded in the system administration under `Administration > Lifecycles > Groups`.



## Who receives the notifications?

As soon as an automatic notification is triggered by the set conditions, OpenOlat checks in this order to whom the notification is sent as an email:

1. If the group has group coaches, all group coaches receive the email.
2. If the group has no group coaches but is included in courses, all owners of these courses receive the email.
3. If neither applies, nobody is notified.


![Decision tree of the notification: group coaches, otherwise owners of the courses, otherwise nobody](assets/automatic_group_lifecycle_mailcascade_v2_en.svg){ class="lightbox" title="Recipients of the notification" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[Automatic User Lifecycle >](Life_cycles_-_Administration/Account_Lifecycle.md)<br>
[Automatic Course Life Cycle >](Automatic_Course_Lifecycle.md)

**Further reading**<br>
[Life cycles: Overview >](Life_cycles_-_Administration/index.md)<br>
[How do I manage life cycles of groups, courses or user accounts? >](../../manual_how-to/lifecycle/lifecycle.md)<br>
[Group management >](../../manual_user/area_modules/Group_Management.md)

[To the top of the page ^](#group_lifecycle)
