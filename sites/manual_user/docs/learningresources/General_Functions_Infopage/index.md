# General Functions: Info Page {: #general_functions_info}

## What's the purpose of the info page? [:octicons-tag-16:{ title="from Release 10.0 (OO-984)" }](https://track.frentix.com/issue/OO-984){:target="_blank"} {: #purpose}

Anyone deciding whether a course is the right one finds everything that matters before booking or opening it on the info page: description, events, objectives, teachers and the price. Every learning resource has an info page, and so does every implementation in the Course Planner. OpenOlat generates part of the information itself, the owners of the learning resource enter the rest in the settings. Once the learning resource is published, interested users see the info page, even without a booking and before they enter the learning resource. This is particularly useful if you want to inform the target audience in advance, for example for a course with a fee.

In a course, you open the info page via the link "Info page" in the toolbar, in the course overview and in the catalog via "Learn more". The ways to open it are described under [How do you access the info page?](#access).

![Info page of a course with actions, facts, sections, Get started with booking, events, license, rating and comment](../assets/general_functions_infopage_course_example_v2_en.png){ class="shadow lightbox" title="Info page of a course in the catalog · 2026.12.09" }

[To the top of the page ^](#general_functions_info)

---


## Content of the info page [:octicons-tag-16:{ title="from Release 21.1 (OO-8728)" }](https://track.frentix.com/issue/OO-8728){:target="_blank"} {: #content}

The info page separates two questions into two columns. The left column shows what it is about: header, facts, sections, license and rating. The right column shows what concerns you and what you can do next: cover image, "Get started", "My course" or "My educational product" and events.

The table shows what the info page consists of, from top to bottom. The column "In the image" tells you whether the element can be seen in the image above. The paths refer to the settings of the learning resource: `Course > Administration > Settings`. "Course only" means that other learning resources do not have this setting. An element only appears if it has content.

| Element | In the image | Set as author under | Only with administration |
|---|---|---|---|
| **Header** | | | |
| Reference | yes | Tab "Metadata" | no |
| Type | yes | automatic | no |
| Title | yes | Tab "Metadata" | no |
| Set bookmark | yes | automatic | no |
| [Share](../../basic_concepts/Navigation.md#share): shares the link to the info page, from the catalog and for an implementation the link to the offer [:octicons-tag-16:{ title="from Release 21.1 (OO-9693)" }](https://track.frentix.com/issue/OO-9693){:target="_blank"} | yes | automatic | no |
| [Download as PDF](Download_PDF.md) | yes | automatic | PDF Generator |
| Teaser | yes | Tab "Info" | no |
| Implementation format | yes | course only: Tab "Metadata" | no |
| Subjects | yes | Tab "Metadata" | Taxonomy |
| **Right column** | | | |
| Cover image or teaser movie | yes | Tab "Info" | no |
| [Get started](Get_Started.md) with booking or opening [:octicons-tag-16:{ title="from Release 20.2 (OO-9042)" }](https://track.frentix.com/issue/OO-9042){:target="_blank"} | yes | automatic, offers under Tab "Share" | no |
| [My educational product](My_Educational_Product.md) with [Cancel booking](My_Educational_Product.md#cancel_booking) | no | implementation only: automatic for participants if the offer allows cancellation | no |
| [My course](My_Course.md): progress, status, score, grade, groups and [Leave course](My_Course.md#leave_course), for an implementation of type Single course "Cancel booking" | no | automatic for members; progress, status, score and grade course only | no |
| Events | yes | course only: Tab "Info", "Display on info page" | Events / Absences |
| **Facts** | | | |
| Execution period | yes | course only: Tab "Execution" | no |
| Events | yes | course only: Tab "Info", "Display on info page" | Events / Absences |
| Location | yes | course only: Tab "Execution", field "Location" | no |
| Authors / taught by | yes | Tab "Info" | no |
| Main language | yes | Tab "Info" | no |
| Expenditure of work | yes | Tab "Info" | no |
| Credit points | no | course only: Tab "Info", "Display on info page" | Credit points |
| Certificate | yes | course only: Tab "Info", "Display on info page" | no |
| Participants | no | implementation only | no |
| **Sections** | | | |
| Description | yes | Tab "Info" | no |
| Outline | no | implementation only | no |
| Meet your teachers | yes | course only: Tab "Info", "Display on info page" | no |
| Objectives | yes | course only: Tab "Info", section "Additional information" | no |
| Requirements | yes | course only: Tab "Info", section "Additional information" | no |
| Certification | yes | course only: Tab "Info", section "Additional information" | no |
| Categories | no | Tab "Catalog" | Catalog V1 |
| **Bottom** | | | |
| License | yes | Tab "Metadata" | Licenses |
| Rating | yes | automatic | Rating |
| Comments | yes | automatic | Comment |

Some elements only appear once system administrators have switched on the corresponding module in the system administration. The button "Download as PDF" requires the [PDF Generator](../../../manual_admin/administration/External_Tools_-_Administration/index.md#pdf_generator). System administrators switch on rating and comments in the [Module Learning resource](../../../manual_admin/administration/Modules_Learning_Resource.md), licenses under [Licenses](../../../manual_admin/administration/Licenses.md), subjects in the [Module Taxonomy](../../../manual_admin/administration/Modules_Taxonomy.md). Events require the [Module Events / Absences](../../../manual_admin/administration/Modules_Events_and_Absences.md). System administrators set up credit points in the [e-Assessment Administration](../../../manual_admin/administration/e-Assessment_Credit_Points.md).

The info page does not show technical details such as the ID, the external link and the responsible persons. They are in the window "About this course", see [About this course: Open the window](../Technical_Information_on_Resources_and_Usage.md#open).

!!! note "Note"

    If you, as a participant, can hardly find any information on the info page, the owners of the learning resource have not set up the page further yet. Ask your coaches about it.

On a smartphone or in a browser window narrower than 992 pixels, all boxes are shown in one column, one below the other. The order is fixed: cover image, header, "Get started", "My course" or "My educational product", facts, sections, events, license and rating. From a width of 768 pixels, the cover image is next to the title, as in the following image.

![Info page in a narrow window in one column: title with the cover image next to it, below it Get started and Facts one after the other](../assets/general_functions_infopage_narrow_v2_en.png){ class="shadow lightbox" title="Info page in a narrow window · 2026.12.09" }

[To the top of the page ^](#general_functions_info)

---


## Get started, My course and My educational product {: #get_started_my_course}

The right column of the info page shows what you can do next and how far you have got in the course. OpenOlat fills the boxes itself, depending on your role, the settings of the course and what you have booked: a course or an implementation. If you open the info page inside the course, you are already there: the right column then shows only "My course".

An implementation is the concrete run of an educational offer, with period, location, members and one or more courses. If you book an implementation, you become a member of its courses. An implementation of type Single course consists of exactly one course and is offered like a single course. How implementations are created in the Course Planner is described in [Course Planner: Implementations](../../area_modules/Course_Planner_Implementations/index.md#definition). Under `Courses`, the scope with your implementations is called "Educational products". This scope only exists if system administrators have switched it on, see [Products in "Courses"](../../../manual_admin/administration/Modules_Course_Planner.md#product_in_my_courses).

Each box has a page of its own:

| Box | Purpose |
|---|---|
| [Get started](Get_Started.md) | Takes you into the course or to the booking, with the action that suits your situation. |
| [My course](My_Course.md) | Shows members their own progress in the course, below it the button "Leave course". |
| [My educational product](My_Educational_Product.md) | Shows participants of an implementation the button "Cancel booking". |

The header of the info page also contains the button [Download as PDF](Download_PDF.md). With it, you download the info page as a flyer in PDF format.

You also leave again on the info page. Which way is yours depends on what you booked: you leave a course in the box "My course", you cancel the booking of an implementation in the box "My educational product". The right column shows one of the two boxes, with the button for leaving at its bottom:

| Box | Button at the bottom of the box | If the button is missing |
|---|---|---|
| "My course" | "Leave course", for other learning resources for example "Leave wiki", see [Leave course](My_Course.md#leave_course). If you booked an implementation that is offered like a single course, "Cancel booking" or "Cancel booking for a fee" appears here, see [Cancel a single course](My_Educational_Product.md#cancel_booking_single_course). | If you booked the course as part of an implementation, open its info page: in the catalog or under `Courses > Educational products` via "Learn more". You see what you booked in your [Booking orders](../../personal_menu/Bookings.md). The other reasons are listed under [Leave course](My_Course.md#leave_course); if in doubt, ask your coaches. |
| "My educational product" | "Cancel booking" or "Cancel booking for a fee", see [Cancel booking](My_Educational_Product.md#cancel_booking). | The box only exists if you can cancel. If it is missing, ask your coaches. |

Whether "Leave course" appears is defined by the owners of the course. Whether "Cancel booking" appears is defined for an implementation by the course planners, product owners and element owners in the offer; these roles are described in [Roles and rights in the Course Planner](../../area_modules/Course_Planner/index.md#roles_rights).

[To the top of the page ^](#general_functions_info)

---


## How do you access the info page? {: #access}

### Access the info page via the course overview {: #access_course_overview}

In your course overview, you open the info page of a course with "Learn more" next to the button "Open":<br>
`Courses > Learn more`

If the course belongs to an implementation that is offered like a single course, "Learn more" opens the info page of the implementation.

![Courses in the main navigation and the link Learn more next to the Open button of a course highlighted](../assets/general_functions_infopage_access_courses_v1_en.png){ class="shadow lightbox" title="Course overview Courses in the tab Active · 2026.10.20" }


[To the top of the page ^](#general_functions_info)

---


### Access the info page in the catalog {: #access_catalog}

In the tile view of the catalog, you open the info page with "Learn more" at the bottom right or with a click on the image.

![Catalog in the main navigation, the image of a course and the link Learn more at the bottom right next to the Book button highlighted](../assets/general_functions_infopage_access_catalog_tile_v1_en.png){ class="shadow lightbox" title="Tile of a course in the catalog · 2026.10.20" }

In the list view, click the link "Learn more" or the title of the learning resource.

![Title of a course and link Learn more in the column of the same name highlighted](../assets/general_functions_infopage_access_catalog_list_v1_en.png){ class="shadow lightbox" title="List view of the catalog · 2026.10.20" }

[To the top of the page ^](#general_functions_info)

---


### Access the info page within a course {: #access_within_a_course}

If you have opened a course, select the link "Info page" with the info icon in the toolbar. You reach the same page in any other opened learning resource via the toolbar. If the course belongs to an implementation that is offered like a single course, the link opens the info page of the implementation.

![Link Info page with info icon highlighted as the first tool, next to it Learning path, Events and Course search](../assets/general_functions_infopage_access_toolbar_v2_en.png){ class="shadow lightbox" title="Toolbar of an opened course · 2026.09.29" }

[To the top of the page ^](#general_functions_info)

---


### Access the info page of other learning resources {: #access_other_learning_resources}

You open the info page of other learning resources in the same way as the info page of courses. In the authoring area, no link leads directly to the info page: open the learning resource and select "Info page" in the toolbar there.

The details on usage, for example in which courses the learning resource is embedded, are not on the info page, but in the window named after the type of the learning resource, for example "About this test", see [Information on usage](../Technical_Information_on_Resources_and_Usage.md#usage).

[To the top of the page ^](#general_functions_info)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Navigation >](../../basic_concepts/Navigation.md)<br>
[External Tools: Overview >](../../../manual_admin/administration/External_Tools_-_Administration/index.md)<br>
[Module Learning resource >](../../../manual_admin/administration/Modules_Learning_Resource.md)<br>
[Licenses >](../../../manual_admin/administration/Licenses.md)<br>
[Module Taxonomy >](../../../manual_admin/administration/Modules_Taxonomy.md)<br>
[Module Events / Absences >](../../../manual_admin/administration/Modules_Events_and_Absences.md)<br>
[e-Assessment Administration: Credit points >](../../../manual_admin/administration/e-Assessment_Credit_Points.md)<br>
[About this course: Technical information and usage >](../Technical_Information_on_Resources_and_Usage.md)<br>
[Course Planner: Implementations >](../../area_modules/Course_Planner_Implementations/index.md)<br>
[Module Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.md)<br>
[User tools: Booking orders >](../../personal_menu/Bookings.md)<br>
[Course Planner: Overview >](../../area_modules/Course_Planner/index.md)

**Further reading**<br>
[Info page: Get started >](Get_Started.md)<br>
[Info page: My course >](My_Course.md)<br>
[Info page: My educational product >](My_Educational_Product.md)<br>
[Info page: Download as PDF >](Download_PDF.md)<br>
[Course Settings >](../Course_Settings/index.md)<br>
[Course settings - Tab Share >](../Course_Settings_Share/index.md)

[To the top of the page ^](#general_functions_info)
