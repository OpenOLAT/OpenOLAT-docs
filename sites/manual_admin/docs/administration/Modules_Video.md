# Module Video {: #module_video}

## Profile

Name | Video
---------|----------
Available since | Release 10.5 (OO-725)
Default setting | video resource and course element enabled, transcoding (conversion into further resolutions) disabled
Controls | The [learning resource: Video](../../manual_user/learningresources/Learning_resource_Video.md) and the [course element "Video"](../../manual_user/learningresources/Course_Element_Video.md)

## What is the "Video" module for? {: #purpose}

With the Video module, as a system administrator you decide whether authors can create videos as learning resources and use them in courses, and in which resolutions OpenOlat provides uploaded videos. You configure the module in the system administration under:<br>
`Administration > Modules > Video`

## Overview {: #overview}

In the Video module, four buttons appear side by side above the view: the segments "Video configuration", "Pending transcodings", "Failed transcodings" and "Manage transcodings". The active segment is highlighted, and a click on another one switches the view below.

In the segment "Video configuration" you decide

- whether video resources are permitted in the OpenOlat instance. This concerns videos that are listed in the authoring area as learning resources.
- whether authors may use the course element "Video".
- whether OpenOlat transcodes uploaded videos, that is, converts them into further resolutions, and into which ones. You also choose whether the master video file, that is, the uploaded original file, is replaced with a memory optimized version to save storage space.

The frentix cloud transcoding service can also automatically generate subtitles (transcripts) for videos during transcoding [:octicons-tag-16:{ title="from Release 20.2.6 (OO-9347)" }](https://track.frentix.com/issue/OO-9347){:target="_blank"}. The function is part of the frentix cloud service. For details, see the page [Learning resource: Video](../../manual_user/learningresources/Learning_resource_Video.md#video_subtitles_auto) in the user manual.

!!! info "frentix customers"

    For frentix customers, their customer advisor at frentix takes care of the activation of the frentix cloud transcoding service.

!!! info "Important"

    If the frentix cloud transcoding service is used, local audio and video conversion is deactivated.<br> If neither the frentix cloud transcoding service nor the local audio and video conversion are active, it is usually because HandBrake or ffmpeg, the conversion programs on the server, could not be found or started.



## Video configuration {: #video_config}

In the segment "Video configuration" you enable the video resource and the course element and set up transcoding. The transcoding fields appear as soon as "Enable video transcoding" is switched on.

Under "Master video file" you choose whether OpenOlat keeps the uploaded original file ("No optimization") or replaces it with a memory optimized version ("Optimize memory"). If there are already videos whose master video file can be optimized, OpenOlat states their number when you switch and only replaces them after your confirmation. If you want to keep the original file of a video, store it locally before uploading.

![Video resource and course element enabled, video transcoding enabled with mode, service URL, master video file, resolutions and default resolution](assets/video_tab_video_config_v2_en.png){ class="shadow lightbox" title="Segment Video configuration in the Video module" }

### Transcoding mode {: #transcoding_mode}

When transcoding is switched on, the "Mode" field determines where OpenOlat converts the video files [:octicons-tag-16:{ title="from Release 20.2.2 (OO-9141)" }](https://track.frentix.com/issue/OO-9141){:target="_blank"}.

| Mode | Meaning |
|------|---------|
| "Local" | The conversion runs on the OpenOlat server. The "HandBrakeCLI" field shows the path to the program used. |
| "Service" | An external transcoding service handles the conversion. Enter its address in the "Transcoding service URL" field, this entry is mandatory. |

If the server configuration specifies that an external process converts the videos, for example because the transcoding directory is located outside the OpenOlat data area, the "Remote" mode applies. It appears as plain text only and cannot be changed.

Automatic subtitle generation is available in "Service" mode in combination with the frentix cloud transcoding service.

### Transcoding resolutions {: #transcoding_resolutions}

For newly uploaded video files, OpenOlat generates transcoded files in the selected resolutions. By default, "1080p Full-HD" is the only selected resolution and is also set as "Default resolution" [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9187)" }](https://track.frentix.com/issue/OO-9187){:target="_blank"}. Each additional resolution switched on generates a further video file per video. You create missing resolutions of existing videos in the segment ["Manage transcodings"](#manage_transcodings).

### Locked transcoding settings {: #transcoding_readonly}

!!! info "frentix customers"

    For frentix customers, their customer advisor at frentix takes care of the change.

The server configuration can lock the fields "Mode", "Transcoding service URL" and "HandBrakeCLI" against changes [:octicons-tag-16:{ title="from Release 20.2.4 (OO-9242)" }](https://track.frentix.com/issue/OO-9242){:target="_blank"}. Locked fields cannot be edited and carry the note "This setting is controlled by the olat.local.properties file.". The lock is part of the server configuration and only takes effect after the next restart once it has been changed.

## Pending transcodings [:octicons-tag-16:{ title="from Release 11.1 (OO-2361)" }](https://track.frentix.com/issue/OO-2361){:target="_blank"} {: #pending_transcodings}

In the segment "Pending transcodings" you see which videos are still waiting for their transcoding, with ID, name, creator, creation date, dimension, size and format. With "Delete" in the "Action" column you remove a transcoding from the queue, with "refresh" you update the list.

![Pending transcodings without entries, below the refresh button](assets/video_tab_pending_transcodings_v1_en.png){ class="shadow lightbox" title="Segment Pending transcodings in the Video module" }

## Failed transcodings [:octicons-tag-16:{ title="from Release 11.3 (OO-2483)" }](https://track.frentix.com/issue/OO-2483){:target="_blank"} {: #failed_transcodings}

In the segment "Failed transcodings" you find the transcodings that did not succeed. The "Reason of failure" column states the reason: "Master file damaged", "Poor quality" or "Timeout". The external transcoding service sets the reason "Poor quality" if the transcoded file would be larger than the original file. With "Re-transcode" you start the transcoding again, with "Delete" you remove it.

![List of failed transcodings without entries, below the refresh button](assets/video_tab_failed_transcodings_v1_en.png){ class="shadow lightbox" title="Segment Failed transcodings in the Video module" }

<a id="tab-administer-transcodings"></a>
## Manage transcodings {: #manage_transcodings}

In the segment "Manage transcodings" you see per resolution how many videos there are and how many of them are "External", "Transcoded", "Failed", "Optimized" or "Missing". Per resolution, the table counts the videos whose original height is at least this resolution. Videos included via a URL count as "External", videos whose master video file has been replaced with a memory optimized version in this resolution as "Optimized". With "Transcode", OpenOlat creates the missing video files of a resolution; the entry appears for the resolutions that you have selected in the segment "Video configuration". With "Delete" you remove all transcoded video files of this resolution.

![Per resolution, the table shows the number of videos and how many of them are external, transcoded, failed, optimized or missing, with Delete you remove their transcoded files](assets/video_tab_admin_transcodings_v2_en.png){ class="shadow lightbox" title="Segment Manage transcodings in the Video module · 2026.11.27" }

## Further information {: #further_information}

[Learning resource: Video >](../../manual_user/learningresources/Learning_resource_Video.md)<br>
[Course Element "Video" >](../../manual_user/learningresources/Course_Element_Video.md)<br>
[Module Audio/video recording >](Modules_Audio_Video_Recording.md)

[To the top of the page ^](#module_video)