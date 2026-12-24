# Information and settings for items in the Media Center {: #media_center_items}

So that you can find, describe and share a media item in the Media Center, you enter information and settings for each media item. To do this, open the Media Center and click on the desired media item:<br>
`Personal menu > Media Center > "Media item"`

A view opens with the tabs described below:

* Overview
* Metadata
* Uses
* Shares


## Tab Overview {: #media_center_overview}

The tab "Overview" shows the details Type, Created by, Date and Size. Depending on the media item, further details follow, such as License, Tags and "Subjects". If the media item is embedded in pages or portfolios, the row "Used in" names these places. If it is shared, the row "Share" shows the users, groups, courses or organisations you share it with. Here you also view the activity log, create a new version or replace the image.

![Overview tab of an image with Type, Created by, Date, Size, License, Tags, Subjects, Used in and Share, below it the collapsed activity log: the facts at a glance](assets/media_center_items_tab_overview_v2_en.png){ class="shadow lightbox" title="Overview tab of a media item · 2026.12.07" }


### Activity log {: #media_center_activitylog}

In the activity log you see who edited the media item and when.

![Highlighted, expanded activity log with the period tabs Last 7 days to All and one entry Uploaded with date, version and user: shows who edited the media item and when](assets/media_center_items_tab_overview_activity_v1_en.png){ class="shadow lightbox" title="Activity log in the Overview tab · 2026.12.01" }


### "Create new version" and "Replace image" [:octicons-tag-16:{ title="from Release 18.0.0 (OO-6986)" }](https://track.frentix.com/issue/OO-6986){:target="_blank"} {: #media_center_versioning}

If you want to save work steps or intermediate stages of a media item, create a new version with "Create new version". You can switch back to an older version at any time.

In contrast, "Replace image" replaces the image in the current version. All other metadata and settings (e.g. shares) remain unchanged.


![Highlighted buttons Create new version and Replace image at the top right of the Overview tab of an image: both ways to change the image](assets/media_center_items_tab_overview_new_version_v1_en.png){ class="shadow lightbox" title="Overview tab of an image · 2026.12.01" }



### Download or delete {: #media_center_download}

Using the 3-dot menu at the top right, you download the media item from the Media Center. If you are the owner, you can also delete your media item.

![Highlighted, opened 3-dot menu with Download and Delete at the top right above the tabs of a media item: where to find both actions](assets/media_center_items_tab_overview_download_v1_en.png){ class="shadow lightbox" title="3-dot menu of a media item · 2026.12.01" }


