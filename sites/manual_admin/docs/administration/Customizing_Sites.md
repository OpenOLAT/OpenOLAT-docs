# Customizing: Sites {: #sites}

On the "Sites" page, system administrators define which sites the main navigation in the top row offers, in which order and for which roles. You will find the page in the system administration under:<br>
`Administration > Customizing > Sites`

On the page there are seven buttons side by side, the segments: "Order", "Info page n°1" to "Info page n°4", "External page n°1" and "External page n°2". The active segment is highlighted, a click on another one switches the view below.

What a site is and what decides whether a person sees it is explained in the user manual on the page [Sites and modules](../../manual_user/area_modules/index.md#conditions).

## Order {: #tab-order}

In the segment "Order", you enable the sites for the whole instance and arrange them. The "Enabled" checkbox enables a site, and the "Up" and "Down" arrows set the order. Some entries in the list are named differently from the site in the main navigation. The entry "My courses" appears there as "Courses".

The "Coaching" ("Coaching tool") entry cannot be deactivated, because coaches and owners reach their learning resources through Coaching. The "Enabled" checkbox is greyed out. Order and access remain adjustable. [:octicons-tag-16:{ title="from Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661)

![Enabled checkbox of the Coaching (Coaching tool) entry greyed out, access and the Up and Down arrows remain adjustable](assets/admin_customizing_sites_v3_en.png){ class="shadow lightbox" title="Segment Order on the Sites page · 2026.10.09" }

The list applies to the whole instance. Three further points decide together whether a person sees a site.

**The module must be active.** An entry only appears if the corresponding module is switched on as well. An activated "Catalog" entry has no effect as long as the [Module Catalog](Modules_Catalog_2.0.md) is switched off. While a module is switched off, the "Enabled" checkbox of its entry is greyed out.

**The "Access" column decides per role.** It determines which roles see the site, for example "Registered users without guests/external users" or "Learning resource managers and authors only". Two people with different roles therefore see a different main navigation.

**The space in the bar decides the presentation.** Sites that no longer fit into the top row are collected by OpenOlat in the "More" menu on the right. This depends on the screen width of the viewer and cannot be configured.


## Info pages and external pages [:octicons-tag-16:{ title="from Release 9.1 (OO-715)" }](https://track.frentix.com/issue/OO-715){:target="_blank"} {: #other-tabs}

In the segments "Info page n°1" to "Info page n°4", you add one course each as a separate site to the main navigation, for example for information addressed to all people of the instance. Such a site "Info page" is a whole course with its own entry in the main navigation. It is not the same as the [info page of a learning resource](../../manual_user/learningresources/General_Functions_Infopage/index.md), which describes a course before a person enters it.

![A separate title and a separate learning resource per language, the row for German highlighted, above it Show toolbar for all users and Icon CSS Class](assets/admin_customizing_infopage_v2_en.png){ class="shadow lightbox" title="Segment Info page n°1 on the Sites page · 2026.10.09" }

For each language you store a separate title and a separate learning resource. With "Select" you open the search for the referenceable learning resource. Only there do you connect the site with a course. The "Default" checkbox determines the entry that applies when no entry is stored for the language of a person.

The "Icon CSS Class" field gives the entry in the main navigation a CSS class. A symbol only appears if the theme of your instance provides one for this class. With the "Show toolbar for all users" checkbox, all people see the toolbar of the course. Without a checkmark, only people who may manage the course see it, for example owners.

![Select the course from the list, or use Create and Import file to add a new learning resource instead](assets/admin_customizing_infopage_select_v1_en.png){ class="shadow lightbox" title="Search for referenceable learning resources dialog" }

In the segments "External page n°1" and "External page n°2", you add an external URL with its own title per language as a site. [:octicons-tag-16:{ title="from Release 18.2 (OO-7398)" }](https://track.frentix.com/issue/OO-7398)

With the "iFrame" checkbox, OpenOlat shows the page embedded in the site. Without a checkmark, the entry is a link that leads directly to the external page.

With a checkmark, the following applies: when you save, OpenOlat calls the address and checks whether the page allows embedding. If the address lies in the local network and the "SSRF mitigation" checkbox is selected in the system administration under `Administration > Login > Security`, OpenOlat rejects the address. OpenOlat reports a rejected address the same way as a page that does not allow embedding: "This URL does not support iFrame embedding." An address from the local network can only be allowed through an exception in the server configuration, see [Security](Login_Security.md#ssrf). [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)

[To the top of the page ^](#sites)


## Portal [:octicons-tag-16:{ title="from Release 10.0 (OO-982)" }](https://track.frentix.com/issue/OO-982) {: #portal}

The portal is a site of the main navigation on which people arrange quick links, for example to their groups, courses or the calendar, themselves. You enable it on the "Sites" page in the segment "Order" with the entry "Portal". Which quick links a person shows on their portal, they define themselves with "Configure page", see [Portal configuration](../../manual_user/basic_concepts/Portal_configuration.md).

!!! tip "Tip"
    Leave the entry "Portal" switched off. Other modules of OpenOlat have replaced the portal.

[To the top of the page ^](#sites)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Sites and modules >](../../manual_user/area_modules/index.md)<br>
[Module Catalog >](Modules_Catalog_2.0.md)<br>
[General Functions: Info Page >](../../manual_user/learningresources/General_Functions_Infopage/index.md)<br>
[Security >](Login_Security.md)<br>
[Portal configuration >](../../manual_user/basic_concepts/Portal_configuration.md)

**Further reading**<br>
[Customizing: Overview >](Customizing/index.md)<br>
[Navigation >](../../manual_user/basic_concepts/Navigation.md)<br>
[Landing pages >](Landing_pages.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#sites)
