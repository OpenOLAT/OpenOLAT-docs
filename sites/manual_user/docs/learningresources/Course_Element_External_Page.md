# Course Element "External page" {: #external_page}

## Profile

Name | External page
---------|----------
Icon | :o_icon_o_tu_icon:
Available since | New edition with release 18
Functional group | [Other](Course_Elements/Other/index.md)
Purpose | Display external web content within an OpenOlat course and integration in the course menu
Assessable | no
Specialty / Note | System administrators switch the course element on in the system administration. frentix does not recommend its use.

With the course element "External page" you show a web page in your course and add it to the course menu. You enter the address in the configuration in the tab "Page content". Three displays are available:

  * "Embedded (source hidden)"
  * "Embedded (source visible)"
  * "New browser window (source visible)"

"Source" means the internet address of the external page. With "source hidden", OpenOlat calls up the page and shows it in the course without participants seeing its address. With "source visible", the participants' browser loads the page directly, embedded in the course or in a new window. The section [Configure display](#display) describes the differences in detail.

![The embedded web page appears directly in the course below title and description, the course menu stays visible next to it](assets/course_element_external_page_view_v1_en.png){ class="shadow lightbox" title="Course element External page as seen by participants · 2026.12.24" }

If the external page requires a login, you store the access data in the configuration, see [Page password controlled](#password_protected). This option is available with the display "Embedded (source hidden)".

Typical use cases are pages containing database queries, for example a literature research tool or online exercises from the web. The course element embeds external pages via the protocols HTTP and HTTPS.

!!! warning "frentix recommends keeping domains separate"

    The course element "External page" displays content of a foreign domain
    inside your OpenOlat domain. Based on modern security considerations,
    frentix recommends not to mix different domains and therefore advises
    against the use of this course element.

    A domain is the internet address under which a page is delivered: your
    OpenOlat instance runs under its own address, the embedded page under a
    different one.

    This course element does not use a separate address for content ([content domain](../basic_concepts/Content_Domain.md)), even if
    one is set up. With "source visible", the participants' browser loads the
    foreign page directly from its address. With "source hidden", OpenOlat
    calls up the page and delivers it under the address of your OpenOlat
    instance.

Instead, refer to the page with the [Link list](Course_Element_Link_List.md). System administrators switch the course element "External page" on in the system administration: `Administration > Modules > External page`. More about this in the administration manual under [Module External page](../../manual_admin/administration/Modules_External_Page.md).

## Tab "Page content" configuration

You define in the course editor which page the course element shows and how it presents it:<br>
`Course > Administration > Course editor > Select course element > Tab "Page content"`

![In the tab Page content the field URL defines which page appears, and the selection below it whether it opens embedded or in a new window](assets/course_element_external_page_config_v1_en.png){ class="shadow lightbox" title="Course editor, external page, tab Page content · 2026.12.24" }

#### URL {: #url}

In the mandatory field "URL" you indicate the web page on which the desired external content can be found, in the format _https://www.server.com/page.html_.

### Configure display {: #display}

In the tab "Page content", you choose one of three options under "Configure display". The first two show the external page in an iFrame. This is a frame that displays a web page within another page.<br>
An iFrame is also suitable for complex web pages: for pages that themselves embed further pages in frames, or for pages with mathematical formulas in the MathML format. If the external page is larger than the frame, it gets its own scroll bars.

**Embedded (source hidden):** OpenOlat calls up the external page and displays it in an iFrame in the course window. How the images, videos and links of the page behave depends on their path in the HTML code:

- **Relative path**, for example "images/photo.png": The content appears, the address of the external page remains hidden.
- **Path with "https://"**: The participants' browser loads the content directly from this address. The address becomes visible as a result.
- **Path starting with a slash**, for example "/images/photo.png": The browser looks for the content on your OpenOlat instance instead of on the external page. It is therefore missing from the display.

If you maintain the external page yourself, use relative paths in its HTML code. "https://www.server.com/images/photo.png" or "/images/photo.png" becomes "images/photo.png" if the folder "images" is located next to the HTML file. If content of a page you do not maintain is missing, choose one of the two options with "source visible".

**Embedded (source visible):** The participants' browser calls up the external page directly and also displays it in an iFrame. Anyone who views the source code of the OpenOlat page finds the internet address of the external page in it.<br>
**New browser window (source visible):** The course element shows the button "Show learning content", which opens the external page in a new browser window.<br>
With "source visible", check the address yourself: click "Save", then "Show preview", and check whether the page appears. Some websites forbid being embedded in other pages. With "Embedded (source visible)", the area then stays empty or shows an error message of the browser. In this case, choose "New browser window (source visible)".

!!! tip "Choose the variant by display and risk"

    With "Embedded (source hidden)" OpenOlat calls up the page. The external page
    only receives data about your participants if system administrators have
    allowed the [sharing of user data](../../manual_admin/administration/Modules_External_Page.md#data_transfer).
    In that case OpenOlat transmits username, e-mail, first name, last name and
    IP address of the person who calls up the page. With the other two variants
    the participants' browser connects directly to the external page, which
    receives the participants' IP address in the process. Weigh display and risk
    against each other and test the display options one after the other until the
    linked page is displayed as desired.

#### Message "Unreachable URL" {: #unreachable_url}

!!! info "Contact"

    If OpenOlat is to call up an address in the local network of your organisation, contact your organisation to have it allowed.

The message "Unreachable URL" appears at the "URL" field if OpenOlat cannot call up the external page. With the display "Embedded (source hidden)", OpenOlat checks this each time you save. There are two causes:<br>
**The page does not respond:** Open the address in a new browser tab and correct it if necessary.<br>
**The address is in the local network of your organisation:** It can only be reached within the network of your organisation, for example a page on the intranet. The "SSRF mitigation" protection (Server-Side Request Forgery) rejects it. It prevents anyone from accessing internal services of your organisation via OpenOlat. [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310) If the course shows only "Error" instead of the page, the protection rejected the address only when the page was called up.<br>
For pages in the local network, choose the display "New browser window (source visible)". There, the participants' browser calls up the page directly. If the page is to appear embedded with a hidden source, an exception in the server configuration is required. What the protection checks in detail is described in the [administration manual under SSRF mitigation](../../manual_admin/administration/Login_Security.md#ssrf).

#### Page password controlled {: #password_protected}

This option is only available with the display "Embedded (source hidden)". It suits pages whose web server requires a login via the browser when the page is called up (basic authentication). You recognise this by the browser showing its own login window when you open the page. If you switch the option on, the fields "Username" and "Password" appear. OpenOlat logs in to the web server of the external page with this access data on every call. The access data applies to all participants jointly. It is stored unencrypted in the configuration of the course element and is therefore contained in every course copy and every course export. Do not enter personal access data here.


## Further information {: #further_information}

**Mentioned on this page**<br>
[Other >](Course_Elements/Other/index.md)<br>
[Content domain >](../basic_concepts/Content_Domain.md)<br>
[Course Element "Link list" >](Course_Element_Link_List.md)<br>
[Module External page >](../../manual_admin/administration/Modules_External_Page.md)<br>
[Administration manual: Security >](../../manual_admin/administration/Login_Security.md)

**Further reading**<br>
[Course Element "HTML page" >](Course_Element_HTML_Page.md)<br>
[Course Element "LTI page" >](Course_Element_LTI_Page.md)

[To the top of the page ^](#external_page)
