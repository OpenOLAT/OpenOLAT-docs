# Katalog 2.0 - Sortierung/Reihenfolge {: #catalog_sort}

Im Katalog 2.0 können die Angebote manuell oder dynamisch zusammengestellt werden. Wenn Kursbesitzer:innen beim Konfigurieren den Wunsch angegeben haben, dass ihr Kurs im Katalog erscheinen soll, werden dynamisch Einträge in den Katalog eingefügt.

Dadurch stellt sich die Frage, an welcher Stelle im Katalog die Angebote angezeigt werden.


## Sortierung/Reihenfolge auf der Startseite des Katalogs {: #sorting_startpage}

Auf der Startseite des Katalogs wird die Reihenfolge der Objekte durch die Launcher bestimmt. Als Launcher werden die Abschnitte bezeichnet.

![Jeder Launcher ist ein eigener Abschnitt der Startseite, hier eine Taxonomieebene mit ihren Kategorien und darunter ausgewählte Lernressourcen](assets/catalog20_sort_offers_startpage_v2_de.png){ class="shadow lightbox" title="Startseite des Katalogs · 2026.09.28" }

!!! note "Wie zeige ich meine Kurse im Katalog?"
    Anleitung zum Anzeigen von Kursen im Katalog.<br>
    [Wie zeige ich meine Kurse im Katalog? >](../../manual_how-to/catalog/catalog.de.md)


### Reihenfolge der Launcher festlegen {: #sorting_startpage_launcher}

Die Reihenfolge der Launcher (Abschnitte auf der Startseite) wird in der System-Administration festgelegt unter:<br>
`Administration > Module > Katalog > Segment "Startseite"`

Die Reihenfolge kann durch Klick auf die Doppelpfeile zu Beginn der Zeilen festgelegt werden.

![Vier Launcher mit Doppelpfeilen in der Spalte Position zum Umsortieren](assets/catalog20_sort_offers_startpage_launchers_v1_de.png){ class="shadow lightbox" title="Segment Startseite im Modul Katalog" }

