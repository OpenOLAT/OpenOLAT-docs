# Badges {: #badges}

You want to make the achievements of your participants visible, for example a passed test or a completed course. With a badge, you recognise this achievement digitally, and the person can also show the badge outside of OpenOlat. This page explains what a badge is, which types there are and what must be switched on. The individual tasks are described on the subpages.


## What is a badge? {: #what_is_a_badge}

A badge is a digital learning badge following the Open Badges standard. It is online proof that a person has reached a goal. A badge consists of:

* an image in SVG or PNG format, depending on the template with a title on the image that you can customise
* details of the badge: description of the goal reached, period of validity, issuer and date of award
* a link to the public page of the badge

Unlike a paper certificate, a badge can be shared via a link, for example in a CV, in a portfolio or on your own LinkedIn profile. A badge is less formal than a certificate and is well suited to motivate learners along the way.

[To the top of the page ^](#badges)

---

## Three types of badges {: #badge_categories}

There are three types of badges. They differ in what the badge is awarded for:

* **Badge for a course:** The condition concerns the course as a whole, for example passing the course.
* **Badge for a course element:** The condition concerns an assessable course element, for example a passed test. Which course elements qualify is listed on the page [Create and edit badges](Create_and_Edit_Badges.md#create_for_course_elements).
* **Global badge:** across courses, independent of a single course.

This manual groups badges for a course and badges for a course element as course badges. A course badge always belongs to exactly one course. Its rules can concern the course and several course elements at the same time.

[To the top of the page ^](#badges)

---

## Global badges [:octicons-tag-16:{ title="from Release 18.0 (OO-6999)" }](https://track.frentix.com/issue/OO-6999) {: #award_a_global-badge}

A global badge recognises an achievement that goes beyond one course, for example several passed courses. Only system administrators create and award global badges, in the system administration. They award a global badge by hand or have it awarded automatically when the criteria "Courses passed" or "Badges earned" are met. How this works is described in the administration manual: [e-Assessment Administration: OpenBadges](../../../manual_admin/administration/e-Assessment_openBadges.md#global_badges).

[To the top of the page ^](#badges)

---

## Prerequisites {: #prerequisites}

To create and award badges in a course, two switches must be switched on. A third setting defines who awards badges by hand:

1. **OpenBadges in OpenOlat:** System administrators switch the module on in the system administration under: `Administration > e-Assessment > OpenBadges > Segment "Configuration"`.
2. **Badges in the course:** Course owners switch on "Award badges" in the course under: `Course > Administration > Settings > Tab "Assessment" > Section "Badges"`. Only then do the menu item "Badges" in the course administration, the tab "Badges" in the course editor and the badge entries in the "My course" menu of the toolbar appear.
3. **Manual awarding:** In the same section, under "Allow manual awarding of badges", you define who awards badges by hand. "for course owners" is always ticked. If you tick "for coaches", the coaches of the course also award badges.

Whether a single badge is awarded automatically or only by hand is defined when you create the badge, see [Award course badges](Award_Course_Badges.md).

[To the top of the page ^](#badges)

---

## Tasks around badges {: #tasks}

| Topic | Purpose |
|---|---|
| [Create and edit badges](Create_and_Edit_Badges.md) | Create a badge for the course or a course element with the wizard and change it later. |
| [Award course badges](Award_Course_Badges.md) | Define when OpenOlat awards a badge automatically, and award badges by hand. |
| [View awarded badges](View_Awarded_Badges.md) | See who has received which badge in the course, and find and share your own badges. |
| [Verify badge authenticity](Verify_Badges.md) | Prove with a badge file that a badge is genuine. |

[To the top of the page ^](#badges)

---

## Further information {: #further_information}

[e-Assessment Administration: OpenBadges >](../../../manual_admin/administration/e-Assessment_openBadges.md)<br>
[Course Settings - Tab Assessment >](../Course_Settings_Assessment/index.md)<br>
[Personal achievements/successes: Badges >](../../personal_menu/OpenBadges.md)<br>
[How do I award badges in my course? >](../../../manual_how-to/badges/badges.md)<br>
[The OpenBadges standard >](https://www.imsglobal.org/activity/openbadges)<br>
[Course editor: Overview >](../Course_Editor/index.md)

[To the top of the page ^](#badges)
