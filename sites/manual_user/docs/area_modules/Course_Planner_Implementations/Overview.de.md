# Durchführungen: Übersicht [:octicons-tag-16:{ title="ab Release 20.2 (OO-8953)" }](https://track.frentix.com/issue/OO-8953){:target="_blank"} {: #tab_overview}

Wer eine Durchführung öffnet, sieht im Tab "Übersicht" auf einen Blick, wie es um Mitglieder, Termine, Kursinhalte, To-dos und Angebote im Katalog dieser Durchführung steht. Von jedem Widget gelangen Sie direkt in den zugehörigen Tab.

Der Tab "Übersicht" öffnet sich als erster, sobald Sie eine Durchführung öffnen:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Übersicht"`

Das Widget "Termine" erscheint nur, wenn das Modul "Termine und Absenzen" systemweit aktiv ist, eingeschaltet in der System-Administration unter `Administration > Module > Termine und Absenzen`. Wann die Widgets "Kursinhalt" und "Katalog" erscheinen, steht beim [Kursinhalt-Widget](#widget_courses) und beim [Katalog-Widget](#widget_offers).

Wie eine Übersichtsseite aufgebaut ist und wie Sie die Widgets anordnen, ist einmal zentral beschrieben: [Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md)

![Tab Übersicht einer Durchführung mit den Widgets Mitglieder, Termine, Kursinhalt, To-do und Katalog, die den Stand der Durchführung auf einen Blick zeigen](../assets/course_planner_implementations_tab_overview_v5_de.png){ class="shadow lightbox" title="Tab Übersicht einer Durchführung · 2026.12.11" }

## Termine-Widget [:octicons-tag-16:{ title="ab Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865){:target="_blank"} {: #widget_events}

Das Widget "Termine" zeigt die Termine der laufenden Woche ab dem gewählten Tag, beim Öffnen ab heute, eingeschränkt auf diese Durchführung und ihre untergeordneten Elemente. Es erscheint nur, wenn das Modul "Termine und Absenzen" systemweit aktiv ist.

Die Wochenleiste läuft von Montag bis Sonntag, ein Punkt unter der Tagesziffer markiert die Tage mit Terminen. Ein Klick auf einen Tag setzt den Startpunkt der Liste, ein Klick auf eine Zeile öffnet den Termin. Steht bis Sonntag kein Termin mehr an, erscheint der Hinweis "Keine Termine bis Ende der Woche" mit den Buttons "Vorheriger Termin" und "Nächster Termin". Die vollständige Beschreibung des Widgets finden Sie unter [Course Planner: Dashboard](../Course_Planner_Dashboard.de.md#widget_events).

Über den Button "Alle anzeigen" gelangen Sie direkt zum Tab "Termine" dieser Durchführung.

## Mitglieder-Widget [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9243)" }](https://track.frentix.com/issue/OO-9243){:target="_blank"} {: #widget_members}

Das Widget "Mitglieder" zeigt auf einen Blick, wie voll die Durchführung ist, ob die Mindestanzahl erreicht ist, wer noch bestätigt werden muss und wer die Durchführung betreut. Wer Plätze vergibt, sieht so ohne Wechsel in den Tab "Mitglieder", ob etwas zu tun ist. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10052)" }](https://track.frentix.com/issue/OO-10052){:target="_blank"}

![Das Widget Mitglieder zeigt 8 von 12 Plätzen belegt mit dem Belegungsbalken, je eine Zeile für aktive und ausstehende Teilnehmer:innen und die übrigen Rollen sowie den Button 2 zu bestätigen](../assets/course_planner_implementations_widget_members2_v4_de.png){ class="shadow lightbox" title="Mitglieder-Widget im Tab Übersicht · 2026.12.11" }

Oben steht die Kennzahl "Teilnehmer:innen". Sie zählt die aktiven und die ausstehenden Teilnehmer:innen zusammen, also auch die Personen, deren Mitgliedschaft noch bestätigt werden muss. Auch sie belegen einen Platz. Ist für die Durchführung ein Maximum gesetzt, erscheint sie als Bruch, zum Beispiel "8/12 Teilnehmer:innen". Rechts daneben steht genau ein Statustext, und zwar der erste, der zutrifft, in dieser Rangfolge:

1. "\<Anzahl\> bis Mindestanzahl" mit Info-Symbol: So viele Teilnehmer:innen fehlen noch bis zur Mindestanzahl. Dieser Text erscheint auch ohne Maximum.
2. "\<Anzahl\> überbucht" mit Warnsymbol: So viele Teilnehmer:innen sind es mehr, als die Durchführung Plätze hat.
3. "Ausgebucht": Alle Plätze sind belegt.
4. "\<Anzahl\> verbleibende Plätze" bzw. "1 verbleibender Platz": So viele Plätze sind noch frei.

Ohne Maximum steht nur dann ein Statustext, wenn die Mindestanzahl noch nicht erreicht ist.

Ist ein Maximum gesetzt, zeigt ein Balken unter der Kennzahl die Belegung: grün die aktiven, gelb die ausstehenden Teilnehmer:innen, freie Plätze bleiben leer. Solange die Mindestanzahl nicht erreicht ist, markiert eine Linie, wo sie liegt. Ist die Durchführung überbucht, steht der Überhang als roter Abschnitt hinter einer roten Linie beim Maximum. Am Balken lesen Sie ab, wie weit die Durchführung noch von der Mindestanzahl entfernt ist und wie viele Plätze nur von ausstehenden Mitgliedschaften belegt sind. Diese Plätze können noch frei werden, wenn eine Mitgliedschaft nicht bestätigt wird.

![Vier Zustände des Belegungsbalkens mit dem jeweils angezeigten Statustext: bis Mindestanzahl, verbleibende Plätze, Ausgebucht und überbucht](../assets/course_planner_implementations_widget_members_occupancy_v1_de.svg){ class="shadow lightbox" title="Belegungsbalken und Statustext im Mitglieder-Widget · 2026.12.10" }

Minimum und Maximum setzen Sie in den Einstellungen der Durchführung im Feld "Anzahl Teilnehmer:innen", mit je einem Eingabefeld für "min." und "max.", siehe [Durchführung in den Einstellungen](Settings/Execution.de.md#tab_settings_execution). Das Feld gibt es nur bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen.

Darunter listet das Widget die Personen nach Rollen, je Rolle eine Zeile mit der Anzahl: "aktive Teilnehmer:innen", "ausstehende Teilnehmer:innen", "Betreuer:innen", "Klassenlehrer:innen", "Kursbesitzer:innen" und "Elementbesitzer:innen". Jede Zeile zeigt bis zu 5 Profilbilder, die weiteren Personen fasst "+\<Anzahl\>" zusammen, ab 100 weiteren Personen "99+". Ein Häkchen kennzeichnet die aktiven, eine Sanduhr die ausstehenden Teilnehmer:innen. Gezählt werden nur Personen mit einer Rolle in der Durchführung selbst. Wer zum Beispiel nur in einem untergeordneten Element Betreuer:in ist, erscheint im Widget nicht.

Die Zeile "aktive Teilnehmer:innen" steht immer in der Liste, bei 0 mit grauem Symbol. Die Rollen "Betreuer:innen", "Klassenlehrer:innen", "Kursbesitzer:innen" und "Elementbesitzer:innen" erscheinen nur mit mindestens einer Person. Die Zeile "ausstehende Teilnehmer:innen" erscheint, sobald es ausstehende Teilnehmer:innen gibt oder die Durchführung ein Angebot hat, bei dem unter "Mitgliedschaft" die Option "Mit Bestätigung" gewählt ist, siehe [Bestätigung der Mitgliedschaft](Members.de.md#confirm_membership); im zweiten Fall auch mit 0 und grauem Symbol. Hat die Durchführung weder Teilnehmer:innen noch Personen in einer der übrigen Rollen, zeigt das Widget statt der Liste "Noch keine Mitglieder", auch wenn ein Angebot mit Bestätigung besteht.

Ein Klick auf eine Zeile öffnet den Tab "Mitglieder" mit genau dieser Personengruppe: die ausstehenden Teilnehmer:innen in der Ansicht "Ausstehend", alle übrigen Zeilen in der Ansicht "Aktiv", gefiltert auf die Rolle.

Gibt es ausstehende Teilnehmer:innen, erscheint in der Fusszeile der Button "\<Anzahl\> zu bestätigen". Er öffnet im Tab "Mitglieder" die Ansicht "Ausstehend" mit den Personen, deren Mitgliedschaft noch bestätigt werden muss. Wer sie bestätigt, steht unter [Bestätigung der Mitgliedschaft](Members.de.md#confirm_membership). Über den Button "Details" daneben gelangen Sie direkt zum Tab "Mitglieder" dieser Durchführung. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9405)" }](https://track.frentix.com/issue/OO-9405){:target="_blank"}

## Kursinhalt-Widget [:octicons-tag-16:{ title="ab Release 21.2 (OO-10100)" }](https://track.frentix.com/issue/OO-10100){:target="_blank"} {: #widget_courses}

Das Widget "Kursinhalt" zeigt auf einen Blick, ob die Durchführung ihre Kurse schon hat und in welchem Status die Kurse stehen, etwa "Vorbereitung" oder "Veröffentlicht". Oben steht die Kennzahl "\<Anzahl\> Kurse" bzw. "1 Kurs". Das Bild zeigt eine Durchführung mit zwei Kursen. Ihren Typ sehen Sie im Kopf der Durchführung unter dem Titel, hier "Lehrgang".

![Das Widget Kursinhalt zeigt die zwei Kurse einer Durchführung vom Typ Lehrgang, je mit Status und Durchführungszeitraum](../assets/course_planner_implementations_widget_courses_v3_de.png){ class="shadow lightbox" title="Kursinhalt-Widget einer Durchführung vom Typ Lehrgang · 2026.12.11" }

Darunter steht je Kurs eine Zeile mit Vorschaubild, Kennzeichen, der Art des Kurses (zum Beispiel "Lernpfad"), Titel, Status und Durchführungszeitraum. Ein Klick auf die Zeile öffnet den Kurs.

Eine Durchführung kann schon geplant und im Katalog angeboten werden, bevor es ihren Kurs gibt. Arbeitet eine [Durchführung vom Typ Einzelkurs](index.de.md#definition) mit einem [Kurstemplate (Kursvorlage)](Content.de.md#content_course_templates), erstellt OpenOlat ihren Kurs erst später aus dieser Vorlage, zum Beispiel wenn genügend Buchungsaufträge vorliegen. In OpenOlat heisst dieser Schritt "Instanziieren". Bis dahin steht im Widget die Kennzahl "0/1 Kurs": Der Kurs ist noch nicht aus der Vorlage erstellt. Die Zeile darunter zeigt das Kurstemplate mit dem Label "Template" und dem Button "Instanziieren". Sobald der Kurs da ist, steht "1/1 Kurs". Das Bild zeigt dafür eine zweite Durchführung: Unter ihrem Titel steht der Typ "Einzelkurs".

![Bei einer Durchführung vom Typ Einzelkurs ohne Kurs zeigt das Widget Kursinhalt das Kurstemplate mit dem Label Template und dem Button Instanziieren](../assets/course_planner_implementations_widget_courses_template_v3_de.png){ class="shadow lightbox" title="Kursinhalt-Widget einer Durchführung vom Typ Einzelkurs · 2026.12.11" }

Der Button "Instanziieren" öffnet den Dialog "Kurs aus Template instanziieren". Dort legen Sie Titel, Kennzeichen und Durchführungszeitraum des neuen Kurses fest und bestätigen mit "Instanziieren". Die vorhandenen Termine werden dem neuen Kurs zugewiesen: Sie stehen danach im Kurs unter "Termine" und weiterhin im [Tab "Termine"](Events.de.md#tab_events) der Durchführung. Den Button sehen Administrator:innen, Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen. Principals sehen die Zeile ohne Button.

Hat die Durchführung keinen Kurs, zeigt das Widget "Noch kein Kurs". Bei einer Durchführung vom Typ Einzelkurs ohne Kurs und ohne Kurstemplate steht "Noch kein Kurs oder Kurstemplate".

Die Fusszeile nennt die Anzahl Kurse, bei einer Durchführung vom Typ Einzelkurs als "0 von 1 Kurs" bzw. "1 von 1 Kurs". Über den Button "Details" gelangen Sie direkt zum [Tab "Kursinhalt"](Content.de.md#tab_content) dieser Durchführung. [:octicons-tag-16:{ title="ab Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244){:target="_blank"}

Das Widget sehen alle, die die Kurse der Durchführung sehen dürfen: Administrator:innen, Kursplaner:innen, Produktbesitzer:innen, Elementbesitzer:innen und Principals. Erlaubt der Elementtyp der Durchführung keine Kurse, erscheint das Widget nur, wenn ihr trotzdem ein Kurs zugeordnet ist. Das kommt vor, wenn Systemadministrator:innen den Inhalt des Elementtyps nachträglich auf "Kein Inhalt" umstellen, unter `Administration > Module > Course Planner > Segment "Elementtypen"`. Weder die Sammelaktion ["Typ ändern"](index.de.md#change_type) noch das Feld "Typ" in den Einstellungen bieten für eine Durchführung mit Kurs einen Typ ohne Kurse an.

## Katalog-Widget [:octicons-tag-16:{ title="ab Release 21.2 (OO-10101)" }](https://track.frentix.com/issue/OO-10101){:target="_blank"} {: #widget_offers}

Das Widget "Katalog" zeigt auf einen Blick, ob die Durchführung im internen und im externen Katalog buchbar ist und welche Angebote laufen. Oben steht für jeden Katalog eine Karte mit dem Status der Durchführung in diesem Katalog. Die Karte "Interner Katalog" erscheint immer, die Karte "Externer Katalog" nur, wenn der externe Katalog (Web-Katalog) eingeschaltet ist, in der System-Administration unter `Administration > Module > Katalog > Segment "Einstellungen"`. Eine Karte zeigt einen dieser Status:

- "Buchbar": Mindestens ein Angebot, das in diesem Katalog veröffentlicht ist, lässt sich jetzt buchen.
- "Nicht verfügbar": Kein Angebot in diesem Katalog lässt sich jetzt buchen, zum Beispiel weil es noch keines gibt oder alle Angebote "Geplant" oder "Beendet" sind.
- "Ausgebucht": Die Maximalanzahl unter "Anzahl Teilnehmer:innen" ist erreicht, ausstehende Mitgliedschaften mitgezählt. Dieser Status geht allen anderen vor.

![Das Widget Katalog zeigt, dass die Durchführung im internen und im externen Katalog buchbar ist, darunter zwei Angebote mit Angebotsart, Status und Zeitangabe, eines mit Preis](../assets/course_planner_implementations_widget_offers_v2_de.png){ class="shadow lightbox" title="Katalog-Widget im Tab Übersicht · 2026.12.11" }

Darunter steht je Angebot eine Zeile. Grau steht oben die interne Bezeichnung des Angebots, darunter die Angebotsart, zum Beispiel "Frei verfügbar", "Zugangscode" oder "Rechnung". Bei Angeboten ohne Buchung oder für Gäste steht dort "Angebot ohne Buchung" bzw. "Angebot für Gäste". Den Preis zeigt das Widget nur bei Angebotsarten mit Zahlung, also "Rechnung", "PayPal Checkout" und "PayPal (veraltet)", und nur, wenn ein Preis erfasst ist.

Rechts in der Zeile steht der Status des Angebots:

- "Buchbar": Das Angebot lässt sich jetzt buchen.
- "Geplant": Der Zeitraum des Angebots hat noch nicht begonnen.
- "Beendet": Der Zeitraum des Angebots ist abgelaufen.
- "Nicht verfügbar": Der Status der Durchführung passt nicht zur Bedingung, die im Angebot unter "Verfügbar wenn" gewählt ist.

Hat das Angebot einen Zeitraum, folgt unter dem Status eine Zeitangabe: "Beginnt in \<Anzahl\> Tagen", "Endet in \<Anzahl\> Tagen", "Endet heute" oder "Beendet am" mit dem Datum. Wie Sie Angebote erstellen, in welchem Katalog sie erscheinen und wann sie verfügbar sind, steht unter [Tab Katalog](Catalog.de.md#tab_catalog) und unter [Angebote veröffentlichen](../catalog2.0_angebote.de.md#offer_publish).

Hat die Durchführung noch kein Angebot, zeigt das Widget "Noch keine Angebote". Die Fusszeile nennt die Anzahl Angebote. Über den Button "Details" gelangen Sie direkt zum Tab "Katalog" dieser Durchführung.

Das Widget erscheint nur bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen. Ausserdem müssen in der System-Administration der Katalog V2 und die [Zugangskontrolle](../../../manual_admin/administration/Core_functions/index.de.md#access_control) eingeschaltet sein, die Zugangskontrolle unter `Administration > Core-Konfiguration > Zugangskontrolle`. Es sehen dieselben Personen wie den Tab "Katalog": Administrator:innen, Kursplaner:innen, Produktbesitzer:innen und Principals.

## To-do-Widget [:octicons-tag-16:{ title="ab Release 21.0 (OO-9422)" }](https://track.frentix.com/issue/OO-9422){:target="_blank"} {: #widget_todos}

Das Widget "To-do" zeigt Ihnen, welche Aufgaben in dieser Durchführung anstehen. Die Kennzahlen "Meine To-dos", "Offen" und "Überfällig" führen je zur passenden Ansicht der To-dos. Über den Button "Alle anzeigen" gelangen Sie zum [Tab "To-dos"](Todos.de.md#element_tab_todos) dieser Durchführung.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.de.md)<br>
[Durchführungen: Einstellungen - Durchführung >](Settings/Execution.de.md)<br>
[Durchführungen: Mitglieder >](Members.de.md)<br>
[Course Planner: Durchführungen >](index.de.md)<br>
[Durchführungen: Kursinhalt >](Content.de.md)<br>
[Durchführungen: Termine >](Events.de.md)<br>
[Durchführungen: Katalog >](Catalog.de.md)<br>
[Katalog 2.0 - Angebote >](../catalog2.0_angebote.de.md)<br>
[Core-Konfiguration (Administrationshandbuch) >](../../../manual_admin/administration/Core_functions/index.de.md)<br>
[Durchführungen: To-dos >](Todos.de.md)

[Zum Seitenanfang ^](#tab_overview)
