# Course Planner: Products [:octicons-tag-16:{ title="from Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #products}

![On the entry page of the Course Planner, the Products button in the group Products & implementations leads to the list of all products](assets/course_planner_products_v6_en.png){ class="shadow lightbox" title="Entry page of the Course Planner · 2026.12.09" }


## What do we mean by a product in OpenOlat? {: #definition}

An educational product is an inwardly or outwardly directed learning offer with implementations. In most cases, a product is carried out several times: each implementation is a learning offer of the same kind.

Products often consist of several courses and have a specific structure or sequence in which the courses they contain are combined (structured products). The courses and learning resources are mapped in chronological order in a tree structure.

In the context of companies, the term (educational) "product" is often used instead of "curriculum". For this reason, the term "product" is generally used in OpenOlat.

With the Course Planner, an extended, general course planning function is integrated into OpenOlat.

[To the top of the page ^](#products)

---

## Where are products used? {: #usage_of_products}

Products are used in the Course Planner to plan an educational program with several courses and learning resources ("course package"). A product can then be offered in several implementations on different dates.

The implementations of a product can be offered in the [catalog](../../manual_user/area_modules/catalog2.0_angebote.md).

If participants are not only assigned to a single course as members, but to the [Implementation](../../manual_user/area_modules/Course_Planner_Implementations/index.md) of a product, the membership is visible to the participants when they select the "Courses" option in the main menu.<br>
Courses that are assigned to a product appear there in the "Educational products" section. Implementations that you have marked as favourites also appear there as separate buttons next to "My courses".

![Under the Educational products button participants find the courses of their implementations, implementations marked as favourites appear as separate buttons next to it](assets/course_planner_products_education_programs_v2_en.png){ class="shadow lightbox" title="Courses area · 2026.10.09" }

[To the top of the page ^](#products)

---

## Where and how are products activated? {: #activation}

!!! info "Contact"

    To have it activated, contact your organisation.

The Course Planner used to create products is an additional module in OpenOlat and must first be activated.

After the activation, system administrators activate the module in the system administration and set it up there:<br>
`Administration > Modules > Course Planner`

[To the top of the page ^](#products)

---


## Create product {: #create_product}

To create a product, open the Course Planner and then the "Products" subsection. Course planners and administrators see the "Create product" button. You change the fields of the dialog later in the "Metadata" tab of the opened product. Course planners, administrators and the product owners of this product save the changes there.

![With the Create product button at the top right above the list you add a product, the table shows reference, organisation and the number of implementations by status per product](assets/course_planner_products2_v4_en.png){ class="shadow lightbox" title="Products page in the Course Planner · 2026.12.09" }

#### Title {: #create_product_title}

The specification of a title is mandatory.

#### Reference {: #create_product_reference}

The reference is also a mandatory field. It distinguishes products with the same title.

#### Organisation {: #create_product_organisation}

If the "Organisations" module is activated, the organisation is a mandatory field: it restricts the new product to use within a specific organisation. The organisation of the product also decides which courses the "Add course" dialog of an implementation offers. It shows courses with the usage "Use in Course Planner" (see [Setting in the courses of the product](#course_settings)). These include all courses whose [Administrative access](../learningresources/Course_Settings_Share/index.md#section_share_admin_access) names this organisation or one of its sub-organisations, even if you are not a member of the course.

#### Absences {: #create_product_absence_management}

With the selection "On" or "Off", you determine whether absence management should be used for this product. The field appears if system administrators have switched on the module "Event & absence management", in the system administration under:<br>
`Administration > Modules > Events and absences`

#### Color [:octicons-tag-16:{ title="from Release 21.2 (OO-8355)" }](https://track.frentix.com/issue/OO-8355){:target="_blank"} {: #create_product_color}

A color lets you recognise the product at a glance, even when you work in one of its implementations. The field with the reference of the product to the left of the title appears in this color: in the header of the product and in the header of every implementation and every element that belongs to the product. Implementations and elements always carry the color of their product.<br>
You choose the color in the "Color" field of the "Create product" dialog or later in the "Metadata" tab of the product. The field is available in every product. A click on the "Color" field opens the selection. It shows each color in five shades, ordered from light to dark: "Blue soft", "Blue light", "Blue tint", "Blue" and "Blue dark". To the right are the "Theme colors", the colors from the appearance of your OpenOlat instance.<br>
Without a color, the field with the reference appears in the default color of your OpenOlat instance. You remove a selected color with the "No color" button below the selection. In the lists and widgets of the Course Planner, you recognise the product by its title or reference.<br>
![With the Color field you choose a color from the grid with five shades per color and the Theme colors to the right, No color leaves the product in the default color](assets/course_planner_products3_v4_en.png){ class="shadow lightbox" title="Create product dialog · 2026.12.14" }

#### Description {: #create_product_description}

In this editor for the description, you can insert videos in addition to text, images and links or record audio directly by clicking on the microphone button.

[To the top of the page ^](#products)

---


## Filter and sort the product overview [:octicons-tag-16:{ title="from Release 21.0 (OO-9398)" }](https://track.frentix.com/issue/OO-9398){:target="_blank"} {: #product_overview}

The list of products is sorted by relevance: first products with ongoing implementations (Preparation, Provisional or Confirmed), then products with cancelled or finished implementations, and finally products without implementations. Within these groups, sorting is alphabetical. This keeps the currently relevant products at the top. You choose another criterion via the sort button, see [Working with tables](../basic_concepts/Table_Concept.md#sorting).

A filter combination you need more often you save with "Save filter" as your own filter tab, see [Working with tables](../basic_concepts/Table_Concept.md#save_filter).

Which filter tabs stand above the list depends on your role:

- **Course planners** see the tab "All". It shows all products that are not deleted.
- **Administrators** see the tabs "All", "Active" and "Deleted". "Active" is preselected and shows the products that are not deleted. "Deleted" shows the deleted products. Unlike for course planners, "All" here also shows the deleted products. In the tab "All", administrators additionally filter via the filter "Status".

![The Organisation and More... filters on the left, on the right the menu with Save filter above the sort button with the criterion Relevance](assets/course_planner_products_overview_filter_v2_en.png){ class="shadow lightbox" title="Products page in the Course Planner · 2026.12.09" }

[To the top of the page ^](#products)

---


## Overview tab of a product {: #tab_overview}

When you open a product, the tab "Overview" shows three widgets, each limited to this product:

- **Implementations**: the implementations of this product, with key figures that open the list of implementations with the matching tab. "Show all" opens the complete list. [:octicons-tag-16:{ title="from Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}
- **Events**: the events of the current week from this product. The widget only appears if the module "Events and absences" is switched on system-wide.
- **To-do**: the to-dos of this product, described in [Course Planner: To-dos](Course_Planner_Todos.md#todo_widget).

How cards, main figure and settings work together, which controls the tiles have in common and how you arrange the tiles is described centrally: [Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md#key_figures)

[To the top of the page ^](#products)

---


## Owners tab of a product {: #tab_owners}

In the "Owners" tab of a product, you add further product owners with "Add product owner" and take them out again with "Remove". You add participants in the implementation: each implementation has different participants, and as members of the product they would be present in all implementations. How you add participants is described in [Implementations: Members](Course_Planner_Implementations/Members.md#add_members).

[To the top of the page ^](#products)

---


## Import and export products {: #import_product}

Products, implementations and memberships can also be imported or exported via an Excel file. The import wizard checks the data in several steps and shows exactly what will be newly created, changed or ignored before execution [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9083)" }](https://track.frentix.com/issue/OO-9083){:target="_blank"}.

You download an example file with one product and two implementations in the first step of the import wizard, under "Import example" via the link "Excel template", see [Step 1: Select file](Course_Planner_Import_Export/index.md#step1).

Import and export transfer the details of a product without its [color](#create_product_color). An imported product therefore has no color. You choose the color after the import in the "Metadata" tab of the product.

!!! note "Import / Export"

    A detailed description can be found under [Course Planner: Import / Export](Course_Planner_Import_Export/index.md).

[To the top of the page ^](#products)

---


## Settings in the courses of a product [:octicons-tag-16:{ title="from Release 20.0 (OO-8104)" }](https://track.frentix.com/issue/OO-8104){:target="_blank"} {: #course_settings}

A product normally comprises several courses.
In the settings of each course, the field "Usage" defines how the course is used. Three usages are available for a course:

* **Standalone**: independent learning resource with member management
* **Use in Course Planner**: administered by the Course Planner, without standalone member management
* **Template**: template for course content, without standalone member management

If a course is managed via the Course Planner, the usage is "Use in Course Planner". The course then has no independent member administration. In this case, the member administration takes place in the member administration of [Implementation](../../manual_how-to/course_planner_courses/course_planner_courses.md#add_members). The "Add course" dialog of an implementation only offers courses with this usage.

In the selected course you will find the usage under:<br>
`Course > Administration > Settings > Tab "Share" > Section "Usage"`

If implementations or elements use the course, the "Share overview" further down in the same tab lists them in the "Product" block.

![The usage Use in Course Planner shows that you manage the members of this course in the implementation, not in the course](assets/course_planner_products_share_v4_en.png){ class="shadow lightbox" title="Usage section in the Share tab · 2026.12.14" }

The fourth usage "Embedding" (reusable learning resource, without standalone member management) is only available for learning resources other than courses.

If a course already has coaches or participants, its usage can no longer be changed to "Use in Course Planner". The reasons that block the change and how you still reach your goal are described here:<br>
[If the usage cannot be changed >](../../manual_how-to/course_planner_courses/course_planner_courses.md#embedding_locked)

[To the top of the page ^](#products)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Catalog 2.0 - Offers >](../../manual_user/area_modules/catalog2.0_angebote.md)<br>
[Course Planner: Implementations >](../../manual_user/area_modules/Course_Planner_Implementations/index.md)<br>
[Course settings - Tab Share >](../learningresources/Course_Settings_Share/index.md)<br>
[Working with tables >](../basic_concepts/Table_Concept.md)<br>
[Overview pages and widgets >](../basic_concepts/Dashboard_Concept.md)<br>
[Course Planner: To-dos >](../../manual_user/area_modules/Course_Planner_Todos.md)<br>
[Course Planner: Import / Export >](Course_Planner_Import_Export/index.md)<br>
[How do I plan and run a course in several implementations with the Course Planner? >](../../manual_how-to/course_planner_courses/course_planner_courses.md)

**Further reading**<br>
[How do I create my first OpenOlat course? >](../../manual_how-to/my_first_course/my_first_course.md)<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Course Planner: Events >](../../manual_user/area_modules/Course_Planner_Events.md)<br>
[Course Planner: Certification programs >](../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.md)<br>
[Course Planner: Dashboard >](../../manual_user/area_modules/Course_Planner_Dashboard.md)<br>
[Coaching - Educational products >](../../manual_user/area_modules/Coaching_Educational_Products.md)<br>
[How do I plan and run a product with several courses with the Course Planner? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.md)<br>
[Module Course Planner (Administration manual) >](../../manual_admin/administration/Modules_Course_Planner.md)<br>
[Import templates >](../basic_concepts/Import_Templates.md)

[To the top of the page ^](#products)
