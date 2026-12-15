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
2. In the "Report templates" table, click the name of the desired template or the "Generate report" icon in the "Run" column. The dialog with the parameters opens.
3. Choose the date range as described in the section [Choose parameters](#parameters) and click "Run report". [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
4. OpenOlat generates the report as an Excel file (.xlsx) in the background and lists it in the "Export history" section.
5. Click "Download" next to the generated report.

![The button Reports in the group Oversight on the Coaching entry page opens the report templates](../assets/coaching_reports1_v3_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

[To the top of the page ^](#reports)

---

## Choose parameters [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"} {: #parameters}

In the dialog with the parameters, you set the date range the report covers. The label above the three cards names the date the range refers to. "Relative to today" and "Last 4 weeks" are preselected.

| Card | Date range of the report |
|------|--------------------------|
| Relative to today | The last days, weeks or months up to today: "Last 7 days", "Last 4 weeks", "Last 6 months", "Last 12 months" or "Last 24 months". |
| Specific date range | Under "Date range" you choose "Custom" with your own from and to date, "Time period" with one of the time periods set up, for example a semester, or "Fiscal year" with "Current year", "Last year" or "Last 2 years". "Current year" covers the whole running fiscal year, "Last year" the fiscal year before it, "Last 2 years" the two fiscal years before it, without the running one. For a time period and a fiscal year, "From / To" shows the dates the report uses. |
| All time | No restriction of the date range. |

The option "Time period" only appears if the [Time periods module](../../../manual_admin/administration/Modules_Time_Period.md) is switched on and at least one time period is set up.

!!! info "Contact"
    The fiscal year starts on 1 January unless a different start is set up for your OpenOlat instance. The start is part of the server configuration, and a change only takes effect after the next restart. For a change, contact your organisation.

Depending on the template, the date range applies to a different date:

| Template | Label | The date range applies to |
|----------|-------|---------------------------|
| Booking orders | Booking date | the order date of the booking |
| Absences | Date of absence | events that start and end in the date range |
| Certificates | Issued date | the issue date of the certificate |

![A click on a report template opens the dialog with the three cards for the date range; the report shows the parameters in its title, under Info and in the worksheet Additional information](../assets/reports_parameters_v1_en.svg){ class="lightbox" title="From the click to the report · 2026.12.15" }

### Only changes since {: #changed_since}

For the template "Booking orders" you find the field "Only changes since" under "Additional restrictions". With it you get, for example for invoicing, only the bookings that were added or changed since the last export. The report then only contains bookings created, changed or canceled on or after this date. A changed billing address or a change to the user data of the person also counts as a change; the column "Last modified" is decisive, see [Coaching - Reports: Booking orders](../Coaching_Reports_BookingOrders.md#columns). The date must not be in the future.

The filter applies in addition to the date range: a booking only appears if its order date lies in the date range and it was changed since the date. If you need all changes since a date, regardless of when the booking was made, choose the card "All time".

![With Last 4 weeks and Only changes since, only the booking made in the date range and changed afterwards is in the report, an older booking canceled recently only with All time](../assets/reports_parameters_changed_since_v1_en.svg){ class="lightbox" title="Date range and Only changes since · 2026.12.15" }

[To the top of the page ^](#reports)

---

## Report templates {: #templates}

In the "Report templates" table, you choose which report you generate. It shows the name, category, description and type of each template as well as the "Run" column. Use the "Category" filter to narrow down the list. All templates have the type "Dynamic": before the start, you choose the [parameters](#parameters) in the dialog, for example the date range. [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

![The Report templates table with the templates Booking orders, Absences and Certificates of the type Dynamic; a click on the name or on the icon in the Run column opens the dialog with the parameters](../assets/coaching_reports2_v3_en.png){ class="shadow lightbox" title="Reports area in Coaching · 2026.12.15" }

??? note "Looking for a report for a fixed date range?"
    There is one template per category. You choose the date range in the dialog with the parameters. This is how you get these reports:

    | Report | Template | Parameters |
    |--------|----------|------------|
    | Open booking orders - Last 4 weeks | Booking orders | "Relative to today" > "Last 4 weeks" |
    | Open booking orders - Last 12 months | Booking orders | "Relative to today" > "Last 12 months" |
    | Absences - Last 4 weeks | Absences | "Relative to today" > "Last 4 weeks" |
    | Absences - Last 12 months | Absences | "Relative to today" > "Last 12 months" |
    | All certificates | Certificates | "All time" |
    | Certificates issued - last 4 weeks | Certificates | "Relative to today" > "Last 4 weeks" |
    | Certificates issued - last 12 months | Certificates | "Relative to today" > "Last 12 months" |

### Templates of the category Certificates {: #certificate_templates}

| Name | Description |
|------|-------------|
| Certificates | Provides information on the issued certificates. |

The generated Excel file contains the worksheet "Individual courses" and, as the last one, the worksheet "Additional information". If the Course Planner module is active, the worksheet "Products" lies between them. The page [Reports: Certificates](../../area_modules/Reports_Certficates.md) shows the structure of the worksheets.

### Templates of the categories Booking orders and Absences {: #booking_absence_templates}

These templates are shown to line managers and education managers for whose organisation the right "Booking orders report" or "Absence report" is set. System administrators set these rights per organisation in the system administration under `Administration > Modules > Organisations`, see [Module Organisations](../../../manual_admin/administration/Modules_Organisations.md#rights_linemanager).

| Name | Description |
|------|-------------|
| Booking orders | Provides information on the booking orders. |
| Absences | Provides the absences of the participants. |

The booking orders report contains all booking orders, including canceled and paid ones, via offers of implementations, courses and groups. It lists the persons of the organisations in which you are line manager or education manager. It always contains the columns on course progress and absences. The page [Coaching - Reports: Booking orders](../Coaching_Reports_BookingOrders.md) describes the columns and worksheets. [:octicons-tag-16:{ title="from Release 21.2 (OO-10118)" }](https://track.frentix.com/issue/OO-10118)

[To the top of the page ^](#reports)

---

## Export history {: #generated_reports}

The "Export history" section contains the Excel files you have generated. Each file is available for download for 10 days after creation, and OpenOlat shows the remaining days next to the file. With the "Info", "Copy to", "Delete" and "Download" buttons next to the file, you view details, copy the file, delete it or download it. The list only contains reports that you generated yourself. The "Delete my exports" and "Delete all exports" buttons therefore both remove all files of the list at once.

The title of each report names the chosen date range, for example "Booking orders - Last 4 weeks", with "Only changes since" also "changed since" and the date. A click on "Info" opens the metadata of the report. There, the line "Parameters" shows the chosen parameters, for a limited date range with the from and to date. The worksheet "Additional information" of the Excel file also records the date range. [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

![The Export history with three reports whose titles name the chosen date range, for example Booking orders - Last 4 weeks, changed since 12/15/2026, with remaining days and actions](../assets/coaching_reports3_v3_en.png){ class="shadow lightbox" title="Export history in the Reports area · 2026.12.15" }

![The metadata of a report, opened with Info, with the line Parameters, which names the booking date, the date range with dates and Only changes since](../assets/coaching_reports_info_v1_en.png){ class="shadow lightbox" title="Metadata of a report in the Export history · 2026.12.15" }

[To the top of the page ^](#reports)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](../Coaching/Who_Sees_What.md)<br>
[Assign roles >](../../basic_concepts/Assign_Roles.md)<br>
[Module Time periods >](../../../manual_admin/administration/Modules_Time_Period.md)<br>
[Reports: Booking orders >](../Reports_BookingOrders.md)<br>
[Coaching - Reports: Certificates >](../../area_modules/Reports_Certficates.md)<br>
[Module Organisations >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Coaching - Reports: Booking orders >](../Coaching_Reports_BookingOrders.md)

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
