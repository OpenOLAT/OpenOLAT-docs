# Toolbar: Termine {: #toolbar_events}


Das Icon "Termine" erscheint in der Kurs-Toolbar, sobald im Kurs die "Termin- und Absenzenverwaltung" eingeschaltet ist:<br>
`Kurs > Administration > Einstellungen > Tab Durchführung`

Teilnehmer:innen, Betreuer:innen und Besitzer:innen des Kurses sehen das Icon. Was Sie nach dem Klick tun können, hängt von Ihrer Rolle ab.

## Aufruf als Teilnehmer:in {: #call_as_participant}

![Teilnehmende öffnen ihre Termine über das Icon Termine in der Kurs-Toolbar](assets/toolbar_events_participant1_v2_de.png){ class="shadow lightbox" title="Kurs-Toolbar in der Sicht der Teilnehmer:innen · 2026.10.09" }

Als Teilnehmer:in sehen Sie hier Ihre eigenen Termine mit den Angaben, die für Sie gelten. Absenzen erfassen Sie hier nicht.

Die Liste lässt sich über die Tabs "Alle", "Relevant", "Heute", "Bevorstehend" und "Vergangene" eingrenzen. "Relevant" ist voreingestellt und zeigt die Termine ab heute. Mit den beiden Symbolen rechts über der Liste wechseln Sie zwischen Zeitansicht und Tabellenansicht.

![Mit den Tabs grenzen Teilnehmende die Terminliste ein, mit den zwei Symbolen wechseln sie zwischen Zeitansicht und Tabellenansicht](assets/toolbar_events_participant2_v2_de.png){ class="shadow lightbox" title="Terminliste in der Sicht der Teilnehmer:innen · 2026.10.08" }

