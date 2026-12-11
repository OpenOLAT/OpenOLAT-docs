# Durchführungen: To-dos {: #element_tab_todos}

Jedes Element im Course Planner verfügt über einen Tab "To-dos". Dort erstellen, bearbeiten und verwalten Sie Aufgaben, die diesem Element zugeordnet sind. Den Button "To-do erstellen" sehen Personen, die das Element bearbeiten dürfen.

Sie finden den Tab unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "To-dos"`<br>
Der Tab erscheint, wenn Sie die To-dos des Elements sehen dürfen.

Bei Produkten mit mehreren Ebenen bestimmen Sie mit den Umschaltern "Alle Ebenen" und "Diese Ebene" den Umfang der Liste: "Alle Ebenen" zeigt zusätzlich die To-dos aller untergeordneten Elemente, "Diese Ebene" nur die des geöffneten Elements.

Wer das Element bearbeiten darf, sieht neben dem Titel die Markierung "Neu" bei To-dos, die seit dem letzten Aufruf des Tabs "To-dos" in derselben Durchführung erstellt wurden.

![Die Umschalter Alle Ebenen und Diese Ebene, die Schnellfilter und der Button "To-do erstellen"](../assets/course_planner_todos_element_tab_v1_de.png){ class="shadow lightbox" title="Tab To-dos einer Durchführung" }

## Berechtigungen {: #todo_permissions}

* **Administrator:innen und Kursplaner:innen** erstellen, bearbeiten, duplizieren, löschen und wiederherstellen To-dos auf den Elementen der Produkte, die sie verwalten.
* **Produktbesitzer:innen** können dasselbe auf allen Elementen ihrer Produkte.
* **Elementbesitzer:innen** können dasselbe auf ihren Elementen.
* **Principals** können To-dos einsehen, aber nicht bearbeiten.
* **Zugewiesene und delegierte Personen** ändern in der persönlichen To-do-Liste den Status des To-dos, etwa mit "Starten" oder "Als erledigt markieren". Das gilt auch für Kursbesitzer:innen ohne Rolle im Course Planner, die dort selbst keinen Zugriff auf To-dos haben.

## Erstellen eines To-dos {: #create_todo}

Im Tab "To-dos" eines Elements klicken Sie auf "To-do erstellen". Der Dialog "To-do bearbeiten" öffnet sich und enthält folgende Felder:

* **Titel** (Pflichtfeld): Bezeichnet die Aufgabe.
* **Kontext**: Produkt und Element, denen das To-do zugeordnet ist. Vorbelegt ist das geöffnete Element. Bei Produkten mit mehreren Ebenen weisen Administrator:innen, Kursplaner:innen und Produktbesitzer:innen das To-do über "Ändern" einem anderen Element derselben Durchführung zu.
* **Tags**: Frei vergebbare Schlagwörter.
* **Zugewiesen**: Die Person, die für die Erledigung verantwortlich ist. Das Feld ist kein Pflichtfeld; To-dos ohne zugewiesene Person finden Sie über den Filter "Nicht zugewiesen".
* **Delegiert**: Die Ausführung kann an andere Personen delegiert werden; die Verantwortung bleibt bei der zugewiesenen Person. Dieselbe Person kann nicht gleichzeitig zugewiesen und delegiert sein.
* **Status**: Setzt den aktuellen Bearbeitungsstand (Offen, In Bearbeitung, Erledigt).
* **Priorität**: Dringend, Hoch, Mittel oder Tief.
* **Startdatum und Fälligkeitstermin**: Absolut oder [relativ zum Durchführungszeitraum](../Course_Planner_Todos.de.md#relative_date).
* **Zeitaufwand**: Geschätzter Aufwand in Wochen, Tagen und Stunden, Eingabeformat `3w 1d 6h`.
* **Beschreibung**: Ergänzende Informationen zur Aufgabe.

Zur Auswahl bei "Zugewiesen" und "Delegiert" stehen die Elementbesitzer:innen und Kursbesitzer:innen des Elements, die Produktbesitzer:innen sowie die Kursplaner:innen und Administrator:innen der Organisation des Produkts. Beim späteren Bearbeiten enthält der Dialog dieselben Felder und darunter den aufklappbaren Abschnitt "Metadaten". Er zeigt unter "Erstellt" und "Letzte Änderung" je das Datum und die Person.

Jede Person, die Sie unter "Zugewiesen" oder "Delegiert" neu eintragen, erhält die E-Mail "Neues To-do" mit einem Link auf das To-do. Tragen Sie sich selbst ein, geht keine E-Mail los. Die Regeln stehen unter [Wann OpenOlat E-Mails zu To-dos verschickt](../../basic_concepts/To_Dos_Basics.de.md#notifications).

![Die Felder eines To-dos von Titel bis Beschreibung, darunter der Kontext mit der Aktion "Ändern" und die Umschalter Absolut und Relativ](../assets/course_planner_todos_edit_v1_de.png){ class="shadow lightbox" title="Dialog To-do bearbeiten beim Erstellen eines To-dos" }

!!! tip "Weitere Aktionen"
    Über das Symbol "Weitere Aktionen" (drei Punkte) am Ende einer To-do-Zeile stehen "Bearbeiten" und "Löschen" zur Verfügung, im Tab "To-dos" eines Elements zusätzlich "Duplizieren". Mit "Duplizieren" kopieren Sie ein bestehendes To-do samt seinen Eigenschaften. Bei einem gelöschten To-do erscheint "Wiederherstellen". Diese Aktionen setzen Bearbeitungsrechte voraus.

### Übersicht der To-do-Status {: #todo_status}

| Status | Bedeutung |
|---|---|
| Offen | Die Aufgabe ist erstellt, aber noch nicht begonnen. |
| In Bearbeitung | Die Arbeit an der Aufgabe hat begonnen. |
| Erledigt | Die Aufgabe ist abgeschlossen. |
| Gelöscht | Das To-do ist gelöscht, nur noch im Filter "Gelöscht" sichtbar und lässt sich dort wiederherstellen. |

## Schnellaktionen im Detailbereich [:octicons-tag-16:{ title="ab Release 21.0 (OO-9563)" }](https://track.frentix.com/issue/OO-9563){:target="_blank"} {: #quick_actions}

Über das Pluszeichen am Zeilenanfang klappen Sie den Detailbereich eines To-dos auf. Er zeigt Titel, Status und Priorität, wer das To-do zuletzt aktualisiert hat, die Tags und die Beschreibung, Startdatum, Fälligkeitstermin, Fälligkeit und Zeitaufwand sowie die zugewiesenen und die delegierten Personen mit ihren Kontaktmöglichkeiten. Sind Startdatum und Fälligkeitstermin gesetzt, erscheint zusätzlich ein Fortschrittsbalken.

Rechts oben im Detailbereich stehen die Schnellaktionen, abhängig vom Status des To-dos:

* **Starten** setzt den Status auf "In Bearbeitung". Die Aktion erscheint nur beim Status "Offen".
* **Als erledigt markieren** schliesst die Aufgabe ab. Die Aktion erscheint bei den Status "Offen" und "In Bearbeitung".
* **Bearbeiten** öffnet den Dialog mit allen Feldern. Diese Aktion steht in jedem Status zur Verfügung.

Bei einem erledigten To-do bleibt deshalb nur "Bearbeiten" sichtbar.

In den Tabellen des Course Planners erscheinen die Schnellaktionen für die Rollen, die das Element bearbeiten dürfen (siehe [Berechtigungen](#todo_permissions)). In der persönlichen To-do-Liste erscheinen sie für die zugewiesene und die delegierte Person; im Dialog lässt sich dort nur der Status ändern.

![Ein aufgeklapptes, erledigtes To-do mit letzter Aktualisierung, Tags, Terminen, Fortschrittsbalken, zugewiesenen Personen und der Aktion "Bearbeiten"](../assets/course_planner_todos_details_v1_de.png){ class="shadow lightbox" title="Aufgeklappter Detailbereich im Tab To-dos" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: To-dos >](../Course_Planner_Todos.de.md)<br>
[To-dos: Grundlagen >](../../basic_concepts/To_Dos_Basics.de.md)

**Weiterführend**<br>
[Course Planner: Durchführungen >](index.de.md)

[Zum Seitenanfang ^](#element_tab_todos)
