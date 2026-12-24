# Course Planner: Reports [:octicons-tag-16:{ title="from Release 20.3 (OO-9209)" }](https://track.frentix.com/issue/OO-9209) {: #reports}

In the "Reports" area, the Course Planner offers ready-made evaluations of the booking orders for your products and implementations. The generated Excel files are suitable, for example, for handover to external invoicing or for internal evaluation.

You open the area on the entry page of the Course Planner with the button "Reports" in the group "Oversight":<br>
`Course Planner > Reports`

![The Reports button in the group Oversight on the Course Planner entry page opens the report templates](../assets/course_planner_reports1_v4_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }

The following roles can create reports:

- Administrator
- Course planner
- Product owner (for their own products)
- Principal

!!! info "Important"
    The reports each relate to the organisation of the executing person.

Under "Report templates" the template "Booking orders" is available. This is how you generate a report:

1. Open `Course Planner > Reports`.
2. In the "Report templates" table, click the name "Booking orders" or the "Generate report" icon in the "Run" column. The dialog with the parameters opens.
3. Choose the date range as described in the section [Choose parameters](#parameters) and click "Run report". [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
4. OpenOlat generates the report as an Excel file with the current data in the background and lists it in the "Generated reports" area.
5. Click "Download" next to the generated report.

![In the Report templates table, the Run column is highlighted; its icon opens the dialog with the parameters for the template Booking orders](../assets/course_planner_reports2_v2_en.png){ class="shadow lightbox" title="Reports area of the Course Planner · 2026.12.09" }

The Excel files you create are listed in the "Generated reports" area, grouped by month. Each file is available for download for 10 days, and the remaining days are shown next to the file. With "Info", "Copy to", "Delete" and "Download" you work with the file.

--8<-- "sites/manual_user/snippets/reports_title_info.md"

![Highlighted Generated reports area with the created Excel files grouped by month, each with the remaining days and the actions Info, Copy to, Delete and Download](../assets/course_planner_reports3_v2_en.png){ class="shadow lightbox" title="Reports area of the Course Planner · 2026.12.09" }

!!! note "Note"
    If you have already selected an implementation, you can also create reports there using the same procedure. You can find them there under the [Tab Reports](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.md#tab_reports). The reports then only refer to the selected implementation. Every opened [product](../../../manual_user/area_modules/Course_Planner_Products.md) also contains a "Reports" tab; the reports there only refer to the selected product and its implementations.

The reports can also be started via the REST API: by the roles above with their own rights, and by accounts of external systems that system administrators authorize for this purpose. Such an account receives the data of all products and certification programs of the entire system. A report that an external system generates this way is available only to this system; the "Generated reports" area shows the reports that were generated in the user interface. More about it: [Module Course Planner, segment "Reports via REST"](../../../manual_admin/administration/Modules_Course_Planner.md#tab_reports_rest) [:octicons-tag-16:{ title="from Release 21.2 (OO-10065)" }](https://track.frentix.com/issue/OO-10065){:target="_blank"}

[To the top of the page ^](#reports)

---

## Choose parameters [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"} {: #parameters}

In the dialog with the parameters, you set which bookings the report covers. Under "Booking date" you choose, on one of three cards, the date range in which the order date of the bookings lies. "Relative to today" and "Last 4 weeks" are preselected.

--8<-- "sites/manual_user/snippets/reports_period.md"

--8<-- "sites/manual_user/snippets/reports_changed_since.md"

For the content of the column "Last modified", see [Reports: Booking orders](../Reports_BookingOrders.md#columns).

??? note "Looking for a report for a fixed date range?"
    You choose the date range in the template "Booking orders" in the dialog with the parameters. This is how you get these reports:

    | Report | Parameters |
    |--------|------------|
    | All booking orders | "All time" |
    | All booking orders - current fiscal year | "Specific date range" > "Fiscal year" > "Current year" |
    | All booking orders - last fiscal year | "Specific date range" > "Fiscal year" > "Last year" |
    | New booking orders - last 7 days | "Relative to today" > "Last 7 days" |
    | New booking orders - last 4 weeks | "Relative to today" > "Last 4 weeks" |
    | New booking orders - last 12 months | "Relative to today" > "Last 12 months" |

[To the top of the page ^](#reports)

---

## Content of the booking report [:octicons-tag-16:{ title="from Release 20.3.2 (OO-9476)" }](https://track.frentix.com/issue/OO-9476) {: #inhalt_buchungsbericht}

The Booking orders report contains the booking orders of all offer types, in the worksheet "All" and in a separate worksheet per offer type. Which worksheets and columns the file has, what the worksheet "Additional information" records and how the rows are sorted is described on the page [Reports: Booking orders](../Reports_BookingOrders.md#file_structure).

[To the top of the page ^](#reports)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Implementations: Reports >](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.md)<br>
[Course Planner: Products >](../../../manual_user/area_modules/Course_Planner_Products.md)<br>
[Module Course Planner (Administration manual) >](../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Module Time periods (Administration manual) >](../../../manual_admin/administration/Modules_Time_Period.md)<br>
[Reports: Booking orders >](../../../manual_user/area_modules/Reports_BookingOrders.md)

**Further reading**<br>
[How do I create my first OpenOlat course? >](../../../manual_how-to/my_first_course/my_first_course.md)<br>
[Course Planner: Overview >](../../../manual_user/area_modules/Course_Planner/index.md)<br>
[Course Planner: Events >](../../../manual_user/area_modules/Course_Planner_Events.md)<br>
[Course Planner: Certification programs >](../../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)

[To the top of the page ^](#reports)
