# Course Planner: Durchführungen [:octicons-tag-16:{ title="ab Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #implementations}

![Der Button Durchführungen in der Gruppe Produkte & Durchführungen der Einstiegsseite des Course Planners führt zur Liste aller Durchführungen](assets/course_planner_implementations_v7_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }


## Was ist eine Durchführung? {: #definition}

Ein Produkt, das aus einem oder mehreren Kursen besteht, führen Sie mehrfach durch. Jede Durchführung findet zu einer eigenen Zeit statt, und an jeder nehmen andere Teilnehmer:innen teil.

Jeder Durchführung ordnen Sie einen oder mehrere Kurse zu. Ein Kurs, den mehrere Durchführungen verwenden, ist dabei nur einmal vorhanden.

Soll ein Kurs mehrfach und dabei immer gleich verwendet werden, legen Sie ihn als Template an. OpenOlat erstellt dann für jede Durchführung einen Kurs aus dem Template (Instanziierung). Die Instanziierung lässt sich auch automatisch auf einen Zeitpunkt legen, zum Beispiel einige Tage vor Beginn einer Durchführung. Bis dahin arbeiten die Besitzer:innen des Templates noch am Kurs, während Sie das Organisatorische der Durchführung (Termine, Katalogangebot) im Course Planner schon vorbereiten.

In der Regel verwenden alle Durchführungen eines Produkts dieselben Kurse. Sie können die Inhalte aber auch je Durchführung anpassen.

