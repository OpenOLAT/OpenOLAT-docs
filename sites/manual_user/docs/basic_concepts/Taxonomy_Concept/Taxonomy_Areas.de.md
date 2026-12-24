# Taxonomie: Bereiche {: #areas}

Sie suchen in einem Kurs das Feld "Fachbereiche" oder vermissen darin ein Fach? Meist fehlt eine Einstellung: Eine Taxonomie wirkt erst dort, wo sie ausgewählt ist. Sechs Bereiche von OpenOlat haben dafür je eine eigene Einstellung. So lässt sich der Katalog nach Fächern ordnen und das ePortfolio nach Kompetenzen.


## In zwei Schritten zu den Fachbereichen {: #two_steps}

Damit in einem Bereich Fachbereiche zur Auswahl stehen, gehen Systemadministrator:innen in der System-Administration so vor:

1. Unter `Administration > Module > Taxonomie` eine Taxonomie anlegen und darin Taxonomieebenen erstellen.
2. Die Taxonomie in jedem Bereich auswählen, in dem sie gelten soll. Jeder Bereich hat dafür eine eigene Einstellung, siehe [Einstellung je Bereich](#area_settings).

Für den Fragenpool ist die Taxonomie schon angelegt und ausgewählt, siehe [Fragenpool](#question_pool).

[Zum Seitenanfang ^](#areas)


## Wenn Fachbereiche fehlen {: #missing_subjects}

Vermissen Sie in einem Bereich die Fachbereiche, gibt es zwei mögliche Ursachen: Für den Bereich ist noch keine Taxonomie ausgewählt, oder die ausgewählte Taxonomie ist noch leer. Für Kurse ist der Bereich "Lernressourcen / Katalog" massgebend. Wenden Sie sich an Ihre Organisation, damit Systemadministrator:innen die Taxonomie auswählen oder ergänzen.

Systemadministrator:innen prüfen beides in der System-Administration: Welche Taxonomie in welchen Bereichen ausgewählt ist, zeigt die Übersicht unter `Administration > Module > Taxonomie` für alle sechs Bereiche. [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

[Zum Seitenanfang ^](#areas)


## Einstellung je Bereich {: #area_settings}

Diese sechs Bereiche haben eine eigene Einstellung. Eine Durchführung im Course Planner kann aus mehreren Elementen bestehen, etwa aus Modulen; auch sie tragen Fachbereiche.

| Bereich | Wozu die Taxonomie dient | Wo Systemadministrator:innen sie in der System-Administration auswählen |
|---|---|---|
| Lernressourcen / Katalog | Fachbereiche von Lernressourcen; Launcher (Abschnitte der Katalog-Startseite) und Filter im Katalog | `Administration > Module > Lernressource`, Feld "Taxonomie", mehrere Taxonomien möglich |
| Course Planner | Fachbereiche von Durchführungen und Elementen | `Administration > Module > Course Planner`, Feld "Verknüpfte Taxonomien", mehrere Taxonomien möglich |
| Fragenpool | Fachbereiche von Fragen | `Administration > e-Assessment > Fragenpool`, Schalter "Fachbereiche". Das Feld "Taxonomie" zeigt die Taxonomie "Question pool", sie ist fest zugeordnet. |
| ePortfolio | Kompetenzen in Portfolioeinträgen | `Administration > e-Assessment > ePortfolio`, Schalter "Taxonomieverknüpfung einschalten" und Feld "Verknüpfte Taxonomien" |
| Media Center | Feld "Themen/Fachbereiche" eines Mediums | `Administration > Module > Media Center`, Feld "Verknüpfte Taxonomien"; ohne Auswahl gelten die Taxonomien von Lernressourcen / Katalog |
| Dokumentenpool | Ordnerstruktur des Dokumentenpools, ein Ordner je Taxonomieebene; den Zugang regeln die Kompetenzen | `Administration > Module > Dokumentenpool`, Feld "Taxonomie", eine Taxonomie |

Jeder Bereich hat seine eigene Auswahl. Wer Kurse, Durchführungen und Medien nach denselben Fächern ordnen will, wählt dieselbe Taxonomie in jedem dieser Bereiche aus. Meldet OpenOlat beim Abwählen, dass ein Launcher des Katalogs die Taxonomie noch verwendet, hilft der Abschnitt [Taxonomie abwählen](Taxonomy_Catalog.de.md#deselect).

Drei weitere Funktionen übernehmen die Taxonomie eines Bereichs aus der Tabelle. Fachbereiche gibt es dort, sobald für diesen Bereich eine Taxonomie ausgewählt ist:

- **Termine**: Gehört ein Termin zu einem Kurs, gelten die Taxonomien von Lernressourcen / Katalog. Gehört er zu einer Durchführung, gelten die Taxonomien des Course Planners.
- **Kursbaustein "Übung"**: Er verwendet die Taxonomie des Fragenpools.
- **Qualitätsmanagement**: Eine Datenerhebung, also eine Befragung, übernimmt die Fachbereiche des Kurses oder des Elements im Course Planner, zu dem sie gehört.

![Sechs Bereiche mit eigener Taxonomie-Einstellung und drei Funktionen, die deren Taxonomien übernehmen: wo eine Taxonomie wirkt, sobald sie ausgewählt ist](../assets/taxonomy_concept_areas_v3_de.svg){ class="shadow lightbox" title="Bereiche, die eine Taxonomie verwenden · 2026.12.07" }

[Zum Seitenanfang ^](#areas)


## Fragenpool {: #question_pool}

Für den Fragenpool legt OpenOlat selbst eine leere Taxonomie an. Sie heisst "Question pool" und ist dem Fragenpool fest zugeordnet. Jede Taxonomieebene darin ist im Fragenpool ein Fachbereich. Damit Autor:innen ihren Fragen Fachbereiche zuordnen können, schalten Systemadministrator:innen in der System-Administration unter `Administration > e-Assessment > Fragenpool` den Schalter "Fachbereiche" ein.

Neue Fachbereiche entstehen mit "Neue Taxonomieebene erstellen" an drei Orten:

- Systemadministrator:innen in der System-Administration unter `Administration > Module > Taxonomie` in der Taxonomie "Question pool"
- Systemadministrator:innen in der System-Administration unter `Administration > e-Assessment > Fragenpool` im Segment "Fachbereiche"
- Administrator:innen im Fragenpool unter `Fragenpool > Administration > Fachbereich`. Hier dürfen das auch [Poolverwalter:innen](../../../manual_admin/administration/eAssessment_Question_bank.de.md#pool_manager_rights), wenn Systemadministrator:innen ihnen erlauben, die Einstellungen "Fachbereiche" zu bearbeiten.

Sollen in einem anderen Bereich dieselben Fächer gelten wie im Fragenpool, wählen Systemadministrator:innen dort die Taxonomie "Question pool" aus.

[Zum Seitenanfang ^](#areas)


## Media Center {: #media_center}

Ohne eigene Auswahl verwendet das Media Center die Taxonomien von Lernressourcen / Katalog. Medien erhalten dann Fachbereiche, auch wenn die Übersicht in der System-Administration unter `Administration > Module > Taxonomie` beim Media Center "nicht aktiviert" zeigt. Sollen für Medien andere Fächer gelten, wählen Systemadministrator:innen unter `Administration > Module > Media Center` im Feld "Verknüpfte Taxonomien" eine Taxonomie aus.

[Zum Seitenanfang ^](#areas)


## Einrichtung {: #setup}

Wie Systemadministrator:innen eine Taxonomie anlegen, Ebenentypen und Taxonomieebenen erstellen, Kompetenzen zuweisen und Taxonomien importieren, beschreibt die Seite [Modul Taxonomie](../../../manual_admin/administration/Modules_Taxonomy.de.md) im Administrationshandbuch. Die Auswahl der Taxonomie je Bereich steht auf den Seiten der einzelnen Module:

- [Modul Lernressource](../../../manual_admin/administration/Modules_Learning_Resource.de.md)
- [Modul Course Planner](../../../manual_admin/administration/Modules_Course_Planner.de.md#linked_taxonomies)
- [e-Assessment Administration: Fragenpool](../../../manual_admin/administration/eAssessment_Question_bank.de.md)
- [e-Assessment Administration: ePortfolio](../../../manual_admin/administration/eAssessment_ePortfolio.de.md#taxonomy_linking)
- [Modul Media Center](../../../manual_admin/administration/Modules_Media_Center.de.md#taxonomy)
- [Modul Dokumentenpool](../../../manual_admin/administration/Modules_Document_pool.de.md#tab_document_pool)

Launcher und Filter des Katalogs richten Systemadministrator:innen in der System-Administration unter `Administration > Module > Katalog` ein, siehe [Modul Katalog](../../../manual_admin/administration/Modules_Catalog_2.0.de.md).

[Zum Seitenanfang ^](#areas)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[e-Assessment Administration: Fragenpool >](../../../manual_admin/administration/eAssessment_Question_bank.de.md)<br>
[Modul Taxonomie >](../../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Modul Lernressource >](../../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Modul Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[e-Assessment Administration: ePortfolio >](../../../manual_admin/administration/eAssessment_ePortfolio.de.md)<br>
[Modul Media Center >](../../../manual_admin/administration/Modules_Media_Center.de.md)<br>
[Modul Dokumentenpool >](../../../manual_admin/administration/Modules_Document_pool.de.md)<br>
[Modul Katalog >](../../../manual_admin/administration/Modules_Catalog_2.0.de.md)

**Weiterführend**<br>
[Taxonomie >](index.de.md)<br>
[Taxonomie: Fachbereiche >](Taxonomy_Subjects.de.md)<br>
[Taxonomie: Katalog >](Taxonomy_Catalog.de.md)<br>
[Taxonomie: Kompetenzen >](Taxonomy_Competences.de.md)<br>
[Fragenpool: Administration >](../../area_modules/Question_Bank_Administration.de.md)<br>
[Kursbaustein "Übung" >](../../learningresources/Course_Element_Practice.de.md)

[Zum Seitenanfang ^](#areas)
