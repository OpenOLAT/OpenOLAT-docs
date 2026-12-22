# Module Live stream {: #livestream}

## Profile

Name | Live stream
---------|----------
Available since | Release 14.0 (OO-4043)
Default setting | disabled
Controls | The [course element "Video live stream"](../../manual_user/learningresources/Course_Element_Video_Livestream.md)
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Live stream" module for? {: #purpose}

If authors want to broadcast events live into a course, you make the course element "Video live stream" available here and set up the player that plays the streams. System administrators find the settings in the system administration under:<br>
`Administration > Modules > Live stream`

## Tab Settings {: #livestream_settings}

The page has three tabs. In the tab "Settings", you switch on the course element and the option "Multi stream" and set the default values for new course elements. The page [Course Element "Video live stream"](../../manual_user/learningresources/Course_Element_Video_Livestream.md) describes the settings in detail.

## URL templates [:octicons-tag-16:{ title="from Release 15.3 (OO-5163)" }](https://track.frentix.com/issue/OO-5163){:target="_blank"} {: #livestream_url_templates}

If a live stream always runs under the same address, for example from a lecture hall, store the address here as a template. Whoever enters an event in the course element then selects the template by its name and does not need to know the address.

With "Add URL template" you create a template. "Name" is the entry in the selection list of the event, "URL 1" and "URL 2" are the addresses of the two streams. At least one of the two URLs is required. With "Edit" and "Delete" in the table you change or remove a template.

If you change the address of a template, running live streams show the new address also for events that were already entered with this template. If you delete a template, the events keep the address saved last. The selection of templates appears in the event only if at least one template exists.

## Paella player [:octicons-tag-16:{ title="from Release 15.5 (OO-5786)" }](https://track.frentix.com/issue/OO-5786){:target="_blank"} {: #livestream_paella}

OpenOlat plays the live streams in the Paella Player. In the field "Player config (JSON)" you adjust the configuration of the player, for example the layout and the plugins. The variable `$profilePlayerPluginConfig` inserts the selection under "Stream" from the course element into the configuration: "Show both streams", "Show stream 1" or "Show stream 2". A change applies after saving, without a restart.

## Further information {: #further_information}

[Course Element "Video live stream" >](../../manual_user/learningresources/Course_Element_Video_Livestream.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#livestream)
