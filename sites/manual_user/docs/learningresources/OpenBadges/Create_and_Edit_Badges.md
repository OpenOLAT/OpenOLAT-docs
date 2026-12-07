# Create and edit badges [:octicons-tag-16:{ title="from Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #create}

You want to offer a badge in your course, for example for passing the final test. To do this, you create the badge once with a wizard: image, award criteria, details of the badge. After that, OpenOlat awards the badge automatically or you award it by hand.

Only course owners create a new badge. Administrators and learning resource managers can also edit and award badges; they are two [organisational roles](../../basic_concepts/Roles/index.md#org) with rights on all courses of their organisation. Coaches edit and award badges if manual awarding is allowed for them.

To create badges, system administrators must have switched on OpenBadges, and the switch "Award badges" must be switched on in the course under: `Course > Administration > Settings > Tab "Assessment" > Section "Badges"`. If the menu item "Badges" is missing in the course administration, one of the two is switched off. More about this under [Prerequisites](index.md#prerequisites) and [Course Settings - Tab Assessment](../Course_Settings_Assessment/index.md#section_badges).

[To the top of the page ^](#create)

---

## Create badges for course elements {: #create_for_course_elements}

In the course editor, assessable course elements have an additional tab "Badges". There you find the button "Create a new badge". The tab is available for these [course elements](../Course_Elements/index.md):

* Test
* SCORM 1.2, if the course element returns a score or "Passed"
* Task
* Group task
* Assessment
* Check list
* LTI page
* Portfolio task
* Video task in the mode "Test: Identify situations"
* Structure, if a score or "Passed" is calculated for the course element

If you create the badge in this tab, the wizard already adds a rule for this course element in the step "Award criteria", for example "Course element passed". For a structure course element, the wizard adds no rule: under "Choose new rule", select a rule for the assessable course elements of the section. The badge then appears in the tab "Badges" of these course elements, not in the tab of the structure course element. More about the types of badges under [Three types of badges](index.md#badge_categories).

[To the top of the page ^](#create)

---

## Create badges for the course {: #create_for_course}

You create a badge for the whole course in two places:

* **In the course editor:** In the course menu, click the top node, the course title. A tab "Badges" with the button "Create a new badge" appears on the right.
* **In the course administration:** Under `Course > Administration > Badges` you see all badges of the course. With the button "Create a new badge" you create further badges. If the badge is to concern a course element, choose the rule "Course element passed" or "Course element score" in the step "Award criteria" and select the course element there.

You find step-by-step instructions under [How do I award badges in my course?](../../../manual_how-to/badges/badges.md)

System administrators create global badges in the system administration, see [e-Assessment Administration: OpenBadges](../../../manual_admin/administration/e-Assessment_openBadges.md#global_badges).

[To the top of the page ^](#create)

---

## The wizard {: #badge_tool}

After a click on "Create a new badge", a wizard guides you step by step through the creation. System administrators create global badges with the same wizard; the steps differ slightly there.

If you are the owner of a course that already has a course badge, the wizard starts with the step "Starting point". This applies to this course and to any other of your courses. There you choose "Create a new badge" or "Create from existing badge". With the second option, you choose a badge from your courses and adopt its details. The wizard takes over the image and the customization unchanged and skips these two steps. You adapt the other details in the following steps.

1. **Image**: Select a template or upload your own image. OpenOlat supports the image formats SVG and PNG. For your own image, select "Own badge" and upload the file. With the categories above the templates, you narrow down the selection.
![Categories above the templates, Own badge in first place for your own image, the template Check mark on shield is selected](../assets/openbadges_wizard_image_v1_en.png){ class="shadow lightbox" title="Step Image in the wizard for course badges · 2026.10.22" }

2. **Customization**: If the template was created with variables, you change for example the background colour and the title of the template. This step only appears for customisable templates.
![Background color Bronze and title Passed with preview, so you see the finished badge before you continue](../assets/openbadges_wizard_customization_v1_en.png){ class="shadow lightbox" title="Step Customization in the wizard for course badges · 2026.10.22" }

3. **Award criteria**: Fill in the criteria description and choose the award procedure: "Award automatically" based on the selected criteria, or "Award manually only". The criteria are described in [Award course badges](Award_Course_Badges.md#award_criteria). When you create a new version, this step is skipped and the award criteria remain unchanged.
![Criteria description, award procedure Award automatically and the rule Course element passed, so you define what the badge is awarded for](../assets/openbadges_wizard_award_criteria_v1_en.png){ class="shadow lightbox" title="Step Award criteria in the wizard for course badges · 2026.10.22" }

4. **Details**: Mandatory details are the name, description and issuer of the badge. Under "Language" you select the language of the badge. Optionally, you enter an issuer URL and an issuer email. If system administrators have added LinkedIn organizations in the system administration under `Administration > e-Assessment > OpenBadges > Tab "Configuration"`, you select one of them under "LinkedIn organization". Under "Expiration" you choose "Never" or "Valid for" with a validity period, for example 12 months. OpenOlat assigns the version itself: a new badge starts with the first version, and each new version increases the version number.
![Fields Language, Name, Description, Issuer, Issuer URL, Issuer email, LinkedIn organization and Expiration with a validity period of 12 months, there is no field for the version](../assets/openbadges_wizard_details_v1_en.png){ class="shadow lightbox" title="Step Details in the wizard for course badges · 2026.10.22" }

5. **Summary**: Shows the image, name, language, description, badge expiry and the award criteria for checking.
![Badge image, name, language, description, badge expiry after 12 months and the rule, if the course element is passed, then the badge is awarded](../assets/openbadges_wizard_summary_v1_en.png){ class="shadow lightbox" title="Step Summary in the wizard for course badges · 2026.10.22" }

6. **Recipients**: Shows in a preview which participants receive the badge based on the criteria immediately after "Finish". For manual awarding, you select the recipients here. This step only appears if the course has participants. As long as the course is not published, the preview shows no recipients. As soon as you publish the course, OpenOlat awards an automatically awarded badge to everyone who then meets the criteria.
![Recipients preview with the list of participants who receive the badge immediately after Finish, so you see before completing to whom the badge goes](../assets/openbadges_wizard_recipients_v1_en.png){ class="shadow lightbox" title="Step Recipients in the wizard for course badges · 2026.10.22" }

!!! note "Note"

    If you copy an entire course, the copy also takes over the badges of the course. More about this under [Copy (a course)](../Course_Copy.md).

[To the top of the page ^](#create)

---

## Edit badges {: #edit}

How you change a badge depends on its status. The column "Status" in the list of badges shows it:

* **Status "Preparation":** The badge has not yet been awarded to anyone. With "Edit badge" you open the wizard at the step "Award criteria" and change the criteria and details. You do not change the image and the customization there.
* **Status "Active":** The badge has been awarded at least once. Instead of editing, you choose "Create a new version and edit". [:octicons-tag-16:{ title="from Release 20.1 (OO-8287)" }](https://track.frentix.com/issue/OO-8287) You adapt the image and the description. The award criteria and the validity period remain unchanged, and badges already awarded keep their previous version. If other criteria are to apply, create a new badge, for example with "Create from existing badge". The list of badges shows the version in a separate column.

You find these actions in two places:

* **In the course administration:** Under `Course > Administration > Badges` you expand the details of a badge with the plus icon at the start of the row. There you find the buttons "Edit badge" or "Create a new version and edit". Course owners also find the same actions in the menu with the three dots at the end of the row. A click on the name opens the detail page of the badge with the tabs "Overview" and "Recipients".
* **In the course element:** Open an assessable course element in the course, not in the course editor. Its tab "Badges" shows the badges of the course whose rules concern this course element, with the same buttons.

Coaches only see the menu item "Badges" in the course administration and the tab "Badges" in the course element if manual awarding is allowed for them. They edit and award badges but do not create new ones, see [Award course badges](Award_Course_Badges.md#award_right).

[To the top of the page ^](#create)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Settings - Tab Assessment >](../Course_Settings_Assessment/index.md)<br>
[Course elements at a glance >](../Course_Elements/index.md)<br>
[Badges >](index.md)<br>
[How do I award badges in my course? >](../../../manual_how-to/badges/badges.md)<br>
[e-Assessment Administration: OpenBadges >](../../../manual_admin/administration/e-Assessment_openBadges.md)<br>
[Award course badges >](Award_Course_Badges.md)<br>
[Copy (a course) >](../Course_Copy.md)

**Further reading**<br>
[View awarded badges >](View_Awarded_Badges.md)<br>
[Course Administration: Overview >](../Administration/index.md)

[To the top of the page ^](#create)
