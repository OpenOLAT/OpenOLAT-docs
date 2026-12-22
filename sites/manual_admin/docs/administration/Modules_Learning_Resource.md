# Module Learning resource {: #learning_resource}

## Profile

Name | Learning resource
---------|----------
Available since | Release 10.0 (2014)
Controls | Functions that courses and other learning resources have in common, for example comment, rating and request membership: [Learning resources: General information](../../manual_user/learningresources/General_Information/index.md)
Specialty / Note | In older releases, the menu item is called "Repository". [:octicons-tag-16:{ title="from Release 20.3 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

## What is the "Learning resource" module for? {: #purpose}

In the module Learning resource, system administrators define system-wide settings and defaults for courses and other learning resources, for example for comment, rating and requesting membership. You find the module in the system administration under:<br>
`Administration > Modules > Learning resource`

![Path to the Learning resource module via the entries Modules and Learning resource, in the Settings tab the checkboxes Comment, Rating and Request membership are highlighted](assets/modules_learning_resource_tab_settings_v3_en.png){ class="shadow lightbox" title="Settings tab in the Learning resource module · 2026.12.22" }

[To the top of the page ^](#learning_resource)

---

## Settings tab {: #tab_settings}

The "Settings" tab contains the sections Settings, Default setting, Notification and Default role priority.

### Settings section {: #section_settings}

In the "Settings" section, system administrators switch functions on or off for all courses: the scope "In preparation", "Comment", "Rating" and "Request membership". Under "Taxonomy", they select the taxonomies for the catalog. The following sections describe what each setting does.

### Scope "In preparation" under "Courses" {: #in_preparation}

If the checkbox is ticked, participants see the pre-selection "In preparation" under "Courses" with the courses that are not published yet:

![Scope "In preparation" activated, one course in preparation in the list](assets/modules_learning_resource_tab_settings_section_v1_en.png){ class="shadow lightbox" title="Courses area" }

### Course search {: #course_search}

The [course search](../../manual_user/basic_concepts/Search_in_Course.md) is configured per course, not in this module. Course owners activate it under `Course > Administration > Settings > Tab "Toolbar"`. The "Course search" button then appears in the toolbar of the course.

![Course search checkbox activated and highlighted](assets/modules_learning_resource_course_search_setting_v1_en.png){ class="shadow lightbox" title="Toolbar tab of the course settings" }

How course owners activate the course search and the other toolbar tools is described on the page [Toolbar](../../manual_user/learningresources/Course_Settings_Toolbar.md#show_icons).

[To the top of the page ^](#learning_resource)

---

### Comment {: #comment}

On the info page of a course, users can write a comment. They open the info page in the course via the link "Info page" in the toolbar.

![Info page button highlighted](assets/modules_repository_course_info_v1_en.png){ class="shadow lightbox" title="Toolbar of a course" }

For this, the info page shows an input field at the bottom.

![Highlighted Comments area with the input field "Leave a comment..."](assets/modules_repository_course_comment_v2_en.png){ class="shadow lightbox" title="Info page of a course · 2026.10.30" }

Whether the input field appears, system administrators switch on or off system-wide in this module with the checkbox "Comment".

[To the top of the page ^](#learning_resource)

---

### Rating {: #rating}

On the info page of a course, users can also rate the course with stars. The stars are in the area "Rating".

![Highlighted Rating with five clickable stars](assets/modules_repository_course_review_v2_en.png){ class="shadow lightbox" title="Info page of a course · 2026.10.30" }

Whether the stars for rating a course appear, system administrators switch on or off system-wide in this module with the checkbox "Rating".

[To the top of the page ^](#learning_resource)

---

### Request membership {: #request_membership}

If someone opens a course to which they do not have access, a notice appears with the button "Request membership". A click on it sends an e-mail to all owners of the course.

![Request membership button next to Back](assets/modules_repository_request_membership_v1_en.png){ class="shadow lightbox" title="Notice page for people without membership" }

Whether the button appears, system administrators switch on or off system-wide in this module with the checkbox "Request membership".

[To the top of the page ^](#learning_resource)

---

### Taxonomy [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9214)" }](https://track.frentix.com/issue/OO-9214){:target="_blank"} {: #taxonomy}

If you select a taxonomy under "Taxonomy", its structure is available in the catalog. For this, the taxonomy must first be created and set up.

!!! tip "Prerequisite"
    You create taxonomies in the system administration under `Administration > Modules > Taxonomy`.

Here you select the taxonomies of the catalog. The [Catalog module](Modules_Catalog_2.0.md#tab_settings) only shows them as links in the "Settings" tab under "Taxonomy".

Launchers are the configurable sections of the launch page of the catalog; a launcher of the type "Taxonomy level" shows the levels of a taxonomy ([Launcher type "Taxonomy level"](Modules_Catalog_2.0.md#tab_start_page)). As long as a launcher of the catalog uses a taxonomy, it stays selected here. Attempting to deselect it shows the message "The taxonomy is still used in a launcher of the catalog and therefore cannot be deselected."

How you create and configure taxonomies is described on the page [Module Taxonomy](Modules_Taxonomy.md).

[To the top of the page ^](#learning_resource)

---

### Default setting section [:octicons-tag-16:{ title="from Release 10.4 (OO-1811)" }](https://track.frentix.com/issue/OO-1811){:target="_blank"}

#### Participants can leave {: #allow_leaving_courses}

With this option, you specify whether participants may leave new courses on their own. Existing courses keep their setting. How participants leave a course is described in [Access configuration](../../manual_user/learningresources/Access_configuration.md#leave_learning_resource). The following options are available:<br>
**At any time**<br>
**After course end date or status "Finished"**<br>
**Never**

!!! tip "Course-specific"
    Course owners adjust the default for their course under:<br>
    `Course > Administration > Settings > Tab "Share"`

[To the top of the page ^](#learning_resource)

---

### Notification section [:octicons-tag-16:{ title="from Release 17.2.4 (OO-6739)" }](https://track.frentix.com/issue/OO-6739){:target="_blank"} {: #notification}

Owners should learn when the status of their learning resource changes. For this, there is the subscription "Notify owner of status change for learning resources".

#### Subscription {: #subscription}

With the checkbox "Notify owner of status change for learning resources", you define whether OpenOlat also sets up the subscription for the owners when a new course or another learning resource is created in the authoring area. Already existing subscriptions remain unaffected.<br>
You switch all existing subscriptions on or off with the buttons "Activate existing subscriptions" and "Deactivate existing subscriptions".

[To the top of the page ^](#learning_resource)

---

### Default role priority section [:octicons-tag-16:{ title="from Release 20.1.2 (OO-8795)" }](https://track.frentix.com/issue/OO-8795){:target="_blank"}

This setting defines the order in which roles are prioritized when a member has multiple roles when accessing the learning resource. The top role in the list has the highest priority. System roles always have a lower priority than member roles.

The list contains the member roles Owner, Coach and Participant. If a person has none of these roles, OpenOlat opens the learning resource in a system role. The order of the system roles is fixed and cannot be changed: Principal, Course planner, Learning resource manager, CPL master coach, Administrator. For example, a person without a member role who is Principal and Learning resource manager starts in the role Principal and uses the [role change](../../manual_user/learningresources/General_Information/index.md#role_change) in the toolbar to switch to the role Learning resource manager.

[To the top of the page ^](#learning_resource)

---

## Access tab {: #tab_accesss}

The "Access" tab contains the sections Access and Status "Finished".

### Access section [:octicons-tag-16:{ title="from Release 21.0 (OO-9576)" }](https://track.frentix.com/issue/OO-9576) {: #section_access}

Anyone who is an owner or coach in a course (a learning resource) finds that learning resource in the "Coaching" site. Under "My courses", only the learning resources in which the person is a participant are listed. In the "Access" section, you see how the two sites are set up, and you can show a notice about it.

![My courses and Coaching (Coaching Tool) each enabled for registered users, below them the button Open site settings](assets/modules_learning_resource_tab_access_v3_en.png){ class="shadow lightbox" title="Access tab in the Learning resource module · 2026.10.09" }

### Show hint in "Courses" {: #coaching_hint}

If this switch is on, owners and coaches receive a notice under "Courses" about the effects of the access setting.

![Toggle button Show hint in "Courses" switched on](assets/modules_learning_resource_tab_access_hint_v1.png){ class="shadow lightbox" title="Access tab in the Learning resource module" }

![Notice box for coaches/owners with the link To the coaching area](assets/Modules_Learning_Resource_user_hint_v1.png){ class="shadow lightbox" title="Courses area" }

### Overview of access settings for sites {: #site_access_overview}

Whether the sites "My courses" and "Coaching" appear in the main navigation and who sees them can be read in the "Overview of access settings for sites". In the rows "My courses" and "Coaching" ("Coaching Tool"), it shows whether the site is enabled and which accounts can reach it, for example "Enabled | Registered users without guests/external users". The page [Sites and modules >](../../manual_user/area_modules/index.md) describes what a site is.

Via the button "Open site settings" you go directly to the "Sites" page of the system administration:<br>
`Administration > Customizing > Sites`

There you define the order of the sites in the main navigation and for which roles they are visible. You can also deactivate the site "My courses" there. The site "Coaching" stays enabled there as long as "My courses" only shows the learning resources in which the person is a participant. This is how OpenOlat is set by default: owners and coaches then find their learning resources only in the coaching, which is why the checkbox "Enabled" is greyed out for the site "Coaching". This basic setting belongs to the server configuration of the instance, not to the system administration. More on this: [Customizing: Sites >](Customizing_Sites.md#sites)

!!! note "Access to the setting"
    Only system administrators can open and change this page.

[To the top of the page ^](#learning_resource)

---

### Status "Finished" section [:octicons-tag-16:{ title="from Release 21.0 (OO-9298)" }](https://track.frentix.com/issue/OO-9298)

Here you define system-wide what access participants have to a course or a learning resource in the status "Finished". This setting is the default for all courses and can be overridden per course.

* **Read-only:** The content is still available to participants in read-only mode.
* **No access:** Participants no longer have access to the content. When they open it, a notice appears referring them to the responsible contact person.

Course owners overwrite the setting for their course under:<br>
`Course > Administration > Settings > Tab "Options"`

[To the top of the page ^](#learning_resource)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[General Information >](../../manual_user/learningresources/General_Information/index.md)<br>
[Search in a course >](../../manual_user/basic_concepts/Search_in_Course.md)<br>
[Toolbar >](../../manual_user/learningresources/Course_Settings_Toolbar.md)<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Access configuration >](../../manual_user/learningresources/Access_configuration.md)<br>
[Sites and modules >](../../manual_user/area_modules/index.md)<br>
[Customizing: Sites >](Customizing_Sites.md)

**Further reading**<br>
[Coaching - Overview >](../../manual_user/area_modules/Coaching/index.md)<br>
[Course Settings - Tab Options >](../../manual_user/learningresources/Course_Settings_Options.md)

[To the top of the page ^](#learning_resource)
