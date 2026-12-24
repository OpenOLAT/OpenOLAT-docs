# LTI 1.3 Integrations {: #LTI_integrations}

## Profile

Name | LTI
---------|----------
Available since | Release 15.5 (OO-5205)
Default setting | module "LTI 1.3" disabled

## What is the "LTI" menu item for? {: #purpose}

With LTI (Learning Tools Interoperability) you connect OpenOlat to other learning platforms: authors integrate external tools into courses, and courses or groups from OpenOlat can be offered in another LMS. For this, system administrators switch on the module "LTI 1.3" in the system administration. They then register the other systems and determine who may share courses and groups. The older version "LTI 1.0 / 1.1" is available in the course element "LTI page" even without this module.

You find the page "LTI" in the system administration under:<br>
`Administration > External tools > LTI`

---

## Segments {: #settings_items}

Four buttons appear side by side at the top of the page "LTI": the segments. The active segment is highlighted, and a click on another one switches the view below. The table shows what each segment is for:

| Segment | Purpose |
|---|---|
| Configuration | Switch on LTI 1.3, choose the organisation for new accounts and determine who may add LTI shares ("deployments") for courses and groups. This page describes the segment: [Activate LTI](#activate_lti), [Deployments](#deployments) |
| External platforms | Register other LMS for which OpenOlat as tool provides courses and groups: [LTI - External Platforms](../LTI_External_platforms.md) |
| External tools | Register tools that authors choose as a preconfigured tool in the course element "LTI page": [LTI - External tools](../LTI_External_tools/index.md). How authors select a specific content of the tool is described in [LTI - Deep Linking](../LTI_Deeplinking.md). |
| Role mapping | Determine which LTI roles course owners may assign in the course element "LTI page", and set the default values for new course elements: [LTI - Role mapping](../LTI_Role_Mapping.md) |

## Basics {: #basics}

Whoever connects OpenOlat to another system first determines which system offers the content and which one displays it. The settings and the supported services depend on this. LTI names the two roles as follows:

* **Platform** (corresponds to client): the LMS into which the external content is integrated.
* **Tool** (corresponds to host): the LMS or application that makes content available to others.

OpenOlat can take on both roles: As a tool, OpenOlat provides a course or a group to another LMS. As a platform, OpenOlat displays the content of an external tool in the course, through the course element "LTI page".

![OpenOlat as tool provides a course to the platform of another LMS, OpenOlat as platform uses the content of a tool from another LMS](../assets/lti_platform_tool_v1_en.svg){ class="shadow lightbox" title="Tool and platform roles between two systems · 2026.11.04" }

## Supported LTI services {: #supported_services}

If you want to connect an external tool or another platform to OpenOlat, you see here at a glance whether OpenOlat supports the LTI service you need and in which direction. Which services OpenOlat supports depends on whether OpenOlat embeds an external tool (platform) or provides a course or a group for another platform (tool). The standard groups the services for scores, member list and content selection under the name LTI Advantage.

![Launch and score in both directions, member list and content selection only with OpenOlat as platform](../assets/lti_supported_services_v1_en.svg){ class="shadow lightbox" title="LTI services in both directions · 2026.11.04" }

| Service | OpenOlat as platform (course element "LTI page") | OpenOlat as tool (LTI share of a course or a group) |
|---|---|---|
| Tool launch (LTI 1.3, Resource Link Launch) | yes, through the [course element "LTI page"](../../../manual_user/learningresources/Course_Element_LTI_Page.md) | yes, for [courses](../../../manual_user/learningresources/LTI_Share_courses.md) and [groups](../../../manual_user/groups/LTI_Share_groups.md). OpenOlat creates an account on the first call. |
| Grade service (Assignment and Grade Services, AGS) | yes, if "Transfer score" is switched on in the course element. The tool reads the grade column of the course element and the results, and sends scores to OpenOlat. | yes, from courses. OpenOlat sends the result of the whole course to the platform, with every change of the score and only for participants. OpenOlat sends no results from groups. |
| LTI service for names and roles (Names and Role Provisioning Service, NRPS 2.0) | yes. OpenOlat provides the tool with the list of all participants of the course to query, with first name, last name, e-mail address and the LTI role "Learner". OpenOlat offers the service for every course element with "LTI 1.3" and every preconfigured tool, no setting is needed for this. The checkboxes "Transmit firstname/name" and "Transmit e-mail address" in the course element apply only to the launch of the tool, not to this list. | no. OpenOlat stores the address of this service of the platform, but does not query the member list. |
| Deep Linking 2.0 (content selection) | yes, with the button "Select content" in the course element. It appears with "LTI 1.3" and with a preconfigured tool for which "Activate Deep-Linking" is switched on: [LTI - Deep Linking](../LTI_Deeplinking.md) [:octicons-tag-16:{ title="from Release 18.1 (OO-7173)" }](https://track.frentix.com/issue/OO-7173) | no. OpenOlat offers the platform no content selection. |
| LTI 1.0 / 1.1 (launch with "Key" and "Password", scores through Basic Outcomes) | yes. The tool sends scores as a value from 0 to 1. | no |

## Activate LTI {: #activate_lti}

So that authors can choose the version "LTI 1.3" in the course element "LTI page" and share courses or groups, the module "LTI 1.3" must be switched on. System administrators switch it on in the system administration, under `Administration > External tools > LTI`, segment "Configuration". The checkbox "Enabled" next to the module "LTI 1.3" is at the very top of this segment.

![Marked menu entry LTI under External tools and marked checkbox Enabled for the module LTI 1.3](../assets/LTI_admin_config_v3_en.png){ class="shadow lightbox" title="Segment Configuration of the page LTI in the system administration · 2026.10.07" }

Once the module is enabled, the segment shows two further fields and below them the settings for who may add deployments (see [Deployments](#deployments)):

| Field | Note |
|---|---|
| Platform ISS | The URL with which OpenOlat identifies itself to external systems. Provided by OpenOlat and read-only here, usually the domain of the instance. |
| Organisation | The organisation to which OpenOlat assigns the user accounts that are newly created on access from an external platform. The default organisation is preselected; exactly one organisation must be selected. |

With "Save" you apply the settings.

## Deployments {: #deployments}

**What is a deployment?**

A deployment is the provision of a tool in a platform. It determines the extent to which the platform makes the tool available. In LTI, context is the place from which the platform launches the tool, usually a course:

* Use in a single course
* Use in the entire system
* Use only for the current context
* Use generally enabled (also for future contexts)

In the tool, the counterpart is called LTI share: if OpenOlat is the tool, an LTI share releases exactly one course or one group for an external platform. In the user interface it is called deployment, for example in the button "Add deployment".

**Does one deployment ID apply to several courses?** [:octicons-tag-16:{ title="from Release 21.1 (OO-9092)" }](https://track.frentix.com/issue/OO-9092)

Yes, if OpenOlat is the tool. An external platform often sends the same deployment ID for several courses, namely when it runs the tool as a shared deployment. Enter the deployment ID of the external platform in the LTI share of every course and every group the platform should reach. It only has to be unique per platform and course, or per platform and group. OpenOlat recognizes which course to open from the address the platform sends with the call: [One deployment ID for several courses](../../../manual_user/learningresources/LTI_Share_courses.md#deployment_id_several_courses)

If OpenOlat itself is the platform, it uses a shared deployment ID with the option "With shared deployment" and when an "LTI page" course element is copied, see [Global or local deployment](../LTI_External_tools/index.md#deployment_scope).

**Who can add deployments?** [:octicons-tag-16:{ title="from Release 17.0 (OO-6300)" }](https://track.frentix.com/issue/OO-6300)

System administrators determine in the system administration in the segment "Configuration" under `Administration > External tools > LTI` who is allowed to add deployments. The setting exists separately for courses and for groups.

**Course**

* "Role can add deployment": Administrators are always allowed to. In addition, learning resource managers can be enabled.
* "Owner with author role can add deployment": "Activate for all courses" or "Must be activated per course". Per course, administrators and learning resource managers activate it under `Course > Administration > Settings > Tab "Options"`.

**Group**

* "Role can add deployment": Administrators are always allowed to. In addition, group managers can be enabled.
* "Group coach with author role can add deployment": "Activate for all groups" or "Must be activated per group". Per group, administrators and group managers activate it in the administration of the group in the tab "Options".

![Marked areas Course and Group with the roles and permissions that may add a deployment](../assets/LTI_admin_deploy_v3_en.png){ class="shadow lightbox" title="Segment Configuration of the page LTI · 2026.10.07" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[LTI - External Platforms >](../../administration/LTI_External_platforms.md)<br>
[LTI - External tools >](../../administration/LTI_External_tools/index.md)<br>
[LTI - Deep Linking >](../../administration/LTI_Deeplinking.md)<br>
[LTI - Role mapping >](../../administration/LTI_Role_Mapping.md)<br>
[Course element "LTI page" >](../../../manual_user/learningresources/Course_Element_LTI_Page.md)<br>
[Configure LTI access to a course >](../../../manual_user/learningresources/LTI_Share_courses.md)<br>
[Configure LTI access to a group >](../../../manual_user/groups/LTI_Share_groups.md)

**Further reading**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[How do I integrate an OpenOlat course into Moodle? >](../../../manual_how-to/LTI_integrate_course_into_moodle/LTI_integrate_course_into_moodle.md)

[To the top of the page ^](#LTI_integrations)
