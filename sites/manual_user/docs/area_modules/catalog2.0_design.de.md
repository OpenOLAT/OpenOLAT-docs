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
(Kacheln in einem [Launcher vom Typ "Taxonomieebene"](catalog2.0_sort_offers.de.md))

**Verwendung:**<br>
![Neun Kategorie-Kacheln mit Bild und weiss hinterlegtem Titel im unteren Bereich](assets/catalog20_design_categories_v1_de.png){ class="shadow lightbox" title="Launcher Kategorien auf der Startseite des Katalogs" }

**Empfohlene Bildgrösse:** 240 x 155 px (Rechteck), 240 x 240 px (Quadrat)<br>
**Quadratisch oder rechteckig:** Die Bilder zu den Kategorien können quadratisch oder rechteckig gewählt werden. Diese Konfiguration ist einheitlich für alle Bilder zu den Kategorien und wird in der System-Administration eingestellt unter `Administration > Module > Katalog > Segment "Layout"`.<br>
**Bemerkungen:** Der Text wird über dem unteren Bereich des Bildes angezeigt. Die Fläche dafür ist 240 x 35 px, weiss, halbtransparent und wird von OpenOlat über das Bild gelegt.<br>
**Einfügen:** Systemadministrator:innen laden das Bild einer Kategorie im Feld "Teaserbild" hoch. Jede Kategorie ist eine Taxonomieebene, eine Stufe der Taxonomie. Sie öffnen sie in der System-Administration: `Administration > Module > Taxonomie > "Titel Ihrer Taxonomie" > "Name der Taxonomieebene" > Tab "Metadaten"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_categories.zip)



---

### Kachel/Karte {: #image_size_tile}

**Verwendung:**
![Vier Kacheln mit dem Titelbild oben und Titel, Teaser und Fachbereich darunter](assets/catalog20_design_tile_v1_de.png){ class="shadow lightbox" title="Kachelansicht im Katalog" }

**Empfohlene Bildgrösse:** max. 570 x 380 px, 72dpi, Dateigrösse max 5.1 MB<br>
**Bemerkungen:** Das Bild füllt den oberen Bereich der Kachel aus. Es ist das Titelbild des Kurses, das auch an anderen Stellen verwendet wird. Im unteren Bereich können Textelemente angezeigt werden. Ist das Bild grösser als der vorgesehene Bereich, wird ein passender Ausschnitt aus der Mitte des Bildes heraus genommen.<br>
**Einfügen:** Das Bild kann im jeweiligen Kurs mit Autorenrecht eingestellt werden unter `Kurs > Administration > Einstellungen > Tab "Info"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_course.zip)

**Anzeigbare Informationen unter dem Bild:** Auf der Kachel können wahlweise folgende Informationen angezeigt werden. Diese Texte liegen nicht auf dem Bild, sondern werden unterhalb des Bildes angezeigt.

- Kennzeichen
- Teaser
- Fachbereiche/Katalog
- Durchführungsformat
- Hauptsprache
- Durchführungsort
- Durchführungszeitraum
- Autor:innen
- Zeitaufwand

Es ist zu empfehlen, aus Platzgründen nicht alle Informationen gleichzeitig auf der Kachel anzuzeigen. Deshalb ist eine Auswahl generell für alle Kacheln des Katalogs in der System-Administration zu treffen unter `Administration > Module > Katalog > Segment "Layout"`. Die Höhe der Kacheln passt sich automatisch dem Platzbedarf an.

---

### Infoseite zum Kurs {: #image_size_info}

**Verwendung:**
![Titelbild mit Play-Button für das Teaser-Video neben Titel, Teaser und Button Kurs starten](assets/catalog20_design_infopage_v1_de.png){ class="shadow lightbox" title="Infoseite eines Kurses im Katalog" }

**Zusätzliches Video:** Auf der Infoseite zum Kurs wird zunächst das Bild angezeigt. Wurde zusätzlich unter `Kurs > Administration > Einstellungen > Tab "Info"` ein Teaser-Video hochgeladen, kann es durch Klick auf das Bild gestartet werden. Das Video wird in der gleichen Grösse wie das Bild angezeigt, kann aber beim Abspielen auf Fullscreen vergrössert werden.<br>
**Empfohlene Bildgrösse:** 570 x 380 px, 72dpi, Dateigrösse max 5.1 MB<br>
**Bemerkungen:** Für die Infoseite zu einem Kurs wird das gleiche Bild verwendet, wie auf der Kachel/Karte im oberen Teil.<br>
**Einfügen:** Es kann im jeweiligen Kurs mit Autorenrecht eingestellt werden unter `Kurs > Administration > Einstellungen > Tab "Info"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_course.zip)

---

### Microsite (Seite einer Kategorie) {: #image_size_microsite}

**Verwendung:**
![Header-Bild mit dem Kategorietitel OpenOlat Akademie über der Kursliste](assets/catalog20_design_microsite_v1_de.png){ class="shadow lightbox" title="Microsite einer Kategorie im Katalog" }

**Empfohlene Bildgrösse:** 1324 x 240 px<br>
**Bemerkungen:** Ist das Bild höher als 240 px, wird ein passender Ausschnitt aus der Mitte heraus genommen.<br>
**Einfügen:** Systemadministrator:innen laden das Header-Bild einer Microsite im Feld "Hintergrundbild" hoch, bei der Taxonomieebene der Kategorie in der System-Administration: `Administration > Module > Taxonomie > "Titel Ihrer Taxonomie" > "Name der Taxonomieebene" > Tab "Metadaten"`.<br>
**Muster:** [halbtransparentes png zum Download >](assets/catalog20_image_pattern_header.zip)

!!! note "Hinweis"

    Von den oben beschriebenen Gestaltungsmöglichkeiten abweichende Wünsche können von frentix geprüft und gegebenenfalls in das individuelle Layout einer Instanz integriert werden.

[Zum Seitenanfang ^](#catalog_design)

---


## Weiterführende Informationen {: #further_information}

[Angebote >](../area_modules/catalog2.0_angebote.de.md)<br>
[Wie zeige ich meine Kurse im OpenOlat-Katalog? >](../../manual_how-to/catalog/catalog.de.md)<br>
[Taxonomie (Administrationshandbuch) >](../../manual_admin/administration/Modules_Taxonomy.de.md)

[Zum Seitenanfang ^](#catalog_design)
