# Module Time periods {: #zeitabschnitte}

## Profile

Name | Time periods
---------|----------
Available since | Release 9.0 (OO-623)
Default setting | disabled
Controls | The time period as the execution period of a course, see [Course Settings - Tab Execution](../../manual_user/learningresources/Course_Settings_Execution.md#execution_period); the option "Time period" as the date range of the reports in Coaching and in the Course Planner, see [Coaching - Reports](../../manual_user/area_modules/Coaching_Reports/index.md#parameters) and [Course Planner: Reports](../../manual_user/area_modules/Course_Planner_Reports/index.md#parameters) [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Time periods" module for? {: #purpose}

If you plan courses in semesters, school years or quarters, set up these periods once, centrally, as time periods. Authors then choose a time period as the execution period of their course instead of entering the begin and end one by one, and the course lists can be sorted by the time period.

System administrators switch on the "Time periods" module and set up the time periods there. You find it in the system administration under:<br>
`Administration > Modules > Time periods`

## Time periods help with filtering and sorting [:octicons-tag-16:{ title="from Release 20.3 (OO-9218)" }](https://track.frentix.com/issue/OO-9218){:target="_blank"}

![With the switch Module Time periods on, you add time periods and see in the #Uses column how many learning resources use each one, the tabs All, Relevant, Default and Past restrict the list](assets/Modules_Time_Period_v3_en.png){ class="shadow lightbox" title="Time periods page in the Modules menu · 2026.12.09" }

The "#Uses" column shows how many learning resources use the time period. Use the tabs "All", "Relevant", "Default" and "Past" to restrict the list.

The time periods appear in the course lists as the column "Time period" and can be sorted there, for example in the [Authoring area](../../manual_user/area_modules/Authoring/index.md):

![A click on the column title Time period sorts the courses by time period, and the sort button takes over the same criterion; next to it are the columns Begin and End](assets/Modules_Time_Period_authoring_filter_v2_en.png){ class="shadow lightbox" title="Search form tab in Authoring · 2026.12.09" }


## Switching the module on and off [:octicons-tag-16:{ title="from Release 20.1 (OO-8545)" }](https://track.frentix.com/issue/OO-8545){:target="_blank"} {: #module_switch}

The switch Module "Time periods" decides whether courses can choose a time period as their execution period. If your organisation works without semesters or quarters, switch the module off and still see the begin and end of the courses in all lists.

If the module is switched on:

- This page shows the list of time periods and the button "Add time period".
- For the execution period of a course, the option "Time period" is available, in the [course settings in the "Execution" tab](../../manual_user/learningresources/Course_Settings_Execution.md#execution_period) and when creating a course.
- The course lists offer the columns "Time period" and "Time period desc." under "Customize columns", for example in the ["Courses"](../../manual_user/area_modules/Courses.md) menu, in the Authoring area, in the [catalog](../../manual_user/area_modules/catalog2.0_sort_offers.md#sorting_microsites_button) in the table view and in the Course Planner in the "Content" tab of an implementation.
- In lists that filter by a period, the time periods are available as a period to choose.

If the module is switched off, none of this appears. The columns "Begin" and "End" remain available under "Customize columns" in all course lists, because they show the execution period of the course and do not depend on the module. [:octicons-tag-16:{ title="from Release 20.3.9 / 21.0.3 (OO-9295)" }](https://track.frentix.com/issue/OO-9295){:target="_blank"}

Persons who are currently logged in only see a change of the switch after their next login.

As long as a learning resource uses a time period, the module cannot be switched off. The switch stays on "On", and OpenOlat reports: "The module cannot be switched off as there are resources that use the time periods." The "#Uses" column shows which time periods are in use.


## Create and edit a time period

Click "Add time period" to create a time period. Use the pencil symbol in the row to edit an existing time period.

![Time period field with the mandatory asterisk, Description without one, plus Begin, End and the switch Set as default for courses](assets/Modules_Time_Period_edit_v2_en.png){ class="shadow lightbox" title="Dialog Add time period · 2026.12.09" }

The dialog contains the following fields:

Field | Meaning
---------|----------
Time period | Short label, for example "HS26". Mandatory entry, maximum 64 characters.
Description | Full name, for example "Autumn semester 2026". Optional, maximum 250 characters.
Begin | Start date of the time period.
End | End date of the time period.
Set as default for courses | The time period is preselected when a learning resource is created. There is only ever one default: setting it removes the mark from the previous default.

!!! info "Important"
    The short label in the "Time period" field is the mandatory entry. You may leave the "Description" field empty. Lists that sort by the description place entries without a description at the end.

!!! note "Time period in the course"
    How authors select a time period as the execution period of a course.<br>
    [Execution period in the course >](../../manual_user/learningresources/Course_Settings_Execution.md)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Authoring - Overview >](../../manual_user/area_modules/Authoring/index.md)<br>
[Course Settings - Tab Execution >](../../manual_user/learningresources/Course_Settings_Execution.md)<br>
[Coaching - Reports >](../../manual_user/area_modules/Coaching_Reports/index.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.md)<br>
[Finding courses >](../../manual_user/area_modules/Courses.md)<br>
[Catalog 2.0 - Sorting/order >](../../manual_user/area_modules/catalog2.0_sort_offers.md)

**Further reading**<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Module Catalog >](Modules_Catalog_2.0.md)

[To the top of the page ^](#zeitabschnitte)
