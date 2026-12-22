# Module External page {: #external_page}

## Profile

Name | External page
---------|----------
Available since | Release 20.1 (OO-8783)
Default setting | disabled
Controls | The [course element "External page"](../../manual_user/learningresources/Course_Element_External_Page.md)
Specialty / Note | On instances operated by frentix, the default setting may differ. The course element has existed for longer; "Available since" names the release with which it can be switched on and off here. On existing instances, the update to release 20.1 switched the module on.

## What is the "External page" module for? {: #purpose}

In the module External page you define whether authors can use the course element "External page" in their courses and whether it passes on data about users to the embedded page. System administrators open the module in the system administration under:<br>
`Administration > Modules > External page`

![Module External page with the switch Enabled and the checkbox Sharing of user data allowed: both settings of the module at a glance](assets/modules_external_page_config_v3_en.png){ class="shadow lightbox" title="Module External page in the system administration · 2026.11.27" }

!!! warning "frentix recommends keeping domains separate"

    The course element "External page" displays content of a foreign domain
    inside your OpenOlat domain. Based on modern security considerations,
    frentix recommends not to mix different domains and therefore advises
    against the use of this course element.

    A domain is the internet address under which a page is delivered: your
    OpenOlat instance runs under its own address, the embedded page under a
    different one.

    This course element does not use a separate address for content ([content domain](../../manual_user/basic_concepts/Content_Domain.md)), even if
    one is set up: it displays the foreign page directly or via the main
    address of your OpenOlat instance.

For external applications, the [course element "LTI page"](../../manual_user/learningresources/Course_Element_LTI_Page.md) is intended. If a website only has to be reachable, the [Link list](../../manual_user/learningresources/Course_Element_Link_List.md) is sufficient.

## Enabled (module activated) {: #activate}

With the switch "Enabled", you as a system administrator decide whether the "External page" course element is available to authors. In a new installation it is switched off. The update to release 20.1 enables it in every case, so that existing courses continue to work unchanged.

Authors define in the course which page the course element shows. The module only defines whether the course element is available.

!!! tip "Existing course elements continue to work after the module is switched off"

    After the module is switched off, authors can no longer insert new "External
    page" course elements. Existing course elements can no longer be configured
    in the course editor, but they remain visible to participants and continue to
    call up the external page. If they are no longer to be used, remove them in
    the courses concerned.

## Sharing of user data {: #data_transfer}

For some learning scenarios, the embedded page needs to know who is calling it. For this, the "External page" course element can transmit data about the current account to the external system in the HTTP header of the request: username, email, first name, last name and the user's current IP address. The external application reads them from the headers `X-OLAT-USERNAME`, `X-OLAT-EMAIL`, `X-OLAT-FIRSTNAME`, `X-OLAT-LASTNAME` and `X-OLAT-USERIP`.

With the checkbox "Sharing of user data allowed" you define whether OpenOlat transmits this data. In a new installation it is not selected. In the module External page, the checkbox appears as soon as the module is enabled. The same setting is also available in the system administration under `Administration > Modules > Privacy`, there independently of the switch "Enabled". The setting applies to all courses of your instance. frentix recommends to leave the sharing switched off.

The data is only transmitted for course elements with the display "Embedded (source hidden)": there, OpenOlat calls up the external page itself and sends the data along with the request. With "Embedded (source visible)" and "New browser window (source visible)", the participants' browser loads the page directly from the external system. Authors choose the display in the [course element "External page"](../../manual_user/learningresources/Course_Element_External_Page.md#display):<br>
`Course > Administration > Course editor > Course element "External page" > Tab "Page content"`

## Further information {: #further_information}

**Mentioned on this page**<br>
[Content domain >](../../manual_user/basic_concepts/Content_Domain.md)<br>
[Course Element "LTI page" >](../../manual_user/learningresources/Course_Element_LTI_Page.md)<br>
[Course Element "Link list" >](../../manual_user/learningresources/Course_Element_Link_List.md)<br>
[Course Element "External page" >](../../manual_user/learningresources/Course_Element_External_Page.md)

**Further reading**<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#external_page)
