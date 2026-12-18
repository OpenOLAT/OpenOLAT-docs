# How do I create a wiki? {: #how_do_i_create_a_wiki}

In a wiki, you and your participants write articles together that everyone in the course reads. These instructions take you in five steps from the new course element to the published wiki with its first articles.

## Requirements

You embed the wiki in an OpenOlat course that you may edit in the course editor, for example as owner of the course. How to set up a course is described under ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md).

---

## Step 1: Open course editor and insert wiki course element

a) Click "Authoring" in the main navigation and search the "My courses" tab for the course that gets the wiki.

![In Authoring you narrow down the list in the My courses tab with a search term to the course that gets the wiki](assets/wikis_authoring_v1_en.png){ class="shadow lightbox" title="Authoring · 2026.12.18" }

b) Open the course and then the course editor: `Course > Administration > Course editor`

c) In the course menu, select the course element below which the wiki should appear. OpenOlat always inserts new course elements below the selected course element.

d) Click "Insert course elements" at the top of the course editor and select "Wiki" in the list. The field "Quick-Add" in the toolbar is faster: Type "Wiki" and select the entry.

OpenOlat adds the course element to the course right away.

e) Enter a suitable "Title" in the tab "Title and description" and save the course element.

!!! info "Important"

    You can publish the course element as soon as it has a wiki (step 2). Until then, the course editor reports an error for the course element.

---

## Step 2: Create a wiki (learning resource)

a) Switch to the tab "Wiki learning content". For a new course element, the tab shows "No wiki learning resource has been selected yet" with three buttons:

* **"Select"**: You select a wiki that already exists as a learning resource. How the dialog "Select wiki" works is described under [Selecting a learning resource](../../manual_user/learningresources/General_Configuration_of_Course_Elements.md#select_learning_resource).
* **"Create"**: You create a new wiki.
* **"Import"**: You upload a wiki that is available to you as a file, for example from an export.

These instructions assume a new wiki.

b) Click "Create".

![The course element without a wiki shows the three ways Select, Create and Import in the Wiki learning content tab](assets/wikis_tab_learning_content_v1_en.png){ class="shadow lightbox" title="Course element Wiki in the course editor · 2026.12.17" }

c) In the dialog "Create wiki", enter a "Title" for the wiki and click "Create".

OpenOlat creates the wiki as a learning resource and embeds it in the course element right away. You are owner of the new wiki.

!!! tip "Tip"

    You can also create a wiki in Authoring first and embed it afterwards with "Select" in the tab "Wiki learning content". This way you embed the same wiki in several courses. What makes a wiki a learning resource is described under [Wiki](../../manual_user/learningresources/Wiki.md).

---

## Step 3: Set user rights

a) In the tab "Wiki learning content", you set in the section "User rights" under "Edit articles" whether "Coaches" and "Participants" edit articles and create new ones. By default, both checkboxes are ticked. Owners of the course can always edit. The switch "Show advanced configuration" shows further fields: There you grant the right also to single users or groups, and on request only from "Start date" to "End date".

![In the User rights section of the Wiki learning content tab you define whether coaches and participants edit articles](assets/wikis_user_rights_v1_en.png){ class="shadow lightbox" title="Course element Wiki in the course editor · 2026.12.18" }

b) Publish the course. Afterwards the wiki is listed in the course menu. Participants see it as soon as the course has the status "Published" (step 5).

---

## Step 4: Fill wiki with content (articles)

### a) Edit learning resource

In the course editor, select the wiki course element and click "Edit learning resource" in the tab "Wiki learning content". OpenOlat opens the wiki in the same window.

The button "Edit learning resource" is shown to owners of the wiki, learning resource managers and administrators. Whoever created the wiki in step 2 is owner. Further owners, for example the other owners of the course, are added by an owner of the wiki in the wiki under `Administration > Members management` with "Add member" and the role "Owner".

![In the Wiki learning content tab with the selected wiki, Edit learning resource opens the wiki for editing](assets/wikis_edit_resource_v1_en.png){ class="shadow lightbox" title="Course element Wiki in the course editor · 2026.12.17" }

