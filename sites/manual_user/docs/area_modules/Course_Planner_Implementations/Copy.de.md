# Durchführungen: Element kopieren [:octicons-tag-16:{ title="ab Release 20.0 (OO-8418)" }](https://track.frentix.com/issue/OO-8418){:target="_blank"} {: #copy}

Soll eine Durchführung ein weiteres Mal stattfinden, kopieren Sie sie samt Kursen und Terminen, statt sie neu aufzubauen. Die Aktion "Element kopieren" finden Sie in der Liste der Durchführungen am Ende einer Zeile unter den 3 Punkten. Die Aktion "Element kopieren" steht Administrator:innen, Kursplaner:innen und Produktbesitzer:innen zur Verfügung. Die vollständige Übersicht finden Sie in der [Rechte-Matrix](../Course_Planner/index.de.md#rights_matrix) des Course Planners.

![Die Aktion Element kopieren im Menü der drei Punkte am Ende einer Zeile, mit der der Kopier-Assistent startet](../assets/course_planner_implementations_copy1_v2_de.png){ class="shadow lightbox" title="Liste der Durchführungen · 2026.09.30" }

Im ersten Schritt des Assistenten wählen Sie, ob auch Kursinhalte, Termine, To-dos, Raumbuchungen und die Mitgliedschaften von Betreuer:innen, Klassenlehrer:innen, Kursbesitzer:innen und Elementbesitzer:innen kopiert werden. Teilnehmer:innen übernimmt die Kopie nie. Unter "Titel" und "Kennzeichen" schlägt der Assistent die Angaben der Vorlage mit dem Zusatz "(Kopie)" vor. Die [Anzeigeeinstellungen](Settings/Infos.de.md#tab_settings_infos) übernimmt die Kopie von der Vorlage, nicht aus den Standardwerten der Administration.

- **Kursinhalt**: "Kopieren" verwendet ein vorhandenes Template wieder und kopiert die Termine; ist kein Template vorhanden, wird der Kurs kopiert. "Wiederverwenden" teilt den Kurs mit anderen Durchführungen oder verwendet das Template wieder. "Nicht kopieren" übernimmt keine Kursinhalte.
- **Eigenständige Termine**: Termine ohne Kurs werden mit "Kopieren" übernommen, mit "Nicht kopieren" nicht.
- **To-dos** und **Raumplanung** (nur bei aktivem Modul "Räume"): siehe [To-dos beim Kopieren übernehmen](#copy_todos) und [Raumbuchungen beim Kopieren übernehmen](#copy_rooms).
- **Betreuer:innen**: "Standard" kopiert die Mitgliedschaften und die Zuordnungen zu Terminen, "Nur Mitgliedschaft" nur die Mitgliedschaften, "Nicht kopieren" keine.
- **Klassenlehrer:innen / Kursbesitzer:innen / Elementbesitzer:innen**: "Inklusive Mitgliedschaft" kopiert die Mitgliedschaften, "Nicht kopieren" keine.

![Titel und Kennzeichen der Kopie, Optionen für Kursinhalt, eigenständige Termine, To-dos, Raumplanung und Mitgliedschaften](../assets/course_planner_implementations_copy2_v4_de.png){ class="shadow lightbox" title="Schritt Allgemeine Einstellungen des Assistenten Element kopieren · 2026.12.11" }

Der zweite Schritt "Übersicht Elemente" zeigt die Elemente, die OpenOlat kopiert. Hier passen Sie vor allem die Termine noch an. Ein Klick auf das + vor einem Element zeigt seine Kurse und Termine. Die Zähler wie "#Termine" zeigen vor dem Schrägstrich, was die Kopie übernimmt, und dahinter, was die Vorlage enthält. Was "#To-dos" und "#Räume" zählen, beschreiben die Abschnitte [To-dos beim Kopieren übernehmen](#copy_todos) und [Raumbuchungen beim Kopieren übernehmen](#copy_rooms).

![Ein Element aufgeklappt: #Termine zeigt 4/4 und #Räume 3/3, denn zwei der vier Termine haben Räume gebucht, einer davon zwei; die Tabelle Termine zeigt die Spalte Räume](../assets/course_planner_implementations_copy3_v3_de.png){ class="shadow lightbox" title="Schritt Übersicht Elemente des Assistenten Element kopieren · 2026.12.11" }

In den Detailbereichen "Kurse", "Termine" und "To-dos" zeigt die Spalte "Aktivität" mit einem Symbol, was mit der einzelnen Zeile geschieht: kopieren, wiederverwenden oder nicht kopieren.

Eine Durchführung enthält viele Daten, die in einer bestimmten Reihenfolge aufeinander folgen. Beim Kopieren verschieben Sie alle diese Daten gemeinsam: Verwenden Sie dazu im Schritt "Übersicht Elemente" den Button "Alle Daten schieben" rechts über der Liste der Elemente. Der Dialog zeigt als "Bezugsdatum (frühestes)" das früheste Beginndatum der Elemente in der Liste. Unter "Verschiebung nach" wählen Sie zwischen "Datum" und "Tage" und geben anschliessend das "Neue Datum" bzw. die Anzahl Tage an.

![Der Dialog Alle Daten schieben zeigt als Bezugsdatum das früheste Datum, unter Verschiebung nach wählen Sie Datum oder Tage und tragen das neue Datum ein](../assets/course_planner_implementations_copy5_v3_de.png){ class="shadow lightbox" title="Dialog Alle Daten schieben des Assistenten Element kopieren · 2026.10.09" }

Hat die Durchführung Angebote, folgt als dritter Schritt "Angebote". Er listet die Angebote der Vorlage, alle sind ausgewählt; ein abgewähltes Angebot übernimmt die Kopie nicht. Die übernommenen Angebote behalten ihre Einstellungen, auch "Stornierbar" und die Wahl unter "Teilnehmende können stornieren". Hat ein Angebot einen Zeitraum, verschiebt der Assistent ihn um dieselbe Anzahl Tage wie "Alle Daten schieben". In der Zeile des Angebots passen Sie den Zeitraum an.

Die Kopie entsteht im Status "Vorbereitung", unabhängig vom Status der Vorlage.

## To-dos beim Kopieren übernehmen [:octicons-tag-16:{ title="ab Release 21.0 (OO-9419)" }](https://track.frentix.com/issue/OO-9419){:target="_blank"} {: #copy_todos}

Wer eine Durchführung kopiert, übernimmt ihre To-dos in die Kopie und muss sie für die neue Durchführung nicht neu anlegen. Im ersten Schritt des Assistenten bestimmen Sie mit der Auswahl "To-dos", wie OpenOlat sie übernimmt:

* **Standard:** To-dos mit Zuweisungen kopieren.
* **Nur To-dos:** To-dos ohne Zuweisungen kopieren.
* **Nicht kopieren:** To-dos werden nicht kopiert.

Mit "Standard" übernimmt die Kopie auch die Einträge unter "Zugewiesen" und "Delegiert". Die eingetragenen Personen erhalten je Kopie eine einzige E-Mail, nicht eine je To-do: bei mehreren To-dos die E-Mail "Neue To-dos" mit einer Zeile und einem Link je To-do, bei genau einem To-do die E-Mail "Neues To-do". Bei mehr als 20 To-dos zeigt die E-Mail die ersten 20 und darunter die Zeile "… und N weitere". OpenOlat verschickt die E-Mails erst, wenn die Kopie abgeschlossen ist; bricht die Kopie ab, geht keine E-Mail los. Wer beim Kopieren keine E-Mails auslösen will, wählt "Nur To-dos" oder "Nicht kopieren"; mit "Nur To-dos" entstehen die To-dos ohne Einträge unter "Zugewiesen" und "Delegiert", und Sie weisen sie danach von Hand zu. Ein im Schritt "Übersicht Elemente" abgewähltes To-do wird nicht kopiert und erscheint in keiner E-Mail. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9731)" }](https://track.frentix.com/issue/OO-9731){:target="_blank"}

Ausnahmen, etwa für die Person, die kopiert und selbst eingetragen ist, beschreibt der Abschnitt [Wann OpenOlat E-Mails zu To-dos verschickt](../../basic_concepts/To_Dos_Basics.de.md#notifications).

In der Übersicht der Elemente zeigt die Spalte "#To-dos", wie viele To-dos ein Element enthält. In der Detailansicht eines Elements listet der Bereich "To-dos" alle To-dos mit den Spalten "Aktivität", "Titel", "Priorität", "Datumseingabe" (absolut oder relativ), "Fälligkeitstermin", "Fälligkeit" (die verbleibende Zeit), "Status", "Zugewiesen", "Delegiert" und "Tags" auf. Über die Checkbox am Zeilenanfang wählen Sie einzelne To-dos vom Kopieren ab. Sind keine To-dos vorhanden, erscheint der Hinweis "Keine To-dos verfügbar."

![Die Spalte #To-dos in der Übersicht der Elemente und darunter der Bereich To-dos eines aufgeklappten Elements mit drei ausgewählten To-dos, die mitkopiert werden](../assets/course_planner_implementations_copy_todos_details_v3_de.png){ class="shadow lightbox" title="Schritt Übersicht Elemente des Assistenten Element kopieren · 2026.12.11" }

## Raumbuchungen beim Kopieren übernehmen [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9710)" }](https://track.frentix.com/issue/OO-9710){:target="_blank"} {: #copy_rooms}

Ist das Modul "Räume" aktiviert, zeigt der erste Schritt des Assistenten zusätzlich den Abschnitt "Räume" ("Raumverwaltung"). Mit der Auswahl "Raumplanung" bestimmen Sie dort, ob die Raumbuchungen der Termine mitkopiert werden:

* **Kopieren:** Die Raumbuchungen werden zusammen mit den Terminen kopiert. Diese Option ist vorausgewählt.
* **Nicht kopieren:** Die Raumbuchungen werden nicht kopiert.

Die Auswahl ist nur aktiv, wenn überhaupt Termine kopiert werden, also wenn bei "Kursinhalt" oder bei "Eigenständige Termine" die Option "Kopieren" gewählt ist. Andernfalls ist sie ausgegraut und es entstehen keine Buchungen.

!!! note "Sie sehen den Abschnitt «Räume» («Raumverwaltung») nicht?"

    Der Abschnitt erscheint nur, wenn ein:e Systemadministrator:in das Modul "Räume" aktiviert hat.<br>
    [Räume verwalten (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Rooms.de.md#activation)

Die Kopie übernimmt den Raum der ursprünglichen Buchung. Der Zeitraum der Buchung folgt dem kopierten Termin: Verschieben Sie mit "Alle Daten schieben" die Termine, verschieben sich die Buchungen mit. Buchungen von Räumen, die in der System-Administration inaktiv gesetzt sind, übernimmt die Kopie nicht. [:octicons-tag-16:{ title="ab Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} Die Kopie übernimmt zudem nur Räume, die Sie selbst buchen können. [:octicons-tag-16:{ title="ab Release 21.1.5 / 21.2.1 (OO-10205)" }](https://track.frentix.com/issue/OO-10205){:target="_blank"} OpenOlat prüft beim Kopieren nicht, ob der Raum im neuen Zeitraum noch frei ist. Konflikte wie eine Doppelbuchung erscheinen erst danach als Warnung in der [Raumplanung](../Course_Planner_Rooms.de.md#room_scheduling).

Im Schritt "Übersicht Elemente" erscheint bei aktivem Modul und der Option "Kopieren" unter "Raumplanung" zusätzlich die Spalte "#Räume"; klappen Sie ein Element auf, führt die Tabelle "Termine" dort auch die Spalte "Räume" mit den gebuchten Räumen. Mit "Nicht kopieren" fehlen beide Spalten.

Die Zahl hinter dem Schrägstrich in der Spalte "#Räume" nennt alle Raumbuchungen der Termine eines Elements. Anders als bei "#Termine" nennt die Zahl davor nicht, was die Kopie übernimmt: Sie ist dieselbe, auch wenn Sie bei "Kursinhalt" oder "Eigenständige Termine" Termine vom Kopieren ausnehmen oder ein Raum inaktiv ist. Die Kopie legt nur Buchungen für die kopierten Termine in aktiven Räumen an.

Ohne den Assistenten kopieren Sie Termine in der Terminliste einer Durchführung mit der Aktion "Kopieren". Kopieren Sie einen einzelnen Termin, öffnet sich der Dialog "Termin bearbeiten" mit den Räumen des Ausgangstermins im Feld "Räume"; mit "Speichern" bucht OpenOlat sie. Setzen Sie bei mehreren Terminen ein Häkchen und kopieren Sie diese gemeinsam, bucht OpenOlat die Räume sofort. Auf beiden Wegen übernimmt die Kopie nur die Räume, die Sie selbst buchen können. Mehr dazu unter [Termine kopieren](../Course_Planner_Events.de.md#copy_events).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Durchführungen: Einstellungen - Infos >](Settings/Infos.de.md)<br>
[To-dos: Grundlagen >](../../basic_concepts/To_Dos_Basics.de.md)<br>
[Modul Räume (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Rooms.de.md)<br>
[Course Planner: Räume >](../Course_Planner_Rooms.de.md)<br>
[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Course Planner: Termine >](../Course_Planner_Events.de.md)

**Weiterführend**<br>
[Course Planner: Durchführungen >](index.de.md)

[Zum Seitenanfang ^](#copy)
