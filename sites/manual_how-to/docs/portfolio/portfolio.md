# How do I prepare the creation of personal portfolios by participants? {: #portfolio}

??? abstract "Goal and content of this guide"

    Are you planning for your course participants to create individual portfolios? Below you will learn which options OpenOlat offers you for this.

??? abstract "Target group"

    [x] Authors [x] Coaches  [x] Participants

    [x] Beginners [x] Advanced users  [ ] Experts


??? abstract "Expected prior knowledge"

    * ["How do I create my first OpenOlat course?"](../my_first_course/my_first_course.md)<br>


??? abstract "Terms briefly explained"

    | Term | German | Meaning |
    |---|---|---|
    | ePortfolio | ePortfolio | The module for portfolio work |
    | Binder | Mappe | The collection, divided into sections |
    | Section | Bereich | Chapter of a binder |
    | Entry | Eintrag | A page in a binder |
    | Assignment | Aufgabe | Task within a section (not the course element) |
    | Evaluation | Einschätzung | Completed form for an assignment |
    | Assessment | Bewertung | Points and pass/fail per section |
    | Sharing | Freigabe | Access rights to a binder |
    | Portfolio template | Portfoliovorlage | The binder (template) from which copies are created. It is stored as a learning resource in the author area. |

---


## What is a portfolio? {: #definition}

The ePortfolio is the OpenOlat module with which learners document their own learning processes, reflect on them and share them for feedback. Each person collects their work, evidence and reflections in a binder, structures it into sections and entries, and decides for themselves who may see which parts. Coaches and invited persons can comment on and assess shared content.

[General information about the portfolio >](../../manual_user/area_modules/Portfolio_General_Information.md)<br>