Was eine Durchführung enthalten darf, bestimmt ihr Elementtyp. Den Typ wählen Sie beim Erstellen der Durchführung. Die Typen legen Systemadministrator:innen in der System-Administration fest: `Administration > Module > Course Planner > Tab "Elementtypen"`. Den Namen eines Typs vergeben sie frei. Ihre OpenOlat-Instanz kann deshalb andere Typnamen zeigen als das Bild unten.

Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs, ohne weitere Elemente darunter. Für Teilnehmende sieht sie wie ein Kurs aus: Ihre Infoseite zeigt den Kasten "Mein Kurs", siehe [Welche Infoseite Teilnehmende sehen](#participant_info_page). Ob eine Durchführung vom Typ Einzelkurs ist, entscheidet nicht der Name ihres Typs, sondern zwei Einstellungen, die jeder Elementtyp hat: "Unterelemente" steht auf "Nein" (eigenständig, ohne Unterelemente), und "Inhalt" steht auf "Einzelkurs" (nur ein Kurs). Die Tabelle der Elementtypen zeigt beide Werte in den gleichnamigen Spalten.

![Nur der Elementtyp in der letzten Zeile hat in der Spalte "Unterelemente" den Wert "Nein" und in der Spalte "Inhalt" den Wert "Einzelkurs"](assets/course_planner_implementations_element_types_v1_de.png){ class="shadow lightbox" title="Tab Elementtypen im Modul Course Planner · 2026.10.09" }

### Welche Infoseite Teilnehmende sehen {: #participant_info_page}

Teilnehmende kennen den Elementtyp einer Durchführung nicht. Sie sehen rechts auf der Infoseite einen von zwei Kästen. Die Tabelle zeigt, wann welcher Kasten erscheint und welche Schaltfläche zum Austreten darin steht:

| Kasten rechts | Erscheint auf der Infoseite | Schaltfläche zum Austreten | Wo Teilnehmende die Infoseite öffnen |
|---|---|---|---|
| "Mein Kurs" | eines Kurses oder einer Durchführung vom Typ Einzelkurs | Teilnehmende, die nicht über eine Durchführung Mitglied des Kurses sind: [Kurs verlassen](../learningresources/General_Functions_Infopage.de.md#leave_course), wenn der Kurs es erlaubt. Teilnehmende einer Durchführung vom Typ Einzelkurs: [Buchung stornieren](../learningresources/General_Functions_Infopage.de.md#cancel_booking), wenn das Angebot es erlaubt. Teilnehmende einer anderen Durchführung, die den Kurs verwendet: keine; sie öffnen die Durchführung im Katalog oder unter "Bildungsprodukte". | im Katalog oder unter `Kurse > Aktiv` über "Mehr erfahren", im Kurs über den Link "Infoseite" der Toolbar. Gehört ein Kurs zu einer Durchführung vom Typ Einzelkurs und zu keinem weiteren Element im Course Planner, öffnen die beiden letzten Wege die Infoseite der Durchführung. |
| "Mein Bildungsprodukt" | einer Durchführung, die nicht vom Typ Einzelkurs ist, nur wenn Teilnehmende stornieren können | [Buchung stornieren](../learningresources/General_Functions_Infopage.de.md#cancel_booking), wenn das Angebot es erlaubt | im Katalog, unter `Kurse > Bildungsprodukte` oder im Bereich mit dem Namen der Durchführung unter `Kurse`, jeweils über "Mehr erfahren" |

Was Teilnehmende auf der Infoseite tun, beschreibt [Allgemeine Funktionen: Infoseite](../learningresources/General_Functions_Infopage.de.md#get_started_my_course).

[Zum Seitenanfang ^](#implementations)

---


## Die Liste der Durchführungen {: #listing}

Haben Sie auf der Einstiegsseite des Course Planners den Button "Durchführungen" gewählt, gelangen Sie zu einer Liste der Durchführungen aller Produkte. Die Spalte "Produkt" zeigt, zu welchem Produkt eine Durchführung gehört.

Die Liste öffnet mit dem Tab "Relevant". Der Tab "Ausstehende Mitgliedschaften" zeigt die Durchführungen mit ausstehenden Mitgliedschaften, die Tabs "Vorbereitung", "Provisorisch", "Bestätigt", "Abgebrochen" und "Beendet" je einen Status und der Tab "Alle" die ganze Liste. Mit Filtern wie "Produkt", "Typ", "Durchführungszeitraum" oder "Belegungsstatus" grenzen Sie die Auswahl weiter ein.

![Geöffneter Filter Belegungsstatus mit den Werten Anzahl nicht festgelegt, Mindestanzahl nicht erreicht, Mindestanzahl erreicht, Freie Plätze verfügbar, Ausgebucht und Überbucht](assets/course_planner_implementations_list_v2_de.png){ class="shadow lightbox" title="Seite Durchführungen im Course Planner · 2026.09.30" }

Durchführungen anlegen, bearbeiten und löschen können Administrator:innen und Kursplaner:innen sowie Produktbesitzer:innen in ihren eigenen Produkten. Principals sehen die Durchführungen nur lesend. Die vollständige Übersicht zeigt die [Rechte-Matrix](Course_Planner/index.de.md#rights_matrix) des Course Planners.

Je nach Ihren Rechten bietet das Menü der 3 Punkte am Ende einer Zeile Aktionen wie "Element kopieren", "Mitgliederverwaltung", "Export" und "Löschen". Wie der Export funktioniert, beschreibt [Course Planner: Import / Export](Course_Planner_Import_Export/index.de.md#export_entry_points).

Häufig verwendete Filterkombinationen speichern Sie mit "Filter speichern" als eigene Voreinstellung und verwenden sie wieder. [:octicons-tag-16:{ title="ab Release 20.3 (OO-9223)" }](https://track.frentix.com/issue/OO-9223){:target="_blank"}

![Das Menü der drei Punkte rechts neben den Filtern enthält die Aktion Filter speichern, mit der eine Filterkombination als eigene Voreinstellung erhalten bleibt](assets/course_planner_implementations_list_filter_v2_de.png){ class="shadow lightbox" title="Seite Durchführungen im Course Planner · 2026.10.09" }

Über "Spalten auswählen" blenden Sie zusätzlich die standardmässig ausgeblendeten Spalten "Fachbereiche" und "Fachbereich Pfade" ein, zwischen den Spalten "Status" und "Kalender". Die Fachbereiche selbst pflegen Systemadministrator:innen in der System-Administration unter `Administration > Module > Taxonomie`. [:octicons-tag-16:{ title="ab Release 20.3.1 (OO-9392)" }](https://track.frentix.com/issue/OO-9392){:target="_blank"}

### Sammelaktion "Typ ändern" [:octicons-tag-16:{ title="ab Release 21.0 (OO-9583)" }](https://track.frentix.com/issue/OO-9583){:target="_blank"} {: #change_type}

Durch Aktivieren der Checkbox in der ersten Spalte markieren Sie mehrere Durchführungen. Oberhalb der Tabelle erscheint dann die Aktion "Typ ändern", neben den Sammelaktionen "To-dos erstellen", "Export" und "Löschen". Im Dialog wählen Sie den neuen Elementtyp und bestätigen mit "Typ ändern". Zur Wahl stehen nur Typen, die zu den markierten Elementen passen.

Dieselbe Aktion steht in der Suche des Course Planners und im Tab "Struktur" einer Durchführung zur Verfügung.

![Drei markierte Durchführungen mit der eingeblendeten Aktion «Typ ändern» und dem Dialog zur Auswahl des neuen Elementtyps](assets/course_planner_implementations_change_type_v1_de.png){ class="shadow lightbox" title="Dialog Typ ändern auf der Seite Durchführungen" }


[Zum Seitenanfang ^](#implementations)

---

## Navigation in den Durchführungen [:octicons-tag-16:{ title="ab Release 20.0 (OO-8128)" }](https://track.frentix.com/issue/OO-8128){:target="_blank"} {: #navigation}

Haben Sie in der Liste eine Durchführung geöffnet, bewegen Sie sich so in ihr und zu ihren Nachbarn:

- **Gehe zu…**: Mit dem Button rechts oben springen Sie innerhalb der Durchführung zu einem Element.

- **Pfeile**: Mit den vier Buttons mit Pfeilen rechts oben wechseln Sie. Die beiden äusseren führen zur vorherigen oder nächsten Durchführung, die beiden inneren zum vorherigen oder nächsten Element innerhalb der Durchführung. Zeigen Sie auf einen Pfeil, erscheint seine Beschriftung, etwa "Nächste Durchführung" oder "Nächstes Element".

- **Tabs**: In den Tabs konfigurieren Sie die Durchführung.

- **Überschriften**: Ein Klick auf die Überschrift eines Widgets führt direkt zum zugehörigen Tab.



![Button Gehe zu…, vier Buttons mit Pfeilen zum Wechsel zwischen Elementen und Durchführungen, die Tabs von Übersicht bis Reports und die Widget-Überschriften als Sprungziele](assets/course_planner_implementations_navigation_v3_de.png){ class="shadow lightbox" title="Kopfbereich einer geöffneten Durchführung · 2026.10.02" }


[Zum Seitenanfang ^](#implementations)


---






### Tab Übersicht [:octicons-tag-16:{ title="ab Release 20.2 (OO-8953)" }](https://track.frentix.com/issue/OO-8953){:target="_blank"} {: #tab_overview}

Wer eine Durchführung öffnet, sieht im Tab "Übersicht" auf einen Blick, wie es um Mitglieder, Termine, Kursinhalte, To-dos und Angebote im Katalog dieser Durchführung steht. Von jedem Widget gelangen Sie direkt in den zugehörigen Tab.

Das Widget "Termine" erscheint nur, wenn das Modul "Termine und Absenzen" systemweit aktiv ist, eingeschaltet in der System-Administration unter `Administration > Module > Termine / Absenzen`. Wann die Widgets "Kursinhalt" und "Katalog" erscheinen, steht beim [Kursinhalt-Widget](#widget_courses) und beim [Katalog-Widget](#widget_offers).

Wie eine Übersichtsseite aufgebaut ist und wie Sie die Widgets anordnen, ist einmal zentral beschrieben: [Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md)

![Tab Übersicht einer Durchführung mit den Widgets Mitglieder, Termine, Kursinhalt, To-do und Katalog, die den Stand der Durchführung auf einen Blick zeigen](assets/course_planner_implementations_tab_overview_v5_de.png){ class="shadow lightbox" title="Tab Übersicht einer Durchführung · 2026.12.11" }

### Termine-Widget [:octicons-tag-16:{ title="ab Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

Das Widget "Termine" zeigt die Termine der laufenden Woche ab dem gewählten Tag, beim Öffnen ab heute, eingeschränkt auf diese Durchführung und ihre untergeordneten Elemente. Es erscheint nur, wenn das Modul "Termine und Absenzen" systemweit aktiv ist.

Die Wochenleiste läuft von Montag bis Sonntag, ein Punkt unter der Tagesziffer markiert die Tage mit Terminen. Ein Klick auf einen Tag setzt den Startpunkt der Liste, ein Klick auf eine Zeile öffnet den Termin. Steht bis Sonntag kein Termin mehr an, erscheint der Hinweis "Keine Termine bis Ende der Woche" mit den Buttons "Vorheriger Termin" und "Nächster Termin". Die vollständige Beschreibung des Widgets finden Sie unter [Course Planner: Dashboard](Course_Planner_Dashboard.de.md#widget_events).

Über den Button "Alle anzeigen" gelangen Sie direkt zum Tab "Termine" dieser Durchführung.

### Mitglieder-Widget [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9243)" }](https://track.frentix.com/issue/OO-9243){:target="_blank"} {: #widget_members}

Das Widget "Mitglieder" zeigt auf einen Blick, wie voll die Durchführung ist, ob die Mindestanzahl erreicht ist, wer noch bestätigt werden muss und wer die Durchführung betreut. Wer Plätze vergibt, sieht so ohne Wechsel in den Tab "Mitglieder", ob etwas zu tun ist. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10052)" }](https://track.frentix.com/issue/OO-10052){:target="_blank"}

![Das Widget Mitglieder zeigt 8 von 12 Plätzen belegt mit dem Belegungsbalken, je eine Zeile für aktive und ausstehende Teilnehmer:innen und die übrigen Rollen sowie den Button 2 zu bestätigen](assets/course_planner_implementations_widget_members2_v4_de.png){ class="shadow lightbox" title="Mitglieder-Widget im Tab Übersicht · 2026.12.11" }

Oben steht die Kennzahl "Teilnehmer:innen". Sie zählt die aktiven und die ausstehenden Teilnehmer:innen zusammen, also auch die Personen, deren Mitgliedschaft noch bestätigt werden muss. Auch sie belegen einen Platz. Ist für die Durchführung ein Maximum gesetzt, erscheint sie als Bruch, zum Beispiel "8/12 Teilnehmer:innen". Rechts daneben steht genau ein Statustext, und zwar der erste, der zutrifft, in dieser Rangfolge:

1. "\<Anzahl\> bis Mindestanzahl" mit Info-Symbol: So viele Teilnehmer:innen fehlen noch bis zur Mindestanzahl. Dieser Text erscheint auch ohne Maximum.
2. "\<Anzahl\> überbucht" mit Warnsymbol: So viele Teilnehmer:innen sind es mehr, als die Durchführung Plätze hat.
3. "Ausgebucht": Alle Plätze sind belegt.
4. "\<Anzahl\> verbleibende Plätze" bzw. "1 verbleibender Platz": So viele Plätze sind noch frei.

Ohne Maximum steht nur dann ein Statustext, wenn die Mindestanzahl noch nicht erreicht ist.

Ist ein Maximum gesetzt, zeigt ein Balken unter der Kennzahl die Belegung: grün die aktiven, gelb die ausstehenden Teilnehmer:innen, freie Plätze bleiben leer. Solange die Mindestanzahl nicht erreicht ist, markiert eine Linie, wo sie liegt. Ist die Durchführung überbucht, steht der Überhang als roter Abschnitt hinter einer roten Linie beim Maximum. Am Balken lesen Sie ab, wie weit die Durchführung noch von der Mindestanzahl entfernt ist und wie viele Plätze nur von ausstehenden Mitgliedschaften belegt sind. Diese Plätze können noch frei werden, wenn eine Mitgliedschaft nicht bestätigt wird.

![Vier Zustände des Belegungsbalkens mit dem jeweils angezeigten Statustext: bis Mindestanzahl, verbleibende Plätze, Ausgebucht und überbucht](assets/course_planner_implementations_widget_members_occupancy_v1_de.svg){ class="shadow lightbox" title="Belegungsbalken und Statustext im Mitglieder-Widget · 2026.12.10" }

Minimum und Maximum setzen Sie in den Einstellungen der Durchführung im Feld "Anzahl Teilnehmer:innen", mit je einem Eingabefeld für "min." und "max.", siehe [Durchführung in den Einstellungen](#tab_settings_execution). Das Feld gibt es nur bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen.

Darunter listet das Widget die Personen nach Rollen, je Rolle eine Zeile mit der Anzahl: "aktive Teilnehmer:innen", "ausstehende Teilnehmer:innen", "Betreuer:innen", "Klassenlehrer:innen", "Kursbesitzer:innen" und "Elementbesitzer:innen". Jede Zeile zeigt bis zu 5 Profilbilder, die weiteren Personen fasst "+\<Anzahl\>" zusammen, ab 100 weiteren Personen "99+". Ein Häkchen kennzeichnet die aktiven, eine Sanduhr die ausstehenden Teilnehmer:innen. Gezählt werden nur Personen mit einer Rolle in der Durchführung selbst. Wer zum Beispiel nur in einem untergeordneten Element Betreuer:in ist, erscheint im Widget nicht.

Die Zeile "aktive Teilnehmer:innen" steht immer in der Liste, bei 0 mit grauem Symbol. Die Rollen "Betreuer:innen", "Klassenlehrer:innen", "Kursbesitzer:innen" und "Elementbesitzer:innen" erscheinen nur mit mindestens einer Person. Die Zeile "ausstehende Teilnehmer:innen" erscheint, sobald es ausstehende Teilnehmer:innen gibt oder die Durchführung ein Angebot hat, bei dem unter "Mitgliedschaft" die Option "Mit Bestätigung" gewählt ist, siehe [Bestätigung der Mitgliedschaft](#confirm_membership); im zweiten Fall auch mit 0 und grauem Symbol. Hat die Durchführung weder Teilnehmer:innen noch Personen in einer der übrigen Rollen, zeigt das Widget statt der Liste "Noch keine Mitglieder", auch wenn ein Angebot mit Bestätigung besteht.

Ein Klick auf eine Zeile öffnet den Tab "Mitglieder" mit genau dieser Personengruppe: die ausstehenden Teilnehmer:innen in der Ansicht "Ausstehend", alle übrigen Zeilen in der Ansicht "Aktiv", gefiltert auf die Rolle.

Gibt es ausstehende Teilnehmer:innen, erscheint in der Fusszeile der Button "\<Anzahl\> zu bestätigen". Er öffnet im Tab "Mitglieder" die Ansicht "Ausstehend" mit den Personen, deren Mitgliedschaft noch bestätigt werden muss. Wer sie bestätigt, steht unter [Bestätigung der Mitgliedschaft](#confirm_membership). Über den Button "Details" daneben gelangen Sie direkt zum Tab "Mitglieder" dieser Durchführung. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9405)" }](https://track.frentix.com/issue/OO-9405){:target="_blank"}

### Kursinhalt-Widget [:octicons-tag-16:{ title="ab Release 21.2 (OO-10100)" }](https://track.frentix.com/issue/OO-10100){:target="_blank"} {: #widget_courses}

Das Widget "Kursinhalt" zeigt auf einen Blick, ob die Durchführung ihre Kurse schon hat und in welchem Status die Kurse stehen, etwa "Vorbereitung" oder "Veröffentlicht". Oben steht die Kennzahl "\<Anzahl\> Kurse" bzw. "1 Kurs". Das Bild zeigt eine Durchführung mit zwei Kursen. Ihren Typ sehen Sie im Kopf der Durchführung unter dem Titel, hier "Lehrgang".

![Das Widget Kursinhalt zeigt die zwei Kurse einer Durchführung vom Typ Lehrgang, je mit Status und Durchführungszeitraum](assets/course_planner_implementations_widget_courses_v3_de.png){ class="shadow lightbox" title="Kursinhalt-Widget einer Durchführung vom Typ Lehrgang · 2026.12.11" }

Darunter steht je Kurs eine Zeile mit Vorschaubild, Kennzeichen, der Art des Kurses (zum Beispiel "Lernpfad"), Titel, Status und Durchführungszeitraum. Ein Klick auf die Zeile öffnet den Kurs.

Eine Durchführung kann schon geplant und im Katalog angeboten werden, bevor es ihren Kurs gibt. Arbeitet eine [Durchführung vom Typ Einzelkurs](#definition) mit einem [Kurstemplate (Kursvorlage)](#content_course_templates), erstellt OpenOlat ihren Kurs erst später aus dieser Vorlage, zum Beispiel wenn genügend Buchungsaufträge vorliegen. In OpenOlat heisst dieser Schritt "Instanziieren". Bis dahin steht im Widget die Kennzahl "0/1 Kurs": Der Kurs ist noch nicht aus der Vorlage erstellt. Die Zeile darunter zeigt das Kurstemplate mit dem Label "Template" und dem Button "Instanziieren". Sobald der Kurs da ist, steht "1/1 Kurs". Das Bild zeigt dafür eine zweite Durchführung: Unter ihrem Titel steht der Typ "Einzelkurs".

![Bei einer Durchführung vom Typ Einzelkurs ohne Kurs zeigt das Widget Kursinhalt das Kurstemplate mit dem Label Template und dem Button Instanziieren](assets/course_planner_implementations_widget_courses_template_v3_de.png){ class="shadow lightbox" title="Kursinhalt-Widget einer Durchführung vom Typ Einzelkurs · 2026.12.11" }

Der Button "Instanziieren" öffnet den Dialog "Kurs aus Template instanziieren". Dort legen Sie Titel, Kennzeichen und Durchführungszeitraum des neuen Kurses fest und bestätigen mit "Instanziieren". Die vorhandenen Termine werden dem neuen Kurs zugewiesen: Sie stehen danach im Kurs unter "Termine" und weiterhin im [Tab "Termine"](#tab_events) der Durchführung. Den Button sehen Administrator:innen, Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen. Principals sehen die Zeile ohne Button.

Hat die Durchführung keinen Kurs, zeigt das Widget "Noch kein Kurs". Bei einer Durchführung vom Typ Einzelkurs ohne Kurs und ohne Kurstemplate steht "Noch kein Kurs oder Kurstemplate".

Die Fusszeile nennt die Anzahl Kurse, bei einer Durchführung vom Typ Einzelkurs als "0 von 1 Kurs" bzw. "1 von 1 Kurs". Über den Button "Details" gelangen Sie direkt zum [Tab "Kursinhalt"](#tab_content) dieser Durchführung. [:octicons-tag-16:{ title="ab Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"}

Das Widget sehen alle, die die Kurse der Durchführung sehen dürfen: Administrator:innen, Kursplaner:innen, Produktbesitzer:innen, Elementbesitzer:innen und Principals. Erlaubt der Elementtyp der Durchführung keine Kurse, erscheint das Widget nur, wenn ihr trotzdem ein Kurs zugeordnet ist. Das kommt vor, wenn Systemadministrator:innen den Inhalt des Elementtyps nachträglich auf "Kein Inhalt" umstellen, unter `Administration > Module > Course Planner > Tab "Elementtypen"`. Weder die Sammelaktion ["Typ ändern"](#change_type) noch das Feld "Typ" in den Einstellungen bieten für eine Durchführung mit Kurs einen Typ ohne Kurse an.

### Katalog-Widget [:octicons-tag-16:{ title="ab Release 21.2 (OO-10101)" }](https://track.frentix.com/issue/OO-10101){:target="_blank"} {: #widget_offers}

Das Widget "Katalog" zeigt auf einen Blick, ob die Durchführung im internen und im externen Katalog buchbar ist und welche Angebote laufen. Oben steht für jeden Katalog eine Karte mit dem Status der Durchführung in diesem Katalog. Die Karte "Interner Katalog" erscheint immer, die Karte "Externer Katalog" nur, wenn der externe Katalog (Web-Katalog) eingeschaltet ist, in der System-Administration unter `Administration > Module > Katalog > Tab "Einstellungen"`. Eine Karte zeigt einen dieser Status:

- "Buchbar": Mindestens ein Angebot, das in diesem Katalog veröffentlicht ist, lässt sich jetzt buchen.
- "Nicht verfügbar": Kein Angebot in diesem Katalog lässt sich jetzt buchen, zum Beispiel weil es noch keines gibt oder alle Angebote "Geplant" oder "Beendet" sind.
- "Ausgebucht": Die Maximalanzahl unter "Anzahl Teilnehmer:innen" ist erreicht, ausstehende Mitgliedschaften mitgezählt. Dieser Status geht allen anderen vor.

![Das Widget Katalog zeigt, dass die Durchführung im internen und im externen Katalog buchbar ist, darunter zwei Angebote mit Angebotsart, Status und Zeitangabe, eines mit Preis](assets/course_planner_implementations_widget_offers_v2_de.png){ class="shadow lightbox" title="Katalog-Widget im Tab Übersicht · 2026.12.11" }

Darunter steht je Angebot eine Zeile. Grau steht oben die interne Bezeichnung des Angebots, darunter die Angebotsart, zum Beispiel "Frei verfügbar", "Zugangscode" oder "Rechnung". Bei Angeboten ohne Buchung oder für Gäste steht dort "Angebot ohne Buchung" bzw. "Angebot für Gäste". Den Preis zeigt das Widget nur bei Angebotsarten mit Zahlung, also "Rechnung", "PayPal Checkout" und "PayPal (veraltet)", und nur, wenn ein Preis erfasst ist.

Rechts in der Zeile steht der Status des Angebots:

- "Buchbar": Das Angebot lässt sich jetzt buchen.
- "Geplant": Der Zeitraum des Angebots hat noch nicht begonnen.
- "Beendet": Der Zeitraum des Angebots ist abgelaufen.
- "Nicht verfügbar": Der Status der Durchführung passt nicht zur Bedingung, die im Angebot unter "Verfügbar wenn" gewählt ist.

Hat das Angebot einen Zeitraum, folgt unter dem Status eine Zeitangabe: "Beginnt in \<Anzahl\> Tagen", "Endet in \<Anzahl\> Tagen", "Endet heute" oder "Beendet am" mit dem Datum. Wie Sie Angebote erstellen, in welchem Katalog sie erscheinen und wann sie verfügbar sind, steht unter [Tab Katalog](#tab_catalog) und unter [Angebote veröffentlichen](catalog2.0_angebote.de.md#offer_publish).

Hat die Durchführung noch kein Angebot, zeigt das Widget "Noch keine Angebote". Die Fusszeile nennt die Anzahl Angebote. Über den Button "Details" gelangen Sie direkt zum Tab "Katalog" dieser Durchführung.

Das Widget erscheint nur bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen. Ausserdem müssen in der System-Administration der Katalog V2 und die [Zugangskontrolle](../../manual_admin/administration/Core_functions/index.de.md#access_control) eingeschaltet sein, die Zugangskontrolle unter `Administration > Core-Konfiguration > Zugangskontrolle`. Es sehen dieselben Personen wie den Tab "Katalog": Administrator:innen, Kursplaner:innen, Produktbesitzer:innen und Principals.

### To-do-Widget [:octicons-tag-16:{ title="ab Release 21.0 (OO-9422)" }](https://track.frentix.com/issue/OO-9422){:target="_blank"} {: #widget_todos}

Das Widget "To-do" zeigt Ihnen, welche Aufgaben in dieser Durchführung anstehen. Die Kennzahlen "Meine To-dos", "Offen" und "Überfällig" führen je zur passenden Ansicht der To-dos. Über den Button "Alle anzeigen" gelangen Sie zum [Tab "To-dos"](Course_Planner_Todos.de.md#element_tab_todos) dieser Durchführung.

[Zum Seitenanfang ^](#implementations)

---


### Tab Struktur [:octicons-tag-16:{ title="ab Release 20.0 (OO-8634)" }](https://track.frentix.com/issue/OO-8634){:target="_blank"} {: #tab_structure}

Eine strukturierte Durchführung zeigt den Tab "Struktur"; den Typ wählen Sie beim Erstellen der Durchführung. In der Baumstruktur bearbeiten Sie jedes Element der Durchführung oder rufen Informationen dazu ab.

![Die Baumstruktur mit dem Menü Erstellen, dem Download, der Spalte Ref. mit Referenzierte Kurse und den Symbolspalten](assets/course_planner_implementations_tab_structure1_v2_de.png){ class="shadow lightbox" title="Tab Struktur einer Durchführung · 2026.09.28" }

Tabs nach Status und Filter wie "Status", "Typ" und "Durchführungszeitraum" grenzen die Elemente ein. Mit "Alle öffnen" und "Alle schliessen" unter der Tabelle klappen Sie die Baumstruktur ganz auf oder zu.

Die Tabelle im Tab "Struktur" bietet folgende Funktionen:

- **Erstellen**: Unter dem Button "Erstellen" legen Sie weitere Elemente direkt unter der Durchführung an. Das Menü bietet nur die Elementtypen an, die der Elementtyp der Durchführung unter "Kindelemente" zulässt, dazu "Neues Element erstellen". Festgelegt werden sie in der System-Administration unter `Administration > Module > Course Planner > Tab "Elementtypen"`. Das Produkt selbst hat keine Struktur: Sie liegt in der Durchführung und geht mit "Element kopieren" auf eine neue Durchführung über.
- **Download**: Mit dem Download-Button laden Sie die angezeigte Struktur als Excel-Datei herunter.
- **Ref.**: In dieser Spalte zeigen Sie die Inhalte an, die das Element referenziert; der Detailbereich heisst "Referenzierte Kurse".
- **Stundenpläne**: In der Spalte mit dem Kalendersymbol finden Sie die Stundenpläne der Elemente.
- **Absenzen**: In der folgenden Spalte finden Sie die Absenzen, vorausgesetzt, "Absenzmanagement" ist für das Element eingeschaltet, direkt in den Optionen der Einstellungen oder über den Elementtyp.
- **Datenerhebungsvorschau**: Sind in der System-Administration das Modul "Qualitätsmanagement" und die "Datenerhebungsvorschau" eingeschaltet, können Sie bei jedem Element zur zugeordneten Datenerhebungsvorschau springen. Beides finden Sie unter: `Administration > Module > Qualitätsmanagement`.
- **Lernfortschritt**: Die Spalte zeigt den durchschnittlichen Fortschritt aller Teilnehmer:innen über alle Lernpfadkurse dieses Elements. Herkömmliche Kurse liefern keine Daten zum Lernfortschritt.
- **3 Punkte**: Am Zeilenende finden Sie die Aktionen zu einem Element: "In neuem Tab öffnen", "Bearbeiten", "Element verschieben", ein Eintrag zum Erstellen eines Unterelements, beschriftet mit dem Elementtyp (zum Beispiel «Neues Unterelement "Modul" erstellen»), "Element kopieren", "Mitgliederverwaltung" und "Löschen".

![Das Menü der drei Punkte mit allen Aktionen zu einem Element, vom Öffnen in neuem Tab bis zum Löschen](assets/course_planner_implementations_tab_structure2_v2_de.png){ class="shadow lightbox" title="Menü der drei Punkte im Tab Struktur" }

### Ein Element verschieben [:octicons-tag-16:{ title="ab Release 20.3 (OO-8841)" }](https://track.frentix.com/issue/OO-8841){:target="_blank"}

Über die Aktion "Element verschieben" unter den 3 Punkten öffnen Sie den Dialog zum Verschieben. Das zu verschiebende Element ist darin zusammen mit seinen Unterelementen farblich hervorgehoben; diese Zeilen lassen sich nicht als Ziel auswählen.

Der Dialog zeigt jede mögliche Zielposition als Radiobutton. Nicht erlaubte Zielpositionen, etwa bei einem nicht kompatiblen Elementtyp, sind ausgegraut und nicht auswählbar.

Nach der Auswahl einer Zielposition erscheinen direkt am Element die Aktionen:

* **Oben**
* **Unten**
* **Unterelement**

Ein Klick auf "Element verschieben" verschiebt das Element.

![Die möglichen Zielpositionen als Radiobuttons mit den Aktionen Oben, Unten und Unterelement, das zu verschiebende Element farbig hervorgehoben](assets/course_planner_implementations_move_element_v2_de.png){ class="shadow lightbox" title="Dialog Element verschieben" }

[Zum Seitenanfang ^](#implementations)

---


### Tab Kursinhalt {: #tab_content}

Die Liste zeigt alle zu dieser Durchführung gehörenden Kurse mit den Spalten "Typ", "Titel", "Erstellt durch" und "Status", je nach Konfiguration auch "Zeitabschnitt". Die Spalte "Ref." nennt die Anzahl Termine eines Kurses; ein Klick auf die Zahl listet die Termine auf.

Braucht diese Durchführung abweichend von der ursprünglichen Struktur weitere Kurse, fügen Sie sie mit dem Button "Kurs hinzufügen" rechts oben hinzu.

Der Dialog "Kurs hinzufügen" bietet nur Kurse mit dem Verwendungszweck "Verwendung im Course Planner" an. Davon zeigt er Ihre eigenen Kurse, Kurse, die für die Organisation des Produkts oder eine ihrer Unterorganisationen freigegeben sind, und Kurse, die Sie über eine Rolle in der Organisation des Kurses verwalten. Er öffnet auf dem Tab "Meine Kurse". Kurse anderer Besitzer:innen finden Sie im Tab "Suche". Fehlt ein Kurs, meldet OpenOlat keinen Grund. Die drei Bedingungen und was Sie bei einem fehlenden Kurs tun, finden Sie hier:<br>
[Welche Kurse der Dialog "Kurs hinzufügen" zeigt >](../../manual_how-to/course_planner_courses/course_planner_courses.de.md#add_course_dialog)<br>
[Einstellung in den Kursen des Produkts >](Course_Planner_Products.de.md#course_settings)

Ist es der erste Kurs der Durchführung, ordnet OpenOlat die bestehenden Termine der Durchführung diesem Kurs zu und meldet "Der Kurs wurde erfolgreich hinzugefügt und die bestehenden Termine dem Kurs zugeordnet." Im Kurs schaltet OpenOlat dabei die Termin- und Absenzenverwaltung ein, falls sie noch ausgeschaltet ist.

Einen einzelnen Kurs entfernen Sie aus dieser Durchführung über "Entfernen" unter den 3 Punkten am Ende seiner Zeile.<br>
Um mehrere Kurse zu entfernen, markieren Sie sie mit den Checkboxen der ersten Spalte. Dann erscheinen über der Liste die Buttons "Status ändern" und "Entfernen".

![Zwei markierte Kurse und darüber die Buttons Status ändern und Entfernen, rechts oben der Button Kurs hinzufügen](assets/course_planner_implementations_tab_content_v2_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung · 2026.09.30" }

### Automatisch gesteuerte Kursinhalte [:octicons-tag-16:{ title="ab Release 20.0 (OO-8467)" }](https://track.frentix.com/issue/OO-8467){:target="_blank"} {: #content_automation}

Steuern Automatisierungsregeln den Inhalt dieser Durchführung, erscheint oberhalb der Liste der Abschnitt "Übersicht Automatisierung". Aufgeführt sind nur aktive Regeln, die den Inhalt betreffen. Zu jeder Regel sehen Sie die Art der Regel, also "Instanziierung" oder den Zielstatus, dazu das Datum der geplanten Ausführung und die Bedingung, die die Ausführung auslöst. Über den Link "Einstellungen" wechseln Sie direkt zur [Konfiguration der Automatisierung](#tab_settings_automation).

![Die Infobox Übersicht Automatisierung mit Art, geplantem Ausführungsdatum und auslösender Bedingung je Regel sowie dem Link Einstellungen](assets/course_planner_implementations_tab_content_automation_v1_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung" }

### Kurstemplates als Kursinhalt [:octicons-tag-16:{ title="ab Release 20.0 (OO-8424)" }](https://track.frentix.com/issue/OO-8424){:target="_blank"} {: #content_course_templates}

Steht beim Elementtyp der Durchführung "Inhalt" auf "Einzelkurs", können Sie auch ein Kurstemplate hinzufügen, das erst später instanziiert wird. Während der Planung im Course Planner ist der Kurs damit nur angekündigt, aber noch nicht hinzugefügt. Erst wenn die Durchführung tatsächlich stattfindet, zum Beispiel weil genügend Buchungsaufträge vorliegen, entsteht der Kurs aus dem Template und kommt zur Durchführung hinzu (Instanziierung).

Ein Template empfiehlt sich für einen Kurs, der immer gleich wiederkehrt.

![Der Abschnitt Kurstemplate unterhalb der noch leeren Kursliste, mit dem Button Kurstemplate hinzufügen für ein Kurstemplate, das später instanziiert wird](assets/course_planner_implementations_tab_content_template1_v2_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung · 2026.09.30" }

Die Buttons "Kurs hinzufügen" und "Kurstemplate hinzufügen" werden inaktiv, sobald die Anzahl Kurse oder Templates hinzugefügt ist, die dem gewählten Durchführungstyp entsprechen.

#### Erstellung von Kurstemplates {: #create_course_templates}

Ein Kurs wird zum Kurstemplate, wenn Sie in seinen Einstellungen den Verwendungszweck "Template" wählen:<br>
`Kurs > Administration > Einstellungen > Tab Freigabe > Abschnitt Verwendung`<br>
Ein Template hat keine eigene Mitgliederverwaltung, weil Sie die Mitglieder je Durchführung im Course Planner hinzufügen.


!!! info "Wichtig"

    OpenOlat kopiert das Template. Ändern Sie das Template später, bleiben die bereits erstellten Kopien unverändert.

[Zum Seitenanfang ^](#implementations)

---


### Tab Termine [:octicons-tag-16:{ title="ab Release 20.0 (OO-8064)" }](https://track.frentix.com/issue/OO-8064){:target="_blank"} {: #tab_events}

Im Tab "Termine" sehen und planen Sie die Termine dieser Durchführung. Ausführlich beschreibt das die Seite [Course Planner: Termine](Course_Planner_Events.de.md#events_of_an_implementation).

- **Tabs und Filter**: Bestehen viele Termine, helfen die Tabs "Alle", "Relevant", "Heute", "Bevorstehend", "Vergangene", "Ohne Dozenten", "Pendent" und "Abgeschlossene" sowie die Filter oberhalb der Tabelle, den Überblick zu behalten.
- **Alle Ebenen**: Kann der Elementtyp der Durchführung Unterelemente enthalten, zeigt "Alle Ebenen" auch die Termine der untergeordneten Elemente, "Diese Ebene" nur die Termine dieses Elements.
- **Ansicht**: Rechts über der Tabelle wechseln Sie zwischen Tabellenansicht und Zeitansicht.
- **Termin hinzufügen**: Mit dem Button fügen Sie der Durchführung einen neuen Termin hinzu.
- **Details**: Ein Klick auf das + am Anfang einer Zeile zeigt die Details des Termins.
- **Importieren**: Viele Termine übernehmen Sie aus einer Excel-Datei. Klicken Sie dazu auf den kleinen Pfeil neben dem Button "Termin hinzufügen".
- **Kopieren**: Mit "Kopieren" im 3-Punkte-Menü eines Termins oder über der Liste kopieren Sie einzelne Termine samt Räumen, siehe [Termine kopieren](Course_Planner_Events.de.md#copy_events). Eine ganze Durchführung mit ihren Terminen kopieren Sie dagegen mit "Element kopieren", siehe [Kopieren einer Durchführung](#copy). [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9744)" }](https://track.frentix.com/issue/OO-9744){:target="_blank"}

Wird ein Termin einem Kurs zugeordnet, schaltet OpenOlat im Kurs die Termin- und Absenzenverwaltung ein, falls sie noch ausgeschaltet ist. Kursbesitzer:innen finden den Termin danach im Kurs unter `Kurs > Administration > Termine und Absenzen`, Betreuer:innen über das Icon "Termine" in der Kurs-Toolbar. Wann OpenOlat die Funktion nicht selbst einschaltet, beschreibt [Kurseinstellungen - Tab Durchführung](../learningresources/Course_Settings_Execution.de.md#lecture_enabled). [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9711)" }](https://track.frentix.com/issue/OO-9711){:target="_blank"}

![Die Umschalter Alle Ebenen und Diese Ebene über der Terminliste, rechts der Button Termin hinzufügen mit dem Pfeil für den Import](assets/course_planner_implementations_tab_events_v2_de.png){ class="shadow lightbox" title="Tab Termine · 2026.09.30" }


[Zum Seitenanfang ^](#implementations)

---


### Tab Mitglieder [:octicons-tag-16:{ title="ab Release 20.3 (OO-8514)" }](https://track.frentix.com/issue/OO-8514){:target="_blank"} {: #tab_members}

![Ein Notiz-Symbol in der Mitgliederliste zeigt, bei welcher Teilnehmer:in ein Kommentar zur Buchung vorliegt](assets/course_planner_implementations_tab_members_v2_de.png){ class="shadow lightbox" title="Tab Mitglieder · 2026.09.30" }

An jeder Durchführung eines Produkts nehmen andere Teilnehmer:innen teil. Deshalb werden Teilnehmer:innen Mitglieder einer bestimmten Durchführung, nicht einzelner Kurse und nicht des Produkts. Sie bestimmen, ob sie Mitglieder der gesamten Durchführung oder nur eines Elements darunter werden, siehe [Tab Struktur](#tab_structure).

Über der Mitgliederliste wählen Sie, welche Personen die Liste zeigt. "Aktiv" zeigt die heutigen Mitglieder, "Ausstehend" die Personen mit einer ausstehenden Mitgliedschaft und "Mitglieder-Historie" jede Änderung einer Mitgliedschaft mit Datum. "Nichtmitglieder" zeigt Personen, deren Mitgliedschaft in dieser Durchführung beendet ist, zum Beispiel weil sie entfernt wurden oder ihre Mitgliedschaft abgelehnt oder storniert wurde. Wer eine ausstehende Mitgliedschaft hat, steht nicht dort, sondern unter "Ausstehend".

Kann eine Person doch nicht teilnehmen, stornieren Sie ihre Buchung mit "Buchung stornieren" unter den 3 Punkten am Ende ihrer Zeile. Die Aktion erscheint, wenn die Person einen Buchungsauftrag hat, also nur in der Durchführung selbst, und wirkt unabhängig davon, ob das Angebot Teilnehmenden das Stornieren erlaubt, siehe [Angebotskonzepte: Stornieren durch die Verwaltung](../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation_management).

In der Mitgliederliste zeigt ein Notiz-Symbol in der Spalte "Teilnehmer:inkommentar", ob zur Buchung ein Kommentar der Teilnehmer:in vorliegt; auch der Spaltenkopf zeigt nur das Symbol. Ein Klick darauf öffnet den Kommentar. Dieselbe Angabe führt die Tabelle der Buchungsaufträge im Tab Katalog in der Spalte "Kommentar Teilnehmer:in" [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9484)" }](https://track.frentix.com/issue/OO-9484){:target="_blank"}.

In der Mitgliederliste sehen Sie auch, unter welcher Nummer die Buchhaltung eine Person führt. Die Spalte "Debitorennummer" ist standardmässig ausgeblendet, Sie blenden sie über "Spalten auswählen" ein. Werte zeigt die Spalte nur, wenn die [Debitorennummer](../../manual_admin/administration/Modules_Organisations.de.md#customer_number) im Modul Organisationen eingeschaltet ist. Ist für eine Person eine Debitorennummer erfasst, zeigen auch die Details ihrer Mitgliedschaft die Nummer. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}

Wer die Buchung einer Person prüfen will, öffnet die Details ihrer Mitgliedschaft in der Mitgliederliste. Bei Teilnehmer:innen zeigen die Details ihre Buchungsaufträge, also ihre Buchungen über ein Angebot. Ist die Mitgliedschaft ausstehend und der Buchungsauftrag weder storniert noch ausgebucht, steht dort zudem der Button "Buchung stornieren". Beides erscheint nur, wenn Sie die Durchführung selbst geöffnet haben: Angebote gibt es nur für die ganze Durchführung, deshalb wird immer sie gebucht. Eine Mitgliedschaft in einem Element darunter weisen Sie dagegen selbst zu, ohne Buchungsauftrag. Haben Sie ein Element geöffnet, etwa ein Modul, wechseln Sie mit [Gehe zu…](#navigation) zur Durchführung.

Hat die Person ein Angebot mit [Formularen für Buchungsaufträge](#booking_order_forms) gebucht, zeigt die Detailansicht unterhalb der Buchungsaufträge den Abschnitt "Formulare für Buchungsaufträge". Die Tabelle führt je Formular Titel, Kennzeichen, Schrittname, Buchungsauftrag, Status und Abgabedatum. Mit "Formular ansehen" öffnen Sie die Antworten, mit "Formular bearbeiten" korrigieren Sie sie, solange das Formular den Status "Offen" oder "Abgeschlossen" hat.

![Der Abschnitt Formulare für Buchungsaufträge unterhalb der Buchungsaufträge, mit zwei abgeschlossenen Formularen samt Schrittname, Buchungsauftrag und Abgabedatum](assets/course_planner_implementations_member_details_forms_v1_de.png){ class="shadow lightbox" title="Detailansicht einer Mitgliedschaft im Tab Mitglieder · 2026.09.28" }

Als Mitglieder des Produkts wären Teilnehmer:innen in allen Durchführungen dieses Produkts dabei. Deshalb nimmt ein Produkt nur Besitzer:innen als Mitglieder auf, keine Teilnehmer:innen.

!!! info "Mitgliederverwaltung im Course Planner"
    Weil Sie die Mitglieder im Course Planner in der Durchführung verwalten, gibt es in den Einstellungen der Kurse den Verwendungszweck "Verwendung im Course Planner":<br>
    `Kurs > Administration > Einstellungen > Tab Freigabe > Abschnitt Verwendung`

Ein Kurs mit diesem Verwendungszweck hat keine eigene Mitgliederverwaltung. Seine Mitglieder verwalten Sie ausschliesslich in der Durchführung im Course Planner.

### Tab Mitglieder > Mitglieder hinzufügen {: #add_members}

Um Teilnehmer:innen zu einer Durchführung als Mitglieder hinzuzufügen, verwenden Sie:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Mitglieder > Button "Teilnehmer:innen hinzufügen"`

![Der Button Teilnehmer:innen hinzufügen rechts über der Mitgliederliste, mit dem der Assistent zur Aufnahme startet](assets/course_planner_implementations_add_member_v2_de.png){ class="shadow lightbox" title="Tab Mitglieder einer Durchführung · 2026.10.02" }

Der Assistent führt durch die Schritte "Benutzersuche", "Buchungsauftrag", "Mitgliedschaft", "Übersicht" und "Benachrichtigung". Den Schritt "Buchungsauftrag" gibt es nur, wenn die Durchführung Angebote hat.

Im Schritt "Buchungsauftrag" wählen Sie das Angebot, über das die Teilnehmer:innen aufgenommen werden. Verwendet dieses Angebot Formulare, folgt für jedes Formular ein eigener Schritt, beschriftet mit seinem Schrittnamen. Diese Schritte liegen zwischen den Schritten "Buchungsauftrag" und "Mitgliedschaft" und erscheinen, sobald Sie den Schritt "Buchungsauftrag" mit "Weiter" verlassen. Sie füllen die Formulare einmal aus, OpenOlat speichert die Antworten für jede ausgewählte Person an deren eigenem Buchungsauftrag. Die Option "Ohne Buchungsauftrag" erscheint nur, wenn die Durchführung im Tab Katalog auf [Ohne Buchungsauftrag zulässig](#tab_catalog_settings) steht. Mit dieser Option entsteht kein Buchungsauftrag, und es folgen keine Schritte für Formulare.

![Zwei Schritte für Formulare zwischen den Schritten Buchungsauftrag und Mitgliedschaft](assets/course_planner_implementations_add_member_forms_v1_de.png){ class="shadow lightbox" title="Schritt eines Formulars im Assistenten Teilnehmer:innen hinzufügen · 2026.10.02" }

### Tab Mitglieder > Einladung und Mitgliedschaftsanfragen [:octicons-tag-16:{ title="ab Release 20.3 (OO-9156)" }](https://track.frentix.com/issue/OO-9156){:target="_blank"} {: #invitation_flow}

Wenn Teilnehmer:innen einer Durchführung zugewiesen werden, erhalten sie je nach Kontext eine Systembenachrichtigung per E-Mail:

- **Kurs**: Benachrichtigung mit Link in den Kursbereich
- **Produkt**: Benachrichtigung mit Link in den Kursbereich
- **Gruppe**: Benachrichtigung mit Link in den Gruppenbereich

Im Kursbereich, im Gruppenbereich sowie direkt auf der Infoseite des Kurses oder der Durchführung erscheint die Hinweisbox "Anfragen zur Mitgliedschaft akzeptieren". Teilnehmer:innen können die Anfrage dort annehmen oder ablehnen. Eine Annahme ist an allen drei Stellen gleichermassen möglich. Mit "Später" schliessen sie die Hinweisbox, ohne zu entscheiden.

![Die Hinweisbox Anfragen zur Mitgliedschaft akzeptieren mit den Aktionen Details, Akzeptieren und Ablehnen](assets/course_planner_implementations_accept_membership_v1_de.png){ class="shadow lightbox" title="Kursbereich einer eingeladenen Person" }

!!! info "Wichtig"

    Ob eine Bestätigung durch die eingeladenen Personen erforderlich ist, hängt von der Konfiguration der Reservierungspflicht ab. Details dazu finden Sie im Abschnitt zur Bestätigung der Mitgliedschaft weiter unten.

Für Systemadministrator:innen: [Systemweite Konfiguration der Einladung >](../../manual_admin/administration/Modules_Groups.de.md#accept_membership)

### Tab Mitglieder > Bestätigung der Mitgliedschaft {: #confirm_membership}

Sollen Linienvorgesetzte oder Ausbildungsverantwortliche über eine Teilnahme entscheiden, braucht es eine Buchung über ein Angebot. Wählen Sie im [Angebot](../../manual_user/area_modules/catalog2.0_angebote.de.md) der Durchführung unter "Mitgliedschaft" die Option "Mit Bestätigung". Wer über dieses Angebot gebucht wird, erhält eine ausstehende Mitgliedschaft. Linienvorgesetzte und Ausbildungsverantwortliche mit den nötigen Rechten akzeptieren sie im Coaching oder lehnen sie ab, siehe [Ausstehende Mitgliedschaften genehmigen](Coaching_Pending_Memberships.de.md#linemanager_educationmanager_confirm_membership). Bei Bezahlung mit PayPal gibt es diese Option nicht: Dort ist die Buchung mit der Zahlung sofort abgeschlossen.

Fügen Sie Teilnehmer:innen selbst hinzu, gilt dasselbe, wenn Sie im Assistenten im Schritt "Buchungsauftrag" ein solches Angebot wählen. Der Schritt "Mitgliedschaft" bietet dann keine eigene Wahl zur Bestätigung.

Wählen Sie im Schritt "Buchungsauftrag" die Option "Ohne Buchungsauftrag", entscheiden Sie im Schritt "Mitgliedschaft" zwischen "Standard" und "Mit Bestätigung". Mit "Standard" ist die Mitgliedschaft sofort aktiv. Mit "Mit Bestätigung" legen Sie unter "Bestätigung durch" fest, ob "Administrative Rollen" oder die "Teilnehmer:in" selbst bestätigt, und unter "Bestätigung bis" das Datum, bis zu dem die Bestätigung erfolgen muss. Eine so entstandene ausstehende Mitgliedschaft hat keinen Buchungsauftrag. Sie erscheint deshalb nicht im Coaching, und Linienvorgesetzte oder Ausbildungsverantwortliche können sie dort nicht bestätigen.

![Die Wahl zwischen Standard und Mit Bestätigung, dazu Bestätigung durch administrative Rollen und das Feld Bestätigung bis](assets/course_planner_implementations_confirm_member_v1_de.png){ class="shadow lightbox" title="Schritt Mitgliedschaft des Assistenten Teilnehmer:innen hinzufügen" }


[Zum Seitenanfang ^](#implementations)

---


### Tab Katalog [:octicons-tag-16:{ title="ab Release 20.0 (OO-8236)" }](https://track.frentix.com/issue/OO-8236){:target="_blank"} {: #tab_catalog}

Soll man eine Durchführung im Katalog buchen können, erstellen Sie dafür ein [Angebot](../../manual_user/area_modules/catalog2.0_angebote.de.md), wie für jeden Katalogeintrag.

Bei den Angebotsarten "Frei verfügbar" und "Zugangscode" legen Sie im Angebot mit dem Schalter "Stornierbar" fest, ob Teilnehmende ihre Buchung selbst stornieren dürfen, jederzeit oder nur bis zum Beginndatum, siehe [Angebotskonzepte: Stornierung](../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}


Der Teilbereich "Angebote" zeigt von oben nach unten die Übersicht, die Einstellungen, die Angebote mit dem Button "Angebot hinzufügen" und die Formulare für Buchungsaufträge.

![Die Übersicht, der Abschnitt Einstellungen und die Angebote einer Durchführung mit dem Button Angebot hinzufügen](assets/course_planner_implementations_tab_catalog1_v2_de.png){ class="shadow lightbox" title="Teilbereich Angebote im Tab Katalog · 2026.09.28" }

Um potenzielle Teilnehmer:innen auf ein Angebot im Katalog aufmerksam zu machen, verschicken Sie einen Direktlink auf das Angebot, zum Beispiel per E-Mail. Sie finden die Links in der Übersicht der Angebote, Zeile "Zugang", Link "Links" (je Durchführung im Tab Katalog). Der Dialog "Links" führt je einen Direktlink für den externen und den internen Katalog. Neben jedem Link stehen die Schaltflächen "In Zwischenablage kopieren" und "QR-Code anzeigen", siehe [Links kopieren und als QR-Code weitergeben](../basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

![Dialog Links mit je einem Direktlink für den externen und den internen Katalog, je mit den Schaltflächen zum Kopieren und für den QR-Code; beim externen Katalog ist der QR-Code eingeblendet](assets/course_planner_implementations_tab_catalog3_v3_de.png){ class="shadow lightbox" title="Dialog Links im Tab Katalog · 2026.11.09" }

### Tab Katalog > Einstellungen {: #tab_catalog_settings}

Im Abschnitt "Einstellungen" unter der Übersicht legen Sie fest, ob jede Teilnahme an dieser Durchführung über ein Angebot gebucht sein muss und wie weit vorne die Durchführung im Katalog erscheint.

- **Buchung**: Die Einstellung legt fest, ob beim Hinzufügen von Teilnehmer:innen im Course Planner zwingend eine Buchung über ein Angebot nötig ist. Mit "Ohne Buchungsauftrag zulässig" (Standard) bietet der Assistent im Tab Mitglieder auch die Aufnahme ohne Angebot an. Mit "Buchungsauftrag erforderlich" fehlt diese Möglichkeit, jede Aufnahme läuft über ein Angebot. Die Einstellung gilt für die ganze Durchführung, nicht für ein einzelnes Angebot.
- **Katalog-Priorität bei Sortierung**: Die Priorität bestimmt, wie weit vorne ein Angebot im Katalog erscheint. Über den Button "Bearbeiten" neben dem Wert passen Sie sie an. Die Zeile erscheint nur, wenn die "Sortierung nach Priorität" in der System-Administration eingeschaltet ist: `Administration > Module > Katalog > Tab "Einstellungen"`. [Mehr zur Sortierung nach Priorität >](catalog2.0_sort_offers.de.md#sorting_microsites_define_priority)

![Die Auswahl Buchung mit Ohne Buchungsauftrag zulässig und Buchungsauftrag erforderlich, darunter die Katalog-Priorität bei Sortierung mit dem Button Bearbeiten](assets/course_planner_implementations_tab_catalog_settings_v1_de.png){ class="shadow lightbox" title="Abschnitt Einstellungen im Tab Katalog · 2026.09.28" }

### Tab Katalog > Formulare für Buchungsaufträge [:octicons-tag-16:{ title="ab Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #booking_order_forms}

Braucht eine Durchführung beim Buchen mehr als Name und Rechnungsadresse, etwa Essenswünsche, Vorkenntnisse oder eine Mitgliedernummer, holen Formulare diese Informationen beim Buchen eines Angebots ein. Pro Angebot legen Sie fest, welche Formulare zum Einsatz kommen und in welcher Reihenfolge. So kann ein Angebot für Berufstätige andere Fragen stellen als ein Angebot derselben Durchführung für Studierende. Die Antworten liegen danach an drei Orten: beim Formular in der Durchführung, beim Buchungsauftrag und bei der Mitgliedschaft der Person.

Als Formular dient eine [Formular-Lernressource](../learningresources/Form/index.de.md). Den Abschnitt gibt es nur bei Durchführungen im Course Planner, nicht bei Angeboten eines Kurses oder einer anderen Lernressource. Angebote der Angebotsart PayPal Checkout verwenden keine Formulare. Formulare hinzufügen, verwenden und entfernen können alle, die die Durchführung bearbeiten dürfen; die Rollen nennt die [Rechte-Matrix](Course_Planner/index.de.md#rights_matrix).

Ein Formular kommt in zwei Stufen zum Einsatz. Zuerst fügen Sie es der Durchführung hinzu, danach schalten Sie es im einzelnen Angebot ein. Ein hinzugefügtes Formular allein wird beim Buchen noch nicht verlangt.

### Formular hinzufügen {: #booking_order_forms_add}

Den Abschnitt "Formulare für Buchungsaufträge" finden Sie unterhalb der Angebote:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Angebote > Button "Formular hinzufügen"`

Zur Auswahl stehen Formular-Lernressourcen mit dem Verwendungszweck "Einbindung", auf die Sie im Autorenbereich zugreifen können. Der Dialog öffnet mit Ihren "Favoriten"; alle anderen Formulare finden Sie unter "Meine Einträge" oder "Suche". Das gewählte Formular steht danach allen Angeboten der Durchführung zur Verfügung, verwendet wird es noch in keinem.

![Die Formulare mit Schrittname, Position je Angebot und den Zählern je Status, dazu Daten exportieren und Formular hinzufügen](assets/course_planner_implementations_tab_catalog_forms_v1_de.png){ class="shadow lightbox" title="Abschnitt Formulare für Buchungsaufträge im Tab Katalog · 2026.09.28" }

Die Tabelle führt je Formular:

- **Titel** und "Kennzeichen" der Formular-Lernressource.
- **Schrittname**: die Beschriftung, unter der das Formular beim Buchen als Schritt erscheint. Beim Hinzufügen übernimmt OpenOlat den Titel des Formulars. Ein Klick auf den Schrittnamen öffnet "Schrittname bearbeiten"; das Feld darf nicht leer bleiben.
- **Angebot**: je Angebot der Durchführung eine Spalte, beschriftet mit der internen Bezeichnung des Angebots oder, wenn keine gesetzt ist, mit der Angebotsart. Verwendet das Angebot das Formular, steht dort seine Position.
- **#Offen, #Abgeschlossen, #Storniert**: die Anzahl der Formulare je Status. "Offen" ist ein Formular, das zu einem Buchungsauftrag gehört, aber noch nicht ausgefüllt ist. "Abgeschlossen" ist ein ausgefülltes Formular. "Storniert" wird ein Formular, wenn sein Buchungsauftrag storniert wird.

Die Ansichten "Verwendet" und "Nicht verwendet" grenzen die Liste auf Formulare ein, die mindestens ein Angebot verwendet oder keines. Unter den 3 Punkten am Zeilenende öffnet "Formular öffnen" die Formular-Lernressource, "Formular entfernen" nimmt das Formular aus der Durchführung.

### Formular im Angebot verwenden {: #booking_order_forms_offer}

Damit ein Formular beim Buchen verlangt wird, schalten Sie es im Angebot ein. Öffnen Sie dazu das Angebot zum Bearbeiten. Hat die Durchführung Formulare, zeigt der Dialog den Abschnitt "Formulare für Buchungsaufträge". Dort legen Sie fest, welche Formulare für das Angebot verwendet werden und in welcher Reihenfolge.

- **Verwenden**: Der Schalter nimmt das Formular in dieses Angebot auf. Er steht zunächst auf aus.
- **Position**: Mit den Pfeilen bestimmen Sie die Reihenfolge der verwendeten Formulare und damit die Reihenfolge der Schritte beim Buchen.
- **Titel, Kennzeichen und Schrittname** dienen der Orientierung. Den Schrittnamen ändern Sie in der Tabelle der Durchführung.

OpenOlat übernimmt die Änderungen, wenn Sie das Angebot speichern.

![Zwei verwendete Formulare mit eingeschaltetem Schalter Verwenden und den Pfeilen für die Position, darunter ein nicht verwendetes Formular](assets/course_planner_implementations_offer_forms_v1_de.png){ class="shadow lightbox" title="Abschnitt Formulare für Buchungsaufträge im Dialog eines Angebots · 2026.09.28" }

Haben bereits Personen das Angebot gebucht, legt OpenOlat beim Einschalten für ihre Buchungsaufträge je ein Formular mit dem Status "Offen" an. Diese Personen zählen unter "#Offen", bis jemand das Formular über "Formular bearbeiten" ausfüllt.

### Formulare beim Buchen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"} {: #booking_order_forms_booking}

Bucht eine Person ein Angebot, das Formulare verwendet, führt OpenOlat sie durch einen Assistenten. Jedes Formular ist ein eigener Schritt, beschriftet mit dem Schrittnamen und in der Reihenfolge der Position. Das gilt für die Angebotsarten Frei verfügbar, Zugangscode und Rechnung. Die Buchung ist erst abgeschlossen, wenn alle Formulare ausgefüllt sind; die Antworten stehen danach mit dem Status "Abgeschlossen" beim Buchungsauftrag. Auch beim [Hinzufügen von Teilnehmer:innen](#add_members) im Tab Mitglieder erscheinen die Formulare des gewählten Angebots als Schritte. Wie die buchende Person den Assistenten durchläuft, beschreibt [Buchung mit Formularen als Assistent](catalog2.0_angebote.de.md#offer_booking_wizard).

### Antworten ansehen und exportieren {: #booking_order_forms_answers}

Klappen Sie in der Tabelle der Durchführung die Zeile eines Formulars auf, erscheinen alle Personen mit Angebot, Buchungsauftrag, Status und Abgabedatum. Die Ansichten "Offen", "Abgeschlossen" und "Storniert" und der Filter "Status" grenzen die Liste ein. "Formular öffnen" öffnet die Formular-Lernressource in einem neuen Browser-Tab, "Exportieren" lädt die Antworten dieses einen Formulars herunter.

![Die aufgeklappte Zeile eines Formulars mit den Personen, ihrem Angebot, Buchungsauftrag, Status und Abgabedatum und den Ansichten Offen, Abgeschlossen und Storniert](assets/course_planner_implementations_tab_catalog_forms_details_v1_de.png){ class="shadow lightbox" title="Aufgeklapptes Formular im Abschnitt Formulare für Buchungsaufträge · 2026.09.28" }

"Formular ansehen" zeigt das ausgefüllte Formular. Darüber stehen die Durchführung und die Person sowie Angebot, Buchungsauftrag, Abgabedatum und Status. "Formular bearbeiten" unter den 3 Punkten korrigiert die Antworten, solange das Formular den Status "Offen" oder "Abgeschlossen" hat. Ein storniertes Formular lässt sich nur ansehen.

![Ein ausgefülltes Formular, darüber die Durchführung und die Person sowie Angebot, Buchungsauftrag, Abgabedatum und Status](assets/course_planner_implementations_form_view_v1_de.png){ class="shadow lightbox" title="Ansicht eines ausgefüllten Formulars · 2026.09.28" }

"Daten exportieren" oberhalb der Tabelle lädt die Antworten aller angezeigten Formulare herunter. Je Formular entsteht eine Excel-Datei mit den Blättern "Antwort - Abgeschlossen" und "Antwort - Alle". Bei mehreren Formularen, bei einem Formular mit dem Element "Datei hochladen" oder bei konfiguriertem PDF-Service erhalten Sie eine ZIP-Datei. Sie enthält die Excel-Dateien, die hochgeladenen Dateien und bei konfiguriertem PDF-Service jedes Formular als PDF.

Dieselben Formulare mit Status und Abgabedatum führen auch die Detailansicht eines [Buchungsauftrags](#tab_catalog_booking_orders) und die Detailansicht einer [Mitgliedschaft](#tab_members).

### Formular deaktivieren oder entfernen {: #booking_order_forms_remove}

Ein Formular lässt sich auf zwei Arten aus dem Buchen nehmen. Sie unterscheiden sich darin, was mit den abgegebenen Formularen geschieht:

- **Verwenden ausschalten** im Dialog des Angebots: Das Formular wird bei der Buchung dieses Angebots nicht mehr verwendet. Die abgegebenen Formulare bleiben bestehen. Liegen bereits abgegebene Formulare vor, bestätigen Sie den Schritt im Dialog "Formular deaktivieren".
- **Formular entfernen** in der Tabelle der Durchführung: Das Formular verlässt die Durchführung und alle ihre Angebote. OpenOlat löscht die abgegebenen Formulare.

!!! danger "Achtung"
    "Formular entfernen" löscht alle abgegebenen Formulare dieses Formulars. Sollen die Antworten erhalten bleiben, schalten Sie stattdessen "Verwenden" in den Angeboten aus oder exportieren Sie die Daten vorher.

### Tab Katalog > Buchungsaufträge [:octicons-tag-16:{ title="ab Release 20.0 (OO-8318)" }](https://track.frentix.com/issue/OO-8318){:target="_blank"} {: #tab_catalog_booking_orders}

Hat die Durchführung Angebote, finden Sie die Buchungsaufträge und ihre Details im Tab "Katalog" im Teilbereich "Buchungsaufträge".

Die Tabs "Alle", "Offen", "Erledigt", "Bezahlt", "Storniert" und "Fehler" sowie die Filter "Status", "Angebotstyp" und "Angebot" grenzen die Liste ein. Ist die Angebotsart Rechnung verfügbar, kommen die Tabs "Angepasster Preis" und "Adressvorschlag" dazu. "Angepasster Preis" zeigt die Aufträge, deren Preis oder Stornogebühr vom Angebot abweicht, etwa nach "Preis ändern". "Adressvorschlag" zeigt die Aufträge, deren Rechnungsadresse die Person beim Buchen mit "Andere Organisationsadresse" selbst eingegeben hat, statt eine hinterlegte Adresse ihrer Organisation zu wählen. Was die Status bedeuten, welcher Tab welche Status zeigt und was bei welchem Status zu tun ist, beschreibt [Angebotsarten: Status der Buchungsaufträge](../learningresources/Offer_Types.de.md#order_status). Mit "Buchungsaufträge herunterladen" erhalten Sie die Buchungsaufträge der Durchführung als Excel-Datei. Sie enthält dieselben Spalten wie der [Report Buchungsaufträge](Reports_BookingOrders.de.md), bei eingeschalteter [Debitorennummer](../../manual_admin/administration/Modules_Organisations.de.md#customer_number) also auch die drei Spalten zur Debitorennummer.

Das Menü am Ende einer Zeile steht bei Aufträgen über "Rechnung" und bietet je nach Status des Auftrags andere Aktionen. Bei einem Auftrag im Status "Offen" mit Preis sind das «Auf "Bezahlt" setzen» und "Preis ändern", bei einem Auftrag im Status "Bezahlt" «Auf "Offen" setzen». Hat der Auftrag keinen Preis, fehlen diese Aktionen. Liegt eine Rechnungsadresse oder ein Adressvorschlag vor, ändern Sie bei einem Auftrag im Status "Offen" mit "Rechnungsadresse ändern" die Adresse. "Buchungsauftrag ausbuchen" steht bei jedem Auftrag im Status "Offen" zur Verfügung, "Stornogebühr ändern" bei einem stornierten Auftrag mit Stornogebühr. Markieren Sie mehrere Aufträge, setzen Sie die Aufträge über "Rechnung" darunter mit den Buttons «Auf "Bezahlt" setzen» oder «Auf "Offen" setzen» auf einmal um.

![Der Button Buchungsaufträge herunterladen, Tabs und Filter nach Status, Angebotstyp und Angebot, dazu ein Notiz-Symbol für den Kommentar der Teilnehmer:in](assets/course_planner_implementations_tab_catalog2_v2_de.png){ class="shadow lightbox" title="Teilbereich Buchungsaufträge im Tab Katalog · 2026.09.30" }

Verlangt das gebuchte Angebot Formulare, führt die Detailansicht eines Buchungsauftrags den Abschnitt "Formulare für Buchungsaufträge" mit Titel, Kennzeichen, Schrittname, Status und Abgabedatum. Dort lassen sich die Formulare ansehen und, solange ihr Status "Offen" oder "Abgeschlossen" ist, bearbeiten.

Hat ein Buchungsauftrag eine Rechnungsadresse mit erfasster Debitorennummer, zeigt seine Detailansicht die Nummer als erste Zeile der Rechnungsadresse.



[Zum Seitenanfang ^](#implementations)

---


### Tab Einstellungen {: #tab_settings}

Alles, was eine Durchführung beschreibt und steuert, legen Sie in den Unter-Tabs der Einstellungen fest. Die Unter-Tabs "Metadaten", "Infos", "Durchführung" und "Optionen" stehen immer zur Verfügung, "Automatisierung" und "Bewertung" nur unter den Bedingungen, die ihre Abschnitte weiter unten nennen. Bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen, zeigt der Button "Vorschau Infoseite", wie die Infoseite der Durchführung erscheint.

### Metadaten der Einstellungen

Die Metadaten erleichtern unter anderem die Suche nach der Durchführung.

Pflichtfelder sind "Titel", "Kennzeichen" und "Typ". Bei einer Durchführung kommt das "Durchführungsformat" dazu. Sind für den Course Planner Taxonomien hinterlegt, ordnen Sie über "Durchsuchen" Fachbereiche zu; bei eingeschaltetem Katalog heisst das Feld einer Durchführung "Fachbereiche / Katalog". Administrator:innen sehen zusätzlich die "ID" des Elements, im Formular und im Kopfbereich der Einstellungen.

![Die Pflichtfelder Titel, Kennzeichen und Typ sowie die Felder Durchführungsformat und Fachbereiche / Katalog](assets/course_planner_implementations_tab_settings_metadata_v2_de.png){ class="shadow lightbox" title="Unter-Tab Metadaten der Einstellungen einer Durchführung · 2026.09.30" }


### Infos in den Einstellungen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9756)" }](https://track.frentix.com/issue/OO-9756){:target="_blank"} {: #tab_settings_infos}

Mit den Angaben im Tab "Infos" bestimmen Sie, wie sich die Durchführung im Katalog und auf ihrer Infoseite zeigt. Der Tab ist gleich aufgebaut wie der [Tab "Info" eines Kurses](../learningresources/Course_Settings_Info.de.md), dort sind die einzelnen Felder beschrieben. Bei einer Durchführung umfasst der Tab folgende Angaben, bei einem untergeordneten Element nur das Titelbild:

- "Titelbild (jpg,png,gif)", der Schalter "Mit Teaser-Film", "Teaser" und "Beschreibung".
- Abschnitt "Fakten": "Autor:innen / Durchführung mit", "Hauptsprache" und "Zeitaufwand".
- Abschnitt "Anzeigeeinstellungen": Unter "Auf Infoseite anzeigen" wählen Sie, ob die Infoseite "Gliederung", "Termine", "Lernen Sie Ihre Dozent:innen kennen", "Zertifikat" und "Kreditpunkte" zeigt. Ist "Lernen Sie Ihre Dozent:innen kennen" gewählt, legen Sie unter "Als Dozent:innen angezeigte Mitglieder" fest, wer als Dozent:in erscheint: "Dozierende der Termine", "Betreuer:innen" oder "Kursbesitzer:innen". Mindestens eine Rolle ist dann Pflicht, die Zahl in Klammern nennt, wie viele Personen die Durchführung in dieser Rolle hat.
- Aufklappbarer Abschnitt "Erweiterte Informationen": "Lernziele", "Voraussetzungen" und "Bescheinigung".

In den Anzeigeeinstellungen unterscheidet sich die Durchführung in drei Punkten vom Kurs:

- **Gliederung**: Die Option zeigt auf der Infoseite den Aufbau der Durchführung mit ihren Elementen. Sie steht zur Wahl, wenn der Elementtyp Unterelemente zulässt. Ein Kurs hat diese Option nicht.
- **Kreditpunkte**: Die Option steht zur Wahl, sobald Systemadministrator:innen die [Kreditpunkte](../../manual_admin/administration/e-Assessment_Credit_Points.de.md) eingeschaltet haben; "Termine" und "Zertifikat" stehen immer zur Wahl. Ist "Kreditpunkte" gewählt, erscheint darunter das Pflichtfeld "Kreditpunkte": Dort geben Sie die Anzahl ein und wählen das Kreditpunktesystem.
- **Standardeinstellungen**: Eine neue Durchführung startet mit den [Standardeinstellungen aus dem Modul Course Planner](../../manual_admin/administration/Modules_Course_Planner.de.md#default_settings). Wählen Sie "Lernen Sie Ihre Dozent:innen kennen" neu aus, sind die dort festgelegten Rollen vorgewählt.

![Fünf Optionen von Gliederung bis Kreditpunkte, die Rollen mit ihrer Personenzahl und das Feld Kreditpunkte mit Anzahl und Kreditpunktesystem](assets/course_planner_implementations_tab_settings_infos_v3_de.png){ class="shadow lightbox" title="Unter-Tab Infos der Einstellungen einer Durchführung · 2026.10.09" }

### Durchführung in den Einstellungen {: #tab_settings_execution}

Wann und wo die Durchführung stattfindet und wie viele Personen teilnehmen können, legen Sie im Unter-Tab "Durchführung" fest: mit den Feldern "Durchführungszeitraum", "Durchführungsort" und "Anzahl Teilnehmer:innen". Der Durchführungszeitraum erscheint auf der Infoseite der Durchführung unter "Fakten", und zeitgesteuerte [Automatisierungen](#tab_settings_automation) rechnen mit ihm. "Anzahl Teilnehmer:innen" gibt es nur bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen.

Für den Durchführungszeitraum stehen drei Optionen zur Wahl: [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9807)" }](https://track.frentix.com/issue/OO-9807){:target="_blank"}

- "Jederzeit": Die Durchführung ist an keinen Zeitraum gebunden.
- "Beginn- und Enddatum": Im Feld "Zeitraum" tragen Sie den Beginn und das Ende der Durchführung ein.
- "Eintägig": Für Durchführungen an einem einzigen Tag. Im Feld "Datum" tragen Sie nur diesen Tag ein, OpenOlat setzt Beginn und Ende auf diesen Tag.

Anders als beim [Kurs](../learningresources/Course_Settings_Execution.de.md#execution_period) gibt es hier keinen "Zeitabschnitt". Fallen Beginn und Ende einer Durchführung auf denselben Tag, etwa nach einem Import, ist beim nächsten Öffnen "Eintägig" gewählt. Verwaltet ein externes System den Durchführungszeitraum, lassen sich Optionen und Datum nicht bearbeiten.

![Der Durchführungszeitraum mit Beginn- und Enddatum, der Durchführungsort und die Anzahl Teilnehmer:innen mit Min. und Max.](assets/course_planner_implementations_tab_settings_execution_v2_de.png){ class="shadow lightbox" title="Unter-Tab Durchführung der Einstellungen · 2026.09.30" }


### Automatisierung konfigurieren [:octicons-tag-16:{ title="ab Release 21.0 (OO-9578)" }](https://track.frentix.com/issue/OO-9578){:target="_blank"} {: #tab_settings_automation}

Soll ein Kurs mehrfach und dabei immer gleich verwendet werden, legen Sie ihn als Template an. OpenOlat erstellt die Kurse dann für jede Durchführung aus dem Template. Die [Instanziierung](#tab_content) lässt sich automatisch auf einen bestimmten Zeitpunkt legen und rollenspezifisch steuern, zum Beispiel einige Tage vor Beginn einer Durchführung zugänglich für Betreuer:innen. Bis dahin arbeiten die Templatebesitzer:innen noch am Template, während die organisatorische Planung im Course Planner bereits läuft.

Im Unter-Tab "Automatisierung" des Tabs "Einstellungen" legen Sie fest, wann Kurse automatisch [instanziiert](#tab_content) und wann Statuswechsel automatisch ausgelöst werden.

Der Unter-Tab erscheint bei Elementen, deren Elementtyp die Verwendung "Durchführung" oder "Element" hat. Bei der Verwendung "Durchführung oder Element (legacy)" fehlt er.

**Geltungsbereich der Automatisierungsregeln:**

Automatisierungsregeln entstehen auf zwei Ebenen:

* **Elementtyp-Ebene** in der System-Administration unter `Administration > Module > Course Planner > Tab Elementtypen`: Systemadministrator:innen hinterlegen Standardregeln für jeden Elementtyp. Diese Regeln gelten als Vorlage für alle Elemente dieses Typs.
* **Element-Ebene** unter `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Einstellungen > Automatisierung`: Für jedes einzelne Element entscheiden Sie, ob die Regeln des Elementtyps übernommen oder individuell überschrieben werden sollen.

Für das einzelne Element stehen zwei Modi zur Wahl:

* **Vom Typ "Elementtyp" übernehmen**: Das Element verwendet die Standardregeln des Elementtyps. Die Beschriftung nennt den Namen des Typs und ob dort Regeln aktiv sind. Passen Systemadministrator:innen die Vorlage an, wirkt sich das automatisch auf alle Elemente aus, die diesen Modus verwenden.
* **Überschreiben**: Das Element verwendet abweichende, individuell konfigurierte Regeln, unabhängig vom Elementtyp.

**Typen von Automatisierungsregeln:**

| Typ | Auslöser |
|---|---|
| Bei Statuswechsel | OpenOlat löst eine Aktion aus, sobald der Durchführungs- oder Elementstatus einen bestimmten Wert annimmt. |
| Zeitgesteuert | OpenOlat löst eine Aktion relativ zum Beginn oder Ende des Durchführungszeitraums aus. |

Zeitgesteuerte Regeln rechnen ab dem Beginn oder dem Ende im [Durchführungszeitraum](#tab_settings_execution). Hat ein Element selbst kein solches Datum, gilt das Datum des nächsten übergeordneten Elements, das eines hat. Fehlt es auch dort, führt OpenOlat die Regel nicht aus. Bei einer eintägigen Durchführung ist der Durchführungstag zugleich Beginn und Ende.

**Ausführung der Regeln:**

Aktivierte Automatisierungen laufen einmal täglich zu einer festen Uhrzeit. Die Uhrzeit nennt der Informationstext oberhalb der Konfiguration.

Sobald mindestens eine Regel aktiv ist, zeigt der Kopfbereich der Durchführung oberhalb der Tabs unter "Automatisierung" das Datum der nächsten Ausführung. Steht keine Ausführung mehr an, erscheint dort ein Strich.

**Tabelle der Regeln:**

Unter der Konfiguration listet eine Tabelle die Regeln des Elements. Die Tabs "Alle", "Relevant", "Durchführung" und "Inhalt" darüber grenzen die Liste ein; bei Elementen mit der Verwendung "Element" heisst der dritte Tab "Element". Vorgewählt ist "Relevant", der Tab zeigt nur die eingeschalteten Regeln. "Durchführung" und "Inhalt" zeigen die Regeln, die die Durchführung selbst bzw. ihre Kurse betreffen. Die Spalten nennen je Regel "Kontext", "Automatisierung", "Zielstatus" und "Bedingung", dazu unter "Der Durchführungsstatus ist", bei Elementen "Der Elementstatus ist", den Status, den die Durchführung bzw. das Element für die Ausführung haben muss, sowie "Geplante Ausführung" und "Ausführungsdatum". Der Schalter in der Spalte "Regel" zeigt, ob die Regel eingeschaltet ist.

![Der Modus Überschreiben und die Tabelle der Regeln mit Kontext, Automatisierung, Zielstatus, Bedingung und geplanter Ausführung](assets/course_planner_implementations_tab_settings_automation_v4_de.png){ class="shadow lightbox" title="Unter-Tab Automatisierung der Einstellungen einer Durchführung · 2026.10.02" }

[Zu den Elementtypen und Automatisierungsregeln (Administrationshandbuch) >](../../manual_admin/administration/Modules_Course_Planner.de.md#tab_element_types)<br>
[Zu den To-dos auf CPL-Elementen >](Course_Planner_Todos.de.md)


### Bewertung in den Einstellungen [:octicons-tag-16:{ title="ab Release 21.0 (OO-9499)" }](https://track.frentix.com/issue/OO-9499){:target="_blank"} {: #tab_settings_assessment}

Der Unter-Tab "Bewertung" setzt voraus, dass die Zertifikatsprogramme auf der OpenOlat-Instanz eingeschaltet sind, was standardmässig der Fall ist. Er erscheint dann bei Durchführungen vom Typ Einzelkurs und bei jeder Durchführung, die bereits einem Zertifikatsprogramm zugeordnet ist. Hier verknüpfen Sie die Durchführung direkt mit einem Zertifikatsprogramm, ohne den Weg über das Programm selbst zu gehen.

* Mit dem Schalter "Zertifikatsprogramm" blenden Sie die Auswahl eines Programms ein. Gespeichert ist die Verknüpfung erst, wenn Sie ein Programm ausgewählt haben; ohne Programm steht der Schalter beim nächsten Öffnen des Unter-Tabs wieder auf "Aus". Schalten Sie ihn bei verknüpftem Programm aus, folgt dieselbe Sicherheitsabfrage wie bei "Entfernen".
* Ist noch kein Programm verknüpft, wählen Sie über den Button "Auswählen" ein Programm aus. Der Dialog "Zertifikatsprogramm auswählen" zeigt Titel, Kennzeichen, Gültigkeitsdauer, Rezertifizierung und benötigte Kreditpunkte. Er listet nur Programme, deren "Administrative Freigabe" die Organisation des Produkts enthält. Zusätzlich müssen Sie Zertifikatsprogrammbesitzer:in des Programms sein oder in einer seiner Organisationen die Rolle Administrator:in, Principal oder Kursplaner:in haben. Bleibt die Liste leer, prüfen Sie zuerst die Administrative Freigabe des Programms.
* Ist ein Programm verknüpft, zeigt ein Panel den Programmtitel und, sofern gesetzt, das Kennzeichen. Gültigkeitsdauer und benötigte Kreditpunkte erscheinen dort, sofern sie am Programm hinterlegt sind, die Rezertifizierung nur, wenn sie am Programm eingeschaltet ist. Mit "Öffnen" öffnen Sie das Programm in einem neuen Tab, sofern Sie Zugriff auf das Programm haben. Mit "Entfernen" heben Sie die Verknüpfung auf; die Sicherheitsabfrage "Zertifikatsprogramm entfernen" bestätigt den Schritt. Teilnehmer:innen, die bereits ein Zertifikat erhalten haben, bleiben Mitglieder des Programms.

Den Schalter und die Buttons "Auswählen" und "Entfernen" bedienen Administrator:innen, Kursplaner:innen und Produktbesitzer:innen.

![Der Schalter Zertifikatsprogramm und der Button Auswählen, solange kein Programm verknüpft ist](assets/course_planner_implementations_tab_settings_assessment_v2_de.png){ class="shadow lightbox" title="Unter-Tab Bewertung der Einstellungen einer Durchführung · 2026.10.02" }

![Die Programmliste mit Titel, Kennzeichen, Gültigkeitsdauer, Rezertifizierung und benötigten Kreditpunkten](assets/course_planner_implementations_tab_settings_assessment_select_v2_de.png){ class="shadow lightbox" title="Dialog Zertifikatsprogramm auswählen · 2026.10.02" }

![Das verknüpfte Programm mit Gültigkeitsdauer, Rezertifizierung und den Aktionen Entfernen und Öffnen, angezeigt bei eingeschaltetem Schalter Zertifikatsprogramm](assets/course_planner_implementations_tab_settings_assessment_linked_v2_de.png){ class="shadow lightbox" title="Unter-Tab Bewertung der Einstellungen · 2026.10.02" }

Sie können eine Durchführung auch direkt im [Zertifikatsprogramm](Course_Planner_Certification_Programs.de.md#config_tab_implementations) hinzufügen.

Beim [Kopieren einer Durchführung](#copy) übernimmt OpenOlat die Verknüpfung zum Zertifikatsprogramm, sofern Sie die Berechtigung für das Programm besitzen. Fehlt die Berechtigung, zeigt der Assistent die Warnung "Das Zertifikatsprogramm kann aufgrund fehlender Berechtigungen nicht übernommen werden." Beim Kopieren entsteht ein Eintrag im Aktivitätslog des Programms.


### Optionen in den Einstellungen

Für jede Durchführung legen Sie hier separat fest:

- Kalenderkonfiguration
- Stundenplan
- Absenzenkonfiguration
- Absenzmanagement
- Fortschrittskonfiguration
- Fortschritt

![Kalender-, Absenzen- und Fortschrittskonfiguration, je vom Typ übernommen oder überschrieben, mit den Schaltern Stundenplan, Absenzmanagement und Fortschritt](assets/course_planner_implementations_tab_settings_options_v2_de.png){ class="shadow lightbox" title="Unter-Tab Optionen · 2026.09.30" }


[Zum Seitenanfang ^](#implementations)

---


### Tab Absenzen [:octicons-tag-16:{ title="ab Release 20.0 (OO-8442)" }](https://track.frentix.com/issue/OO-8442){:target="_blank"} {: #tab_absences}

Im Tab "Absenzen" sehen Sie die Anwesenheit aller Teilnehmer:innen der Durchführung. Der Tab erscheint nur, wenn für das Element die Absenzen eingeschaltet sind.

Sie schalten die Absenzen in den Einstellungen der Durchführung ein:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Einstellungen > Optionen > Absenzenkonfiguration`

![Je Teilnehmer:in die Einheiten, anwesend, unentschuldigt, entschuldigt und dispensiert, dazu die Spalte Fortschritt mit Balken und % Anwesend, darunter die Zeile Total und die Farblegende](assets/course_planner_implementations_tab_absences_v2_de.png){ class="shadow lightbox" title="Tab Absenzen einer Durchführung · 2026.09.30" }


[Zum Seitenanfang ^](#implementations)

---


### Tab Reports [:octicons-tag-16:{ title="ab Release 20.0 (OO-8387)" }](https://track.frentix.com/issue/OO-8387){:target="_blank"} {: #tab_reports}

Die Reports in diesem Tab beziehen sich auf die geöffnete Durchführung. Den Tab "Reports" hat nur die Durchführung selbst, auf der obersten Ebene. Haben Sie ein Element darunter geöffnet, etwa ein Modul, wechseln Sie für die Reports mit [Gehe zu…](#navigation) zur Durchführung. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10111)" }](https://track.frentix.com/issue/OO-10111){:target="_blank"}

Die Reports, die Sie auf der Einstiegsseite des Course Planners mit dem Button [Reports](../../manual_user/area_modules/Course_Planner_Reports/index.de.md) erstellen, umfassen dagegen alle Durchführungen. Die Spalten der Excel-Dateien und das Vorgehen sind bei beiden gleich.

![Die Reportvorlagen mit der Spalte Ausführen und darunter ein generierter Report als Excel-Datei mit Info, Kopieren nach, Löschen und Herunterladen](assets/course_planner_implementations_tab_reports1_v2_de.png){ class="shadow lightbox" title="Tab Reports einer Durchführung · 2026.09.30" }


Ein Klick auf das Symbol in der Spalte "Ausführen" erzeugt aus der Vorlage dieser Zeile eine Excel-Datei mit den aktuellen Daten.

Die erstellten Excel-Dateien stehen darunter in einer eigenen Liste. Dort kopieren Sie sie oder laden sie herunter.


[Zum Seitenanfang ^](#implementations)

---

## Kopieren einer Durchführung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8418)" }](https://track.frentix.com/issue/OO-8418){:target="_blank"} {: #copy}

Soll eine Durchführung ein weiteres Mal stattfinden, kopieren Sie sie samt Kursen, Terminen und Mitgliedern, statt sie neu aufzubauen. Die Aktion "Element kopieren" finden Sie in der Liste der Durchführungen am Ende einer Zeile unter den 3 Punkten.

![Die Aktion Element kopieren im Menü der drei Punkte am Ende einer Zeile, mit der der Kopier-Assistent startet](assets/course_planner_implementations_copy1_v2_de.png){ class="shadow lightbox" title="Liste der Durchführungen · 2026.09.30" }

Im ersten Schritt des Assistenten wählen Sie, ob auch Kursinhalte, Termine, Mitglieder, To-dos und Raumbuchungen kopiert werden. Unter "Titel" und "Kennzeichen" schlägt der Assistent die Angaben der Vorlage mit dem Zusatz "(Kopie)" vor. Die [Anzeigeeinstellungen](#tab_settings_infos) übernimmt die Kopie von der Vorlage, nicht aus den Standardwerten der Administration.

- **Kursinhalt**: "Kopieren" verwendet ein vorhandenes Template wieder und kopiert die Termine; ist kein Template vorhanden, wird der Kurs kopiert. "Wiederverwenden" teilt den Kurs mit anderen Durchführungen oder verwendet das Template wieder. "Nicht kopieren" übernimmt keine Kursinhalte.
- **Eigenständige Termine**: Termine ohne Kurs werden mit "Kopieren" übernommen, mit "Nicht kopieren" nicht.
- **To-dos** und **Raumplanung**: siehe [To-dos beim Kopieren übernehmen](#copy_todos) und [Raumbuchungen beim Kopieren übernehmen](#copy_rooms).
- **Betreuer:innen**: "Standard" kopiert die Mitgliedschaften und die Zuordnungen zu Terminen, "Nur Mitgliedschaft" nur die Mitgliedschaften, "Nicht kopieren" keine.
- **Klassenlehrer:innen / Kursbesitzer:innen / Elementbesitzer:innen**: "Inklusive Mitgliedschaft" kopiert die Mitgliedschaften, "Nicht kopieren" keine.

![Titel und Kennzeichen der Kopie, Optionen für Kursinhalt, eigenständige Termine, To-dos, Raumplanung und Mitgliedschaften](assets/course_planner_implementations_copy2_v3_de.png){ class="shadow lightbox" title="Schritt Allgemeine Einstellungen des Assistenten Element kopieren" }

Der zweite Schritt "Übersicht Elemente" zeigt die Elemente, die OpenOlat kopiert. Hier passen Sie vor allem die Termine noch an. Ein Klick auf das + vor einem Element zeigt seine Kurse und Termine.

![Die zu kopierenden Elemente mit den Zählern #Kurse, #Templates, #Termine, #Räume und #To-dos, ein Element aufgeklappt mit der Spalte Räume in der Tabelle Termine](assets/course_planner_implementations_copy3_v2_de.png){ class="shadow lightbox" title="Schritt Übersicht Elemente" }

In den Detailbereichen "Kurse", "Termine" und "To-dos" zeigt die Spalte "Aktivität" mit einem Symbol, was mit der einzelnen Zeile geschieht: kopieren, wiederverwenden oder nicht kopieren.

Eine Durchführung enthält viele Daten, die in einer bestimmten Reihenfolge aufeinander folgen. Beim Kopieren verschieben Sie alle diese Daten gemeinsam: Verwenden Sie dazu im Schritt "Übersicht Elemente" den Button "Alle Daten schieben" rechts über der Liste der Elemente. Der Dialog zeigt das "Bezugsdatum (frühestes)". Unter "Verschiebung nach" wählen Sie zwischen "Datum" und "Tage" und geben anschliessend das "Neue Datum" bzw. die Anzahl Tage an.

![Der Dialog Alle Daten schieben zeigt als Bezugsdatum das früheste Datum, unter Verschiebung nach wählen Sie Datum oder Tage und tragen das neue Datum ein](assets/course_planner_implementations_copy5_v3_de.png){ class="shadow lightbox" title="Dialog Alle Daten schieben des Assistenten Element kopieren · 2026.10.09" }

Hat die Durchführung Angebote, folgt als dritter Schritt "Angebote". Er listet die Angebote der Vorlage, alle sind ausgewählt; ein abgewähltes Angebot übernimmt die Kopie nicht. Die übernommenen Angebote behalten ihre Einstellungen, auch "Stornierbar" und die Wahl unter "Teilnehmende können stornieren". Hat ein Angebot einen Zeitraum, verschiebt der Assistent ihn um dieselbe Anzahl Tage wie "Alle Daten schieben". In der Zeile des Angebots passen Sie den Zeitraum an.

### To-dos beim Kopieren übernehmen [:octicons-tag-16:{ title="ab Release 21.0 (OO-9419)" }](https://track.frentix.com/issue/OO-9419){:target="_blank"} {: #copy_todos}

Wer eine Durchführung kopiert, übernimmt ihre To-dos in die Kopie und muss sie für die neue Durchführung nicht neu anlegen. Im ersten Schritt des Assistenten bestimmen Sie mit der Auswahl "To-dos", wie OpenOlat sie übernimmt:

* **Standard:** To-dos mit Zuweisungen kopieren.
* **Nur To-dos:** To-dos ohne Zuweisungen kopieren.
* **Nicht kopieren:** To-dos werden nicht kopiert.

Mit "Standard" übernimmt die Kopie auch die Einträge unter "Zugewiesen" und "Delegiert". Die eingetragenen Personen erhalten je Kopie eine einzige E-Mail, nicht eine je To-do: bei mehreren To-dos die E-Mail "Neue To-dos" mit einer Zeile und einem Link je To-do, bei genau einem To-do die E-Mail "Neues To-do". Bei mehr als 20 To-dos zeigt die E-Mail die ersten 20 und darunter die Zeile "… und N weitere". OpenOlat verschickt die E-Mails erst, wenn die Kopie abgeschlossen ist; bricht die Kopie ab, geht keine E-Mail los. Wer beim Kopieren keine E-Mails auslösen will, wählt "Nur To-dos" oder "Nicht kopieren"; mit "Nur To-dos" entstehen die To-dos ohne Einträge unter "Zugewiesen" und "Delegiert", und Sie weisen sie danach von Hand zu. Ein im Schritt "Übersicht Elemente" abgewähltes To-do wird nicht kopiert und erscheint in keiner E-Mail. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9731)" }](https://track.frentix.com/issue/OO-9731){:target="_blank"}

Ausnahmen, etwa für die Person, die kopiert und selbst eingetragen ist, beschreibt der Abschnitt [Wann OpenOlat E-Mails zu To-dos verschickt](../basic_concepts/To_Dos_Basics.de.md#notifications).

In der Übersicht der Elemente zeigt die Spalte "#To-dos", wie viele To-dos ein Element enthält. In der Detailansicht eines Elements listet der Bereich "To-dos" alle To-dos mit den Spalten "Aktivität", "Titel", "Priorität", "Datumseingabe" (absolut oder relativ), "Fälligkeitstermin", "Fälligkeit" (die verbleibende Zeit), "Status", "Zugewiesen", "Delegiert" und "Tags" auf. Über die Checkbox am Zeilenanfang wählen Sie einzelne To-dos vom Kopieren ab. Sind keine To-dos vorhanden, erscheint der Hinweis "Keine To-dos verfügbar."

![Die Spalte #To-dos in der Übersicht der Elemente und darunter der Bereich To-dos eines aufgeklappten Elements mit drei ausgewählten To-dos, die mitkopiert werden](assets/course_planner_implementations_copy_todos_details_v2_de.png){ class="shadow lightbox" title="Schritt Übersicht Elemente · 2026.09.30" }

### Raumbuchungen beim Kopieren übernehmen [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9710)" }](https://track.frentix.com/issue/OO-9710){:target="_blank"} {: #copy_rooms}

Ist das Modul "Räume" aktiviert, zeigt der erste Schritt des Assistenten zusätzlich den Abschnitt "Räume" ("Raumverwaltung"). Mit der Auswahl "Raumplanung" bestimmen Sie dort, ob die Raumbuchungen der Termine mitkopiert werden:

* **Kopieren:** Die Raumbuchungen werden zusammen mit den Terminen kopiert. Diese Option ist vorausgewählt.
* **Nicht kopieren:** Die Raumbuchungen werden nicht kopiert.

Die Auswahl ist nur aktiv, wenn überhaupt Termine kopiert werden, also wenn bei "Kursinhalt" oder bei "Eigenständige Termine" die Option "Kopieren" gewählt ist. Andernfalls ist sie ausgegraut und es entstehen keine Buchungen.

!!! note "Sie sehen den Abschnitt «Räume» («Raumverwaltung») nicht?"

    Der Abschnitt erscheint nur, wenn ein:e Systemadministrator:in das Modul "Räume" aktiviert hat.<br>
    [Räume verwalten (Administrationshandbuch) >](../../manual_admin/administration/Modules_Rooms.de.md#activation)

Die Kopie übernimmt den Raum der ursprünglichen Buchung, wenn der Raum aktiv ist; Buchungen inaktiver Räume übernimmt sie nicht. [:octicons-tag-16:{ title="ab Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} Der Zeitraum der Buchung folgt dem kopierten Termin: Verschieben Sie mit "Alle Daten schieben" die Termine, verschieben sich die Buchungen mit. OpenOlat prüft beim Kopieren nicht, ob der Raum im neuen Zeitraum noch frei ist. Konflikte wie eine Doppelbuchung erscheinen erst danach als Warnung in der [Raumplanung](Course_Planner_Rooms.de.md#room_scheduling).

Im Schritt "Übersicht Elemente" erscheint bei aktivem Modul und gewählter Option "Kopieren" zusätzlich die Spalte "#Räume"; klappen Sie ein Element auf, führt die Tabelle "Termine" dort auch die Spalte "Räume" mit den gebuchten Räumen. Mit "Nicht kopieren" fehlen beide Spalten.

Die Aktion "Element kopieren" steht Administrator:innen, Kursplaner:innen und Produktbesitzer:innen zur Verfügung. Die vollständige Übersicht finden Sie in der [Rechte-Matrix](Course_Planner/index.de.md#rights_matrix) des Course Planners.

Einzelne Termine kopieren Sie stattdessen in der Terminliste einer Durchführung mit der Aktion "Kopieren". Setzen Sie dort bei mehreren Terminen ein Häkchen und kopieren Sie diese gemeinsam, bucht OpenOlat die Räume sofort. Kopieren Sie einen einzelnen Termin, öffnet sich der Dialog "Termin bearbeiten" mit den Räumen des Ausgangstermins im Feld "Räume"; mit "Speichern" bucht OpenOlat sie. Auf beiden Wegen übernimmt die Kopie nur die Räume, die Sie selbst buchen können. Mehr dazu unter [Termine kopieren](Course_Planner_Events.de.md#copy_events).

[Zum Seitenanfang ^](#implementations)

---


## Löschen einer Durchführung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8354)" }](https://track.frentix.com/issue/OO-8354){:target="_blank"} {: #delete}

Auch die Option zum Löschen finden Sie in der Liste der Durchführungen am Ende einer Zeile unter den 3 Punkten.

![Die Aktion Löschen im Menü der drei Punkte am Ende einer Zeile](assets/course_planner_implementations_delete1_v2_de.png){ class="shadow lightbox" title="Liste der Durchführungen im Course Planner · 2026.09.30" }

Haben Sie eine Durchführung bereits angezeigt, finden Sie die Option zum Löschen auch rechts oben unter den 3 Punkten.

![Die Aktion Löschen im Menü der drei Punkte rechts oben, oberhalb der Tabs](assets/course_planner_implementations_delete2_v2_de.png){ class="shadow lightbox" title="Kopfbereich einer geöffneten Durchführung · 2026.09.30" }


[Zum Seitenanfang ^](#implementations)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Allgemeine Funktionen: Infoseite >](../learningresources/General_Functions_Infopage.de.md)<br>
[Course Planner: Übersicht >](Course_Planner/index.de.md)<br>
[Course Planner: Import / Export >](Course_Planner_Import_Export/index.de.md)<br>
[Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md)<br>
[Course Planner: Dashboard >](Course_Planner_Dashboard.de.md)<br>
[Course Planner: To-dos >](Course_Planner_Todos.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Course Planner: Produkte >](Course_Planner_Products.de.md)<br>
[Course Planner: Termine >](Course_Planner_Events.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../learningresources/Course_Settings_Execution.de.md)<br>
[Angebotskonzepte >](../basic_concepts/Offer_Concepts/index.de.md)<br>
[Modul Organisationen (Administrationshandbuch) >](../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Modul Gruppen (Administrationshandbuch) >](../../manual_admin/administration/Modules_Groups.de.md)<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Coaching - Personen >](Coaching_People/index.de.md)<br>
[Coaching - Ausstehende Mitgliedschaften >](Coaching_Pending_Memberships.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Katalog 2.0 - Sortierung/Reihenfolge >](catalog2.0_sort_offers.de.md)<br>
[Formulare - Übersicht >](../learningresources/Form/index.de.md)<br>
[Angebotsarten >](../learningresources/Offer_Types.de.md)<br>
[Reports: Buchungsaufträge >](Reports_BookingOrders.de.md)<br>
[Kurseinstellungen - Tab Info >](../learningresources/Course_Settings_Info.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](../../manual_admin/administration/e-Assessment_Credit_Points.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Course Planner: Zertifikatsprogramme >](Course_Planner_Certification_Programs.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)<br>
[To-dos: Grundlagen >](../basic_concepts/To_Dos_Basics.de.md)<br>
[Modul Räume (Administrationshandbuch) >](../../manual_admin/administration/Modules_Rooms.de.md)<br>
[Course Planner: Räume >](Course_Planner_Rooms.de.md)

**Weiterführend**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)

[Zum Seitenanfang ^](#implementations)
