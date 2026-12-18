# Configure a podcast in the course element {: #config}

The following information on configuration relates to podcasts in courses. What applies to the podcast in all courses, for example whether episodes can be rated and commented on, you define in the learning resource, see [Podcast: Administration](Podcast_Administration.md).

## Tab "Podcast learning content"

After you have inserted a course element "Podcast" in the course editor, you will find the configurations for the learning resource and user rights in the tab "Podcast learning content" of the course element:<br>
`Course > Administration > Course editor > Course element "Podcast" > Tab "Podcast learning content"`

### Select podcast {: #select_podcast}

As long as you have not selected a podcast, the tab "Podcast learning content" shows the message "No podcast selected yet" and offers four ways:

* **Select:** You select an existing podcast learning resource from the authoring area.
* **Create:** You create a new podcast learning resource directly in the course element.
* **Import:** You import a podcast learning resource that is available as an export file.
* **Embed via URL:** You embed an external podcast from the Internet via the address of its feed.

![Podcast learning content tab without a selected podcast: under "No podcast selected yet", the four ways Select, Create, Import and Embed via URL are available directly as buttons](assets/podcast_configuration_tab_learning_content_empty_v1_en.png){ class="shadow lightbox" title="Podcast learning content tab in the course editor · 2026.12.17" }

With "Select", the dialog "Select podcast" opens. It first shows the view "My podcasts" with all podcasts you own. Click the row of a podcast and then "Select" to assign the podcast to the course element. Which podcasts the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

With "Create" and "Import" you get a podcast to which you add your own audio and video episodes. With "Embed via URL", OpenOlat also creates a "Podcast" learning resource. The episodes of an external podcast are created outside of OpenOlat, and the course element shows them.

If a podcast is selected, the tab "Podcast learning content" shows its title and under "Posts" the number of episodes, for an external podcast the URL, and whether "Posts are rateable" and "Posts are commentable" are switched on. You define these options in the learning resource, see [Podcast: Administration](Podcast_Administration.md#tab_options). With "Preview" you look at the podcast. With the button "Edit learning resource" you open the "Podcast" learning resource. Owners of the podcast, learning resource managers and administrators see the button.

With "Replace" you select another podcast. With the arrow next to it, you put a newly created, imported or via URL embedded podcast in its place.

![Podcast learning content tab with a selected podcast: with "Replace" you choose another podcast, with "Edit learning resource" you open the selected one](assets/podcast_configuration_tab_learning_content_selected_v1_en.png){ class="shadow lightbox" title="Podcast learning content tab with a selected podcast · 2026.12.17" }


### Include external podcast {: #external_podcast}

For an external podcast from the Internet you need the address of its RSS feed. This address is a different one than the link to a single audio or video file.

Select the option "Embed via URL" in the tab "Podcast learning content". In the field "URL" enter the address of the RSS feed. The feed must be reachable via the public internet, because OpenOlat retrieves it from the server. If the "SSRF mitigation" protection is switched on in the system administration under `Administration > Login > Security`, OpenOlat does not retrieve a feed from the local network, for example from a server in the network of your organisation, see [Security](../../manual_admin/administration/Login_Security.md#ssrf). [:octicons-tag-16:{ title="from Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310){:target="_blank"}

The address of a podcast feed often ends in .xml or .rss and often contains the words "feed", "rss" or "podcast". Once the podcast is embedded, the course element shows its episodes.

![External podcast embedded in a course, with episode list, filters, and RSS, iTunes, and iOS subscription icons](assets/Podcast_extern.png){ class="shadow lightbox" title="Podcast course element in the course" }

### Show metadata {: #metadata}

Under "Metadata configuration", you define with "Show description", "Show title" and "Show image" which information of the podcast learning resource the course element shows in the course above the episodes. You maintain the information itself in the learning resource under `Podcast > Administration > Settings > Info`, see [Podcast: Administration](Podcast_Administration.md#tab_info). For an external podcast, OpenOlat takes it from the feed.


### User rights {: #permissions}

In the section "User rights" you define who moderates the podcast and who creates episodes. Owners of the course always have all rights in the podcast. In this section the user interface calls the episodes "items".

With the right "Moderator", persons edit and delete all episodes and comments of the podcast, create episodes themselves and change its title and its description. For a new course element the checkbox "Coaches" is switched on for it.

With the right "Create items", persons upload audio and video episodes and describe them. This way participants also post episodes without moderating the whole podcast. For a new course element the checkboxes "Coaches" and "Participants" are switched on for it. "Create items" appears as soon as a podcast with its own episodes is assigned to the course element.

With the switch "Show advanced configuration" you grant both rights specifically to roles, individual members or groups of the course and limit them to a period. The page [Configure a blog in the course element](Blog_Configuration.md#moderator) describes the table for this.

!!! warning "Attention"

    Please observe the upload and storage limits (quota) of the podcast, see [Podcast: Administration](Podcast_Administration.md#tab_quota), and upload files that are as small as possible.


### Rights for participants {: #participants}

Participants listen to the audio episodes, watch the video episodes and browse the list of episodes. If "Posts are commentable" and "Posts are rateable" are switched on in the learning resource, they comment on each episode, rate it with stars and delete their own comments. With a subscription they learn about new episodes. With the right "Create items", participants upload episodes themselves.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Podcast: Administration >](Podcast_Administration.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Security >](../../manual_admin/administration/Login_Security.md)<br>
[Configure a blog in the course element >](Blog_Configuration.md)

**Further reading**<br>
[How do I create a podcast? >](../../manual_how-to/podcast/podcast.md)<br>
[Listening to and watching podcasts >](../learningresources/Podcast_listen_and_watch.md)

[To the top of the page ^](#config)

