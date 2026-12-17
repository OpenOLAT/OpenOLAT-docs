---
title: Layout
---

<a id="representation-layout"></a>
# Customizing: Layout {: #layout}

If OpenOlat is to appear in the look of your organisation, you define the theme ("System layout" list), your own logo and the footer on the "Layout" page. The settings apply to all people of the instance. You will find the page in the system administration under:<br>
`Administration > Customizing > Layout`

![System layout selection list, logo upload up to 1 MB with target URL and alternative text, footer line with target URL and text](assets/admin_customizing_layout_v1_en.png){ class="shadow lightbox" title="Layout page in the Customizing menu" }

## Section Layout

Here you define how the whole instance looks: you choose one of the installed themes in the "System layout" list. The choice applies to all people of the instance.

The "System layout" list shows the themes that are installed on the server of your instance. The background image of the login page is also part of the theme. For a new or individual theme, contact the provider of your hosted instance. If you run OpenOlat yourself, place the theme as a folder in the directory for custom themes on the server.

!!! info "frentix customers"
    A new or individual theme is part of the installation on the server of your instance. For frentix customers, their customer advisor at frentix takes care of the change.

The theme colors are also part of the theme. Every [color chooser](../../manual_user/basic_concepts/Accessibility_Colors.md#color_chooser) ("Color" field) shows them after the 14 colors that all themes have in common. The theme "light" brings one theme color, the theme "openolat" four. If you choose another theme in the "System layout" list, all color choosers show its theme colors. Your own theme defines your own colors for the color chooser as theme colors. [:octicons-tag-16:{ title="from Release 21.2 (OO-9993)" }](https://track.frentix.com/issue/OO-9993)

The preview image of the web catalog is also part of the theme. It appears when someone shares a link to the start page, to the search or to a microsite without its own image, for example on LinkedIn or in Teams. A [microsite](../../manual_user/area_modules/catalog2.0/index.md#catalog_views) is the own page of a subject in the catalog: a click on a tile in a launcher of type "Taxonomy level" opens it, and it lists the courses and learning resources of this subject. A preview image requires your own theme, because the standard themes are part of the program files of OpenOlat. For hosted instances, the provider places the image in the theme. If you run OpenOlat yourself, place it as `meta/socialpreview.jpg` or `meta/socialpreview.png` in the folder of the theme; 1200 x 630 pixels are recommended. If both files are present, OpenOlat uses the JPG. OpenOlat reads the image at startup and when the system layout changes; an image placed later therefore appears after the next restart of OpenOlat. What else the preview shows is described under [Page titles and link preview in the web catalog](Modules_OAI.md#web_catalog_preview). [:octicons-tag-16:{ title="from Release 21.1.3 (OO-10078)" }](https://track.frentix.com/issue/OO-10078)

If a theme that is already loaded has been changed on the server, browsers often still show the old version from their cache. With the "Force reload of all static resources" button, all browsers load the files of the theme again. [:octicons-tag-16:{ title="from Release 12.3 (OO-3235)" }](https://track.frentix.com/issue/OO-3235)

## Company or Institution Logo Section [:octicons-tag-16:{ title="from Release 10.0 (OO-1167)" }](https://track.frentix.com/issue/OO-1167){:target="_blank"}

So that people recognise your organisation on every page, upload your own logo as a PNG file of up to 1 MB. OpenOlat shows it in the top-left corner of the main navigation, embedded in the selected theme. Without your own logo, the OpenOlat logo appears.

You also define where a click on the logo leads: to the landing page or to a target URL of your choice. In the field for the alternative text, you enter the text that appears in place of the logo.

## Footer Properties Section

In this section, you define the text of the footer in the bottom-right corner and the target URL that a click on the footer leads to. OpenOlat automatically converts email and web addresses in the text into clickable links. If the text contains such an address, it can conflict with the target URL of the footer.

[To the top of the page ^](#layout)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Accessibility: Colors >](../../manual_user/basic_concepts/Accessibility_Colors.md)<br>
[Catalog 2.0: Overview >](../../manual_user/area_modules/catalog2.0/index.md)<br>
[Module SEO / OAI-PMH metadata >](Modules_OAI.md)

**Further reading**<br>
[Customizing: Overview >](Customizing/index.md)<br>
[Design possibilities of courses and course elements >](../../manual_user/learningresources/Design_possibilities_of_courses_and_course_elements.md)<br>
[Module Course >](Modules_Course.md)

[To the top of the page ^](#layout)
