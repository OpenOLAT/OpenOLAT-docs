# Coaching - Wer sieht was? {: #who_sees_what}

Ob Sie im Hauptmenü den Eintrag "Coaching" sehen und welche Buttons und Widgets Ihnen die Einstiegsseite danach zeigt, hängt von Ihren Rollen ab. Deshalb sieht die Einstiegsseite bei Kolleg:innen oft anders aus als bei Ihnen. Diese Seite nennt zuerst die Bedingungen für den Eintrag im Hauptmenü, danach die Bedingungen für jeden Button und jedes Widget. Die Einstiegsseite öffnen Sie im Hauptmenü unter:<br>
`Coaching`

## Wann ist Coaching verfügbar? [:octicons-tag-16:{ title="ab Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661) {: #availability}

Sie suchen im Hauptmenü den Eintrag "Coaching" und finden ihn nicht? OpenOlat zeigt ihn allen, die andere Personen betreuen, korrigieren oder verwalten. Das Coaching selbst lässt sich in OpenOlat nicht ausschalten.

Der Eintrag "Coaching" erscheint, sobald mindestens einer dieser Punkte auf Sie zutrifft:

* **Betreuung im Kurs**: Sie sind Betreuer:in in einem Kurs mit dem Status "Freigabe Betreuer:innen", "Veröffentlicht" oder "Beendet".
* **Besitz einer Lernressource**: Sie sind Besitzer:in eines Kurses oder einer anderen Lernressource. Der Status spielt keine Rolle, ausgenommen sind nur Lernressourcen im Papierkorb.
* **Organisationsrolle**: Sie sind Linienvorgesetzte:r oder Ausbildungsverantwortliche:r, und das Modul Organisationen ist eingeschaltet.
* **Termine**: Sie sind bei einem Termin als Dozent:in eingetragen, und das Modul "Termine und Absenzen" ist eingeschaltet.
* **Course Planner**: Sie sind in einer Durchführung Klassenlehrer:in, und das Modul Course Planner ist eingeschaltet.
* **Personenbeziehung**: Ihnen ist über eine Personenbeziehung eine andere Person zugeordnet, zum Beispiel als Mentor:in.
* **Korrektur-Workflow**: Sie sind bei einem Test als Korrektor:in eingetragen, und der Korrektur-Workflow ist systemweit eingeschaltet.
* **Administrative Rolle**: Sie sind Administrator:in, Principal oder Lernressourcenverwalter:in.

Gäste sehen den Eintrag nie. Wer in Kursen nur Teilnehmer:in ist, sieht ihn ebenfalls nicht.

