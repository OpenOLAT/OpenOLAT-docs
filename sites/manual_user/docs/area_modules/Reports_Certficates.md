# Coaching - Reports: Certificates {: #certificate_reports}

This page describes the structure of the Excel files generated with the [report template "Certificates"](../area_modules/Coaching_Reports/index.md). Each file contains the worksheet "Individual courses" and, as the last one, the worksheet "Additional information" with the chosen date range. If the Course Planner module is active, the worksheet "Products" lies between them. The file contains the certificates whose issue date lies in the chosen date range. [:octicons-tag-16:{ title="from Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

## Worksheet "Individual courses" [:octicons-tag-16:{ title="from Release 20.0 (OO-8371)" }](https://track.frentix.com/issue/OO-8371) {: #individual_courses}

| Column                | Source      | Description                                |
|-----------------------|-------------|---------------------------------------------|
| Certificate ID        | Certificate | Unique number of the certificate           |
| Course                | Course      | Title of the course                        |
| Reference             | Course      | Reference of the course                    |
| User data             | Person      | Configurable in the system administration under `Administration > Customizing > User Properties`, context "Certificates report"; by default last name, first name and e-mail address |
| Initial course launch | Course      | Date of the first visit to the course      |
| Success status        | Course      | "Passed", "Not passed" or "Undefined"      |
| Issued on             | Certificate | Date of issue of the certificate           |
| Valid until           | Certificate | Expiry date of the certificate; empty if no validity period is configured |

## Worksheet "Products" [:octicons-tag-16:{ title="from Release 20.0 (OO-8371)" }](https://track.frentix.com/issue/OO-8371) {: #products}

The worksheet "Products" lists the certificates of courses that are assigned to an element in the Course Planner. In addition to all columns of the worksheet "Individual courses", it contains the following columns at the beginning of each row:

| Column    | Source         | Description                     |
|-----------|----------------|---------------------------------|
| Element   | Course Planner | Title of the element            |
| Reference | Course Planner | Reference of the element |
| Element type | Course Planner | Title of the element type    |

If a course is assigned to several elements, the values in the cell are listed separated by a vertical bar.

[To the top of the page ^](#certificate_reports)

---

## Further information {: #further_information}

[Coaching - Reports >](../area_modules/Coaching_Reports/index.md)

[To the top of the page ^](#certificate_reports)