[Zum Seitenanfang ^](#toolbar_events)

---

## Aufruf als Betreuer:in {: #call_as_coach}

Als Betreuer:in öffnen Sie über das Icon "Termine" in der Kurs-Toolbar die Termine des Kurses. Dort erfassen Sie Absenzen und schliessen Termine ab. Neue Termine legen die Kursbesitzer:innen an. Unter "Rolle" sehen Sie, dass Sie den Kurs als Betreuer:in geöffnet haben.

![Das Icon Termine in der Kurs-Toolbar öffnet die Terminliste, die Rolle zeigt Betreuer:in](assets/toolbar_events_coach1_v2_de.png){ class="shadow lightbox" title="Kurs-Toolbar in der Sicht der Betreuer:innen · 2026.10.08" }

Nach dem Klick sehen Sie die Terminliste. Dürfen Sie auch [Rekurse](#appeals) einsehen, also Einsprachen von Teilnehmenden gegen eine erfasste Absenz, stehen darüber zwei Schaltflächen nebeneinander, die Segmente "Termine" und "Rekurse". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Die Segmente erscheinen, wenn in der System-Administration die Optionen ["Rekursmöglichkeit gewähren"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#appeal_enabled) und ["Dozent:innen dürfen Rekurse einsehen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#teacher_see_appeal) eingeschaltet sind.

Über der Liste wählen Sie, welche Termine Sie sehen: "Alle Betreuer:innen" zeigt alle Termine des Kurses, "Zeigt nur meine" nur die Termine, bei denen Sie als Dozent:in eingetragen sind. Was beim ersten Öffnen gilt, legt die System-Administration mit der Einstellung [Anzeige in Kursen](../../manual_admin/administration/Modules_Events_and_Absences.de.md#display_in_courses) fest. Danach merkt sich OpenOlat Ihre Wahl.

![Umschalter Alle Betreuer:innen und Zeigt nur meine, Tabs, Filter und Termine mit Statuslabels](assets/toolbar_events_coach2_v2_de.png){ class="shadow lightbox" title="Terminliste in der Sicht der Betreuer:innen" }



### Absenzen erfassen [:octicons-tag-16:{ title="ab Release 12.0 (OO-2637)" }](https://track.frentix.com/issue/OO-2637) {: #record_absences}

Ist einer Ihrer Termine vorbei und sind seine Absenzen noch nicht erfasst, steht über der Liste ein Hinweis mit der Anzahl dieser Termine. Ein Klick auf "Termin(e) mit offenen Abwesenheiten anzeigen" öffnet den Tab "Pendent", der nur diese Termine zeigt. Die Erfassung öffnen Sie mit einem Klick auf das Buch-Icon in der Zeile des Termins. Bei Terminen, bei denen Sie als Dozent:in eingetragen sind, erscheint es ab Beginn des Termins, bei den übrigen nach dem Ende.

![Der Hinweis über der Liste führt zu den Terminen mit offenen Absenzen, das Buch-Icon in der Zeile öffnet die Erfassung](assets/toolbar_events_coach_record_absences1_v2_de.png){ class="shadow lightbox" title="Terminliste in der Sicht der Betreuer:innen · 2026.10.08" }

Ein Termin ist in Einheiten unterteilt, zum Beispiel ein Nachmittag von 13.00 bis 16.00 Uhr in 3 Einheiten zu je einer Stunde. Die Absenzen erfassen Sie pro Einheit: In den Spalten "E. 1", "E. 2" und so weiter setzen Sie ein Häkchen bei jeder Einheit, in der eine Person gefehlt hat. Hat sich eine Person abgemeldet oder ist sie dispensiert, sind ihre Häkchen bereits gesetzt und gesperrt. Mit "Entschuldigt" markieren Sie eine entschuldigte Absenz und begründen sie. In der Spalte "Kommentar" halten Sie pro Person eine Bemerkung zum ganzen Termin fest.

![Absenzen pro Einheit mit Häkchen, eine entschuldigte Absenz mit Grund und Bemerkung und die Kommentarfelder je Teilnehmer:in](assets/toolbar_events_coach_record_absences2_v2_de.png){ class="shadow lightbox" title="Formular zum Erfassen der Absenzen · 2026.10.09" }

Möchten Sie die Erfassung später fortsetzen, klicken Sie unten auf "Absenzen zwischenspeichern".


### Termine abschliessen {: #close_events}

Sind alle Absenzen eines Termins erfasst, schliessen Sie den Termin so ab:

1. Icon "Termine" in der Toolbar klicken
2. Beim betreffenden Termin in der Liste auf das Buch-Icon klicken (Absenz editieren)
3. Button "Termine abschliessen" am unteren Rand der Liste klicken
4. Im Dialog "Termine abschliessen" das "Effektive Ende" prüfen, bei Bedarf eine "Bemerkung" eingeben und mit "Termine abschliessen" bestätigen

Ist in der System-Administration die Option ["Termine partiell durchgeführt zulassen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#partially_done) eingeschaltet, wählen Sie im Feld "Effektive Einheiten" zusätzlich, wie viele Einheiten tatsächlich stattgefunden haben.

![Beim Abschliessen eines Termins wählen Sie die effektiven Einheiten, prüfen das effektive Ende und geben bei Bedarf eine Bemerkung ein](assets/toolbar_events_coach_close_event_v2_de.png){ class="shadow lightbox" title="Dialog Termine abschliessen · 2026.10.09" }



### Termine absagen {: #cancel_events}

Einen Termin, der bereits begonnen hat, sagen Sie als Betreuer:in so ab. Dafür muss in der System-Administration die Option ["Terminstatus"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#event_status) eingeschaltet sein.

1. Icon "Termine" in der Toolbar klicken
2. Beim betreffenden Termin in der Liste auf das Buch-Icon klicken (Absenz editieren)
3. Button "Termine absagen" am unteren Rand der Liste klicken
4. Im Dialog "Termine absagen" eine "Begründung" wählen, sofern Ihre Organisation Begründungen hinterlegt hat, und mit "Termine absagen" bestätigen


### Menü am Zeilenende {: #lists_and_export}

Wer einen Termin vor- oder nachbereitet, braucht Listen zum Termin oder will ihn als Prüfung durchführen. Diese Aktionen liegen im 3-Punkte-Menü am Ende jeder Zeile. Als Betreuer:in finden Sie dort:

- **Als Prüfung markieren**: Der Termin wird im Prüfungsmodus durchgeführt, siehe [Termin als Prüfung markieren](#mark_event_as_exam). Ist der Termin bereits als Prüfung markiert, stehen an dieser Stelle "Prüfung editieren" und "Prüfung löschen".
- **Absenzenliste**: PDF-Liste der Teilnehmenden mit den erfassten Absenzen.
- **Präsenzliste**: PDF-Liste der Teilnehmenden zum Unterschreiben.
- **Log**: Excel-Datei mit den Änderungen an Termin und Absenzen.
- **Export**: Excel-Datei mit den Teilnehmenden des Termins und ihren Absenzen pro Einheit.

Bearbeiten, Kopieren und Löschen eines Termins stehen Betreuer:innen nicht zur Verfügung. Diese Einträge erhalten Kursbesitzer:innen: [3-Punkte-Menü der Kursbesitzer:innen](../learningresources/Events_and_absences.de.md#display_events)

Das folgende Bild zeigt das Menü bei einem Termin, der noch nicht als Prüfung markiert ist.

![Menü am Zeilenende in der Sicht der Betreuer:innen mit Als Prüfung markieren, Absenzenliste, Präsenzliste, Log und Export](assets/toolbar_events_coach_lists_and_export_v2_de.png){ class="shadow lightbox" title="Terminliste in der Sicht der Betreuer:innen · 2026.10.02" }



### Termin als Prüfung markieren [:octicons-tag-16:{ title="ab Release 14.0 (OO-4045)" }](https://track.frentix.com/issue/OO-4045) {: #mark_event_as_exam}

Findet ein Termin als Prüfung statt, sperrt OpenOlat für die Teilnehmenden während der Prüfung alles ausser den gewählten Kursbausteinen, auf Wunsch zusammen mit dem Safe Exam Browser. Sie markieren den Termin dafür selbst, ohne die Prüfungsverwaltung des Kurses zu öffnen:

1. Icon "Termine" in der Toolbar klicken
2. Beim betreffenden Termin das 3-Punkte-Menü am Ende der Zeile öffnen
3. "Als Prüfung markieren" klicken
4. Im Dialog "Prüfung" die Kursbausteine der Prüfung wählen und bei Bedarf "Safe Exam Browser verwenden" einschalten
5. Speichern

Datum und Zeit sowie die Teilnehmenden übernimmt die Prüfung aus dem Termin. Vorlaufzeit, Nachlaufzeit und die erlaubten IP-Adressen kommen aus den [Vorgabewerten des Kurses](../learningresources/Course_Settings_Execution.de.md#event_as_exam). Welche Felder zum Safe Exam Browser der Dialog zeigt, bestimmt die System-Administration für alle Kurse: entweder das Feld "Konfiguration" mit den Konfigurationsvorlagen oder das Feld "Safe Exam Browser Keys". Den Dialog beschreibt die Seite zum Prüfungsmodus: [Prüfungsmodus aus einem Termin](../learningresources/Assessment_mode.de.md#exam_from_event)

Nach dem Speichern zeigt die Spalte "Prüfung" der Terminliste ein Symbol, und im 3-Punkte-Menü stehen "Prüfung editieren" und "Prüfung löschen".

**Wer einen Termin als Prüfung markieren kann:** In der Toolbar erhalten Betreuer:innen und die Dozent:innen eines Termins den Eintrag, ausserdem Kursbesitzer:innen. Klassenlehrer:innen, Kursplaner:innen und Personen mit dem Kursrecht "Kurseditor" markieren Termine über `Kurs > Administration > Termine und Absenzen`. Principals sehen die Terminliste, erhalten den Eintrag aber nicht.

### Wenn "Als Prüfung markieren" fehlt {: #mark_as_exam_missing}

Der Eintrag erscheint nur, wenn alle folgenden Bedingungen erfüllt sind. Fehlt er, liegt die Ursache meist ausserhalb der Terminliste:

- **Der Prüfungsmodus ist systemweit eingeschaltet.** Ist er ausgeschaltet, fehlen auch "Prüfung editieren", "Prüfung löschen" und die Spalte "Prüfung". Den Schalter "Prüfungsmodus einschalten" setzen Systemadministrator:innen in der System-Administration unter `Administration > e-Assessment > Prüfungsverwaltung`.
- **Im Kurs können Termine als Prüfung markiert werden.** Massgebend ist die Option "Termin kann als Prüfung markiert werden". Überschreibt der Kurs die Standardkonfiguration, gilt die [Einstellung des Kurses](../learningresources/Course_Settings_Execution.de.md#event_as_exam), die Kursbesitzer:innen ändern. Sonst gilt die [Vorgabe der System-Administration](../../manual_admin/administration/Modules_Events_and_Absences.de.md#event_as_exam) für alle Kurse.
- **Der Termin hat kein Online Meeting mit BigBlueButton oder Microsoft Teams.** Ein Sitzungs-Link zu einem anderen Anbieter verhindert den Eintrag nicht. Ist der Termin bereits als Prüfung markiert, spielt das Online Meeting keine Rolle mehr: "Prüfung editieren" und "Prüfung löschen" bleiben verfügbar.
- **Die Rolle erlaubt das Markieren.** Principals erhalten den Eintrag nie, siehe oben.

[Zum Seitenanfang ^](#toolbar_events)



### Rekurse {: #appeals}

Halten Teilnehmende eine erfasste Absenz für falsch, reichen sie einen Rekurs ein. Im Segment "Rekurse" sehen Sie diese Rekurse mit Person, Termin, Einheiten und dem Stand in der Spalte "Rekurs". Bei vielen Rekursen zeigen Sie mit dem Filter rechts über der Liste nur die pendenten, angenommenen oder abgelehnten an.

![Im Segment Rekurse stehen die eingereichten Rekurse, der Filter rechts über der Liste grenzt sie nach ihrem Stand ein](assets/toolbar_events_coach_tab_appeals_v2_de.png){ class="shadow lightbox" title="Segment Rekurse in der Sicht der Betreuer:innen · 2026.10.08" }

In der Regel entscheiden Absenzenverwalter:innen über die Rekurse, und zwar für alle Kurse gemeinsam in der [Absenzenverwaltung](../area_modules/Absence_Management.de.md). Ist in der System-Administration die Option ["Dozent:innen dürfen Rekurse bewilligen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#teacher_authorize_appeal) eingeschaltet, entscheiden auch Sie: Klicken Sie auf den Stift in der Zeile des Rekurses, begründen Sie den Entscheid und setzen Sie den Status.


[Zum Seitenanfang ^](#toolbar_events)

---


## Aufruf als Besitzer:in {: #call_as_owner}

Kursbesitzer:innen steht das Icon ebenfalls zur Verfügung.

![Das Icon Termine in der Kurs-Toolbar öffnet die Terminverwaltung, die Rolle zeigt Besitzer:in](assets/toolbar_events_owner1_v2_de.png){ class="shadow lightbox" title="Kurs-Toolbar in der Sicht der Kursbesitzer:innen · 2026.10.09" }

Nach dem Klick öffnet sich die Ansicht zum Erfassen und Verwalten von Terminen und Absenzen, die weitestgehend der Ansicht unter `Kurs > Administration > Termine und Absenzen` entspricht. Die Anwesenheit aller Teilnehmer:innen des Kurses zeigt das Segment "Teilnehmer:innen".<br>
Siehe [Erfassung und Verwaltung der Absenzen in einem Kurs durch Kursbesitzer:innen >](../learningresources/Events_and_absences.de.md)<br>

Hier arbeiten Sie mit den Terminen selbst: Sie legen Termine an und erfassen Absenzen. Ob der Kurs Termine hat und wie Absenzen zählen, legen Sie in den [Kurseinstellungen](../learningresources/Course_Settings_Execution.de.md#config_event_and_absence_management) fest.

[Zum Seitenanfang ^](#toolbar_events)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Termine und Absenzen (Kurs-Administration) >](../learningresources/Events_and_absences.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../learningresources/Course_Settings_Execution.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](../learningresources/Assessment_mode.de.md)<br>
[Absenzenverwaltung >](../area_modules/Absence_Management.de.md)

**Weiterführend**<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Termine und Absenzen (Basiskonzept) >](../basic_concepts/Events_and_Absences.de.md)<br>
[Persönliche Werkzeuge: Absenzen >](../personal_menu/Absences.de.md)<br>
[Coaching - Übersicht >](../area_modules/Coaching/index.de.md)

[Zum Seitenanfang ^](#toolbar_events)

