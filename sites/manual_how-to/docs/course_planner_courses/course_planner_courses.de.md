# Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? {: #plan_and_run_courses_with_course_planner}

??? abstract "Ziel und Inhalt dieser Anleitung"

    Diese Anleitung zeigt Ihnen, wie Sie mit dem Course Planner einen Kurs planen, der mehrmals stattfindet, und für jede Durchführung den Kurs automatisch erstellen lassen.

??? abstract "Zielgruppe"

    [ ] Autor:innen [ ] Betreuer:innen  [ ] Teilnehmer:innen  [x] Kursplaner:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * ["Wie erstelle ich meinen ersten OpenOlat-Kurs?"](../my_first_course/my_first_course.de.md)<br>
    * [Vertrautheit mit Basiskonzepten von OpenOlat >](../../manual_user/basic_concepts/index.de.md)<br>


Sie bieten den Sprachkurs "Spanisch für Anfänger" jedes Frühjahr und jeden Herbst an. Jeder Durchgang hat neue Teilnehmer:innen, eigene Termine und einen eigenen Kurs. Im Course Planner, dem Bereich von OpenOlat für die Planung solcher Angebote, ist der Sprachkurs als Ganzes ein Produkt, und jeder Durchgang ist eine Durchführung dieses Produkts. Das Produkt planen Sie einmal, für jeden Durchgang legen Sie eine Durchführung an.

So bildet der Course Planner den Sprachkurs aus dem Beispiel ab:

| Im Sprachkurs | Im Course Planner |
|---|---|
| der Sprachkurs als Ganzes | Produkt |
| der Durchgang im Frühjahr oder im Herbst | Durchführung des Produkts |
| der Kurs eines Durchgangs | Kurs, den Sie der Durchführung zuordnen, oder Kurstemplate |

