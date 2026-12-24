# Persönliche Werkzeuge: Absenzen {: #pers_tools_absences}

![Menü Persönliche Werkzeuge mit dem Eintrag Absenzen, der die eigenen Termine, Absenzen, Abmeldungen, Dispense und Rekurse aller Kurse mit Absenzenmanagement zeigt](assets/pers_menu_absences_v3_de.png){ class="aside-right lightbox"}

## Steckbrief

Name | Absenzen
---------|----------
Icon | :o_icon_o_icon_lecture:
Verfügbar seit | Release 12.0 (OO-2636)
Funktionsgruppe | Persönliche Werkzeuge
Verwendungszweck | Ihre Termine und Absenzen aus Kursen mit Absenzenmanagement einsehen
Spezialität / Hinweis | Erscheint nur, wenn die Administration das Modul "Termine und Absenzen" einschaltet

Ist das Modul Termine und Absenzen eingeschaltet, sehen Sie im persönlichen Menü unter "Absenzen" die Kurse, in denen das Absenzenmanagement verwendet wird. Alle Benutzer:innen können dort ihre eigenen Absenzen ansehen und, soweit erlaubt, bearbeiten.

Angezeigt werden nicht nur Ihre persönlichen Absenzen in diesen Kursen (Termine), sondern der Übersicht halber auch alle Termine, die zum Gesamtprogramm der Kurse gehören und regulär zu besuchen wären.

Ausserdem werden Ihnen Abmeldungen, Dispense und Rekurse angezeigt.

Die Ansichten sind auf bis zu vier Tabs verteilt. Die Tabs "Abmeldung / Dispense" und "Rekurse" erscheinen nur, wenn Systemadministrator:innen Abmeldungen bzw. Rekurse eingeschaltet haben. Oberhalb der Tabs steht der Button "Abmeldung", sofern Teilnehmer:innen sich selbst abmelden dürfen (siehe Tab Abmeldung / Dispense).

![Die vier Tabs Tagesübersicht, Termine und Absenzen, Abmeldung / Dispense und Rekurse sowie rechts oben der Button Abmeldung, beide markiert](assets/pers_menu_absences_tabs_v1_de.png){ class="shadow lightbox" title="Absenzen in den persönlichen Werkzeugen" }

## Tab Tagesübersicht {: #tab_overview}

Im Tab "Tagesübersicht" sehen Sie die Termine und eventuelle Absenzen des aktuellen Tages. Um einen anderen Tag anzuzeigen, wählen Sie rechts oben über der Tabelle den gewünschten Tag aus.

![Lektionen des gewählten Tages nach Zeit, Kurs, Lektionenblock und Ort, rechts oben die markierte Datumsauswahl mit Pfeilen für den Tageswechsel](assets/pers_menu_absences_day_v2_de.png){ class="shadow lightbox" title="Tab Tagesübersicht in den persönlichen Werkzeugen" }

