# Email Settings {: #email_settings}

In the email settings you define whether every account needs a unique email address, where OpenOlat delivers emails and what the emails look like. They are located in the system administration under:<br>
`Administration > Core configuration > E-mail`

The page has two segments: "Settings" with the specifications for the email address and the OpenOlat inbox, and "E-mail template" with the appearance of the emails sent.

## User email address [:octicons-tag-16:{ title="from Release 12.2 (OO-2981)" }](https://track.frentix.com/issue/OO-2981) {: #email_address}

In the section "User email address" you define which limitations apply to the email address of the users. Below each of the two options, a link states the number of accounts without an email address or without a unique one. The link opens the list of these accounts in the user management. If the email address or its uniqueness is optional, several OpenOlat features are not available, for example self registration, Vitero and WebDAV.

![Below Mandatory and Unique, one link each counts the affected accounts and opens their list](assets/e-mail_settings_email_address_v1_en.png){ class="shadow lightbox" title="Section User email address in the segment Settings · 2026.11.26" }

### Mandatory

If this option is *not* activated, it means that the email address is optional for an account. However, this will lead to limitations, as OpenOlat is set up for every person having an email address. For accounts without an email address, the following limitations occur (list is not exhaustive):

  * No real emails are sent.
  * No notifications are sent.
  * Login with the email address is not possible.
  * The password cannot be reset.

### Unique

