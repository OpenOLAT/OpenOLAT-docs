# Coaching - Termine und Absenzen {: #events}

![Der Button Termine / Absenzen in der Gruppe Steuerung der Einstiegsseite Coaching führt zur kursübergreifenden Termin- und Absenzenverwaltung](assets/coaching_events_absences1_v3_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

!!! info "Voraussetzungen"

    Den Button "Termine / Absenzen" sehen Sie, wenn Systemadministrator:innen das [Modul Termine und Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md) aktiviert haben und Sie eine dieser Rollen haben:

    * Sie sind bei mindestens einem Termin als Dozent:in eingetragen.
    * Sie sind in einer Durchführung Klassenlehrer:in, und das Modul Course Planner ist eingeschaltet.

    Eine Rolle als Besitzer:in oder Betreuer:in eines Kurses genügt nicht. Alle Buttons im Vergleich zeigt der Abschnitt [Wer sieht welchen Button?](Coaching/Who_Sees_What.de.md#visibility). [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"}

Über den Button "Termine / Absenzen" in der Gruppe "Steuerung" der Einstiegsseite öffnen Sie die ganze Verwaltung. Die anstehenden Termine der laufenden Woche sehen Sie schon auf der Einstiegsseite im Widget "Termine", wenn Sie auch Besitzer:in, Betreuer:in oder Klassenlehrer:in sind.

In der Verwaltung stehen mehrere Schaltflächen nebeneinander, die Segmente "Cockpit", "Termine", "Absenzen", "Meldungen", "Rekurse" und "Personensuche". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. "Meldungen" und "Rekurse" erscheinen nur, wenn sie eingeschaltet sind. Die Bedingungen stehen in den Abschnitten [Meldungen](#tab_notices) und [Rekurse](#tab_appeals).

Hier sehen Sie die Termine und Absenzen über alle Kurse hinweg, für die Sie zuständig sind. Suchen Sie die Termine einer einzelnen Person, etwa als Linienvorgesetzte:r, finden Sie diese in der Detailansicht der Person im Tab [Termine & Abwesenheiten](Coaching_People/Person_Detail_View.de.md#tab_lectures). Dort gelten eigene Voraussetzungen.


## Als Dozent:in - Als Klassenlehrer:in [:octicons-tag-16:{ title="ab Release 14.1 (OO-4216)" }](https://track.frentix.com/issue/OO-4216) {: #tabs_coach-master_coach}

![Markierte Buttons Als Dozent:in und Als Klassenlehrer:in über den Segmenten wechseln die Rolle, für die Sie Termine und Absenzen sehen](assets/coaching_events_absences_events_coach-master_v3_de.png){ class="shadow lightbox" title="Werkzeug Termine des Coachings · 2026.12.09" }

Sind Sie Dozent:in von Terminen und zugleich Klassenlehrer:in einer Durchführung, wählen Sie mit den Fokus-Buttons über den Segmenten, für welche Rolle Sie die Termine und Absenzen sehen:

* **Als Dozent:in** zeigt die Termine, bei denen Sie als Dozent:in eingetragen sind.
* **Als Klassenlehrer:in** zeigt die Termine und Absenzen Ihrer Klassen, also der Durchführungen, in denen Sie Klassenlehrer:in sind.

Haben Sie nur eine der beiden Rollen, fehlt die Wahl des Fokus, und Sie sehen direkt die Termine dieser Rolle. Wer Klassenlehrer:in ist, wird im [Course Planner](../../manual_user/area_modules/Course_Planner/index.de.md) für jede Durchführung einzeln festgelegt. Dafür muss das Modul Course Planner eingeschaltet sein.

[Zum Seitenanfang ^](#events)

---


## Cockpit [:octicons-tag-16:{ title="ab Release 14.1 (OO-4215)" }](https://track.frentix.com/issue/OO-4215) {: #tab_cockpit}

Im Segment "Cockpit" sehen Sie die "Tagesübersicht" mit den Abschnitten "Termine", "Absenzen" und "Meldungen" für heute. Was darin steht, hängt davon ab, ob Sie oben den Fokus "Als Dozent:in" oder "Als Klassenlehrer:in" gewählt haben. Im Fokus "Als Klassenlehrer:in" fehlt der Abschnitt "Termine". Mit den Pfeilen und dem Datumsfeld rechts wechseln Sie zu einem anderen Tag.

Sind Termine vergangener Tage noch nicht abgeschlossen, nennt ein Hinweis über der Liste diese Tage. Ein Klick auf einen Tag zeigt seine Tagesübersicht.

Die Liste der Termine zählt je Termin die Teilnehmer:innen. Die Symbole über den Spalten bedeuten:

* Raute: alle Teilnehmer:innen
* Häkchen: anwesende Teilnehmer:innen
* Kreuz: abwesende Teilnehmer:innen
* Dreieck: unentschuldigte Dispense und Abmeldungen
* Ausrufezeichen: unentschuldigte Absenzen

![Markierte Datumswahl wechselt den Tag, die Terminzeile zeigt ihre Zähler, Button Absenzenerfassung für 09.12.2026 abschliessen schliesst den Tag ab; darunter Absenzen und Meldungen](assets/coaching_events_absences_tab_events_cockpit_v3_de.png){ class="shadow lightbox" title="Segment Cockpit im Werkzeug Termine des Coachings · 2026.12.09" }

Mit einem Klick auf das Buchsymbol in der Zeile eines Termins erfassen Sie die Absenzen.

Im 3-Punkte-Menü am Ende der Zeile exportieren Sie den Termin mit "Export" als Excel-Datei und laden die "Absenzenliste" und die "Präsenzliste" als PDF herunter.

Ein Klick auf den Kurstitel öffnet die Termine dieses Kurses.

Der Button "Absenzenerfassung für ... abschliessen" unter der Liste schliesst nach einer Bestätigung alle Termine dieses Tages ab. Er erscheint im Fokus "Als Dozent:in", wenn Systemadministrator:innen die [Tageserfassung Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md#daily_absence_recording) für alle Termine des aktuellen Tages erlauben. Die Einstellung liegt in der System-Administration unter: `Administration > Module > Termine und Absenzen > Segment "Konfiguration"`

[Zum Seitenanfang ^](#events)

---


## Termine {: #tab_events}

Im Segment "Termine" sehen Sie alle Termine, für die Sie zuständig sind. Mit den Buttons für den Zeitraum, den Filter-Tabs und den Filtern grenzen Sie die Liste ein.

Sind für Termine noch Absenzen zu erfassen, nennt ein Hinweis über den Buttons deren Anzahl. Der Link "Termin(e) mit offenen Abwesenheiten anzeigen" zeigt nur diese Termine.

![Markierte Zeitraum-Buttons, Filter-Tabs Alle, Relevant, Pendent, Abgeschlossene und Filter Status, Dozent:innen, Absenzen und Mehr... grenzen die Terminliste ein](assets/coaching_events_absences_tab_events_events_v3_de.png){ class="shadow lightbox" title="Segment Termine im Werkzeug Termine des Coachings · 2026.12.09" }

Mit dem Zahnrad rechts über der Liste wählen Sie, welche Spalten die Liste zeigt. In der Zeile eines Termins finden Sie:

* **Buchsymbol**: öffnet die Erfassung der Absenzen, sofern für die Termine dieses Kurses die Absenzenerfassung eingeschaltet ist.
* **Stern-Symbol**: Die Spalte zeigt, ob die Anwesenheit beim Termin obligatorisch ist.
* **3-Punkte-Menü**: Hier laden Sie unter anderem den Termin mit "Export" als Excel-Datei sowie die "Absenzenliste" und die "Präsenzliste" als PDF herunter.

Mit einem Klick auf das + am Anfang der Zeile klappen Sie die Detailansicht des Termins auf.

[Zum Seitenanfang ^](#events)

---


## Absenzen {: #tab_absences}

Absenzen erfassen Sie im Segment "Cockpit" oder "Termine" mit einem Klick auf das Buchsymbol in der Zeile eines Termins.

Im Segment "Absenzen" sehen Sie danach die erfassten Absenzen. Mit den Feldern über der Liste grenzen Sie sie ein:

* **Suche**: nach Benutzer:innen, Dozent:innen, Kurstiteln und Terminen.
* **Datum**: der Zeitraum, in dem die Absenzen liegen.
* **Anzeige**: "Alle" oder nur "Unentschuldigt".

![Markiertes Suchformular mit Suche, Datum und Anzeige Alle oder Unentschuldigt grenzt die Liste der erfassten Absenzen ein](assets/coaching_events_absences_tab_absences1_v3_de.png){ class="shadow lightbox" title="Segment Absenzen im Werkzeug Termine des Coachings · 2026.12.09" }

Um eine Absenz zu entschuldigen, setzen Sie in der ersten Spalte ein Häkchen bei der Absenz. Über der Liste erscheint dann der Button "Absenz entschuldigen".

![Sobald in der markierten Zeile ein Häkchen gesetzt ist, erscheint über der Liste der Button Absenz entschuldigen mit 1 ausgewählter Eintrag](assets/coaching_events_absences_authorize_v3_de.png){ class="shadow lightbox" title="Segment Absenzen im Werkzeug Termine des Coachings · 2026.12.09" }

[Zum Seitenanfang ^](#events)

---


## Meldungen {: #tab_notices}

Im Segment "Meldungen" stehen unter "Abmeldungen und Dispense" alle Meldungen zu Absenzen und Dispensen. Das Segment gibt es nur, wenn Systemadministrator:innen in der System-Administration die Option "Absenzen / Abmeldungen / Dispensen einschalten" eingeschaltet haben: `Administration > Module > Termine und Absenzen > Segment "Konfiguration"`

![Markierte Filter Suche, Art der Meldung, Grund und Datum grenzen die Meldungen ein; die Buttons Neue Absenzmeldung erfassen, Neue Dispens erfassen und Abmeldung legen eine neue Meldung an](assets/coaching_events_absences_tab_notices_v3_de.png){ class="shadow lightbox" title="Segment Meldungen im Werkzeug Termine des Coachings · 2026.12.09" }

Mit den Feldern über der Liste grenzen Sie die Meldungen ein:

* **Suche**: nach Benutzer:innen, Dozent:innen, Kurstiteln und Terminen.
* **Art der Meldung**: "Ohne Abmeldung", "Abgemeldet" oder "Dispensiert", dazu ein Häkchen bei "Entschuldigt", "Unentschuldigt" oder beiden.
* **Grund**: die Absenzenbegründungen, die Systemadministrator:innen vorgegeben haben, zum Beispiel Krankheit.
* **Datum**: der Zeitraum, in dem die Meldungen liegen.
* **Anzeige**: "Alle" oder nur "Unentschuldigt".

Eine neue Meldung erfassen Sie mit einem dieser Buttons:

* "Neue Absenzmeldung erfassen": Die Person fehlt, ohne sich abgemeldet zu haben.
* "Abmeldung": Die Person hat sich im Voraus abgemeldet.
* "Neue Dispens erfassen": Die Person ist von der Teilnahme [befreit](../basic_concepts/Events_and_Absences.de.md#dispensations).


[Zum Seitenanfang ^](#events)

---


## Rekurse {: #tab_appeals}

In diesem Segment sehen Sie die eingereichten Rekurse zu Ihren Terminen. Das Segment erscheint, wenn Systemadministrator:innen die [Rekursmöglichkeit gewährt](../../manual_admin/administration/Modules_Events_and_Absences.de.md#appeal_enabled) haben und Ihre Rolle Rekurse einsehen darf. Dafür gibt es je Rolle eine Option:

* ["Dozent:innen dürfen Rekurse einsehen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#teacher_see_appeal)
* ["Klassenlehrer:innen dürfen Rekurse einsehen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#mastercoach_see_appeal)

In der Regel bearbeiten Absenzenverwalter:innen die Rekurse in der kursübergreifenden [Absenzenverwaltung](../area_modules/Absence_Management.de.md).

Mit den Feldern über der Liste grenzen Sie die Rekurse ein:

* **Suche**: nach Benutzer:innen, Dozent:innen und Terminen.
* **Status**: "Pendent", "Abgelehnt" oder "Angenommen", einzeln oder zusammen. Voreingestellt ist "Pendent".
* **Datum**: der Zeitraum, in dem die Rekurse liegen.

Liegen offene Rekurse vor, nennt ein Hinweis über der Liste deren Anzahl.

Darf Ihre Rolle Rekurse auch bewilligen, steht am Ende jeder Zeile ein Stift-Symbol. Damit wählen Sie den Status des Rekurses und tragen die Begründung ein. Auch dafür gibt es je Rolle eine Option: ["Dozent:innen dürfen Rekurse bewilligen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#teacher_authorize_appeal) und ["Klassenlehrer:innen dürfen Rekurse bewilligen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#mastercoach_authorize_appeal).

![Markiert Hinweis, Suchformular und Rekursliste mit einem pendenten Rekurs zum Termin vom 02.12.2026: offene Rekurse sind sofort sichtbar und direkt bearbeitbar](assets/coaching_events_absences_tab_appeals_v3_de.png){ class="shadow lightbox" title="Segment Rekurse im Werkzeug Termine des Coachings · 2026.12.10" }

[Zum Seitenanfang ^](#events)

---


## Personensuche {: #tab_user_search}

In diesem Segment finden Sie die Teilnehmenden Ihrer Termine. Es beginnt mit der "Suche nach Teilnehmer:innen": Geben Sie einen Namen ein oder klicken Sie auf die Lupe, um alle Teilnehmenden zu sehen. Ein Klick auf eine Person öffnet ihre Übersicht mit "Tagesübersicht", "Termine und Absenzen", "Abmeldung / Dispense" und "Rekurse".

Sie können auch über einen Kurs oder ein Produkt zu den Personen gelangen. Dafür stehen neben dem grossen Titel zwei Links. Ein Klick auf einen Link wechselt die Suche; der grosse Titel zeigt danach, welche Suche gilt:

* **Suche nach Kurs** listet Ihre Kurse. Ein Klick auf einen Kurs zeigt seine Teilnehmenden.
* **Suche nach Produkt** listet die Elemente Ihrer Produkte, zum Beispiel Durchführungen. Ein Klick auf ein Element zeigt seine Teilnehmenden.

Mit dem Link "Suche nach Teilnehmer:innen" kehren Sie zur Personensuche zurück. Im Fokus "Als Klassenlehrer:in" steht zusätzlich "Suche nach Dozent:innen" zur Wahl.

![Markierter Titel Suche nach Teilnehmer:innen zeigt die gewählte Suche, die Links Suche nach Kurs und Suche nach Produkt wechseln sie; darunter ein Suchergebnis](assets/coaching_events_absences_tab_user_search_v3_de.png){ class="shadow lightbox" title="Segment Personensuche im Werkzeug Termine des Coachings · 2026.12.09" }

[Zum Seitenanfang ^](#events)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Wer sieht was? >](Coaching/Who_Sees_What.de.md)<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../learningresources/Course_Settings_Execution.de.md)<br>
[Coaching - Personen >](Coaching_People/index.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Absenzenverwaltung >](../area_modules/Absence_Management.de.md)

**Weiterführend**<br>
[Termine und Absenzen (Kurs-Administration) >](../learningresources/Events_and_absences.de.md)<br>
[Coaching - Kurse >](../../manual_user/area_modules/Coaching_Courses.de.md)<br>
[Coaching - Bildungsprodukte >](../../manual_user/area_modules/Coaching_Educational_Products.de.md)<br>
[Coaching - Bewertungsaufträge >](../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Coaching - Reports >](../../manual_user/area_modules/Coaching_Reports/index.de.md)<br>
[Coaching - Gruppen >](../../manual_user/area_modules/Coaching_Groups.de.md)<br>
[Coaching - Auftragsverwaltung >](../../manual_user/area_modules/Coaching_Order_Management.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../learningresources/Assessment_tool_overview/index.de.md)

[Zum Seitenanfang ^](#events)
