# Course Planner: Durchführungen [:octicons-tag-16:{ title="ab Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #implementations}

Ein Produkt findet mehrfach statt, jedes Mal zu einer anderen Zeit und mit anderen Teilnehmer:innen. Jede dieser Durchführungen planen Sie im Course Planner für sich: ihre Kurse, Termine, Mitglieder und ihr Angebot im Katalog. Diese Seite zeigt, wie Sie eine Durchführung finden und öffnen und welcher ihrer Tabs welche Aufgabe übernimmt.

![Der Button Durchführungen in der Gruppe Produkte & Durchführungen der Einstiegsseite des Course Planners führt zur Liste aller Durchführungen](../assets/course_planner_implementations_v7_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }


## Was ist eine Durchführung? {: #definition}

Ein Produkt, das aus einem oder mehreren Kursen besteht, führen Sie mehrfach durch. Jede Durchführung findet zu einer eigenen Zeit statt, und an jeder nehmen andere Teilnehmer:innen teil.

Jeder Durchführung ordnen Sie einen oder mehrere Kurse zu. Ein Kurs, den mehrere Durchführungen verwenden, ist dabei nur einmal vorhanden.

Soll ein Kurs mehrfach und dabei immer gleich verwendet werden, legen Sie ihn als Template an. OpenOlat erstellt dann für jede Durchführung einen Kurs aus dem Template (Instanziierung). Die Instanziierung lässt sich auch automatisch auf einen Zeitpunkt legen, zum Beispiel einige Tage vor Beginn einer Durchführung. Bis dahin arbeiten die Besitzer:innen des Templates noch am Kurs, während Sie das Organisatorische der Durchführung (Termine, Katalogangebot) im Course Planner schon vorbereiten.

In der Regel verwenden alle Durchführungen eines Produkts dieselben Kurse. Sie können die Inhalte aber auch je Durchführung anpassen.

