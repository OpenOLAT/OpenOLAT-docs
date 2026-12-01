# Datenerhebungsvorschau {: #Data_Collection_Preview}

[:octicons-tag-16:{ title="ab Release 18.2 (OO-7399)" }](https://track.frentix.com/issue/OO-7399)


## Was ist eine Datenerhebungsvorschau?

Mit dem Modul "Qualitätsmanagement" erstellen Personen mit der Rolle "Qualitätsverwalter:in" Umfragen (Datenerhebungen, basierend auf Formularen) über mehrere Kurse hinweg und werten sie aus, etwa eine Befragung zu Beginn und eine am Ende jedes Kurses. Viele dieser Datenerhebungen legt ein Datenerhebungsgenerator automatisch an: eine Regel, die zum Beispiel für jeden Kurs eine Befragung zum Kursende plant.

Qualitätsverwalter:innen sehen die Ergebnisse kursübergreifend. Ist das Modul "Organisationen" eingeschaltet, sehen sie die Ergebnisse der Organisationen, für die sie die Rolle haben.

Betrifft eine geplante Datenerhebung einen Kurs, haben auch die Verantwortlichen dieses Kurses ein berechtigtes Interesse, davon zu erfahren.

Die Datenerhebungsvorschau zeigt ihnen, welche Erhebungen für den Kurs geplant sind. Wer den Eintrag im Kurs sieht, steht im Abschnitt [Aktivierung](#activation).

![Menüpunkt "Datenerhebungsvorschau" markiert](assets/data_collection_preview_menu_v1_de.png){ class="shadow lightbox" title="Menü Administration im Kurs" }

![Zeitspannen-Tabs 1 Monat, 3 Monate und Individuell sowie Tabs Alle und Negativliste](assets/data_collection_preview_v1_de.png){ class="shadow lightbox" title="Seite Datenerhebungsvorschau" }

!!! info "Wichtig"

    Besitzer:innen des Kurses, Administrator:innen und Lernressourcenverwalter:innen passen in der Datenerhebungsvorschau eine geplante Datenerhebung für diesen Kurs an. Sie verschieben im Feld "Von" den Beginn und übernehmen ihn mit "Speichern". Das Feld "Bis" lässt sich nicht bearbeiten: Es verschiebt sich mit, die Dauer der Datenerhebung bleibt gleich. Mit "Zurücksetzen auf Standard" verwerfen sie eine noch nicht gespeicherte Änderung. Mit "Zur Negativliste hinzufügen" setzen sie den Kurs auf die Negativliste des Generators. Für Betreuer:innen und Principals ist die Vorschau rein informativ. Hat eine Qualitätsverwalter:in im [Datenerhebungsgenerator](../area_modules/Quality_Management_Data_Collection_Generators.de.md#course_limit_edit_rights) das Häkchen bei "Nur Qualitätsverwalter:innen können bearbeiten" gesetzt, sind die geplanten Datenerhebungen dieses Generators im Kurs für alle nur noch zu sehen: Alle Felder sind gesperrt, die Buttons fehlen. [:octicons-tag-16:{ title="ab Release 19.0.4 (OO-7519)" }](https://track.frentix.com/issue/OO-7519)

**Negativliste:**<br>
Setzen Sie den Kurs auf die Negativliste, legt dieser Generator künftig keine Datenerhebungen mehr für den Kurs an. Der Kurs erscheint dann im Tab "Negativliste". Mit "Von der Negativliste entfernen" heben Sie das wieder auf. Fällt nur ein einzelner Termin aus, etwa weil der Kurs am letzten Tag vor den Ferien nicht stattfindet, verschieben Sie stattdessen den Beginn dieser einen Datenerhebung.


## Aktivierung {: #activation}

Damit Datenerhebungen zur Qualitätssicherung durchgeführt werden können, schalten Systemadministrator:innen das Modul "Qualitätsmanagement" in der System-Administration ein.

In der Konfiguration des Moduls ist die Option "Datenerhebungsvorschau" standardmässig eingeschaltet, in der System-Administration unter `Administration > Module > Qualitätsmanagement`. Ist sie eingeschaltet, erscheint der Eintrag "Datenerhebungsvorschau" im Menü der Kurs-Administration, für Besitzer:innen und Betreuer:innen des Kurses sowie für Administrator:innen, Lernressourcenverwalter:innen und Principals:<br>
`Kurs > Administration > Datenerhebungsvorschau`

Siehe [Modul Qualitätsmanagement](../../manual_admin/administration/Modules_Quality_Management.de.md).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Qualitätsmanagement: Datenerhebungsgeneratoren >](../area_modules/Quality_Management_Data_Collection_Generators.de.md)<br>
[Modul Qualitätsmanagement >](../../manual_admin/administration/Modules_Quality_Management.de.md)

**Weiterführend**<br>
[Qualitätsmanagement: Datenerhebungsvorschau >](../area_modules/Quality_Management_Data_Collection_Preview.de.md)<br>
[Qualitätsmanagement: Übersicht >](../area_modules/Quality_Management/index.de.md)<br>
[Qualitätsmanagement: Datenerhebung >](../area_modules/Quality_Management_Data_Collections.de.md)

[Zum Seitenanfang ^](#Data_Collection_Preview)