If this option is switched off, several accounts can have the same email address. Among others, this has the following consequences:

  * **Login**: All persons log in with the username. Login with the email address is deactivated on the whole platform, also for accounts with a unique email address.
  * **Resetting the password**: Persons whose email address belongs to several accounts enter the username for this.
  * **Bulk assessment**: When coaches assess many participants at once, an email address can match several accounts. The person who assesses then [selects the account](../../manual_how-to/bulk_assessment/bulk_assessment.md#several_accounts).

!!! warning "Attention"

    If the email address is optional or not unique, an email does not reach every person via their email address. Therefore activate the internal [OpenOlat inbox](#e-mail-inbox-and-outbox): there every person receives their emails even without an email address of their own.

## E-mail inbox and outbox {: #e-mail-inbox-and-outbox}

OpenOlat has an internal inbox that lists all emails sent and received in OpenOlat in the personal inbox of each person: [User tools: E-Mail](../../manual_user/personal_menu/E-Mail.md). The OpenOlat inbox is an optional component.

### Enable the internal inbox

  * If the OpenOlat inbox is switched off, all emails created in OpenOlat are sent exclusively to the personal email address. The OpenOlat inbox is not visible in the user tools.
  * If the OpenOlat inbox is switched on, all received and sent emails are listed in the personal inbox of each person.

Under "Standard settings for e-mail sending" you define the default behaviour as a system administrator. You can change the selection when "Enable the internal inbox" is selected. The options are:

  * "Send e-mails to the internal inbox"
  * "Send e-mails to the internal inbox and the personal e-mail address"

In addition, every person can define in their personal [settings](../../manual_user/personal_menu/Settings.md#mail_delivery) under "E-mail delivery" where OpenOlat delivers their e-mails: `Personal menu > Settings > Tab "System"`. This own choice overrides your default setting. The default setting only applies to the persons who have not made a choice themselves. Without a valid e-mail address in the profile, no delivery to the outside takes place in any case.

Independently of both settings, every person forwards single messages from the inbox to their own address: [User tools: E-Mail](../../manual_user/personal_menu/E-Mail.md#forward).

### Inbox and outbox [:octicons-tag-16:{ title="from Release 12.2 (OO-2982)" }](https://track.frentix.com/issue/OO-2982)

For the inbox and the outbox you define separately what a person sees about the other recipients of an email. The same two checkboxes are available in both areas:

  * "Show the name of the recipient"
  * "Show e-mail address"

## E-mail template {: #template}

If the emails from OpenOlat are to match the corporate design of your organisation, you change the email template as a system administrator. It is the HTML frame into which OpenOlat places every email, and it determines the appearance of all emails. You will find it in the system administration under:<br>
`Administration > Core configuration > E-mail > Segment "E-mail template"`

You define the text of an individual email where the email originates ([Texts of individual emails](#mail_texts)), or in the language adaptation tool ([Texts of the system mail templates](#system_mails)).

A sent email consists of four parts: the template holds the text of the email and the footer, the CSS (formatting rules for HTML) provides fonts and colors.

![CSS, template, text and footer together make up the sent email](assets/e-mail_settings_template_structure_v1_en.svg){ class="shadow lightbox" title="Structure of a sent email · 2026.12.23" }

### Edit e-mail template {: #edit_template}

In the field "E-mail template" you change the HTML code of the template. Two variables have to be in it. OpenOlat replaces them when sending:

  * **$content**: the text of the email. It is usually adapted to the language of the recipient.
  * **$footer**: the footer. If a person sends the email, the footer appears in the language of this person. You change the text of the footer for each language with the [language adaptation tool](../../manual_how-to/language_adaption_tool/language_adaption_tool.md) (translation keys `footer.no.userdata` and `footer.with.userdata` in the package `org.olat.core.util.mail`).

!!! warning "Attention"

    Before saving, check that `$content` is in the template. If the variable is missing, the email arrives without its text, only with subject and footer. OpenOlat gives no warning, neither when saving nor when sending.

Copy the template to a text file before making major changes. You can restore the earlier version from it. With "Save", the changed template applies to all emails that OpenOlat sends afterwards.

### Fonts and colors of the emails {: #template_css}

Fonts, colors and the appearance of the buttons in the emails come from the theme that also defines the appearance of your whole instance. The field "CSS" above the template shows these formats for reference. It is read-only because the formats belong to the theme.

Every format belongs to a class, a name that you give to an HTML element, for example `<div class="o_email_content">$content</div>`. For the formats to take effect in your template, use these classes in the HTML code:

| Class | Purpose |
|---|---|
| `o_email_body` | Frame around the whole email, the other classes are inside it |
| `o_email_content` | Area with the text of the email (`$content`) |
| `o_email_footer` | Area with the footer (`$footer`) |
| `o_email_button` | Link that appears as a button |

The CSS changes with the theme. You choose another installed theme on the page [Customizing: Layout](Customizing_Layout.md#layout) in the "System layout" list. This changes the appearance of the whole instance. A customized theme brings its own formats for the emails. For this, contact the provider of your hosted instance.

### Preview of the email {: #template_preview}

You check on screen what an email with your template looks like: below the field "E-mail template", click "Save" and then "Preview". The saved template then already applies to new emails. The dialog "E-mail preview" shows a sample text in this template.

![Sample text in the look of the saved template, with title bar, button and footer](assets/e-mail_settings_template_preview_v1_en.png){ class="shadow lightbox" title="Dialog E-mail preview in the segment E-mail template · 2026.12.23" }

The preview uses a sample without a sender and a recipient. The footer can therefore appear in a language other than that of the interface.

If your last change is missing in the preview, save it and open the preview again. Until you save, the change is only in the field "E-mail template", even after reloading the page.

You discard an unsaved change by switching to another menu item and returning. The field then shows the saved template again.

### Reset to default {: #template_reset}

After a failed change, you restore the template that OpenOlat supplies: click "Reset to default" and confirm the prompt.

!!! danger "Attention"

    With the confirmation, OpenOlat permanently deletes your own template. Copy the HTML code to a text file beforehand if you want to reuse parts of it.

### Texts of individual emails {: #mail_texts}

Several functions of OpenOlat come with their own mail text. You adapt this text in the respective function, not in the email template:

  * [Course reminders](../../manual_user/learningresources/Course_Reminders.md#text): subject and mail text of every reminder, with their own variables.
  * [Course Element "E-mail"](../../manual_user/learningresources/Course_Element_EMail.md): subject and message as a template for the emails that the course element sends.
  * [Course Element "Test"](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md#tab_email_confirmation): subject and mail text of the confirmation after the test submission, either from the template or as your own text.
  * [Course Element "Task"](../../manual_user/learningresources/Course_Element_Task/Task_Setup.md#submission): pre-formulated text of the confirmation after the final submission, adaptable in the tab "Submission".
  * [Correction workflow of a test](../../manual_user/learningresources/Test_correction_workflow.md#tab_configuration): mail text for the notification of the correctors, either as your own text or from a template.
  * [Certification program](../../manual_user/area_modules/Course_Planner_Certification_Programs.md#config_tab_messages): templates of the prepared notifications and of the reminders for the recertification, adaptable in the tab "Messages".
  * [Members management](../../manual_user/learningresources/Members_management.md#add_members): in the last step of the wizard "Add members" you formulate the email to the new members, likewise with variables.
  * [e-Assessment Administration: Test](e-Assessment_Test.md#tab_correction-workflow): system-wide pre-formulated texts for the emails to the people involved in the correction workflow, in several languages.
  * [Automatic User Lifecycle](Life_cycles_-_Administration/Account_Lifecycle.md): notifications before and after account expiry, deactivation and deletion, each step separately formulated.
  * [Automatic Group Life Cycle](Automatic_Group_Lifecycle.md): notifications before and after the inactivation as well as before and after the deletion of a group.

### Texts of the system mail templates {: #system_mails}

Many emails are created without any action by a person: the validation code for the registration, the message before an account expires or the confirmation when joining a group. A system mail template sets the text of these emails. For these templates there is no text field in the system administration. Their text is stored under a translation key in the package of the respective function.

You adapt the text with the language adaptation tool in the system administration under:<br>
`Administration > Customizing > Language adaptation tool`

The guide [How do I use the language adaptation tool?](../../manual_how-to/language_adaption_tool/language_adaption_tool.md) shows step by step how to find the translation key for a text and how to change its value.

The obstacle is not the tool, but finding the translation key: the mail texts are spread over the packages of all functions that send emails. The quickest way is the [search of the language adaptation tool](../../manual_how-to/language_adaption_tool/language_adaption_tool.md#search_in_key_or_translation): enter a word from the mail text as "Search term", select the options "Translation" (searches the text instead of the key) and "Language" (searches all texts, including those not yet adapted) under "search in", and the entry "All packages" in the list of packages.

## E-Mail signature [:octicons-tag-16:{ title="from Release 18.0 (OO-6616)" }](https://track.frentix.com/issue/OO-6616) {: #signature}

With the E-Mail signature, OpenOlat appends the personal text of a person to the end of the emails that this person sends from OpenOlat via an email form, for example via the course element "E-mail", the course element "Participant list" or the members management. The text sits at the end of the message in the email form, where it can still be edited before sending. Every person enters their signature themselves: [Profile](../../manual_user/personal_menu/Profile/index.md).

On a new installation the field "E-Mail signature" is already in the profile: the property "emailSignature" is active in the system configuration and included in the context of the profile. If the field is missing from the profile of your instance, its saved configuration differs from this. Then check two places in the system administration under:<br>
`Administration > Customizing > User Properties`

What a property and a context are is explained on the page [User Properties](Customizing_User_Properties.md#user_properties).

**Step 1: Tab "Properties", activate the row "emailSignature"**

<details>
    <summary>Screen</summary>
	<img src="../assets/e-mail_settings_activate1_v2_en.png" alt="Switch in the column Active releases emailSignature system-wide" class="shadow lightbox" title="Tab Properties on the page User Properties · 2026.10.20" />
</details>

**Step 2: Tab "Contexts", click "Edit" in the row "org.olat.user.ProfileFormController"**

<details>
    <summary>Screen</summary>
	<img src="../assets/e-mail_settings_activate2_v2_en.png" alt="Link Edit in the row org.olat.user.ProfileFormController opens the property list of this context" class="shadow lightbox" title="Tab Contexts on the page User Properties · 2026.10.20" />
</details>

In the dialog "Edit context", switch on the switch in the column "Include" in the row "emailSignature". Only then is the field available in the profile.

<details>
    <summary>Screen</summary>
	<img src="../assets/e-mail_settings_activate3_v2_en.png" alt="Switched-on Include switch in the row emailSignature releases the field for the personal profile" class="shadow lightbox" title="Dialog Edit context · 2026.10.20" />
</details>

We recommend switching on only "Include" in this row. "Mandatory", "Admin only" and "User: readonly" stay off: this way every person enters their signature voluntarily and changes it themselves. This setting corresponds to the system configuration.

![Only Include switched on, Mandatory, Admin only and User: readonly switched off in the row emailSignature](assets/e-mail_settings_activate4_v1_de.png){ class="shadow lightbox" title="Dialog Edit context" }

## Further information {: #further_information}

**Mentioned on this page**<br>
[How and where can I do a bulk assessment? >](../../manual_how-to/bulk_assessment/bulk_assessment.md)<br>
[User tools: E-Mail >](../../manual_user/personal_menu/E-Mail.md)<br>
[Personal Configuration: Settings >](../../manual_user/personal_menu/Settings.md)<br>
[How do I use the language adaptation tool? >](../../manual_how-to/language_adaption_tool/language_adaption_tool.md)<br>
[Customizing: Layout >](Customizing_Layout.md)<br>
[Course Reminders >](../../manual_user/learningresources/Course_Reminders.md)<br>
[Course Element "E-mail" >](../../manual_user/learningresources/Course_Element_EMail.md)<br>
[Set up a test >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.md)<br>
[Set up a task >](../../manual_user/learningresources/Course_Element_Task/Task_Setup.md)<br>
[Test: Correction workflow >](../../manual_user/learningresources/Test_correction_workflow.md)<br>
[Course Planner: Certification programs >](../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[Members management >](../../manual_user/learningresources/Members_management.md)<br>
[e-Assessment Administration: Test >](e-Assessment_Test.md)<br>
[Automatic User Lifecycle >](Life_cycles_-_Administration/Account_Lifecycle.md)<br>
[Automatic Group Life Cycle >](Automatic_Group_Lifecycle.md)<br>
[Personal Configuration: Profile >](../../manual_user/personal_menu/Profile/index.md)<br>
[Customizing: User Properties >](Customizing_User_Properties.md)

**Further reading**<br>
[Core configuration: Overview >](Core_functions/index.md)<br>
[Self-registration >](Login_Self-Registration.md)<br>
[WebDAV >](WebDAV.md)

[To the top of the page ^](#email_settings)
