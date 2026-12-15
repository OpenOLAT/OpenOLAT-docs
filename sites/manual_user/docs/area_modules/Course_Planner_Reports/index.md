# Course Planner: Reports [:octicons-tag-16:{ title="from Release 20.3 (OO-9209)" }](https://track.frentix.com/issue/OO-9209) {: #reports}

In the "Reports" area, the Course Planner offers ready-made evaluations of the booking orders for your products and implementations. The generated Excel files are suitable, for example, for handover to external invoicing or for internal evaluation.

You open the area on the entry page of the Course Planner with the button "Reports" in the group "Oversight":<br>
`Course Planner > Reports`

The following roles can create reports:

- Administrator
- Course planner
- Product owner (for their own products)
- Principal

!!! info "Important"
    The reports each relate to the organisation of the executing person and are therefore not cross-organisational.

![The Reports button in the group Oversight on the Course Planner entry page opens the report templates](../assets/course_planner_reports1_v4_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }

Under "Report templates" the template "Booking orders" is available. This is how you generate a report:

1. Open `Course Planner > Reports`.
2. In the "Report templates" table, click the name "Booking orders" or the "Generate report" icon in the "Run" column. The dialog with the parameters opens.
3. Choose the date range as described in the section [Choose parameters](#parameters) and click "Run report". [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
4. OpenOlat generates the report as an Excel file with the current data in the background and lists it in the "Generated reports" area.
5. Click "Download" next to the generated report.

![In the Report templates table, the Run column is highlighted; its icon opens the dialog with the parameters for the template Booking orders](../assets/course_planner_reports2_v2_en.png){ class="shadow lightbox" title="Reports area of the Course Planner · 2026.12.09" }

The Excel files you create are listed in the "Generated reports" area, grouped by month. Each file is available for download for 10 days, and the remaining days are shown next to the file. With "Info", "Copy to", "Delete" and "Download" you work with the file. The title of each report names the chosen date range, for example "Booking orders - Last 4 weeks", with "Only changes since" also "changed since" and the date. A click on "Info" opens the metadata of the report. There, the line "Parameters" shows the chosen parameters, for a limited date range with the from and to date. The worksheet "Additional information" of the Excel file also records the date range. [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

![Highlighted Generated reports area with the created Excel files grouped by month, each with the remaining days and the actions Info, Copy to, Delete and Download](../assets/course_planner_reports3_v2_en.png){ class="shadow lightbox" title="Reports area of the Course Planner · 2026.12.09" }

!!! note "Note"
    If you have already selected an implementation, you can also create reports there using the same procedure. You can find them there under the [Tab Reports](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.md#tab_reports). The reports then only refer to the selected implementation. Every opened [product](../../../manual_user/area_modules/Course_Planner_Products.md) also contains a "Reports" tab; the reports there only refer to the selected product and its implementations.

[To the top of the page ^](#reports)

---

## Choose parameters [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"} {: #parameters}

In the dialog with the parameters, you set which bookings the report covers. Under "Booking date" you choose the date range in which the order date of the bookings lies. "Relative to today" and "Last 4 weeks" are preselected.

| Card | Date range of the report |
|------|--------------------------|
| Relative to today | The last days, weeks or months up to today: "Last 7 days", "Last 4 weeks", "Last 6 months", "Last 12 months" or "Last 24 months". |
| Specific date range | Under "Date range" you choose "Custom" with your own from and to date, "Time period" with one of the time periods set up, for example a semester, or "Fiscal year" with "Current year", "Last year" or "Last 2 years". "Current year" covers the whole running fiscal year, "Last year" the fiscal year before it, "Last 2 years" the two fiscal years before it, without the running one. For a time period and a fiscal year, "From / To" shows the dates the report uses. |
| All time | All bookings, regardless of booking date. |

The option "Time period" only appears if the [Time periods module](../../../manual_admin/administration/Modules_Time_Period.md) is switched on and at least one time period is set up.

!!! info "Contact"
    The fiscal year starts on 1 January unless a different start is set up for your OpenOlat instance. The start is part of the server configuration, and a change only takes effect after the next restart. For a change, contact your organisation.

![A click on a report template opens the dialog with the three cards for the date range; the report shows the parameters in its title, under Info and in the worksheet Additional information](../assets/reports_parameters_v1_en.svg){ class="lightbox" title="From the click to the report · 2026.12.15" }

Under "Additional restrictions" you choose a date in "Only changes since". With it you get, for example for invoicing, only the bookings that were added or changed since the last export. The report then only contains bookings created, changed or canceled on or after this date. A changed billing address or a change to the user data of the person also counts as a change; the column "Last modified" is decisive, see [Reports: Booking orders](../Reports_BookingOrders.md#columns). The date must not be in the future.

![The dialog with the parameters of the bookings report: Specific date range with Fiscal year is chosen, below it Additional restrictions with the field Only changes since](../assets/course_planner_reports_parameters_v1_en.png){ class="shadow lightbox" title="Dialog with the parameters of the bookings report · 2026.12.15" }

The filter "Only changes since" applies in addition to the date range: a booking only appears if its order date lies in the date range and it was changed since the date. If you need all changes since a date, regardless of when the booking was made, choose the card "All time".

![With Last 4 weeks and Only changes since, only the booking made in the date range and changed afterwards is in the report, an older booking canceled recently only with All time](../assets/reports_parameters_changed_since_v1_en.svg){ class="lightbox" title="Date range and Only changes since · 2026.12.15" }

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

The Booking orders report contains the booking orders of all offer types. The generated Excel export is organised into several worksheets:

- Worksheet "All": all bookings of the selected period, regardless of the offer type.
- One additional worksheet per offer type in a fixed order, for example "Invoice", "Access code", "Freely available".
- Finally the worksheet "Additional information": where the file comes from, who exported it when and which date range was selected. [:octicons-tag-16:{ title="from Release 21.2 (OO-10118)" }](https://track.frentix.com/issue/OO-10118)

Fields that only apply to certain offer types (for example the billing address for invoice bookings) remain empty for bookings of other offer types.

The page [Reports: Booking orders](../../area_modules/Reports_BookingOrders.md) shows the columns, the order of the worksheets and the sorting of the rows.


[To the top of the page ^](#reports)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Implementations: Reports >](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.md)<br>
[Course Planner: Products >](../../../manual_user/area_modules/Course_Planner_Products.md)<br>
[Module Time periods (Administration manual) >](../../../manual_admin/administration/Modules_Time_Period.md)<br>
[Reports: Booking orders >](../../../manual_user/area_modules/Reports_BookingOrders.md)

**Further reading**<br>
[How do I create my first OpenOlat course? >](../../../manual_how-to/my_first_course/my_first_course.md)<br>
[Course Planner: Overview >](../../../manual_user/area_modules/Course_Planner/index.md)<br>
[Course Planner: Events >](../../../manual_user/area_modules/Course_Planner_Events.md)<br>
[Course Planner: Certification programs >](../../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)<br>
[Module Course Planner (Administration manual) >](../../../manual_admin/administration/Modules_Course_Planner.md)

[To the top of the page ^](#reports)