!!! info "Note on wiki syntax"

    You format the text of an article with wiki syntax, for example `'''bold'''` or `[[Page name]]` for a link to another page of the wiki. The buttons above the editor insert these characters for you.

    When you edit a page (tab "Edit page", see b), the button "Help" to the right above the editor opens the manual page on the course element Wiki. There, the section [Wiki Syntax](../../manual_user/learningresources/Course_Element_Wiki.md#wiki-syntax) explains the syntax.

    ![The Help button opens the explanations of the wiki syntax](assets/wikis_help_button_v1_en.png){ width="53" class="shadow lightbox" title="Wiki, Edit page tab · 2026.12.18" }


### b) Start page on the first edit

On the first edit, the wiki opens the start page "Index" in the tab "Edit page". Write a text for the start page and click "Save" at the bottom of the editor.

![When you edit the wiki for the first time, it opens the start page Index in the Edit page tab, Save keeps the text](assets/wikis_index_edit_v1_en.png){ class="shadow lightbox" title="Wiki, Edit page tab · 2026.12.18" }

### c) Index and menu

Above the tabs, next to "Create", is the drop-down menu "Wiki menu". It lists all pages of the wiki, among them the start page "Index" and the page "Menu", whose links you put together in e). From there you open every page again at any time. Below all pages is "Modify" (see e).

![The Wiki menu leads to the pages of the wiki, among them Index and Menu, with Modify you adapt the menu](assets/wikis_wiki_menu_v1_en.png){ class="shadow lightbox" title="Wiki menu in the wiki · 2026.12.18" }

After publishing (step 3) you see in the course view: The wiki is an entry in the course menu. Below it are "Index", "Wiki menu", "From A-Z" and "Recent changes". "Wiki menu" shows the page "Menu" and lists all pages of the wiki below it. This way participants reach every article directly from the course menu.

![The course menu shows the wiki with the pages Index, Wiki menu, From A-Z and Recent changes](assets/wikis_course_menu_v1_en.png){ class="shadow lightbox" title="Wiki in the course · 2026.12.18" }

### d) Create wiki pages (articles)

In the wiki, click "Create" above the tabs. A box appears in which you can enter the title of your new wiki article.

![Under Create you enter the title of the new article in the box and confirm with Create](assets/wikis_article_new_title_v1_en.png){ class="shadow lightbox" title="Wiki, Create · 2026.12.18" }

Click "Create" in the box. OpenOlat shows the notice "This page does not exist yet!" and below it the title of the article as a red link.

![The notice This page does not exist yet with the title as a red link that creates the article](assets/wikis_article_new_placeholder_v1_en.png){ class="shadow lightbox" title="Wiki, new article · 2026.12.18" }

Click the red link with the page title. OpenOlat creates the article and opens it in the tab "Edit page". Write your text there and click "Save".

The new article appears right away in the drop-down menu "Wiki menu".

### e) Customize the page "Menu"

Below all pages, the drop-down menu "Wiki menu" holds the entry "Modify". It opens the page "Menu" in the tab "Edit page". On this page you put together links to the most important articles, for example `[[Page name]]`, and save. In the course, the entry "Wiki menu" in the course menu shows this page. "Modify" is shown to owners of the wiki and administrators.

### f) Finish editing the wiki

The breadcrumb, the path line above the content, now shows the title of the wiki: you work in the learning resource. Four ways lead back to the course. Option 1 takes you to the course editor, options 2 to 4 to the course view.

![The back arrow in the breadcrumb, Courses and Authoring in the main navigation and the opened course in the More menu lead back to the course](assets/wikis_finish_editing_v1_en.png){ class="shadow lightbox" title="Wiki, main navigation · 2026.12.18" }

Option 1: Click the back arrow in the breadcrumb. OpenOlat closes the wiki and takes you back to the course editor, to the tab "Wiki learning content".

Option 2: Click "Courses" in the main navigation and open your course with the wiki course element again.

Option 3: Open the menu "More" in the main navigation and click your course there. In a wide window, the course is shown directly in the main navigation.

Option 4: Click "Authoring" in the main navigation and open your course with the wiki course element there again.

---

## Step 5: Publish course and change status to "Published"

To do this, proceed as described under ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md).

The wiki is now embedded. Participants read the articles. If the checkbox "Participants" under "Edit articles" is ticked (step 3), they also edit existing articles and create new ones. Articles that you or others save in the wiki appear in the course right away.

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[Course elements in the Course editor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.md)<br>
[Course element "Wiki" >](../../manual_user/learningresources/Course_Element_Wiki.md)

**Further reading**<br>
[Four steps to your wiki >](../../manual_user/resource_wiki/Four_Steps_to_Your_Wiki.md)<br>
[Wiki >](../../manual_user/learningresources/Wiki.md)

[To the top of the page ^](#how_do_i_create_a_wiki)
