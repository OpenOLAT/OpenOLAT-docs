# Catalog 2.0 - Design {: #catalog_design}


Images are used in the catalog for various illustrative purposes. Below you will find information on where and in what size images are best imported.


## Image sizes {: #image_size}

If images are already imported into OpenOlat in a suitable size, OpenOlat no longer needs to adjust them to a suitable format or aspect ratio. Certain image sizes are therefore recommended.


!!! tip "Hint"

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
(Tiles in a [launcher of the type "Taxonomy level"](catalog2.0_sort_offers.md))

**Usage:**<br>
![Nine category tiles with image and white-backed title in the lower area](assets/catalog20_design_categories_v1_de.png){ class="shadow lightbox" title="Launcher Categories on the start page of the catalog" }

**Recommended image size:** 240 x 155 px (rectangle), 240 x 240 px (square)<br>
**Square or rectangular:** The images for the categories can be square or rectangular. This configuration is uniform for all category images and is set in the system administration under `Administration > Modules > Catalog > Segment "Layout"`.<br>
**Remarks:** The text is displayed over the lower area of the image. The area for this is 240 x 35 px, white, semi-transparent and is placed over the image by OpenOlat.<br>
**Insert:** System administrators upload the image of a category in the field "Teaser image". Each category is a taxonomy level, a tier of the taxonomy. They open it in the system administration: `Administration > Modules > Taxonomy > "Title of your taxonomy" > "Name of the taxonomy level" > Tab "Metadata"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_categories.zip)



---

### Tile/card {: #image_size_tile}

**Usage:**
![Four tiles with the title image on top and title, teaser and subject below](assets/catalog20_design_tile_v1_de.png){ class="shadow lightbox" title="Tile view in the catalog" }

**Recommended image size:** max. 570 x 380 px, 72dpi, file size max 5.1 MB<br>
**Remarks:** The image fills the upper area of the tile. It is the title image of the course, which is also used in other places. Text elements can be displayed in the lower area. If the image is larger than the designated area, a suitable section is taken from the center of the image.<br>
**Insert:** The image can be set in the respective course with author rights under `Course > Administration > Settings > Tab "Info"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_course.zip)

**Displayable information below the image:** The following information can optionally be displayed on the tile. These texts are not on the image, but are displayed below the image.

- Reference
- Teaser
- Subjects / Catalog
- Implementation format
- Main language
- Location
- Execution period
- Authors
- Expenditure of work

For reasons of space, it is recommended not to display all information on the tile at the same time. Therefore, a selection is made for all tiles of the catalog in the system administration under `Administration > Modules > Catalog > Segment "Layout"`. The height of the tiles automatically adjusts to the space required.

---

### Info page of the course {: #image_size_info}

**Usage:**
![Title image with play button for the teaser video next to title, teaser and the button Start course](assets/catalog20_design_infopage_v1_de.png){ class="shadow lightbox" title="Info page of a course in the catalog" }

**Additional video:** The image is displayed first on the info page of the course. If a teaser video has additionally been uploaded under `Course > Administration > Settings > Tab "Info"`, it can be started by clicking on the image. The video is displayed in the same size as the image, but can be enlarged to full screen during playback.<br>
**Recommended image size:** 570 x 380 px, 72dpi, file size max 5.1 MB<br>
**Remarks:** The same image is used for the info page of a course as on the tile/card in the upper part.<br>
**Insert:** It can be set in the respective course with author rights under `Course > Administration > Settings > Tab "Info"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_course.zip)

---

### Microsite (page of a category) {: #image_size_microsite}

**Usage:**
![Header image with the category title OpenOlat Akademie above the course list](assets/catalog20_design_microsite_v1_de.png){ class="shadow lightbox" title="Microsite of a category in the catalog" }

**Recommended image size:** 1324 x 240 px<br>
**Remarks:** If the image is higher than 240 px, a suitable section is taken from the center.<br>
**Insert:** System administrators upload the header image of a microsite in the field "Background image", at the taxonomy level of the category in the system administration: `Administration > Modules > Taxonomy > "Title of your taxonomy" > "Name of the taxonomy level" > Tab "Metadata"`.<br>
**Sample:** [semi-transparent png to download >](assets/catalog20_image_pattern_header.zip)

!!! note "Note"

    Requests that deviate from the design options described above can be checked by frentix and, if necessary, integrated into the individual layout of an instance.

[To the top of the page ^](#catalog_design)

---


## Further information {: #further_information}

[Offers >](../area_modules/catalog2.0_angebote.md)<br>
[How do I present my courses in the OpenOlat catalog? >](../../manual_how-to/catalog/catalog.md)<br>
[Taxonomy (administration manual) >](../../manual_admin/administration/Modules_Taxonomy.md)

[To the top of the page ^](#catalog_design)
