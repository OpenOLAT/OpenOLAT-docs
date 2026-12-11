# Course Planner: Dashboard [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9173)" }](https://track.frentix.com/issue/OO-9173){:target="_blank"} {: #dashboard}

Beim Öffnen des Course Planners gelangen Sie direkt auf seine Einstiegsseite. Ihr unterer Teil, das Dashboard, zeigt in Widgets auf einen Blick die für Sie relevanten Durchführungen, Ihre nächsten Termine sowie weitere Kennzahlen, ohne dass Sie zuerst in die einzelnen Bereiche wechseln müssen. Die Anordnung und Auswahl der Widgets (Kacheln) lässt sich persönlich anpassen, sodass jede Person die für sie wichtigen Informationen als Erstes sieht.

Die Einstiegsseite ist von oben nach unten so aufgebaut:

- neben dem Titel das Suchfeld "Was möchten Sie planen?",
- die Navigation mit den Buttons zu den Funktionen, in den Gruppen "Produkte & Durchführungen", "Steuerung" und "Akkreditierung", beschrieben unter [Navigation der Einstiegsseite](Course_Planner/index.de.md#start_page) und [Darstellung erweitern oder reduzieren](Course_Planner/index.de.md#start_page_display),
- die Widgets, etwa zu Durchführungen, Terminen und To-dos,
- am Schluss der Button ["Übersicht anpassen"](#overview_customize).

![Das Dashboard des Course Planners mit der Suche neben dem Titel, der Navigation der Einstiegsseite und den Widgets Durchführungen, Termine und To-do mit ihren Kennzahlen](assets/course_planner_overview_v6_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }

Kursplaner:innen und Administrator:innen sehen oben rechts zusätzlich das Mehr-Menü (⋮) mit dem Eintrag "Importieren". Er startet den [Import-Assistenten](Course_Planner_Import_Export/index.de.md#import_wizard), der Produkte, Durchführungen, Benutzer:innen und Mitgliedschaften aus einer Excel-Datei einliest.

Über das Suchfeld finden Sie Durchführungen, Kurse und Termine.<br>
Wie bei anderen Suchen grenzen Sie das Suchergebnis mit Filtern ein.

![Suchresultat mit hell markiertem Suchfeld und hervorgehobenem Filter Status, der die Status von Vorbereitung bis Gelöscht zur Auswahl anbietet](assets/course_planner_search_v2_de.png){ class="shadow lightbox" title="Suchresultat im Course Planner · 2026.12.09" }

Unterhalb der Navigation stehen die Widgets. Je nach Bildschirmbreite ordnet OpenOlat sie anders an.

[Zum Seitenanfang ^](#dashboard)

---

## Durchführungs-Widget [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-8864, OO-9289)" }](https://track.frentix.com/issue/OO-8864){:target="_blank"} {: #widget_implementations}

Das Widget "Durchführungen" zeigt auf einen Blick die für Sie relevanten Durchführungen.

Über der Tabelle stehen die Kennzahlen als Karten. Zur Wahl stehen "Alle", "Relevant", "Ausstehende Mitgliedschaften" und je eine Karte für die Status "Vorbereitung", "Provisorisch", "Bestätigt", "Abgebrochen" und "Beendet". "Relevant" umfasst die Durchführungen mit dem Status "Vorbereitung", "Provisorisch", "Bestätigt" und "Aktiv". Standardmässig ist "Relevant" die Hauptkennzahl, dazu zeigt das Widget "Vorbereitung", "Provisorisch", "Bestätigt" und "Ausstehende Mitgliedschaften". Die Tabelle zeigt die Durchführungen der Hauptkennzahl, standardmässig bis zu 10. Ein Klick auf eine Karte öffnet die Liste der Durchführungen mit dem passenden Tab. Wie Karten, Hauptkennzahl und Einstellungen zusammenspielen, beschreibt [Übersichtsseiten und Widgets](../basic_concepts/Dashboard_Concept.de.md#key_figures). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

Die Tabelle listet die Durchführungen mit Kennzeichen, Titel, Struktur, Status sowie Beginn- und Enddatum, sortiert nach Beginndatum. Status und Durchführungszeitraum stehen in einer Spalte, das Jahr zweistellig. Ist die Hauptkennzahl ein Status, etwa "Bestätigt", zeigen die Zeilen keinen Status, weil alle Durchführungen der Liste ihn teilen. Ein Klick auf den Titel öffnet die Durchführung. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10091)" }](https://track.frentix.com/issue/OO-10091){:target="_blank"}

Über die Karte "Ausstehende Mitgliedschaften" finden Sie schnell Durchführungen, bei denen Mitgliedschaften noch bestätigt werden müssen.

Über den Button "Alle anzeigen" [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"} gelangen Sie zur vollständigen Liste der Durchführungen.

[Zum Seitenanfang ^](#dashboard)

---

## Termine-Widget [:octicons-tag-16:{ title="ab Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

Das Widget "Termine" zeigt die Termine der angezeigten Woche ab dem gewählten Tag. Es erscheint nur, wenn das Modul "Termine und Absenzen" systemweit eingeschaltet ist.

Angezeigt werden Termine aus Produkten, für die Sie zuständig sind:

* als Produktbesitzer:in, Elementbesitzer:in oder Besitzer:in des Kurses,
* als Administrator:in, Principal oder Absenzenverwalter:in in der Organisation des Produkts oder des Kurses,
* als Kursplaner:in in der Organisation des Produkts,
* als Lernressourcenverwalter:in in der Organisation des Kurses.

!!! info "Wichtig"

    Das gleichnamige Widget "Termine" im Coaching zeigt andere Termine: dort erscheinen nur Termine, in denen Sie selbst als Dozent:in eingetragen sind. Termine ohne Kurs fehlen dort, ebenso Termine aus Kursen, in denen die Termin- und Absenzenverwaltung im Kurs ausgeschaltet ist. Siehe [Coaching - Widgets](Coaching/Widgets.de.md#widget_events).

### Wochenleiste und Terminliste {: #widget_events_week}

Der Kopfbereich zeigt den Zeitraum der angezeigten Woche mit Monat, Jahr und Kalenderwoche, zum Beispiel "KW 50". Daneben führt der Button "Heute" zurück zum aktuellen Tag. Ist das Widget schmal, blendet OpenOlat die Kalenderwoche aus und zeigt im Button statt "Heute" die heutige Tagesziffer. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9950)" }](https://track.frentix.com/issue/OO-9950){:target="_blank"}

Die Wochenleiste läuft von Montag bis Sonntag. Ein Punkt unter der Tagesziffer markiert die Tage, an denen Termine stattfinden [:octicons-tag-16:{ title="ab Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515){:target="_blank"}. Ein Klick auf einen Tag setzt den Startpunkt der Liste, mit den Pfeilschaltflächen wechseln Sie die Woche. Enthält die Woche viele Termine, scrollen Sie in der Liste. Wochentag und Datum eines Tages bleiben dabei stehen, solange Termine dieses Tages sichtbar sind. Kopfbereich und Wochenleiste liegen ausserhalb des Scrollbereichs.

Die Liste zeigt die Termine ab dem gewählten Tag bis Sonntag, sortiert nach Beginn. Wochentag und Datum stehen vor dem ersten Termin eines Tages. In der ersten Zeile eines Termins stehen der Beginn, die Stunde gross und die Minuten klein, und der Titel, in der zweiten Zeile der Ort. Sind über das Modul Räume Räume gebucht, folgen sie nach einem Punkt; ein Raum erscheint mit seinem Kennzeichen. Hat der Termin ein Online-Meeting, steht statt des Ortssymbols das Symbol für Online-Meetings, und ohne Ort der Titel des Meetings oder "Online-Meeting". Ein Klick auf die Zeile öffnet den Termin in der Terminliste des Course Planners. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10081)" }](https://track.frentix.com/issue/OO-10081){:target="_blank"}

Ein farbiger Streifen am linken Rand einer Zeile ordnet den Termin zeitlich ein: Er markiert den nächsten anstehenden Termin und den gerade laufenden. Screenreader lesen dazu "Als Nächstes geplant" beziehungsweise "Am Laufen".

![Kopfbereich mit KW 50 und Heute, Wochenleiste mit Punkten an den Tagen mit Terminen, fünf Termine mit Beginn, Titel und Ort, ein gelber Streifen am nächsten Termin](assets/course_planner_widget_events_week_v2_de.png){ class="shadow lightbox" title="Termine-Widget des Course Planners · 2026.12.09" }

### Leerzustand {: #widget_events_empty}

Steht ab dem gewählten Tag bis Sonntag kein Termin mehr an, erscheint der Hinweis "Keine Termine bis Ende der Woche". Über die Schaltflächen "Vorheriger Termin" und "Nächster Termin" springen Sie zum nächstgelegenen Termin davor oder danach. Die Schaltflächen sind nur aktiv, wenn ein solcher Termin existiert.

![Hinweis Keine Termine bis Ende der Woche mit den ausgegrauten Schaltflächen Vorheriger und Nächster Termin](assets/course_planner_widget_events_empty_v1_de.png){ class="shadow lightbox" title="Termine-Widget des Course Planners" }

Unten im Widget steht, wie viele Termine die angezeigte Woche hat und welche Kalenderwoche es ist, zum Beispiel "2 Termine" und "Woche 50". Über den Button "Alle anzeigen" gelangen Sie zur vollständigen Terminliste des Course Planners.

[Zum Seitenanfang ^](#dashboard)

---

## Tabellen-Widget konfigurieren [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9132)" }](https://track.frentix.com/issue/OO-9132){:target="_blank"} {: #widget_table_settings}

Die Widgets "Durchführungen" und "To-do" stellen Sie über :o_icon_o_icon_customize: "Einstellungen ändern" für sich ein: Hauptkennzahl, weitere Kennzahlen und Anzahl Einträge, standardmässig 10. Die Einstellungen sind auf allen Übersichtsseiten gleich und dort einmal beschrieben: [Übersichtsseiten und Widgets: Kachel-Einstellungen ändern >](../basic_concepts/Dashboard_Concept.de.md#widget_settings)

![Das Popover Einstellungen mit der Hauptkennzahl Relevant und den wählbaren Kennzahlen, geöffnet über das Zahnrad-Symbol des Durchführungs-Widgets](assets/course_planner_widget_settings_v1_de.png){ class="shadow lightbox" title="Einstellungen des Durchführungs-Widgets" }

[Zum Seitenanfang ^](#dashboard)

---

## Übersicht anpassen [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9273)" }](https://track.frentix.com/issue/OO-9273){:target="_blank"} {: #overview_customize}

Unterhalb der Widgets steht der Button "Übersicht anpassen". Damit ordnen Sie die Kacheln neu an, blenden sie aus und holen sie zurück. Die Bedienung ist auf allen Übersichtsseiten gleich und dort einmal beschrieben: [Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md#customize)

[Zum Seitenanfang ^](#dashboard)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Import / Export >](../area_modules/Course_Planner_Import_Export/index.de.md)<br>
[Coaching - Widgets >](../area_modules/Coaching/Widgets.de.md)<br>
[Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md)

**Weiterführend**<br>
[Course Planner: Produkte >](../area_modules/Course_Planner_Products.de.md)<br>
[Course Planner: Durchführungen >](../area_modules/Course_Planner_Implementations/index.de.md)<br>
[Course Planner: Termine >](../area_modules/Course_Planner_Events.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Course Planner: Reports >](../area_modules/Course_Planner_Reports/index.de.md)

[Zum Seitenanfang ^](#dashboard)
