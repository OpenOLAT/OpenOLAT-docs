# Katalog 2.0 - Design {: #catalog_design}


Im Katalog werden Bilder für unterschiedliche illustrative Zwecke benutzt. Nachstehend finden Sie Informationen, wo und in welcher Grösse Bilder am besten importiert werden.


## Bildgrössen {: #image_size}

Wenn Bilder bereits in geeigneter Grösse in OpenOlat importiert werden, müssen sie von OpenOlat nicht mehr auf ein passendes Format oder Seitenverhältnis angepasst werden. Deshalb werden bestimmte Bildgrössen empfohlen.


!!! tip "Tipp"

    Die unten angebotenen Muster (halbtransparente png) kann man sich im Grafikprogramm über das aktuelle Bild legen, um den passenden Ausschnitt zu wählen.<br>
    [Mockups zum Download >](assets/catalog20_image_mockups.zip)


### Header-Hintergrund {: #image_size_header}

**Verwendung:**
![Hintergrundbild hinter dem Katalog-Header mit Titel und Suchfeld](assets/catalog20_design_header_v1_de.png){ class="shadow lightbox" title="Startseite des Katalogs" }

**Empfohlene Bildgrösse:** 1324 x 240 px, Dateigrösse max. 2 MB<br>
**Bemerkungen:** Ist das Bild höher als 240 px, wird ein passender Ausschnitt aus der Mitte heraus genommen.<br>
**Einfügen:** Systemadministrator:innen laden das Hintergrundbild für die Startseite in der System-Administration hoch: `Administration > Module > Katalog > Segment "Layout"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_header.zip)

---

### Kategorien {: #image_size_categories}

Eine Kategorie ist eine Kachel in einem [Launcher vom Typ "Taxonomieebene"](catalog2.0_sort_offers.de.md#sorting_startpage_inside_launcher). Hinter jeder Kategorie steht eine Taxonomieebene, also eine Stufe der Taxonomie.

**Verwendung:**<br>
![Neun Kategorie-Kacheln mit Bild und weiss hinterlegtem Titel im unteren Bereich](assets/catalog20_design_categories_v1_de.png){ class="shadow lightbox" title="Launcher Kategorien auf der Startseite des Katalogs" }

**Empfohlene Bildgrösse:** 240 x 100 px (Rechteck), 240 x 240 px (Quadrat)<br>
**Quadratisch oder rechteckig:** Systemadministrator:innen wählen die Form im Feld "Kacheln Taxonomieebenen Launcher", sie gilt für alle Kategorien: `Administration > Module > Katalog > Segment "Layout"`.<br>
**Bemerkungen:** OpenOlat legt den Titel der Kategorie auf einem halbtransparenten weissen Balken über den unteren Bildrand. Beim Rechteck ist der Balken rund 36 px hoch. Platzieren Sie dort nichts Wichtiges.<br>
**Einfügen:** Systemadministrator:innen laden das Bild bei der Taxonomieebene im Feld "Teaserbild" hoch: `Administration > Module > Taxonomie > "Titel Ihrer Taxonomie" > "Name der Taxonomieebene" > Tab "Metadaten"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_categories.zip)



---

### Kachel/Karte {: #image_size_tile}

**Verwendung:**
![Vier Kacheln mit dem Titelbild oben und Titel, Teaser und Fachbereich darunter](assets/catalog20_design_tile_v1_de.png){ class="shadow lightbox" title="Kachelansicht im Katalog" }

**Empfohlene Bildgrösse:** max. 570 x 380 px, 72dpi, Dateigrösse max 5.1 MB<br>
**Bemerkungen:** Das Bild füllt den oberen Bereich der Kachel aus. Es ist das Titelbild des Kurses, das auch an anderen Stellen verwendet wird. Im unteren Bereich können Textelemente angezeigt werden. Ist das Bild grösser als der vorgesehene Bereich, wird ein passender Ausschnitt aus der Mitte des Bildes heraus genommen.<br>
**Einfügen:** Kursbesitzer:innen laden das Bild im Kurs hoch: `Kurs > Administration > Einstellungen > Tab "Info"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_course.zip)

**Anzeigbare Informationen unter dem Bild:** Zur Wahl stehen:

- Kennzeichen
- Teaser
- Fachbereiche/Katalog
- Durchführungsformat
- Hauptsprache
- Durchführungsort
- Durchführungszeitraum
- Autor:innen
- Zeitaufwand

Alle Informationen zusammen brauchen viel Platz auf der Kachel. Systemadministrator:innen wählen deshalb für alle Kacheln des Katalogs aus, welche erscheinen: `Administration > Module > Katalog > Segment "Layout"`. Die Höhe der Kacheln passt sich automatisch an.

---

### Infoseite zum Kurs {: #image_size_info}

**Verwendung:**
![Titelbild mit Play-Button für das Teaser-Video neben Titel, Teaser und Button Kurs starten](assets/catalog20_design_infopage_v1_de.png){ class="shadow lightbox" title="Infoseite eines Kurses im Katalog" }

**Bemerkungen:** Die Infoseite zeigt das gleiche Bild wie die [Kachel](#image_size_tile). Sie laden es nur einmal hoch.<br>
**Empfohlene Bildgrösse:** 570 x 380 px, 72dpi, Dateigrösse max 5.1 MB<br>
**Einfügen:** Kursbesitzer:innen laden es im Kurs hoch: `Kurs > Administration > Einstellungen > Tab "Info"`.<br>
**Zusätzliches Video:** Im selben Tab können Kursbesitzer:innen ein Teaser-Video hochladen. Es startet auf der Infoseite mit einem Klick auf das Bild und erscheint in der gleichen Grösse.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_course.zip)

---

### Microsite (Seite einer Kategorie) {: #image_size_microsite}

**Verwendung:**
![Header-Bild mit dem Kategorietitel OpenOlat Akademie über der Kursliste](assets/catalog20_design_microsite_v1_de.png){ class="shadow lightbox" title="Microsite einer Kategorie im Katalog" }

**Empfohlene Bildgrösse:** 1324 x 240 px<br>
**Bemerkungen:** Ist das Bild höher als 240 px, wird ein passender Ausschnitt aus der Mitte heraus genommen.<br>
**Einfügen:** Systemadministrator:innen laden das Bild bei der Taxonomieebene der Kategorie im Feld "Hintergrundbild" hoch: `Administration > Module > Taxonomie > "Titel Ihrer Taxonomie" > "Name der Taxonomieebene" > Tab "Metadaten"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_header.zip)

!!! note "Hinweis"

    Wünschen Sie eine andere Gestaltung, wenden Sie sich an frentix. frentix prüft, ob sich der Wunsch im Layout Ihrer Instanz umsetzen lässt.

[Zum Seitenanfang ^](#catalog_design)

---


## Weiterführende Informationen {: #further_information}

[Angebote >](../area_modules/catalog2.0_angebote.de.md)<br>
[Wie zeige ich meine Kurse im OpenOlat-Katalog? >](../../manual_how-to/catalog/catalog.de.md)<br>
[Taxonomie (Administrationshandbuch) >](../../manual_admin/administration/Modules_Taxonomy.de.md)

[Zum Seitenanfang ^](#catalog_design)
