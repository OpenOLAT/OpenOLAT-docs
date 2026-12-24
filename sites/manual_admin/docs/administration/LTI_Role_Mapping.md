# LTI - Role mapping [:octicons-tag-16:{ title="from Release 20.2 (OO-9003)" }](https://track.frentix.com/issue/OO-9003) {: #LTI_role_mapping}

When an external tool is launched, OpenOlat sends the LTI roles of the launching person along. Which LTI roles a person receives depends on their course role. Course owners define this mapping in the course editor, in the [course element "LTI page"](../../manual_user/learningresources/Course_Element_LTI_Page.md), tab "Page content". System administrators limit in the system administration which LTI roles course owners can choose from, and set the default values for new course elements.

## Mapping in the course editor {: #course_editor}

Course owners assign the LTI roles in the course editor:<br>
`Course > Administration > Course editor > Course element "LTI page" > Tab "Page content"`

There, each of the three course roles "Owners", "Coaches" and "Participants" receives one or more of the six LTI roles: "Learner", "Instructor", "Administrator", "Teaching assistant", "Content developer" and "Mentor". The LTI roles apply only in the launched tool. The LTI role "Administrator" is therefore not the OpenOlat role Administrator. What an LTI role allows in the tool is defined by the tool. A newly created course element takes over the default values from the system administration. When a course element or a course is copied, the existing mapping is retained.

LTI roles that the system administration has not released are greyed out for course owners. Persons with the OpenOlat role Administrator or Learning resource manager in the organisation to which the course is assigned can assign all LTI roles. In the following example, the LTI role "Administrator" is locked for all three course roles:

![Column of the LTI role Administrator greyed out and highlighted for Owners, Coaches and Participants, the other five LTI roles remain selectable](assets/LTI_role_mapping_course_element_editor_admin_disabled_v2_en.png){ class="shadow lightbox" title="Tab Page content of the course element LTI page · 2026.12.18" }

When the course element is launched, OpenOlat sends the LTI roles to the tool together with the deployment ID and the other configured attributes, for example the e-mail address.

## Settings in the system administration {: #administration}

!!! info "frentix customers"
    You adjust the role mapping yourself in the segment "Role mapping". Only the initial values are part of the server configuration, the configuration file of the installation, and apply after a change only from the next restart of OpenOlat. For frentix customers, their customer advisor at frentix takes care of the change.

System administrators define the limits and default values in the system administration under `Administration > External tools > LTI`, segment "Role mapping". The segments are the four buttons that appear side by side at the top of the page "LTI". The segment "Role mapping" contains four fields:

| Field | Note |
|---|---|
| Configurable by course owner | The LTI roles that course owners may assign in the course editor. The other LTI roles are greyed out in the course editor. |
| Default settings for owners | The LTI roles that a new course element "LTI page" preselects for the course role owner. |
| Default settings for coaches | The preselection for the course role coach. |
| Default settings for participants | The preselection for the course role participant. |

In the standard configuration, course owners may assign all LTI roles except the LTI role "Administrator". A new course element "LTI page" is preselected as follows:

* Course role owner with "Instructor", "Administrator", "Teaching assistant", "Content developer" and "Mentor". The LTI role "Administrator" is selected here, but locked for course owners.
* Course role coach with "Instructor", "Teaching assistant" and "Mentor".
* Course role participant with "Learner".

The following image shows an instance with adjusted default settings: owners without "Administrator", participants additionally with "Mentor". With "Save" you apply your selection, which then takes precedence over the server configuration.

![Configurable by course owner without the LTI role Administrator, below it the default settings per course role](assets/LTI_role_mapping_admin_v1_en.png){ class="shadow lightbox" title="Segment Role mapping on the page LTI" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course element "LTI page" >](../../manual_user/learningresources/Course_Element_LTI_Page.md)

**Further reading**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[LTI 1.3 Integrations >](../administration/LTI_Integrations/index.md)<br>
[LTI - External tools >](../administration/LTI_External_tools/index.md)<br>
[LTI - External platforms >](../administration/LTI_External_platforms.md)<br>
[LTI - Deep Linking >](../administration/LTI_Deeplinking.md)<br>
[Configure LTI access to a course >](../../manual_user/learningresources/LTI_Share_courses.md)<br>
[Configure LTI access to a group >](../../manual_user/groups/LTI_Share_groups.md)

[To the top of the page ^](#LTI_role_mapping)
