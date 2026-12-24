# LTI - Deep Linking {: #LTI_deeplinking}


OpenOlat supports deep linking according to the [LTI 1.3 Deep Linking Protocol](https://www.imsglobal.org/spec/lti-dl/v2p0).

## Functional description {: #functional_description}

Deep linking is a service of LTI 1.3. With it, authors select a specific content of an external tool in the course element "LTI page" instead of only entering its start address. Course participants then land directly on this content.

**Example:**<br>
Instead of providing a link to a book in the course element and letting learners search for a recommended chapter themselves (scrolling), a specific chapter can be displayed directly.

If authors choose the entry "LTI 1.3" under "LTI Version" in the course element, the content selection is always available. With a preconfigured tool it is only available if system administrators have switched on "Activate Deep-Linking" for the tool. The course element then takes the connection details from the configuration of the tool, and authors only select the content.

## Supported content types {: #available_features}

After the content selection, the tool sends the selected contents back to OpenOlat. OpenOlat accepts these content types and properties:

* Content Types
    * ResourceLink
    * Link
    * Image
    * File
    * HTML
* Properties
    * type
    * url
    * title
    * text
    * thumbnail
    * window
    * iframe


## Configuration {: #configuration}

### Global configuration {: #global_configuration}

System administrators set up a tool for all courses in the segment "External tools": [LTI - External tools](LTI_External_tools/index.md). With the toggle "Activate Deep-Linking" they enable the content selection for this tool. When authors choose the tool in the course element "LTI page", the button "Select content" appears there.

You find the toggle button "Activate Deep-Linking" in the system administration under:<br>
`Administration > External tools > LTI > Segment "External tools" > Button "Edit"`

![Toggle Activate Deep-Linking set to ON](assets/LTI_admin_deeplinking_activate_v2_en.png){ class="shadow lightbox" title="Dialog of a tool in the segment External tools · 2026.11.06" }

### Configuration in courses {: #course_configuration}

In the course element, course owners choose "LTI 1.3" or one of the preconfigured tools under "LTI Version":<br>
`Course > Administration > Course editor > Course element "LTI page" > Tab "Page content"`

If you select a preconfigured tool, OpenOlat takes the connection details from its configuration and enters the URL of the tool itself.

![Selection list LTI Version with the value LTI 1.3](assets/LTI_page_content_version_v1_en.png){ class="shadow lightbox" title="Tab Page content of the course element LTI page · 2026.11.06" }

![Opened selection list LTI Version with both LTI versions and the preconfigured tools below them](assets/LTI_page_content_version_select_v1_en.png){ class="shadow lightbox" title="Selection list LTI Version in the tab Page content · 2026.11.06" }


When saving, OpenOlat generates the Client ID and the Deployment ID with "LTI 1.3", and only the Deployment ID with a preconfigured tool. You pass these details on to the provider of the tool so that the configuration in the integrated tool can be completed.

!!! tip "Tip"

    In order for the Deployment ID to be generated, a change in the tab "Page content" must first be saved. This applies to "LTI 1.3" and to a preconfigured tool under "LTI Version".

The button "Select content" appears with "LTI 1.3" and with a preconfigured tool for which "Activate Deep-Linking" is switched on. It becomes usable as soon as the Client ID and the Deployment ID are available. It opens the content selection of the external tool. The content selected there then appears in the field "Resources". [:octicons-tag-16:{ title="from Release 18.1 (OO-7173)" }](https://track.frentix.com/issue/OO-7173)


### Page view {: #page_view}

If the course element "LTI page" is to start the external content immediately, select the option "Skip launch page" in the tab "Page content" in the course editor. Otherwise, a button appears with which the learners start the integrated page themselves.

![Checkbox Skip launch page, above it a preconfigured tool with the completed fields URL and Deployment ID](assets/LTI_page_content_launch_v1_en.png){ class="shadow lightbox" title="Tab Page content of the course element LTI page · 2026.11.06" }



## Further information {: #further_information}

**Mentioned on this page**<br>
[LTI 1.3 Deep Linking Protocol (IMS Global Learning Consortium) >](https://www.imsglobal.org/spec/lti-dl/v2p0)<br>
[LTI - External tools >](../administration/LTI_External_tools/index.md)

**Further reading**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[LTI 1.3 Integrations >](../administration/LTI_Integrations/index.md)<br>
[LTI - External Platforms >](../administration/LTI_External_platforms.md)<br>
[LTI - Role mapping >](../administration/LTI_Role_Mapping.md)<br>
[Configure LTI access to a course >](../../manual_user/learningresources/LTI_Share_courses.md)<br>
[Course Element "LTI page" >](../../manual_user/learningresources/Course_Element_LTI_Page.md)<br>
[Configure LTI access to a group >](../../manual_user/groups/LTI_Share_groups.md)

[To the top of the page ^](#LTI_deeplinking)
