# Personal Configuration: Settings {: #personal_configuration_settings}

![Entry Settings in the section Configuration of the personal menu, between the entries Profile and Password](assets/pers_menu_settings_v2_en.png){ width="242" class="aside-right lightbox" }

## Profile

Name | Settings
---------|----------
Icon | :o_icon_o_icon_settings:
Available since | Release 7.1 or earlier
Functional group | Configuration
Purpose | Adapt OpenOlat to your needs
Specialty / Note | Appears only if the administration makes the tool available

:octicons-device-camera-video-24: **Video Introduction (German)**: [User settings](<https://www.youtube.com/embed/7osBJ99FIN8>){:target="_blank"}

The settings allow you to adapt OpenOlat according to your needs. You find the settings in the personal menu under:<br>
`Personal menu > Settings`


## Tab System {: #tab_system}

You find the tab "System" in the personal menu under:<br>
`Personal menu > Settings > Tab "System"`

![The four sections of the tab System highlighted, from the general system settings to the reset of the configurations, so you find each section of this page in the tab](assets/pers_menu_settings_tab_system_v3_en.png){ class="shadow lightbox" title="System tab of the personal settings · 2026.12.07" }


### General system settings {: #general}

In the general system settings you see your account data. You also set the language, the notifications and the delivery of your e-mails here.

#### Username and roles {: #username_roles}

Here you see your username and your OpenOlat roles. Both entries are for viewing only and cannot be changed here.

#### Language {: #language}

Under "Language" you select the language in which OpenOlat shows you the interface. The change takes effect from the next login.

!!! info "Important"

    The language of course content is not affected by the language selection here.

#### E-mail notification {: #notification_interval}

Under "E-mail notification" you set how often at most you receive an e-mail with the news from your subscriptions. You can choose between: "Never", "Every two hours", "Every four hours", "Every twelve hours", "Daily", "Weekly" and "Monthly". If you make no choice, "Daily" applies. Depending on the configuration of your OpenOlat instance, fewer intervals are available, or the field does not appear at all.<br>
The chosen frequency is an upper limit: OpenOlat only sends you an e-mail if there is something new in your subscriptions. With "Never" you no longer receive notifications by e-mail. This applies regardless of the schedule of the instance. The news is not lost: your subscriptions remain, and you can see the news yourself at any time under `Personal menu > Subscriptions > Tab "News"` or via the bell icon in the respective course element. More about this: [Subscriptions](Subscriptions.md#view_notifications)<br>
The e-mail does not arrive exactly when your interval expires. OpenOlat sends notifications only at fixed times that apply to the whole instance, by default every two hours. At each of these times, OpenOlat checks whether the selected time has passed since your last e-mail and whether there is news in your subscriptions since then. Only if both are true do you receive an e-mail. An example: you have selected "Daily", and your last e-mail arrived at 8:10 a.m. The next e-mail arrives 24 hours later at the earliest, with the first sending after that. More about this: [Core configuration: Notifications](../../manual_admin/administration/Core_functions/index.md#notifications)<br>
![Users can suppress the e-mail with «Never», even though the sending is set up for the whole instance](assets/notifications_delivery_v1_en.svg){ class="shadow lightbox" title="Who decides whether a notification arrives? · 2026.11.12" }

!!! info "Contact"

    The schedule by which OpenOlat sends the notifications is part of the server configuration. For a change, contact your organisation.

#### E-mail delivery {: #mail_delivery}

Under "E-mail delivery" you set where OpenOlat delivers your e-mails. The field only appears when system administrators have switched on the internal inbox in the system administration: `Administration > Core configuration > E-mail`.<br>
**"Send e-mails to the internal inbox"** ("OpenOlat internal inbox"): The messages stay in OpenOlat. You read them under `Personal menu > E-mail`. In the notification mail you also find a note about new e-mails in the internal inbox.<br>
**"Send e-mails to the internal inbox and the address ..."**: OpenOlat puts every message into the inbox and forwards it to the address shown as well. The address shown is the one from your profile. This is the permanent forwarding.<br>
Your choice overrides the system-wide default setting. If you make no choice, the default of the system administration applies: [Email Settings](../../manual_admin/administration/E-Mail_Settings.md#e-mail-inbox-and-outbox).<br>
You can also forward a single message without this setting: [User tools: E-Mail](E-Mail.md#forward).

#### Character set used in download {: #charset}

Under "Character set used in download" you set in which character set OpenOlat archives the course data when you publish deleted course elements or delete a course permanently. OpenOlat stores these archives, for example with test and questionnaire results, in your [personal files](File_Hub.md#personal_files). By default, UTF-8 is preset. UTF-8 contains the characters of all languages, for example Arabic ones as well.

#### Document editor {: #document_editor}

Under "Document editor" you select which editor OpenOlat uses to open your documents. The field only appears when at least two external editors are available to you.


### Specific system settings {: #special}

So that you can continue working right where your work lies after login, you define here which page OpenOlat opens after login: the location last visited or a landing page.

![Resume last session is set to No, the field Landing page contains the link to a custom filter tab of the course list in Coaching](assets/pers_menu_settings_tab_system_special_landing_page_v1_en.png){ class="shadow lightbox" title="Section Specific system settings in the System tab · 2026.10.20" }

### Resume last session {: #resume_session}

In the selection "Resume last session" you specify what happens immediately after login. Your landing page is the page you set below in the field "Landing page". If you have not set one there, it is the landing page your organisation has set up for your role.

  * "No": OpenOlat opens your landing page after each login. This way you always start at the same place.
  * "Yes, automatically": OpenOlat opens the location you visited last. This way you continue without detour where you left off.
  * "Yes, on request": OpenOlat asks after login "Do you want to resume your last session?", and you decide anew at each login. With "Yes" you go to the location last visited, with "Landing page" to your landing page. If there is neither your own landing page nor one of your organisation, the second button is called "No".

If you tick the check box "Do not ask again" in this prompt, OpenOlat saves your answer as a setting: "Yes" sets "Resume last session" to "Yes, automatically", "Landing page" or "No" sets it to "No".

If you have never saved anything here, "No" is preselected by default: OpenOlat opens your landing page after login and does not ask. A saved choice is kept until you reset it under ["Reset configurations"](#reset) with the option "Personalized interface components". It is saved as soon as you have clicked "Save" in this section once, even if you only changed the field "Landing page", or as soon as you have ticked "Do not ask again" in the prompt. If you want to continue where you left off after login, select "Yes, automatically" or "Yes, on request" and click "Save" [:octicons-tag-16:{ title="from Release 21.1.1 (OO-9936)" }](https://track.frentix.com/issue/OO-9936){:target="_blank"}.

If there is no location last visited yet, for example at the first login, OpenOlat opens your landing page in any case.

If the selection "Resume last session" is missing, the function is switched off in the server configuration of your OpenOlat instance. OpenOlat then opens your landing page after each login.


### :o_icon_o_icon_landingpage: Landing page [:octicons-tag-16:{ title="from Release 10.0 (OO-986)" }](https://track.frentix.com/issue/OO-986) {: #landing_page}

Your organisation can set up a landing page for each role. If you have several roles, your organisation determines which of them defines your landing page. In the field "Landing page" you can set your own landing page. It takes precedence over the landing page of your organisation. So that OpenOlat opens it after each login, select "No" for "Resume last session". More about this: [Landing pages by role](../../manual_admin/administration/Landing_pages.md#role_based) and [What takes precedence over the landing page of your organisation](../../manual_admin/administration/Landing_pages.md#precedence)

!!! info "Important"

    A personal landing page does not appear in the rules your organisation uses to set up the landing pages. If OpenOlat opens an unexpected page after login, any request about it therefore first has to clarify whether a rule of your organisation or your personal landing page applies. You shorten this clarification if you state right away whether you have set a personal landing page.

With "Yes, automatically", OpenOlat hides the field "Landing page".

The easiest way is to open the desired page and click the landing page icon :o_icon_o_icon_landingpage: "Set current page as personal start page in profile" at the bottom left of the footer. Any OpenOlat page you have access to can become your personal landing page this way. You also get the link to a specific page via the action ["Share"](../basic_concepts/Navigation.md#share) at the bottom left of the footer. Select "Copy link" there and paste the link into the field "Landing page" [:octicons-tag-16:{ title="from Release 21.1 (OO-9693)" }](https://track.frentix.com/issue/OO-9693){:target="_blank"}.

You can also set a custom filter tab of a list as your personal landing page, for example a saved filter of the course list in Coaching. Open the tab and click the landing page icon :o_icon_o_icon_landingpage: in the footer. The page [Working with tables](../basic_concepts/Table_Concept.md) describes how to save a filter as a custom tab.

![Custom filter tab in the course list in Coaching, the landing page icon in the footer is marked: one click makes this filtered list the personal landing page](assets/pers_menu_settings_landing_page_icon_v2_en.png){ class="shadow lightbox" title="Page Courses in Coaching · 2026.12.10" }

If you clear the field "Landing page" and click "Save", the landing page of your organisation applies again.


### User tools [:octicons-tag-16:{ title="from Release 10.0 (OO-988)" }](https://track.frentix.com/issue/OO-988) {: #personal_tools}

So that you reach frequently used tools with one click, you select here which user tools appear directly at the top in the main navigation, to the left of your profile picture.<br>
Tools that are displayed as an icon in the main navigation are no longer listed in the personal menu.

**Example: "Calendar", "Booking orders", "Help" and "Print" have been moved from the personal menu to the main navigation**
![Calendar, Booking orders, Help and Print are checked and appear as icons at the top right of the main navigation, so you see which check box creates which icon](assets/pers_menu_settings_tab_system_pers_tools_v2_en.png){ class="shadow lightbox" title="Section User tools in the System tab · 2026.12.07" }

!!! tip "Tip"

    Do not try to enable all the tools; instead, select only the ones you use frequently. This keeps the main navigation uncluttered.


### Reset configurations {: #reset}

If you want to undo your personal adjustments, reset them to the default setting in the section "Reset configurations". You find the section in the personal menu under:<br>
`Personal menu > Settings > Tab "System"`

You select what is reset:

* "Personalized interface components (menu, tool boxes, tables, portal, calendar etc.)"
* "System configuration (notifications, e-mail, character set etc.)"
* "Session resume"

After a click on "Reset", OpenOlat logs you out automatically so that the default setting takes effect.

The option "Personalized interface components" resets all saved adjustments that the [tab "GUI preferences"](#tab_GUI) lists, for example hidden table columns. This also includes your personal [landing page](#landing_page), your choice for ["Resume last session"](#resume_session), your selection of [user tools](#personal_tools) and your [AI settings](#tab_ai_settings). If you only want to reset individual adjustments, use the buttons "Reset" or "Bulk reset" in the tab "GUI preferences" [:octicons-tag-16:{ title="from Release 21.1.3 (OO-9948)" }](https://track.frentix.com/issue/OO-9948){:target="_blank"}.

The option "Session resume" only deletes the location you visited last. Your choice for ["Resume last session"](#resume_session) in the section "Specific system settings" remains unchanged.

[To the top of the page ^](#personal_configuration_settings)

---


## Tab WebDAV {: #tab_webdav}

In the tab "WebDAV" you find the [WebDAV link to your OpenOlat instance](../basic_concepts/Using_WebDAV.md), which you can use to manage files. Via WebDAV you access your personal folder as an OpenOlat user. OpenOlat authors can organize their entire course files via WebDAV.

Under "Access data" you see your WebDAV username. If you have an OpenOlat password, you also use it for WebDAV. If you have no OpenOlat password, you define a separate WebDAV password with "Set password".

![WebDAV address of the instance and below it the access data: with an OpenOlat password you access WebDAV with your WebDAV username and your OpenOlat password](assets/pers_menu_settings_tab_webdav_v1_en.png){ class="shadow lightbox" title="WebDAV tab of the personal settings · 2026.10.20" }

[To the top of the page ^](#personal_configuration_settings)

---


## Tab MCP [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #tab_mcp}

If you work with an AI client such as Claude Code, ask it directly about your courses, your events of the week or your open to-dos. For this, the client connects to OpenOlat with a personal MCP token and works in your name. It sees and does only what you may see and do in OpenOlat. Keep the token secret like a password.

You find the tab "MCP" in the personal menu under:<br>
`Personal menu > Settings > Tab "MCP"`

You see the tab with a registered account as soon as the administration has switched on the [MCP server](../../manual_admin/administration/MCP_server.md). Your access is governed by a profile: it defines which functions your AI client calls in OpenOlat. These functions are called tools. If an active profile applies to your account, the tab shows the note "Fair use" and the sections "Your tools" and "Your tokens".

![The tab MCP shows the note Fair use, under Your tools what your AI client may read and modify, and under Your tokens each token with its expiry date](assets/pers_menu_settings_tab_mcp_v1_en.png){ class="shadow lightbox" title="Tab MCP under Personal menu > Settings · 2026.12.16" }

If the tab only shows "Your account has no MCP access. Ask your administrator.", no active profile applies to your account. The administration of your organisation assigns a profile to you or activates it.


### Fair use {: #tab_mcp_fair_use}

Below the introduction of the tab is the note "Fair use". Access through an MCP client belongs to your personal account and counts like a login to OpenOlat. Use it for your own learning and work. Automated mass queries, continuous polling in the background and passing a token to other persons or systems are not permitted. The terms of use of your organisation apply. By default, OpenOlat records the calls of tools that change data and the rejected requests of your client in an audit log that the system administrators can view.


### Your tools {: #tab_mcp_tools}

The section "Your tools" shows what your AI client may read and modify in OpenOlat. The tools are arranged in a tree by groups, for example "Courses" or "Projects", with one column each for "Read" and "Modify". The note above the tree states how many requests per minute your client may make. Depending on your profiles, the tools cover these groups:

* "General": for whom the client acts and which tools you get.
* "Courses": your courses from "My courses" and the details of a course, with your progress as far as OpenOlat shows it to you.
* "Events / Absences": your events as a participant or as a teacher and, as a teacher, the events with absences still to be recorded.
* "Subscriptions": the news from your subscriptions, at most 30 days back. Your client queries this news at most 10 times per minute.
* "Projects": read projects, notes, files, appointments, milestones, decisions and the timeline and, with the modifying tools, edit them.
* "To-dos": read your to-dos, create and edit personal to-dos and to-dos in projects.

System administrators define in profiles which tools you get, and they also add a tool there that you are missing. The profiles are located in the system administration under `Administration > Core configuration > MCP server > Tab "Profiles"`, see [Profiles](../../manual_admin/administration/MCP_server.md#profiles).


### Create token {: #tab_mcp_create_token}

1. In the section "Your tokens", click "Create token".
2. Under "Label", enter a name by which you recognise the token later, for example "Claude Code on my laptop".
3. Click "Create". By doing so, you accept the fair use of the MCP access.
4. The dialog "New MCP token" shows the token. Copy it now with "Copy token". OpenOlat shows the token only this once.
5. If Claude Code is installed on your computer, copy the ready-made command under "Command for Claude Code" with "Copy command" and run it in a terminal on this computer. Claude Code is then connected to OpenOlat. The command also contains the address of the MCP server, which another AI client needs together with the token.
6. Close the dialog with "I have copied the token".

![The dialog New MCP token shows the token with Copy token and the ready-made command for Claude Code with Copy command, I have copied the token closes it](assets/pers_menu_settings_tab_mcp_token_created_v1_de.png){ class="shadow lightbox" title="Dialog New MCP token in the tab MCP under Personal menu > Settings · 2026.12.16" }

!!! tip "Tip"

    OpenOlat shows the token only when it is created. After that, nobody can display it again, not even the administration. If you no longer have the token later, revoke it under "Your tokens" and create a new one.

In two cases, a note appears in place of the button "Create token". If it says "Your administrator has switched off the creation of tokens.", the administration creates your token and hands it over to you. If it says "You have the maximum of ... tokens.", first revoke a token that you no longer need.


### Your tokens {: #tab_mcp_tokens}

The section "Your tokens" lists your tokens with "Label", "Token ID", "Created" and "Expires". How long a token is valid is defined by the administration. After the date under "Expires", create a new token. With "Revoke" you invalidate a token, for example if you no longer use a device or someone else has learned the token. Within one minute, every client with this token loses its access.

[To the top of the page ^](#personal_configuration_settings)

---


## Tab Instant Messaging {: #tab_instant-messaging}

In the tab "Instant Messaging" you define the settings for the [chat function](../../manual_admin/administration/Instant_Messaging.md) and your communication status after login. With the option "Receive messages from all users" you specify whether all users may send you messages. Under "Default status after login" you choose between "Available", "Please do not disturb" and "Not available".

![Option Receive messages from all users and the three statuses Available, Please do not disturb and Not available, the same statuses as in the status menu of the main navigation](assets/pers_menu_settings_tab_instant-messaging_v1_en.png){ class="shadow lightbox" title="Instant Messaging tab of the personal settings · 2026.10.20" }


[To the top of the page ^](#personal_configuration_settings)

---


## Tab Terms of use {: #tab_terms_of_use}

Here you read the terms of use you agreed to the first time you logged in. The system administrators of your OpenOlat instance define their content.

If you no longer agree to the terms of use, you request the deletion of your OpenOlat account here with "Ask to delete your account". The request is sent as an email to an address configured by the system administration; the deletion itself is carried out by the user management. More about this: [Data protection](../../manual_admin/usermanagement/Data_protection.md#request_account_deletion)

![Text of the terms of use with the date of consent, button Ask to delete your account and three confirmed check boxes](assets/pers_menu_settings_tab_terms_of_use_v1_en.png){ class="shadow lightbox" title="Terms of use tab of the personal settings · 2026.10.20" }

[To the top of the page ^](#personal_configuration_settings)

---


## Tab User data {: #tab_user_data}

If you want to know which data OpenOlat has stored about you, request an overview in accordance with Article 15 of the GDPR from the operator here. The link "Support" opens an e-mail to the support for this.

As soon as the export is ready, you download the user data stored about you here with the button "Download the data". The file stays available for one month, after that a new export is required.

How the export is triggered and who is allowed to do so is described on the page [Data protection](../../manual_admin/usermanagement/Data_protection.md#export_user_data) in the administration manual.

[To the top of the page ^](#personal_configuration_settings)

---


## Tab GUI preferences {: #tab_GUI}

Here you find your saved adjustments, such as hidden table columns, and reset them selectively. OpenOlat stores the settings of the GUI (Graphical User Interface) in variables. With "Reset" in the row of a variable you reset this one variable, with "Bulk reset" the selected ones. The tab is intended for experts.

![Table of the stored GUI variables with the columns Attributed class and Key and one button Reset per row, so you reset a single variable](assets/pers_menu_settings_tab_gui_v1_en.png){ class="shadow lightbox" title="GUI preferences tab of the personal settings · 2026.10.20" }

[To the top of the page ^](#personal_configuration_settings)

---


## Tab AI settings [:octicons-tag-16:{ title="from Release 21.1 (OO-9784)" }](https://track.frentix.com/issue/OO-9784){:target="_blank"} {: #tab_ai_settings}

Some AI features of OpenOlat work automatically, without you calling them. In the tab "AI settings" you decide for each of these features whether OpenOlat may use it for your answers and images. You find the tab under:<br>
`Personal menu > Settings > Tab "AI settings"`

The tab only appears if system administrators have set up and activated at least one of the two AI features "Essay Grading" or "Image Description Generator" in the system administration: `Administration > External tools > AI module > Tab "AI features"`. It only shows the rows of the activated features. Guests do not see the tab, for them the default of the system administration always applies.

![AI settings tab with the highlighted rows AI feedback on free-text answers and AI image descriptions, each with the values Default (on), On and Off, so you see which choice applies to you](assets/pers_menu_settings_tab_ai_settings_v1_en.png){ class="shadow lightbox" title="AI settings tab of the personal settings · 2026.10.20" }

The tab shows one row per feature:

* **"AI feedback on free-text answers"** (AI feature "Essay Grading"): Your answer to an essay question in a quiz is sent to the AI, and you receive formative feedback, that is feedback for your learning. It does not award points and is not a grade. More about this: [AI feedback on free-text answers](../basic_concepts/Content_Editor/Editor_Quiz.md#ai_feedback)
* **"AI image descriptions"** (AI feature "Image Description Generator"): For an image that you upload, OpenOlat generates title, description, alternative text and tags with the AI. More about this: [Generate metadata with AI](../basic_concepts/Media_Center_Items.md#metadata_ai)

In each row you select one of three values and then click "Save":

* **"Default (on)" or "Default (off)"**: The setting that system administrators have made for everyone in the system administration applies. The addition in brackets shows whether the feature runs for you.
* **"On"**: The feature runs for you, even if the default is "off".
* **"Off"**: The feature does not run for you, even if the default is "on".

If the AI feedback is set to "Off", you answer free-text questions as usual, only no AI feedback appears. If the AI image descriptions are set to "Off", OpenOlat does not generate metadata in the background when you upload an image. You can still trigger the button "Generate metadata with AI" in the form yourself at any time.

As long as "Default (on)" or "Default (off)" is selected for the AI feedback, OpenOlat asks you at the start of a quiz with AI feedback whether the AI may correct your answers. With "On" or "Off", OpenOlat does not ask. More about this: [Consent to the AI correction](../basic_concepts/Content_Editor/Editor_Quiz.md#ai_consent)

If you selected "Always allow" in this dialog, the row here is set to "On". With "Allow once" or "Not now", the row stays at "Default", and OpenOlat asks again in every new attempt. If you want to be asked again, select "Default" and click "Save". After that the default of the system administration applies again. The option "Personalized interface components" under ["Reset configurations"](#reset) in the tab "System" sets your AI settings back to "Default".

System administrators set the default for everyone in the AI module with the switch "Default for users": [Default for users](../../manual_admin/administration/External_Tools_AI.md#ai_user_default)

[To the top of the page ^](#personal_configuration_settings)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[User tools: Subscriptions >](Subscriptions.md)<br>
[Core configuration: Overview >](../../manual_admin/administration/Core_functions/index.md)<br>
[Email Settings >](../../manual_admin/administration/E-Mail_Settings.md)<br>
[User tools: E-Mail >](E-Mail.md)<br>
[User tools: File Hub >](File_Hub.md)<br>
[Landing pages >](../../manual_admin/administration/Landing_pages.md)<br>
[Navigation >](../basic_concepts/Navigation.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)<br>
[Using WebDAV >](../basic_concepts/Using_WebDAV.md)<br>
[MCP server >](../../manual_admin/administration/MCP_server.md)<br>
[Module Instant Messaging >](../../manual_admin/administration/Instant_Messaging.md)<br>
[Data protection >](../../manual_admin/usermanagement/Data_protection.md)<br>
[Content Editor: Quiz and AI feedback >](../basic_concepts/Content_Editor/Editor_Quiz.md)<br>
[Information and settings for items in the Media Center >](../basic_concepts/Media_Center_Items.md)<br>
[External tools: AI module >](../../manual_admin/administration/External_Tools_AI.md)

**Further reading**<br>
[Personal Configuration: Profile >](Profile/index.md)<br>
[Personal Configuration: Password >](Password.md)<br>
[User tools >](Personal_Tools/index.md)<br>
[Chat >](../basic_concepts/Chat.md)

**youtube**<br>
[User settings (German)](<https://www.youtube.com/embed/7osBJ99FIN8>){:target="_blank"}

[To the top of the page ^](#personal_configuration_settings)