[Zum Seitenanfang ^](#catalog_sort)

---


### Sortierung innerhalb eines Launchers {: #sorting_startpage_inside_launcher}

Innerhalb eines Launcher hängt die Reihenfolge der Angebote vom Launchertyp ab:

!!! note "Launchertyp"
    Die Launchertypen konfigurieren Systemadministrator:innen in der System-Administration unter: `Administration > Module > Katalog > Segment "Startseite"`<br>
    [Launchertyp >](../../manual_admin/administration/Modules_Catalog_2.0.de.md#tab_start_page)


**Launchertyp "Statischer Text":**<br>
OpenOlat sortiert die Inhalte nicht automatisch.

**Launchertyp "Beliebte Kurse":**<br>
Die Reihenfolge der Angebote wird durch die Anzahl der Klicks auf Kursbausteine während der letzten 28 Tage bestimmt. Dabei werden nur Kurse mit Status "Veröffentlicht" berücksichtigt.

**Launchertyp "Zuletzt veröffentlicht":**<br>
Die Angebote sind nach Veröffentlichungsdatum geordnet.

**Launchertyp "Zufallsgenerator":**<br>
Die Angebote erscheinen in zufälliger Reihenfolge.

**Launchertyp "Taxonomieebene":**<br>
Ein Launcher vom Typ "Taxonomieebene" zeigt keine Kurse und Lernressourcen direkt. Die angezeigten Taxonomieebenen entsprechen Ordnern, in denen erst die Kurse und Lernressourcen zu finden sind.<br>
Die Angebote werden nach der Taxonomie automatisch ausgewählt und dann alphabetisch geordnet in einer Microsite aufgelistet, die sich beim Klick auf eine der Taxonomieebenen in einem Launcher vom Typ "Taxonomieebene" öffnet.

**Launchertyp "Ausgewählte Lernressourcen":**<br>
Die manuell hinzugefügten Lernressourcen können durch Klick auf Doppelpfeile vor den Einträgen geordnet werden.

**Launchertyp "Ausgewählte Durchführungen":**<br>
Die manuell hinzugefügten Durchführungen können durch Klick auf Doppelpfeile vor den Einträgen geordnet werden.

[Zum Seitenanfang ^](#catalog_sort)

---


### Reihenfolge der Unterseiten/Kategorien festlegen {: #sorting_startpage_categories}

Soll ein Launcher Unterkategorien anzeigen, wird ein Launcher vom Typ "Taxonomieebene" verwendet.

![Der Launcher vom Typ Taxonomieebene zeigt seine Unterseiten als Kacheln in der Reihenfolge der Taxonomieebenen](assets/catalog20_sort_offers_microsites_taxonomy1_v2_de.png){ class="shadow lightbox" title="Startseite des Katalogs · 2026.12.09" }

Die Reihenfolge der Einträge innerhalb eines Launchers vom Typ "Taxonomieebene" (Reihenfolge der Unterseiten/Kategorien im Katalog) bestimmt die Struktur der Taxonomie. Sie ändern sie deshalb in der Taxonomie, in der System-Administration unter:<br>
`Administration > Module > Taxonomie > "Ihre Taxonomie" > Tab "Ebenen"`

Beispiel: Taxonomiestruktur für den vorstehend angezeigten Launcher:

![Über Bearbeiten im Zeilenmenü öffnen Sie eine Taxonomieebene zum Bearbeiten](assets/catalog20_sort_offers_microsites_taxonomy2_v2_de.png){ class="shadow lightbox" title="Tab Ebenen der Taxonomie · 2026.12.09" }

* Klicken Sie in der Zeile der Ebene auf die drei Punkte und dann auf "Bearbeiten".<br>
* Im Tab "Metadaten" bestimmt das Feld "Sortierung" die Reihenfolge.<br>
* Die Zahl im Feld "Sortierung" der Ebene bestimmt auch die Position innerhalb des Launchers. Die Ebene mit der kleinsten Zahl steht zuerst. Bei gleicher Zahl entscheidet der Name alphabetisch, Ebenen ohne Zahl stehen am Ende. Im unten gezeigten Beispiel trägt eAssessment die Zahl 1 und erscheint im Katalog an zweiter Stelle.

![Das Feld Sortierung mit dem Wert 1 setzt die Ebene eAssessment an die zweite Stelle im Launcher](assets/catalog20_sort_offers_microsites_taxonomy3_v2_de.png){ class="shadow lightbox" title="Tab Metadaten einer Taxonomieebene · 2026.12.09" }

!!! info "Wichtig"

    Eine Änderung der Taxonomiestruktur hat nicht nur im Katalog Auswirkungen, sondern auch überall dort, wo diese Taxonomie ebenfalls für eine Auswahl verwendet wird.


[Zum Seitenanfang ^](#catalog_sort)

---


## Sortierung/Reihenfolge innerhalb der Kategorien (Microsites) des Katalogs {: #sorting_microsites}


### Sortierreihenfolge selbst wählen {: #sorting_microsites_button}

Über der Liste einer Kategorie sitzt rechts oben der Sortier-Button. Er hat zwei Teile. Der linke Teil nennt das aktive Kriterium, das Pfeilsymbol zeigt die Richtung, und ein Klick darauf kehrt die Richtung um. Der rechte Teil öffnet das Menü. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949){:target="_blank"}

![Das Menü des Sortier-Buttons nennt über dem Trennstrich Relevanz, darunter alle Spalten, nach denen Sie die Angebote sortieren können](assets/catalog20_sort_offers_microsites_sort_button_v2_de.png){ class="shadow lightbox" title="Tabellenansicht einer Katalogkategorie · 2026.12.09" }

Oben im Menü steht "Relevanz". Nach dem Trennstrich folgen alle sortierbaren Spalten der Liste, darunter "Zeitabschnitt" und "Zeitabschnitt Beschr.". Wie der Sortier-Button funktioniert, beschreibt [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md#sorting).

!!! info "Wichtig"
    Der Sortier-Button erscheint nur, wenn die "Sortierung nach Priorität" aktiviert ist. Ohne diese Einstellung ist die Liste fest nach dem Titel aufsteigend sortiert und lässt sich nur in der Tabellenansicht über die Spaltentitel umsortieren. Die Aktivierung beschreibt der Abschnitt [Sortierung nach Priorität](#sorting_microsites_by_priority).

!!! info "Modul Zeitabschnitte"
    Die Spalten "Zeitabschnitt" und "Zeitabschnitt Beschr." erscheinen in der Liste, sobald Systemadministrator:innen das Modul "Zeitabschnitte" eingeschaltet haben. Die Spalten "Beginn" und "Ende" stehen unabhängig davon zur Verfügung. [:octicons-tag-16:{ title="ab Release 20.3.9 / 21.0.3 (OO-9295)" }](https://track.frentix.com/issue/OO-9295){:target="_blank"}<br>
    [Modul Zeitabschnitte >](../../manual_admin/administration/Modules_Time_Period.de.md)

[Zum Seitenanfang ^](#catalog_sort)

---


### Sortierung über die Spaltentitel [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9218)" }](https://track.frentix.com/issue/OO-9218){:target="_blank"} {: #sorting_microsites_lists}

Wie in allen Listen in OpenOlat, können auch die Angebote des Katalogs durch Klick auf einen Spaltentitel sortiert werden.

!!! note "Hinweis"
    Die Spalte "Zeitabschnitt" sortiert chronologisch nach dem Zeitrahmen und nicht alphabetisch nach der Kurzbezeichnung: zuerst nach dem Beginndatum, dann nach dem Enddatum, zuletzt nach dem Titel. Einträge ohne Zeitabschnitt erscheinen immer am Ende der Liste.

    Das Kriterium "Zeitabschnitt Beschr." sortiert alphabetisch nach der Beschreibung. Einträge ohne Beschreibung erscheinen am Ende der Liste.

[Zum Seitenanfang ^](#catalog_sort)

---


### Sortierung nach Priorität [:octicons-tag-16:{ title="ab Release 20.2.0 (OO-9039)" }](https://track.frentix.com/issue/OO-9039){:target="_blank"} {: #sorting_microsites_by_priority}

Die "Sortierung nach Priorität" aktivieren Systemadministrator:innen in der System-Administration unter:<br>
`Administration > Module > Katalog > Segment "Einstellungen" > Toggle-Button "Sortierung nach Priorität"`

Danach erscheint der Sortier-Button rechts oben über einer Auflistung. Sein Standardkriterium ist "Relevanz".

![Ohne eigene Wahl sortiert der Katalog die Angebote nach Relevanz, das zeigt der Sortier-Button über der Liste](assets/catalog20_sort_offers_microsites_button_relevance_v2_de.png){ class="shadow lightbox" title="Kachelansicht einer Katalogkategorie · 2026.12.09" }

Ist das Kriterium "Relevanz" gewählt, sortiert der Katalog in mehreren Stufen:<br>
1. Kriterium: Sortierung nach Priorität<br>
2. Kriterium: Sortierung nach Beginndatum<br>
3. Kriterium: Sortierung nach Enddatum<br>
4. Kriterium: Sortierung nach Titel (alphabetisch)

Ist kein Datum angegeben, werden die Einträge ohne Datum nach denen mit Datum angezeigt.

[Zum Seitenanfang ^](#catalog_sort)

---


### Wo kann die Priorität eingestellt werden? [:octicons-tag-16:{ title="ab Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #sorting_microsites_define_priority}

Die Priorität legen Sie beim Angebot fest, im Abschnitt "Einstellungen" unter der Übersicht der Angebote. Die Zeile "Katalog-Priorität bei Sortierung" zeigt den aktuellen Wert, der Button "Bearbeiten" daneben öffnet den Dialog "Priorität anpassen".

**Im Kurs:**<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Einstellungen" > Zeile "Katalog-Priorität bei Sortierung" > Button "Bearbeiten"`

**Im Course Planner:**<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Angebote > Abschnitt "Einstellungen" > Zeile "Katalog-Priorität bei Sortierung" > Button "Bearbeiten"`

Bei einer Durchführung enthält der Abschnitt zusätzlich die Einstellung "Buchung", die das [Handbuch zu den Durchführungen](Course_Planner_Implementations/Catalog.de.md#tab_catalog_settings) beschreibt.

Beispiel Course Planner:

![Die Zeile Katalog-Priorität bei Sortierung mit dem Wert Normal und dem Button Bearbeiten, darüber die Auswahl Buchung](assets/catalog20_sort_offers_microsites_cp_change_priority_v2_de.png){ class="shadow lightbox" title="Abschnitt Einstellungen im Tab Katalog einer Durchführung · 2026.09.28" }

[Zum Seitenanfang ^](#catalog_sort)

---


### Welche Prioritäten können gesetzt werden? {: #sorting_microsites_priorities}

Als Priorität kann ein voreingestellter Boost-Wert gewählt oder ein eigener Boost-Wert eingegeben werden.
Je höher der Boost-Wert, umso weiter vorne wird ein Angebot im Katalog angezeigt. Mit eigenen Boost-Werten justieren Sie die Anzeigereihenfolge fein.

- Normal (Boost-Wert 0)
- Mittel (Boost-Wert 1000)
- Hoch (Boost-Wert 2000)
- Sehr hoch (Boost-Wert 3000)
- Ultimativ (Boost-Wert 4000)
- Benutzerdefiniert (eigener Boost-Wert)

![Auswahl Priorität Hoch mit dem zugehörigen Boost-Wert 2000](assets/catalog20_sort_offers_microsites_boost_v1_de.png){ class="shadow lightbox" title="Dialog Priorität anpassen" }

!!! info "Wichtig"

    Die Sortierung nach Prioritäten hat keinen Einfluss auf die Sortierung auf der Startseite. Dort legen die jeweiligen Launchertypen und die manuelle Anordnung in der System-Administration die Reihenfolge der Angebote fest.


[Zum Seitenanfang ^](#catalog_sort)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie zeige ich meine Kurse im OpenOlat-Katalog? >](../../manual_how-to/catalog/catalog.de.md)<br>
[Modul Katalog >](../../manual_admin/administration/Modules_Catalog_2.0.de.md)<br>
[Modul Zeitabschnitte >](../../manual_admin/administration/Modules_Time_Period.de.md)<br>
[Durchführungen: Katalog >](Course_Planner_Implementations/Catalog.de.md)<br>
[Mit Tabellen arbeiten >](../basic_concepts/Table_Concept.de.md)

**Weiterführend**<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Katalog 2.0 - Design >](../../manual_user/area_modules/catalog2.0_design.de.md)<br>
[Extern verfügbarer Katalog >](../../manual_user/area_modules/catalog2.0_web.de.md)

[Zum Seitenanfang ^](#catalog_sort)