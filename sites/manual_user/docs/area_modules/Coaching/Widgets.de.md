# Coaching - Widgets {: #widgets_page}

Auf der Einstiegsseite des Coachings sehen Sie unter der Navigation, bei welchen Terminen dieser Woche Sie Dozent:in sind und wie weit die Teilnehmenden in Ihren Kursen sind. Diese Seite beschreibt die beiden Widgets "Termine" und "Kurse" und wie Sie die Widgets neu anordnen, ausblenden und zurückholen. Die Widgets finden Sie im Hauptmenü unter:<br>
`Coaching`

## Widgets auf der Einstiegsseite {: #widgets}

Unter der Navigation folgen die Widgets. Sie zeigen Termine und Kurse auf einen Blick, ohne dass Sie ein Werkzeug öffnen. Haben Sie die Navigation [reduziert](index.de.md#tools_display), stehen sie weiter oben. Wer welches Widget sieht, zeigen die letzten zwei Zeilen der Tabelle im Abschnitt [Wer sieht welchen Button?](Who_Sees_What.de.md#visibility).

[Zum Seitenanfang ^](#widgets_page)

---

## Das Termine-Widget [:octicons-tag-16:{ title="ab Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865) {: #widget_events}

Das Widget "Termine" erscheint als Kachel auf der Einstiegsseite des Coachings und zeigt die anstehenden Termine ab dem heutigen Tag bis zum Ende der aktuellen Woche auf einen Blick.

Angezeigt werden nur Termine, bei denen Sie selbst als Dozent:in eingetragen sind, und nur Termine eines Kurses mit eingeschalteter Termin- und Absenzenverwaltung. Ein Termin, der nur an einer Durchführung hängt und zu keinem Kurs gehört, erscheint hier nicht.

!!! info "Wichtig"

    Das gleichnamige Widget "Termine" im Course Planner wählt die Termine anders aus: dort erscheinen Termine aus Bildungsprodukten, für die Sie als Administrator:in, Absenzenverwalter:in, Besitzer:in oder Betreuer:in zuständig sind. Siehe [Course Planner: Dashboard](../Course_Planner_Dashboard.de.md#widget_events).

Das Widget erscheint nur, wenn das Modul "Termine und Absenzen" systemweit eingeschaltet ist.

### Kopfbereich und Tagesanzeige [:octicons-tag-16:{ title="ab Release 21.2 (OO-9950)" }](https://track.frentix.com/issue/OO-9950) {: #widget_events_header}

Der Kopfbereich des Widgets zeigt den Zeitraum der angezeigten Woche mit Monat, Jahr und Kalenderwoche, zum Beispiel "KW 50". Daneben führt der Button "Heute" mit der heutigen Tagesziffer zurück zum aktuellen Tag. Der heutige Tag ist hervorgehoben, das Wochenende erscheint gedämpft.

### Wochennavigation {: #widget_events_week}

Mit den Schaltflächen `<` und `>` navigieren Sie wochenweise durch die Termine. Eine Woche läuft immer von Montag bis Sonntag. Beim Öffnen zeigt das Widget die aktuelle Woche ab heute.<br>
Ein Punkt unter der Tagesziffer markiert die Tage, an denen Termine stattfinden. Enthält die Woche viele Termine, scrollen Sie in der Terminliste. Wochentag und Datum links neben den Terminen bleiben dabei stehen, solange Termine dieses Tages sichtbar sind. Kopfbereich und Wochenleiste mit den Tagesziffern liegen ausserhalb des Scrollbereichs. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515)

### Terminliste [:octicons-tag-16:{ title="ab Release 21.2 (OO-10081)" }](https://track.frentix.com/issue/OO-10081) {: #widget_events_list}

Die Termine stehen nach Tagen geordnet, Wochentag und Datum vor dem ersten Termin eines Tages. In der ersten Zeile eines Termins stehen der Beginn, die Stunde gross und die Minuten klein, und der Titel, in der zweiten Zeile der Ort. Ein Klick auf einen Termin öffnet den Kurs, dort das Kurswerkzeug "Termine" mit dem Termin aufgeklappt.

- **Ort**: der Ort des Termins mit dem Ortssymbol. Sind für den Termin im Modul "Räume" Räume gebucht, folgen sie nach einem Punkt, zum Beispiel "Campus Nord · SR". Mehrere Räume stehen durch Komma getrennt. Ein Raum erscheint mit seinem Kennzeichen. Hat der Termin einen Raum, aber keinen Ort, steht nach dem Ortssymbol nur der Raum.
- **Online-Meeting**: Hat der Termin ein Online-Meeting, steht statt des Ortssymbols das Symbol für Online-Meetings. Ohne Ort steht dann der Titel des Meetings oder "Online-Meeting".
- **Markierung**: Der nächste geplante Termin ist links mit einem gelben Balken markiert. Auch ein Termin, der gerade läuft, ist markiert.
- **Anwesenheitskontrolle**: Bei einem begonnenen Termin aus einem Kurs mit eingeschalteter Anwesenheitskontrolle steht rechts das Buchsymbol mit dem Tooltip "Absenz editieren". Es öffnet die Anwesenheitskontrolle des Termins im Werkzeug "Termine / Absenzen".

![Markiertes Widget Termine unter der Navigation der Einstiegsseite: Wochenleiste mit Kalenderwoche und hervorgehobenem heutigem Tag, zwei Termine mit Beginn und Ort und der Button Alle anzeigen](../assets/coaching_widget_events_v3_de.png){ class="shadow lightbox" title="Widgets auf der Einstiegsseite Coaching · 2026.12.09" }

### Leerer Zustand {: #widget_events_empty}

Sind in der angezeigten Woche keine Termine vorhanden, erscheint der Hinweis "Keine Termine bis Ende der Woche". Über die Schaltflächen "Vorheriger Termin" und "Nächster Termin" springen Sie zum nächstgelegenen Termin in der Vergangenheit oder Zukunft.

!!! info "Wichtig"
    Das Widget erscheint nur, wenn Sie bei mindestens einem Termin als Dozent:in eingetragen sind und zudem Betreuer:in eines Kurses, Besitzer:in einer Lernressource oder Klassenlehrer:in sind. Fehlt eine der beiden Bedingungen, fehlt das Widget ganz. Liegt in der angezeigten Woche kein Termin, erscheint dagegen der Leerzustand.

### Fusszeile und Vollansicht {: #widget_events_footer}

Unten im Widget steht, wie viele Termine die angezeigte Woche hat und welche Kalenderwoche es ist, zum Beispiel "7 Termine – Woche 50". Über den Button "Alle anzeigen" [:octicons-tag-16:{ title="ab Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244) gelangen Sie in das Werkzeug "Termine / Absenzen".<br>
Ein Button wie "3 zu prüfen" daneben erinnert Sie an vergangene Termine, bei denen Sie Dozent:in sind und deren Anwesenheitskontrolle noch offen oder wieder geöffnet ist. Ein Klick darauf zeigt diese Termine im Werkzeug "Termine / Absenzen", im [Segment "Termine"](../Coaching_Events_Absences.de.md#tab_events) mit dem Filter-Tab "Pendent". Der Zeitraum steht auf "Individuell" und reicht vom ersten dieser Termine bis heute. Sind Sie auch Klassenlehrer:in, ist dort der Fokus "Als Dozent:in" gewählt.

!!! note "Hinweis"
    Das Widget ist eine Schnellübersicht der aktuellen Woche. Das vollständige Werkzeug "Termine / Absenzen" bietet zusätzlich die Segmente "Cockpit", "Absenzen" und "Personensuche", dazu "Meldungen" und "Rekurse", wenn diese in der System-Administration eingeschaltet sind.

[Zum Seitenanfang ^](#widgets_page)

---

## Das Kurs-Widget [:octicons-tag-16:{ title="ab Release 20.2 (OO-8863)" }](https://track.frentix.com/issue/OO-8863) {: #widget_courses}

Das Widget "Kurse" zeigt die Kurse, in denen Sie Betreuer:in, Besitzer:in oder Klassenlehrer:in sind. Klassenlehrer:innen betreuen die Teilnehmenden einer Durchführung im Course Planner über alle ihre Kurse. Das Widget erscheint, sobald Sie eine dieser Rollen haben, und zeigt dieselben Kurse wie die Kursliste unter dem Button [Kurse](../Coaching_Courses.de.md) der Navigation. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946)

![Markiertes Widget Kurse mit den Kennzahlen Relevant, Favoriten, Veröffentlicht und Freigabe Betreuer:innen, darunter die betreuten Kurse mit der Zahl der Teilnehmenden und der Button Alle anzeigen](../assets/coaching_widget_courses_v4_de.png){ class="shadow lightbox" title="Widgets auf der Einstiegsseite Coaching · 2026.12.09" }

Über der Tabelle stehen die Kennzahlen als Karten [:octicons-tag-16:{ title="ab Release 20.3 (OO-9195)" }](https://track.frentix.com/issue/OO-9195). In den Einstellungen des Widgets, Zahnrad "Einstellungen ändern", stehen zur Wahl:

* "Favoriten"
* "Alle"
* "Relevant"
* "Veröffentlicht"
* "Freigabe Betreuer:innen"
* "Beendet"

Standardmässig ist "Relevant" die Hauptkennzahl, dazu zeigt das Widget "Favoriten", "Veröffentlicht" und "Freigabe Betreuer:innen". Die Tabelle zeigt die Kurse der Hauptkennzahl, standardmässig bis zu 10. Unten steht zum Beispiel "10 von 23" mit "Relevant". Gibt es unter der Hauptkennzahl keine Kurse, steht dort: Keine Kurse unter "Relevant". Ein Klick auf eine Karte öffnet die Kursliste mit dem [gleichnamigen Tab](../Coaching_Courses.de.md#courses_filters). Wie Karten, Hauptkennzahl und Einstellungen zusammenspielen, beschreibt [Übersichtsseiten und Widgets](../../basic_concepts/Dashboard_Concept.de.md#key_figures). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955)

Welche Hauptkennzahl Sie auch wählen, das Widget ordnet die Kurse nach Relevanz: Oben stehen die Kurse, die Sie oft und vor kurzem geöffnet haben, und die Kurse, in die Sie neu aufgenommen wurden. Bei gleicher Relevanz entscheidet der Titel. Diese Reihenfolge ist im Widget fest. Die Karte "Relevant" dagegen wählt Kurse nach ihrem Status aus. Wie die Relevanz eines Kurses entsteht, beschreibt [Kurse finden: Kurse sortieren](../Courses.de.md#sort). In der Kursliste wählen Sie die Sortierung selbst, siehe [Coaching - Kurse: Kurse sortieren](../Coaching_Courses.de.md#courses_sort). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943)

Jede Zeile zeigt Bild und Titel des Kurses, darüber seinen Typ und, sofern eingetragen, sein Kennzeichen. Liegen Fortschrittswerte vor, zeigt darunter ein Balken den durchschnittlichen Fortschritt der Teilnehmenden. Hat der Kurs einen Erfolgsstatus, bewertet er also mit "Bestanden" oder "Nicht bestanden", zeigt ein zweiter Balken das Verhältnis von "Bestanden", "Nicht bestanden" und "Keine Angabe". Rechts steht die Zahl der Teilnehmenden mit dem Gruppensymbol. Bei Kursen mit Erfolgsstatus öffnet ein Klick auf die Zahl ein Fenster mit "Bestanden", "Nicht bestanden" und "Keine Angabe", je mit Anzahl und Prozent. Ein Klick auf Bild, Titel oder Balken öffnet den Kurs. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10091)" }](https://track.frentix.com/issue/OO-10091)

Über den Button "Alle anzeigen" gelangen Sie zur vollständigen Kursliste, Tab "Alle".

Fehlt das Widget, obwohl Sie eine der drei Rollen haben, ist es vielleicht ausgeblendet. Unter [Übersicht anpassen](#overview_customize) holen Sie es zurück.

[Zum Seitenanfang ^](#widgets_page)

---

## Übersicht anpassen [:octicons-tag-16:{ title="ab Release 20.3 (OO-9273)" }](https://track.frentix.com/issue/OO-9273) {: #overview_customize}

Unterhalb der Widgets steht der Button "Übersicht anpassen". Damit ordnen Sie die Kacheln neu an, blenden sie aus und holen sie zurück. Die Bedienung ist auf allen Übersichtsseiten gleich und dort einmal beschrieben: [Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md#customize)

[Zum Seitenanfang ^](#widgets_page)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Wer sieht was? >](Who_Sees_What.de.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.de.md)<br>
[Coaching - Termine und Absenzen >](../Coaching_Events_Absences.de.md)<br>
[Coaching - Kurse >](../Coaching_Courses.de.md)<br>
[Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md)<br>
[Kurse finden >](../Courses.de.md)

**Weiterführend**<br>
[Coaching - Übersicht >](index.de.md)<br>
[Modul Termine und Absenzen >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)

[Zum Seitenanfang ^](#widgets_page)
