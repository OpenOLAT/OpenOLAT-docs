# Access configuration {: #access-configuration}

For participants to see and use a course, you publish it and set up access. The owners of the learning resource define both: the publication status in the menu "Status" of the toolbar, the access in the tab "Share" of the settings.

## Publication status [:octicons-tag-16:{ title="from Release 13.0 (OO-3584)" }](https://track.frentix.com/issue/OO-3584){:target="_blank"}

A newly created learning resource has the publication status "Preparation" and is only accessible to its owners. In the menu "Status" of the toolbar, you change the status and make the learning resource accessible to further persons:

![Status Preparation on the button, the open menu showing Review, Access for coach, Published and Finished](assets/access_configuration_course_status_v2_en.png){ class="thumbnail lightbox" title="Status menu of a learning resource" }

Publication status | Access |
---|---|
Preparation | Only owners of this learning resource have access. |
Review | Only owners of this learning resource have access. The status indicates that the preparation is completed and the owners review the contents before release. |
Access for coach | Owners and coaches of this learning resource have access. |
Published | All members of the learning resource have access. The course is listed under "Courses" in the tab "Active". |
Finished | The type of access for members depends on the setting for the status "Finished": "Read-only" or "No access", see [Lifecycle: Finish and delete](#course_lifecycle). |

!!! info "Important"

    If a course has the status "Preparation", "Review" or "Access for coach", it appears for its participants under `Courses > In preparation`. However, they can only open it after publication, and the toolbar also remains closed to them until then. The system administration switches the scope "In preparation" on or off in the [Module Learning resource](../../manual_admin/administration/Modules_Learning_Resource.md#tab_settings); by default it is switched on.

You define who may use a learning resource in the tab "Share":<br>
`Course > Administration > Settings > Tab "Share"`

The following sections describe the options.

## Tab Share

### Configure offer types and create offers

Whether participants book a course themselves or are enrolled by you, you decide under "Access for participants":<br>
`Course > Administration > Settings > Tab "Share"`

![Setting Access for participants with the options Private and Bookable and open offers, Bookable and open offers is selected](assets/access_configuration_booking_v1_en.png){ class="shadow lightbox" title="Share tab of the course settings · 2026.11.30" }

With "Private", owners or persons with the right of members management enter the participants themselves.

With "Bookable and open offers", participants book the course or the learning resource themselves. Depending on the offer, they enter an access code for this.

[Details on the tab "Share" >](Course_Settings_Share/index.md)

### Leaving a learning resource [:octicons-tag-16:{ title="from Release 10.2 (OO-1405)" }](https://track.frentix.com/issue/OO-1405) {: #leave_learning_resource}

Anyone who has taken a course voluntarily often wants to be able to leave it on their own again. With the setting "Participants can leave" in the tab "Share", you define whether and when participants may do so. The setting appears with the usage "Standalone", see [Course settings - Tab Share](Course_Settings_Share/index.md#sections_by_usage). The following options are available:

* "At any time": Participants can leave the course at any time.
* "After course end date or status "Finished"": If an execution period has been set, participants may leave the course after this period has ended. Regardless of this, they may leave the course as soon as it has the status "Finished". Without an execution period, leaving is therefore only possible in the status "Finished". For other learning resources, the option is called "Status "Finished"". [:octicons-tag-16:{ title="from Release 20.3 (OO-9272)" }](https://track.frentix.com/issue/OO-9272)
* "Never": Participants cannot leave the course on their own. If necessary, the owners remove them.

Which option is preset for new learning resources is defined by the system administration in the [Module Learning resource](../../manual_admin/administration/Modules_Learning_Resource.md#allow_leaving_courses). Without its own default, it is "At any time".

If participants may leave the course, they select the entry "Leave course" in the menu "My course" of the course toolbar. The info page offers the same way with the button "Leave Course" in the box "My course", see [Info page: My course](General_Functions_Infopage/My_Course.md#leave_course).

![Entry Leave course in the opened menu My course of the course toolbar, set off below a separator](assets/toolbar_my_course_leave_menu_v1_en.png){ class="shadow lightbox" title="Menu My course in the course toolbar · 2026.10.20" }

### Administrative access {: #administrative-release}

In the tab "Share", you assign the course to one or more organisations in the field "Administrative access". This determines who in these organisations besides the members can access the course, for example the learning resource managers. What the individual roles may do and which organisations are available for selection is described on the page [Course settings - Tab Share](Course_Settings_Share/index.md#section_share_admin_access).

The authors of these organisations receive the rights that you define in the tab "Share" under "Authors can". With at least one of these rights, they find the learning resource in Authoring from the status "Review".

Authors can | Description
:-----|:------------------
embed | Learning resources such as glossary, form, video or test can be embedded in courses of these authors. For courses, the option is called "embed in groups": the course can be embedded in groups.
copy | The authors can copy the learning resource and reuse and modify the copy.
export content | The authors can download the learning resource and import it back into OpenOlat.

!!! warning "Attention"

    The options "embed" and "copy" are suitable if you want to provide a learning resource to other authors as a template or good example. For courses, "embed in groups" is rarely useful: other authors can then embed the course in their groups, and the members of these groups become members of the course. Therefore avoid it there.

    Each of these rights applies to all authors of the organisations to which the course is assigned. Therefore check beforehand whether you really want this.



## Offer / Create offers [:octicons-tag-16:{ title="from Release 17.0 (OO-6141)" }](https://track.frentix.com/issue/OO-6141) {: #offer}

If participants are to book a course themselves, you create an offer for this. This is possible as soon as you have selected the option "Bookable and open offers" under "Access for participants". The tab "Share" shows the section "Offer" only for learning resources with the usage "Standalone", see [Course settings - Tab Share](Course_Settings_Share/index.md#sections_by_usage). [:octicons-tag-16:{ title="from Release 18.2 (OO-7277)" }](https://track.frentix.com/issue/OO-7277)

![Area Offer with the button Add offer, an offer of type Access code and an offer for guests with the field External link - Guest and the buttons for copying and for the QR code](assets/access_configuration_offers_v1_en.png){ class="shadow lightbox" title="Section Offer in the Share tab · 2026.11.09" }

Offers are visible in the [catalog](../area_modules/catalog2.0_angebote.md) independently of the publication status of the course, as soon as their availability allows it (see below, section "Manage offer availability"). In the offer, under "Released for", you restrict who sees and books it to individual organisations or sub-organisations.

An offer defines who can book the course or the learning resource under which conditions. Booking stands for enrolling, registering or purchasing.

Click "Add offer" and choose the type of offer.

!!! info "Important"

    You can only set up access for OpenOlat guests (persons without an OpenOlat account) in conventional courses, not in [learning path courses](Learning_path_course/index.md).

### Offer options

In the menu "Add offer", these offer types are available:

![Icon Access code](assets/key.png){ class="size24" } **Access code**

With "Access code", you restrict the booking to a specific group of persons. Only those who know the code can book the learning resource. You enter the code in the offer in the field "Access code". The owners distribute the code outside OpenOlat, for example in advance by e-mail or on the board at blended learning events. The booking person enters the code once, before opening the course for the first time.

![Icon Freely available](assets/gift.png){ class="size24" } **Freely available**

Select this option if no further restrictions apply. All OpenOlat users for whom the offer is released can book and use the learning resource. The booking person becomes a participant of the learning resource. If "Auto-booking" is switched on in the offer, OpenOlat takes the person directly into the course without them booking explicitly in the booking dialog. Unlike with "Without booking", the owners see who has booked the course, under `Course > Administration > Offer types`, see [Offer types](Offer_Types.md).

![Icon PayPal Checkout](assets/cc-paypal.png){ class="size24" } **PayPal Checkout**

With "PayPal Checkout", the booking is subject to a fee. You define an amount that the booking person pays with a PayPal account or a credit card (Visa/Mastercard). The option appears as soon as system administrators have [set up](../../manual_admin/administration/Payment_PayPal.md) PayPal in the system administration: `Administration > Payment modules > PayPal`. Which role you need for an offer "PayPal Checkout" is described under [Offer concepts: PayPal](../basic_concepts/Offer_Concepts/Offer_Payment.md#offer_payed_paypal).

![Icon Without booking](assets/notBooking.jpg){ class="size24" } **Without booking**

With this offer, all OpenOlat users for whom the offer is released open the course without booking it. They do not become members and therefore do not appear in the members management.

![Icon Guest](assets/guest.jpg){ class="size24" } **Guest**

Among courses, an offer "Guest" is only available in the conventional course. It only applies to guests and cannot be restricted to sub-organisations. This way you release the course also to persons completely without an OpenOlat account. A learning resource has at most one offer "Guest": as soon as it exists, "Add offer" no longer offers this offer type.

The offer for guests shows the link you pass on to guests in the field "External link - Guest". With "Copy to clipboard", you take it into an e-mail, with "Show QR code", you show it as a QR code, see [Copy links and pass them on as a QR code](../basic_concepts/Navigation.md#url_field). How guests reach the course with it is described in [Roles and Rights: Guest access](../basic_concepts/guest_access.md#course_level). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

### Details on the offer configuration

An offer can be limited in time: under "Available if", select the option "Custom condition" and set a date under "From", "Until" or both, see [Manage offer availability](#offer_availability). Without a date, availability depends only on the status. You can adjust offers at any time afterwards.

You can also set up several offers. The booking person then chooses between them, so make sure the descriptions are meaningful. For example, you combine access codes for persons from different contexts, or you make a course freely available until a certain date and only accessible with an access code afterwards.

!!! warning "Attention"

    A date under "From" or "Until" only limits the booking, not the execution period of the learning resource. Anyone who has booked a learning resource is on the list of participants. From that point on, this list alone decides whether the person has access.

    An expired offer therefore does not change an existing participation. As the owner, you can add persons to the list of participants or remove them from it at any time. A removed person can enter again by booking again.


You can delete offers at any time. Booking orders already created remain unaffected.

### Manage offer availability [:octicons-tag-16:{ title="from Release 21.0 (OO-9304)" }](https://track.frentix.com/issue/OO-9304) {: #offer_availability}

You set the availability in the offer itself. Click "Add offer" and choose the type of offer, or open an existing offer.

At the top you find the field "Internal label". The name is only visible internally and helps you tell several offers of the same learning resource apart. Below it, the offer is divided into the sections "Catalog" (with "Published in", "Released for" and "Available if") and "Membership" (with "Booking receipt", an e-mail to the booking person, and "Auto-booking").

In the section "Catalog", the setting "Available if" defines when the offer can be booked. The following options are available:

* **Course status "Published"** (default): The offer can be booked as soon as the course has the status "Published".
* **"Custom condition"**: You define the conditions yourself.

With the custom condition, these fields appear under "The conditions are met:":

* **"Status is":** the statuses in which the offer should be bookable. For a course, "Preparation", "Review", "Access for coach" and "Published" are available, and several at the same time are possible. Anyone who books before publication is already a participant and opens the course as soon as it has the status "Published".
* **"From" / "Until":** additionally narrow down the availability period. For each limit you choose a mode:
    * **"Controlled by status":** only the selected status applies, without a date limit.
    * **"Absolute date":** a fixed date.
    * **"Relative date":** a date relative to the execution period. Use "Set rule" to set the interval, for example three days before the begin of the execution period. For a relative date to take effect, the [execution period](Course_Settings_Execution.md#execution_period) of the learning resource must be set.

![Available if on Custom condition, From as a relative date three days before the begin of the execution period](assets/access_configuration_offer_availability_v1_en.png){ class="shadow lightbox" title="Section Catalog of an offer" }

This way an offer becomes bookable shortly before the course starts, for example, or closes automatically a few days before the course ends, without you having to maintain fixed dates.

Whether an offer can be booked right now is shown in the section "Offer" to the right of its title:

* "Bookable": The conditions under "Available if" are met.
* "Planned": The date under "From" has not been reached yet.
* "Finished": The date under "Until" has passed. The publication status of the learning resource does not change as a result.
* "Not available": The learning resource has none of the statuses the offer requires.

## Share overview

Whether the sharing works as intended, you check at the end of the tab "Share": `Course > Administration > Settings > Tab "Share"`. The share overview shows at a glance who has access to the course and which groups and which implementations of the Course Planner are linked to it. What the individual blocks show is described on [Course settings - Tab Share](Course_Settings_Share/index.md#section_share_overview).

![Access and use of a course at a glance: number of members, the number of persons per administrative role with their right, the assigned group and the product implementations](assets/course_settings_share_overview_v3_en.png){ class="shadow lightbox" title="Share overview in the Share tab · 2026.12.22" }

## Lifecycle: Finish and delete {: #course_lifecycle}

Once a course is over, you finish or delete it, or both one after the other if you wish.

When you finish a course, member access depends on the setting for the status "Finished": with "Read-only" the course remains accessible in read mode, with "No access" participants no longer see the content. This default is set by the system administration. You override it per course under `Course > Administration > Settings > Tab "Options"`, see [Course Settings - Tab Options](Course_Settings_Options.md). [:octicons-tag-16:{ title="from Release 21.0 (OO-9298)" }](https://track.frentix.com/issue/OO-9298)

All user data is retained. In the menu item "Courses", the course is no longer in the tab "Active", but in the tab "Finished" right next to it.

![Courses menu item, tab "Finished" with one finished course: crossed-out icon in front of the title and the note "This course is finished"](assets/access_configuration_courses_finished_v1_en.png){ class="shadow lightbox" title="Courses, tab Finished" }

In Authoring, you recognise the finished course by the status "Finished" and by the crossed-out circle next to the course icon.

If the course is to be reopened, select a different status in the "Status" menu of the course toolbar, for example "Published".

### Delete course

Under `Course > Administration > Delete` or via the action menu ![Icon action menu](assets/Action%20menu.png) in Authoring, you delete a learning resource. OpenOlat moves it to the tab "Deleted", which works like a trash.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Module Learning resource >](../../manual_admin/administration/Modules_Learning_Resource.md)<br>
[Course settings - Tab Share >](Course_Settings_Share/index.md)<br>
[Info page: My course >](General_Functions_Infopage/My_Course.md)<br>
[Catalog 2.0 - Offers >](../area_modules/catalog2.0_angebote.md)<br>
[Learning path course - Overview >](Learning_path_course/index.md)<br>
[Offer types >](Offer_Types.md)<br>
[PayPal Configuration >](../../manual_admin/administration/Payment_PayPal.md)<br>
[Offer concepts >](../basic_concepts/Offer_Concepts/index.md)<br>
[Navigation >](../basic_concepts/Navigation.md)<br>
[Roles and Rights: Guest access >](../basic_concepts/guest_access.md)<br>
[Course Settings - Tab Execution >](Course_Settings_Execution.md)<br>
[Course Settings - Tab Options >](Course_Settings_Options.md)

**Further reading**<br>
[Toolbar: My Course >](../learningresources/Toolbar_My_Course.md)<br>
[Members management >](../learningresources/Members_management.md)

[To the top of the page ^](#access-configuration)
