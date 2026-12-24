# Absenzenverwaltung {: #absence_management}

## Steckbrief

Name | Absenzenverwaltung
---------|----------
Verfügbar seit | Release 14.1 (OO-4214)

## Was ermöglicht die Absenzenverwaltung?  {: #purpose}

Die Absenzenverwaltung dient der kursübergreifenden Bearbeitung von Absenzen durch Berechtigte mit der Rolle Absenzenverwalter:in. Sie öffnen sie in der Hauptnavigation unter:<br>
`Absenzenverwaltung`

Berechtigte mit dieser Rolle bearbeiten z. B. Dispensen und Rekurse. Diese Verwaltungsaufgabe geht über die einfache Erfassung hinaus, die in einem bestimmten Kurs stattfindet, und ist deshalb einer gesonderten Rolle zugeordnet.

Daneben können Absenzen auch an anderen Stellen abgefragt oder erfasst werden.<br>
Links zu Erklärungen der übrigen Punkte finden Sie unter den [weiterführenden Informationen](#further_information) und in den [Lernressourcen](../learningresources/Events_and_absences.de.md).

[Zum Seitenanfang ^](#absence_management)

---


## Wo finde ich die Absenzenverwaltung?  {: #access}

Berechtigte finden die kursübergreifende Absenzenverwaltung in der **Hauptnavigation**:

![Eintrag Absenzenverwaltung in der Hauptnavigation markiert, darunter die Segmente von Cockpit bis Report](assets/absence_mgmt_menu_v1_de.png){ class="shadow lightbox" title="Hauptnavigation mit geöffneter Absenzenverwaltung" }

!!! note "Hinweis"

    Der Menü-Eintrag kann auch an einer anderen Stelle in der Hauptnavigation stehen. Wenn viele Einträge in der Hauptnavigation angezeigt werden, kann "Absenzenverwaltung" unter "Mehr" ganz rechts enthalten sein.


[Zum Seitenanfang ^](#absence_management)

---

## Wer kann die Absenzenverwaltung benutzen? {: #users}

Ob die Absenzenverwaltung in einem bestimmten Kurs **verwendet** wird, entscheiden die Kursbesitzer:innen.

Das **Erfassen** der einzelnen Absenzen obliegt dann in der Regel den Betreuer:innen. Deshalb finden diese die Werkzeuge zum Erfassen in den Kursen oder im Bereich Coaching.<br>
Die Teilnehmer:innen erfassen ihre eigenen Absenzen/Abmeldungen/Rekurse im [persönlichen Menü >](../personal_menu/Absences.de.md).

Die in der Hauptnavigation angezeigte und nachstehend beschriebene Absenzenverwaltung steht dagegen **Absenzenverwalter:innen**, Principals und Administrator:innen zur Verfügung. In der kursübergreifenden Absenzenverwaltung kann auf alle Absenzen in der Gesamtschau zugegriffen werden und die berechtigten Personen können alle Absenzen umfassend **verwalten**.


[Zum Seitenanfang ^](#absence_management)

---

## Aktivierung des Moduls "Termine und Absenzen" {: #activation}

Wie alle Module schalten Systemadministrator:innen auch dieses Modul ein. Damit die Absenzenverwaltung in der Hauptnavigation verfügbar ist, muss das Modul "Termine und Absenzen" in der System-Administration eingeschaltet sein:<br>
`Administration > Module > Termine und Absenzen`<br>
Mehr dazu finden Sie unter [Modul Termine und Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md).

In einem bestimmten Kurs schaltet OpenOlat die Termin- und Absenzenverwaltung selbst ein, sobald für den Kurs ein Termin mit "Termin hinzufügen" erstellt wird, zum Beispiel im Course Planner. Von Hand ein- und ausschalten und für den Kurs konfigurieren können Kursbesitzer:innen sie in der Kurs-Administration:<br>
`Kurs > Administration > Einstellungen > Tab "Durchführung" > Abschnitt "Konfiguration Termin- und Absenzenverwaltung im Kurs"`<br>
Mehr dazu, auch zu den Fällen, in denen OpenOlat die Funktion nicht selbst einschaltet, finden Sie unter [Kurseinstellungen - Tab Durchführung](../learningresources/Course_Settings_Execution.de.md#lecture_enabled). [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9711)" }](https://track.frentix.com/issue/OO-9711){:target="_blank"}

[Zum Seitenanfang ^](#absence_management)

---

## Welche Hauptfunktionen/Bestandteile hat die Absenzenverwaltung? {: #features}

Nach dem Aufruf der Absenzenverwaltung stehen oben mehrere Schaltflächen nebeneinander, die Segmente. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter:

- [Cockpit](#tab_cockpit)
- [Termine](#tab_events)
- [Absenzen](#tab_absences)
- [Meldungen](#tab_notices)
- [Rekurse](#appeals)
- [Personensuche](#user_search)
- [Report](#report)

Zwei Segmente sehen Sie nur, wenn Systemadministrator:innen die zugehörige Option in der System-Administration eingeschaltet haben: "Meldungen" mit "Absenzen / Abmeldungen / Dispensen einschalten" und "Rekurse" mit ["Rekursmöglichkeit gewähren"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#appeal_enabled). Beide Optionen liegen unter:<br>
`Administration > Module > Termine und Absenzen > Segment "Konfiguration"`

[Zum Seitenanfang ^](#absence_management)

---



## Cockpit {: #tab_cockpit}

Das Cockpit zeigt in zwei Abschnitten untereinander die Absenzen und die Meldungen eines Tages. Standardmässig sehen Sie den aktuellen Tag, rechts oben wählen Sie einen anderen.

In beiden Abschnitten wählen Sie unter "Anzeige", ob die Liste alle Einträge zeigt ("Alle") oder nur die unentschuldigten ("Unentschuldigt"). Diesen Umschalter gibt es, wenn in der System-Administration die Option [Entschuldigte Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md#authorized_absences) eingeschaltet ist: `Administration > Module > Termine und Absenzen > Segment "Konfiguration"`. Den gleichen Umschalter finden Sie dann in den Segmenten "Absenzen" und "Meldungen".

![Tagesübersicht mit zwei Absenzen und leerem Abschnitt Meldungen, je mit dem Umschalter Anzeige, rechts oben die Datumswahl](assets/absence_mgmt_cockpit1_v1_de.png){ class="shadow lightbox" title="Segment Cockpit der Absenzenverwaltung" }

[Zum Seitenanfang ^](#absence_management)

---


## Termine {: #tab_events}

Das Segment "Termine" listet die Termine kursübergreifend auf. Mit den Zeitraum-Schaltflächen, den Schnellfiltern und den Filtern grenzen Sie die Liste ein. Den Filter "Produkt" sehen Sie nur, wenn Sie mindestens ein Produkt verwalten.

Rechts oben steht für Absenzenverwalter:innen und Administrator:innen der Button "Termin hinzufügen". Er ist hier ausgegraut, weil weder eine Durchführung noch ein Produkt gewählt ist. Termine erstellen Sie im Course Planner, mehr dazu unter [Course Planner: Termine](Course_Planner_Events.de.md#create_events).

![Terminliste mit Zeitraum-Schaltflächen, Schnellfiltern und den Filtern Produkt, Durchführung, Dozenten und Absenzen über der Tabelle](assets/absence_management_events_v2_de.png){ class="shadow lightbox" title="Segment Termine der Absenzenverwaltung · 2026.10.07" }

[Zum Seitenanfang ^](#absence_management)

---


## Absenzen {: #tab_absences}

Das Segment "Absenzen" listet die erfassten Absenzen auf. Mit dem Suchfeld können Sie nach Benutzer:innen, Dozent:innen, Kurstiteln und Terminen suchen. Den Zeitraum grenzen Sie mit dem Datumsbereich ein. Unter "Anzeige" wählen Sie, ob die Liste alle Absenzen zeigt ("Alle") oder nur die unentschuldigten ("Unentschuldigt").

![Suchfeld und Datumsbereich über der Absenzenliste mit den Spalten Kurs, Termin, Abwesend und Entschuldigt](assets/absence_mgmt_absences1_v1_de.png){ class="shadow lightbox" title="Segment Absenzen der Absenzenverwaltung" }

[Zum Seitenanfang ^](#absence_management)

---


## Meldungen {: #tab_notices}

Das Segment "Meldungen" listet die Abmeldungen und Dispense auf. Eine Meldung für eine Person erfassen Sie mit einer dieser Schaltflächen:

- "Neue Absenzmeldung erfassen": Die Person fehlt, ohne sich abgemeldet zu haben.
- "Abmeldung": Die Person hat sich im Voraus abgemeldet.
- "Neue Dispens erfassen": Die Person ist von der Teilnahme [befreit](../basic_concepts/Events_and_Absences.de.md#dispensations).

![Abmeldungen und Dispense mit Filtern nach Art der Meldung, Grund und Datum sowie drei Schaltflächen für neue Meldungen](assets/absence_mgmt_notices1_v1_de.png){ class="shadow lightbox" title="Segment Meldungen der Absenzenverwaltung" }

Mit dem Suchfeld können Sie nach Benutzer:innen, Dozent:innen, Kurstiteln und Terminen suchen. Die Filter "Art der Meldung", "Grund" und "Datum" grenzen die Liste weiter ein. Sind entschuldigte Absenzen eingeschaltet, legen Sie mit den Kontrollkästchen "Entschuldigt" und "Unentschuldigt" fest, welche Meldungen die Suche findet. Unter "Anzeige" wählen Sie zwischen "Alle" und "Unentschuldigt".

[Zum Seitenanfang ^](#absence_management)

---


## Rekurse {: #appeals}

Das Segment "Rekurse" listet die Einsprüche von Teilnehmer:innen gegen erfasste Absenzen auf. Mit dem Suchfeld können Sie nach Benutzer:innen, Dozent:innen und Terminen suchen. Der Filter "Status" zeigt die Rekurse nach ihrem Stand: pendent, abgelehnt oder angenommen. Mit "Datum" grenzen Sie den Zeitraum ein.

Um über einen Rekurs zu entscheiden, klicken Sie auf das Stift-Symbol am Ende der Zeile, wählen den Status und tragen die Begründung ein.

![Rekursliste mit dem Statusfilter Pendent, Abgelehnt und Angenommen und einem angenommenen Rekurs](assets/absence_mgmt_appeals1_v1_de.png){ class="shadow lightbox" title="Segment Rekurse der Absenzenverwaltung" }

Teilnehmer:innen reichen einen Rekurs innerhalb der [Rekursfrist](../../manual_admin/administration/Modules_Events_and_Absences.de.md#appeal_period) ein. Systemadministrator:innen legen sie systemweit in der System-Administration fest: `Administration > Module > Termine und Absenzen > Segment "Konfiguration"`.

[Zum Seitenanfang ^](#absence_management)

---


## Personensuche {: #user_search}

Die Personensuche findet Teilnehmer:innen. Über die Links neben dem Titel wechseln Sie zur Suche nach Dozent:innen, nach Kurs oder nach Produkt.

![Suche nach Teilnehmer:innen mit den Links Suche nach Dozenten, Suche nach Kurs und Suche nach Produkt, darunter die Trefferliste](assets/absence_management_user_search_v2_de.png){ class="shadow lightbox" title="Segment Personensuche der Absenzenverwaltung · 2026.10.07" }


[Zum Seitenanfang ^](#absence_management)

---


## Report {: #report}

Der Report fasst die Anwesenheiten je Person zusammen: als "Aggregierte Liste" über alle Kurse oder als "Detaillierte Liste" je Kurs. Das Segment öffnet zuerst ein Suchformular; die Listen erscheinen nach der Suche. Mit "Export" laden Sie das Ergebnis herunter. Der Report berücksichtigt nur Kurse mit dem Status "Veröffentlicht" oder "Beendet".

![Je Person über alle Kurse die Einheiten, Anwesend, Unentschuldigt, Entschuldigt, Dispensiert und % Anwesend, dazu Export](assets/absence_management_report_aggregated_v2_de.png){ class="shadow lightbox" title="Aggregierte Liste im Segment Report · 2026.10.07" }

![Dieselben Kennzahlen je Person und Kurs, ergänzt um die Spalten Kurs und Kurs Kennzeichen](assets/absence_management_report_detailed_v2_de.png){ class="shadow lightbox" title="Detaillierte Liste im Segment Report · 2026.10.07" }


[Zum Seitenanfang ^](#absence_management)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Termine und Absenzen >](../learningresources/Events_and_absences.de.md)<br>
[Persönliche Werkzeuge: Absenzen >](../personal_menu/Absences.de.md)<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../learningresources/Course_Settings_Execution.de.md)<br>
[Course Planner: Termine >](../area_modules/Course_Planner_Events.de.md)

**Weiterführend**<br>
[Basiskonzept Termine und Absenzen >](../basic_concepts/Events_and_Absences.de.md)<br>
[Toolbar: Termine >](../learningresources/Toolbar_Events.de.md)<br>
[Coaching - Übersicht >](../area_modules/Coaching/index.de.md)


[Zum Seitenanfang ^](#absence_management)
