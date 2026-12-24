# Coaching - Auftragsverwaltung {: #order_management}


![Der Button Auftragsverwaltung in der Gruppe Administration der Einstiegsseite Coaching führt zur Verwaltung der Korrektor:innen, ihrer Korrekturaufträge und der offenen Zuweisungen von Betreuenden](assets/coaching_order_management1_v2_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

Wenn mehrere Personen Tests von Hand korrigieren oder wenn Teilnehmende auf betreuende Personen verteilt werden, behalten Sie in der Auftragsverwaltung den Überblick darüber, wer was noch zu erledigen hat. Das Menü fasst dafür zwei Bereiche zusammen: den Korrektur-Workflow für die manuelle Bewertung von OpenOlat Tests und die offenen Zuweisungen von Betreuenden zu Teilnehmenden.

In der Lernressource Test kann der [Korrektur-Workflow](../learningresources/Test_correction_workflow.de.md) aktiviert werden. Sie können dann einem Test eine oder mehrere Personen als Korrektor:innen zuordnen.

In der Auftragsverwaltung stehen drei Schaltflächen nebeneinander, die Segmente "Korrektor:innen", "Korrekturaufträge" und "Offene Zuweisungen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Liste darunter.

Die ersten beiden Segmente gehören zum Korrektur-Workflow. Sie erscheinen, wenn der Korrektur-Workflow in der System-Administration eingeschaltet ist und Sie eine dieser Rollen haben:

* Administrator:in oder Lernressourcenverwalter:in
* Besitzer:in eines Tests, bei dem der Korrektur-Workflow aktiviert ist

Das Segment "Offene Zuweisungen" hat eigene Voraussetzungen, sie stehen in [seinem Abschnitt](#tab_open_grading_assignments). Wer den Button "Auftragsverwaltung" auf der Einstiegsseite sieht, zeigt der Abschnitt [Wer sieht welchen Button?](Coaching/Who_Sees_What.de.md#visibility).

[Zum Seitenanfang ^](#order_management)

---


## Korrektor:innen [:octicons-tag-16:{ title="ab Release 15.0 (OO-4446)" }](https://track.frentix.com/issue/OO-4446) {: #tab_correctors}

Hier erhalten Sie einen Überblick über alle Ihre Korrektor:innen und deren Bewertungsstand. Mit den Feldern "Status", "Korrektor:in", "Test" und "Korrekturzeitraum" grenzen Sie die Liste ein.

![Je Korrektor:in Status, Anzahl Total, Erledigt, Offen und Überfällig, die älteste Zuweisung und Urlaub, dazu Filter und der Button Korrektor:in hinzufügen](assets/coaching_order_management_tab_correctors_v2_de.png){ class="shadow lightbox" title="Segment Korrektor:innen der Auftragsverwaltung · 2026.12.09" }

Die Spalten der Liste zeigen,

* wie viele Tests ein:e Korrektor:in insgesamt bewerten soll,
* wie viele davon schon erledigt sind,
* wie viele offen sind und welche überfällig sind,
* seit wann der älteste offene Auftrag zugewiesen ist (Spalte "Älteste"),
* ob eine Abwesenheit hinterlegt ist (Spalte "Urlaub")
* und welche Korrekturzeit vorgesehen ist.

Die Spalte "Status" zeigt, ob eine Korrektor:in aktiviert oder deaktiviert ist. Die Spalte "Korrektur (echte Minuten)" zeigt die tatsächlich erfasste Korrekturzeit. Welche Rollen diese Spalte sehen, legt die System-Administration unter `Administration > e-Assessment > Test` im Segment "Korrektur-Workflow" fest.

Über den Button "Korrektor:in hinzufügen" fügen Sie einem Test weitere Korrektor:innen hinzu. Bestehende Zuordnungen können Sie deaktivieren.

Ein Hinzufügen von Korrektor:innen ist ebenfalls direkt bei der jeweiligen [Test-Lernressource](../learningresources/Test_correction_workflow.de.md#tab_correctors) möglich.

Im Zeilenmenü einer Korrektor:in öffnen Sie den Eintrag "Report herunterladen" und erzeugen so eine Excel-Datei mit dem Stand der Korrekturaufträge dieser Korrektor:in. Aufbau und Filter des Reports beschreibt der Abschnitt [Test: Korrektur-Workflow, Report / Excel-Export](../learningresources/Test_correction_workflow.de.md#report_export). [:octicons-tag-16:{ title="ab Release 21.0 (OO-9569)" }](https://track.frentix.com/issue/OO-9569)

Dasselbe Zeilenmenü führt zu den weiteren Aktionen:

* "Zuweisungen anzeigen" wechselt in das Segment "Korrekturaufträge" mit den Aufträgen dieser Person.
* "Korrektor:in kontaktieren" öffnet eine E-Mail.
* "Abwesenheit erfassen" hinterlegt eine Abwesenheit, die anschliessend in der Spalte "Urlaub" erscheint.
* "Entfernen" nimmt die Person als Korrektor:in zurück und verteilt ihre Zuweisungen neu.

Ist eine Korrektor:in deaktiviert, steht statt "Deaktivieren" der Eintrag "Aktivieren" zur Verfügung.

![Zeilenmenü mit Zuweisungen anzeigen, Korrektor:in kontaktieren, Report herunterladen, Abwesenheit erfassen, Deaktivieren und Entfernen.](assets/coaching_order_management_report_download_v1_de.png){ class="shadow lightbox" title="Zeilenmenü im Segment Korrektor:innen" }



[Zum Seitenanfang ^](#order_management)

---


## Korrekturaufträge {: #tab_grading_assignments}

Wollen Sie wissen, welcher Test gerade bei wem liegt und was davon überfällig ist, finden Sie hier alle Korrekturaufträge Ihrer Tests mit der zuständigen Korrektor:in und deren Stand.

Über den Button "Bericht" erzeugen Sie den Excel-Report über die angezeigten Korrekturaufträge. Aufbau und Filter des Reports beschreibt der Abschnitt [Test: Korrektur-Workflow, Report / Excel-Export](../learningresources/Test_correction_workflow.de.md#report_export).

![Für zwei ausgewählte Korrekturaufträge die Aktionen Korrektor:in wählen, wechseln, kontaktieren, Frist verlängern und Entfernen, darüber der Button Bericht](assets/coaching_order_management_tab_grading_assignments_v2_de.png){ class="shadow lightbox" title="Segment Korrekturaufträge der Auftragsverwaltung · 2026.12.09" }

Wählen Sie einzelne Korrekturaufträge aus, erscheinen die Aktionen "Korrektor:in wählen", "Korrektor:in wechseln", "Korrektor:in kontaktieren", "Frist verlängern" und "Entfernen". "Entfernen" hebt nur die Zuordnung zur Korrektor:in auf, der Korrekturauftrag selbst bleibt bestehen.


Ihre eigenen Korrekturaufträge als Korrektor:in finden Sie nicht hier, sondern unter `Coaching > Bewertungsaufträge`: [Coaching: Bewertungsaufträge](Coaching_Assessment_Orders.de.md#tab_grading_assignments).


[Zum Seitenanfang ^](#order_management)

---


## Offene Zuweisungen [:octicons-tag-16:{ title="ab Release 17.2.1 (OO-6698)" }](https://track.frentix.com/issue/OO-6698) {: #tab_open_grading_assignments}

Verteilen Sie die Teilnehmenden einer Aufgabe auf mehrere betreuende Personen, sehen Sie hier über alle Ihre Kurse hinweg, wo diese Verteilung noch nicht vollständig ist.

Angezeigt werden die Kursbausteine "Aufgabe", bei denen die "Zuweisung Betreuende/Teilnehmende" eingeschaltet ist und teilnehmende Personen noch keiner betreuenden Person zugewiesen sind. Die Spalte "Offene Zuweisungen" zeigt, wie viele Zuweisungen in diesem Kursbaustein noch offen sind. Über den Namen des Kursbausteins oder über die Anzahl öffnen Sie ihn direkt, über den Link "Zuweisen" weisen Sie die Betreuenden zu.

![Je Kurs und Kursbaustein die Anzahl offener Zuweisungen, hier 4 beim Kursbaustein Projektarbeit, und der Link Zuweisen](assets/coaching_order_management_tab_open_grading_assignments_v2_de.png){ class="shadow lightbox" title="Segment Offene Zuweisungen der Auftragsverwaltung · 2026.12.09" }

Welche Kurse die Liste enthält, hängt von Ihrer Rolle ab:

* Administrator:innen, Lernressourcenverwalter:innen und Principals sehen die Kurse der Organisationen, in denen sie diese Rolle haben, und die Kurse, die sie besitzen.
* Besitzer:innen eines Tests, bei dem der Korrektur-Workflow aktiviert ist, sehen die Kurse, die sie besitzen.

Ohne die beiden Segmente zum Korrektur-Workflow zeigt die Auftragsverwaltung direkt diese Liste.


[Zum Seitenanfang ^](#order_management)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Wer sieht was? >](Coaching/Who_Sees_What.de.md)<br>
[Test: Korrektur-Workflow >](../learningresources/Test_correction_workflow.de.md)<br>
[Coaching: Bewertungsaufträge >](../area_modules/Coaching_Assessment_Orders.de.md)

**Weiterführend**<br>
[Coaching: Personen >](../area_modules/Coaching_People/index.de.md)<br>
[Coaching: Kurse >](../area_modules/Coaching_Courses.de.md)<br>
[Coaching: Bildungsprodukte >](../area_modules/Coaching_Educational_Products.de.md)<br>
[Coaching: Termine / Absenzen >](../area_modules/Coaching_Events_Absences.de.md)<br>
[Coaching: Reports >](../area_modules/Coaching_Reports/index.de.md)<br>
[Coaching: Gruppen >](../area_modules/Coaching_Groups.de.md)<br>
[Rollen >](../basic_concepts/Roles/index.de.md)<br>
[Bewertungswerkzeug >](../learningresources/Assessment_tool_overview/index.de.md)

[Zum Seitenanfang ^](#order_management)
