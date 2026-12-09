# Mit Tabellen arbeiten {: #tables}

Alle Listen in OpenOlat bedienen Sie auf dieselbe Weise: Sie filtern, sortieren und richten sie gleich ein, zum Beispiel im Bereich [Kurse](../area_modules/Courses.de.md), im [Autorenbereich](../area_modules/Authoring/index.de.md) oder im Coaching. Welche Filter und Sortierkriterien eine Liste anbietet, hängt von der Liste ab. Diese Seite beschreibt die Bedienung, die alle Listen gemeinsam haben.

## Die Filterleiste [:octicons-tag-16:{ title="ab Release 16.0 (OO-5480)" }](https://track.frentix.com/issue/OO-5480){:target="_blank"} {: #filter_bar}

Die Filterleiste steht über der Liste. Sie zeigt die eingeblendeten Filter als Buttons, dahinter den Button "Mehr...". Erlaubt die Liste eigene Filter-Tabs, steht rechts in der Filterleiste das Menü mit den drei Punkten mit "Filter speichern". Sobald ein Filter gesetzt ist, erscheint der Button "Filter entfernen": in Listen mit Filter-Tabs rechts neben den Tabs, in Listen ohne Filter-Tabs rechts in der Filterleiste. Mit dem Button "Suchfilter ausblenden" (kleiner Pfeil unter den Filtern) klappen Sie die Filterleiste ein, mit "Suchfilter einblenden" wieder aus.

Die Filter wählen Sie entweder in Dropdown-Menüs aus oder geben einen Wert in ein Eingabefeld ein. Um einen Filter anzuwenden, klicken Sie auf den Filter, wählen den gewünschten Wert und klicken dann auf "Übernehmen". Um einen einzelnen Filter zu entfernen, klicken Sie im geöffneten Filter auf "Filter entfernen". Alle Filter auf einmal entfernen Sie mit dem Button "Filter entfernen".

Die aktiven Filter werden kombiniert. Die Liste zeigt also nur Einträge, die **allen** Filtern entsprechen.

### Filter hinzufügen und entfernen [:octicons-tag-16:{ title="ab Release 21.2 (OO-10083)" }](https://track.frentix.com/issue/OO-10083){:target="_blank"} {: #add_filters}

Mit dem Button "Mehr..." in der Filterleiste wählen Sie, welche Filter in der Leiste stehen. Kreuzen Sie im aufklappenden Fenster die gewünschten Filter an und bestätigen Sie mit "Speichern". "Zurücksetzen" stellt die ursprüngliche Auswahl der Liste wieder her, "Abbrechen" verwirft Ihre Änderung.

OpenOlat merkt sich, welche Filter Sie über "Mehr..." eingeblendet haben. Beim nächsten Besuch stehen sie wieder in der Filterleiste, und sie bleiben sichtbar, wenn Sie in einen anderen Filter-Tab wechseln. Das gilt in allen Listen, die Ihre persönlichen Einstellungen wie Spaltenauswahl und Sortierung speichern, zum Beispiel im Bereich "Kurse", im Autorenbereich, im Media Center, in Ordnern und im Katalog. In den übrigen Listen gilt die Auswahl, bis Sie die Liste verlassen.

