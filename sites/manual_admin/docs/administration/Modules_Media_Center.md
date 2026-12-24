# Module Media Center {: #module_media_center}

## Profile

Name | Media Center
---------|----------
Available since | Release 18.0 (2023)
Controls | Licence requirement, taxonomies and shares of the media in the [Media Center](../../manual_user/personal_menu/Media_Center.md)

## What is the "Media Center" module for? {: #purpose}

In the Media Center, everyone stores their media and reuses them in pages, forms and portfolios. With this module you define whether new media need licence information, from which taxonomies media get their subjects, and in which ways which roles may share media.

System administrators configure the Media Center in the System Administration under:<br>
`Administration > Modules > Media Center`

![Path to the Media Center module via the entries Modules and Media Center, on the right all settings on one page: Licenses, Taxonomy and Shares](assets/modules_media_center_admin_v3_en.png){ class="shadow lightbox" title="Media Center module in the system administration · 2026.12.22" }

You set the quota (storage space) of the Media Center in the System Administration under:<br>
`Administration > Core configuration > Files and folders > Segment "Quotas"`

See also [Files and folders](Files_and_Folders.md#files_and_folders_quotas).<br>
[To the top of the page ^](#module_media_center)

---

## Licenses {: #licences}

If every new medium in the Media Center must carry licence information, make the licence a mandatory field here. To do so, activate the checkbox "Force license check on new media". It takes effect when the Media Center is selected under "Activate licenses in" in the System Administration under `Administration > Core configuration > Licenses`.

[More on the usage of licences >](Licenses.md)<br>
[To the top of the page ^](#module_media_center)

---


## Taxonomy {: #taxonomy}

To sort and filter media in the Media Center by subject, media get subjects: taxonomy levels from the taxonomies that the Media Center uses. In the metadata of a medium, the field for this is called "Subjects". Since OpenOlat can manage multiple taxonomies at the same time, system administrators define in the "Taxonomy" section in the "Linked taxonomies" field which taxonomies the Media Center uses. If no taxonomy is selected there, the Media Center uses the taxonomies that are selected in the system administration under `Administration > Modules > Learning resource` in the "Taxonomy" field. If none is selected there either, no subjects are available in the Media Center.

The same taxonomies apply in three places: in the "Subjects" field, in the "Subject paths" filter of the Media Center and for the AI when it suggests a subject for an image. What the AI requires for this is described on the page [Module Taxonomy](Modules_Taxonomy.md#ai_matching).

Further information can be found on the page [Module Taxonomy](Modules_Taxonomy.md). How the areas choose their taxonomy is explained on the page [Taxonomy: Areas](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md) in the user manual.

[To the top of the page ^](#module_media_center)

---


## Shares [:octicons-tag-16:{ title="from Release 18.1 (OO-7274)" }](https://track.frentix.com/issue/OO-7274) {: #shares}

Content stored in the Media Center can be shared for others to use. System administrators define in the section "Shares" which sharing options are available to authors and other roles.

For "With user", "With group" and "With course" you choose "All" or "Specific roles" in each case. With "All", all users may share this way, even without an additional role. With "Specific roles", you select the roles author, learning resource manager and administrator individually. "With organisation" is only open to the roles learning resource manager and administrator, which you select there individually.

| My role           | If "With user"<br>is allowed by an admin | If "With course" <br>is allowed by an admin | If "With group" <br>is allowed by an admin | If "With organisation" <br>is allowed by an admin |
| ----------------- | ---------------------| ------ | ------ | ------------ |
| I am user (without additional roles)| I can give co-users access, when they belong to org units where they are authorised to use the media center. | I can give co-users access in all courses, where the co-user is an owner. | I can give co-users access in all groups if the co-users are group members. | Sharing media files is not possible |
| I am author       | I can give co-users access, when they belong to org units where they are authorised to use the media center. | I can give co-users access in all courses, where the co-user is an owner. | I can give co-users access in all groups if the co-users are group members. | Sharing media files is not possible |
| I am learning resource manager | I can give co-users access, when they belong to org units where they are authorised to use the media center. | I can give co-users access in all courses in org units, where the co-user is authorised to use the media center. | I can give co-users access in all groups if the co-users are group members. | I can give co-users access in all organisations where the co-user is authorised to use the media center. |
| I am administrator  | I can give co-users access, when they belong to org units where they are authorised to use the media center.| I can give co-users access in all courses in org units, where the co-user is authorised to use the media center. | I can give co-users access in all groups. | I can give co-users access in all organisations where the co-user is authorised to use the media center. |


[To the top of the page ^](#module_media_center)

---


## Further information {: #further_information}

[Files and folders >](Files_and_Folders.md)<br>
[Licenses >](Licenses.md)<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Taxonomy: Areas >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.md)<br>
[Media Center Concept >](../../manual_user/basic_concepts/Media_Center_Concept/index.md)<br>
[User tools: Media Center >](../../manual_user/personal_menu/Media_Center.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)

[To the top of the page ^](#module_media_center)

