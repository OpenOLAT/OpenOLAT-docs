---
title: Admin manual
description: The OpenOlat admin manual with the introduction for administrators in the three phases knowledge, apply and deepen, and what is new in the current release.
hide:
  - toc
---

# Admin manual {: #admin_manual}

<p class="oo-mh-lede">The admin manual explains how you configure, extend and operate an OpenOlat installation. Step-by-step guides are in the how-to.</p>

!!! note "Installation chapter"

    The chapter "Installation and operation" is available in English only.

<!-- gen:video -->
<!-- /gen:video -->

## Introduction for administrators {: #phases}

In three phases you get to a running installation: first understand, then install, then adapt. Knowledge and Deepen are in this manual, Apply is in the installation guide. frentix accompanies you in every phase if you wish.

<div class="oo-mh-phasecards" markdown>

<article class="oo-mh-pcard oo-mh-pcard--know" id="phase_know" markdown>

<div class="oo-mh-pcard__band"><span class="oo-mh-pcard__kicker">Knowledge</span><h3>Before you start</h3></div>

<div class="oo-mh-pcard__body" markdown>

Five stations show what you understand and decide before you start, and what is easily confused.

<!-- gen:authoring_path_tiles -->
<div class="oo-mh-stations" id="path" markdown>

1. [System <small>Operation and appearance</small>](admin_path/einrichten.md)
1. [Access <small>Who may enter</small>](admin_path/zugang.md)
1. [Roles <small>Accounts and organisation</small>](admin_path/rollen.md)
1. [Modules <small>Which functions you need</small>](admin_path/module.md)
1. [Assess and connect <small>Exams and external tools</small>](admin_path/anbinden.md)

</div>
<!-- /gen:authoring_path_tiles -->

[<i class="o_icon o_icon_start" aria-hidden="true"></i> Introduction for administrators](admin_path/index.md){ .oo-mh-pcard__go }

</div>

</article>

<article class="oo-mh-pcard oo-mh-pcard--apply" id="phase_apply" markdown>

<div class="oo-mh-pcard__band"><span class="oo-mh-pcard__kicker">Apply</span><h3>Install OpenOlat</h3></div>

<div class="oo-mh-pcard__body" markdown>

You operate OpenOlat yourself? The installation guide leads from the system user on the server via Tomcat and the database to the first login.

[<i class="o_icon o_icon_start" aria-hidden="true"></i> Installation guide](installation/installGuide.md){ .oo-mh-pcard__go }

<p class="oo-mh-pcard__aside" markdown>Rather a ready instance? frentix operates OpenOlat for you and offers training, workshops and coaching for the setup. Contact frentix for this.</p>

</div>

</article>

<article class="oo-mh-pcard oo-mh-pcard--deepen" id="phase_deepen" markdown>

<div class="oo-mh-pcard__band"><span class="oo-mh-pcard__kicker">Deepen</span><h3>Adapt to your own needs</h3></div>

<div class="oo-mh-pcard__body" markdown>

Once the installation is running: read reports, set up lifecycles, adapt the wording of the interface, connect other systems.

