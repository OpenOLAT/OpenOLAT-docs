---
title: Module
description: Welche Funktionen Sie brauchen. Die Grundversion von OpenOlat lässt sich mit zuschaltbaren Modulen ergänzen.
---

<!-- Generiert von bin/gen_authoring_path.py aus bin/admin_path_views.yaml. Nicht von Hand bearbeiten. -->

<nav class="oo-mh-trail" aria-label="Einführung für Administrator:innen" markdown="1">

1. [System](einrichten.de.md)
1. [Zugang](zugang.de.md)
1. [Rollen](rollen.de.md)
1. [Module](module.de.md){ aria-current="page" }
1. [Prüfen und Anbinden](anbinden.de.md)

</nav>

# Module {: #module}

<p class="oo-mh-sub">Welche Funktionen Sie brauchen</p>

Die Grundversion von OpenOlat lässt sich mit zuschaltbaren Modulen ergänzen. Ohne das passende Modul erscheint eine Funktion nicht. Vor dem Start klären Sie deshalb, welche Funktionen Ihre Organisation braucht, zum Beispiel den Katalog, die Räume oder den Course Planner. Diese Station zeigt eine Auswahl.

## Begriffe dieser Station {: #terms}

<div class="oo-mh-terms" markdown>

<div class="oo-mh-term" markdown>

### Katalog {: #catalog_catalog}

Das Modul, das Lernressourcen und Durchführungen mit einem Angebot zum Buchen ausstellt.

??? note "Katalog im Detail"

    Das Modul, das Lernressourcen und Durchführungen mit einem Angebot zum Buchen ausstellt. Es ist über Taxonomie und Launcher gegliedert. Ohne Angebot erscheint eine Ressource nicht. Ohne Anmeldung ist es als Web-Katalog erreichbar, wenn dieser eingeschaltet ist.

    **Englisch:** Catalog

    **Wie Nutzende es nennen:** Kursangebot, Angebotsübersicht, Kurskatalog, Programm, Kursverzeichnis, Marktplatz, Kursportal, Angebotsverzeichnis, Kursdatenbank, Kurspool, Angebotskatalog, buchbarer Kurskatalog, Bildungskatalog

    [Im Handbuch lesen](../../manual_user/area_modules/catalog2.0/index.de.md) · [Sophia fragen](?sophia=Was%20ist%20%22Katalog%22%20in%20OpenOlat%20und%20wie%20richte%20ich%20das%20ein%3F)

</div>

<div class="oo-mh-term" markdown>

### Räume {: #attendance_rooms_module}

Das Modul für die physischen Räume: Gebäude, Räume mit Platzzahl und ihre Buchung durch Termine.

??? note "Räume im Detail"

    Das Modul für die physischen Räume: Gebäude, Räume mit Platzzahl und ihre Buchung durch Termine. Die Administration pflegt Gebäude und Räume, die Raumplanung zeigt alle Buchungen; ohne das Modul lassen sich an Terminen keine Räume buchen.

    **Englisch:** Rooms

    **Wie Nutzende es nennen:** Raummodul, Räume und Gebäude, Raumbewirtschaftung

    **Nicht verwechseln mit «[Räume](../../manual_user/area_modules/Course_Planner_Rooms.de.md)»:** Das Modul Räume ist der Schalter in der Administration, unter dem Gebäude und Räume gepflegt werden. Der Eintrag Räume im Course Planner ist die schreibgeschützte Sicht darauf.

    [Im Handbuch lesen](../administration/Modules_Rooms.de.md) · [Sophia fragen](?sophia=Was%20ist%20%22R%C3%A4ume%22%20in%20OpenOlat%20und%20wie%20richte%20ich%20das%20ein%3F)

</div>

<div class="oo-mh-term" markdown>

### Course Planner {: #curriculum_course_planner}

Das Modul, das die Planung des Bildungsangebots in OpenOlat einschaltet: Produkte mit Elementen und Durchführungen, Elementtypen, Kurstemplates, Automatisierung, To-dos und Reports.

