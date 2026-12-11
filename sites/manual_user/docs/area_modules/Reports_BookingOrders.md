# Reports: Booking orders {: #booking_orders_report}

If you want to evaluate bookings or pass them on to your invoicing, you create the Booking orders report in the Course Planner as an Excel file, see [Course Planner: Reports](Course_Planner_Reports/index.md). It contains the booking orders that were created via offers of implementations and lists the following columns for each booking order. It only contains the three customer number columns if the [customer number](../../manual_admin/administration/Modules_Organisations.md#customer_number) is switched on in the Organisations module. [:octicons-tag-16:{ title="from Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736)

The report only contains the columns on course progress and absences if system administrators have selected the corresponding right in the Course Planner module in the tab "Course planner", see [Module Course Planner: Rights](../../manual_admin/administration/Modules_Course_Planner.md#user_overview). The column "Prerequisite" names the right or the setting without which a column is missing.

| Attribute                  | Source                 | Description                                                       | Prerequisite                                                    |
|----------------------------|------------------------|-------------------------------------------------------------------|-----------------------------------------------------------------|
| User data                  | Person                 | According to the configuration in the system administration under `Administration > Customizing > User Properties` |                                                                 |
| Customer number            | Person                 | Customer number of the person                                     | Customer number switched on                                     |
| Membership status          | Person                 | Status in implementation or course (standalone)                   |                                                                 |
| Product	                 | Product                | Title of the product                                              |                                                                 |
| Reference                  | Product                | Reference of the product                                          |                                                                 |
| Org ID (product)           | Product                | Organisation identifier of the product                            |                                                                 |
| Org name (product)         | Product                | Organisation name of the product                                  |                                                                 |
| Implementation             | Implementation         | Title of the implementation                                       |                                                                 |
| Reference                  | Implementation         | Reference of the implementation                                   |                                                                 |
| Implementation type        | Implementation         | Element type of the implementation                                 |                                                                 |
| Implementation status      | Implementation         | Status of the implementation                                      |                                                                 |
| Implementation format	     | Implementation         | Implementation format of the implementation                       |                                                                 |
| Execution from             | Implementation         | Begin date of the execution period of the implementation           |                                                                 |
| Execution to               | Implementation         | End date of the execution period of the implementation            |                                                                 |
| Location	                 | Implementation         | Location of the implementation                                    |                                                                 |
| Booking number	         | Booking order          | Number of the booking order                                       |                                                                 |
| Booking status	         | Booking order          | Status of the booking order, with the same words as in the lists of booking orders, see [Offer types: Status of booking orders](../learningresources/Offer_Types.md#order_status) |                                                                 |
| Offer	                     | Booking order          | Label of the booked offer                                         |                                                                 |
| Offer type	                 | Booking order          | Offer type of the booked offer, for example "Invoice"             |                                                                 |
| Cost center	             | Booking order          | Cost center of the booked offer, managed in the [Payment module Invoice](../../manual_admin/administration/Payment_Invoice.md) |                                                                 |
| Account	                 | Booking order          | Account of the cost center of the booked offer                    |                                                                 |
| PO number	                 | Booking order          | PO number entered during the booking process                      |                                                                 |
| Order comment              | Booking order          | Comment entered during the booking process                        |                                                                 |
| Order date                 | Booking order          | Date of booking order                                             |                                                                 |
| Price	                     | Booking order          | Price at the time of booking                                      |                                                                 |
| Cancellation fee	         | Booking order          | Cancellation fee at the time of booking                           |                                                                 |
| Billing address            | Billing address        | Identifier of the billing address                                 |                                                                 |
| Customer number billing address | Billing address        | Customer number of the billing address                            | Customer number switched on                                     |
| Name / company             | Billing address        | Billing address                                                   |                                                                 |
| Addition / department      | Billing address        | Billing address                                                   |                                                                 |
| Address line 1             | Billing address        | Billing address                                                   |                                                                 |
| Address line 2             | Billing address        | Billing address                                                   |                                                                 |
| Address line 3             | Billing address        | Billing address                                                   |                                                                 |
| Address line 4             | Billing address        | Billing address                                                   |                                                                 |
| P.O. box                   | Billing address        | Billing address                                                   |                                                                 |
| Region                     | Billing address        | Billing address                                                   |                                                                 |
| ZIP                        | Billing address        | Billing address                                                   |                                                                 |
| City                       | Billing address        | Billing address                                                   |                                                                 |
| Country                    | Billing address        | Billing address                                                   |                                                                 |
| Org ID (Billing address)   | Billing address        | Organisation identifier of the billing address                    |                                                                 |
| Org name (Billing address) | Billing address        | Organisation name of the billing address                      |                                                                 |
| Customer number organisation | Billing address        | Customer number of the organisation to which the billing address belongs | Customer number switched on                                     |
| Score                      | Course progress/status | Total score for the implementation/course (standalone)            | :material-checkbox-marked-outline: "View course progress and status" |
| Success status             | Course progress/status | Cumulative status of the implementation or course (standalone)    | :material-checkbox-marked-outline: "View course progress and status" |
| Passed                     | Course progress/status | Number of courses of the implementation with "Passed"             | :material-checkbox-marked-outline: "View course progress and status" |
| Not passed                 | Course progress/status | Number of courses of the implementation with "Not passed"         | :material-checkbox-marked-outline: "View course progress and status" |
| Undefined                  | Course progress/status | Number of courses of the implementation without the assessment "Passed" or "Not passed" | :material-checkbox-marked-outline: "View course progress and status" |
| Progress                   | Course progress/status | Cumulative progress of the implementation or course (standalone) | :material-checkbox-marked-outline: "View course progress and status" |
| Certificate                | Course progress/status | Number of certificates                                             | :material-checkbox-marked-outline: "View course progress and status" |
| Validity of certificate    | Course progress/status | Next certificate expiration date                                  | :material-checkbox-marked-outline: "View course progress and status" |
| First visit                | Course progress/status | Date of the very first visit to a course                          | :material-checkbox-marked-outline: "View course progress and status" |
| Last visit                 | Course progress/status | Date of the very last visit to a course                           | :material-checkbox-marked-outline: "View course progress and status" |
| Units                      | Absence                | Number of units                                                   | :material-checkbox-marked-outline: "View events and absences"   |
| Attended                   | Absence                | Number of "Attended"                                              | :material-checkbox-marked-outline: "View events and absences"   |
| Not excused                | Absence                | Number of "Not excused"                                           | :material-checkbox-marked-outline: "View events and absences"   |
| Authorized                 | Absence                | Number of "Authorized"                                            | :material-checkbox-marked-outline: "View events and absences"   |
| Dispensed                  | Absence                | Number of "Dispensed"                                             | :material-checkbox-marked-outline: "View events and absences"   |


## Further information {: #further_information}

[Course Planner: Reports >](Course_Planner_Reports/index.md)<br>
[Module Organisations >](../../manual_admin/administration/Modules_Organisations.md)<br>
[Module Course Planner >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Offer types >](../learningresources/Offer_Types.md)<br>
[Payment modules: Invoice >](../../manual_admin/administration/Payment_Invoice.md)<br>
[Course Planner: Implementations >](Course_Planner_Implementations/index.md)

[To the top of the page ^](#booking_orders_report)
