# Security {: #security}


How much protection an instance needs depends on the requirements of your organisation. In the security settings, system administrators weigh protection against effect: some functions also block embedded content such as LTI course elements or external pages. The instance is best protected when all security functions are switched on. You will find the settings in the system administration under:<br>
`Administration > Login > Security`

Two buttons appear side by side at the top of the page: the segments "Configuration" and "Media server". If the Content Security Policy is switched on, the segment "Content security policy log" is added. The active segment is highlighted, and a click on another one switches the view below.


## Configuration {: #tab_config}

In the segment "Configuration", you switch the security functions on or off for the whole instance. With "Save" you apply the changes.

![All security functions from file download via SSRF mitigation to Content Security Policy, plus the input fields of the directives](assets/login_security_tab_config_v3_en.png){ class="shadow lightbox" title="Segment Configuration on the Security page · 2026.10.30" }


### Files in folders [:octicons-tag-16:{ title="from Release 9.3 (OO-922)" }](https://track.frentix.com/issue/OO-922) {: #files}

**Force file download in folders**: After a new installation, the checkbox is selected. Leave it selected so that OpenOlat downloads files from folders instead of opening them directly in the browser. This prevents cross-site scripting (XSS), that is, an uploaded file running malicious code in the browser of other persons. It applies to HTML pages, JavaScript and SVG files, and files whose type OpenOlat does not recognise. The same rule applies to the documents in the course elements "Task", "Group task" and "File dialog". The course element "HTML page" still displays HTML pages in the course.