[Zum Seitenanfang ^](#pers_tools_absences)

---

## Tab Termine und Absenzen {: #tab_events_absences}

Sie erfahren hier, wie viele Termine pro Kurs erfasst sind und wie sich Ihre Anwesenheit bzw. Abwesenheit pro Kurs konkret verteilt. Auch der bisherige Fortschritt wird angezeigt. Dabei steht grün für Anwesenheit in einer Einheit, orange für "entschuldigt", rot für "unentschuldigt abwesend" und grau für "dispensiert". Darüber hinaus können über die Option "Details" weitere Einzelheiten angezeigt werden. In der Spalte mit dem Warndreieck erscheint ein rotes Ausrufezeichen, wenn die Anwesenheitsquote unter das geforderte Minimum fällt. Oberhalb der Tabelle finden Sie die Buttons "Drucken" und "Log".

![Eine Zeile pro Kurs mit Einheiten, Anwesend, Unentschuldigt, Entschuldigt, Dispensiert, Fortschrittsbalken und Anwesenheitsquote, darüber die Buttons Drucken und Log](assets/pers_menu_absences_lectures_v2_de.png){ class="shadow lightbox" title="Tab Termine und Absenzen in den persönlichen Werkzeugen" }

Die Liste ist vollständig: Sie führt Ihre Termine unabhängig davon, woher der Kurs kommt. Gehören Kurse zu einem Bildungsprodukt des Course Planners, trennt die Liste sie in die Abschnitte **Absenzen innerhalb eines Produkts** und **Absenzen ausserhalb eines Produkts**. Termine aus Projekten erscheinen hier nicht, sie werden im Projekt selbst geführt.

[Zum Seitenanfang ^](#pers_tools_absences)

---

## Tab Abmeldung / Dispense {: #tab_notices_dispensation}

Hier sehen Sie die Abmeldungen und Dispense, die für Sie erfasst sind. Mit einer Abmeldung melden Sie im Voraus, dass Sie an einem Termin fehlen. Ein Dispens befreit Sie im Voraus von der Anwesenheitspflicht.

Erlaubt Ihre Organisation, dass Sie sich selbst abmelden, steht rechts oben der Button "Abmeldung". Andernfalls erfassen Dozent:innen oder Absenzenverwalter:innen die Einträge für Sie. Systemadministrator:innen schalten die Option "Teilnehmer:innen dürfen sich abmelden" unter `Administration > Module > Termine und Absenzen > Segment "Berechtigungen"` ein.

![Erfasste Abmeldungen und Dispense je Kurs mit Einheiten, Dozenten, Datum, Von, Bis, Begründung und Art, dazu der Filter Anzeige mit Alle oder Unentschuldigt](assets/Abmeldung_Dispense.jpg){ class="shadow lightbox" title="Tab Abmeldung / Dispense in den persönlichen Werkzeugen" }

[Zum Seitenanfang ^](#pers_tools_absences)

---

## Tab Rekurse {: #tab_appeals}

Sind Sie mit einer eingetragenen Absenz nicht einverstanden, reichen Sie einen Rekurs ein. Hier sind Ihre Rekurse aufgelistet. Ob auch Dozent:innen oder Klassenlehrer:innen sie sehen, legen Systemadministrator:innen fest: `Administration > Module > Termine und Absenzen > Segment "Berechtigungen"`.

![Leere Rekursliste mit der Meldung, dass kein Rekurs den Kriterien entspricht, rechts oben das Filter-Icon](assets/pers_menu_absences_appeals_v2_de.png){ class="shadow lightbox" title="Tab Rekurse in den persönlichen Werkzeugen" }

Einen Rekurs reichen Sie im Tab "Termine und Absenzen" ein: Öffnen Sie beim Kurs die "Details" und klicken Sie beim Termin auf "Rekurs". Die Nachricht geht an die Dozent:innen des Termins und an die Besitzer:innen des Kurses.

An dieser Stelle sehen Sie beim Termin auch, ob ein Rekurs möglich ist:

* "Ab" mit einem Datum: Der Rekurs ist ab diesem Tag möglich. Bis dahin läuft die Sperrfrist, die am Tag des Termins beginnt.
* "Rekurs": Die Rekursfrist läuft. Fahren Sie mit der Maus über den Link, sehen Sie das Anfangs- und das Enddatum.
* "Geschlossen": Die Rekursfrist ist abgelaufen.

Die Länge der beiden Fristen legen Systemadministrator:innen für alle Kurse fest, unter `Administration > Module > Termine und Absenzen > Segment "Konfiguration"`.

[Zum Seitenanfang ^](#pers_tools_absences)

---

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Termine und Absenzen (Basiskonzept) >](../basic_concepts/Events_and_Absences.de.md)<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../learningresources/Course_Settings_Execution.de.md)<br>
[Termine und Absenzen (Kurs) >](../learningresources/Events_and_absences.de.md)<br>
[Toolbar: Termine >](../learningresources/Toolbar_Events.de.md)<br>
[Coaching - Termine und Absenzen >](../area_modules/Coaching_Events_Absences.de.md)<br>
[Coaching - Übersicht >](../area_modules/Coaching/index.de.md)<br>
[Absenzenverwaltung >](../area_modules/Absence_Management.de.md)

[Zum Seitenanfang ^](#pers_tools_absences)
