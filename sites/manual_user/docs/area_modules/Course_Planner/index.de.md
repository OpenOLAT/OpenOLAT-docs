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

Der Course Planner lohnt sich, sobald ein Kurs mehrmals stattfindet oder mehrere Kurse zusammengehören. Durchführungen, Ausschreibung und Mitglieder planen Sie dann an einem Ort, und OpenOlat erstellt die Kurse auf Wunsch automatisch aus einem Template. Kursplaner:innen übernehmen die Planung, während Autor:innen im Autorenbereich die Inhalte erstellen.

| Aufgabe | im einzelnen Kurs | im Course Planner |
|---|---|---|
| Kurs mehrmals anbieten | für jeden Durchgang einen Kurs anlegen und einrichten | für jeden Durchgang eine Durchführung anlegen, der Kurs entsteht aus dem Template |
| Mitglieder verwalten | in jedem Kurs | in der Durchführung, für alle ihre Kurse zugleich |
| Im Katalog ausschreiben | ein Angebot je Kurs | ein Angebot je Durchführung, auch für mehrere Kurse zusammen |

Mit dem Course Planner planen Sie:

* **[Einzelkurse](#planning_single_courses)**: Eine Durchführung enthält genau einen Kurs.
* **[Course Bundles](#planning_course_bundles)** (in OpenOlat "Kurs-Bundle"): Eine Durchführung enthält mehrere Kurse.
* **[Strukturierte Bildungsgänge](#planning_structured_product)**: Eine Durchführung ist in Elemente gegliedert, etwa in Semester und Module, und die Kurse gehören zu den Elementen.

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

Findet derselbe Kurs mehrmals statt, etwa jedes Frühjahr und jeden Herbst, planen Sie im Course Planner alle Durchgänge an einem Ort. Ein Produkt fasst alle Durchgänge zusammen. Jeder Durchgang ist eine Durchführung dieses Produkts, und zu jeder Durchführung gehört ein eigener Kurs. Sie können planen und Buchungen annehmen, während Autor:innen noch am Kurs arbeiten.

1. **Planen**: Als Kursplaner:in erstellen Sie ein [Produkt](../Course_Planner_Products.de.md), legen darin die Durchführungen mit Zeitraum und [Terminen](../Course_Planner_Events.de.md) an und erstellen für jede ein [Angebot](../Course_Planner_Implementations/Catalog.de.md#tab_catalog). Im Katalog steht danach die Durchführung. Buchbar ist sie standardmässig, sobald Sie ihren Status von "Vorbereitung" auf "Provisorisch" ändern.
2. **Kurs aus dem Template erstellen**: Autor:innen erstellen den Kurs einmal als [Kurstemplate](../Course_Planner_Implementations/Content.de.md#content_course_templates), also als Kopiervorlage. Sie fügen das Template jeder Durchführung im Tab "Kursinhalt" mit "Kurstemplate hinzufügen" hinzu. OpenOlat kopiert es und fügt der Durchführung die Kopie als Kurs hinzu. Dieser Vorgang heisst Instanziierung. Sie starten ihn im selben Tab mit "Instanziieren" oder überlassen ihn einer [Automatisierungsregel](../Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation): Die Regel erstellt den Kurs zu einem Zeitpunkt, etwa einige Tage vor Beginn, oder bei einem Statuswechsel, etwa sobald die Durchführung "Bestätigt" ist.
3. **Buchen**: Wer eine Durchführung bucht, wird [Mitglied](../Course_Planner_Implementations/Members.de.md#tab_members) dieser Durchführung und damit auch ihres Kurses. Das gilt auch für Buchungen, die vor der Instanziierung eingehen. Im Template selbst sind nur dessen Besitzer:innen eingetragen.

![Drei Durchführungen eines Produkts, jede mit eigenem Kurs, Termin, Angebot und eigenen Mitgliedern](../assets/course_planner_planning_single_course_v3_de.svg){ class="shadow lightbox" title="Einzelkurse planen, erstellen und buchen · 2026.12.24" }

Ist der Kurs für eine Durchführung schon fertig, fügen Sie ihn in deren Tab [Kursinhalt](../Course_Planner_Implementations/Content.de.md#tab_content) mit "Kurs hinzufügen" direkt hinzu. Alle Schritte mit ihren Klickwegen zeigt die Anleitung [Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen?](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md)

[Zum Seitenanfang ^](#course_planner)

---


## Planung für Course Bundles {: #planning_course_bundles}

Bieten Sie mehrere Kurse als Paket an, planen Sie ein Course Bundle ("Kurs-Bundle"). Jede Durchführung enthält dann mehrere Kurse, und die Teilnehmenden buchen alle zusammen mit einer einzigen Buchung.

1. **Planen**: Sie legen im Produkt die Durchführungen an und erstellen für jede ein [Angebot](../Course_Planner_Implementations/Catalog.de.md#tab_catalog) im Katalog.
2. **Kurse hinzufügen**: Sie fügen jeder Durchführung im Tab [Kursinhalt](../Course_Planner_Implementations/Content.de.md#tab_content) mit "Kurs hinzufügen" ihre Kurse hinzu. Welche Kurse dazugehören, bestimmen Sie für jede Durchführung einzeln: Im Bild enthält Durchführung 2 den Kurs D anstelle von Kurs B.
3. **Buchen**: Wer eine Durchführung bucht, wird Mitglied der Durchführung und damit aller ihrer Kurse.

![Drei Durchführungen mit je drei Kursen, Durchführung 2 mit einem anderen Kurs als die übrigen](../assets/course_planner_planning_course_bundles_v2_de.svg){ class="shadow lightbox" title="Course Bundles planen, zusammenstellen und buchen · 2026.12.24" }

Fügen Sie denselben Kurs mehreren Durchführungen hinzu, arbeiten deren Mitglieder gemeinsam in diesem Kurs. Soll jede Durchführung ihre eigenen Kurse haben, [kopieren Sie die Durchführung](../Course_Planner_Implementations/Copy.de.md#copy) und wählen im ersten Schritt des Assistenten bei "Kursinhalt" die Option "Kopieren".

[Zum Seitenanfang ^](#course_planner)

---


## Planung für strukturierte Bildungsgänge {: #planning_structured_product}

Besteht Ihr Angebot aus mehreren Teilen, etwa aus Semestern mit Modulen, planen Sie es als strukturierten Bildungsgang. Sie gliedern jede Durchführung in Elemente und ordnen die Kurse den passenden Elementen zu. Die Teilnehmenden buchen den ganzen Bildungsgang mit einer einzigen Buchung.

1. **Planen**: Sie legen im Produkt die Durchführung an, erstellen für sie ein [Angebot](../Course_Planner_Implementations/Catalog.de.md#tab_catalog) im Katalog und bauen im Tab [Struktur](../Course_Planner_Implementations/Structure.de.md#tab_structure) die Gliederung auf. Mit dem Button "Erstellen" legen Sie dort die Elemente an, etwa die Semester und darunter die Module. Soll der Bildungsgang etwas kosten, wählen Sie eine kostenpflichtige [Angebotsart](../catalog2.0_angebote.de.md#offer_content), zum Beispiel "Rechnung".
2. **Kurse hinzufügen**: Sie öffnen ein Element und fügen ihm im Tab [Kursinhalt](../Course_Planner_Implementations/Content.de.md#tab_content) mit "Kurs hinzufügen" seinen Kurs hinzu.
3. **Buchen**: Wer die Durchführung bucht, wird Mitglied der Durchführung, aller Elemente darunter und damit aller Kurse.

![Zwei Durchführungen, in Elemente mit Kursen gegliedert, eine Buchung gilt für alle Elemente und Kurse](../assets/course_planner_planning_structured_product_v2_de.svg){ class="shadow lightbox" title="Bildungsgänge planen, gliedern und buchen · 2026.12.24" }

Besucht eine Person nur einen Teil des Bildungsgangs, fügen Sie sie im Tab [Mitglieder](../Course_Planner_Implementations/Members.de.md#add_members) des Elements hinzu. Alle Schritte mit ihren Klickwegen zeigt die Anleitung [Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen?](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)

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
