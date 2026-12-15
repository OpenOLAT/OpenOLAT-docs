# Coaching - Reports {: #reports}

Do you want to evaluate which of the persons you coach have received a certificate, or get an overview of their absences and booking orders? In the "Reports" area of Coaching, you generate an Excel file from a report template for this purpose. The templates are grouped into categories, such as Certificates, Absences and Booking orders, and you only see the templates you are allowed to run.

## Who can run certificate reports? [:octicons-tag-16:{ title="from Release 20.0 (OO-8371)" }](https://track.frentix.com/issue/OO-8371) {: #access}

The report templates of the category "Certificates" are available to the following roles:

* Coaches of courses
* Coaches of educational products
* Line managers
* Education managers

The report contains the certificate data of the persons you are responsible for in this role.

!!! note "You do not see the Reports button?"
    In Coaching, the "Reports" button is shown to owners and coaches of courses and other learning resources and to master coaches. Line managers, education managers and roles from a user relation only see it with the right "Absence report" or "Booking orders report". Without one of these rights, the button is missing, and with it the way to the templates of the category "Certificates". The section [Who sees which button?](../Coaching/Who_Sees_What.md#visibility) compares all buttons. [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"}<br>
    The page [Coaching - Who sees what?](../Coaching/Who_Sees_What.md#availability) describes when the "Coaching" entry appears in the main menu. The page [Assign roles](../../basic_concepts/Assign_Roles.md) explains how roles are assigned.

[To the top of the page ^](#reports)

---

## How to create an Excel report [:octicons-tag-16:{ title="from Release 20.0 (OO-8368)" }](https://track.frentix.com/issue/OO-8368) {: #create_report}

1. Open `Coaching > Reports` in the main menu. The "Reports" button is in the group "Oversight" of the entry page.
2. In the "Report templates" table, click the "Generate report" icon in the "Run" column of the desired template.
3. OpenOlat generates the report as an Excel file (.xlsx) and lists it in the "Export history" section.
4. Click "Download" next to the generated report.

![The button Reports in the group Oversight on the Coaching entry page opens the report templates](../assets/coaching_reports1_v3_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

[To the top of the page ^](#reports)

---

## Report templates {: #templates}

In the "Report templates" table, you choose which report you generate. It shows the name, category, description and type ("Static" or "Dynamic") of each template as well as the "Run" column. Use the "Category" filter to narrow down the list.

![Marked column Run starts each of the three certificate templates, above it the Category filter.](../assets/coaching_reports2_v2_en.png){ class="shadow lightbox" title="Report templates in the Reports area" }

### Templates of the category Certificates {: #certificate_templates}

| Name | Description |
|------|-------------|
| All certificates | Provides information on all certificates issued. |
| Certificates issued - last 4 weeks | Provides information about all certificates that have been issued in the last 4 weeks. |
| Certificates issued - last 12 months | Provides information about all certificates that have been issued in the last 12 months. |

The generated Excel file contains the worksheet "Individual courses" and, if the Course Planner module is active, an additional worksheet "Products". The page [Reports: Certificates](../../area_modules/Reports_Certficates.md) shows the structure of the worksheets.

### Templates of the categories Booking orders and Absences {: #booking_absence_templates}

These templates are shown to line managers and education managers for whose organisation the right "Booking orders report" or "Absence report" is set. System administrators set these rights per organisation in the system administration under `Administration > Modules > Organisations`, see [Module Organisations](../../../manual_admin/administration/Modules_Organisations.md#rights_linemanager).

| Name | Description |
|------|-------------|
| Open booking orders - Last 4 weeks | Contains the booking orders of the last 4 weeks. |
| Open booking orders - Last 12 months | Contains the booking orders of the last 12 months. |
| Absences - Last 4 weeks | Contains the absences of the last 4 weeks. |
| Absences - Last 12 months | Contains the absences of the last 12 months. |

The booking orders report contains all booking orders, including canceled and paid ones, via offers of implementations, courses and groups. It lists the persons of the organisations in which you are line manager or education manager. It always contains the columns on course progress and absences. The page [Coaching - Reports: Booking orders](../Coaching_Reports_BookingOrders.md) describes the columns and worksheets. [:octicons-tag-16:{ title="from Release 21.2 (OO-10118)" }](https://track.frentix.com/issue/OO-10118)

[To the top of the page ^](#reports)

---

## Export history {: #generated_reports}

The "Export history" section contains the Excel files you have generated. Each file is available for download for 10 days after creation, and OpenOlat shows the remaining days next to the file. With the "Info", "Copy to", "Delete" and "Download" buttons next to the file, you view details, copy the file, delete it or download it. The list only contains reports that you generated yourself. The "Delete my exports" and "Delete all exports" buttons therefore both remove all files of the list at once.

![Marked section Export history shows the generated report with the remaining time 10 more days and the actions Info, Copy to, Delete and Download.](../assets/coaching_reports3_v2_en.png){ class="shadow lightbox" title="Export history in the Reports area" }

[To the top of the page ^](#reports)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](../Coaching/Who_Sees_What.md)<br>
[Assign roles >](../../basic_concepts/Assign_Roles.md)<br>
[Reports: Certificates >](../../area_modules/Reports_Certficates.md)<br>
[Module Organisations >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Reports: Booking orders >](../Reports_BookingOrders.md)

**Further reading**<br>
[Coaching: People >](../Coaching_People/index.md)<br>
[Coaching: Courses >](../../../manual_user/area_modules/Coaching_Courses.md)<br>
[Coaching: Educational products >](../../../manual_user/area_modules/Coaching_Educational_Products.md)<br>
[Coaching: Events / Absences >](../../../manual_user/area_modules/Coaching_Events_Absences.md)<br>
[Coaching: Assessment orders >](../../area_modules/Coaching_Assessment_Orders.md)<br>
[Coaching: Groups >](../../../manual_user/area_modules/Coaching_Groups.md)<br>
[Coaching: Order management >](../../../manual_user/area_modules/Coaching_Order_Management.md)<br>
[Assessment tool >](../../learningresources/Assessment_tool_overview/index.md)

[To the top of the page ^](#reports)
