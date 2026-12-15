# Course Planner: Reports [:octicons-tag-16:{ title="from Release 20.3 (OO-9209)" }](https://track.frentix.com/issue/OO-9209) {: #reports}

In the "Reports" area, the Course Planner offers ready-made evaluations of the booking orders for your products and implementations. This gives you an overview of received bookings at a glance, without having to compile the data manually. The generated Excel files are suitable, for example, for handover to external invoicing or for internal evaluation.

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

Under "Report templates" the template "Booking orders" is available. A click on the arrow in the "Run" column opens the parameters of the report. There you choose the period under "Booking date" and create an Excel file with the current data with "Run report".

![Highlighted Run column in the Report templates table of the Reports page, with the arrow that runs the report template in each row](../assets/course_planner_reports2_v2_en.png){ class="shadow lightbox" title="Reports area of the Course Planner · 2026.12.09" }

The Excel files you create are listed in the "Generated reports" area, grouped by month. Each file shows how many more days it is kept. With "Info", "Copy to", "Delete" and "Download" you work with the file.

![Highlighted Generated reports area with the created Excel files grouped by month, each with the remaining days and the actions Info, Copy to, Delete and Download](../assets/course_planner_reports3_v2_en.png){ class="shadow lightbox" title="Reports area of the Course Planner · 2026.12.09" }


!!! note "Note"

    If you have already selected an implementation, you can also create reports there using the same procedure. You can find them there under the [Tab Reports](../../../manual_user/area_modules/Course_Planner_Implementations/Reports.md#tab_reports). The reports then only refer to the selected implementation. Every opened [product](../../../manual_user/area_modules/Course_Planner_Products.md) also contains a "Reports" tab; the reports there only refer to the selected product and its implementations.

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
