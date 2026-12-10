# Coaching - Übersicht {: #coaching}

## Steckbrief

Name | Coaching Tool
---------|----------
Verfügbar seit | Release 10.0 (2014)
Umbau | Release 20.0: neues Navigationskonzept (OO-8374)<br>Release 21.0: Kurse, die Sie betreuen oder besitzen, nur noch im Coaching statt unter "Kurse" (OO-9576)<br>Release 21.2: eine Kursliste für alle Rollen, Navigation in Gruppen, neue Sortierungen (OO-9945)

## Wozu dient das Coaching Tool? {: #purpose}

Das Coaching Tool dient der kursübergreifenden Organisation und Verwaltung von Kursen, Teilnehmenden und Gruppen, der Korrektur von bewertbaren Kursbausteinen, der Verwaltung von Terminen und Absenzen und dem Korrektur-Workflow von OpenOlat-Tests.

Mit dem Coaching Tool haben Kursbesitzer:innen, Kursbetreuer:innen, Gruppenbetreuer:innen, Ausbildungsverantwortliche und andere Berechtigte die Möglichkeit, alle ihnen zugewiesenen Kurs- oder Gruppenteilnehmenden auf einen Blick zu sehen und zu verwalten. Sie gelangen von diesen Übersichten dann schnell auf unterschiedlichen Wegen zum Bewertungswerkzeug für einzelne Teilnehmende.

