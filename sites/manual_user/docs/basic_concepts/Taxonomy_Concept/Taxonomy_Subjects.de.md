# Taxonomie: Fachbereiche {: #subjects}

Sie möchten, dass Personen Ihren Kurs, Ihre Frage oder Ihr Medium über das Fach finden, zum Beispiel über "Englisch"? Dann ordnen Sie ihm einen Fachbereich zu. Nach demselben Fachbereich lassen sich danach Listen filtern, Befragungen auswerten und Leistungsnachweise gruppieren.


## Fachbereich zuordnen {: #assign_subjects}

Wo Sie den Fachbereich wählen, hängt vom Objekt ab:

- **Kurs**: in den Kurseinstellungen im [Tab "Metadaten"](../../learningresources/Course_Settings_Metadata.de.md), Feld "Fachbereiche", bei eingeschaltetem Katalog "Fachbereiche / Katalog"
- **Durchführung**: in den Einstellungen der Durchführung unter ["Metadaten"](../../area_modules/Course_Planner_Implementations/Settings/Metadata.de.md), mit denselben Feldnamen
- **Frage**: im Fragenpool die Frage auswählen, dann in ihren [Metadaten](../../area_modules/Item_Detailed_View.de.md#metadata_general) im Abschnitt "Allgemein", Feld "Fachbereich"
- **Medium**: im Media Center in den [Metadaten des Mediums](../Media_Center_Items.de.md), Feld "Themen/Fachbereiche"
- **Termin**: beim Erstellen oder Bearbeiten des Termins, Feld "Fachbereiche"

![Im Feld Fachbereiche / Katalog ist dem Kurs der Fachbereich Englisch zugeordnet](../assets/taxonomy_concept_subject_field_v1_de.png){ class="shadow lightbox" title="Tab Metadaten der Kurseinstellungen · 2026.10.09" }

Das Feld bietet nur Taxonomieebenen aus den Taxonomien an, die für den Bereich ausgewählt sind. Fehlt das Feld oder Ihr Fach darin, hilft die Seite [Taxonomie: Bereiche](Taxonomy_Areas.de.md#missing_subjects) weiter.

Ein Kurs kann mehreren Fachbereichen angehören. Im Katalog erscheint er auf der Microsite jedes dieser Fachbereiche, also auf der eigenen Seite des Fachs, siehe [Launcher und Microsite](Taxonomy_Catalog.de.md#launcher).

Bei einem Bild im Media Center kann die KI den Fachbereich vorschlagen, sofern Systemadministrator:innen diese Funktion eingerichtet haben, siehe [automatische Zuordnung per KI](../../../manual_admin/administration/Modules_Taxonomy.de.md#ai_matching).

[Zum Seitenanfang ^](#subjects)


## Filter im Media Center {: #filters}

Mit Fachbereichen grenzen Sie eine lange Liste auf ein Fach ein. Im Media Center heisst der Filter dafür "Fachbereich Pfade" und bietet die Taxonomieebenen der Taxonomien an, die für das Media Center gelten.

![Im Media Center ist der Filter Fachbereich Pfade auf Sprachen / Englisch gesetzt, die Liste zeigt nur noch das Medium mit dem Fachbereich Englisch](../assets/taxonomy_concept_media_center_filter_v1_de.png){ class="shadow lightbox" title="Persönliche Werkzeuge, Media Center · 2026.10.09" }

Auch der Katalog hat Filter für Fachbereiche, siehe [Filter im Katalog](Taxonomy_Catalog.de.md#filters_catalog).

[Zum Seitenanfang ^](#subjects)


## Termine [:octicons-tag-16:{ title="ab Release 20.1.2 (OO-8436)" }](https://track.frentix.com/issue/OO-8436){:target="_blank"} {: #events}

Wer Termine Fachbereichen zuordnet, wählt aus den Taxonomien des Bereichs, zu dem der Termin gehört. Beim Termin eines Kurses sind es die Taxonomien von Lernressourcen / Katalog, beim Termin einer Durchführung die Taxonomien des Course Planners. Gehört ein Termin zu beidem, stehen beide zur Wahl.

Um eine Liste mit Terminen auf ein Fach einzugrenzen, blenden Sie den Filter "Fachbereich Pfade" über "Mehr..." ein. Die Spalte "Fachbereiche" blenden Sie über "Spalten auswählen" ein. Danach sieht die Liste zum Beispiel so aus:

![In der Terminliste einer Durchführung ist die Spalte Fachbereiche eingeblendet und der Filter Fachbereich Pfade mit dem Fachbereich Englisch geöffnet](../assets/taxonomy_concept_events_v1_de.png){ class="shadow lightbox" title="Course Planner, Tab Termine einer Durchführung · 2026.10.09" }

Der Filter bietet immer die Taxonomieebenen der Taxonomien des Course Planners an, auch in den Terminen von Kursen. Fehlen Spalte und Filter auch unter "Spalten auswählen" und "Mehr...", wählen Systemadministrator:innen zuerst für den Course Planner eine Taxonomie aus, siehe [Einstellung je Bereich](Taxonomy_Areas.de.md#area_settings).

[Zum Seitenanfang ^](#subjects)


## Qualitätsmanagement {: #quality_management}

Wer die Ergebnisse von Datenerhebungen, also von Befragungen, für ein einzelnes Fach auswerten will, grenzt die Analyse des Qualitätsmanagements auf dessen Fachbereich ein. Dafür gibt es dort den Filter "Fachbereich". Er wertet die Fachbereiche aus, die eine Datenerhebung von ihrem Kurs oder ihrem Element im Course Planner übernommen hat, siehe [Qualitätsmanagement: Analyse](../../area_modules/Quality_Management_Analysis.de.md).

![In der Analyse eines Formulars ist im Filter Fachbereich Englisch gewählt, die Kennzahlen zeigen nur noch die Datenerhebungen dieses Fachbereichs](../assets/taxonomy_concept_quality_analysis_v1_de.png){ class="shadow lightbox" title="Qualitätsmanagement, Analyse eines Formulars · 2026.10.09" }

[Zum Seitenanfang ^](#subjects)


## Fachbereiche in den Leistungsnachweisen [:octicons-tag-16:{ title="ab Release 16.1.0 (OO-5788)" }](https://track.frentix.com/issue/OO-5788){:target="_blank"} {: #evidence_of_achievements}

In der Liste der [Leistungsnachweise](../../personal_menu/Evidence_of_Achievements.de.md) finden Personen ihre Durchführungen aus dem Course Planner nach Fächern gruppiert. Wählen Sie dafür oben die Kachel eines Produkts. Ein Produkt ist ein Bildungsangebot im Course Planner, das mehrere Durchführungen enthalten kann. Als Gruppen erscheinen die Fachbereiche, bei deren Ebenentyp Systemadministrator:innen die Einstellung "Leistungsnachweise" aktiviert haben, siehe [Modul Taxonomie: Leistungsnachweise](../../../manual_admin/administration/Modules_Taxonomy.de.md#level_type_achievements).

![In den Leistungsnachweisen ist die Kachel des Produkts Sprachkurse 2026 gewählt, die Durchführung Englisch Intensivwoche Herbst 2026 steht unter ihrem Fachbereich Englisch](../assets/taxonomy_concept_evidence_v1_de.png){ class="shadow lightbox" title="Persönliche Werkzeuge, Leistungsnachweise · 2026.10.09" }

[Zum Seitenanfang ^](#subjects)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kurseinstellungen - Tab Metadaten >](../../learningresources/Course_Settings_Metadata.de.md)<br>
[Durchführungen: Einstellungen - Metadaten >](../../area_modules/Course_Planner_Implementations/Settings/Metadata.de.md)<br>
[Fragenpool: Detailansicht einer Frage und Metadaten >](../../area_modules/Item_Detailed_View.de.md)<br>
[Media Center: Informationen und Einstellungen zu Einzelmedien >](../Media_Center_Items.de.md)<br>
[Taxonomie: Bereiche >](Taxonomy_Areas.de.md)<br>
[Taxonomie: Katalog >](Taxonomy_Catalog.de.md)<br>
[Modul Taxonomie >](../../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Qualitätsmanagement: Analyse >](../../area_modules/Quality_Management_Analysis.de.md)<br>
[Persönliche Erfolge/Leistungen: Leistungsnachweise >](../../personal_menu/Evidence_of_Achievements.de.md)

**Weiterführend**<br>
[Taxonomie >](index.de.md)<br>
[Taxonomie: Kompetenzen >](Taxonomy_Competences.de.md)<br>
[Modul Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Kursbaustein "Übung" >](../../learningresources/Course_Element_Practice.de.md)

[Zum Seitenanfang ^](#subjects)