If persons click the name of such a file in the folder, OpenOlat downloads it. Anyone who may edit files in the folder opens HTML files in the 3-dot menu with "Edit", see [Opening HTML files](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.md#open_html). Other files, for example PDF or Word documents, still open with a click.


### HTTP headers {: #headers}

**Prevent embedding in frames using JavaScript code**: This function is permanently switched on. Due to compatibility reasons, the rich text component (TinyMCE) of OpenOlat cannot be embedded in a frame.

**Prevent embedding in frames by sending HTTP header X-FRAME-OPTIONS=SAMEDOMAIN**: Select this security function to prevent OpenOlat from loading in a frame or iFrame. This prevents cross-frame scripting (XFS), that is, an external website embedding OpenOlat unnoticed and intercepting entries. If OpenOlat is to appear in another website, leave this function switched off.

**Prevent downgrade of HTTPS to HTTP with HTTP header**: The browser only calls the platform via HTTPS, even if a link points to HTTP. OpenOlat sends the `Strict-Transport-Security` header for this, valid for one year and including subdomains.

**Prevent browser to guess script and style content with HTTP header**: The browser keeps to the file type reported by the server instead of guessing it from the content. OpenOlat sends the header `X-Content-Type-Options: nosniff` for this.


### Protection against forged requests [:octicons-tag-16:{ title="from Release 15.0 (OO-4636)" }](https://track.frentix.com/issue/OO-4636) {: #csrf}

**Cross-Site Request Forgery (CSRF) protection**: This configuration increases security against forged requests that are sent from an external website in the name of a logged-in person.

**SameSite cookie**: Determines when the browser sends along the session cookie by which OpenOlat recognises a logged-in person. With `Strict` it only sends it for calls within OpenOlat, with `Lax` also when a person follows a link from another website, with `None` for all calls from other websites.


### SSRF mitigation [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310) {: #ssrf}

In several places, people enter an internet address in OpenOlat that the server then retrieves itself, for example when importing a calendar from a URL or when embedding an external blog. With a crafted address, someone could make the server retrieve services in the internal network of your organisation. The "SSRF mitigation" checkbox (Server-Side Request Forgery) protects against this. Above the checkbox you see the note "Local addresses are not allowed in calendar URLs, external pages, LTI, badges…". You find the checkbox in the segment "Configuration" in a section of its own, below "SameSite cookie" and above "Content Security Policy (CSP)":<br>
`Administration > Login > Security > Segment "Configuration"`

**Switched on**: OpenOlat resolves every address entered and only retrieves addresses on the public internet. OpenOlat rejects addresses of the server itself (loopback), local and private network ranges and their IPv6 equivalents. The check applies to every redirect, not only to the first call. Only the protocols HTTP and HTTPS are permitted.

**Switched off**: OpenOlat retrieves every address entered, including an address in the internal network.

!!! warning "Default value after a new installation and an update"
    On a new installation, "SSRF mitigation" is switched on. On an existing instance, the update to Release 21.1.0 switches the protection off, so that calendars and feeds from the internal network that are already set up keep working. Instances whose server configuration sets the value explicitly keep this value. After the update, check whether the checkbox is selected and switch the protection on if required.

The protection checks the addresses that people enter themselves:

- calendars that people add with "Import from URL", and their regular synchronisation, see [Calendar](../../manual_user/personal_menu/Calendar.md#add_to_list)
- external blogs and podcasts, see [How do I create a blog?](../../manual_how-to/blog/blog.md#external_blog) and [How do I create a podcast?](../../manual_how-to/podcast/podcast.md)
- the course element "External page" with the display "Embedded (source hidden)", see [Course Element "External page"](../../manual_user/learningresources/Course_Element_External_Page.md)
- the sites "External page n°1" and "External page n°2" with the "iFrame" checkbox selected, two separate entries of the main navigation, see [Customizing: Sites](Customizing_Sites.md#sites)
- LTI, videos from a URL, the verification of a badge and images from the web during a Markdown import into the content editor

For authors and participants, the protection shows when they enter an address: OpenOlat rejects an address from the internal network. The message reads the same as for a wrong address or a network error.

OpenOlat still reaches services whose address is stored in the system administration, for example OnlyOffice, BigBlueButton, Zoom or Opencast, also in the internal network.

If the outgoing traffic of the server runs through a proxy, the proxy has to check the host names. OpenOlat then checks the protocol and addresses that appear as an IP address in the URL. Addresses that bypass the proxy according to the server configuration are checked by OpenOlat in full.

Individual IP addresses, address ranges and host names can be allowed despite the protection, for example a calendar server in the network of your organisation. These exceptions are part of the server configuration, and a change takes effect after the next restart. If the server resolves its own host name to a local address, this host name also belongs there. Otherwise the import of a calendar of the same instance from a URL fails.

!!! info "frentix customers"
    The server configuration is the configuration file of the installation. This file is maintained by the body that operates OpenOlat. For frentix customers, their customer advisor at frentix takes care of the change.


### Content Security Policy [:octicons-tag-16:{ title="from Release 12.4.1 (OO-3415)" }](https://track.frentix.com/issue/OO-3415) {: #csp}

**Content Security Policy (CSP)**: Defines the sources from which the browser may load content for OpenOlat.

!!! warning "Effect on content"
    This configuration can block content such as the LTI course element, the external page and the HTML page. The course elements card2brain, edubase, edubook, GoToMeeting ("GoToTraining" in the note of the user interface), openmeeting, vitero and PayPal are currently not supported.

If the Content Security Policy is switched on, the "Report only" checkbox and the input fields of the individual directives appear in addition. With "Report only", the browser still loads the content and only reports the violations. This is how you introduce the Content Security Policy without blocking content:

1. Switch on "Content Security Policy (CSP)" and "Report only".
2. After some time, check in the segment "Content security policy log" which sources the browser reports.
3. Enter the sources your courses need at the reported directive.
4. Switch "Report only" off. From now on, the browser blocks all other sources.

??? info "The individual directives"
    You can store your own sources for each directive, each as an address in the form `https://example.com`. Below the input field, OpenOlat shows the value that is always included and that your entry supplements.

    | Directive | Applies to |
    |---|---|
    | `default-src` | all content types without their own directive |
    | `form-action` | targets to which forms are sent |
    | `script-src` | JavaScript |
    | `style-src` | stylesheets |
    | `img-src` | images |
    | `font-src` | fonts |
    | `connect-src` | connections from the browser, for example for retrieving data in the background |
    | `frame-src` | pages that OpenOlat embeds in a frame |
    | `frame-ancestors` | pages that are allowed to embed OpenOlat themselves |
    | `media-src` | audio and video |
    | `object-src` | embedded objects |


[To the top of the page ^](#security)



## Content security policy log {: #tab_csp-log}

In the segment "Content security policy log" you see which violations of the Content Security Policy the browser reports. It appears as soon as the Content Security Policy is switched on. Each entry names the date, the violated directive, the blocked address and the page on which it happened. If your courses need a blocked source, enter it at this directive in the segment "Configuration".

![List of reported violations, each with date, directive, blocked URI and referrer](assets/login_security_tab_csp-log_v2_en.png){ class="shadow lightbox" title="Segment Content security policy log on the Security page · 2026.10.20" }

[To the top of the page ^](#security)


## Media server [:octicons-tag-16:{ title="from Release 19.1 (OO-7955)" }](https://track.frentix.com/issue/OO-7955) {: #tab_mediaserver}

In the segment "Media server", you define from which platforms people may embed videos into OpenOlat via a URL. In the "Mode" field, "Allow all" permits every platform. With "Configure", only the platforms you select under "Enabled media servers" apply; YouTube, Vimeo and nanoo.tv are available. You add further platforms under "Custom media servers" with the "Add media server" button, each with name and domain.

![Mode Configure selected, YouTube, Vimeo and nanoo.tv enabled, below it the Add media server button](assets/login_security_tab_mediaserver_v2_en.png){ class="shadow lightbox" title="Segment Media server on the Security page · 2026.10.20" }

[To the top of the page ^](#security)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Files in folders >](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.md)<br>
[User tools: Calendar >](../../manual_user/personal_menu/Calendar.md)<br>
[How do I create a blog? >](../../manual_how-to/blog/blog.md)<br>
[How do I create a podcast? >](../../manual_how-to/podcast/podcast.md)<br>
[Course Element "External page" >](../../manual_user/learningresources/Course_Element_External_Page.md)<br>
[Customizing: Sites >](Customizing_Sites.md)

**Further reading**<br>
[Login: Overview >](Login/index.md)<br>
[Module Video >](Modules_Video.md)<br>
[Module External page >](Modules_External_Page.md)

[To the top of the page ^](#security)