![Einstiegsseite Coaching, erweitert: Personen und Kurse führt zu den Betreuten, Steuerung zu den Werkzeugen, jeder Button mit einem Satz zum Inhalt; darunter die Widgets Kurse und Termine](../assets/coaching_tools_v4_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

---


## Navigation der Einstiegsseite [:octicons-tag-16:{ title="ab Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039) {: #tools}

Die Einstiegsseite des Coachings zeigt Ihnen auf einen Blick, wohin Sie für Ihre Betreuungsarbeit wechseln. Die Navigation ordnet die Buttons in die drei Gruppen "Personen und Kurse", "Steuerung" und "Administration". In der erweiterten Darstellung steht unter jedem Button ein kurzer Satz, der sagt, was dahinter liegt. Bis Release 21.1 standen dieselben Buttons in Bereichen: Was im Bereich "Coaching" stand, finden Sie jetzt unter "Personen und Kurse", was unter "Aufgaben" stand, unter "Steuerung". "Administration" heisst gleich wie bisher. Der Button "Ausstehende Mitgliedschaften" hiess "Ausstehende Bestätigungen".

Sie sehen nur die Buttons, die zu Ihren Rollen und zu den eingeschalteten Modulen passen. Eine Gruppe ohne passenden Button fehlt ganz. Deshalb sieht die Einstiegsseite bei Kolleg:innen mit anderen Rollen anders aus. Die Gruppe "Administration" erscheint zum Beispiel nur mit der entsprechenden Rolle, etwa als Administrator:in oder als Besitzer:in eines Tests mit Korrektur-Workflow. Die Tabellen unten nennen alle Buttons; welche Rolle welchen Button öffnet, zeigt der Abschnitt [Wer sieht welchen Button?](#visibility).

![Wer nur Kurse betreut, sieht eine kurze Navigation: Personen und Kurse, unter Steuerung nur Bewertungsaufträge und Reports, keine Administration; darunter nur das Widget Kurse](../assets/coaching_tools_coach_v1_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching einer Kursbetreuer:in · 2026.12.10" }

**Personen und Kurse: die Personen, Kurse, Bildungsprodukte und Gruppen, die Sie betreuen**

| Button | Wozu |
|---|---|
| [Personen](../Coaching_People/index.de.md) | Teilnehmende, die Sie betreuen, mit ihren Kursen und ihrer Detailansicht |
| [Kurse](../Coaching_Courses.de.md) | Kurse, die Sie betreuen |
| [Bildungsprodukte](../Coaching_Educational_Products.de.md) | Bildungsprodukte, die Sie betreuen, mit ihren Durchführungen |
| [Gruppen](../Coaching_Groups.de.md) | Gruppen in Kursen, die Sie betreuen |

**Steuerung: die Werkzeuge für die tägliche Betreuungsarbeit**

| Button | Wozu |
|---|---|
| [Termine / Absenzen](../Coaching_Events_Absences.de.md) | Termine, Anwesenheiten und Absenzmeldungen über alle Kurse, für die Sie zuständig sind |
| [Bewertungsaufträge](../Coaching_Assessment_Orders.de.md) | Bewertungen, die Ihnen zugewiesen sind |
| [Ausstehende Mitgliedschaften](../Coaching_People/Line_Managers.de.md#linemanager_educationmanager_confirm_membership) | Mitgliedschaftsanfragen, die auf Ihre Bestätigung warten |
| [Reports](../Coaching_Reports/index.de.md) | Reports erstellen und herunterladen |

**Administration: die Verwaltung der Korrektor:innen und ihrer Aufträge**

| Button | Wozu |
|---|---|
| [Auftragsverwaltung](../Coaching_Order_Management.de.md) | Korrektor:innen, ihre Korrekturaufträge und die offenen Zuweisungen von Betreuenden |

Neben dem Titel "Coaching" steht über der Navigation das Suchfeld "Wen möchten Sie coachen?". Damit finden Sie eine betreute Person direkt: OpenOlat öffnet die Liste "Personen" gleich mit den Treffern, siehe [Personensuche](#user_search).

### Wer sieht welchen Button? [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"} {: #visibility}

Welche Buttons und Widgets die Einstiegsseite zeigt, hängt von Ihren Rollen ab. Diese Regeln greifen erst, wenn Sie den Menüeintrag "Coaching" überhaupt sehen. Wann das der Fall ist, beschreibt der Abschnitt [Wann ist das Coaching Tool verfügbar?](#availability).

Die Rollen, die einen Button öffnen, stammen aus vier Familien:

* **Kursrollen**: Sie sind Besitzer:in oder Betreuer:in eines Kurses oder einer anderen Lernressource. Als Betreuer:in zählen Sie auch, wenn Sie den Kurs über eine Gruppe oder eine [Durchführung](../Course_Planner_Implementations.de.md#definition) betreuen. Besitzer:innen zählen in jedem Status von "Vorbereitung" bis "Beendet", Betreuer:innen ab "Freigabe Betreuer:innen" bis "Beendet".
* **Rollen im Course Planner**: Sie sind Klassenlehrer:in, Betreuer:in oder Kursbesitzer:in einer Durchführung im [Course Planner](../Course_Planner/index.de.md), dem Bereich für die Planung von Bildungsprodukten. Diese Rollen zählen nur, wenn das Modul Course Planner eingeschaltet ist.
* **Organisationsrollen**: Sie sind [Linienvorgesetzte:r oder Ausbildungsverantwortliche:r](../../basic_concepts/Roles/index.de.md#org), oder Sie haben eine Rolle aus einer [Personenbeziehung](../../basic_concepts/Roles/index.de.md#relations), zum Beispiel als Mentor:in. Dazu gehören auch die administrativen Rollen Administrator:in, Lernressourcenverwalter:in und Principal.
* **Weitere Rollen**: Sie sind Dozent:in eines Termins, Korrektor:in eines Tests oder Besitzer:in eines Tests mit Korrektur-Workflow.

Es genügt eine Rolle, die die Bedingung eines Buttons erfüllt. Sie können mehrere Rollen zugleich haben, etwa in einem Kurs Betreuer:in und in Ihrer Organisation Linienvorgesetzte:r. Dann sehen Sie die Buttons aller Ihrer Rollen zusammen. Was die einzelnen Rollen bedeuten, beschreibt [Rollen und Rechte](../../basic_concepts/Roles/index.de.md); welche Personen Sie in welcher Rolle betreuen, beschreibt [Coaching - Personen](../Coaching_People/index.de.md#people_who).

![Buttons und Widgets gegen die Rollen: Bildungsprodukte nur mit einer Rolle in einer Durchführung, Ausstehende Mitgliedschaften nur mit Organisationsrolle und Recht](../assets/coaching_visibility_buttons_v1_de.svg){ class="shadow lightbox" title="Wer welchen Button und welches Widget sieht · 2026.12.10" }

| Button | Wer sieht ihn | Zusätzliche Bedingung |
|---|---|---|
| "Personen" | Sie sehen ihn als Besitzer:in, Betreuer:in oder Klassenlehrer:in, als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r, mit einer Rolle aus einer Personenbeziehung oder als Principal. Administrator:innen und Lernressourcenverwalter:innen ohne eine dieser Rollen sehen ihn nicht. | Das Suchfeld "Wen möchten Sie coachen?" erscheint nur zusammen mit diesem Button. |
| "Kurse" | Sie sehen ihn als Besitzer:in, Betreuer:in oder Klassenlehrer:in. Als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r allein erscheint er nicht; Ihre Personen finden Sie dann unter "Personen". | keine |
| "Bildungsprodukte" | Sie sehen ihn als Klassenlehrer:in, Betreuer:in oder Kursbesitzer:in einer Durchführung. Eine Rolle nur im Kurs genügt nicht. | Modul Course Planner eingeschaltet. Durchführungen vom Typ Einzelkurs zählen nicht. |
| "Gruppen" | Sie sehen ihn als Betreuer:in einer Gruppe, die mit einem Kurs verknüpft ist, und als Besitzer:in eines Kurses, mit dem eine Gruppe verknüpft ist. | Die Liste dahinter zeigt nur Gruppen mit Teilnehmenden, siehe [Coaching - Gruppen](../Coaching_Groups.de.md). |
| "Termine / Absenzen" | Sie sehen ihn als Dozent:in eines Termins oder als Klassenlehrer:in. | Modul Termine / Absenzen eingeschaltet. |
| "Bewertungsaufträge" | Sie sehen ihn als Besitzer:in oder Betreuer:in und als Korrektor:in eines Tests. | Bei Korrektor:innen muss der Korrektur-Workflow systemweit eingeschaltet sein. |
| "Ausstehende Mitgliedschaften" | Sie sehen ihn als Linienvorgesetzte:r, als Ausbildungsverantwortliche:r oder mit einer Rolle aus einer Personenbeziehung, jeweils nur mit dem Recht "Ausstehende Kursbuchungen". | Modul Course Planner und Angebotsart "Rechnung" eingeschaltet. |
| "Reports" | Sie sehen ihn als Besitzer:in, Betreuer:in oder Klassenlehrer:in. Linienvorgesetzte, Ausbildungsverantwortliche und Rollen aus einer Personenbeziehung brauchen dafür das Recht "Absenzen-Report" oder "Buchungsaufträge-Report". | keine |
| "Auftragsverwaltung" | Sie sehen ihn als Administrator:in, Lernressourcenverwalter:in oder Principal und als Besitzer:in eines Tests mit eingeschaltetem Korrektur-Workflow. | Bei Besitzer:innen eines Tests muss der Korrektur-Workflow systemweit eingeschaltet sein. |
| Widget "Kurse" | Sie sehen es als Besitzer:in, Betreuer:in oder Klassenlehrer:in. | keine |
| Widget "Termine" | Sie sehen es als Dozent:in eines Termins, wenn Sie zugleich Besitzer:in, Betreuer:in oder Klassenlehrer:in sind. | Modul Termine / Absenzen eingeschaltet. |

Die Rechte der Linienvorgesetzten und Ausbildungsverantwortlichen gelten nur für die Organisationen, in denen sie diese Rolle haben. Welche Rechte es gibt, beschreibt [Die Rechte im Einzelnen](../../../manual_admin/administration/Modules_Organisations.de.md#rights_linemanager). Rollen aus einer Personenbeziehung erhalten ihre Rechte mit der Rolle, siehe [Modul Rolle Person zu Person](../../../manual_admin/administration/Modules_Role_User_To_User.de.md).

Einen fehlenden Button können Sie nicht selbst einblenden. Er erscheint, sobald Sie eine passende Rolle erhalten, etwa wenn Sie jemand in einem Kurs als Betreuer:in einträgt. Widgets dagegen blenden Sie über [Übersicht anpassen](#overview_customize) selbst aus und wieder ein.

### Darstellung erweitern oder reduzieren {: #tools_display}

Die Sätze unter den Buttons helfen, solange Sie die Einstiegsseite kennenlernen. Kennen Sie die Buttons, reduzieren Sie die Navigation auf eine kompakte Liste mit Symbol und Titel; die Gruppenüberschriften bleiben. Die Widgets rücken dann weiter nach oben.<br>
Der Button "Reduzieren" am unteren Rand der Navigation wechselt in die kompakte Darstellung, der Button "Erweitern" holt die Sätze zurück. OpenOlat merkt sich Ihre Wahl für diese Einstiegsseite, auch für die nächste Anmeldung. Die Einstiegsseite des Course Planners merkt sich ihre Darstellung getrennt davon.

![Markierte Navigation in der reduzierten Darstellung: die Buttons stehen als kurze Liste unter den Gruppen Personen und Kurse und Steuerung, der Button Erweitern blendet die Beschreibungen wieder ein](../assets/coaching_tools_collapsed_v1_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching, reduzierte Darstellung · 2026.12.09" }

Auf einem schmalen Bildschirm, etwa auf dem Handy, steht an der Stelle der Navigation der Button "Menü". Er klappt die Buttons als Liste auf, ohne Gruppentitel und ohne Sätze. Den Button "Reduzieren" gibt es dort nicht.

[Zum Seitenanfang ^](#coaching)

---

## Wann ist das Coaching Tool verfügbar? [:octicons-tag-16:{ title="ab Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661) {: #availability}

Sie suchen im Hauptmenü den Eintrag "Coaching" und finden ihn nicht? OpenOlat zeigt ihn allen, die andere Personen betreuen, korrigieren oder verwalten. Das Coaching Tool selbst ist fester Bestandteil von OpenOlat.

Der Eintrag "Coaching" erscheint, sobald mindestens einer dieser Punkte auf Sie zutrifft:

* **Betreuung im Kurs**: Sie sind Betreuer:in in einem Kurs mit dem Status "Freigabe Betreuer:innen", "Veröffentlicht" oder "Beendet".
* **Besitz einer Lernressource**: Sie sind Besitzer:in eines Kurses oder einer anderen Lernressource. Der Status spielt keine Rolle, ausgenommen sind nur Lernressourcen im Papierkorb.
* **Organisationsrolle**: Sie sind Linienvorgesetzte:r oder Ausbildungsverantwortliche:r, und das Modul Organisationen ist eingeschaltet.
* **Termine**: Sie sind bei einem Termin als Dozent:in eingetragen, und das Modul Termine / Absenzen ist eingeschaltet.
* **Course Planner**: Sie sind in einer Durchführung Klassenlehrer:in, und das Modul Course Planner ist eingeschaltet.
* **Personenbeziehung**: Ihnen ist über eine Personenbeziehung eine andere Person zugeordnet, zum Beispiel als Mentor:in.
* **Korrektur-Workflow**: Sie sind bei einem Test als Korrektor:in eingetragen, und der Korrektur-Workflow ist systemweit eingeschaltet.
* **Administrative Rolle**: Sie sind Administrator:in, Principal, Lernressourcenverwalter:in oder Absenzenverwalter:in.

Gäste sehen den Eintrag nie. Wer in Kursen nur Teilnehmer:in ist, sieht ihn ebenfalls nicht.

Dieser Abschnitt entscheidet, ob Sie das Coaching überhaupt sehen. Welche Buttons die Einstiegsseite Ihnen danach zeigt, beschreibt der Abschnitt [Wer sieht welchen Button?](#visibility).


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

Im Coaching Tool sehen Sie oft eine Liste der Personen, die Sie betreuen. Betreuen Sie Personen in mehreren Rollen, sind Sie zum Beispiel in einem Kurs Betreuer:in und daneben Ausbildungsverantwortliche:r, wählen Sie die Rolle mit den Fokus-Elementen über der Liste. Die Liste zeigt dann nur die Personen, die Sie in dieser Rolle betreuen.

Über der Liste "Personen" stehen die Fokus-Elemente in dieser Reihenfolge, jedes nur mit der passenden Rolle: "Teilnehmer:innen" für die Teilnehmenden der Kurse, in denen Sie Betreuer:in, Besitzer:in oder Klassenlehrer:in sind, dann "Als Principal", "Als Linienvorgesetzte:r", "Als Ausbildungsverantwortliche:r" und "Als" mit dem Namen jeder eigenen Rolle einer Personenbeziehung. Haben Sie nur eine dieser Rollen, fehlen die Fokus-Elemente, und die Liste zeigt gleich Ihre Personen. "Teilnehmer:innen" zählt dabei als ein Fokus, auch wenn Sie in einem Kurs Betreuer:in und in einem anderen Besitzer:in sind. Die Einzelheiten beschreibt [Coaching - Personen](../Coaching_People/index.de.md#people_who). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946)

![Markierte Fokus-Buttons über der Personenliste: gewählt ist Teilnehmer:innen, daneben Als Linienvorgesetzte:r; welche Fokus-Buttons erscheinen, hängt von Ihren Rollen ab](../assets/coaching_focus_elements_v3_de.png){ class="shadow lightbox" title="Personenliste im Coaching · 2026.12.09" }


[Zum Seitenanfang ^](#coaching)

---

## Personensuche {: #user_search}

Suchen Sie eine bestimmte Person, die Sie betreuen, geben Sie ihren Namen im Suchfeld neben dem Titel der Einstiegsseite ein. OpenOlat öffnet die Liste "Personen" direkt mit den Treffern. Das Suchfeld erscheint nur, wenn Sie auch den Button "Personen" sehen, siehe [Wer sieht welchen Button?](#visibility). Administrator:innen, Lernressourcenverwalter:innen und Principals suchen über den Link "Suchformular" unter dem Suchfeld zusätzlich nach dem Anmeldenamen und weiteren Kontoangaben. Administrator:innen und Lernressourcenverwalter:innen ohne weitere Coaching-Rolle sehen weder das Suchfeld noch den Link. Wie die Suche funktioniert, beschreibt der Abschnitt [Personen suchen](../Coaching_People/index.de.md#user_search).

[Zum Seitenanfang ^](#coaching)

---

## Widgets {: #widgets}

Unter der Navigation folgen die Widgets. Sie zeigen Termine und Kurse auf einen Blick, ohne dass Sie ein Werkzeug öffnen. Haben Sie die Navigation reduziert, stehen sie weiter oben. Welche Rolle welches Widget öffnet, zeigt die Tabelle im Abschnitt [Wer sieht welchen Button?](#visibility).

---

### Das Termine-Widget [:octicons-tag-16:{ title="ab Release 20.3 (OO-8865)" }](https://track.frentix.com/issue/OO-8865) {: #widget_events}

Das Widget "Termine" erscheint als Kachel auf der Einstiegsseite des Coachings und zeigt die anstehenden Termine ab dem heutigen Tag bis zum Ende der aktuellen Woche auf einen Blick.

Angezeigt werden nur Termine, bei denen Sie selbst als Dozent:in eingetragen sind, und nur Termine eines Kurses mit eingeschalteter Termin- und Absenzenverwaltung. Ein Termin, der nur an einer Durchführung hängt und zu keinem Kurs gehört, erscheint hier nicht.

!!! info "Wichtig"

    Das gleichnamige Widget "Termine" im Course Planner wählt die Termine anders aus: dort erscheinen Termine aus Bildungsprodukten, für die Sie als Administrator:in, Absenzenverwalter:in, Besitzer:in oder Betreuer:in zuständig sind. Siehe [Course Planner: Dashboard](../Course_Planner_Dashboard.de.md#widget_events).

Das Widget erscheint nur, wenn das Modul Termine / Absenzen systemweit eingeschaltet ist.

#### Kopfbereich und Tagesanzeige [:octicons-tag-16:{ title="ab Release 21.2 (OO-9950)" }](https://track.frentix.com/issue/OO-9950)

Der Kopfbereich des Widgets zeigt den Zeitraum der angezeigten Woche mit Monat, Jahr und Kalenderwoche, zum Beispiel "KW 50". Daneben führt der Button "Heute" mit der heutigen Tagesziffer zurück zum aktuellen Tag. Der heutige Tag ist hervorgehoben, das Wochenende erscheint gedämpft.

#### Wochennavigation

Mit den Schaltflächen `<` und `>` navigieren Sie wochenweise durch die Termine. Eine Woche läuft immer von Montag bis Sonntag. Beim Öffnen zeigt das Widget die aktuelle Woche ab heute.<br>
Ein Punkt unter der Tagesziffer markiert die Tage, an denen Termine stattfinden. Enthält die Woche viele Termine, scrollen Sie in der Terminliste. Wochentag und Datum links neben den Terminen bleiben dabei stehen, solange Termine dieses Tages sichtbar sind. Kopfbereich und Wochenleiste mit den Tagesziffern liegen ausserhalb des Scrollbereichs. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9515)" }](https://track.frentix.com/issue/OO-9515)

### Terminliste [:octicons-tag-16:{ title="ab Release 21.2 (OO-10081)" }](https://track.frentix.com/issue/OO-10081) {: #widget_events_list}

Die Termine stehen nach Tagen geordnet, Wochentag und Datum vor dem ersten Termin eines Tages. In der ersten Zeile eines Termins stehen der Beginn, die Stunde gross und die Minuten klein, und der Titel, in der zweiten Zeile der Ort. Ein Klick auf einen Termin öffnet den Kurs, dort das Kurswerkzeug "Termine" mit dem Termin aufgeklappt.

- **Ort**: der Ort des Termins mit dem Ortssymbol. Sind für den Termin im Modul "Räume" Räume gebucht, folgen sie nach einem Punkt, zum Beispiel "Campus Nord · SR". Mehrere Räume stehen durch Komma getrennt. Ein Raum erscheint mit seinem Kennzeichen. Hat der Termin einen Raum, aber keinen Ort, steht nach dem Ortssymbol nur der Raum.
- **Online-Meeting**: Hat der Termin ein Online-Meeting, steht statt des Ortssymbols das Symbol für Online-Meetings. Ohne Ort steht dann der Titel des Meetings oder "Online-Meeting".
- **Markierung**: Der nächste geplante Termin ist links mit einem gelben Balken markiert. Auch ein Termin, der gerade läuft, ist markiert.
- **Anwesenheitskontrolle**: Bei einem begonnenen Termin aus einem Kurs mit eingeschalteter Anwesenheitskontrolle steht rechts das Buchsymbol mit dem Tooltip "Absenz editieren". Es öffnet die Anwesenheitskontrolle des Termins im Werkzeug "Termine / Absenzen".

![Markiertes Widget Termine unter der Navigation der Einstiegsseite: Wochenleiste mit Kalenderwoche und hervorgehobenem heutigem Tag, zwei Termine mit Beginn und Ort und der Button Alle anzeigen](../assets/coaching_widget_events_v3_de.png){ class="shadow lightbox" title="Widgets auf der Einstiegsseite Coaching · 2026.12.09" }

#### Leerer Zustand

Sind in der angezeigten Woche keine Termine vorhanden, erscheint der Hinweis "Keine Termine bis Ende der Woche". Über die Schaltflächen "Vorheriger Termin" und "Nächster Termin" springen Sie zum nächstgelegenen Termin in der Vergangenheit oder Zukunft.

!!! info "Wichtig"
    Das Widget erscheint nur, wenn Sie bei mindestens einem Termin als Dozent:in eingetragen sind und zudem Betreuer:in eines Kurses, Besitzer:in einer Lernressource oder Klassenlehrer:in sind. Fehlt eine der beiden Bedingungen, fehlt das Widget ganz. Liegt in der angezeigten Woche kein Termin, erscheint dagegen der Leerzustand.

#### Fusszeile und Vollansicht

Unten im Widget steht, wie viele Termine die angezeigte Woche hat und welche Kalenderwoche es ist, zum Beispiel "7 Termine – Woche 50". Über den Button "Alle anzeigen" [:octicons-tag-16:{ title="ab Release 20.3 (OO-9244)" }](https://track.frentix.com/issue/OO-9244) gelangen Sie in das Werkzeug "Termine / Absenzen".<br>
Haben vergangene Termine, bei denen Sie Dozent:in sind, eine Anwesenheitskontrolle, die noch offen oder wieder geöffnet ist, steht daneben ein Button mit ihrer Anzahl, zum Beispiel "3 zu prüfen". Er öffnet im Werkzeug "Termine / Absenzen" den [Tab "Termine"](../Coaching_Events_Absences.de.md#tab_events) mit dem Filter-Tab "Pendent", bei zwei Rollen im Fokus "Als Dozent:in". Der Zeitraum steht dann auf "Individuell" und reicht vom ersten dieser Termine bis heute.

!!! note "Hinweis"
    Das Widget ist eine Schnellübersicht der aktuellen Woche. Das vollständige Werkzeug "Termine / Absenzen" bietet zusätzlich die Tabs Cockpit, Absenzen, Meldungen, Rekurse und Personensuche.

[Zum Seitenanfang ^](#coaching)

---

### Das Kurs-Widget [:octicons-tag-16:{ title="ab Release 20.2 (OO-8863)" }](https://track.frentix.com/issue/OO-8863) {: #widget_courses}

Das Widget "Kurse" zeigt die Kurse, in denen Sie Betreuer:in, Besitzer:in oder Klassenlehrer:in sind. Klassenlehrer:innen betreuen die Teilnehmenden einer Durchführung im Course Planner über alle ihre Kurse. Das Widget erscheint, sobald Sie eine dieser Rollen haben, und zeigt dieselben Kurse wie die Kursliste unter dem Button [Kurse](../Coaching_Courses.de.md) der Navigation; nur die Karte "Relevant" zählt anders, siehe unten. Fehlt das Widget trotzdem, haben Sie es vielleicht über [Übersicht anpassen](#overview_customize) ausgeblendet. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946)

![Markiertes Widget Kurse mit den Kennzahlen Relevant, Favoriten, Veröffentlicht und Freigabe Betreuer:innen, darunter die betreuten Kurse mit der Zahl der Teilnehmenden und der Button Alle anzeigen](../assets/coaching_widget_courses_v4_de.png){ class="shadow lightbox" title="Widgets auf der Einstiegsseite Coaching · 2026.12.09" }

Über der Tabelle stehen die Kennzahlen als Karten [:octicons-tag-16:{ title="ab Release 20.3 (OO-9195)" }](https://track.frentix.com/issue/OO-9195). In den Einstellungen des Widgets, Zahnrad "Einstellungen ändern", stehen zur Wahl:

* "Favoriten"
* "Alle"
* "Relevant"
* "Veröffentlicht"
* "Freigabe Betreuer:innen"
* "Beendet"

Standardmässig ist "Relevant" die Hauptkennzahl, dazu zeigt das Widget "Favoriten", "Veröffentlicht" und "Freigabe Betreuer:innen". Die Tabelle zeigt die Kurse der Hauptkennzahl, standardmässig bis zu 10. Unten steht zum Beispiel "10 von 23" mit "Relevant". Gibt es unter der Hauptkennzahl keine Kurse, steht dort: Keine Kurse unter "Relevant". Ein Klick auf eine Karte öffnet die Kursliste mit dem gleichnamigen Tab. Wie Karten, Hauptkennzahl und Einstellungen zusammenspielen, beschreibt [Übersichtsseiten und Widgets](../../basic_concepts/Dashboard_Concept.de.md#key_figures). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955)

Die Karte "Relevant" zählt die Kurse mit dem Status "Freigabe Betreuer:innen" und "Veröffentlicht". Der Tab "Relevant" der Kursliste zeigt Besitzer:innen zusätzlich Kurse mit dem Status "Vorbereitung" und "Review". Die Liste kann deshalb mehr Kurse enthalten, als die Karte nennt.

Welche Hauptkennzahl Sie auch wählen, das Widget ordnet die Kurse nach Relevanz: Oben stehen die Kurse, die Sie oft und vor kurzem geöffnet haben, und die Kurse, in die Sie neu aufgenommen wurden. Bei gleicher Relevanz entscheidet der Titel. Diese Reihenfolge ist im Widget fest und hängt nicht mit der Karte "Relevant" zusammen, die Kurse nach ihrem Status auswählt. Wie die Relevanz eines Kurses entsteht, beschreibt [Kurse finden: Kurse sortieren](../Courses.de.md#sort). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943)

Jede Zeile zeigt Bild und Titel des Kurses, darüber sein Kennzeichen und seinen Typ. Darunter zeigt ein Balken ohne Zahl den durchschnittlichen Fortschritt der Teilnehmenden. Hat der Kurs einen Erfolgsstatus, bewertet er also mit "Bestanden" oder "Nicht bestanden", zeigt ein zweiter Balken das Verhältnis von "Bestanden", "Nicht bestanden" und "Keine Angabe". Rechts steht die Zahl der Teilnehmenden mit dem Gruppensymbol. Bei Kursen mit Erfolgsstatus öffnet ein Klick auf die Zahl ein Fenster mit "Bestanden", "Nicht bestanden" und "Keine Angabe", je mit Anzahl und Prozent. Ein Klick auf Bild, Titel oder Balken öffnet den Kurs. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10091)" }](https://track.frentix.com/issue/OO-10091)

Über den Button "Alle anzeigen" gelangen Sie zur vollständigen Kursliste im Werkzeug "Kurse", Tab "Alle".

[Zum Seitenanfang ^](#coaching)

---

### Übersicht anpassen [:octicons-tag-16:{ title="ab Release 20.3 (OO-9273)" }](https://track.frentix.com/issue/OO-9273) {: #overview_customize}

Unterhalb der Widgets steht der Button "Übersicht anpassen". Damit ordnen Sie die Kacheln neu an, blenden sie aus und holen sie zurück. Die Bedienung ist auf allen Übersichtsseiten gleich und dort einmal beschrieben: [Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md#customize)

[Zum Seitenanfang ^](#coaching)

---

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Rollen und Rechte >](../../basic_concepts/Roles/index.de.md)<br>
[Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.de.md)<br>
[Modul Termine / Absenzen >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)

[Zum Seitenanfang ^](#coaching)
