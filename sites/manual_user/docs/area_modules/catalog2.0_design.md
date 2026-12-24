# Catalog 2.0 - Design {: #catalog_design}


Images are used in the catalog for various illustrative purposes. Below you will find information on where and in what size images are best imported.


## Image sizes {: #image_size}

If images are already imported into OpenOlat in a suitable size, OpenOlat no longer needs to adjust them to a suitable format or aspect ratio. Certain image sizes are therefore recommended.


!!! tip "Tip"

    The patterns offered below (semi-transparent png) can be placed over the current image in the graphics program to select the appropriate section.<br>
    [Mockups to download >](assets/catalog20_image_mockups.zip)


### Header background {: #image_size_header}

**Usage:**
![Background image behind the catalog header with title and search field](assets/catalog20_design_header_v1_de.png){ class="shadow lightbox" title="Start page of the catalog" }

**Recommended image size:** 1324 x 240 px, file size max. 2 MB<br>
**Remarks:** If the image is higher than 240 px, a suitable section is taken from the center.<br>
**Insert:** System administrators upload the background image for the start page in the system administration: `Administration > Modules > Catalog > Segment "Layout"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_header.zip)

---

### Categories {: #image_size_categories}

A category is a tile in a [launcher of the type "Taxonomy level"](catalog2.0_sort_offers.md#sorting_startpage_inside_launcher). Behind each category is a taxonomy level, that is, a tier of the taxonomy.

**Usage:**<br>
![Nine category tiles with image and white-backed title in the lower area](assets/catalog20_design_categories_v1_de.png){ class="shadow lightbox" title="Launcher Categories on the start page of the catalog" }

**Recommended image size:** 240 x 100 px (rectangle), 240 x 240 px (square)<br>
**Square or rectangular:** System administrators select the shape in the field "Style taxonomy level launchers", it applies to all categories: `Administration > Modules > Catalog > Segment "Layout"`.<br>
**Remarks:** OpenOlat places the title of the category on a semi-transparent white bar over the lower edge of the image. For the rectangle, the bar is around 36 px high. Do not place anything important there.<br>
**Insert:** System administrators upload the image at the taxonomy level in the field "Teaser image": `Administration > Modules > Taxonomy > "Title of your taxonomy" > "Name of the taxonomy level" > Tab "Metadata"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_categories.zip)



---

### Tile/card {: #image_size_tile}

**Usage:**
![Four tiles with the title image on top and title, teaser and subject below](assets/catalog20_design_tile_v1_de.png){ class="shadow lightbox" title="Tile view in the catalog" }

**Recommended image size:** max. 570 x 380 px, 72dpi, file size max 5.1 MB<br>
**Remarks:** The image fills the upper area of the tile. It is the title image of the course, which is also used in other places. Text elements can be displayed in the lower area. If the image is larger than the designated area, a suitable section is taken from the center of the image.<br>
**Insert:** Course owners upload the image in the course: `Course > Administration > Settings > Tab "Info"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_course.zip)

**Displayable information below the image:** You can choose from:

- Reference
- Teaser
- Subjects / Catalog
- Implementation format
- Main language
- Location
- Execution period
- Authors
- Expenditure of work

All the information together takes up a lot of space on the tile. System administrators therefore select which information appears for all tiles of the catalog: `Administration > Modules > Catalog > Segment "Layout"`. The height of the tiles adjusts automatically.

---

### Info page of the course {: #image_size_info}

**Usage:**
![Title image with play button for the teaser video next to title, teaser and the button Start course](assets/catalog20_design_infopage_v1_de.png){ class="shadow lightbox" title="Info page of a course in the catalog" }

**Remarks:** The info page shows the same image as the [tile](#image_size_tile). You only upload it once.<br>
**Recommended image size:** 570 x 380 px, 72dpi, file size max 5.1 MB<br>
**Insert:** Course owners upload it in the course: `Course > Administration > Settings > Tab "Info"`.<br>
**Additional video:** In the same tab, course owners can upload a teaser video. It starts on the info page with a click on the image and appears in the same size.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_course.zip)

---

### Microsite (page of a category) {: #image_size_microsite}

**Usage:**
![Header image with the category title OpenOlat Akademie above the course list](assets/catalog20_design_microsite_v1_de.png){ class="shadow lightbox" title="Microsite of a category in the catalog" }

**Recommended image size:** 1324 x 240 px<br>
**Remarks:** If the image is higher than 240 px, a suitable section is taken from the center.<br>
**Insert:** System administrators upload the image at the taxonomy level of the category in the field "Background image": `Administration > Modules > Taxonomy > "Title of your taxonomy" > "Name of the taxonomy level" > Tab "Metadata"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_header.zip)

!!! note "Note"

    If you would like a different design, contact frentix. frentix checks whether the request can be implemented in the layout of your instance.

[To the top of the page ^](#catalog_design)

---


## Further information {: #further_information}

[Offers >](../area_modules/catalog2.0_angebote.md)<br>
[How do I present my courses in the OpenOlat catalog? >](../../manual_how-to/catalog/catalog.md)<br>
[Taxonomy (administration manual) >](../../manual_admin/administration/Modules_Taxonomy.md)

[To the top of the page ^](#catalog_design)