??? note "Course Planner im Detail"

    Das Modul, das die Planung des Bildungsangebots in OpenOlat einschaltet: Produkte mit Elementen und Durchführungen, Elementtypen, Kurstemplates, Automatisierung, To-dos und Reports. Es ersetzt das frühere Modul Curriculum und vergibt die Mitgliedschaften der eingebundenen Kurse.

    **Englisch:** Course Planner

    **Wie Nutzende es nennen:** Kursplanung, Curriculumverwaltung, Kursplaner, Kursverwaltungssystem, Bildungsplanverwaltung, Kursverwaltung, Kursmanagement, Bildungsplanung, Curriculum-Verwaltung

    **Nicht verwechseln mit «[Course Planner](../../manual_user/area_modules/Course_Planner/index.de.md)»:** Das Modul ist der Schalter in der Administration, der Bereich ist der Eintrag Course Planner in der Hauptnavigation, den das Modul freischaltet.

    [Im Handbuch lesen](../administration/Modules_Course_Planner.de.md) · [Sophia fragen](?sophia=Was%20ist%20%22Course%20Planner%22%20in%20OpenOlat%20und%20wie%20richte%20ich%20das%20ein%3F)

</div>

</div>

## Nachlesen {: #two_doors}

<div class="oo-mh-doors" markdown>

<div class="oo-mh-door" markdown>

<p class="oo-mh-kicker">Nachlesen</p>

[Module: Übersicht](../administration/Modules/index.de.md)

Nach der Installation aktivieren und konfigurieren Systemadministrator:innen die Module einzeln. Alle Module stehen in der System-Administration unter:<br>`Administration > Module`

Bei der Einrichtung begleitet Sie die zuständige Kundenberatung bei frentix mit Support und Coaching.

</div>

</div>

## Vertiefen, wenn die Installation läuft {: #deepen}

Die Installation läuft. Jetzt lohnt sich, was am Anfang noch nicht wichtig war: Die Begriffe dieser Station haben Teile und Einstellungen, die die Installation genauer steuern.

- **Katalog:** [Launcher](../administration/Modules_Catalog_2.0.de.md), [Web-Katalog](../../manual_user/area_modules/catalog2.0_web.de.md). Mehr dazu auf der Seite [Katalog 2.0: Übersicht](../../manual_user/area_modules/catalog2.0/index.de.md).
- **Räume:** [Gebäude](../administration/Modules_Rooms.de.md), [Raumplanung](../../manual_user/area_modules/Course_Planner_Rooms.de.md).
- **Course Planner:** [Produkt](../../manual_user/area_modules/Course_Planner_Products.de.md), [Elementtyp](../administration/Modules_Course_Planner.de.md), [Kurstemplate](../../manual_user/area_modules/Course_Planner_Implementations/Content.de.md#content_course_templates), [Reports](../../manual_user/area_modules/Course_Planner_Reports/index.de.md) und weitere. Mehr dazu auf der Seite [Modul Course Planner](../administration/Modules_Course_Planner.de.md).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Katalog 2.0: Übersicht >](../../manual_user/area_modules/catalog2.0/index.de.md)<br>
[Course Planner: Räume >](../../manual_user/area_modules/Course_Planner_Rooms.de.md)<br>
[Modul Räume >](../administration/Modules_Rooms.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Modul Course Planner >](../administration/Modules_Course_Planner.de.md)<br>
[Module: Übersicht >](../administration/Modules/index.de.md)<br>
[Modul Katalog >](../administration/Modules_Catalog_2.0.de.md)<br>
[Extern verfügbarer Katalog >](../../manual_user/area_modules/catalog2.0_web.de.md)<br>
[Course Planner: Produkte >](../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Durchführungen: Kursinhalt >](../../manual_user/area_modules/Course_Planner_Implementations/Content.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)

**Weiterführend**<br>
[Modul Lernressource >](../administration/Modules_Learning_Resource.de.md)<br>
[Modul Kurs >](../administration/Modules_Course.de.md)<br>
[Glossar >](../../reference_glossary/glossary.de.md)

[Zum Seitenanfang ^](#module)