Gemerkt wird nur, welche Filter in der Leiste stehen, nicht die Werte, die Sie darin gesetzt haben. Gesetzte Werte speichern Sie mit ["Filter speichern"](#save_filter) als eigenen Filter-Tab.

Manche vordefinierten Filter-Tabs legen feste Filter fest. Diese Filter erscheinen nicht in der Filterleiste und lassen sich nicht verändern.

![Filter, die Sie über Mehr... einblenden und mit Speichern oder Zurücksetzen bestätigen, merkt sich OpenOlat in den Einstellungen der Liste; Filter speichern legt einen eigenen Filter-Tab an](assets/table_concept_filter_selection_v1_de.svg){ class="shadow lightbox" title="Gespeicherte Filterauswahl einer Liste · 2026.12.09" }

### Filter speichern [:octicons-tag-16:{ title="ab Release 16.0 (OO-5482)" }](https://track.frentix.com/issue/OO-5482){:target="_blank"} {: #save_filter}

Eine Kombination von Filtern, die Sie öfter brauchen, speichern Sie samt den gesetzten Werten als eigenen Filter-Tab. Klicken Sie dazu rechts in der Filterleiste auf das Menü mit den drei Punkten und dann auf "Filter speichern". Ihre gespeicherten Filter stehen danach über der Filterleiste als Filter-Tabs. Ist einer Ihrer eigenen Filter-Tabs aktiv, bietet dasselbe Menü zusätzlich "Filter löschen" und "Filter aktualisieren". Das Menü erscheint nur in Listen, die eigene Filter-Tabs erlauben.

![Ein gespeicherter Filter steht als eigener Filter-Tab über der Liste; ist er aktiv, bietet das Menü mit den drei Punkten im Filtermenü auch Filter löschen und Filter aktualisieren](assets/table_concept_filter_menu_v1_de.png){ class="shadow lightbox" title="Eigener Filter-Tab im Autorenbereich · 2026.12.09" }

### Tabelleneinstellungen auf schmalen Bildschirmen {: #table_settings}

Ist das Browserfenster schmaler als 540 Pixel, etwa auf einem Smartphone, blendet OpenOlat die Filterleiste, den Sortier-Button, das Zahnrad, den Button "Herunterladen" und die Anzahl der Einträge aus. Stattdessen steht rechts über der Liste ein Button mit drei Punkten ("Tabelleneinstellungen"). Er öffnet den Dialog "Tabelleneinstellungen" mit diesen Bereichen, von oben nach unten:

- Der Button "Filter entfernen" hebt alle gesetzten Filter auf.
- Unter "Sortierreihenfolge" zeigt der Link "Sortierreihenfolge" mit dem aktiven Kriterium, wonach die Liste sortiert ist. Ein Klick darauf öffnet die Liste der Kriterien.
- Unter "Filter" stehen alle Filter der Liste direkt untereinander, auch die, die in der Filterleiste nur über "Mehr..." erscheinen.
- Unter "Einstellungen" wählen Sie mit "Spalten auswählen" die angezeigten Spalten aus.

"Schliessen" schliesst den Dialog. "Filter speichern" bietet der Dialog nicht an. Einen eigenen Filter-Tab legen Sie in einem breiteren Fenster an.

In einem breiteren Fenster finden Sie dieselben Einstellungen direkt über der Liste: die Filter in der Filterleiste, die Sortierung im [Sortier-Button](#sorting) und die Spalten im Zahnrad "Spalten auswählen".

## Filter-Tabs {: #filter_tabs}

Über der Filterleiste finden Sie die Filter-Tabs. Sie enthalten die vordefinierten Filter und Ihre eigenen, gespeicherten Filter.

Manche Tabellen bieten zusätzlich vordefinierte, kontextspezifische Filter an, deren Bedeutung von der jeweiligen Funktion abhängt. Im Coaching zeigt der Filter "Relevant" beispielsweise die für die Betreuer:in aktuell wichtigsten Kurse an, also Kurse im Status "Veröffentlicht" und "Freigabe Betreuer:innen". Siehe [Coaching - Kurse](../area_modules/Coaching_Courses.de.md).

## Sortieren [:octicons-tag-16:{ title="ab Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949){:target="_blank"} {: #sorting}

Die Sortierung bestimmt die Reihenfolge der Einträge, zum Beispiel die neuesten zuerst oder alphabetisch nach Titel. Sie sortieren über den Sortier-Button oder über die Spaltentitel.

Der Sortier-Button steht rechts oben über der Liste. Er hat zwei Teile, damit Sie die Richtung mit einem Klick umkehren können, ohne das Menü zu öffnen:

- **Linker Teil:** Er nennt das aktive Kriterium, das Pfeilsymbol zeigt die Richtung. Fahren Sie mit der Maus darüber, erscheint die Richtung als Text, "Aufsteigend" oder "Absteigend". Ein Klick auf den linken Teil kehrt die Richtung um.
- **Rechter Teil:** Der Pfeil nach unten (beim Darüberfahren "Tabelle sortieren") öffnet das Menü. Oben im Menü stehen die Kriterien der Liste, die keiner einzelnen Spalte entsprechen, etwa "Relevanz". Nach dem Trennstrich folgen alle sortierbaren Spalten der Liste, auch Spalten, die Sie unter "Spalten auswählen" ausgeblendet haben.

Ein Klick auf ein anderes Kriterium im Menü macht es zum aktiven Kriterium. Ein Klick auf das aktive Kriterium kehrt die Richtung um. Nur das aktive Kriterium trägt im Menü das Pfeilsymbol.

![Der linke Teil des Sortier-Buttons zeigt das aktive Kriterium mit Richtung und kehrt sie um, der rechte öffnet das Menü: über dem Trennstrich die Listenkriterien, darunter alle sortierbaren Spalten](assets/table_concept_sort_button_v1_de.svg){ class="shadow lightbox" title="Sortier-Button über einer Liste · 2026.12.09" }

Ein Klick auf einen Spaltentitel sortiert die Liste nach dieser Spalte, ein zweiter Klick kehrt die Richtung um. Der Sortier-Button übernimmt die Spalte als aktives Kriterium.

Ist kein Kriterium aktiv, fehlt der linke Teil. Den Sortier-Button sehen Sie nicht, wenn die Liste leer ist oder keine Sortierkriterien anbietet. Der Katalog etwa bietet ihn nur an, wenn die [Sortierung nach Priorität](../area_modules/catalog2.0_sort_offers.de.md#sorting_microsites_by_priority) eingeschaltet ist. In einem schmalen Browserfenster sortieren Sie über die [Tabelleneinstellungen](#table_settings).

## Massenaktionen {: #bulk_actions}

Wenn Sie einen oder mehrere Einträge in der Tabelle angewählt haben, erscheinen oberhalb der Tabelle die verfügbaren Massenaktionen. So bearbeiten Sie mehrere Einträge gleichzeitig.

## Suchen {: #search}

Mit der Suche finden Sie gezielt einzelne Einträge. Die ausgewählten Filter bleiben dabei aktiv. Umgekehrt grenzen Sie Ihre Suchergebnisse mit den Filtern weiter ein.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kurse finden >](../area_modules/Courses.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Coaching - Kurse >](../area_modules/Coaching_Courses.de.md)<br>
[Katalog 2.0 - Sortierung/Reihenfolge >](../area_modules/catalog2.0_sort_offers.de.md)

**Weiterführend**<br>
[Allgemeines zur Suche >](Search_General/index.de.md)<br>
[Ordnerkonzept >](Folder_Concept/index.de.md)<br>
[Media Center: Konzept >](Media_Center_Concept/index.de.md)

[Zum Seitenanfang ^](#tables)
