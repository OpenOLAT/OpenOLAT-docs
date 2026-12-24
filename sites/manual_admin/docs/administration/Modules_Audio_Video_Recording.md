# Module Audio/video recording {: #module_audio_video_recording}

## Profile

Name | Audio/video recording
---------|----------
Available since | Release 17.1.2 (OO-6540)
Default setting | video recording enabled, audio recording disabled
Controls | Recording video and audio directly in the browser, see [Video Recording](../../manual_user/basic_concepts/Video_Recording.md)

## What is the "Audio/video recording" module for? {: #purpose}

Here system administrators switch on or off the audio and video recordings that users make in OpenOlat, for example in the Media Center or in tasks. You find the settings in the system administration under:<br>
`Administration > Modules > Audio/video recording`

Above the view there are two buttons side by side, the segments "Recording configuration" and "Conversion jobs". The active segment is highlighted, a click on the other one switches the view below.

## Recording configuration {: #recording_config}

If an external service is set up for the conversion, it converts the recorded audio and video data automatically in the background into a format that is compatible with most browsers. The page then shows the note "The recorded audio and video will be automatically converted to a format compatible with most browsers in the background and by an external service.", and "Video conversion mode" and "Audio conversion mode" cannot be changed. Otherwise you choose the mode yourself, as described below.

### Enable video recording {: #enable_video}

If "Enable video recording" is switched on, users can record their own videos in many places where videos are used, for example in tasks or group tasks.

### Enable audio recording {: #enable_audio}

If "Enable audio recording" is switched on, users can record their own audio in many places where audio is used, for example in tasks or group tasks.

### Video conversion mode [:octicons-tag-16:{ title="from Release 20.2.2 (OO-9141)" }](https://track.frentix.com/issue/OO-9141){:target="_blank"} {: #video_conversion_mode}

Video files recorded in web browsers are often not in a format that other browsers can play. OpenOlat therefore converts them into a format that works in all browsers: MP4 with the codec H.264 for video and the codec AAC for audio. In the field "Video conversion mode" you choose how this happens:

- "Disabled": OpenOlat does not convert the video recordings.
- "Local": OpenOlat converts with the tool HandBrakeCLI directly on the server that runs OpenOlat. The field "HandBrakeCLI" shows the path to the tool. If HandBrakeCLI cannot be started, OpenOlat reports "The local video conversion is not possible". How to install HandBrakeCLI is described on the page [HandBrakeCLI](../installation/handBrakeCli.md).
- "Service": A conversion service takes over the conversion. You enter its address in the mandatory field "Video conversion service URL".

### Audio conversion mode [:octicons-tag-16:{ title="from Release 20.2.2 (OO-9141)" }](https://track.frentix.com/issue/OO-9141){:target="_blank"} {: #audio_conversion_mode}

Audio files recorded in web browsers are often not in a format that other browsers can play. OpenOlat therefore converts them into the format m4a with the codec AAC, which works in all browsers. In the field "Audio conversion mode" you choose how this happens:

- "Disabled": OpenOlat does not convert the audio recordings.
- "Local": OpenOlat converts with the tool ffmpeg directly on the server that runs OpenOlat. The field "ffmpeg" shows the path to the tool. If ffmpeg cannot be started, OpenOlat reports "The local audio conversion is not possible." How to install ffmpeg is described on the page [ffmpeg](../installation/ffmpeg.md).
- "Service": A conversion service takes over the conversion. You enter its address in the mandatory field "Audio conversion service URL".

## Conversion jobs {: #conversion_jobs}

This segment contains audio and video files that are waiting for a conversion or whose conversion failed.

## Further information {: #further_information}

[Video Recording >](../../manual_user/basic_concepts/Video_Recording.md)<br>
[HandBrakeCLI >](../installation/handBrakeCli.md)<br>
[ffmpeg >](../installation/ffmpeg.md)<br>
[Module Video >](Modules_Video.md)

[To the top of the page ^](#module_audio_video_recording)
