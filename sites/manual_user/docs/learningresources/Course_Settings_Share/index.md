# Course settings - Tab Share {: #tab_share}

!!! info "Sections in the Share tab"

    * **[Usage](#section_usage)**: where the members of the course come from.
    * **[Share](#section_share)**: who uses and manages the course, with access for participants, direct link, leaving, administrative access, rights for authors and external **OER catalogues**.
    * **[Offer](#section_offer)**: how participants book the course and how it appears in **catalog 2.0**.
    * **[LTI 1.3 access configuration](#section_LTI)**: how **another LMS** calls up the course.
    * **[Share overview](#section_share_overview)**: who has access to the course, counted by **role**.

    Which sections a course shows depends on its usage, see [Which sections appear?](#sections_by_usage)

In the Share tab, you define who uses your course and who manages it: where the members come from, whether participants book the course themselves and which organisations have administrative access to it. You open the tab under `Course > Administration > Settings > Tab "Share"`. The "Settings" menu is available to owners of the course, learning resource managers and administrators, and also to persons with the "Course editor" right.

![Via the Administration tool menu and the Settings entry you reach the settings tabs, among them the Share tab](../assets/course_settings_share_entry_v2_en.png){ class="shadow lightbox" title="Administration menu of a course · 2026.11.12" }

---

## Which sections appear? {: #sections_by_usage}

The Share tab does not look the same for every course. What matters is the usage set in the [Usage section](#section_usage). A standalone course controls access, booking and leaving on its own and therefore shows all sections. For a course in the Course Planner, the Course Planner takes over these tasks, and the corresponding settings are dropped from the course. A template has no participants, so everything that concerns participant access is dropped there.

| Section or setting | Standalone | Use in Course Planner | Template |
|---|---|---|---|
| Usage | yes | yes | yes |
| Share: Access for participants | yes | no | no |
| Share: Direct link | yes | no | yes |
| Share: Participants can leave | yes | no | no |
| Share: Administrative access | yes | yes | yes |
| Share: Authors can | yes | no | yes, without "embed in groups" |
| Share: External OER catalogues and search engines | yes | no | no |
| Offer | yes | no | no |
| LTI 1.3 access configuration | yes | no | no |
| Share overview | yes | yes | yes |

For a course in the Course Planner, only the administrative access therefore remains in the Share section. Membership, booking and cancellation are handled in the implementation in the Course Planner. The share overview is shorter too: among the members, it counts only the owners, because the course itself manages no coaches and no participants.

![With Use in Course Planner only the administrative access remains in the Share section, and the share overview counts only the owners as members](../assets/course_settings_share_cpl_v4_en.png){ class="shadow lightbox" title="Share tab of a course in the Course Planner · 2026.12.22" }

!!! info "Important"

    Four sections and settings additionally depend on modules that system administrators switch on:

    - OpenOlat shows the External OER catalogues and search engines section as soon as the OAI-PMH interface is switched on in the module "SEO / OAI-PMH metadata".
    - The administrative access appears as soon as the Organisations module is activated.
    - OpenOlat offers the usage "Use in Course Planner" as soon as the Course Planner module is activated.
    - OpenOlat shows the LTI 1.3 access configuration section as soon as the module "LTI 1.3" is switched on. Administrators then always see the section. Course owners see it if the system administration has chosen the option "Activate for all courses" under "Owner with author role can add deployment": `Administration > External tools > LTI > Tab "Configuration"`. If "Must be activated per course" is chosen there, administrators or learning resource managers switch on the option "Activate 'LTI 1.3' release for course owners with author role" in the course: `Course > Administration > Settings > Tab "Options"`.

The descriptions of the following sections assume the usage "Standalone".

[To the top of the page ^](#tab_share)

---

## Section Usage [:octicons-tag-16:{ title="from Release 18.2.0 (OO-7277)" }](https://track.frentix.com/issue/OO-7277) [:octicons-tag-16:{ title="from Release 21.1.0 (OO-9805)" }](https://track.frentix.com/issue/OO-9805){:target="_blank"} {: #section_usage}

The usage defines where the members of a learning resource come from: from its own member management, from the Course Planner or from the place where it is embedded. New courses are standalone as long as the Course Planner module is not activated.

![Usage Standalone with the Change link](../assets/course_settings_share_usage1_v1_en.png){ class="shadow lightbox" title="Usage section in the Share tab · 2026.10.09" }

**Standalone**<br>
Standalone learning resources have their own member management. To add new members, open `Course > Administration > Member management`.<br>
Participants get access via "Private", for example when course owners enter them as members, or via "Bookable and open offers", for instance with an access code or via an offer in the catalog.

**Use in Course Planner**<br>
If the course is integrated into a product of the Course Planner, the Course Planner assigns and manages the memberships. The course is then offered via an implementation of the product: the concrete run with period, members and one or more courses. The course then does not require a second, standalone member management.

**Template**<br>
The Course Planner also manages these courses, they have no standalone member management. Unlike with "Use in Course Planner", the course is a template: from it, OpenOlat creates the course of an implementation only at a specific point in time (instantiation).

**Embedding**<br>
This usage exists only for learning resources that are not courses, for example a test or a form. The learning resource is reusable and has no standalone member management: it is embedded elsewhere, for instance in a course element, and the members come from there. More on this under [Provide for the usage of a learning resource](../General_Functions_Concept.md#usage).

Clicking "Change" opens the "Change usage" dialog. It shows the current usage at the top under "Current usage" and below it, under "Change usage to", the usages you can switch to. The current usage is therefore not in the selection. The help icon next to "Change usage to" shows a help text when you hover over it and opens this section of the manual when you click it.

Except for "Standalone", a course does not manage its members itself. OpenOlat therefore blocks a switch as soon as the course does not meet a precondition. A blocked usage appears in the dialog but cannot be selected. The dialog names the reasons above the selection, under the sentence "Due to the following preconditions, certain options are not available:":

- **No members except owners:** The course has coaches or participants. Blocks the switch to "Use in Course Planner" and to "Template".
- **No groups that are also referenced by other courses:** A group of the course is also embedded in another course. Blocks the switch to "Use in Course Planner" and to "Template".
- **"Access for participants" must be set to "Private":** In the Share section, "Bookable and open offers" is selected. Blocks the switch to "Use in Course Planner" and to "Template".
- **Not used by the Course Planner:** The course or the template is assigned to an implementation. Blocks every switch except the one from "Standalone" to "Use in Course Planner". A standalone course that is assigned to an implementation comes from an older setup.

![Above the selection the dialog states why a switch is blocked, here because the course has coaches and participants; both usages therefore cannot be selected](../assets/course_settings_share_usage2_v3_en.png){ class="shadow lightbox" title="Change usage dialog for a course with members · 2026.10.09" }

If a course already has members, a copy is the simplest way into the Course Planner: it is created without coaches and participants and can be switched. The steps are described here:<br>
[If the usage cannot be changed >](../../../manual_how-to/course_planner_courses/course_planner_courses.md#embedding_locked)

!!! tip "Tip"

    When creating new courses, pay attention to the default usage setting. System administrators set the usage for new courses in the system administration, in the field "Usage for new courses" under:<br>
    `Administration > Modules > Course Planner > Tab "Settings"`

[To the top of the page ^](#tab_share)

---

## Section Share {: #section_share}

![Standalone course: access Bookable and open offers, direct link with buttons for copying and for the QR code, leaving At any time, administrative access, rights for authors](../assets/course_settings_share_share_v5_en.png){ class="shadow lightbox" title="Share section in the Share tab · 2026.11.09" }

#### Access for participants {: #section_share_access}

With "Private", course owners or persons with the right to manage members add the participants, under `Course > Administration > Member management`. This is like a personal invitation to the course.<br>
With "Bookable and open offers", the participants book the course themselves, depending on the offer with an access code. A booking via an offer in the catalog also requires this option.

#### Direct link {: #section_share_direct_link}

With the direct link, persons open the course directly without searching for it. If the person is not registered in OpenOlat or not logged in, the login screen appears first. If the person is not yet a member of the course, the direct link shows the info page of the course with the bookable offers, for an offer "Freely available" with the button "Book".<br>
With "Copy to clipboard", you take the direct link into an e-mail or onto a web page. With "Show QR code", you show it as a QR code, for example on a notice, and with "Download PNG" you save the QR code as an image. More on this is described under [Copy links and pass them on as a QR code](../../basic_concepts/Navigation.md#url_field). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

#### Participants can leave [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9272)" }](https://track.frentix.com/issue/OO-9272) {: #section_share_leave}

**At any time**: If participants wish to terminate their membership in the course themselves, they can do so at any time.<br>
**After course end date or status "Finished"**: Participants can only leave once the execution period has ended or the course has the status "Finished". If no execution period is set in the ["Execution" tab](../Course_Settings_Execution.md#execution_period), they can only leave with the status "Finished".<br>
**Never**: Participants cannot leave by themselves. This option suits a course whose attendance is compulsory.

!!! info "Important"

    This setting exists only for courses with the usage "Standalone". If the Course Planner manages the course instead (usage "Use in Course Planner"), it does not appear in the Share tab, and the "Leave course" function is not available to the participants. If participants have booked an implementation in the catalog, they cancel the whole booking with all courses themselves, with the button "Cancel booking" on the info page of the implementation: `Catalog > "Your offer" > Learn more`. Depending on the implementation, it is in the box "My educational product" or, for an implementation of type Single course (an implementation with exactly one course), in the box "My course", see [Cancel booking](../General_Functions_Infopage/My_Educational_Product.md#cancel_booking). If a cancellation fee applies, the button is called "Cancel booking for a fee", and the confirmation dialog states the amount. The button appears only if the offer allows cancellation; whether only until the day before the start of the implementation or at any time depends on the offer type and its setting, see [Cancellation](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation). If the button does not appear, course planners, administrators and product owners cancel the booking, see [Cancel the booking of another person](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation_management). [:octicons-tag-16:{ title="from Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397)

#### Administrative access {: #section_share_admin_access}

With the administrative access, you assign the course to one or more organisations. This determines who besides the members (owners, coaches and participants) can access the course: persons who have one of the following roles in these organisations. Because these roles exist per organisation, for example learning resource manager of a department, you determine here which organisations have administrative access to your course. Per role:<br>
**Administrators and learning resource managers** have full access and find the course in Authoring.<br>
**Principals** read content and assessment data and also find the course in Authoring.<br>
**Course planners** read the content and use the course in the Course Planner.<br>
**Authors** of these organisations see the course from the status "Review" if you grant them at least one right under "Authors can".<br>
You can select the organisations in which you have the role author, learning resource manager or administrator. The field "Administrative access" is mandatory and only appears if the Organisations module is activated. The roles are described on the page [Roles and Rights](../../basic_concepts/Roles/index.md#org).<br>
You can see how many people have administrative access in the [share overview >](#section_share_overview)

#### Authors can {: #section_share_authors}

Allow here what other authors may do with your course: "embed in groups", "copy" and "export content". For learning resources other than courses, the first option is called "embed". Below the options, OpenOlat shows how many authors the organisations of the administrative access have and which right they receive with your selection. Without a checkbox selected it shows, for example, "29 authors (Right: no access)", with "copy" "29 authors (Right: read content, copy)".

#### External OER catalogues and search engines {: #section_share_oer}

To let external OER catalogues and search engines find your course, select the checkbox "Allow indexing of metadata": `Course > Administration > Settings > Tab "Share"`. OpenOlat then passes the metadata of the course on to portals and catalogues outside OpenOlat via OAI-PMH. (OER = Open Educational Resources)<br>
This requires the OAI-PMH interface, which system administrators switch on in the system administration in the module "SEO / OAI-PMH metadata". OpenOlat only passes the course on once it has the status "Published". If system administrators require specific licences, the course must also carry one of them. If the course is not published or lacks the required licence, a warning below the checkbox names the reason.<br>
Find out more about OER here:<br>
How-to: [Release courses for indexing >](../../../manual_how-to/oai_pmh/oai_pmh.md#how-do-i-see-in-the-authoring-area-which-courseslearning-resources-are-enabled-for-indexing)<br>
Admin Manual: [Module SEO / OAI-PMH metadata >](../../../manual_admin/administration/Modules_OAI.md)

[To the top of the page ^](#tab_share)

---

## Section Offer [:octicons-tag-16:{ title="from Release 17.0.0 (OO-6141)" }](https://track.frentix.com/issue/OO-6141) {: #section_offer}

In catalog 2.0, a course appears via its offers. This section thus takes over the task that the ["Catalog" tab](../Course_Settings_Catalog.md) has in catalog 1.0: there you add the course to categories of the catalog. If the same course is to be bookable under different conditions, you create several offers, for example free of charge for a specific target group and subject to a fee for others.

You create offers as soon as the option "Bookable and open offers" is selected further up in the same tab, in the [Share section](#section_share_access) under "Access for participants", and saved. If you switch there from "Private" to this option and click "Save", OpenOlat opens the "Add offer" dialog right away. As long as "Private" is selected, the section shows only the heading "Offer", the inactive button "Add offer" and a note that access is set to "private".

![As long as access for participants is set to Private, the Add offer button is inactive, and the section states the reason](../assets/course_settings_share_offer_v2_en.png){ class="shadow lightbox" title="Offer section in the Share tab · 2026.10.09" }

With "Bookable and open offers", the section shows the overview first and below it the offers of the course, to which you add further ones.

**Overview**<br>
The overview shows the configuration per catalog. The row "Internal catalog" applies to users signed in to OpenOlat. The row "External catalog" applies to the web catalog, which can be reached without signing in; it appears only if the web catalog is switched on. For each catalog, "Bookable" appears as soon as at least one offer published there is bookable, otherwise "Not available".

The overview row "Offered in subjects" lists the subjects from the "Metadata" tab, by which the catalog groups and filters the offers; the link "Open metadata" leads there. In the "Access" row, the link "Links" opens the addresses of the course in the internal and external catalog.

If your OpenOlat instance still works with the older catalog 1.0, the overview lists under "Catalog" the categories in which the course is entered, instead of the subjects. If no catalog is switched on at all, the overview is missing. How participants book the course in that case is described in [Info page: Get started](../General_Functions_Infopage/Get_Started.md#get_started). If sorting by priority is switched on, the "Settings" section follows below the overview with the [catalog priority when sorting](../../area_modules/catalog2.0_sort_offers.md#sorting_microsites_define_priority): the priority determines how high up the offer appears in the catalog. System administrators switch on the web catalog (switch "Web catalog") and sorting by priority in the system administration: `Administration > Modules > Catalog > Tab "Settings"`.

**Add, edit and delete offers**<br>
You create a new offer with the button "Add offer". It opens the "Add offer" dialog, in which you choose the offer type, for example "Freely available" or "Access code". With the arrow next to the button, you choose the offer type directly from a list, without this dialog. In both cases, the dialog of the chosen offer type opens next, in which you configure the offer. If the course has no offer yet, "No offer created yet" appears below the button, and below it the offer types are also available as separate buttons. A click on one of them opens the dialog of that offer type right away.

Below the button, each offer stands in a box of its own. Its title names the offer type and, if assigned in the dialog, the "Internal label". The box lists the catalog under "Published in", the organisations under "Released for" and, under "Available if", in which status of the course and, if defined, in which period the offer applies. At the top right of the box is the status of the offer itself, not that of the course, for example "Bookable", "Planned" or "Finished". With the buttons "Edit offer" and "Delete offer" at the bottom of the box, you change or remove the offer.

![Overview with External catalog Not available and Internal catalog Bookable, below it the Add offer button above the offer Freely available](../assets/course_settings_share_offer_bookable_v1_en.png){ class="shadow lightbox" title="Offer section of a bookable course in the Share tab · 2026.11.12" }

Once "Bookable and open offers" is saved, you reach the button "Add offer" like this:<br>
`Course > Administration > Settings > Tab "Share" > Section "Offer" > Button "Add offer"`

Participants end a booking via an offer of the course by leaving the course. Whether and when they may do so, you define further up under [Participants can leave](#section_share_leave). A booking can only be cancelled for an offer of an implementation in the Course Planner, see [Cancellation](../../basic_concepts/Offer_Concepts/Offer_Cancellation.md#offer_cancellation).

You can find more information about offers and the catalog here:<br>
[Catalog >](../../area_modules/catalog2.0/index.md)<br>
[Offer concepts: Offer types >](../../basic_concepts/Offer_Concepts/Offer_Create.md#offer_types)<br>
[Create offers >](../../area_modules/catalog2.0_angebote.md)<br>
[Offering implementations in the catalog >](../../area_modules/Course_Planner_Implementations/Catalog.md#tab_catalog)

[To the top of the page ^](#tab_share)

---

## Section LTI 1.3 access configuration [:octicons-tag-16:{ title="from Release 18.2.3 (OO-7664)" }](https://track.frentix.com/issue/OO-7664) {: #section_LTI}

If another LMS is to call up your OpenOlat course, you release it via LTI 1.3. For this, you set up a so-called deployment in this section. It defines the security measures and permissions for the external access.

You can find more information about sharing a course via LTI here:<br>
[Configure LTI access to a course >](../LTI_Share_courses.md)

[To the top of the page ^](#tab_share)

---

## Share overview {: #section_share_overview}

Once you have set up the sharing, you check at the end of the tab "Share" who has access to the course and where it is used. The share overview shows this in up to four blocks.

![Product implementations lists the element and the implementation that use the course, each with its reference, plus members, group and the right of each administrative role](../assets/course_settings_share_overview_v3_en.png){ class="shadow lightbox" title="Share overview in the Share tab · 2026.12.22" }

In the "Members" block, you will find the number of course members, for a standalone course broken down by owners, coaches, and participants. For the other usages, the block counts the owners. With "Open members management", you switch directly to the member management of the course.

The "Administrative access" block counts the persons per role. The right that the role gives on the course is shown in brackets, for example "full access" for learning resource managers and administrators.

If the course is assigned to groups, the "Groups" block shows these groups.

In the "Product implementations" block, you see where the Course Planner uses the course: in which implementations and in which elements. Elements are the parts of an implementation, for example a semester or a module. The reference is shown in small print after each title: the short code that the implementation or the element has in the Course Planner.

The block appears as soon as at least one implementation or one element uses the course. If your course is a template, that is, the model for the courses of individual implementations, you find the block in the courses that OpenOlat has created from the template.

Conversely, you see in the Course Planner which courses an implementation uses, see [Implementations: Content](../../area_modules/Course_Planner_Implementations/Content.md):<br>
`Course Planner > Implementations > "your implementation" > Tab "Content"`<br>
The courses of an element are listed in the tab "Content" of this element. In the implementation, you reach the element with the "Go to…" button at the top right. Which roles can open the Course Planner is described under [Who can use the Course Planner?](../../area_modules/Course_Planner/index.md#users)

[To the top of the page ^](#tab_share)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Function concept courses and learning resources >](../General_Functions_Concept.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../../manual_how-to/course_planner_courses/course_planner_courses.md)<br>
[Navigation >](../../basic_concepts/Navigation.md)<br>
[Course Settings - Tab Execution >](../Course_Settings_Execution.md)<br>
[Info page: My educational product >](../General_Functions_Infopage/My_Educational_Product.md)<br>
[Offer concepts >](../../basic_concepts/Offer_Concepts/index.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)<br>
[How can I have my courses found by search engines? >](../../../manual_how-to/oai_pmh/oai_pmh.md)<br>
[Module SEO / OAI-PMH metadata >](../../../manual_admin/administration/Modules_OAI.md)<br>
[Course Settings - Tab Catalog >](../Course_Settings_Catalog.md)<br>
[Info page: Get started >](../General_Functions_Infopage/Get_Started.md)<br>
[Catalog 2.0 - Sorting/order >](../../area_modules/catalog2.0_sort_offers.md)<br>
[Catalog 2.0: Overview >](../../area_modules/catalog2.0/index.md)<br>
[Catalog 2.0 - Offers >](../../area_modules/catalog2.0_angebote.md)<br>
[Course Planner: Implementations >](../../area_modules/Course_Planner_Implementations/index.md)<br>
[Course Settings - Tab Share: Configure LTI access to a course >](../LTI_Share_courses.md)<br>
[Implementations: Content >](../../area_modules/Course_Planner_Implementations/Content.md)<br>
[Course Planner: Overview >](../../area_modules/Course_Planner/index.md)

**Further reading**<br>
[Access configuration >](../Access_configuration.md)<br>
[Course Settings >](../Course_Settings/index.md)<br>
[Copy (a course) >](../Course_Copy.md)

[To the top of the page ^](#tab_share)
