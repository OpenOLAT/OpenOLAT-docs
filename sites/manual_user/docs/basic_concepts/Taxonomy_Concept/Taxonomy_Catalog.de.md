# Taxonomie: Katalog {: #taxonomy_catalog}

Wer im Katalog ein Angebot sucht, kennt oft das Fach, aber nicht den Titel des Kurses. Mit einer Taxonomie gliedern Sie den Katalog nach Fächern: Personen klicken auf ihr Fach oder filtern danach und sehen die passenden Angebote. Voraussetzung ist, dass die Taxonomie für Lernressourcen / Katalog ausgewählt ist, siehe [Taxonomie: Bereiche](Taxonomy_Areas.de.md#area_settings), und dass die Kurse und Durchführungen [Fachbereiche](Taxonomy_Subjects.de.md#assign_subjects) tragen. In den Katalog kommen sie, sobald Sie für sie ein [Angebot](../../area_modules/catalog2.0_angebote.de.md) erstellen.


## Launcher und Microsite [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-6146)" }](https://track.frentix.com/issue/OO-6146){:target="_blank"} {: #launcher}

Die Startseite des Katalogs besteht aus Abschnitten, den Launchern. Ein Launcher vom Typ "Taxonomieebene" zeigt Taxonomieebenen als Kacheln. Welche Kacheln das sind, legen Systemadministrator:innen für den Launcher fest. Wählen sie eine ganze Taxonomie, zeigt er die oberste Stufe, im Beispiel «Sprachen» und «MINT». Wählen sie eine einzelne Taxonomieebene, zeigt er die Ebenen direkt darunter, bei «Sprachen» also «Deutsch» und «Englisch». Wie Sie den Launcher einrichten, beschreibt [Modul Katalog: Startseite](../../../manual_admin/administration/Modules_Catalog_2.0.de.md#tab_start_page).

![Der Launcher Fächer zeigt die Taxonomieebenen Sprachen und MINT als Kacheln mit ihrem Teaserbild](../assets/taxonomy_concept_launcher_v1_de.png){ class="shadow lightbox" title="Startseite des Katalogs · 2026.10.09" }

Ein Klick auf eine Kachel öffnet die Microsite dieser Taxonomieebene. Ihr Kopf zeigt das Hintergrundbild, den Titel der Ebene und, wenn die Ebene einen hat, ihren Ebenentyp. Darunter folgen die Beschreibung der Ebene und die Kacheln ihrer Unterebenen:

![Die Microsite MINT zeigt im Kopf das Hintergrundbild, darunter die Beschreibung und die Kachel der Unterebene Mathematik](../assets/taxonomy_concept_microsite_v1_de.png){ class="shadow lightbox" title="Microsite der Taxonomieebene MINT im Katalog · 2026.10.09" }

Unter den Kacheln stehen auf der Microsite die Angebote mit diesem Fachbereich und seinen Unterebenen. Ein [Filter](#filters_catalog) kann sie auf den Fachbereich selbst eingrenzen. Das Schema zeigt den ganzen Weg vom Taxonomiebaum bis zu den Angeboten.

![Eine Taxonomie mit Fachbereichen an Kursen wird zu Kacheln auf der Katalog-Startseite und zu Microsites](../assets/taxonomy_concept_catalog_v1_de.svg){ class="shadow lightbox" title="Vom Taxonomiebaum zur Katalogseite · 2026.10.08" }

Drei Regeln bestimmen, was der Launcher zeigt:

- **Nur Ebenen mit Angeboten**: Eine Taxonomieebene erscheint als Kachel, sobald sie selbst oder eine ihrer Unterebenen ein Angebot im Katalog hat. Fehlt eine Kachel, ordnen Sie einem Kurs mit Angebot diesen Fachbereich zu.
- **Reihenfolge**: Die Kacheln stehen in der Reihenfolge des Felds "Sortierung" der Taxonomieebenen. Ebenen ohne Sortierung folgen alphabetisch nach Titel.
- **Bilder**: Die Kachel zeigt das Teaserbild der Taxonomieebene, der Kopf der Microsite ihr Hintergrundbild. Beide Bilder laden Systemadministrator:innen bei der Taxonomieebene hoch, siehe [Modul Taxonomie: Teaserbild](../../../manual_admin/administration/Modules_Taxonomy.de.md#level_teaser_image).

[Zum Seitenanfang ^](#taxonomy_catalog)


## Durchführungen im Katalog [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-8301)" }](https://track.frentix.com/issue/OO-8301){:target="_blank"} {: #catalog_course_planner}

Auf der Microsite eines Fachs sollen Kurse und Durchführungen nebeneinander stehen? Die Fachbereiche der Durchführungen stammen aus den Taxonomien des Course Planners, Launcher und Filter dagegen aus den Taxonomien von Lernressourcen / Katalog. Beide Seiten brauchen deshalb dieselbe Taxonomie:

1. Systemadministrator:innen wählen dieselbe Taxonomie für den Course Planner und für Lernressourcen / Katalog aus, siehe [Einstellung je Bereich](Taxonomy_Areas.de.md#area_settings).
2. Kursplaner:innen ordnen der Durchführung den Fachbereich zu, siehe [Fachbereich zuordnen](Taxonomy_Subjects.de.md#assign_subjects).
3. Kursplaner:innen erstellen für die Durchführung ein Angebot, siehe [Durchführungen: Katalog](../../area_modules/Course_Planner_Implementations/Catalog.de.md).

Launcher und Filter für diese Fachbereiche richten Systemadministrator:innen ein, sobald die Taxonomie bei Lernressourcen / Katalog ausgewählt ist.

![Auf der Microsite Englisch steht die Durchführung Englisch Intensivwoche Herbst 2026 mit ihrem Fachbereich Englisch über einem Kurs mit demselben Fachbereich](../assets/taxonomy_concept_catalog_course_planner_v1_de.png){ class="shadow lightbox" title="Microsite der Taxonomieebene Englisch im Katalog · 2026.10.09" }

[Zum Seitenanfang ^](#taxonomy_catalog)


## Filter im Katalog [:octicons-tag-16:{ title="ab Release 17.2.0 (OO-6326)" }](https://track.frentix.com/issue/OO-6326){:target="_blank"} {: #filters_catalog}

Im Katalog grenzen Personen die Angebote mit Filtern auf einen Fachbereich ein. Welche Filter der Katalog zeigt, legen Systemadministrator:innen in der System-Administration unter `Administration > Module > Katalog` im Segment "Filter" fest. Für Taxonomien gibt es zwei Filtertypen:

- **Taxonomieebene**: Systemadministrator:innen wählen eine Taxonomieebene aus, zum Beispiel «Sprachen». Der Filter heisst dann im Katalog "Sprachen" und bietet alle Unterebenen davon an, mit und ohne Angebot.
- **Fachbereiche**: Dieser Filter heisst im Katalog "Taxonomieunterebenen" und erscheint auf einer Microsite, sobald es zu einer ihrer Unterebenen ein Angebot gibt. Auf der Microsite «Sprachen» wählen Personen damit zwischen «Sprachen», «Deutsch» und «Englisch». Zur Auswahl stehen die Ebene der Microsite und ihre Unterebenen mit mindestens einem Angebot. Ob die Microsite die Angebote der Unterebenen von Anfang an zeigt, legen Systemadministrator:innen beim Einrichten des Filters fest: im Feld "Default" mit der Option "Lernressourcen der Taxonomieunterebenen anzeigen".

![Auf der Microsite Sprachen ist der Filter Taxonomieunterebenen geöffnet und bietet Sprachen, Deutsch und Englisch an, daneben steht der Filter Sprachen vom Typ Taxonomieebene](../assets/taxonomy_concept_filter_catalog_v1_de.png){ class="shadow lightbox" title="Microsite der Taxonomieebene Sprachen im Katalog · 2026.10.09" }

[Zum Seitenanfang ^](#taxonomy_catalog)


## Taxonomie abwählen [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9214)" }](https://track.frentix.com/issue/OO-9214){:target="_blank"} {: #deselect}

Solange ein Launcher vom Typ "Taxonomieebene" auf der Katalog-Startseite eine Taxonomie verwendet, lässt sie sich in der System-Administration nicht abwählen. OpenOlat meldet dann: "Die Taxonomie wird noch in einem Launcher des Katalogs verwendet und kann daher nicht abgewählt werden." Löschen Sie den Launcher oder stellen Sie darin eine andere Taxonomie ein, siehe [Modul Katalog: Startseite](../../../manual_admin/administration/Modules_Catalog_2.0.de.md#tab_start_page). Das gilt auch für einen Launcher, der ausgeschaltet ist oder keine Kacheln zeigt. Danach lässt sich die Taxonomie in der System-Administration unter `Administration > Module > Lernressource` abwählen.

[Zum Seitenanfang ^](#taxonomy_catalog)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Taxonomie: Bereiche >](Taxonomy_Areas.de.md)<br>
[Taxonomie: Fachbereiche >](Taxonomy_Subjects.de.md)<br>
[Katalog 2.0 - Angebote >](../../area_modules/catalog2.0_angebote.de.md)<br>
[Modul Katalog >](../../../manual_admin/administration/Modules_Catalog_2.0.de.md)<br>
[Modul Taxonomie >](../../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Durchführungen: Katalog >](../../area_modules/Course_Planner_Implementations/Catalog.de.md)

**Weiterführend**<br>
[Taxonomie >](index.de.md)<br>
[Taxonomie: Kompetenzen >](Taxonomy_Competences.de.md)<br>
[Katalog 2.0: Übersicht >](../../area_modules/catalog2.0/index.de.md)<br>
[Katalog 2.0 - Verwaltung >](../../area_modules/catalog2.0_mgmt.de.md)

[Zum Seitenanfang ^](#taxonomy_catalog)
