# Award course badges [:octicons-tag-16:{ title="from Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #award_a_course-badge}

Your badge is created, and your participants should receive it as soon as they reach the goal. OpenOlat awards a course badge automatically according to rules that you define when creating it, or you award it by hand. Every person who receives a badge gets an email with the badge attached, with automatic and with manual awarding.

Whether a badge is awarded automatically is defined in the wizard in the step "Award criteria" under "Award procedure", see [Create and edit badges](Create_and_Edit_Badges.md#badge_tool).

[To the top of the page ^](#award_a_course-badge)

---

## Who awards course badges {: #award_right}

* **Course owners** may always award badges by hand.
* **Administrators and learning resource managers** award and edit badges like course owners, but do not create new ones.
* **Coaches** only award badges if this is allowed in the course. Course owners allow it under `Course > Administration > Settings > Tab "Assessment" > Section "Badges"`: under "Allow manual awarding of badges" they tick "for coaches". Coaches then see the menu item "Badges" in the course administration. They edit and award badges but do not create new ones.

More about these settings under [Course Settings - Tab Assessment](../Course_Settings_Assessment/index.md#section_badges).

[To the top of the page ^](#award_a_course-badge)

---

## Award course badges automatically [:octicons-tag-16:{ title="from Release 19.0 (OO-7073)" }](https://track.frentix.com/issue/OO-7073) {: #award_criteria}

In the wizard, in the step "Award criteria", choose the award procedure "Award automatically" and define one or more rules. OpenOlat combines multiple rules with "And". The badge is awarded as soon as all conditions are met.

The following criteria are available for course badges:

* **Course is passed**: The course is passed. The criterion only takes effect if the course calculates "Passed".
* **Course score**: The course score reaches a defined comparison value.
* **Course element passed**: The selected assessable course element is passed.
* **Course element score**: The score of an assessable course element reaches a defined comparison value.
* **Another badge has already been earned**: Another badge of this course has already been earned.

In learning path courses, the following criteria are additionally available:

* **Course element completion criterion met** [:octicons-tag-16:{ title="from Release 19.1 (OO-8046)" }](https://track.frentix.com/issue/OO-8046): The completion criterion of the selected course element is met.
* **Learning path progress**: The course progress reaches a defined percentage.

The selection for "Course element passed" and "Course element score" contains the assessable course elements of the course, for example test, task or checklist. Structure course elements are not in this selection, also not in the wizard started from the tab "Badges" of a structure course element. For a badge after completing a course section, select the assessable course elements within the section as conditions, one rule "Course element passed" per course element, see [Create and edit badges](Create_and_Edit_Badges.md#create_for_course_elements).

[To the top of the page ^](#award_a_course-badge)

---

## Award course badges manually {: #award_manually}

A badge with the award procedure "Award manually only" is always awarded by hand. You choose the procedure in the step "Award criteria" when creating the badge. You can also award an automatically awarded badge by hand, for example to a person who met the criterion outside of OpenOlat.

How to award a badge by hand:

1. Open `Course > Administration > Badges`.
2. Expand the details of the badge with the plus icon at the start of the row, or open the detail page with a click on the name.
3. Click "Award manually". The button appears as soon as the course is published.
4. In the window "Award badge", select the persons.
5. Click "Award badge".

Course owners also find "Award manually" in the menu with the three dots at the end of the row.

In the course, you also reach the list of badges with the same buttons at an assessable course element, for example a test: open the course element and click the segment "Badges" at the top.

You can already select recipients when creating a badge, in the last step "Recipients".

[To the top of the page ^](#award_a_course-badge)

---

## Award course badges in the assessment tool {: #award_in_assessment_tool}

In the assessment tool, you award badges to several persons at once or directly while assessing one person. The button "Award badge" only appears if the course has badges. Coaches see it if manual awarding is allowed for them.

### Award to several persons {: #award_bulk}

1. Open `Course > Administration > Assessment tool`.
2. On the left, select the course or an assessable course element.
3. In the segment "Participants", select the persons.
4. Click "Award badge".
5. Under "Badge", select one of the badges of the course and confirm with "Award badge".

### Award to one person {: #award_person}

Open the view of the person in the assessment tool. The section "Badges" shows their badges. With the button "Award badge" you award another one.

More about the assessment tool under [Assessment tool: Participants](../Assessment_tool_tab_Users.md).

[To the top of the page ^](#award_a_course-badge)

---

## Further information {: #further_information}

[Create and edit badges >](Create_and_Edit_Badges.md)<br>
[Course Settings - Tab Assessment >](../Course_Settings_Assessment/index.md)<br>
[Assessment tool: Participants >](../Assessment_tool_tab_Users.md)<br>
[Badges >](index.md)<br>
[View awarded badges >](View_Awarded_Badges.md)<br>
[Assessment tool - overview >](../Assessment_tool_overview/index.md)<br>
[How do I award badges in my course? >](../../../manual_how-to/badges/badges.md)

[To the top of the page ^](#award_a_course-badge)
