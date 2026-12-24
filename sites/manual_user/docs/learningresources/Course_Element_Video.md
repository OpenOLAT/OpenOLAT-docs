# Course Element "Video" {: #course_element_video}

## Profile

Name | Video
---------|----------
Icon | :o_icon_o_icon_video:
Available since | Release 10.5 (OO-725)
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Display of a video with the additions from OpenOlat (quiz, comments, segments, annotations, chapters, start image, subtitles)
Assessable | no
Specialty / Note | 

With the course element "Video" you embed a video in your course. You create the video outside of OpenOlat. In OpenOlat, it exists as a learning resource "Video": as an uploaded file in MPEG-4 format (.mp4) or as a reference to a video on the internet.

Each course element shows exactly one video. Depending on the configuration, participants comment on and rate the video. In an interactive video, they answer quiz questions, for example.

How you add a start image (poster), chapters or quiz questions to the video in the learning resource is described on the page [Learning resource: Video](Learning_resource_Video.md).

![Participants play the video directly in the course, rate it with stars and write a comment on it](assets/course_element_video_view_v1_en.png){ class="shadow lightbox" title="Course element Video as seen by participants · 2026.12.24" }

## Assign new video [:octicons-tag-16:{ title="from Release 10.5 (OO-725)" }](https://track.frentix.com/issue/OO-725){:target="_blank"}

Add the course element "Video" to your course in the course editor. You open the course editor under:<br>
`Course > Administration > Course editor`

As long as you have not selected a video, the "Learning content" tab shows the note "No video selected yet" and offers three ways:

* **Select**: You connect the course element with a video that already exists as a learning resource.
* **Import**: You upload a video file. OpenOlat creates a new learning resource "Video" from it.
* **Embed via URL**: You embed a video by its address on the internet, for example from YouTube. This also creates a new learning resource "Video".

![Tab "Learning content" without a video: below "No video selected yet" are the buttons "Select", "Import" and "Embed via URL", with which you assign a video to the course element](assets/course_element_video_tab_learning_content_v1_en.png){ class="shadow lightbox" title="Course editor, video, tab Learning content without video · 2026.12.17" }

With "Select", the dialog "Select video" opens. It first shows the view "My videos" with all videos you own. Click the row of a video and then "Select" to assign the video to the course element. Which videos the other views show and what the tip in the dialog means is described under [Selecting a learning resource](General_Configuration_of_Course_Elements.md#select_learning_resource).

You can also create a learning resource "Video" in the [Authoring](../area_modules/Authoring/index.md) area and then select it here.

## Configure added video {: #configure_video}

Once a video is selected, the "Learning content" tab shows its title and the number of "Terms" and "Segments". Segments are marked sections of the video, terms are the labels you assign to the segments. You create both in the video editor of the learning resource. With "Preview", the window "Preview video" opens, in which you play the video. With the button "Edit learning resource" you open the learning resource "Video". There you open the video editor under `Administration > Video editor` and add segments or quiz questions, for example. Owners of the video, learning resource managers and administrators see the button.

With "Replace" you select a different video. Via the arrow next to it, you import one with "Import" or embed one with "Embed via URL". Before OpenOlat replaces the previous video, you confirm the change in the dialog "Replace video".

Under "Display video elements" you choose which elements of the learning resource the video shows in the course: "Annotations", "Segments", "Comments" and "Quiz". "Comments" here means the comments you add at a point in the video in the video editor. For a new course element, "Annotations" and "Quiz" are selected.

In the section "Options" you define how participants use the video:

* "Video comments" and "Video rating": Participants comment on the video and rate it with stars.
* "Video autoplay": The video starts as soon as participants open the course element.
* "Restrict fast forwarding on first watch": Participants fast forward only up to the point they have already watched.
* "Show video title": The title of the learning resource appears below the video.
* "Show video description": Below the video, OpenOlat shows "None", the "Description from info page" of the learning resource, or a "Custom description" that you enter here.

Finally, you apply your selection with "Save".

![With these settings, participants may comment on the video, rate it and fast forward freely](assets/course_element_video_config_v1_en.png){ class="shadow lightbox" title="Course editor, video, tab Learning content with selected video · 2026.12.24" }

If participants have already worked on the video in a [video task](Course_Element_Video_Task.md), the tab shows the note "The learning resource is already used for the assessment. Editing is limited." In the video editor, you then edit the segments only to a limited extent.

!!! tip "Tip"

    In [learning path courses](Learning_path_course/index.md), select the completion criterion "Video watched to the end (95%)" in the "Learning path" tab. The course element is then considered completed as soon as participants have watched 95% of the video.

## Type of integration in the course

A video that you embed with the course element "Video" enables, in contrast to a video in the [course element "HTML page"](../basic_concepts/Video_in_HTML_Pages.md):

  * playback with subtitles
  * playback in different resolutions (especially relevant for mobile devices, or without Wifi access)
  * Comments
  * Ratings
  * a start image as desired
  * Combination with specific completion criteria in [Learning path courses](Learning_path_course/index.md)

## Further information {: #further_information}

**Mentioned on this page**<br>
[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[Learning resource: Video >](Learning_resource_Video.md)<br>
[Authoring - Overview >](../area_modules/Authoring/index.md)<br>
[Course elements in the Course editor >](General_Configuration_of_Course_Elements.md)<br>
[Course Element "Video task" >](Course_Element_Video_Task.md)<br>
[Videos in course element "HTML page" >](../basic_concepts/Video_in_HTML_Pages.md)<br>
[Learning path course - Overview >](Learning_path_course/index.md)

**Further reading**<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Video Collection >](../area_modules/Video_Collection.md)

[To the top of the page ^](#course_element_video)