[To the top of the page ^](#media_center_items)

---


## Tab Metadata [:octicons-tag-16:{ title="from Release 18.0.0 (OO-7060)" }](https://track.frentix.com/issue/OO-7060){:target="_blank"} {: #media_center_metadata}

With metadata you describe a media item so that you and others find it and use it correctly. The following entries are available:

* a title that differs from the file name
* tags for keyword indexing and a better overview
* subjects in the field "Subjects", see [Taxonomy: Subjects](Taxonomy_Concept/Taxonomy_Subjects.md)
* a description
* an "alt text" for draw.io files or images/graphics. This is particularly relevant for screen readers.
* a license specification, such as "CC BY-NC-SA"
* the person or organisation granting the license, in the field "Licensor". The field appears as soon as a license is selected.
* a source reference

The form shows the filename for information only, you cannot change it here.

Which metadata are available depends on the media type. All entries can be changed later.

![Metadata form of an image with the fields Title, Filename, Tags, Subjects, Description, Alt-Text, License, Licensor and Source: everything that describes the media item in one form](assets/media_center_items_tab_metadata_v1_en.png){ class="shadow lightbox" title="Metadata tab of an image · 2026.12.01" }


### Generate metadata with AI [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9355)" }](https://track.frentix.com/issue/OO-9355){:target="_blank"} {: #metadata_ai}

The AI suggests metadata for an image in two ways: you trigger the suggestions yourself with a button, or OpenOlat adds them in the background when you upload a new image. Both ways require that the AI feature "Image Description Generator" is switched on in the [AI module](../../manual_admin/administration/External_Tools_AI.md). System administrators set up the AI module in the system administration.

When uploading images and in the metadata dialog, the button "Generate metadata with AI" is available, regardless of your personal AI settings. Clicking it fills title, description, alt text and tags with AI-generated suggestions. A notice in the form indicates that the metadata has been generated with AI. Review the suggestions before saving and adjust them if necessary. AI image analysis is not available for SVG images.

If the AI detects what the image is about, it also assigns a subject to the media item. If the [automatic assignment by AI](../../manual_admin/administration/Modules_Taxonomy.md#ai_matching) is set up, it finds the subject that matches in content even without an identical wording. Without this setup, the assignment only finds a subject with an identical wording. If the field "Subjects" stays empty after "Generate metadata with AI", the Media Center has no taxonomy to choose from, or no taxonomy level matches the image. The AI only selects the subject from the taxonomies that the Media Center uses. These are the taxonomies that system administrators select in the system administration under `Administration > Modules > Media Center` in the field "Linked taxonomies". If none is selected there, the Media Center uses the taxonomies of the learning resources.

Fields that are already filled in are retained during generation; the title is only replaced if it is empty or corresponds to a file name.

![Subject Astronomy set by the AI, together with the notice about the AI generation and the triggering button](assets/media_center_items_ai_v2_en.png){ class="shadow lightbox" title="Dialog Add media file" }

When you upload a new image, in the Media Center with "Add media file" as well as in the element [Image](Content_Editor/Editor_Add_Content.md#image) of the Content Editor, OpenOlat additionally adds missing metadata in the background with AI. After saving, OpenOlat reports: "The image metadata is generated with AI in the background and will be added automatically in a few moments." This way only runs if the AI image descriptions are switched on for you, see [segment "AI settings"](../personal_menu/Settings.md#tab_ai_settings). It is skipped if you have already used the button "Generate metadata with AI" in the same form [:octicons-tag-16:{ title="from Release 21.1 (OO-9784)" }](https://track.frentix.com/issue/OO-9784){:target="_blank"}.

During the [Markdown import into the Content Editor](Content_Editor/Editor_Import.md#import_images) you decide with the switch "Generate image metadata with AI" in the import dialog whether OpenOlat generates the metadata of the imported images in the background with AI [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9356)" }](https://track.frentix.com/issue/OO-9356){:target="_blank"}.

[To the top of the page ^](#media_center_items)

---


## Tab Uses {: #media_center_uses}

Before you change or delete a media item, you see in the tab "Uses" where it is embedded. Clicking the entry in the column "Use" opens the place where the media item is embedded, clicking the entry in the column "Resource" opens the learning resource.

![Table in the Uses tab with one entry: use Page, resource a course, user, version Latest, status Valid: shows where the media item is embedded before you change it](assets/media_center_items_tab_uses_v1_en.png){ class="shadow lightbox" title="Uses tab of a media item · 2026.12.01" }

[To the top of the page ^](#media_center_items)

---


## Tab Shares [:octicons-tag-16:{ title="from Release 18.0.0 (OO-7061)" }](https://track.frentix.com/issue/OO-7061){:target="_blank"} {: #media_center_share}

In the tab "Shares" you define who may use a media item. With "Add share" you choose the target: User, Group, Course or Organisation. Which targets are available to you depends on your role and is defined by system administrators in the [module Media Center](../../manual_admin/administration/Modules_Media_Center.md#shares). In the default setting, persons who only have the role "User" share a media item with groups only. Authors and learning resource managers also share it with individual users and with courses, administrators also with organisations. If you switch on editing for a share in the column "Editable", several persons work on the media item together.


![Shares tab with the targets User, Group, Course and Organisation and one share with Editable switched on: who may use and edit the media item](assets/media_center_items_tab_share_v1_en.png){ class="shadow lightbox" title="Shares tab of a media item · 2026.12.07" }


[To the top of the page ^](#media_center_items)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Taxonomy: Subjects >](Taxonomy_Concept/Taxonomy_Subjects.md)<br>
[External tools: AI module >](../../manual_admin/administration/External_Tools_AI.md)<br>
[Module Taxonomy >](../../manual_admin/administration/Modules_Taxonomy.md)<br>
[Content Editor: Add content >](Content_Editor/Editor_Add_Content.md)<br>
[Content Editor: Import >](Content_Editor/Editor_Import.md)<br>
[Personal Configuration: Settings >](../personal_menu/Settings.md)<br>
[Module Media Center >](../../manual_admin/administration/Modules_Media_Center.md)

**Further reading**<br>
[Media Center Concept >](Media_Center_Concept/index.md)<br>
[User tools: Media Center >](../personal_menu/Media_Center.md)<br>
[Working with media files >](Working_with_Media_Files.md)

[To the top of the page ^](#media_center_items)