[Back to top ^](#portfolio)

---


### What is a portfolio used for? {: #purpose}

The portfolio makes a person's learning and competence progress visible over a longer period. The focus is not only on the result but on the path to it: learners document what they can do and how they achieved it. Typical usage scenarios are reflection tasks, internship and competence records, and the accompanying documentation of a course of education or training.

The system administration switches the module on or off under:<br>
`Administration > e-Assessment > ePortfolio`

Before you plan the creation of portfolios by participants, you should have developed a clear idea of what the portfolio is intended to achieve.

[Back to top ^](#portfolio)

---


### What can a portfolio contain? {: #content}

The individual portfolios can contain:

* self-created binders (independent of a specific course)
* self-created binders (in connection with a specific course)
* binders of other people that they have shared with me
* entries within the binders (text with inserted links, images, etc.)
* files attached to entries

[Components of the portfolio >](../../manual_user/area_modules/Components_of_the_portfolio/index.md)<br>
[The Portfolio Editor >](../../manual_user/area_modules/The_portfolio_editor_17_1.md)<br>

[Back to top ^](#portfolio)

---

### How is a portfolio structured? {: #structure}

A portfolio is structured hierarchically:

- **Binder**: the top-level collection in which a person organises their portfolio work.
- **Section**: a chapter of the binder, with title, summary and start and end date. There are no subsections.
- **Entry**: a page in a section, built with the Content Editor from text, images, videos, documents and forms. An entry answers an assignment or stands on its own.
- **Assignment**: a task in a section, specified by the portfolio template. The learner answers it with an entry.

[Back to top ^](#portfolio)

---


### Where do participants create their portfolio? {: #create}

Portfolios can be created

* in the "Portfolio task" course element within a course
* in the personal menu, in the section "User tools", menu item "Portfolio 2.0"
* if adjusted in the personal settings: via an icon in the main navigation instead of in the user tools

Creation always takes place in the [portfolio editor](../../manual_user/area_modules/The_portfolio_editor_17_1.md).

[Back to top ^](#portfolio)

---


## Where can portfolio content be viewed? {: #view}

### Where can participants view their own portfolio content? {: #participants}

All OpenOlat users find their own portfolio in the **personal menu**. When they open **Portfolio 2.0** there, each person reaches their own portfolio content:

- **My binders**: the list of all your own binders. New binders are created here: empty, from a template, from a portfolio task of a course or from existing entries.
- **My entries**: all your own entries in chronological order, independent of the binder, supplemented by the **timeline**.
- **Media Center**: the personal storage place for images, videos, documents and other media that can be embedded in entries.
- **Shared with me**: binders and entries that other people have shared. Coaches find the binders of their learners here.
- **Shared by me**: your own binders that you have opened up to others.
- **Trash**: deleted binders and entries that can be restored or permanently deleted.

[More about the personal menu >](../../manual_user/personal_menu/index.md)<br>
[Back to top ^](#portfolio)

---

### How and where can other people view the portfolio content? {: #others}

Via the "Sharing" tab of a binder, the owner grants access rights. They select course members, course coaches or course owners, or invite external people by email, and determine the shared sections and entries as well as the level: "read", "comment" and/or "assess". Whoever receives the right to assess automatically also has the right to comment.

Shared binders of other people can likewise be found by everyone in their personal menu under:<br>
`Portfolio 2.0 > Shared with me`

[Back to top ^](#portfolio)

---

### Where can coaches view and assess the portfolio content? {: #coaches}

As a coach, you find the portfolio content of the participants in the **course element** "Portfolio task". Select it in the course menu, then the segment "Participants" and there a person. OpenOlat shows all entries and binders that are shared for assessment and commenting.

The segments are the buttons that appear side by side above the view of the course element, among them "Overview", "Participants" and "Preview". The active segment is highlighted, and a click on another one switches the view below.

Another way to access it is via the **assessment tool**: `Course > Administration > Assessment tool`. There too, select the course element, the segment "Participants" and a person. You assess and comment as in the course element.

In the **personal menu** too, coaches find the binders and entries to be assessed under `Portfolio 2.0 > Shared with me`.<br>
As a coach, select the binder of the desired person in the segment "Binders" and assess each **section** of the binder in the "Grading" tab, depending on the setting of the course element with points, "Passed" or both. You comment on individual entries.

![Table per section with the number of entries by status, the "Passed" checkbox, the "Points" field and the "Close section" button: here you assess each section of the binder](assets/portfolio_coaches_assess_v1_en.png){ class="shadow lightbox" title="Binder, Grading tab · 2026.12.07" }

The result of an assessment flows into the course's assessment tool via the **Portfolio task** course element.

!!! info "Important"

    As a coach, you see a binder collected from the course as soon as the participant has shared it. Publishing an entry is a separate step. If a binder is missing, ask the person to share it.


[Back to top ^](#portfolio)

---


## How and where can a portfolio be prepared? {: #prepare_a_portfolio}

For preparing personal portfolios that your participants then fill in themselves, there are 3 ways in OpenOlat:

### Way 1: With a prepared portfolio template {: #create_with_template}

The usual "prepared" way runs via a portfolio template:

1. Create a portfolio template<br>
\- Create a new learning resource of type portfolio template:<br>
`Authoring > Create > Portfolio 2.0 template`<br>
\- Structure the template into sections<br>
\- Optionally define assignments per section. This gives participants concrete work assignments, for each of which they create an entry.<br>
\- If needed, set a start and an end date per section

2. Distribute the template to the participants<br>
To ensure all participants receive their own personal copies, embed the template in a course:<br>
\- Add the Portfolio task course element<br>
\- Select the portfolio template in the "Learning content" tab<br>
\- If needed, configure points and passed in the "Assessment" tab<br>
\- Publish the course and assign participants<br>

When a participant clicks **Collect portfolio task** in the course element, OpenOlat creates their personal binder from the template. They then fill it in independently and supplement it with entries.

### Way 2: Free portfolio without a template
Participants can also, on their own initiative, create an empty binder in their personal menu under "Portfolio 2.0" and structure it freely. Here, as a course owner, you do not prepare a template; you only set the framework in a set of instructions. This is suitable for open, self-directed tasks.

### Way 3: Free portfolio with a template
Alternatively, under "My binders", participants can also use **Create new binder** to create a binder based on a template, a binder for a portfolio task from a course or a binder from entries. Which kinds of binders participants may create themselves is defined by the system administration: `Administration > e-Assessment > ePortfolio`.

[More about the free portfolio >](../../manual_user/area_modules/My_portfolio_binders.md#individual-portfolio-binders)<br>
[Back to top ^](#portfolio)

---

## Creating a portfolio {: #create_a_portfolio}


### Creating a template {: #creating_a_template}

!!! info "Important"

    In the context of the portfolio there are two different templates that must not be confused:

    - **Portfolio template:** The entire binder that authors build in the **Portfolio 2.0 template** learning resource (sections with assignments, dates, settings). Everyone who collects the portfolio task or books the template receives their own copy. Changes to the template are synchronised into the copies.

    - **Template:** A single document or a form in the **template folder** of a binder, from which users create a new entry.

1. **Create the "Portfolio 2.0 template" learning resource:**<br>
`Authoring > Create > Portfolio 2.0 template`, assign a title and click **Create**.

2. **Design the template with "sections" and "assignments"**<br>
The structuring is done in sections. Sections cannot be divided into subsections.
Per section, the author creates assignments of type free text or form.<br>
[More about creating a portfolio template >](../../manual_user/learningresources/Portfolio_template_Creation.md)

3. **Central preparation settings:**<br>
`Authoring > "Title of the portfolio template" > Administration > Settings > Tab "Options"`<br>
Under **Portfolio template's options** you define what participants can later do in their binder:<br>
\- **Users are allowed to create new entries**: create their own, independent entries in addition to the predefined assignments (deactivated by default),<br>
\- **Users are allowed to delete binders**: delete their binder again,<br>
\- **Add template folder**: the binder receives a template folder with templates for new entries,<br>
\- **Templates mandatory for new entries**: only appears with a template folder; new entries are then created only from a template.<br>
[More about the setting options of portfolio templates >](../../manual_user/learningresources/Portfolio_template_Administration_and_editing.md)


4. **Distribute the template via the "Portfolio task" course element**<br>
\- `Course > Administration > Course editor > Course element "Portfolio task" > Tab "Learning content"`: assign a template or create a new one directly.<br>
\- For assessment, additionally configure the "Assessment" tab.<br>
\-  **Important**: Once participants have collected the template, it can no longer be exchanged.<br>
[More about the Portfolio task course element >](../../manual_user/learningresources/Course_Element_Portfolio_Task.md)<br>



5. **How participants get to their own binder**<br>
\- Participants click "Collect portfolio task" in the course.<br>
\- This creates a personal copy that appears in the personal menu under `Portfolio 2.0 > My binders` (with a red margin stripe and course note).<br>
\- Then they fill in the assignments and publish the entries.<br>
[More about the Portfolio task course element >](../../manual_user/learningresources/Course_Element_Portfolio_Task.md)

[Back to top ^](#portfolio)

---


### Creating a "Portfolio task" course element

Insert a new "Portfolio task" course element as usual under:<br>
`Course > Administration > Course editor > Insert course elements`

The "Portfolio task" course element distributes a portfolio template to the participants. With the **Collect portfolio task** step, each participant creates their own binder from it, which appears under **My binders** with the course name.

!!! info "Important"

    Once a person has collected it, the template can no longer be exchanged in the course element.



[Back to top ^](#portfolio)

---

### Creating a binder {: #creating_a_binder}

A binder can be created in these ways:

- empty,
- based on a **portfolio template**,
- for a portfolio task from a course,
- from existing entries,
- or by collecting a portfolio task directly in a course (see [Way 1](#create_with_template)). Binders collected from a course carry a red margin stripe and the name of the course on their tile under "My binders".

This is how you reach the buttons for creating:

- Open the personal menu.
- Click the menu item "Portfolio 2.0" there.
- Click the "Go to my binders" icon.

![Icon "Go to my binders" highlighted, next to it "Show my entries", "Open media center" and "Go to trash": it opens the page with your binders](assets/portfolio_creating_a_binder1_v1_en.png){ class="shadow lightbox" title="Portfolio, My portfolio · 2026.12.07" }

- Here you find the button "Create new binder" twice: at the top right and in the "Create a new binder" box. The button at the top right directly creates an empty binder. In the box, you choose the kind of new binder in the dropdown menu; which kinds appear there is defined by the system administration.

![Button "Create new binder" highlighted at the top right and as a dropdown menu in the box, next to it an existing binder: two ways to a new binder](assets/portfolio_creating_a_binder2_v1_en.png){ class="shadow lightbox" title="Portfolio, My binders · 2026.12.07" }

If you open a binder with "Open" on its tile, its toolbar sits above the tabs of the binder ("Overview", "Entries" and so on):

- With "Create new section" you add a section, a chapter of the binder.
- With "Create new entry" you write a new entry, with "Import entry" you take over entries you have already written.
- With "Edit metadata" you change the title, summary, teaser image and categories of the binder. With "Export binder" you download the binder as a file or display it on a single page, with "Delete binder" you move it to the trash.

In a binder from a portfolio template, including a binder collected in a course, only the actions that the template allows appear. Which settings these are is described under [Creating a template](#creating_a_template), step 3.<br>
[The toolbar of a binder >](../../manual_user/area_modules/My_portfolio_binders.md#binder_toolbar)

[Back to top ^](#portfolio)

---

### Creating an entry {: #creating_an_entry}

The owner structures the binder into sections, first writes their entries as a **draft** and then **publishes** them. A published entry can no longer be edited, only commented on, until coaches request a revision.

Entries can be tagged with **categories** (freely chosen keywords for filtering and searching) and with **competences** (levels of a linked taxonomy).

- Open the personal menu.
- Click the menu item "Portfolio 2.0" there.
- Click the "Show my entries" icon.

![Icon "Show my entries" highlighted, next to it "Go to my binders", "Open media center" and "Create new entry": it opens the list of your entries](assets/portfolio_creating_an_entry1_v1_en.png){ class="shadow lightbox" title="Portfolio, My portfolio · 2026.12.07" }

- Here you find the button "Create new entry" twice: at the top right and in the "Create a new portfolio entry" box.

![Button "Create new entry" highlighted at the top right and in the box, on the right the timeline of the entries: two ways to a new entry](assets/portfolio_creating_an_entry2_v1_en.png){ class="shadow lightbox" title="Portfolio, My entries · 2026.12.07" }

[Back to top ^](#portfolio)

---

### Commenting on an entry

Whether the option to comment on and assess a portfolio exists is determined by the person who owns the binder or entry, through sharing. Only if the binder or entry has been shared can other people, including coaches, access it. How sharing works is described under [How and where can other people view the portfolio content?](#others)

You find a detailed description of commenting and assessing here:<br>
[Commenting on and assessing a portfolio task >](../../manual_user/learningresources/Portfolio_assignment_Grading.md)

[Back to top ^](#portfolio)

---

### Assignments and evaluation

An assignment in a section is of one of these types:

- **Free text**: answered directly in the Content Editor.
- **Form**: filled in and produces an **evaluation**.

A **document** is not a type of assignment but a template in the template folder of the binder, from which users create a new entry.

For assignments of type form, the person assesses themselves (**self-evaluation**); depending on the setting, shared persons give an **external evaluation**, openly or anonymously. The analysis compares several evaluations with one another.

[Back to top ^](#portfolio)

---

## Checklist {: #checklist}

The checklist summarises the preparation steps of this guide.

1\. Preliminary considerations

- [x] Goal of the portfolio clarified<br>(reflection, competence record, internship/training documentation)
- [x] Decided whether the portfolio should be created course-related or independently
- [x] Ensured that the **ePortfolio** module is activated in the system administration: `Administration > e-Assessment > ePortfolio`
- [x] Preparation way chosen:
    - [x] Way 1: with a prepared portfolio template
    - [x] Way 2: free portfolio without a template
    - [x] Way 3: free portfolio with a template

2\. Create a portfolio template (Way 1)

- [x] **«Portfolio 2.0 template»** learning resource created with a title: `Authoring > Create > Portfolio 2.0 template`
- [x] Template structured into **sections** (no subsections possible)
- [x] **Assignments** defined per section (free text or form)
- [x] Start and end date per section set if needed

3\. Settings of the template: `Portfolio template > Administration > Settings > Tab "Options"`

- [x] Defined whether participants may create their own, independent entries
- [x] Defined whether participants may delete their binder
- [x] Defined whether the binder receives a template folder
- [x] Defined whether new entries are created only from a template

4\. Distribute the template via the course

- [x] **«Portfolio task»** course element inserted: `Course > Administration > Course editor > Insert course elements`
- [x] Portfolio template assigned in the «Learning content» tab (or newly created)
- [x] For assessment: «Assessment» tab configured (points and passed)
- [x] Course published and participants assigned
- [x] Noted: after the first collection, the template can no longer be exchanged

5\. Ensure use by participants

- [x] Participants know how to **collect the portfolio task**
- [x] Personal copy appears in the personal menu under `Portfolio 2.0 > My binders`
- [x] Participants know the process: fill in assignments → write entries as a draft → publish

6\. Sharing and assessment

- [x] Participants know that they must share binders/sections via the **Sharing** tab
- [x] Access levels clarified: "read", "comment", "assess"
- [x] Noted: without sharing, even coaches cannot see the binder (publishing ≠ sharing)
- [x] Coaches know where assessment happens (course element, assessment tool or in the personal menu under `Portfolio 2.0 > Shared with me`)
- [x] Noted: assessment happens per **section** (points and pass/fail); individual entries are only commented on

[Back to top ^](#portfolio)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[How do I create my first OpenOlat course? >](../my_first_course/my_first_course.md)<br>
[Portfolio - General Information >](../../manual_user/area_modules/Portfolio_General_Information.md)<br>
[Components of the portfolio >](../../manual_user/area_modules/Components_of_the_portfolio/index.md)<br>
[The Portfolio Editor >](../../manual_user/area_modules/The_portfolio_editor_17_1.md)<br>
[Personal menu >](../../manual_user/personal_menu/index.md)<br>
[My binders >](../../manual_user/area_modules/My_portfolio_binders.md)<br>
[Portfolio template: Creation >](../../manual_user/learningresources/Portfolio_template_Creation.md)<br>
[Portfolio template: Administration and editing >](../../manual_user/learningresources/Portfolio_template_Administration_and_editing.md)<br>
[Course Element "Portfolio task" >](../../manual_user/learningresources/Course_Element_Portfolio_Task.md)<br>
[Portfolio assignment: Grading >](../../manual_user/learningresources/Portfolio_assignment_Grading.md)

**Further reading**<br>
[User tools: Portfolio 2.0 >](../../manual_user/personal_menu/Portfolio/index.md)<br>
[My entries >](../../manual_user/area_modules/My_entries.md)<br>
[Shared by me >](../../manual_user/area_modules/Shared_by_me.md)<br>
[Shared with me >](../../manual_user/area_modules/Shared_with_me.md)<br>
[Multiple use of entries >](../../manual_user/area_modules/Multiple_use_of_entries.md)<br>
[Competences tags >](../../manual_user/area_modules/Competences_tags.md)<br>
[Course Settings - Tab Assessment >](../../manual_user/learningresources/Course_Settings_Assessment/index.md)<br>
[Assessment tool - overview >](../../manual_user/learningresources/Assessment_tool_overview/index.md)

[To the top of the page ^](#portfolio)
