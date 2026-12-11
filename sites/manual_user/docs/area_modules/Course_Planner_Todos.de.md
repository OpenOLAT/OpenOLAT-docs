# Course Planner: To-dos [:octicons-tag-16:{ title="ab Release 21.0 (OO-9417)" }](https://track.frentix.com/issue/OO-9417){:target="_blank"} {: #course_planner_todos}

Im Course Planner gehört jede Aufgabe (To-do) zu einem Element, etwa zu einer Durchführung oder zu einem ihrer untergeordneten Elemente. Sie erstellen To-dos im Tab "To-dos" eines Elements oder per Sammelaktion für mehrere Durchführungen zugleich. Die zentrale Übersicht und der Tab "To-dos" eines Produkts fassen die To-dos zusammen, ohne dass Sie einzelne Elemente öffnen müssen. Das To-do-Widget zeigt offene und überfällige To-dos auf einen Blick.

Die To-dos im Course Planner sehen Administrator:innen, Kursplaner:innen, Produktbesitzer:innen, Elementbesitzer:innen und Principals. Was welche Rolle damit tun darf, steht unter [Berechtigungen](Course_Planner_Implementations/Todos.de.md#todo_permissions).

![Der Button To-dos in der Gruppe Steuerung führt zur Liste aller To-dos, das hervorgehobene To-do-Widget zeigt mit Meine To-dos, Offen und Überfällig, was zuerst zu erledigen ist](assets/course_planner_todos_entry_v3_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }


[Zum Seitenanfang ^](#course_planner_todos)

---


## To-do-Widget [:octicons-tag-16:{ title="ab Release 21.0 (OO-9422)" }](https://track.frentix.com/issue/OO-9422){:target="_blank"} {: #todo_widget}

Das To-do-Widget zeigt auf einen Blick, welche Aufgaben Ihre unmittelbare Aufmerksamkeit erfordern. Es steht auf der Einstiegsseite des Course Planners unterhalb der Navigation. Dasselbe Widget finden Sie im Tab "Übersicht" eines Produkts und eines Elements. Dort zeigt es nur die To-dos dieses Produkts beziehungsweise dieses Elements.

Über der Tabelle stehen standardmässig drei Kennzahlen als Karten:

* **Meine To-dos**: To-dos mit Status "Offen" oder "In Bearbeitung", bei denen Sie zugewiesen oder delegiert sind.
* **Offen**: To-dos mit Status "Offen".
* **Überfällig**: To-dos mit Status "Offen" oder "In Bearbeitung", deren Fälligkeitstermin überschritten ist.

Ein Klick auf eine Karte öffnet die To-do-Liste mit dem passenden Filter.

Die erste Karte ist die Hauptkennzahl, standardmässig "Meine To-dos". Sie bestimmt, welche To-dos die Tabelle darunter auflistet. Standardmässig zeigt die Tabelle 10 To-dos; passen nicht alle Zeilen in die Kachel, scrollen Sie in der Tabelle. Die Spalten sind Titel, Priorität, Fälligkeitstermin und Fälligkeit; überschrittene Termine erscheinen in Rot. Ein Klick auf den Titel öffnet das To-do. Mit dem Kreis vor dem Titel markieren Sie ein To-do direkt im Widget als erledigt. Der Kreis lässt sich anklicken, wenn Sie das To-do bearbeiten dürfen.

Unter der Tabelle steht zum Beispiel "10 von 14 – Meine To-dos": das Widget zeigt 10 der 14 To-dos der Hauptkennzahl. Gibt es unter der Hauptkennzahl keine To-dos, steht dort: Keine To-dos unter "Meine To-dos", mit dem Hinweis, dass Sie die Hauptkennzahl in den Einstellungen festlegen. Bei "Meine To-dos" heisst das: Ihnen ist kein To-do mit Status "Offen" oder "In Bearbeitung" zugewiesen oder delegiert. Wollen Sie etwa alle offenen To-dos sehen, wählen Sie "Offen" als Hauptkennzahl. Der Button "Alle anzeigen" öffnet die To-do-Liste mit dem Filter "Alle". [:octicons-tag-16:{ title="ab Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

Hauptkennzahl, weitere Kennzahlen und Anzahl Einträge, 5 bis 15, stellen Sie über das Zahnrad :o_icon_o_icon_customize: "Einstellungen ändern" ein. Die Einstellungen gelten nur für Sie, bei einer anderen Person kann dasselbe Widget mehr oder weniger Einträge zeigen. Wie Karten, Hauptkennzahl und Einstellungen zusammenspielen, beschreibt [Übersichtsseiten und Widgets](../basic_concepts/Dashboard_Concept.de.md#key_figures), die Einstellungen selbst [Kachel-Einstellungen ändern](../basic_concepts/Dashboard_Concept.de.md#widget_settings).

Das Widget zeigt die To-dos des Course Planners. Alle Ihre To-dos, gleich woher sie stammen, finden Sie dagegen im persönlichen Werkzeug [To-dos](../personal_menu/To-Dos.de.md). Es führt persönliche To-dos, To-dos aus Kursen und aus dem Kursbaustein Aufgabe, aus Durchführungen des Course Planners, aus Projekten und aus dem Qualitätsmanagement in einer Liste zusammen. Aufgeführt sind die To-dos, bei denen Sie zugewiesen oder delegiert sind. Bei To-dos des Course Planners ändern Sie dort nur den Status; alle übrigen Angaben bearbeiten Sie im Course Planner.

!!! note "Übersicht anpassen"
    Wie jedes Widget einer Übersichtsseite lässt sich das To-do-Widget über "Übersicht anpassen" ein- und ausblenden.


[Zum Seitenanfang ^](#course_planner_todos)

---


## Zentrale To-do-Übersicht [:octicons-tag-16:{ title="ab Release 21.0 (OO-9418)" }](https://track.frentix.com/issue/OO-9418){:target="_blank"} {: #central_overview}

Die zentrale To-do-Übersicht fasst die To-dos aller Produkte und Elemente, auf die Sie im Course Planner Zugriff haben, in einer Tabelle zusammen. Sie öffnen sie auf der Einstiegsseite des Course Planners über den Button "To-dos" in der Gruppe "Steuerung":<br>
`Course Planner > To-dos`

In der Übersicht bearbeiten, löschen und wiederherstellen Sie To-dos. Neue To-dos erstellen Sie auf einem Element (siehe [Durchführungen: To-dos](Course_Planner_Implementations/Todos.de.md#element_tab_todos)) oder für mehrere Durchführungen zugleich (siehe [To-dos direkt für mehrere Durchführungen erstellen](#bulk_create)).

Dieselbe Tabelle für ein einzelnes Produkt zeigt der Tab "To-dos" des Produkts. Dort ist die Spalte "Produkt" standardmässig ausgeblendet.

![Alle To-dos mit den Spalten Produkt und Element, den Schnellfiltern von Alle bis Gelöscht und den Fälligkeiten](assets/course_planner_todos_overview_v1_de.png){ class="shadow lightbox" title="Seite To-dos im Course Planner" }


### Vordefinierte Filter {: #predefined_filters}

Mit den Schnellfiltern grenzen Sie die Ansicht thematisch ein:

| Filter | Zeigt |
|---|---|
| Alle | Alle To-dos ausser den gelöschten |
| Meine To-dos | To-dos, bei denen Sie zugewiesen oder delegiert sind, voreingestellt auf die Status "Offen" und "In Bearbeitung" |
| Offen | To-dos mit Status "Offen" |
| Überfällig | To-dos, deren Fälligkeitstermin überschritten ist |
| Nicht zugewiesen | To-dos ohne zugewiesene Person |
| Erledigte | To-dos mit Status "Erledigt" |
| Gelöscht | Gelöschte To-dos |


### Tabellenspalten {: #table_columns}

Über das Zahnrad-Symbol wählen Sie, welche Spalten angezeigt werden. Standardmässig eingeblendet:

* **Titel**
* **Produkt** (das Kennzeichen des zugehörigen Produkts)
* **Element** (das zugehörige Element mit seinem Kennzeichen)
* **Priorität**
* **Fälligkeitstermin** (das gesetzte Datum)
* **Fälligkeit** (der Abstand zum heutigen Tag, überfällige Einträge in Rot)
* **Status**
* **Zugewiesen**
* **Delegiert**
* **Tags**

Optional einblendbar: Zeitaufwand, Startdatum, Datum Erledigung, Erstellungsdatum, Erstellt von, Letzte Änderung, Gelöscht am, Gelöscht von.


### Sammelaktion "Löschen" {: #bulk_actions}

Aktivieren Sie die Checkbox in der ersten Spalte, um einzelne To-dos zu markieren, oder wählen Sie über die Checkbox im Tabellenkopf alle To-dos der aktuellen Ansicht auf einmal aus. Sobald mindestens ein To-do markiert ist, erscheint oberhalb der Tabelle die Sammelaktion "Löschen".

Nach einer Sicherheitsabfrage löscht OpenOlat die markierten To-dos, die Sie bearbeiten dürfen. Gelöschte To-dos sind nicht endgültig entfernt: Sie erhalten den Status "Gelöscht" und bleiben über den Filter "Gelöscht" einsehbar. In der Ansicht "Gelöscht" steht die Sammelaktion selbst nicht zur Verfügung. Ein gelöschtes To-do holen Sie dort über "Weitere Aktionen" mit "Wiederherstellen" zurück.


[Zum Seitenanfang ^](#course_planner_todos)

---


## To-dos direkt für mehrere Durchführungen erstellen [:octicons-tag-16:{ title="ab Release 21.0 (OO-9539)" }](https://track.frentix.com/issue/OO-9539){:target="_blank"} {: #bulk_create}

In der Durchführungsübersicht, im Tab "Durchführungen" eines Produkts und im Tab "Struktur" eines Elements erstellen Sie über eine Sammelaktion dasselbe To-do für mehrere Durchführungen oder Elemente zugleich. OpenOlat legt für jede gewählte Zeile ein eigenes To-do an.

1. Wählen Sie in der Tabelle die gewünschten Durchführungen aus (Checkbox in der ersten Spalte).
2. Klicken Sie oberhalb der Tabelle auf "To-dos erstellen". Der Button erscheint, wenn Sie für mindestens eine Zeile der Tabelle To-dos verwalten dürfen. Gewählte Zeilen ohne dieses Recht übergeht die Aktion.
3. Füllen Sie den Dialog "To-dos erstellen" aus. Ein Feld "Kontext" enthält er nicht: Produkt und Element ergeben sich aus den gewählten Zeilen.

"Zugewiesen" und "Delegiert" sind Auswahlfelder. Der Pfeil :o_icon_o_icon_caret: am rechten Rand kennzeichnet sie; ein Klick auf das Feld öffnet die Liste der wählbaren Personen. Der Button "Durchsuchen" :o_icon_o_icon_browse: daneben öffnet die Benutzersuche und hilft, wenn die Liste lang ist.

Jede Person, die Sie unter "Zugewiesen" oder "Delegiert" eintragen, erhält für diese Aktion eine einzige E-Mail "Neue To-dos" mit allen neu erstellten To-dos, je mit Link; Sie selbst erhalten keine. Ist nur eine Zeile gewählt, kommt die E-Mail "Neues To-do". Die Regeln stehen unter [Wann OpenOlat E-Mails zu To-dos verschickt](../basic_concepts/To_Dos_Basics.de.md#notifications). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9731)" }](https://track.frentix.com/issue/OO-9731){:target="_blank"}

Die übrigen Felder des Dialogs sind unter [Erstellen eines To-dos](Course_Planner_Implementations/Todos.de.md#create_todo) beschrieben. Ein relatives Datum berechnet OpenOlat für jede gewählte Durchführung aus deren eigenem Durchführungszeitraum. Der Dialog zeigt deshalb kein berechnetes Datum an.

![Zwei ausgewählte Durchführungen, der Button "To-dos erstellen" über der Tabelle und der Dialog ohne Feld Kontext](assets/course_planner_todos_bulk_create_v1_de.png){ class="shadow lightbox" title="Dialog To-dos erstellen in der Durchführungsübersicht" }

!!! info "Wichtig"
    Die Auswahlfelder "Zugewiesen" und "Delegiert" zeigen nur Personen, die in allen gewählten Durchführungen Elementbesitzer:in oder Kursbesitzer:in sind. Dazu kommen die Produktbesitzer:innen sowie die Kursplaner:innen und Administrator:innen der Organisation des Produkts.


[Zum Seitenanfang ^](#course_planner_todos)

---


## To-dos auf einem Element {: #element_todos}

Jedes Element im Course Planner hat einen Tab "To-dos", sobald Sie die To-dos des Elements sehen dürfen. Dort erstellen, bearbeiten und verwalten Sie die Aufgaben, die diesem Element zugeordnet sind. Wer was darf, welche Felder ein To-do hat, welche Status es durchläuft und welche Schnellaktionen der Detailbereich bietet, beschreibt die Seite zum Tab:<br>
[Durchführungen: To-dos >](Course_Planner_Implementations/Todos.de.md#element_tab_todos)


[Zum Seitenanfang ^](#course_planner_todos)

---


## Relative Datumsangaben [:octicons-tag-16:{ title="ab Release 21.0 (OO-9425)" }](https://track.frentix.com/issue/OO-9425){:target="_blank"} {: #relative_date}

Beim Erstellen oder Bearbeiten eines To-dos im Course Planner legen Sie "Startdatum" und "Fälligkeitstermin" entweder absolut als festes Kalenderdatum oder relativ fest. Ein relatives Datum bezieht sich auf den Durchführungszeitraum des Elements, dem das To-do zugeordnet ist.


### Relative Datumsangabe konfigurieren {: #configure_relative_date}

Schalten Sie beim "Startdatum" oder beim "Fälligkeitstermin" von "Absolut" auf "Relativ" um. Über "Regel festlegen" öffnen Sie ein kleines Fenster und bestimmen dort:

* **Bezugsdatum**: "Beginn des Durchführungszeitraums" oder "Ende des Durchführungszeitraums".
* **Mit Versatz** (optional): Aktivieren Sie diesen Schalter, um einen Abstand zum Bezugsdatum anzugeben. Ohne Versatz gilt das Bezugsdatum selbst.
  * **Versatz**: Anzahl, "vor" oder "nach" dem Bezugsdatum und die Einheit Tage, Wochen, Monate oder Jahre.

Mit "Übernehmen" speichern Sie die Regel, mit "Entfernen" verwerfen Sie sie.

Ist "Mit Versatz" eingeschaltet, zeigt das Fenster unter "Berechnetes Datum" das resultierende Datum. Hat das Element kein Bezugsdatum, steht bei der Option der Hinweis "Kein Datum". Ändert sich der Durchführungszeitraum nachträglich, passen sich Startdatum und Fälligkeitstermin automatisch an. Weisen Sie das To-do über "Ändern" einem anderen Element zu, gilt die Regel für dessen Durchführungszeitraum.

![Der Umschalter "Relativ" bei Startdatum und Fälligkeitstermin und das Fenster von "Regel festlegen" mit Bezugsdatum, Versatz vor oder nach und den Einheiten](assets/course_planner_todos_relative_date_v1_de.png){ class="shadow lightbox" title="Dialog To-dos erstellen" }

!!! info "Wichtig"
    Bei To-dos gibt es relative Datumsangaben nur im Course Planner. Persönliche To-dos und To-dos aus Projekten, aus Kursen, aus dem Kursbaustein Aufgabe und aus dem Qualitätsmanagement haben feste Kalenderdaten. Ein To-do des Course Planners behält seine Regel auch in der persönlichen To-do-Liste. Andere Funktionen arbeiten unabhängig von To-dos mit eigenen relativen Fristen, etwa die [Erinnerungen](../learningresources/Course_Reminders.de.md) im Kurs.


[Zum Seitenanfang ^](#course_planner_todos)

---


## Weiterführende Informationen {: #further_information}

[Course Planner: Übersicht >](Course_Planner/index.de.md)<br>
[Course Planner: Durchführungen >](Course_Planner_Implementations/index.de.md)<br>
[Durchführungen: To-dos >](Course_Planner_Implementations/Todos.de.md)<br>
[Persönliche Werkzeuge: To-dos >](../personal_menu/To-Dos.de.md)<br>
[To-dos: Grundlagen >](../basic_concepts/To_Dos_Basics.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md)<br>
[Erinnerungen >](../learningresources/Course_Reminders.de.md)

[Zum Seitenanfang ^](#course_planner_todos)