Für Absenzenverwalter:innen öffnet ihre Rolle den Eintrag "Absenzenverwaltung" im Hauptmenü. Dort verwalten sie Termine und Absenzen über alle Kurse hinweg, siehe [Absenzenverwaltung](../Absence_Management.de.md). Den Eintrag "Coaching" sehen sie, sobald zusätzlich einer der Punkte oben auf sie zutrifft, etwa als Besitzer:in eines Kurses. [:octicons-tag-16:{ title="ab Release 21.2.1 (OO-10230)" }](https://track.frentix.com/issue/OO-10230){:target="_blank"}

Diese Punkte bestimmen nur, ob Sie das Coaching sehen. Welche Buttons die Einstiegsseite Ihnen danach zeigt, beschreibt der Abschnitt [Wer sieht welchen Button?](#visibility).

[Zum Seitenanfang ^](#who_sees_what)

---

## Wer sieht welchen Button? [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"} {: #visibility}

Die Einstiegsseite zeigt Ihnen die Buttons und Widgets, die zu Ihren Rollen passen. Manche brauchen zusätzlich ein eingeschaltetes Modul oder ein Recht; das nennt die Spalte "Zusätzliche Bedingung" der Tabelle unten. Buttons und Widgets für Rollen, die Sie nicht haben, sehen Sie nicht. Das alles setzt voraus, dass Sie den Eintrag "Coaching" im Hauptmenü sehen, siehe [Wann ist Coaching verfügbar?](#availability).

Die Rollen, die einen Button öffnen, stammen aus vier Familien:

* **Kursrollen**: Sie sind Besitzer:in oder Betreuer:in eines Kurses oder einer anderen Lernressource. Als Betreuer:in zählen Sie auch, wenn Sie den Kurs über eine Gruppe oder eine [Durchführung](../Course_Planner_Implementations/index.de.md#definition) betreuen. Besitzer:innen zählen in jedem Status von "Vorbereitung" bis "Beendet", Betreuer:innen ab "Freigabe Betreuer:innen" bis "Beendet".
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
| "Termine / Absenzen" | Sie sehen ihn als Dozent:in eines Termins oder als Klassenlehrer:in. | Modul "Termine und Absenzen" eingeschaltet; als Klassenlehrer:in zusätzlich Modul Course Planner. |
| "Bewertungsaufträge" | Sie sehen ihn als Besitzer:in oder Betreuer:in oder als Korrektor:in eines Tests. | Bei Korrektor:innen muss der Korrektur-Workflow systemweit eingeschaltet sein. |
| "Ausstehende Mitgliedschaften" | Sie sehen ihn als Linienvorgesetzte:r, als Ausbildungsverantwortliche:r oder mit einer Rolle aus einer Personenbeziehung, jeweils nur mit dem Recht "Ausstehende Kursbuchungen". | Modul Course Planner und Angebotsart "Rechnung" eingeschaltet. |
| "Reports" | Sie sehen ihn als Besitzer:in, Betreuer:in oder Klassenlehrer:in. Linienvorgesetzte, Ausbildungsverantwortliche und Rollen aus einer Personenbeziehung brauchen dafür das Recht "Absenzen-Report" oder "Buchungsaufträge-Report". | keine |
| "Auftragsverwaltung" | Sie sehen ihn als Administrator:in, Lernressourcenverwalter:in oder Principal oder als Besitzer:in eines Tests mit eingeschaltetem Korrektur-Workflow. | Bei Besitzer:innen eines Tests muss der Korrektur-Workflow systemweit eingeschaltet sein. |
| Widget "Kurse" | Sie sehen es als Besitzer:in, Betreuer:in oder Klassenlehrer:in. | keine |
| Widget "Termine" | Sie sehen es als Dozent:in eines Termins, wenn Sie zugleich Besitzer:in, Betreuer:in oder Klassenlehrer:in sind. | Modul "Termine und Absenzen" eingeschaltet. |

Die Rechte der Linienvorgesetzten und Ausbildungsverantwortlichen gelten nur für die Organisationen, in denen sie diese Rolle haben. Diese Rechte setzen Systemadministrator:innen im Modul Organisationen; welche es gibt, beschreibt [Die Rechte im Einzelnen](../../../manual_admin/administration/Modules_Organisations.de.md#rights_linemanager). Rollen aus einer Personenbeziehung erhalten ihre Rechte mit der Rolle, siehe [Modul Rolle Person zu Person](../../../manual_admin/administration/Modules_Role_User_To_User.de.md).

Einen fehlenden Button können Sie nicht selbst einblenden. Er erscheint, sobald Sie die Bedingungen in der Tabelle erfüllen, etwa wenn Sie jemand in einem Kurs als Betreuer:in einträgt. Widgets dagegen blenden Sie über [Übersicht anpassen](Widgets.de.md#overview_customize) selbst aus und wieder ein.

[Zum Seitenanfang ^](#who_sees_what)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Absenzenverwaltung >](../Absence_Management.de.md)<br>
[Course Planner: Durchführungen >](../Course_Planner_Implementations/index.de.md)<br>
[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)<br>
[Coaching - Personen >](../Coaching_People/index.de.md)<br>
[Coaching - Gruppen >](../Coaching_Groups.de.md)<br>
[Modul Organisationen >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Modul Rolle Person zu Person >](../../../manual_admin/administration/Modules_Role_User_To_User.de.md)<br>
[Coaching - Widgets >](Widgets.de.md)

**Weiterführend**<br>
[Coaching - Übersicht >](index.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../../basic_concepts/Assign_Roles.de.md)

[Zum Seitenanfang ^](#who_sees_what)
