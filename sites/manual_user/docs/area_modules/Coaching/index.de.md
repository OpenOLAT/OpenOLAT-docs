# Coaching - Übersicht {: #coaching}

## Steckbrief

Name | Coaching
---------|----------
Verfügbar seit | Release 10.0 (2014)
Umbau | Release 20.0: neues Navigationskonzept (OO-8374)<br>Release 21.0: Kurse, die Sie betreuen oder besitzen, nur noch im Coaching statt unter "Kurse" (OO-9576)<br>Release 21.2: eine Kursliste für alle Rollen, Navigation in Gruppen, neue Sortierungen (OO-9945)

## Wozu dient das Coaching? {: #purpose}

Das Coaching dient der kursübergreifenden Organisation und Verwaltung von Kursen, Teilnehmenden und Gruppen, der Korrektur von bewertbaren Kursbausteinen, der Verwaltung von Terminen und Absenzen und dem Korrektur-Workflow von OpenOlat-Tests.

Mit dem Coaching haben Kursbesitzer:innen, Kursbetreuer:innen, Gruppenbetreuer:innen, Ausbildungsverantwortliche und andere Berechtigte die Möglichkeit, alle ihnen zugewiesenen Kurs- oder Gruppenteilnehmenden auf einen Blick zu sehen und zu verwalten. Sie gelangen von diesen Übersichten dann schnell auf unterschiedlichen Wegen zum Bewertungswerkzeug für einzelne Teilnehmende.

Diese Seite beschreibt die Navigation der Einstiegsseite. Wann Sie das Coaching sehen und wer welche Buttons sieht, steht unter [Coaching - Wer sieht was?](Who_Sees_What.de.md); die Widgets unter der Navigation beschreibt [Coaching - Widgets](Widgets.de.md).

![Einstiegsseite Coaching, erweitert: Personen und Kurse führt zu den Betreuten, Steuerung zu den Werkzeugen, jeder Button mit einem Satz zum Inhalt; darunter die Widgets Kurse und Termine](../assets/coaching_tools_v4_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

### Wer verwendet das Coaching typischerweise? {: #users}

Das Coaching verwenden vor allem

* Betreuer:innen, die Teilnehmende mehrerer Kurse betreuen
* Ausbildungsverantwortliche
* Linienvorgesetzte
* Personen mit definierten Person-zu-Person-Beziehungen, z.B. Mentor - Mentee

Daneben haben auch administrative Rollen Zugriff.

[Zum Seitenanfang ^](#coaching)

---


## Navigation der Einstiegsseite [:octicons-tag-16:{ title="ab Release 21.2 (OO-10039)" }](https://track.frentix.com/issue/OO-10039) {: #tools}

Die Einstiegsseite des Coachings zeigt Ihnen auf einen Blick, wohin Sie für Ihre Betreuungsarbeit wechseln. Die Navigation ordnet die Buttons in die drei Gruppen "Personen und Kurse", "Steuerung" und "Administration". In der erweiterten Darstellung steht unter jedem Button ein kurzer Satz, der sagt, was dahinter liegt; wie Sie die Sätze ausblenden, beschreibt [Darstellung erweitern oder reduzieren](#tools_display).

Bis Release 21.1 standen dieselben Buttons in Bereichen: Was im Bereich "Coaching" stand, finden Sie jetzt unter "Personen und Kurse", was unter "Aufgaben" stand, unter "Steuerung". "Administration" heisst gleich wie bisher. Der Button "Ausstehende Mitgliedschaften" hiess "Ausstehende Bestätigungen".

Auf der Einstiegsseite sehen Sie die Buttons, die zu Ihren Rollen und zu den eingeschalteten Modulen passen. Gruppen ohne einen dieser Buttons sehen Sie nicht. Deshalb sieht die Einstiegsseite bei Kolleg:innen mit anderen Rollen anders aus. Die Gruppe "Administration" erscheint zum Beispiel nur mit der entsprechenden Rolle, etwa als Administrator:in oder als Besitzer:in eines Tests mit Korrektur-Workflow. Die Tabellen unten nennen alle Buttons; für welche Rolle welcher Button erscheint, zeigt der Abschnitt [Wer sieht welchen Button?](Who_Sees_What.de.md#visibility).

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

### Darstellung erweitern oder reduzieren {: #tools_display}

Die Sätze unter den Buttons helfen, solange Sie die Einstiegsseite kennenlernen. Kennen Sie die Buttons, reduzieren Sie die Navigation auf eine kompakte Liste mit Symbol und Titel; die Gruppenüberschriften bleiben. Die Widgets rücken dann weiter nach oben.<br>
Der Button "Reduzieren" am unteren Rand der Navigation wechselt in die kompakte Darstellung, der Button "Erweitern" holt die Sätze zurück. OpenOlat merkt sich Ihre Wahl für diese Einstiegsseite, auch für die nächste Anmeldung. Die Einstiegsseite des Course Planners merkt sich ihre Darstellung getrennt davon.

![Markierte Navigation in der reduzierten Darstellung: die Buttons stehen als kurze Liste unter den Gruppen Personen und Kurse und Steuerung, der Button Erweitern blendet die Beschreibungen wieder ein](../assets/coaching_tools_collapsed_v1_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching, reduzierte Darstellung · 2026.12.09" }

Auf einem schmalen Bildschirm, etwa auf dem Handy, steht an der Stelle der Navigation der Button "Menü". Er klappt die Buttons als Liste auf, ohne Gruppentitel und ohne Sätze. Den Button "Reduzieren" gibt es dort nicht.

[Zum Seitenanfang ^](#coaching)

---


## Die Fokus-Elemente {: #focus_elements}

Betreuen Sie Personen in mehreren Rollen, wählen Sie in der Liste hinter dem Button "Personen" mit den Buttons über der Liste, den Fokus-Elementen, in welcher Rolle Sie die Liste sehen; welche Fokus-Elemente es gibt, beschreibt [Coaching - Personen](../Coaching_People/index.de.md#people_who).

![Markierte Fokus-Buttons über der Personenliste: gewählt ist Teilnehmer:innen, daneben Als Linienvorgesetzte:r; welche Fokus-Buttons erscheinen, hängt von Ihren Rollen ab](../assets/coaching_focus_elements_v3_de.png){ class="shadow lightbox" title="Personenliste im Coaching · 2026.12.09" }

[Zum Seitenanfang ^](#coaching)

---

## Personensuche {: #user_search}

Eine betreute Person finden Sie über das Suchfeld "Wen möchten Sie coachen?" neben dem Titel der Einstiegsseite, das zusammen mit dem Button "Personen" erscheint; wie die Suche funktioniert und wer zusätzlich den Link "Suchformular" für eine Suche nach Kontoangaben sieht, beschreibt [Personen suchen](../Coaching_People/index.de.md#user_search).

[Zum Seitenanfang ^](#coaching)

---

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Rollen und Rechte >](../../basic_concepts/Roles/index.de.md)<br>
[Übersichtsseiten und Widgets >](../../basic_concepts/Dashboard_Concept.de.md)<br>
[Course Planner: Dashboard >](../Course_Planner_Dashboard.de.md)<br>
[Modul Termine / Absenzen >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)

[Zum Seitenanfang ^](#coaching)
