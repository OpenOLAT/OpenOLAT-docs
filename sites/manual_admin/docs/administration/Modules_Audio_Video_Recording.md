# Module Audio/video recording {: #module_audio_video_recording}

Here system administrators switch on or off the audio and video recordings that are possible at various places in OpenOlat. You find the settings in the system administration under:<br>
`Administration > Modules > Audio/video recording`

If an external service is set up for the conversion, it converts the recorded audio and video data automatically in the background into a format that is compatible with most browsers. The page then shows this note, and "Video conversion mode" and "Audio conversion mode" cannot be changed. Otherwise the conversion can be switched on locally on the server, as described below.

## Recording configuration {: #recording_config}

### Enable video recording

When you enable the video recording, users can record their own video in many places where video is used, such as in tasks or group tasks.

### Enable audio recording

When you enable the audio recording, users can record their own audio in many places where audio is used, such as in tasks or group tasks.

### Enable local video conversion

Video files recorded in web browsers are often not in a format that can be used on other browsers. This requires the conversion of videos from the original format to a format that works on all browsers. MP4 using the H.264 codec for video and the AAC codec for audio is a format that satisfies this requirement.

It is possible to perform this conversion directly on the server running OpenOlat using the tool **HandBrakeCLI**. You can only enable this option if HandBrakeCLI is installed on the server and available via the default path.

For information on how to install HandBrakeCLI locally, see the chapter [HandBrakeCLI](../installation/handBrakeCli.md).

### Enable local audio conversion

Audio files recorded in web browsers are often not in a format that can be used on other browsers. This requires the conversion of audio files from the original format to a format that works on all browsers. **m4a** using the **aac** codec is a format that satisfies this requirement.

It is possible to perform this conversion directly on the server running OpenOlat using the tool **ffmpeg**. You can only enable this option if ffmpeg is installed on the server and available via the default path.

For information on how to install ffmpeg locally, see the chapter [ffmpeg](../installation/ffmpeg.md).

## Conversion jobs {: #conversion_jobs}

This section contains audio and video files that are waiting to be converted or that failed to be converted successfully.

## Further information {: #further_information}

**Mentioned on this page**<br>
[HandBrakeCLI >](../installation/handBrakeCli.md)<br>
[ffmpeg >](../installation/ffmpeg.md)

**Further reading**<br>
[Module Video >](Modules_Video.md)<br>
[Video Recording >](../../manual_user/basic_concepts/Video_Recording.md)

[To the top of the page ^](#module_audio_video_recording)
