# Coaching - Übersicht {: #coaching}

## Steckbrief

Name | Coaching Tool
---------|----------
Verfügbar seit | Release 10.0 (2014)

## Wozu dient das Coaching Tool? {: #purpose}

Das Coaching Tool dient der kursübergreifenden Organisation und Verwaltung von Kursen, Teilnehmenden und Gruppen, der Korrektur von bewertbaren Kursbausteinen, der Verwaltung von Terminen und Absenzen und dem Korrektur-Workflow von OpenOlat-Tests.

Mit dem Coaching Tool haben Kursbesitzer:innen, Kursbetreuer:innen, Gruppenbetreuer:innen, Ausbildungsverantwortliche und andere Berechtigte die Möglichkeit, alle ihnen zugewiesenen Kurs- oder Gruppenteilnehmenden auf einen Blick zu sehen und zu verwalten. Sie gelangen von diesen Übersichten dann schnell auf unterschiedlichen Wegen zum Bewertungswerkzeug für einzelne Teilnehmende.

![Einstiegsseite Coaching, erweitert: Personen und Kurse führt zu den Betreuten, Steuerung zu den Werkzeugen, jeder Eintrag mit einem Satz zum Inhalt; darunter die Widgets Kurse und Termine](../assets/coaching_tools_v4_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

---


## Navigation der Einstiegsseite [:octicons-tag-16:{ title="ab Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039) {: #tools}

Die Einstiegsseite des Coachings zeigt Ihnen auf einen Blick, wohin Sie für Ihre Betreuungsarbeit wechseln. Die Navigation ordnet die Einträge in die drei Gruppen "Personen und Kurse", "Steuerung" und "Administration". In der erweiterten Darstellung steht unter jedem Eintrag ein kurzer Satz, der sagt, was dahinter liegt. Bis Release 21.1 standen dieselben Ziele als Buttons in Bereichen: Was im Bereich "Coaching" stand, finden Sie jetzt unter "Personen und Kurse", was unter "Aufgaben" stand, unter "Steuerung". "Administration" heisst gleich wie bisher. Der Eintrag "Ausstehende Mitgliedschaften" hiess "Ausstehende Bestätigungen".

Sie sehen nur die Einträge, die zu Ihren Rollen und zu den eingeschalteten Modulen passen. Eine Gruppe ohne passenden Eintrag fehlt ganz. Deshalb sieht die Einstiegsseite bei Kolleg:innen mit anderen Rollen anders aus. Die Gruppe "Administration" erscheint zum Beispiel nur mit der entsprechenden Rolle, etwa als Administrator:in. Die Tabellen unten nennen alle Einträge.

**Personen und Kurse: die Personen, Kurse, Bildungsprodukte und Gruppen, die Sie betreuen**

| Eintrag | Wozu |
|---|---|
| [Personen](../Coaching_People.de.md) | Teilnehmende, die Sie betreuen, mit ihren Kursen und ihrer Detailansicht |
| [Kurse](../Coaching_Courses.de.md) | Kurse, die Sie betreuen |
| [Bildungsprodukte](../Coaching_Educational_Products.de.md) | Bildungsprodukte, die Sie betreuen, mit ihren Durchführungen |
| [Gruppen](../Coaching_Groups.de.md) | Gruppen in Kursen, die Sie betreuen |

**Steuerung: die Werkzeuge für die tägliche Betreuungsarbeit**

| Eintrag | Wozu |
|---|---|
| [Termine / Absenzen](../Coaching_Events_Absences.de.md) | Termine, Anwesenheiten und Absenzmeldungen über alle Kurse, für die Sie zuständig sind |
| [Bewertungsaufträge](../Coaching_Assessment_Orders.de.md) | Bewertungen, die Ihnen zugewiesen sind |
| [Ausstehende Mitgliedschaften](../Coaching_People.de.md#linemanager_educationmanager_confirm_membership) | Mitgliedschaftsanfragen, die auf Ihre Bestätigung warten |
| [Reports](../Coaching_Reports/index.de.md) | Reports erstellen und herunterladen |

**Administration: die Verwaltung der Korrektor:innen und ihrer Aufträge**

| Eintrag | Wozu |
|---|---|
| [Auftragsverwaltung](../Coaching_Order_Management.de.md) | Korrektor:innen, ihre Korrekturaufträge und die offenen Zuweisungen von Betreuenden |

Neben dem Titel "Coaching" steht über der Navigation das Suchfeld "Wen möchten Sie coachen?". Damit finden Sie eine betreute Person direkt: OpenOlat öffnet die Liste "Personen" gleich mit den Treffern, siehe [Personensuche](#user_search).

### Darstellung erweitern oder reduzieren {: #tools_display}

Die Sätze unter den Einträgen helfen, solange Sie die Einstiegsseite kennenlernen. Kennen Sie die Einträge, reduzieren Sie die Navigation auf eine kompakte Liste mit Symbol und Titel; die Gruppenüberschriften bleiben. Die Widgets rücken dann weiter nach oben.<br>
Der Button "Reduzieren" am unteren Rand der Navigation wechselt in die kompakte Darstellung, der Button "Erweitern" holt die Sätze zurück. OpenOlat merkt sich Ihre Wahl für diese Einstiegsseite, auch für die nächste Anmeldung. Die Einstiegsseite des Course Planners merkt sich ihre Darstellung getrennt davon.

![Markierte Navigation in der reduzierten Darstellung: die Einträge stehen als kurze Liste unter den Gruppen Personen und Kurse und Steuerung, der Button Erweitern blendet die Beschreibungen wieder ein](../assets/coaching_tools_collapsed_v1_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching, reduzierte Darstellung · 2026.12.09" }

Auf einem schmalen Bildschirm, etwa auf dem Handy, steht an der Stelle der Navigation der Button "Menü". Er klappt die Einträge als Liste auf, ohne Gruppentitel und ohne Sätze. Den Button "Reduzieren" gibt es dort nicht.

[Zum Seitenanfang ^](#coaching)

---

## Wann ist das Coaching Tool verfügbar? [:octicons-tag-16:{ title="ab Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661) {: #availability}

Sie suchen im Hauptmenü den Eintrag "Coaching" und finden ihn nicht? OpenOlat zeigt ihn allen, die andere Personen betreuen, korrigieren oder verwalten. Das Coaching Tool selbst ist fester Bestandteil von OpenOlat.

Der Eintrag "Coaching" erscheint, sobald mindestens einer dieser Punkte auf Sie zutrifft:

* **Betreuung im Kurs**: Sie sind Betreuer:in in einem Kurs mit dem Status "Freigabe Betreuer:innen", "Veröffentlicht" oder "Beendet".
* **Besitz einer Lernressource**: Sie sind Besitzer:in eines Kurses oder einer anderen Lernressource. Der Status spielt keine Rolle, ausgenommen sind nur Lernressourcen im Papierkorb.
* **Organisationsrolle**: Sie sind Linienvorgesetzte:r oder Ausbildungsverantwortliche:r, und das Modul Organisationen ist eingeschaltet.
* **Termine**: Sie sind bei einem Termin als Dozent:in eingetragen oder in einer Durchführung des Course Planner Klassenlehrer:in, und das Modul Termine und Absenzen ist eingeschaltet.
* **Personenbeziehung**: Ihnen ist über eine Personenbeziehung eine andere Person zugeordnet, zum Beispiel als Mentor:in.
* **Korrektur-Workflow**: Sie sind bei einem Test als Korrektor:in eingetragen, und der Korrektur-Workflow ist systemweit eingeschaltet.
* **Administrative Rolle**: Sie sind Administrator:in, Principal, Lernressourcenverwalter:in oder Absenzenverwalter:in.

Gäste sehen den Eintrag nie. Wer in Kursen nur Teilnehmer:in ist, sieht ihn ebenfalls nicht.

Welche Einträge die Einstiegsseite Ihnen danach zeigt, beschreibt der Abschnitt [Navigation der Einstiegsseite](#tools).


[Zum Seitenanfang ^](#coaching)

---


## Wer verwendet das Coaching Tool typischerweise? {: #users}

Das Coaching Tool wird verwendet von

* Betreuer:innen, die Teilnehmende mehrerer Kurse betreuen
* Ausbildungsverantwortlichen
* Linienvorgesetzten
* Personen mit definierten Person-zu-Person-Beziehungen, z.B. Mentor - Mentee

Daneben haben auch administrative Rollen Zugriff.

[Zum Seitenanfang ^](#coaching)

---


## Die Fokus-Elemente {: #focus_elements}

Im Coaching Tool wird Ihnen oft eine Liste mit den von Ihnen betreuten Personen angezeigt.
Sind Sie z.B. nur in einem Kurs direkt Betreuer:in, aber daneben Ausbildungsverantwortliche:r, dann können Sie auf Grund dieser Rolle auch auf alle anderen Teilnehmenden zugreifen.

Mit den Fokus-Elementen über der Liste können Sie eine Ihrer Rollen wählen. Damit erhalten Sie eine Vorauswahl. In der Liste befinden sich dann nur noch von Ihnen betreute Personen, die Sie in dieser Rolle betreuen.

![Markierte Fokus-Buttons über der Personenliste: gewählt ist Als Betreuer:in, daneben Linienvorgesetzte:r; welche Fokus-Buttons erscheinen, hängt von Ihren Rollen ab](../assets/coaching_focus_elements_v2_de.png){ class="shadow lightbox" title="Personenliste im Coaching · 2026.11.02" }


[Zum Seitenanfang ^](#coaching)

---

## Personensuche {: #user_search}

Suchen Sie eine bestimmte Person, die Sie betreuen, geben Sie ihren Namen im Suchfeld neben dem Titel der Einstiegsseite ein. OpenOlat öffnet die Liste "Personen" direkt mit den Treffern. Administrator:innen, Lernressourcenverwalter:innen und Principals suchen über den Link "Suchformular" zusätzlich nach dem Anmeldenamen und weiteren Kontoangaben. Wie die Suche funktioniert, beschreibt der Abschnitt [Personen suchen](../Coaching_People.de.md#user_search).

[Zum Seitenanfang ^](#coaching)

---

## Widgets {: #widgets}

Unter der Navigation folgen die Widgets. Sie zeigen Termine und Kurse auf einen Blick, ohne dass Sie ein Werkzeug öffnen. Haben Sie die Navigation reduziert, stehen sie weiter oben.

---

### Das Termine-Widget [:octicons-tag-16:{ title="ab Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865) {: #widget_events}

Das Widget "Termine" erscheint als Kachel auf der Einstiegsseite des Coachings und zeigt die anstehenden Termine ab dem heutigen Tag bis zum Ende der aktuellen Woche auf einen Blick.

Angezeigt werden nur Termine, in denen Sie selbst als Dozent:in eingetragen sind, und nur aus Kursen mit eigener Terminkonfiguration. Termine aus Bildungsprodukten erscheinen hier nicht.

!!! info "Wichtig"

    Das gleichnamige Widget "Termine" im Course Planner zeigt andere Termine: dort erscheinen Termine aus Bildungsprodukten, für die Sie als Administrator:in, Absenzenverwalter:in, Besitzer:in oder Betreuer:in zuständig sind. Siehe [Course Planner: Dashboard](../Course_Planner_Dashboard.de.md#widget_events).

Das Widget erscheint nur, wenn das Modul Termine und Absenzen systemweit eingeschaltet ist.

#### Kopfbereich und Tagesanzeige

Der Kopfbereich des Widgets zeigt den Zeitraum der angezeigten Woche mit Monat, Jahr und Kalenderwoche, zum Beispiel "KW 50". Daneben führt der Button "Heute" mit der heutigen Tagesziffer zurück zum aktuellen Tag. Der heutige Tag ist hervorgehoben. Das Wochenende wird optisch zurückgenommen (gedämpft dargestellt).

#### Wochennavigation

Mit den Schaltflächen `<` und `>` navigieren Sie wochenweise durch die Termine. Eine Woche läuft immer von Montag bis Sonntag. Initial wird die aktuelle Woche ab dem heutigen Tag angezeigt.<br>
Ein Punkt unter der Tagesziffer markiert die Tage, an denen Termine stattfinden. Die Tagesspalte bleibt beim Scrollen stehen, auch wenn die Woche viele Termine enthält. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515)

### Terminliste {: #widget_events_list}

Pro Termin werden folgende Informationen angezeigt:

- Wochentag und Datum
- Status-Indikator
- Kennzeichen und Titel
- Ort (mit Ortssymbol)
- Beginn als Uhrzeit

!!! note "Hinweis"
    In der schmalen (mobilen) Ansicht entfällt die Ortsspalte.

![Markiertes Widget Termine unter der Navigation der Einstiegsseite: Wochenleiste mit Kalenderwoche und hervorgehobenem heutigem Tag, zwei Termine mit Beginn und Ort und der Button Alle anzeigen](../assets/coaching_widget_events_v3_de.png){ class="shadow lightbox" title="Widgets auf der Einstiegsseite Coaching · 2026.12.09" }

#### Leerer Zustand

Sind in der angezeigten Woche keine Termine vorhanden, erscheint der Hinweis "Keine Termine bis Ende der Woche". Über die Schaltflächen "Vorheriger Termin" und "Nächster Termin" springen Sie zum nächstgelegenen Termin in der Vergangenheit oder Zukunft.

!!! info "Wichtig"
    Das Widget fehlt ganz, wenn Sie bei keinem Termin als Dozent:in eingetragen sind. Als Dozent:in sehen Sie es nur, wenn Sie zudem Betreuer:in eines Kurses, Besitzer:in einer Lernressource oder Klassenlehrer:in sind. Liegt in der angezeigten Woche kein Termin, erscheint dagegen der Leerzustand.

#### Zur Vollansicht

Über den Button "Alle anzeigen" [:octicons-tag-16:{ title="ab Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244) gelangen Sie in das Werkzeug "Termine / Absenzen".

!!! note "Hinweis"
    Das Widget ist eine Schnellübersicht der aktuellen Woche. Das vollständige Werkzeug "Termine / Absenzen" bietet zusätzlich die Tabs Cockpit, Absenzen, Meldungen, Rekurse und Personensuche.

[Zum Seitenanfang ^](#coaching)

---

### Das Kurs-Widget [:octicons-tag-16:{ title="ab Release 20.2 (OO-8863)" }](https://track.frentix.com/issue/OO-8863) {: #widget_courses}

Das Widget "Kurse - Als Betreuer:in" zeigt die von Ihnen betreuten Kurse.

![Markiertes Widget Kurse mit den Kennzahlen Relevant, Favoriten, Veröffentlicht und Freigabe Betreuer:innen, darunter die betreuten Kurse und der Button Alle anzeigen](../assets/coaching_widget_courses_v3_de.png){ class="shadow lightbox" title="Widgets auf der Einstiegsseite Coaching · 2026.12.09" }

Über den definierten Filter "Relevant" (standardmässig ausgewählt) oder eine der weiteren Filtervarianten erhalten Sie eine entsprechende Vorauswahl [:octicons-tag-16:{ title="ab Release 20.3 (OO-9195)" }](https://track.frentix.com/issue/OO-9195):

* **Favoriten** (standardmässig ausgewählt)
* **Alle** (nicht standardmässig ausgewählt)
* **Relevant** (standardmässig ausgewählt, Hauptkennzahl)
* **Veröffentlicht** (standardmässig ausgewählt)
* **Freigabe Betreuer:innen** (standardmässig ausgewählt)
* **Beendet** (nicht standardmässig ausgewählt)

Über den Button "Alle anzeigen" gelangen Sie zur vollständigen Kursliste im Werkzeug "Kurse".

[Zum Seitenanfang ^](#coaching)

---

### Übersicht anpassen [:octicons-tag-16:{ title="ab Release 20.3 (OO-9273)" }](https://track.frentix.com/issue/OO-9273) {: #overview_customize}

Unterhalb der Widgets steht der Button "Übersicht anpassen". Damit ordnen Sie die Kacheln neu an, blenden sie aus und holen sie zurück. Die Bedienung ist auf allen Übersichtsseiten gleich und dort einmal beschrieben: [Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md#customize)

[Zum Seitenanfang ^](#coaching)

---

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.de.md)<br>
[Modul Termine / Absenzen >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)

[Zum Seitenanfang ^](#coaching)