Was eine Durchführung enthalten darf, bestimmt ihr Elementtyp. Den Typ wählen Sie beim Erstellen der Durchführung. Die Typen legen Systemadministrator:innen in der System-Administration fest: `Administration > Module > Course Planner > Segment "Elementtypen"`. Den Namen eines Typs vergeben sie frei. Ihre OpenOlat-Instanz kann deshalb andere Typnamen zeigen als das Bild unten.

Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs, ohne weitere Elemente darunter. Für Teilnehmende sieht sie wie ein Kurs aus: Ihre Infoseite zeigt den Kasten "Mein Kurs", siehe [Welche Infoseite Teilnehmende sehen](#participant_info_page). Ob eine Durchführung vom Typ Einzelkurs ist, entscheidet nicht der Name ihres Typs, sondern zwei Einstellungen, die jeder Elementtyp hat: "Unterelemente" steht auf "Nein" (eigenständig, ohne Unterelemente), und "Inhalt" steht auf "Einzelkurs" (nur ein Kurs). Die Tabelle der Elementtypen zeigt beide Werte in den gleichnamigen Spalten.

![Nur der Elementtyp in der letzten Zeile hat in der Spalte "Unterelemente" den Wert "Nein" und in der Spalte "Inhalt" den Wert "Einzelkurs"](../assets/course_planner_implementations_element_types_v1_de.png){ class="shadow lightbox" title="Segment Elementtypen im Modul Course Planner · 2026.10.09" }

### Welche Infoseite Teilnehmende sehen {: #participant_info_page}

"Durchführung" und "Elementtyp" sind Begriffe des Course Planners. Teilnehmende wissen, was sie im Katalog gebucht haben, und kehren über `Katalog > "Ihr Angebot" > Mehr erfahren` dorthin zurück. Sie sehen rechts auf der Infoseite einen von zwei Kästen. Die Tabelle zeigt, wann welcher Kasten erscheint und welche Schaltfläche zum Austreten darin steht:

| Kasten rechts | Erscheint auf der Infoseite | Schaltfläche zum Austreten | Wo Teilnehmende die Infoseite öffnen |
|---|---|---|---|
| "Mein Kurs" | eines Kurses oder einer Durchführung vom Typ Einzelkurs | Teilnehmende, die nicht über eine Durchführung Mitglied des Kurses sind: [Kurs verlassen](../../learningresources/General_Functions_Infopage/My_Course.de.md#leave_course), wenn der Kurs es erlaubt. Teilnehmende einer Durchführung vom Typ Einzelkurs: [Buchung stornieren](../../learningresources/General_Functions_Infopage/My_Educational_Product.de.md#cancel_booking), wenn das Angebot es erlaubt. Teilnehmende einer Durchführung mit mehreren Kursen stornieren die ganze Durchführung auf deren Infoseite, siehe die nächste Zeile. | im Katalog oder unter `Kurse > Meine Kurse > Aktiv` über "Mehr erfahren", im Kurs über den Link "Infoseite" der Toolbar. Gehört ein Kurs zu einer Durchführung vom Typ Einzelkurs und zu keinem weiteren Element im Course Planner, öffnen die beiden letzten Wege die Infoseite der Durchführung. |
| "Mein Bildungsprodukt" | einer Durchführung, die nicht vom Typ Einzelkurs ist, nur wenn Teilnehmende stornieren können | [Buchung stornieren](../../learningresources/General_Functions_Infopage/My_Educational_Product.de.md#cancel_booking), wenn das Angebot es erlaubt | im Katalog, unter `Kurse > Bildungsprodukte` oder im Bereich mit dem Namen der Durchführung unter `Kurse`, jeweils über "Mehr erfahren" |

Was Teilnehmende auf der Infoseite tun, beschreibt [Allgemeine Funktionen: Infoseite](../../learningresources/General_Functions_Infopage/index.de.md#get_started_my_course).


## Die Liste der Durchführungen {: #listing}

Haben Sie auf der Einstiegsseite des Course Planners den Button "Durchführungen" gewählt, gelangen Sie zu einer Liste der Durchführungen aller Produkte. Die Spalte "Produkt" zeigt, zu welchem Produkt eine Durchführung gehört.

Die Liste öffnet mit dem Tab "Relevant". Der Tab "Ausstehende Mitgliedschaften" zeigt die Durchführungen mit ausstehenden Mitgliedschaften, die Tabs "Vorbereitung", "Provisorisch", "Bestätigt", "Abgebrochen" und "Beendet" je einen Status und der Tab "Alle" die ganze Liste. Mit Filtern wie "Produkt", "Typ", "Durchführungszeitraum" oder "Belegungsstatus" grenzen Sie die Auswahl weiter ein.

![Geöffneter Filter Belegungsstatus mit den Werten Anzahl nicht festgelegt, Mindestanzahl nicht erreicht, Mindestanzahl erreicht, Freie Plätze verfügbar, Ausgebucht und Überbucht](../assets/course_planner_implementations_list_v2_de.png){ class="shadow lightbox" title="Seite Durchführungen im Course Planner · 2026.09.30" }

Durchführungen anlegen, bearbeiten und löschen können Administrator:innen und Kursplaner:innen sowie Produktbesitzer:innen in ihren eigenen Produkten. Principals sehen die Durchführungen nur lesend. Die vollständige Übersicht zeigt die [Rechte-Matrix](../Course_Planner/index.de.md#rights_matrix) des Course Planners.

Je nach Ihren Rechten bietet das Menü der 3 Punkte am Ende einer Zeile Aktionen wie "Element kopieren", "Mitgliederverwaltung", "Export" und "Löschen". Wie der Export funktioniert, beschreibt [Course Planner: Import / Export](../Course_Planner_Import_Export/index.de.md#export_entry_points).

Häufig verwendete Filterkombinationen speichern Sie mit "Filter speichern" als eigene Voreinstellung und verwenden sie wieder. [:octicons-tag-16:{ title="ab Release 20.3 (OO-9223)" }](https://track.frentix.com/issue/OO-9223){:target="_blank"}

![Das Menü der drei Punkte rechts neben den Filtern enthält die Aktion Filter speichern, mit der eine Filterkombination als eigene Voreinstellung erhalten bleibt](../assets/course_planner_implementations_list_filter_v2_de.png){ class="shadow lightbox" title="Seite Durchführungen im Course Planner · 2026.10.09" }

Über "Spalten auswählen" blenden Sie zusätzlich die standardmässig ausgeblendeten Spalten "Fachbereiche" und "Fachbereich Pfade" ein, zwischen den Spalten "Status" und "Kalender". Die Fachbereiche selbst pflegen Systemadministrator:innen in der System-Administration unter `Administration > Module > Taxonomie`. [:octicons-tag-16:{ title="ab Release 20.3.1 (OO-9392)" }](https://track.frentix.com/issue/OO-9392){:target="_blank"}

### Sammelaktion "Typ ändern" [:octicons-tag-16:{ title="ab Release 21.0 (OO-9583)" }](https://track.frentix.com/issue/OO-9583){:target="_blank"} {: #change_type}

Durch Aktivieren der Checkbox in der ersten Spalte markieren Sie mehrere Durchführungen. Oberhalb der Tabelle erscheint dann die Aktion "Typ ändern", neben den Sammelaktionen "To-dos erstellen", "Export" und "Löschen". Im Dialog wählen Sie den neuen Elementtyp und bestätigen mit "Typ ändern". Zur Wahl stehen nur Typen, die zu den markierten Elementen passen.

Dieselbe Aktion steht in der Suche des Course Planners und im Tab "Struktur" einer Durchführung zur Verfügung.

![Drei markierte Durchführungen mit der eingeblendeten Aktion «Typ ändern» und dem Dialog zur Auswahl des neuen Elementtyps](../assets/course_planner_implementations_change_type_v1_de.png){ class="shadow lightbox" title="Dialog Typ ändern auf der Seite Durchführungen" }


## Navigation in den Durchführungen [:octicons-tag-16:{ title="ab Release 20.0 (OO-8128)" }](https://track.frentix.com/issue/OO-8128){:target="_blank"} {: #navigation}

Haben Sie eine Durchführung geöffnet, bewegen Sie sich so in ihr, zu ihren Nachbarn und zu ihrem Produkt:

- **Produkt**: Das Feld mit dem Kennzeichen des Produkts links neben dem Titel führt mit einem Klick zum Produkt. Hat das Produkt eine [Farbe](../Course_Planner_Products.de.md#create_product_color), erscheint das Feld in dieser Farbe, im Kopfbereich der Durchführung und jedes ihrer Elemente. [:octicons-tag-16:{ title="ab Release 21.2 (OO-8355)" }](https://track.frentix.com/issue/OO-8355){:target="_blank"}

- **Gehe zu…**: Mit dem Button rechts oben springen Sie innerhalb der Durchführung zu einem Element.

- **Pfeile**: Mit den vier Buttons mit Pfeilen rechts oben wechseln Sie zwischen Durchführungen und Elementen. Die beiden äusseren führen zur vorherigen oder nächsten Durchführung, die beiden inneren zum vorherigen oder nächsten Element innerhalb der Durchführung. Zeigen Sie auf einen Pfeil, erscheint seine Beschriftung, etwa "Nächste Durchführung" oder "Nächstes Element".

- **Tabs**: In den Tabs konfigurieren Sie die Durchführung. Wozu jeder Tab dient, zeigt die Tabelle [Tabs einer Durchführung](#tabs).

- **Überschriften**: Ein Klick auf die Überschrift eines Widgets führt direkt zum zugehörigen Tab.

![Das farbige Feld mit dem Kennzeichen führt zum Produkt, Gehe zu… und die Pfeil-Buttons wechseln zwischen Elementen und Durchführungen, Tabs und Widget-Überschriften führen zu den Bereichen](../assets/course_planner_implementations_navigation_v4_de.png){ class="shadow lightbox" title="Kopfbereich einer geöffneten Durchführung · 2026.12.14" }


## Tabs einer Durchführung {: #tabs}

Die Tabs stehen in der Reihenfolge, in der OpenOlat sie zeigt. Fehlt Ihnen ein Tab, nennt die letzte Spalte die Bedingung, unter der er erscheint.

Tab | Wozu | Erscheint
---------|----------|----------
[Übersicht](Overview.de.md) | Auf einen Blick sehen, was in der Durchführung ansteht: Termine, Mitglieder, Kursinhalt, Katalog und To-dos. | immer
[Struktur](Structure.de.md) | Die Elemente der Durchführung in einer Baumstruktur anlegen, bearbeiten und verschieben. | wenn der Elementtyp Unterelemente zulässt
<a id="tab_content"></a>[Kursinhalt](Content.de.md) | Festlegen, mit welchen Kursen oder Kurstemplates die Durchführung arbeitet, und Kurse aus einem Template erstellen. | wenn der Elementtyp Kurse zulässt oder der Durchführung schon ein Kurs zugeordnet ist
[Termine](Events.de.md) | Die Termine der Durchführung planen, importieren und kopieren. | wenn das Modul "Termine und Absenzen" eingeschaltet ist
[Mitglieder](Members.de.md) | Teilnehmer:innen und weitere Mitglieder hinzufügen, einladen und ihre Mitgliedschaft bestätigen. | immer
[To-dos](Todos.de.md) | Aufgaben zur Durchführung erstellen, zuweisen und verfolgen. | wenn Sie die To-dos des Elements sehen dürfen
[Katalog](Catalog.de.md) | Ein Angebot erstellen, damit man die Durchführung im Katalog buchen kann, mit Formularen für Buchungsaufträge und der Liste der Buchungsaufträge. | nur bei der Durchführung selbst, wenn die Zugangskontrolle und der Katalog V2 eingeschaltet sind
[Einstellungen](Settings/index.de.md) | Metadaten, Infos, Durchführungszeitraum, Automatisierung, Bewertung und Optionen festlegen. | immer
[Absenzen](Absences.de.md) | Die Anwesenheit aller Teilnehmer:innen der Durchführung sehen. | wenn für das Element die Absenzen eingeschaltet sind
[Reports](Reports.de.md) | Excel-Dateien nur mit den Daten dieser Durchführung erstellen. | nur bei der Durchführung selbst


## Aktionen ausserhalb der Tabs {: #actions}

Zwei Aktionen stehen nicht in einem Tab, sondern im Menü der 3 Punkte. "Element kopieren" finden Sie in der Liste am Ende einer Zeile, "Löschen" dort und zusätzlich rechts oben in einer geöffneten Durchführung.

Aktion | Wozu
---------|----------
[Element kopieren](Copy.de.md) | Eine Durchführung für den nächsten Durchgang kopieren, wahlweise mit Kursinhalten, Terminen, To-dos, Raumbuchungen und Betreuer:innen; Teilnehmer:innen übernimmt die Kopie nie.
[Löschen](Delete.de.md) | Eine Durchführung entfernen, die nicht stattfindet oder versehentlich angelegt wurde.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Allgemeine Funktionen: Infoseite >](../../learningresources/General_Functions_Infopage/index.de.md)<br>
[Infoseite: Mein Kurs >](../../learningresources/General_Functions_Infopage/My_Course.de.md)<br>
[Infoseite: Mein Bildungsprodukt >](../../learningresources/General_Functions_Infopage/My_Educational_Product.de.md)<br>
[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.de.md)<br>
[Course Planner: Produkte >](../Course_Planner_Products.de.md)

**Weiterführend**<br>
[Durchführungen: Übersicht >](Overview.de.md)<br>
[Durchführungen: Struktur >](Structure.de.md)<br>
[Durchführungen: Kursinhalt >](Content.de.md)<br>
[Durchführungen: Termine >](Events.de.md)<br>
[Durchführungen: Mitglieder >](Members.de.md)<br>
[Durchführungen: To-dos >](Todos.de.md)<br>
[Durchführungen: Katalog >](Catalog.de.md)<br>
[Durchführungen: Einstellungen >](Settings/index.de.md)<br>
[Durchführungen: Absenzen >](Absences.de.md)<br>
[Durchführungen: Reports >](Reports.de.md)<br>
[Durchführungen: Element kopieren >](Copy.de.md)<br>
[Durchführungen: Löschen >](Delete.de.md)<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)

[Zum Seitenanfang ^](#implementations)