[<i class="o_icon o_icon_start" aria-hidden="true"></i> Reports](administration/Reports.md){ .oo-mh-pcard__go }<br>
[<i class="o_icon o_icon_start" aria-hidden="true"></i> Lifecycles](administration/Life_cycles_-_Administration/index.md){ .oo-mh-pcard__go }<br>
[<i class="o_icon o_icon_start" aria-hidden="true"></i> Language adaptation tool](administration/Customizing_Language_Adaption_Tool.md#language_adaption_tool){ .oo-mh-pcard__go }<br>
[<i class="o_icon o_icon_start" aria-hidden="true"></i> REST API](administration/REST_API.md){ .oo-mh-pcard__go }

</div>

</article>

</div>

<!-- gen:news -->
## New in 21.1 {: #new_in_21}

These functions have to be activated or configured in the system administration after the update.

<div class="oo-mh-news" markdown>

<div class="oo-mh-new" markdown>

[Landing pages: rules by role](administration/Landing_pages.md#role_based){ .oo-mh-new__title }

`Administration > Core configuration > Landing pages`

[Release Notes: Administrative / Technical](../release_notes/Release_notes_21.1.md#administrative-technical){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[SSRF mitigation](administration/Login_Security.md#ssrf){ .oo-mh-new__title }

`Administration > Login > Security`

[Release Notes: Administrative / Technical](../release_notes/Release_notes_21.1.md#administrative-technical){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[AI: Default for users](administration/External_Tools_AI.md#ai_user_default){ .oo-mh-new__title }

`Administration > External tools > AI module > Segment "AI features"`

[Release Notes: AI settings](../release_notes/Release_notes_21.1.md#ai-settings-control-over-automatic-ai-features){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[Microsoft Teams meeting recording](administration/Teams_module.md#meeting_recording){ .oo-mh-new__title }

`Administration > External tools > Microsoft Teams`

[Release Notes: Recording of Teams online meetings](../release_notes/Release_notes_21.1.md#recording-of-teams-online-meetings){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[Customer number](administration/Modules_Organisations.md#customer_number){ .oo-mh-new__title }

`Administration > Modules > Organisations > Segment "Configuration"`

[Release Notes: Customer number](../release_notes/Release_notes_21.1.md#customer-number){ .oo-mh-new__rn }

</div>

</div>

The full checklist after the update, with further items on the REST API, user properties, the Info page, the account lifecycle and certificates, is in the release notes: [Checklist after updating to 21.1](../release_notes/Release_notes_21.1.md#system-administrators-activate-configure-new-features)
<!-- /gen:news -->

## Reference {: #reference}

<div class="grid cards" markdown>

-   :fontawesome-solid-sliders:{ .lg .middle } __System and Core configuration__

    ---

    Here you define how the whole instance behaves and how it presents itself: the basics, the Core configuration and the Customizing of your OpenOlat.

    [:octicons-arrow-right-24: System](administration/System.md)

    [:octicons-arrow-right-24: Core configuration](administration/Core_functions/index.md)

    [:octicons-arrow-right-24: Landing pages](administration/Landing_pages.md)

    [:octicons-arrow-right-24: Customizing](administration/Customizing/index.md)

    [:octicons-arrow-right-24: Reports](administration/Reports.md)

-   :fontawesome-solid-right-to-bracket:{ .lg .middle } __Login and access__

    ---

    Here you decide who reaches your instance and how people authenticate. The settings cover the login methods, the password rules, self-registration and access for guests.

    [:octicons-arrow-right-24: Login](administration/Login/index.md)

    [:octicons-arrow-right-24: Security](administration/Login_Security.md)

    [:octicons-arrow-right-24: Password and Authentication](administration/Login_Password_and_Authentication.md)

    [:octicons-arrow-right-24: Self-registration](administration/Login_Self-Registration.md)

    [:octicons-arrow-right-24: Anonymous guests and external users](administration/Guest_and_invitation.md)

-   :fontawesome-solid-cubes:{ .lg .middle } __Modules__

    ---

    A module switches a feature on for the whole instance and sets its defaults. Without the matching module, the feature does not appear in courses, groups or the personal menu.

    [:octicons-arrow-right-24: Modules overview](administration/Modules/index.md)

    [:octicons-arrow-right-24: Module Course](administration/Modules_Course.md)

    [:octicons-arrow-right-24: Module Catalog](administration/Modules_Catalog_2.0.md)

    [:octicons-arrow-right-24: Module Course Planner](administration/Modules_Course_Planner.md)

    [:octicons-arrow-right-24: Module Groups](administration/Modules_Groups.md)

-   :o_icon_o_icon_qpool:{ .lg .middle } __e-Assessment__

    ---

    Tests, the question bank, certificates and credit points are configured centrally. These settings apply to every course that assesses learners.

    [:octicons-arrow-right-24: e-Assessment overview](administration/e-Assessment_Administration/index.md)

    [:octicons-arrow-right-24: Question bank](administration/eAssessment_Question_bank.md)

    [:octicons-arrow-right-24: Test](administration/e-Assessment_Test.md)

    [:octicons-arrow-right-24: Certificates](administration/e-Assessment_Certificates.md)

    [:octicons-arrow-right-24: Credit points](administration/e-Assessment_Credit_Points.md)

-   :fontawesome-solid-plug:{ .lg .middle } __External tools and integrations__

    ---

    OpenOlat connects to video conferencing systems, document editors, AI providers and LTI tools. Each integration is configured once here and is then available in courses.

    [:octicons-arrow-right-24: External tools overview](administration/External_Tools_-_Administration/index.md)

    [:octicons-arrow-right-24: LTI 1.3 Integrations](administration/LTI_Integrations/index.md)

    [:octicons-arrow-right-24: BigBlueButton module](administration/BigBlueButton_module.md)

    [:octicons-arrow-right-24: Zoom integration](administration/Zoom.md)

    [:octicons-arrow-right-24: AI module](administration/External_Tools_AI.md)

-   :fontawesome-solid-credit-card:{ .lg .middle } __Life cycles and payment__

    ---

    Life cycles clean up courses, groups and accounts that are no longer in use. The payment modules define how bookings are paid for.

    [:octicons-arrow-right-24: Life cycles](administration/Life_cycles_-_Administration/index.md)

    [:octicons-arrow-right-24: Automatic Group Life Cycle](administration/Automatic_Group_Lifecycle.md)

    [:octicons-arrow-right-24: Payment modules](administration/Payment_modules/index.md)

    [:octicons-arrow-right-24: Invoice](administration/Payment_Invoice.md)

    [:octicons-arrow-right-24: PayPal Configuration](administration/Payment_PayPal.md)

-   :fontawesome-solid-users:{ .lg .middle } __User management__

    ---

    User managers and administrators create accounts, assign roles and maintain user data. This chapter also covers data protection and the deletion of accounts.

    [:octicons-arrow-right-24: User management overview](usermanagement/index.md)

    [:octicons-arrow-right-24: Create user](usermanagement/Create_User.md)

    [:octicons-arrow-right-24: Assign roles](usermanagement/Assign_roles.md)

    [:octicons-arrow-right-24: Manage user settings](usermanagement/Configure_User.md)

    [:octicons-arrow-right-24: Data protection](usermanagement/Data_protection.md)

-   :fontawesome-solid-server:{ .lg .middle } __Installation and operation__

    ---

    This chapter is for the people who run the server. It covers the installation, the update and the supporting tools OpenOlat needs for images, videos and PDF generation.

    [:octicons-arrow-right-24: Installation guide](installation/installGuide.md)

    [:octicons-arrow-right-24: Update guide](installation/updateGuide.md)

    [:octicons-arrow-right-24: imageMagick](installation/imageMagick.md)

    [:octicons-arrow-right-24: MySQL DB](installation/mysql.md)

    [:octicons-arrow-right-24: Windows support](installation/windows.md)

</div>

[To the top of the page ^](#admin_manual)
