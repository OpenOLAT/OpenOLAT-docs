# Course Planner: Übersicht [:octicons-tag-16:{ title="ab Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #course_planner}

Wozu jeder Button der Einstiegsseite dient und wo er beschrieben ist, zeigt der Abschnitt [Navigation der Einstiegsseite](#start_page).


## Steckbrief

Name | Course Planner
---------|----------
Verfügbar seit | Release 13.0 (2018)
Umbau | Release 20.0: neues Modul Course Planner (OO-7834)<br>Release 21.2: Einstiegsseite mit Navigation in Gruppen (OO-10039)


## Navigation der Einstiegsseite [:octicons-tag-16:{ title="ab Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039){:target="_blank"} {: #start_page}

Öffnen Sie den Course Planner, zeigt Ihnen seine Einstiegsseite auf einen Blick, wohin Sie für Ihre Planungsarbeit wechseln. Oben steht neben dem Titel das Suchfeld "Was möchten Sie planen?". Darunter ordnet die Navigation die Buttons in die drei Gruppen "Produkte & Durchführungen", "Steuerung" und "Akkreditierung". In der erweiterten Darstellung steht unter jedem Button ein kurzer Satz, der sagt, was dahinter liegt. Unter der Navigation folgen Widgets, etwa zu Durchführungen, Terminen und To-dos.

![Die Einstiegsseite des Course Planners mit den Gruppen Produkte & Durchführungen, Steuerung und Akkreditierung, darunter die Widgets Durchführungen, Termine und To-do](../assets/course_planner_overview_v6_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }

Bis Release 21.1 standen die Buttons in den Bereichen "Produkte", "Produktivität" und "Tools". Die Buttons aus "Produkte" finden Sie in der Gruppe "Produkte & Durchführungen", "To-dos" und "Reports" aus "Produktivität" in der Gruppe "Steuerung". Aus "Tools" steht der Button "Räume", der "Raumverwaltung" hiess, ebenfalls in der Gruppe "Steuerung". Die Zertifikatsprogramme aus "Tools" stehen in der Gruppe "Akkreditierung".

Auf der Einstiegsseite sehen Sie die Buttons, die zu Ihren Rollen und zu den eingeschalteten Modulen passen. Gruppen ohne einen dieser Buttons sehen Sie nicht. Deshalb sieht die Einstiegsseite bei Kolleg:innen mit anderen Rollen anders aus, ebenso wenn jemand die Darstellung reduziert oder die Widgets angepasst hat. Die Tabellen unten nennen alle Buttons in der Reihenfolge der Oberfläche, je mit einem Satz, wozu er dient, und, wo vorhanden, dem Link zu seiner Beschreibung.

**Produkte & Durchführungen: die Bildungsangebote, ihre Durchführungen, Termine und Personen**

| Button | Wozu |
|---|---|
| [Produkte](../Course_Planner_Products.de.md) | Bildungsprodukte anlegen und verwalten. Ein Produkt ist ein Lernangebot, das Sie in einer oder mehreren Durchführungen anbieten. |
| [Durchführungen](../Course_Planner_Implementations/index.de.md) | Die Durchführungen aller Produkte anlegen und verwalten. Jede Durchführung findet zu einer eigenen Zeit und mit eigenen Teilnehmer:innen statt. |
| [Termine](../Course_Planner_Events.de.md) | Die Termine Ihrer Durchführungen sehen und planen, zum Beispiel die Kurstage eines Moduls. |
| [Personen](../Course_Planner_People.de.md) [:octicons-tag-16:{ title="ab Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} | Alle Personen, die in den Durchführungen Ihrer Produkte eine Rolle haben, an einem Ort, mit ihren Durchführungen, Buchungen und ausstehenden Mitgliedschaften. |

**Steuerung: die Werkzeuge, mit denen Sie die Planung verfolgen**

| Button | Wozu |
|---|---|
| [To-dos](../Course_Planner_Todos.de.md) | Die To-dos aller Elemente an einem Ort verfolgen, etwa die Ihnen zugewiesenen und die überfälligen. |
| [Räume](../Course_Planner_Rooms.de.md) | Die Raumplanung und die Räume Ihrer Organisation lesen, etwa welche Räume für Termine gebucht sind und wo sich Buchungen überschneiden. Räume und Gebäude pflegen Systemadministrator:innen in der System-Administration unter `Administration > Module > Räume`. |
| [Reports](../Course_Planner_Reports/index.de.md) | Aus Vorlagen Excel-Reports zu den Buchungsaufträgen Ihrer Produkte und Durchführungen erzeugen. |

**Akkreditierung: die Programme, die zu einem Zertifikat führen**

| Button | Wozu |
|---|---|
| [Zertifikatsprogramme](../Course_Planner_Certification_Programs.de.md) | Ein Zertifikat für den Besuch einer Durchführung oder mehrerer Kurse vergeben und die Rezertifizierung der Mitglieder verwalten. |

Die meisten Buttons hängen an einer Rolle, manche zusätzlich an einem Modul, das ein:e Systemadministrator:in eingeschaltet hat. Die Einstiegsseite zeigt einen Button, wenn seine Bedingung erfüllt ist:

* **Produkte** und **Durchführungen**: Sie sind Kursplaner:in, Administrator:in, Principal, Produktbesitzer:in oder Elementbesitzer:in.
* **Termine**: Das Modul Termine und Absenzen ist eingeschaltet, und Sie haben eine der Rollen für Produkte und Durchführungen.
* **Personen** und **Reports**: Sie sind Kursplaner:in, Administrator:in, Principal oder Produktbesitzer:in.
* **Räume**: Das Modul Räume ist eingeschaltet, und Sie sind Kursplaner:in oder Administrator:in.
* **Zertifikatsprogramme**: Sie sind Kursplaner:in, Administrator:in, Principal oder Zertifikatsprogrammbesitzer:in.

Den Button "To-dos" zeigt die Einstiegsseite immer, ohne Bedingung. Was die einzelnen Rollen im Course Planner dürfen, beschreibt der Abschnitt [Rollen und Rechte im Course Planner](#roles_rights).

Die folgenden zwei Funktionen stehen ausserhalb der Navigation.

**Weitere Funktionen der Einstiegsseite**

| Funktion | Wozu |
|---|---|
| [Suche und Dashboard](../Course_Planner_Dashboard.de.md) | Durchführungen, Kurse und Termine suchen und die Widgets unter der Navigation nach Ihren Bedürfnissen anpassen. |
| [Importieren](../Course_Planner_Import_Export/index.de.md) | Produkte, Durchführungen, Benutzer:innen und Mitgliedschaften aus einer Excel-Datei einlesen, über den Eintrag "Importieren" im Mehr-Menü (⋮) oben rechts. Das Mehr-Menü sehen Kursplaner:innen und Administrator:innen. Den Export starten Sie in den Listen "Produkte", "Durchführungen" und "Termine". |

### Darstellung erweitern oder reduzieren {: #start_page_display}

Die Sätze unter den Buttons helfen, solange Sie die Einstiegsseite kennenlernen. Kennen Sie die Buttons, reduzieren Sie die Navigation auf eine kompakte Liste mit Symbol und Titel; die Gruppenüberschriften bleiben. Die Widgets rücken dann weiter nach oben.<br>
Der Button "Reduzieren" am unteren Rand der Navigation wechselt in die kompakte Darstellung, der Button "Erweitern" holt die Sätze zurück. OpenOlat merkt sich Ihre Wahl für diese Einstiegsseite, auch für die nächste Anmeldung und auf anderen Geräten. Die Einstiegsseite des Coachings merkt sich ihre Darstellung getrennt davon.

![Markierte Navigation in reduzierter Darstellung: Buttons nur mit Symbol und Titel, darunter der Button Erweitern, gleich danach die Widgets](../assets/course_planner_overview_collapsed_v1_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners, reduzierte Darstellung · 2026.12.10" }

Auf einem schmalen Bildschirm, etwa auf dem Handy, steht an der Stelle der Navigation der Button "Menü". Er klappt die Buttons als Liste auf, ohne Gruppentitel und ohne Sätze, unabhängig von der gewählten Darstellung.

[Zum Seitenanfang ^](#course_planner)

---


## Wann sich der Course Planner lohnt {: #purpose}

Der Course Planner ist ein Modul für das Kursmanagement. Ziel ist es, automatisiert und effizient vom Angebot ausgehend Kurse zu erstellen und durchzuführen.

Mit dem Course Planner kann die Planungsarbeit von der Inhaltserstellung (im Autorenbereich) getrennt werden.

Sie können natürlich auch ohne Course Planner OpenOlat-Kurse erstellen. Mit dem Course Planner steht Ihnen jedoch ein Werkzeug zur Verfügung, das die organisatorischen Aufgaben zusammenführt.


| ohne Course Planner              | mit Course Planner                                        |
| -------------------------------- | --------------------------------------------------------- |
| nur eigenständige einzelne Kurse | einzelne oder mehrere Kurse mit mehreren Durchführungen   |
| alles wird einzeln in den  Kursen administriert und verwaltet | zentrale Administration |
|                                  | funktionale Trennung zwischen Administration und Inhalt   |
|                                  | zentrale Planung mehrerer Kurse                           |
|                                  | zentrale Mitgliederverwaltung mehrerer Kurse              |
|                                  | zentrale Ausschreibung mehrerer Kurse                     |
|                                  | zentrale Steuerung und Verwaltung mehrerer Kurse          |


Mit dem Course Planner planen Sie:

* Einzelkurse
* Course Bundles
* strukturierte Bildungsgänge/Produkte

[Zum Seitenanfang ^](#course_planner)

---


## Planungsaufgaben {: #planning}


Die Planungsaufgaben umfassen:

- verschiedene Angebotstypen erstellen (z.B. kostenpflichtig / nicht kostenpflichtig)
- mehrere Kursdurchführungen mit jeweils eigenem Zeitfenster planen
- Angebote im Katalog platzieren
- Platzkontingente in den Kursen definieren
- automatische Kurserstellung aus Template vorbereiten
- automatisierte Statusänderungen im Kurs einrichten


[Zum Seitenanfang ^](#course_planner)

---


## Planung für Einzelkurse {: #planning_single_courses}

Mit dem Course Planner können für einen Kurs mehrere Durchführungen erstellt und im Katalog angeboten werden.

Diese administrative Planungsarbeit kann von einem/einer Kursplaner:in auch schon gemacht werden, wenn der Kurs noch nicht erstellt wurde oder noch nicht in endgültiger Version vorliegt.

![Drei Durchführungen eines Produkts, jede mit eigenem Angebot im Katalog, eigenem Termin und dem gemeinsamen Kurs A](../assets/course_planner_planning_single_course1_v2_de.png){ class="shadow lightbox" title="Planung für Einzelkurse" }

Unabhängig von diesen administrativen Aufgaben (durchgeführt von einem/einer Kursplaner:in) kann ein Kurs von Autor:innen als Template erstellt und dann in alle Durchführungen eingebunden werden. 

Die Instanziierung der Kurse kann auch automatisch auf einen bestimmbaren Termin vorgenommen werden.

![Der Template-Kurs A aus der Content-Erstellung wird in jede der drei Durchführungen instanziiert](../assets/course_planner_planning_single_course2_v2_de.png){ class="shadow lightbox" title="Planung für Einzelkurse" }

Die Mitglieder können z.B. direkt durch Selbstbuchung eines Angebots im Katalog zu den einzelnen Durchführungen hinzugefügt werden.

!!! info "Beachten Sie:"

    Kursmitglied im Template-Kurs sind dann lediglich noch die Kurs-Besitzer:innen mit Autor:innen-Rolle.

![Buchungen aus den Katalogangeboten machen die Buchenden zu Mitgliedern der jeweiligen Durchführung, nicht des Template-Kurses](../assets/course_planner_planning_single_course3_v2_de.png){ class="shadow lightbox" title="Planung für Einzelkurse" }


[Zum Seitenanfang ^](#course_planner)

---


## Planung für Course Bundles {: #planning_course_bundles}

So wie für einen Einzelkurs mehrere Durchführungen erstellt werden können, können auch für ein ganzes Kurspaket (Course Bundle) Durchführungen erstellt und im Katalog angeboten werden.

Wenn gewünscht, kann in den einzelnen Durchführungen die Zusammenstellung der Kurse/Lernressourcen auch modifiziert werden und abweichend von der Standarddurchführung ("Kopiervorlage") zusammengesetzt sein.

![Drei Durchführungen mit je mehreren Kursen aus der Content-Erstellung, in Durchführung 2 mit dem abweichenden Kurs 1](../assets/course_planner_planning_course_bundles_v1_de.png){ class="shadow lightbox" title="Planung für Course Bundles" }

[Zum Seitenanfang ^](#course_planner)

---


## Planung für strukturierte Bildungsgänge {: #planning_structured_product}

Strukturierte Produkte/Bildungsgänge weisen gegenüber Course Bundles zusätzlich eine Gliederung in Baumstruktur auf. Sie enthalten Strukturelemente. 

Auch wenn Teilnehmer:innen ein Bildungsprodukt absolvieren sollen, werden sie zu Mitgliedern einer bestimmten Durchführung gemacht. (Nicht zu Mitgliedern einzelner Kurse oder zu Mitgliedern der Bildungsprodukt-Vorlage.) 

![Eine Durchführung mit Strukturelementen in Baumstruktur, deren Unterelemente je einen Kurs beinhalten](../assets/course_planner_planning_structured_product1_v1_de.png){ class="shadow lightbox" title="Strukturiertes Produkt" }

Ausserdem kann auch eine Abrechnung für die Durchführung eingerichtet werden.

![Mitgliedschaft in der Durchführung einzeln über die Katalogbuchung mit Abrechnung oder als ganze Gruppe](../assets/course_planner_planning_structured_product2_v1_de.png){ class="shadow lightbox" title="Strukturiertes Produkt" }


[Zum Seitenanfang ^](#course_planner)

---


## Wer kann den Course Planner nutzen? [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-8916)" }](https://track.frentix.com/issue/OO-8916){:target="_blank"} {: #users}

Nach der Aktivierung des Course Planners durch einen/eine Systemadministrator:in steht er allen Benutzer:innen mit der Rolle "Kursplaner:in" zur Verfügung. (Bei Verwendung von Organisationseinheiten, kann die Rolle Kursplaner:innen auch auf bestimmte Organisationseinheiten beschränkt sein.) 

Administrator:innen und Principals haben ebenfalls Zugriff. (Auch diese Rollen sind evtl. auf Organisationseinheiten beschränkt.)

Principals haben dabei ausschliesslich lesenden Zugriff auf den gesamten Course Planner: Aktionen wie "Status ändern", "Entfernen" oder "Instanziieren" stehen ihnen nicht zur Verfügung. Öffnen Principals einen Kurs direkt aus dem Course Planner heraus, gilt dieselbe Leserechte-Beschränkung auch für die Kursansicht.

!!! info "Hinweis für die Einschränkung als Principal"
    Die Lese-Einschränkung ist dann aktiv, wenn der Principal auch nur diese Rolle ausübt. Es kann Querverbindungen geben, wenn ein User z.B. mehrere Rollen in einem Produkt hat. Dann kann dieser User aktiv werden, wo es die Rolle entsprechend zulässt. z.B. in einem To-do welches "ihm" zugewiesen ist.

Begrenzt auf ein bestimmtes Produkt können die Produktbesitzer:innen und Elementbesitzer:innen im Rahmen ihres Zuständigkeitsbereichs zugreifen.

!!! info "Weitere OpenOlat Rollen"
    Autor:innen und Lernressourcenverwalter:innen haben keinen Zugriff auf den Course Planner. Ihre Rolle, Rechte und Aufgaben fokussieren auf die Content-Erstellung, weniger auf die Planung, Terminierung und Administration von Kursen und Durchführungen.

[Zum Seitenanfang ^](#course_planner)

---


## Rollen und Rechte im Course Planner {: #roles_rights}

Der Zugriff im Course Planner richtet sich nach drei Verantwortungsbereichen:

* **fachlich-strukturelle Verantwortung**: Aufbau und Pflege von Produkten, Durchführungen und Elementen
* **administrative Verantwortung**: Verwaltung der Mitglieder, zum Beispiel durch ein Sekretariat
* **inhaltliche Verantwortung**: Inhalte, Termine und Aufgaben der einzelnen Elemente

Je nach Rolle ist einer, sind zwei oder alle drei Bereiche abgedeckt:

* **Kursplaner:in** (Organisationsrolle): deckt alle drei Bereiche ab und hat uneingeschränkten Zugriff auf alle Produkte und Zertifikatsprogramme der eigenen Organisation.
* **Administrator:in**: hat im Course Planner dieselben Rechte wie eine Kursplaner:in.
* **Produktbesitzer:in**: übernimmt dieselben Aufgaben wie eine Kursplaner:in, jedoch beschränkt auf die Produkte, bei denen sie als Produktbesitzer:in eingetragen ist (unabhängig von der Organisation).
* **Elementbesitzer:in**: trägt die inhaltliche Verantwortung für die eigenen Elemente (unabhängig von der Organisation). Sie hat vollen Zugriff auf die Inhalte und Termine des eigenen Elements, kann Mitglieder und Einstellungen jedoch nur lesen und die Struktur nicht verändern.
* **Principal**: hat ausschliesslich lesenden Zugriff auf den gesamten Course Planner (siehe Abschnitt oben).

Zusätzlich haben Besitzer:innen von Zertifikatsprogrammen Zugang zum Course Planner.

### Rechte-Matrix {: #rights_matrix}

Die folgende Übersicht zeigt, welche Aktionen die einzelnen Rollen auf den Objekten des Course Planners ausführen können.

Legende: :material-check: Zugang beziehungsweise Aktion verfügbar · :material-cancel: kein Zugriff · die übrigen Angaben nennen die jeweils verfügbaren Aktionen.

|  | Administrator:in | Kursplaner:in | Produktbesitzer:in | Principal | Elementbesitzer:in | Kursbesitzer:in | Klassenlehrer:in | Betreuer:in | Teilnehmer:in |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Zugang zum Course Planner | :material-check: | :material-check: | :material-check: | :material-check: | :material-check: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Produkt (aktiv) | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Lesen, Bearbeiten | Lesen | Lesen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Produkt (gelöscht) | Lesen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Durchführung | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Lesen | Lesen (nur die Durchführung des eigenen Elements) | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Element | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Lesen | Lesen, Bearbeiten | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Termin | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Lesen | Erstellen, Lesen, Bearbeiten, Löschen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Template | Hinzufügen, Lesen, Instanziieren, Entfernen | Hinzufügen, Lesen, Instanziieren, Entfernen | Hinzufügen, Lesen, Instanziieren, Entfernen | Lesen | Hinzufügen, Lesen, Instanziieren, Entfernen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| Kurs | Hinzufügen, Lesen, Entfernen | Hinzufügen, Lesen, Entfernen | Hinzufügen, Lesen, Entfernen | Lesen | Hinzufügen, Lesen, Entfernen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| To-do | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Erstellen, Lesen, Bearbeiten, Löschen | Lesen | Erstellen, Lesen, Bearbeiten, Löschen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| To-do (zugewiesen oder delegiert) | :material-check: | :material-check: | :material-check: | :material-cancel: | :material-check: | :material-check: | :material-cancel: | :material-cancel: | :material-cancel: |
| Räume [:octicons-tag-16:{ title="ab Release 21.0.3 (OO-9721)" }](https://track.frentix.com/issue/OO-9721){:target="_blank"} | Lesen | Lesen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |
| [Personen](../Course_Planner_People.de.md) [:octicons-tag-16:{ title="ab Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} | Lesen | Lesen | Lesen | Lesen | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: | :material-cancel: |

!!! info "Kurs- und Gruppenrollen im Course Planner"
    Kursbesitzer:in, Klassenlehrer:in, Betreuer:in und Teilnehmer:in sind Kurs- beziehungsweise Gruppenrollen. Im Course Planner selbst haben sie keine eigenen Verwaltungsrechte; ihre Aufgaben liegen in der Durchführung des Kurses. Eine Ausnahme bilden To-dos: Kursbesitzer:innen lassen sich einem To-do zuweisen oder als delegierte Person eintragen. In der persönlichen To-do-Liste ändern sie dann dessen Status, alle übrigen Angaben bearbeiten die Rollen mit Bearbeitungsrecht im Course Planner.

[Zum Seitenanfang ^](#course_planner)

---


## Wo finde ich den Course Planner? {: #access}

Haben Sie eine der Rollen aus dem Abschnitt [Wer kann den Course Planner nutzen?](#users), finden Sie den Course Planner in der Hauptnavigation.

!!! tip "Voraussetzung"

    Um den Course Planner verwenden zu können, muss er von einem/einer Systemadministrator:in aktiviert worden sein. Steht die Option nicht in der Hauptnavigation zur Verfügung, wenden Sie sich bitte an Ihren/Ihre Systemadministrator:in oder den Support Ihrer OpenOlat-Instanz.

[Zum Seitenanfang ^](#course_planner)

---


## Weiterführende Informationen {: #further_information}

[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Welche Rechte haben die Rollen innerhalb eines Kurses? >](../../basic_concepts/Authorisation_Concept.de.md)

[Zum Seitenanfang ^](#course_planner)