Einen fertigen Kurs ordnen Sie der Durchführung direkt zu (Schritt 7). Ein Kurstemplate ist ein Kurs, aus dem der Course Planner für jede Durchführung einen eigenen Kurs erstellt ([Schritt 10](#automatic_course_creation)). So erhält jeder Durchgang seinen Kurs, ohne dass Sie ihn von Hand kopieren. Besteht Ihr Angebot aus mehreren Kursen, etwa ein Lehrgang mit Semestern und Modulen, folgen Sie der Anleitung [Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen?](../course_planner_curriculum/course_planner_curriculum.de.md)

---


## Was kann der Course Planner? {: #purpose}

Mit dem Course Planner kann die **Planungsarbeit** von der **Inhaltserstellung** (im Autorenbereich) getrennt werden.

**Kursplaner:innen** können schon vor Fertigstellung der Inhalte (Kurse) durch **Autor:innen** die gesamte organisatorische Planung vornehmen:

* Planung mehrerer Durchführungen desselben Produkts zu verschiedenen Zeiten, jede mit eigenem Kurs
* Planung von Produkten aus mehreren Kursen, siehe [Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen?](../course_planner_curriculum/course_planner_curriculum.de.md)
* Erstellung von Angeboten im Katalog
* Reports zu den bereits eingegangenen Buchungsaufträgen
* Planung von Terminen im Zusammenhang mit den verschiedenen Durchführungen (z.B. für Präsenzveranstaltungen oder Prüfungen)
* Festlegen, wann der Course Planner die Kurse aus Kurstemplates automatisch erstellt


Sie können natürlich auch ohne Course Planner OpenOlat-Kurse erstellen. Mit dem Course Planner steht Ihnen jedoch ein Werkzeug zur Verfügung, das die organisatorischen Aufgaben zusammenführt.


##  Wo finde ich den Course Planner? {: #access}

Wenn Sie die **Rolle Kursplaner:in** besitzen, finden Sie den Course Planner als Bereich in der **Hauptnavigation**.

![Der Bereich Course Planner in der Hauptnavigation öffnet die Einstiegsseite mit ihrer Navigation in den Gruppen Produkte & Durchführungen, Steuerung und Akkreditierung](assets/course_planner_menu_v3_de.png){ class="shadow lightbox" title="Hauptnavigation und Einstiegsseite des Course Planners · 2026.12.09" }

!!! info "Voraussetzung"

    Um den Course Planner verwenden zu können, muss ihn eine Systemadministrator:in aktiviert haben. Steht der Bereich nicht in der Hauptnavigation zur Verfügung, wenden Sie sich bitte an Ihre Systemadministration.

[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 1: Produkt erstellen  {: #create_product}

Wir unterscheiden ein [Produkt](../../manual_user/area_modules/Course_Planner_Products.de.md#create_product) (z.B. einen Kurs, der mehrfach angeboten werden kann) von einer [Durchführung](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md).

Beispiel:<br>
- Als Produkt wird ein Sprachkurs "Spanisch für Anfänger" erstellt und geplant.
- Durchführungen finden dann statt als "Spanisch für Anfänger, Frühjahr 2025", "Spanisch für Anfänger, Herbst 2025", usw.

Öffnen Sie den Course Planner und wählen Sie auf seiner Einstiegsseite den Button "Produkte" in der Gruppe "Produkte & Durchführungen". Sie können dort ein bereits vorhandenes Produkt aus der Liste auswählen oder eines neu erstellen. Dieses soll dann mehrfach in verschiedenen Durchführungen angeboten werden.

Mehr dazu finden Sie im Benutzerhandbuch unter:<br>
[Produkte >](../../manual_user/area_modules/Course_Planner_Products.de.md#create_product)

!!! note "Hinweis"

    In der nachstehenden Anleitung beschränken wir uns zunächst auf einen einzelnen Kurs. Es ist darüber hinaus auch möglich, in einer Durchführung mehrere Kurse einzubinden. Wie das geht, zeigt die Anleitung [Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen?](../course_planner_curriculum/course_planner_curriculum.de.md)


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 2: Produktbesitzer:innen bestimmen {: #define_product_owners}

Im neu erstellten Produkt finden Sie verschiedene Tabs, unter denen Sie nun das Produkt konfigurieren können. Wählen Sie zunächst den **Tab "Besitzer:innen"**. Dort fügen Sie mit dem Button "Produktbesitzer:in hinzufügen" Produktbesitzer:innen hinzu.

Als Ersteller:in des Produkts haben Sie bereits die Bearbeitungsrechte. Wenn Sie die Planung und Administration des Produkts nicht selbst und alleine machen wollen, sollten Sie hier eine verantwortliche Person als Produktbesitzer:in bestimmen.

![Im Tab Besitzer:innen eines Produkts tragen Sie mit dem Button Produktbesitzer:in hinzufügen weitere verantwortliche Personen ein, die Liste zeigt die bisherigen Besitzer:innen](assets/course_planner_curriculum_owner_v2_de.png){ class="shadow lightbox" title="Tab Besitzer:innen eines Produkts · 2026.10.09" }

**Warum kann ich hier nur Besitzer:innen eintragen? Warum nicht auch Teilnehmer:innen?**

Die Idee ist, dass ein aus mehreren Kursen bestehendes Produkt, nicht nur einmalig von einer Gruppe Teilnehmer:innen besucht wird. Vielmehr soll es für ein Produkt **mehrere Durchführungen** mit gleichem oder sehr ähnlichem Inhalt, aber unterschiedlichen Teilnehmer:innen und Betreuer:innen geben.

Besitzer:innen haben das Recht, das Produkt mit allen seinen Durchführungen zu bearbeiten. Die Teilnehmer:innen werden Mitglieder der Durchführung, die sie besuchen (siehe [Schritt 8](#add_members)).

!!! info "Wichtig"

    Im Course Planner haben Sie in der Rolle **Kursplaner:in** vollen Zugriff auf alle Produkte.<br>
    **Besitzer:innen** eines Produkts haben dagegen nur Zugriff auf ihr jeweiliges Produkt.


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 3: Planung/Erstellung einer Durchführung {: #implementations}

Wählen Sie nun den **Tab "Durchführungen"** und erstellen Sie eine neue Durchführung.

![Im Tab Durchführungen eines Produkts legen Sie mit dem Button Erstellen eine neue Durchführung an, darunter stehen die bereits geplanten Durchführungen](assets/course_planner_curriculum_implementations1_v2_de.png){ class="shadow lightbox" title="Tab Durchführungen eines Produkts · 2026.10.09" }

Unter dem Button "Erstellen" finden Sie eine Auswahl an [Elementtypen](../../manual_admin/administration/Modules_Course_Planner.de.md#tab_element_types), die in der System-Administration festgelegt wurden.

![Das geöffnete Menü Erstellen bietet einen Eintrag je Elementtyp an, etwa "Lehrgang" erstellen, und dazu Neues Element erstellen](assets/course_planner_curriculum_implementations2_v3_de.png){ class="shadow lightbox" title="Tab Durchführungen eines Produkts · 2026.12.23" }

Alle geplanten Durchführungen dieses Produkts finden Sie anschliessend in der Liste unter diesem Tab. Sie können jede Durchführung wählen und sie entsprechend Ihren Wünschen anpassen.

Statt neue Durchführungen mit dem Button über der Liste zu erstellen, können Sie auch von einer bereits geplanten und modifizierten Durchführung eine Kopie erzeugen. Die Aktion "Element kopieren" finden Sie im Menü der 3 Punkte am Ende einer Zeile. Je nach Ihren Rechten bietet dasselbe Menü auch "In neuem Tab öffnen", "Bearbeiten", "Mitgliederverwaltung" (siehe Schritt 8), "Export" und "Löschen".

![Das Menü der drei Punkte am Zeilenende einer Durchführung enthält den Eintrag Element kopieren, mit dem Sie eine geplante Durchführung als Vorlage weiterverwenden](assets/course_planner_curriculum_implementations3_v2_de.png){ class="shadow lightbox" title="Liste der Durchführungen eines Produkts · 2026.10.09" }


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 4: Termine {: #events}

Für die Planung von Terminen ist zu unterscheiden:

### Schritt 4a: Zeitraum einer Durchführung
Wenn eine neue Durchführung erstellt und eingerichtet worden ist (der Ablauf / das "Programm" der Durchführung festgelegt ist), muss die Durchführung noch terminiert werden.

Den Durchführungszeitraum, also wann eine Durchführung stattfindet, legen Sie bei der Konfiguration der Durchführung fest:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Einstellungen" > Unter-Tab "Durchführung"`

Unter "Durchführungszeitraum" wählen Sie "Jederzeit", "Beginn- und Enddatum" oder "Eintägig". Bei "Beginn- und Enddatum" tragen Sie im Feld "Zeitraum" Beginn und Ende ein, bei "Eintägig" im Feld "Datum" den Tag. Mit "Jederzeit" bleibt die Durchführung ohne festen Zeitraum. Auf Sichtbarkeit und Zugang für die Mitglieder wirkt sich der Durchführungszeitraum nicht aus. Zeitgesteuerte Regeln der Automatisierung richten sich aber nach seinem Beginn oder Ende (siehe Schritt 10).

![Im Tab Einstellungen, Unter-Tab Durchführung, wählen Sie beim Durchführungszeitraum Jederzeit, Beginn- und Enddatum oder Eintägig und tragen im Feld Zeitraum die Daten ein](assets/course_planner_courses_implementation_settings_v2_de.png){ class="shadow lightbox" title="Tab Einstellungen einer Durchführung · 2026.10.09" }

[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


### Schritt 4b: Termine im Rahmen einer Durchführung

Wenn eine neue Durchführung erstellt und eingerichtet worden ist, und auch deren Durchführungszeitraum festgelegt wurde, können nun innerhalb einer Durchführung stattfindende Termine geplant und angelegt werden:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Termine"`

Mit dem Button "Termin hinzufügen" rechts über der Tabelle fügen Sie weitere Termine hinzu.

![Im Tab Termine einer Durchführung stehen die geplanten Termine, mit dem Button Termin hinzufügen rechts über der Tabelle legen Sie weitere an](assets/course_planner_courses_implementation_events_v2_de.png){ class="shadow lightbox" title="Tab Termine einer Durchführung · 2026.10.09" }

!!! info "Technischer Hintergrund"

    Solange noch keine Kurse eingebunden sind, hängen die Termine jeweils an einer Durchführung. Sobald ein Kurs zur Durchführung hinzugefügt wurde (Schritt 7, Schritt 10), werden die Termine den Kursen zugeordnet.

[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


### Schritt 4c: Übersicht über Termine aus allen Durchführungen

Wenn mehrere Durchführungen erstellt und eingerichtet worden sind, existieren zu jeder Durchführung Termine. Um eine Gesamtübersicht zu erhalten, wählen Sie im **Produkt** den Tab "Termine". Auch dort können die einzelnen Termine bearbeitet und mit dem Button "Termin hinzufügen" neue Termine angelegt werden.

![Der Tab Termine eines Produkts listet die Termine aller Durchführungen, mit dem Button Termin hinzufügen legen Sie weitere an](assets/course_planner_curriculum_events1_v2_de.png){ class="shadow lightbox" title="Tab Termine eines Produkts · 2026.10.09" }

Der Termin kann sich auf die gesamte Durchführung eines Produkts beziehen oder nur auf einen Teil der Durchführung des Produkts. Wählen Sie im ersten Schritt des Dialogs das gewünschte Element aus dem angezeigten Strukturbaum. Hat das Element Kurse, stehen sie darunter im Bereich "Durchführen in": Wählen Sie dort den Kurs, in dem der Termin stattfindet. Der erste Kurs ist vorausgewählt.

![Im Schritt Element auswählen markieren Sie das Element, für das der Termin gilt, und wählen darunter unter Durchführen in den Kurs, in dem er stattfindet](assets/course_planner_curriculum_events2_v2_de.png){ class="shadow lightbox" title="Dialog Termin hinzufügen · 2026.10.09" }

Nachdem das zu terminierende Element der Durchführung gewählt ist, konfigurieren Sie den Termin im Schritt "Einstellungen", d.h. Sie nehmen die entsprechenden Einstellungen vor.

![Im Schritt Einstellungen erfassen Sie alle Angaben zum Termin, von Titel, Datum, Zeit und Einheit über Ort, Räume, Online Meeting und Fachbereiche bis zu Dozenten und Präsenz](assets/course_planner_curriculum_events3_v2_de.png){ class="shadow lightbox" title="Dialog Termin hinzufügen · 2026.10.09" }

Mehr zu den Terminen finden Sie im Benutzerhandbuch:<br>
[Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md)

#### Titel {: #event_title}

Mit diesem Titel wird der Termin an verschiedenen Stellen angezeigt.

#### Kennzeichen {: #event_reference}

Die zusätzliche Kennung dient der Eindeutigkeit eines Termins, falls es Termine mit gleichem Titel gibt.

#### Datum {: #event_date}

Tag und Uhrzeit (Beginn und Ende).

#### Einheit {: #event_unit}

Wurde z.B. ein Vormittag von 8.00-12.00 Uhr vorgesehen, kann er beispielsweise in 4 Einheiten zu je 50 Minuten unterteilt werden. (Dazwischen jeweils Pausen.)

#### Ort {: #event_location}

Wo findet der Termin statt, falls physische Präsenz geplant ist.

#### Räume {: #event_rooms}

Ist das Modul "Räume" aktiviert, weisen Sie dem Termin einen oder mehrere Räume zu. Die Auswahl wird erst aktiv, wenn Datum und Zeit eingetragen sind, und zeigt dann, welche Räume in diesem Zeitraum verfügbar sind. Mehr dazu unter [Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md#room_booking)

#### Online Meeting {: #event_online_meeting}

Der Course Planner ermöglicht die Verwaltung und Pflege von Terminen für Online-Meetings bereits in der Planungsphase direkt am Produkt bzw. auf der Durchführung, auch ohne bereits hinterlegte Kursinhalte. Es können Online-Meetings mit BigBlueButton und Teams eingerichtet werden. (Es hängt davon ab, was bei Ihnen in OpenOlat eingerichtet ist.)<br>
Die hinterlegten Termine werden später bei der Verknüpfung der Durchführung mit einem Kurs auf diesen appliziert und sind dann auch im Kurs verfügbar.<br>
Für Termine im Course Planner sind Dozenten vorgesehen. Lassen Sie deshalb bei Microsoft Teams die Einstellung "Teilnehmer:innen können den Termin eröffnen" auf "Nicht erlaubt", damit die Dozenten selbst starten. Den Grund nennt die Anleitung zu Microsoft Teams unter [Entscheiden, ob Teilnehmende starten dürfen](../teams_participants_open/teams_participants_open.de.md#step_2).

#### Fachbereiche {: #event_subjects}

Ordnen Sie den Termin einem oder mehreren Fachbereichen zu. Mit dem Button "Übernehmen" übernehmen Sie die Fachbereiche der Durchführung und des gewählten Kurses. Das Feld erscheint nur, wenn in Ihrer OpenOlat-Instanz Fachbereiche eingerichtet sind.

#### Dozenten {: #event_teachers}

Um Dozenten auswählen zu können, müssen zuerst Betreuer:innen als Mitglieder hinzugefügt werden.

#### Beschreibung {: #event_description}

Der hier eingegebene Text ist für eine den Titel ergänzende, etwas ausführlichere Beschreibung vorgesehen.

#### Vorbereitung/Nachbereitung {: #event_preparation}

Im hier eingegebenen Text können Aufgaben zur Vor- und Nachbereitung des Termins beschrieben werden.

#### Präsenz {: #event_compulsory}

Wird bestimmt, dass eine Präsenzpflicht besteht, kann später im Absenzmanagement verwaltet werden, ob eine Person anwesend war oder entschuldigt bzw. unentschuldigt gefehlt hat.


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 5: Ausschreibung der Durchführung  {: #offer}

Sie können eine Durchführung schon in der Planungsphase im Katalog anbieten und von Interessierten selbst buchen lassen. Ihr Kurs kann später dazukommen, denn gebucht wird die Durchführung.

1. Wählen Sie im Course Planner die Durchführung, die Sie im Katalog anbieten möchten.
2. Wählen Sie den Tab "Katalog".
3. Wählen Sie den Teilbereich "Angebote".
4. Erstellen Sie mit dem Button "Angebot hinzufügen" ein neues [Angebot](../../manual_user/area_modules/catalog2.0_angebote.de.md).

![Im Tab Katalog einer Durchführung öffnen Sie den Bereich Angebote und legen mit dem Button Angebot hinzufügen ein Angebot an, das Menü daneben listet die verfügbaren Angebotsarten](assets/course_planner_courses_implementation_catalog_v2_de.png){ class="shadow lightbox" title="Tab Katalog einer Durchführung · 2026.10.09" }

Buchbar ist die Durchführung standardmässig ab dem Status "Provisorisch". Eine neue Durchführung hat den Status "Vorbereitung". Sie ändern ihn oben auf der Seite der Durchführung, neben ihrem Titel.

Jede Buchung eines Angebots erzeugt einen Buchungsauftrag. Wie Teilnehmer:innen zur Durchführung kommen, bestimmen Sie im selben Tab unter "Einstellungen" mit der Auswahl "Buchung": Bei "Buchungsauftrag erforderlich" läuft jede Aufnahme über ein Angebot. Bei "Ohne Buchungsauftrag zulässig" nehmen Sie Teilnehmer:innen auch direkt auf. [Einstellungen im Tab Katalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.de.md#tab_catalog_settings)


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 6: Verwendungszweck in den Kursen angeben {: #embedding}

Der Verwendungszweck eines Kurses legt fest, ob der Kurs eigene Mitglieder führt oder ob der Course Planner sie verwaltet. Sie finden ihn in jedem Kurs unter:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Verwendung"`<br>
Die Einstellungen öffnen Besitzer:innen des Kurses, Lernressourcenverwalter:innen und Administrator:innen. Mit dem Button "Ändern" öffnet sich der Dialog "Verwendungszweck ändern". Ein Kurs kennt drei Verwendungszwecke:

- **Eigenständig**: Der Kurs führt seine Mitglieder selbst. Im Dialog "Kurs auswählen" einer Durchführung erscheint er nicht.
- **Verwendung im Course Planner**: für Kurse, die Sie direkt in eine Durchführung einbinden. Die Mitglieder kommen aus der Durchführung, im Kurs selbst verwalten Sie nur noch die Besitzer:innen.
- **Template**: für Kurstemplates, aus denen der Course Planner für jede Durchführung einen eigenen Kurs erstellt (siehe [Schritt 10](#automatic_course_creation)). Ein Template hat keine Teilnehmenden.

Der Dialog zeigt oben unter "Aktueller Verwendungszweck" den heutigen Wert und darunter unter "Verwendungszweck ändern in" die übrigen Verwendungszwecke zur Auswahl.

![Im Dialog Verwendungszweck ändern eines eigenständigen Kurses wählen Sie Verwendung im Course Planner, damit der Kurs im Dialog Kurs auswählen einer Durchführung erscheint](assets/course_planner_course_share_embedding1_v2_de.png){ class="shadow lightbox" title="Dialog Verwendungszweck ändern · 2026.10.09" }

**Teilschritt 1: Kurs öffnen**<br>
Öffnen Sie im **Autorenbereich** nacheinander die Kurse, die Sie in die Durchführungen Ihres Produkts einbinden wollen. Einen Kurs, der schon in einer Durchführung steht, öffnen Sie auch über deren **Tab "Kursinhalt"**.

**Teilschritt 2: Verwendungszweck wählen**<br>
Wählen Sie im Kurs unter `Kurs > Administration > Einstellungen > Tab "Freigabe"` als Verwendungszweck **Verwendung im Course Planner**.

![Im Tab Freigabe der Kurseinstellungen zeigt der Abschnitt Verwendung, dass der Kurs auf Verwendung im Course Planner steht, mit dem Button Ändern wechseln Sie den Verwendungszweck](assets/course_planner_course_share_embedding2_v2_de.png){ class="shadow lightbox" title="Tab Freigabe der Kurseinstellungen · 2026.10.09" }


Im Tab "Freigabe" kontrollieren Sie den Verwendungszweck auch später. Steckt ein Kurs mit dem Verwendungszweck "Eigenständig" bereits in einer Durchführung, zeigt sein Tab "Freigabe" eine Warnmeldung: Dieser Verwendungszweck wird für Kurse im Course Planner nicht empfohlen.

Im Dialog "Kurs auswählen" der Durchführung erscheint ein Kurs ohne den Verwendungszweck "Verwendung im Course Planner" gar nicht. Fehlt ein Kurs in der Liste, prüfen Sie deshalb zuerst seinen Verwendungszweck (siehe [Schritt 7](#add_course_dialog)).

Mehr zum Abschnitt Verwendung finden Sie im Benutzerhandbuch unter:<br>
[Kurseinstellungen - Tab Freigabe >](../../manual_user/learningresources/Course_Settings_Share/index.de.md#section_usage)

!!! tip "Tipp"

    Wird der Course Planner umfassend eingesetzt, bietet es sich an, den Verwendungszweck für neue Kurse in der System-Administration auf "Verwendung im Course Planner" einzustellen.<br>
    Wenden Sie sich dafür an Ihre Systemadministrator:in.<br>
    Systemadministrator:innen finden die Voreinstellung "Verwendungszweck für neue Kurse" unter: `Administration > Module > Course Planner > Segment "Einstellungen"`

### Wenn sich der Verwendungszweck nicht ändern lässt {: #embedding_locked}

Wollen Sie einen Kurs, der schon im Einsatz war, im Course Planner verwenden, ist die Option "Verwendung im Course Planner" im Dialog "Verwendungszweck ändern" oft nicht anwählbar. Der Dialog nennt den Grund über der Auswahl. Drei Gründe sperren den Wechsel von "Eigenständig" zu "Verwendung im Course Planner":

- Der Kurs hat Mitglieder ausser den Besitzer:innen, also Betreuer:innen oder Teilnehmer:innen.
- Eine Gruppe des Kurses ist auch in einem anderen Kurs eingebunden.
- Der "Zugang für Teilnehmer:innen" im Tab "Freigabe" steht nicht auf "Privat".

Hat der Kurs Mitglieder, kopieren Sie ihn mit `Kurs > Administration > Kopieren` und stellen die Kopie um. Die Kopie entsteht ohne Betreuer:innen, Teilnehmer:innen und Gruppenmitglieder.

Mehr zum Kopieren finden Sie im Benutzerhandbuch unter:<br>
[Kopieren (eines Kurses) >](../../manual_user/learningresources/Course_Copy.de.md)


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)


---


## Schritt 7: Inhalte hinzufügen {: #add_content}

Sie können die Durchführungen zuerst planen und ausschreiben und ihnen den Kurs später hinzufügen.

Das Bild zeigt den Ablauf mit einem Kurstemplate, einem Kurs als Kopiervorlage: Sie planen die Durchführungen (1), OpenOlat kopiert das Template für jede Durchführung zu einem eigenen Kurs (2), und wer bucht, wird Mitglied der Durchführung und damit ihres Kurses (3).

![Drei Durchführungen eines Produkts, jede mit eigenem Kurs, Termin, Angebot und eigenen Mitgliedern](assets/course_planner_planning_single_course_v3_de.svg){ class="shadow lightbox" title="Einzelkurse planen, erstellen und buchen · 2026.12.24" }

Ist der Kurs schon fertig, fügen Sie ihn direkt hinzu: Wählen Sie in der Durchführung den Tab "Kursinhalt" und klicken Sie auf den Button "Kurs hinzufügen".

![Button Kurs hinzufügen rechts über der Liste, die den Kurs der Durchführung mit Titel und Status zeigt](assets/course_planner_courses_implementations_tab_content_v2_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung · 2026.10.09" }

Soll OpenOlat den Kurs aus einem Kurstemplate erstellen, verwenden Sie im selben Tab den Button "Kurstemplate hinzufügen". Wie die Kurse daraus zu einem bestimmten Zeitpunkt oder bei einem Statuswechsel automatisch entstehen, beschreibt [Schritt 10](#automatic_course_creation).

### Welche Kurse der Dialog "Kurs auswählen" zeigt {: #add_course_dialog}

Der Button "Kurs hinzufügen" öffnet den Dialog "Kurs auswählen". Drei Bedingungen entscheiden, welche Kurse er anbietet. Vermissen Sie einen Kurs, gehen Sie die Bedingungen der Reihe nach durch:

1. **Verwendungszweck:** Der Dialog zeigt die Kurse mit dem Verwendungszweck "Verwendung im Course Planner" (siehe [Schritt 6](#embedding)). Ein Kurstemplate fügen Sie mit dem Button "Kurstemplate hinzufügen" hinzu (siehe [Schritt 10](#automatic_course_creation)).
2. **Organisation:** Der Dialog zeigt Ihre eigenen Kurse und die Kurse, die Sie über eine Rolle in der Organisation des Kurses verwalten, etwa als Lernressourcenverwalter:in. Dazu kommen Kurse, die für die Organisation des Produkts oder eine ihrer Unterorganisationen freigegeben sind. Ist ein Kurs nur für eine übergeordnete Organisation freigegeben, ergänzen seine Besitzer:innen die Organisation des Produkts unter `Kurs > Administration > Einstellungen > Tab "Freigabe" > Administrative Freigabe`. Das Feld nimmt mehrere Organisationen auf.
3. **Tab:** Der Dialog öffnet auf dem Tab "Meine Kurse" mit den Kursen, deren Besitzer:in Sie sind. Der Tab "Alle" zeigt alle Kurse, die der Dialog anbietet. Im Tab "Suchen" geben Sie einen Suchbegriff ein oder klicken direkt auf "Suchen". Wie die Tabs des Dialogs funktionieren, steht unter [Lernressource auswählen](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource).

![Der Dialog Kurs auswählen öffnet auf dem Tab Meine Kurse mit Ihren eigenen Kursen, Kurse anderer Besitzer:innen finden Sie in den Tabs Alle und Suchen](assets/course_planner_courses_add_course_dialog_v2_de.png){ class="shadow lightbox" title="Dialog Kurs auswählen einer Durchführung · 2026.12.18" }

!!! tip "Sie vermissen einen Kurs?"

    - Steht der Verwendungszweck des Kurses auf "Verwendung im Course Planner"?
    - Sind Sie Besitzer:in des Kurses, verwalten Sie ihn über eine Rolle in seiner Organisation, oder enthält seine Administrative Freigabe die Organisation des Produkts oder eine ihrer Unterorganisationen?
    - Haben Sie für Kurse anderer Besitzer:innen in den Tab "Alle" oder "Suchen" gewechselt?

[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 8: Teilnehmer:innen {: #add_members}

Die Teilnehmer:innen werden Mitglieder einer Durchführung des Produkts und damit auch ihres Kurses: Entweder buchen sie die Durchführung selbst im Katalog, oder Sie fügen sie hinzu.

So fügen Sie Teilnehmer:innen selbst hinzu:

1. Öffnen Sie im Produkt den Tab "Durchführungen".
2. Klicken Sie am Ende der Zeile der Durchführung auf die 3 Punkte und wählen Sie "Mitgliederverwaltung". In der geöffneten Durchführung führt der Tab "Mitglieder" ebenfalls dorthin.
3. Klicken Sie auf "Teilnehmer:innen hinzufügen" und folgen Sie dem Assistenten. [Mitglieder hinzufügen >](../../manual_user/area_modules/Course_Planner_Implementations/Members.de.md#add_members)

![Das Menü der drei Punkte am Zeilenende einer Durchführung führt mit dem Eintrag Mitgliederverwaltung zu den Teilnehmer:innen dieser Durchführung](assets/course_planner_curriculum_add_members1_v2_de.png){ class="shadow lightbox" title="Liste der Durchführungen eines Produkts · 2026.10.09" }


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 9: Übersicht über die Buchungsaufträge verschaffen {: #reports}

### Report-Dateien erstellen

Wählen Sie auf der Einstiegsseite des Course Planners den Button "Reports" in der Gruppe "Steuerung".

Mit der Vorlage "Buchungsaufträge" erstellen Sie dort eine Excel-Datei mit den aktuellen Daten zu den eingegangenen Buchungsaufträgen.

Klicken Sie auf den Namen "Buchungsaufträge" oder auf das Symbol "Report generieren" in der Spalte "Ausführen". Wählen Sie im Dialog den Zeitraum, zum Beispiel "Relativ zu heute" > "Letzte 4 Wochen", und klicken Sie auf "Report ausführen". Welche Zeiträume es gibt, zeigt der Abschnitt [Parameter wählen](../../manual_user/area_modules/Course_Planner_Reports/index.de.md#parameters). Einen Report nur für eine einzelne Durchführung erstellen Sie auf dieselbe Weise im [Tab "Reports" der Durchführung](../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md).

![Auf der Seite Reports des Course Planners öffnet ein Klick auf den Namen Buchungsaufträge oder auf das Symbol in der Spalte Ausführen den Dialog mit den Parametern](assets/course_planner_courses_reports2_v3_de.png){ class="shadow lightbox" title="Seite Reports im Course Planner · 2026.12.15" }

Die so erstellten Excel-Dateien finden Sie darunter im Bereich "Generierter Report". Mit "Info", "Kopieren nach", "Löschen" und "Herunterladen" bearbeiten Sie die Datei. Ein Report bleibt 10 Tage gespeichert, danach löscht OpenOlat ihn. Wie lange er noch bleibt, zeigt seine Zeile an, etwa "Noch 10 Tage".

![Im Bereich Generierter Report stehen die erstellten Excel-Dateien nach Monat, jede mit den Aktionen Info, Kopieren nach, Löschen und Herunterladen](assets/course_planner_courses_reports3_v2_de.png){ class="shadow lightbox" title="Seite Reports im Course Planner · 2026.10.09" }


### Über den Katalog eingegangene Buchungsaufträge

Eine Excel-Datei mit allen Buchungsaufträgen, die über den Katalog eingegangen sind, laden Sie mit dem Button "Buchungsaufträge herunterladen" herunter:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Katalog" > Buchungsaufträge`

![Im Tab Katalog einer Durchführung zeigt der Bereich Buchungsaufträge alle eingegangenen Buchungsaufträge, mit dem Button Buchungsaufträge herunterladen erhalten Sie sie als Excel-Datei](assets/course_planner_courses_reports4_v2_de.png){ class="shadow lightbox" title="Tab Katalog einer Durchführung · 2026.10.09" }

[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Schritt 10: Automatisierte Kurserstellung {: #automatic_course_creation}

Wenn der Kurs tatsächlich stattfinden wird (z.B. nachdem genügend Buchungsaufträge eingegangen sind), kann auch erst dann ein dazugehöriger OpenOlat-Kurs aus einem Kurstemplate erstellt werden (siehe [Schritt 7](#add_content)).

Ein Kurstemplate ist ein Kurs mit dem Verwendungszweck **Template**:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Verwendung"`<br>
Im Tab "Kursinhalt" der Durchführung fügen Sie es mit dem Button "Kurstemplate hinzufügen" hinzu. Den Button gibt es nur, wenn der Elementtyp der Durchführung bei "Inhalt" auf "Einzelkurs" steht.

Die Vorbereitung der automatisierten Instanziierung (Kurserstellung aus dem Kurstemplate) finden Sie hier:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Einstellungen" > Unter-Tab "Automatisierung"`<br>
Den Unter-Tab gibt es nur, wenn der Elementtyp der Durchführung unter "Verwendung als" auf "Durchführung" steht.

![Im Unter-Tab Automatisierung einer Durchführung stehen die Regeln, die vom Elementtyp übernommen sind, im Kontext Inhalt die Instanziierung des Kurses und die Statusänderungen des Kurses](assets/course_planner_courses_implementations_tab_settings_automation_v2_de.png){ class="shadow lightbox" title="Tab Einstellungen einer Durchführung · 2026.10.09" }

Unter "Konfiguration" wählen Sie, ob die Durchführung die Regeln ihres Elementtyps übernimmt oder ob Sie sie mit "Überschreiben" eigens festlegen. Die Regeln im Kontext "Inhalt" bestimmen, wann der Kurs aus dem Kurstemplate instanziiert wird und wann sich sein Kursstatus automatisch ändert. Die Regeln im Kontext "Durchführung" ändern den Status der Durchführung selbst, etwa auf "Bestätigt" vor dem Beginn oder auf "Beendet" zum Ende des Durchführungszeitraums.

Mehr zur Automatisierung finden Sie im Benutzerhandbuch unter:<br>
[Durchführungen: Einstellungen - Automatisierung >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation)


[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../my_first_course/my_first_course.de.md)<br>
[Basiskonzepte >](../../manual_user/basic_concepts/index.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../course_planner_curriculum/course_planner_curriculum.de.md)<br>
[Course Planner: Produkte >](../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Course Planner: Durchführungen >](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Durchführungen: Katalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../../manual_user/learningresources/Course_Settings_Share/index.de.md)<br>
[Kopieren (eines Kurses) >](../../manual_user/learningresources/Course_Copy.de.md)<br>
[Kursbausteine im Kurseditor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Durchführungen: Mitglieder >](../../manual_user/area_modules/Course_Planner_Implementations/Members.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)<br>
[Durchführungen: Reports >](../../manual_user/area_modules/Course_Planner_Implementations/Reports.de.md)<br>
[Durchführungen: Einstellungen - Automatisierung >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md)<br>
[Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams? >](../teams_participants_open/teams_participants_open.de.md)

**Weiterführend**<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)

[Zum Seitenanfang ^](#plan_and_run_courses_with_course_planner)

