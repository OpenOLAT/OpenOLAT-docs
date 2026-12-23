# Quality Management: Data collections {: #Quality_Management_Data_Collections}


## What is a data collection? {: #definition}


!!! info "Summary"

    A data collection surveys

    * a certain group of people
    * in a certain time window
    * on a certain topic
    * with a certain form.


* If you want feedback on the quality of teaching, courses, lecturers, etc., you give a questionnaire (form learning resource) to a specific group of people to complete.
* At the specified time, OpenOlat sends the [invitation you have set up](#tab_reminders) by email, with a link to the form learning resource.
* The quality management evaluates the participants' entries, e.g. also across different courses.
* At the end, OpenOlat generates a report which a definable group of people can access.
* Quality managers and administrators create data collections in the quality management.

![One form learning resource is used in two data collections, each with its own group of people and submission deadline](assets/quality_management_scheme_data_collection_v1_en.png){ class="lightbox" title="Scheme of a data collection · 2026.11.10" }


[To the top of the page ^](#Quality_Management_Data_Collections)

---


## Create new data collection [:octicons-tag-16:{ title="from Release 13.0 (OO-3685)" }](https://track.frentix.com/issue/OO-3685) {: #create_data_collections}

If you plan a survey, you create a data collection for it. For this, you need the role Quality manager or Administrator and a form. You open the quality management in the main navigation or, if space is limited, in the menu "More" on the far right. In the section "Data collections" you get to the list:<br>
`Quality management > Data collections > Button "Create data collection"`

![Section Data collections on the start page of the quality management and the menu More in the main navigation highlighted](assets/quality_management_data_collection_v1_en.png){ class="shadow lightbox" title="Start page of the quality management · 2026.11.10" }

![Button Create data collection highlighted, above the list of data collections with the status filters All to Done](assets/quality_management_data_collection_create_v1_en.png){ class="shadow lightbox" title="List of data collections · 2026.11.10" }

First, in the dialog "Select form", you select the form that the respondents complete. The dialog opens in the view "My entries" with the forms you own. Under "All", "Shared with me" and "Search" you also find forms of other owners that are shared with you for embedding. The conditions for this are described under [Using forms of other persons](Quality_Management_Surveys.md#forms_of_other_owners). Click the row of the form and then "Select". [:octicons-tag-16:{ title="from Release 21.2.1 (OO-10204)" }](https://track.frentix.com/issue/OO-10204)

In the dialog, you choose from existing forms. You create a new form beforehand in the [authoring area](Authoring/index.md): `Authoring > Create > Form`. Quality managers additionally need the role Author for this. If the dialog shows "No form yet", create a form first.

For a data collection, OpenOlat recommends a form with the status "Published" and the usage "Embedding". If the selected form differs from this, the dialog shows the tip "We recommend using a learning resource with the following settings:" and names the missing settings. With "Select" you use the form anyway, even with the usage "Standalone". What the usage means and how you filter the list is described under [Selecting a learning resource](../learningresources/General_Configuration_of_Course_Elements.md#select_learning_resource).

![The views in the dialog lead to your own and to shared forms, the tip names which settings the form lacks before you select it](assets/quality_management_data_collection_select_form_v3_en.png){ class="shadow lightbox" title="Dialog Select form · 2026.12.22" }

You then set up the data collection in five tabs. If an invitation is set up in the tab "Reminders", the participants receive an email with the link to the form at the specified time. At the end, OpenOlat generates a report which the persons named in the tab "Report access" can access. Quality managers and administrators also see the tab "Report" with the current state as soon as the data collection is running.


### Tab "Configuration" {: #tab_config}

Here you define which form the participants complete in which period. They can submit it until the time in the field "To". Under "Topic type" you select what the respondents assess, for example a course.

![Fields for title, period, form, organisations, topic type and course, the status is set to Preparation](assets/quality_management_data_collection_config_v2_en.png){ class="shadow lightbox" title="Tab Configuration of a data collection · 2026.12.23" }

You exchange the form as long as the data collection has the status "Preparation": click "Replace" next to the field "Form", select another form in the dialog "Select form" and click "Save" in the tab. If the status is already "Prepared", first set it back to "Preparation" via the status button. What the statuses mean is described under [Execute data collection](#execute_data_collection).

At the end of the submission period, the report is available to everyone who has online access in the tab "Report access".


### Tab "Participants" {: #tab_participants}

In this tab, you define whom you survey, i.e. who receives the invitation to participate with the link to the form by email.

With the button "Add participants" you search for users or take over the members of a course or a curriculum element. With "E-Mail invitation" you invite persons via their email address. [:octicons-tag-16:{ title="from Release 20.1 (OO-8329)" }](https://track.frentix.com/issue/OO-8329)

![Toggle Allow access via public link and menu Add participants with four sources from Search user to E-Mail invitation highlighted](assets/quality_management_data_collection_config_tab_participants_v1_en.png){ class="shadow lightbox" title="Tab Participants of a data collection · 2026.11.10" }

#### Public access [:octicons-tag-16:{ title="from Release 20.1 (OO-8330)" }](https://track.frentix.com/issue/OO-8330) {: #public_access}

If you also want to survey persons without an OpenOlat account, for example the guests of an event, switch on "Allow access via public link" in the section "Public access". OpenOlat enters a random value in the field "Link" that forms the end of the link. You can change it. The field "Preview" shows the complete link, and "Save" applies the setting. Any person who opens the link takes part in the data collection without being registered in OpenOlat. You change the switch as long as the data collection has the status "Preparation" or "Prepared".<br>
Next to the link, you copy it with "Copy to clipboard" or show it as a QR code with "Show QR code". With "Download PNG" you save the QR code as an image. If you show it on a slide at the end of an event, for example, the people present take part in the survey directly on their phone. More on this under [Copy links and pass them on as a QR code](../basic_concepts/Navigation.md#url_field). [:octicons-tag-16:{ title="from Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982)


### Tab "Reminders" {: #tab_reminders}

So that the respondents do not miss the data collection, you prepare the invitation and reminder emails here. OpenOlat sends them automatically as soon as the selected dispatch condition is met.

The invitation is an email to the participants with the link to the form. If no invitation is set up, OpenOlat sends no email, and you inform the participants by other means, e.g. in class.


### Tab "Action to-dos" [:octicons-tag-16:{ title="from Release 18.0 (OO-6781)" }](https://track.frentix.com/issue/OO-6781) {: #tab_action_to_dos}

If the results of a data collection or of a single form show a need for action, you respond directly with actions. You create to-dos in the context of the data collection and assign them to the persons responsible. They receive an email about the new to-do. All to-dos are available in the section ["Actions (To-dos)"](Quality_Management_To-dos.md).


### Tab "Report access" {: #tab_permission_report}

Here you define who accesses the reports after a data collection has finished and who is informed about it. In the tab "Report access" you determine<br>
a) who is allowed to see which reports<br>
b) and whether and how OpenOlat informs them.

![Role table with the columns Online access, Action to-do, Email when done and Email in case of qualitative feedback, below it the section Individual users](assets/quality_management_data_collection_tab_permission_report_v2_en.png){ class="shadow lightbox" title="Tab Report access of a data collection · 2026.11.09" }


The column "Role" names the recipients, for example "Invited user", "Participating user" or "Individual users". Which other roles appear there depends on the topic of the data collection.

* Column **Online access:**<br>The recipients named in the column "Role" access the reports online.
* Column **Action to-do:**<br>Defines what the recipients named in the column "Role" may do with the action to-dos of the data collection: "No access", "All readable, my editable", "My editable and create new ones", "All editable and create new ones" or "Full access".
* Column **Email when done:**<br>Defines whether the recipients named in the column "Role" receive an email as soon as OpenOlat has generated the report: "Always", "Never", "Insufficient" or "Insufficient or neutral". When the last two settings trigger an email is described under "Conditions for an email notification".
* Column **Email in case of qualitative feedback:**<br>The recipients named in the column "Role" receive an email as soon as OpenOlat has generated the report and the respondents have filled in text fields in the form or uploaded a file.
* Section **Individual users:**<br>Here you grant access to freely chosen users who do not have it through a role.


Quality managers and administrators see the current status of the data collection even before it is finished.

**Conditions for an email notification**<br>
Whether OpenOlat triggers an email with the settings "Insufficient" and "Insufficient or neutral" is calculated from the rubric elements of the form.<br>
For each rubric, OpenOlat calculates the average from the answers of all respondents to all questions of the rubric. It assigns this average to a rating using the value ranges (scale) in the configuration of the rubric: "insufficient", "neutral" or "sufficient". If the average does not fall within any value range, for example because none are defined, the rating is "not rated".

**Example:**

- The form contains 6 rubrics.
- No value ranges are defined for the first two rubrics, so their rating is always "not rated".
- For the other 4, OpenOlat determines the average and the rating.
- With the setting "Insufficient", OpenOlat sends the email if at least one rubric receives the rating "insufficient".
- With the setting "Insufficient or neutral", OpenOlat sends the email if at least one rubric receives the rating "insufficient" or "neutral".
- If "Insufficient" is set in this example, one of the rubrics 3 to 6 with the rating "insufficient" is therefore enough to trigger the email.


### Tab "Report" {: #tab_report}

As soon as the data collection is running, OpenOlat shows quality managers and administrators the tab "Report". It summarises the results of the data collection with their key figures. With "Print", "Export PDF" and "Export Excel" you output the report, for example for a meeting.

![The report shows the key figures of a data collection at a glance, such as period and return rate, above them the buttons Print, Export PDF and Export Excel](assets/quality_management_data_collection_report_v2_en.png){ class="shadow lightbox" title="Tab Report of a finished data collection · 2026.12.22" }

[To the top of the page ^](#Quality_Management_Data_Collections)

---

### Recommended forms {: #recommended_forms}

For surveys in quality management, you use form learning resources that you create in OpenOlat with the Content Editor. Rubric elements can be evaluated best. Free text fields are also possible, but OpenOlat does not evaluate them automatically. A form with several rubric elements, supplemented by one or two free text fields in which the respondents formulate their own comments, has therefore proven itself.

For more information on creating suitable forms for quality management, see:

[Quality Management: Surveys >](Quality_Management_Surveys.md)<br>
[What should a quality management form incorporate? >](Quality_Management_Surveys.md#what-should-a-quality-management-form-incorporate)<br>
[Forms in Rubric Scoring in a course >](../learningresources/Forms_in_Rubric_Scoring.md)

[To the top of the page ^](#Quality_Management_Data_Collections)

---


## Execute data collection {: #execute_data_collection}

OpenOlat starts a data collection with the status "Prepared" automatically as soon as its time window from the tab "Configuration" begins. You set the status via the status button of the data collection from "Preparation" to "Prepared" when everything is set up. With "In progress" in the same menu you start the data collection immediately. While it is "In progress", the surveyed persons complete and submit the form. After the deadline, it is no longer possible to submit the form.

[To the top of the page ^](#Quality_Management_Data_Collections)

---


## Finish data collection {: #complete_data_collection}

OpenOlat finishes a data collection automatically as soon as its time window has expired.

![The status Done at the top left shows that the data collection is finished, title and period are locked](assets/quality_management_closed_v2_en.png){ class="shadow lightbox" title="Configuration of a finished data collection · 2026.12.22" }

You edit a finished data collection only in the tabs

* Action to-dos and
* Report access

You can also finish a running data collection manually. To do this, open the menu of the status button "In progress" and select "Done". Confirm the dialog "Finish data collection now" with "Finish". Finishing is final, and the field "To" then shows the time at which you finished the data collection.

![The open menu of the status button In progress contains the entry Done](assets/quality_management_data_collection_close_manually_v1_en.png){ class="shadow lightbox" title="Configuration of a running data collection · 2026.12.23" }


[To the top of the page ^](#Quality_Management_Data_Collections)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Quality Management: Surveys >](Quality_Management_Surveys.md)<br>
[Authoring - Overview >](Authoring/index.md)<br>
[Course elements in the Course editor >](../learningresources/General_Configuration_of_Course_Elements.md)<br>
[Navigation >](../basic_concepts/Navigation.md)<br>
[Quality Management: Actions (To-dos) >](Quality_Management_To-dos.md)<br>
[Form as Rubric Assessment >](../learningresources/Forms_in_Rubric_Scoring.md)

**Further reading**<br>
[Quality Management: Overview >](Quality_Management/index.md)<br>
[Quality Management: Data Collection Generators >](Quality_Management_Data_Collection_Generators.md)<br>
[Quality Management: Analysis >](Quality_Management_Analysis.md)

[To the top of the page ^](#Quality_Management_Data_Collections)
