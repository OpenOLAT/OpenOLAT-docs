# Configure a blog in the course element {: #blog_configuration}

You configure a blog in two places: in the course element and in the learning resource. In the course element you define which blog appears in the course and who moderates it and creates entries (blog posts). This page describes the course element. What applies to the blog in all courses, you define in the learning resource, see [Blog: Administration](Blog_Administration.md).

If a blog is to be reachable everywhere in the course via an icon in the toolbar instead of as an item in the course menu, you embed it via the course toolbar. As an [owner](../basic_concepts/Roles/index.md#owner) of the course, switch on the checkbox "Blog" under `Course > Administration > Settings > Tab "Toolbar"` and select a blog learning resource with "Select". If there is none yet, create a new one in the same dialog, see [Toolbar](Course_Settings_Toolbar.md#blog). In this blog, owners and [coaches](../basic_concepts/Roles/index.md#coach) of the course create and moderate the entries. Participants read the entries, comment on them if the option "Posts are commentable" is switched on in the learning resource, and rate them if the option "Posts are rateable" is switched on. If participants are to write entries themselves, embed the blog as a course element. A course can have both: a blog in the toolbar and additionally "Blog" course elements.

## Configuration in the "Blog" course element {: #blog_configuration_course_element}

After you have inserted a course element "Blog" in the course editor, you will find the configurations for the learning resource and user rights in the tab "Blog learning content" of the course element:<br>
`Course > Administration > Course editor > Course element "Blog" > Tab "Blog learning content"`

You define the display of the course element in the tab "Layout". Who sees and can open the course element when is controlled, depending on the course type, in the tabs "Visibility" and "Access" (conventional courses) or in the tab "Learning path" (learning path courses).

![Default values of a new course element: no information of the learning resource shown, coaches moderate, coaches and participants create entries](assets/blog_configuration_tab_content_v3_en.png){ class="shadow lightbox" title="Blog learning content tab in the course editor · 2026.12.17" }



### Select blog

If no blog is assigned to the course element yet, you choose one of four ways:

* **Select:** You select an existing blog learning resource from the authoring area.
* **Create:** You create a new blog learning resource.
* **Import:** You import a blog that is available as an export file from OpenOlat.
* **Embed via URL:** You embed an external blog.

With "Select", the dialog "Select blog" opens. It first shows the view "My blogs" with all blogs you own. Click the row of a blog and then "Select" to assign the blog to the course element. Which blogs the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

You embed an external blog with "Embed via URL" through the address of its feed, that is the address at which the external blog provides its entries, for example as an RSS feed. The feed must be reachable via the public internet, because OpenOlat retrieves it from the server. If the "SSRF mitigation" protection is switched on in the system administration under `Administration > Login > Security`, OpenOlat does not retrieve a feed from the local network, for example from a server in the network of your organisation, see [Security](../../manual_admin/administration/Login_Security.md#ssrf). [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310){:target="_blank"}

Once a blog is assigned, you exchange it for another blog learning resource with "Replace". With "Preview" you look at the blog, with "Edit learning resource" you open the blog learning resource directly. Owners of the blog, learning resource managers and administrators see the button "Edit learning resource". With the arrow next to "Replace" you put a newly created, imported or via URL embedded blog in place of the blog.

The box of the assigned blog shows the number of entries, for an external blog the URL, and whether "Posts are rateable" and "Posts are commentable" are switched on. You define these options in the learning resource, which you open with "Edit learning resource": `Blog > Administration > Settings > Options`, see [Blog: Administration](Blog_Administration.md#tab_options).

![Assigned blog with entries and options, buttons Preview and Replace, menu with Create, Import and Embed via URL, link Edit learning resource](assets/blog_configuration_replace_v1_en.png){ class="shadow lightbox" title="Select blog section in the Blog learning content tab · 2026.11.06" }


!!! info "Important"

    You embed an external blog if you already run a blog independently of OpenOlat or if you want to bring a well-known blog into your course as content or a basis for discussion. The entries are then created in the external blog. In OpenOlat, readers rate them with stars and comment on them if "Posts are rateable" and "Posts are commentable" are switched on in the learning resource.

    A blog learning resource contains either its own entries or an external blog. The type results from how the learning resource is created: "Create" produces a blog for its own entries, "Embed via URL" an external blog. The type remains afterwards. To switch, replace the learning resource in the course element with "Replace".


### Metadata configuration

With "Show description", "Show title" and "Show image" you define which information of the blog learning resource the course element shows. You maintain the information itself in the learning resource under `Blog > Administration > Settings > Info`, see [Blog: Administration](Blog_Administration.md#tab_info).


### User rights [:octicons-tag-16:{ title="from Release 15.0 (OO-4417)" }](https://track.frentix.com/issue/OO-4417) {: #blog_configuration_permissions}

In the section "User rights" you define who moderates the blog and who creates entries. This way you use the blog to inform the participants, or you open it as a shared blog in which the participants write themselves. Owners of the course always have all rights in the blog. [Guests](../basic_concepts/guest_access.md) only read the blog. In this section the user interface calls the entries "items".

Because the same blog learning resource can be embedded in several courses and course elements, the user rights apply per course element. In one course, for example, the coaches moderate, in the other they do not.

!!! info "Important"

    In older course elements of a conventional course, access rules still control the rights. Then the section "User rights" is missing, and the tab "Access" shows the access rules "Moderate", "Read and write" and "Read only". With "Delete" in the tab "Access" you remove the access rules, after a confirmation in the dialog "Delete access rules". The tab "Access" then shows the usual access settings again, and the tab "Blog learning content" shows the section "User rights". Then define anew in this section who moderates and who creates entries.

### Moderator {: #moderator}

Moderators edit and delete all entries of the blog and create entries themselves, see [Blogging](../learningresources/Blog_Blogging.md#blog_blogging_moderate). Whoever has created an entry edits and deletes it themselves, even without this right.

With the checkbox "Coaches" you grant the right to the coaches of the course. For a new course element the checkbox is switched on. Owners of the course always moderate, regardless of the checkbox.

With the switch "Show advanced configuration" you grant the right specifically. The checkbox is then replaced by a table in which each row names a role, a person or a group. With "Add roles", "Add users" and "Add groups" you add a role, individual members of the course regardless of their role, or groups of the course. "Add roles" offers the same roles as the checkboxes. With "Start date" and "End date" you limit the right per row to a period; if a field stays empty, the right applies without a start or without an end. With "Delete" you remove a row. "Add groups" appears as soon as the course has groups.

If you switch the switch off again, confirm this in the dialog "Disable advanced configuration". Afterwards only the roles without a period remain, OpenOlat removes the rows for persons and groups.

![Advanced configuration of the moderator with the buttons Add roles and Add users, below it the role Coaches with empty fields Start date and End date](assets/blog_configuration_tab_content_moderator_v2_en.png){ class="shadow lightbox" title="User rights section in the Blog learning content tab · 2026.12.17" }

### Create items {: #create_entries}

You define who creates entries in the blog with the checkboxes "Coaches" and "Participants". For a new course element both are switched on. Owners of the course and moderators always create entries.

"Create items" appears as soon as a blog with its own entries is assigned to the course element. The entries of an external blog are created outside of OpenOlat. "Moderator" is available from the start.

With the switch "Show advanced configuration" you also add roles, individual members or groups of the course here and limit the right per row with "Start date" and "End date" to a period.

![Advanced configuration for Create items with the roles Coaches and Participant, each with fields for Start date and End date](assets/blog_configuration_tab_content_rights_v2_en.png){ class="shadow lightbox" title="User rights section in the Blog learning content tab · 2026.12.17" }


## Settings of the blog learning resource {: #learningresource_settings}

Whether entries can be rated and commented on and whether the owners of the blog and of the courses that embed it receive an e-mail for every new comment, you define in the learning resource under `Blog > Administration > Settings`. These settings apply in all courses that embed the blog. The tabs are described on the page [Blog: Administration](Blog_Administration.md).


## Further information {: #further_information}

**Mentioned on this page**<br>
[Blog: Administration >](Blog_Administration.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)<br>
[Toolbar >](Course_Settings_Toolbar.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Security >](../../manual_admin/administration/Login_Security.md)<br>
[Roles and Rights: Guest access >](../basic_concepts/guest_access.md)<br>
[Blogging >](../learningresources/Blog_Blogging.md)

**Further reading**<br>
[Create a blog >](../learningresources/Blog_Create.md)<br>
[How do I create a blog? >](../../manual_how-to/blog/blog.md)<br>
[Course Element "Blog" >](../learningresources/Course_Element_Blog.md)<br>
[Blog: Overview >](Blog/index.md)<br>
[Access configuration >](../learningresources/Access_configuration.md)<br>
[Members management >](../learningresources/Members_management.md)

[To the top of the page ^](#blog_configuration)