# Coaching - Personen: Detailansicht einer Person {: #person_detail}

Wollen Sie wissen, wie weit eine Person, für die Sie zuständig sind, in ihren Kursen ist, wann sie an einem Kurs teilnimmt oder seit wann sie in einen Kurs eingebucht ist, finden Sie die Antwort in ihrer Detailansicht. Diese Seite beschreibt die Detailansicht unter den Fokus-Buttons, die mit "Als" beginnen. Unter "Teilnehmer:innen" ist sie anders aufgebaut, siehe [Coaching - Personen: Teilnehmer:innen](Participants.de.md#person_detail_view_coach). Sie öffnen die Detailansicht mit einem Klick auf den Namen oder den Anmeldenamen der Person:<br>
`Coaching > Personen > Fokus "Als …" > Name der Person`

## Die Tabs der Detailansicht [:octicons-tag-16:{ title="ab Release 20.0.4 (OO-8687)" }](https://track.frentix.com/issue/OO-8687){:target="_blank"} {: #person_detail_view_tabs}

Sind Sie für eine Person als Linienvorgesetzte:r, als Ausbildungsverantwortliche:r oder in einer [eigenen Rolle](../../basic_concepts/Assign_Roles.de.md#role_assignment_relations) zuständig, ordnet die Detailansicht alle Auskünfte über die Person nach Themen in Tabs. So finden Sie Lernstand, Termine und Buchungen der Person, ohne in die einzelnen Kurse zu wechseln. Jeder Tab erscheint nur, wenn Systemadministrator:innen Ihrer Rolle das zugehörige Recht erteilt haben; die Rechte zeigt der Abschnitt [Kontrollaufgaben](Line_Managers.de.md#linemanager_educationmanager_observe). Was Sie unter "Als Principal" sehen, beschreibt [Fokus "Als Principal"](Line_Managers.de.md#scope_principal). Die Tabs stehen unter den Angaben zur Person in der folgenden Reihenfolge.

![Die Tabs von Kurse bis Konto stehen in einer Leiste unter den Angaben zur Person.](../assets/coaching_people_detail_tabs_v1_de.png){ class="shadow lightbox" title="Detailansicht einer Person im Coaching" }

### Kurse {: #tab_courses}

Hier sehen Sie, wie weit die Person in ihren Kursen ist. Je nach den Rechten Ihrer Rolle zeigt die Liste Fortschritt, Bestanden und Punkte und, bei eingeschaltetem Modul Termine und Absenzen, die Zahl der Einheiten und Absenzen je Kurs. Der Tab zeigt den Lernstand, nicht den Zeitplan: Wann ein Termin stattfindet, steht im Tab "Termine & Abwesenheiten", wann die Person eingebucht wurde, im Tab "Buchungen". Ist das Modul Course Planner eingeschaltet, wechseln Sie mit dem Umschalter "Bildungsprodukte" zu den Durchführungen der Person, siehe [Die Bildungsprodukte einer Person](#linemanager_educationmanager_products). Voraussetzung für den Tab ist das Recht "Kurse und CPL-Produkte anzeigen".

### Termine & Abwesenheiten {: #tab_lectures}

Hier sehen Sie, wann die Person an einem Kurs ist. Die erste Liste nennt je Kurs die geplanten und die besuchten Einheiten (Spalten "Einheiten" und "Anwesend") sowie die Absenzen. Klicken Sie auf einen Kurs, sehen Sie die einzelnen Termine mit "Datum", "Von", "Bis", "Termin" und "Dozenten". Das ist die einzige Stelle der Detailansicht, die Datum und Uhrzeit eines Termins nennt.

Voraussetzung sind das eingeschaltete [Modul Termine und Absenzen](../../../manual_admin/administration/Modules_Events_and_Absences.de.md) und das Recht "Termine und Absenzen anzeigen". Als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r sehen Sie zudem nur Kurse, die einer Organisationseinheit zugewiesen sind, in der Sie diese Rolle tragen. Das Recht allein genügt also nicht. Das ist die häufigste Ursache für eine leere Liste, obwohl das Recht gesetzt ist.

![Einzelne Termine eines Kurses mit Datum, Von und Bis, nach dem Klick auf den Kurs.](../assets/coaching_people_lectures_detail_v1_de.png){ class="shadow lightbox" title="Tab Termine & Abwesenheiten einer Person" }

!!! tip "Warum fehlt ein Kurs unter Termine & Abwesenheiten?"

    Prüfen Sie die Ursachen in dieser Reihenfolge. Die erste greift vor allen anderen.

    1. Im Kurs ist die [Termin- und Absenzenverwaltung](../../learningresources/Course_Settings_Execution.de.md#lecture_enabled) ausgeschaltet. Dann fehlt der Kurs, auch wenn Recht, Rolle und Organisationseinheit stimmen.
    2. Für den Kurs sind keine [Termine erfasst](../../learningresources/Events_and_absences.de.md).
    3. Der Kurs gehört zu keiner Organisationseinheit, in der Sie Linienvorgesetzte:r oder Ausbildungsverantwortliche:r sind.
    4. Der Kurs hat weder den Status "Veröffentlicht" noch den Status "Beendet".
    5. Die Person ist im Kurs nicht Teilnehmer:in.

### Leistungsnachweise {: #tab_statements}

Hier sehen Sie die Leistungsnachweise der Person, also je Kurs ihre Resultate aus den bewertbaren Kursbausteinen mit Punkten und Status. Voraussetzung ist das Recht "Leistungsnachweise anzeigen".

### Zertifikate {: #tab_certificates}

Hier sehen Sie, welche Zertifikate die Person erhalten hat. Der Tab erscheint mit demselben Recht wie der Tab "Leistungsnachweise".

### Badges {: #tab_badges}

Hier sehen Sie, welche Badges die Person erhalten hat. Voraussetzung ist das Recht "Badges anzeigen".

### Kreditpunkte [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"} {: #tab_credit_points}

Hier sehen Sie, wie viele Kreditpunkte die Person in jedem Kreditpunktesystem hat und aus welchen Transaktionen sie stammen. Der Tab zeigt dieselbe Ansicht wie die Seite [Meine Kreditpunkte](../../personal_menu/Credit_Points.de.md) der Person: je Kreditpunktesystem die Kachel "Kreditpunkteguthaben", bei einem Kreditpunktesystem mit Gültigkeitsdauer zusätzlich die Kachel "Nächster Kreditpunkteverfall", und darunter die Tabelle "Transaktionen".

![Tab Kreditpunkte zwischen Badges und Buchungen, darunter Kreditpunkteguthaben und Transaktionen einer betreuten Person, ohne Buttons zum Buchen](../assets/coaching_people_detail_credit_points_v1_de.png){ class="shadow lightbox" title="Tab Kreditpunkte einer Person im Coaching · 2026.10.26" }

Der Tab ist nur lesend. Die Buttons "Kreditpunkte hinzufügen" und "Kreditpunkte entfernen" fehlen, und im Menü einer Transaktion steht nur "Detail der Transaktion". Kreditpunkte gutschreiben, abziehen oder stornieren können Administrator:innen in der Benutzerverwaltung. Ist ein Kreditpunktesystem auf Organisationen beschränkt, sehen Sie es nur, wenn Sie selbst einer dieser Organisationen angehören.

Voraussetzung sind das eingeschaltete [Modul Kreditpunkte](../../../manual_admin/administration/e-Assessment_Credit_Points.de.md) und das Recht "Kreditpunkte anzeigen", das Systemadministrator:innen [an der Organisation](../../../manual_admin/administration/Modules_Organisations.de.md#edit_linemanager) oder an einer [eigenen Rolle](../../basic_concepts/Assign_Roles.de.md#role_assignment_relations) setzen. Standardmässig ist das Recht aus. Fehlt eine der beiden Voraussetzungen, fehlt der Tab ganz, ohne Hinweis.

Kursplaner:innen sehen die Kreditpunkte einer Person auch unter `Course Planner > Personen`, beschränkt auf die Mitglieder der Produkte, die sie verwalten, siehe [Course Planner: Personen](../Course_Planner_People.de.md#tab_credit_points).

### Buchungen {: #tab_bookings}

Hier sehen Sie, wann und über welches Angebot die Person einen Kurs oder eine Durchführung gebucht hat und wie weit jede Buchung ist, auch bei stornierten Buchungen. Die Liste der Buchungsaufträge nennt je Buchung die "Buchungsnummer", den "Status", den "Angebotstyp", das "Angebot", den "Inhalt", das "Auftragsdatum" und den "Preis". Was die Status bedeuten, beschreibt [Angebotsarten: Status der Buchungsaufträge](../../learningresources/Offer_Types.de.md#order_status). Die Liste ist nur zum Lesen. Voraussetzung sind das eingeschaltete [Modul Katalog](../../../manual_admin/administration/Modules_Catalog_2.0.de.md) und das Recht "Buchungen anzeigen", das Systemadministrator:innen Ihrer Rolle erteilen (siehe [Voraussetzungen](Line_Managers.de.md#linemanager_educationmanager_conditions)).

Je nach Konfiguration stehen über der Liste Umschalter. Der erste, "Buchungsaufträge", zeigt die Liste der Buchungsaufträge; dazu kommen:

* "Ausstehende Mitgliedschaften" zeigt die Mitgliedschaften der Person, die auf eine Bestätigung warten, siehe [Coaching - Ausstehende Mitgliedschaften: Eine Person](../Coaching_Pending_Memberships.de.md#pending_memberships_person). Der Umschalter erscheint, wenn Sie zusätzlich das Recht "Ausstehende Kursbuchungen" tragen und das Modul Course Planner und die Angebotsart "Rechnung" eingeschaltet sind.
* "Vorbestellungen" zeigt die Vorbestellungen der Person: Buchungen, die eingetragen wurden, bevor die Person ein Konto hatte, und die OpenOlat ausführt, sobald sie sich über Shibboleth oder die Selbstregistrierung anmeldet. Der Umschalter erscheint, wenn Systemadministrator:innen in der [Core-Konfiguration unter Zugangskontrolle](../../../manual_admin/administration/Core_functions/index.de.md#access_control) die Angebotsart "Automatische Buchungen" eingeschaltet haben.

Kursplaner:innen, Administrator:innen, Principals und Produktbesitzer:innen sehen die Buchungen einer Person auch unter `Course Planner > Personen`, beschränkt auf die Produkte, die sie verwalten, siehe [Course Planner: Personen](../Course_Planner_People.de.md#tab_bookings).

### Gruppen {: #tab_groups}

Hier sehen Sie, in welchen Gruppen die Person Mitglied ist. Voraussetzung ist das Recht "Gruppen anzeigen".

### Kalender [:octicons-tag-16:{ title="ab Release 15.3 (OO-4683)" }](https://track.frentix.com/issue/OO-4683){:target="_blank"} {: #tab_calendar}

Hier sehen Sie auf einen Blick, wann die Person verplant ist. Der Kalender führt ihren persönlichen Kalender, die Kurskalender der Kurse, in denen sie Teilnehmer:in ist, und die Kalender ihrer Gruppen mit dem Werkzeug Kalender zusammen. Welche davon erscheinen, hängt davon ab, welche Kalender Systemadministrator:innen in der [Core-Konfiguration](../../../manual_admin/administration/Core_functions/index.de.md#calendar_administration) eingeschaltet haben. Ein Termin aus der Termin- und Absenzenverwaltung erscheint nur, wenn er an einem Kurs hängt und der Kurs seine Termine mit dem Kurskalender synchronisiert. Voraussetzung für den Tab ist das Recht "Kurskalender anzeigen".

!!! tip "Warum fehlt ein Kurs im Kalender?"

    Prüfen Sie die Ursachen in dieser Reihenfolge.

    1. Für den Kurs sind keine Termine erfasst.
    2. Der Termin ist im Course Planner an einer Durchführung ohne verknüpften Kurs erfasst. Solche Termine erscheinen in keinem Kalender.
    3. Im Kurs ist die Option [Kurs Kalender synchronisieren](../../learningresources/Course_Settings_Execution.de.md#course_calendar_sync) ausgeschaltet.
    4. Die Person hat eine ausstehende Mitgliedschaft und ist im Kurs noch nicht Teilnehmer:in.
    5. Der Kurs hat weder den Status "Freigabe Betreuer:innen" noch "Veröffentlicht" noch "Beendet".

    An Ihrer Berechtigung liegt es nicht. Der Kalender zeigt die Kurse der Person unabhängig davon, zu welcher Organisationseinheit sie gehören.

Die Tabs "Termine & Abwesenheiten" und "Kalender" können für denselben Kurs Verschiedenes zeigen, weil sie nicht dasselbe prüfen. "Termine & Abwesenheiten" verlangt den Status "Veröffentlicht" oder "Beendet" und bei Linienvorgesetzten und Ausbildungsverantwortlichen die passende Organisationseinheit. Der Kalender begnügt sich mit dem Status "Freigabe Betreuer:innen" und fragt nicht nach der Organisationseinheit. Zudem folgt der Kalender der Einstellung "Termin- und Absenzenverwaltung" im Kurs nicht: Ist sie ausgeschaltet, fehlt der Kurs unter "Termine & Abwesenheiten", während seine Termine im Kalender weiterhin erscheinen können.

### Profil {: #tab_profile}

Hier sehen Sie die Profilangaben der Person. Mit dem Recht "Profil anzeigen" ist der Tab nur lesend, mit dem Recht "Profil editieren" können Sie die Angaben auch bearbeiten. Hat die Person zusätzliche Rollen, bleibt der Tab nur lesend, siehe [Erweiterte Personensicht](Line_Managers.de.md#linemanager_educationmanager_extended_view).

### Konto {: #tab_account}

Hier sehen Sie, wann das Konto der Person angelegt wurde und wann sie sich zuletzt angemeldet hat, und Sie können den Status des Kontos ändern, etwa um es zu deaktivieren. Voraussetzung ist das Recht "Konten deaktivieren".

[Zum Seitenanfang ^](#person_detail)

---

## Die Bildungsprodukte einer Person [:octicons-tag-16:{ title="ab Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"} {: #linemanager_educationmanager_products}

Öffnen Sie eine Person und wechseln Sie zu "Bildungsprodukte". Die Liste zeigt die Durchführungen dieser Person. Sie folgt derselben Logik wie die Liste unter [Coaching - Bildungsprodukte](../Coaching_Educational_Products.de.md#filter), bietet aber weniger Filter und Spalten:

* Als Filter-Tabs stehen "Alle", "Relevant" und "Beendet" zur Verfügung. "Relevant" ist vorausgewählt.
* Die Tabs "Favoriten" und "Vorbereitung" gibt es hier nicht. Durchführungen in Vorbereitung sehen nur Betreuer:innen und Kursbesitzer:innen.
* Eine Spalte "Status" gibt es nicht. Abgebrochene Durchführungen erscheinen im Tab "Beendet", lassen sich dort aber nicht einzeln herausfiltern.
* Die Spalten "Fortschritt" und "Stundenplan" erscheinen nur, wenn Systemadministrator:innen Ihrer Rolle die entsprechenden Rechte erteilt haben.

[Zum Seitenanfang ^](#person_detail)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Personen: Teilnehmer:innen >](Participants.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../../basic_concepts/Assign_Roles.de.md)<br>
[Coaching - Personen: Linienvorgesetzte und Ausbildungsverantwortliche >](Line_Managers.de.md)<br>
[Coaching - Ausstehende Mitgliedschaften >](../Coaching_Pending_Memberships.de.md)<br>
[Modul Termine und Absenzen >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../../learningresources/Course_Settings_Execution.de.md)<br>
[Termine und Absenzen >](../../learningresources/Events_and_absences.de.md)<br>
[Persönliche Erfolge/Leistungen: Kreditpunkte >](../../personal_menu/Credit_Points.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](../../../manual_admin/administration/e-Assessment_Credit_Points.de.md)<br>
[Modul Organisationen >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Modul Katalog >](../../../manual_admin/administration/Modules_Catalog_2.0.de.md)<br>
[Core-Konfiguration: Übersicht >](../../../manual_admin/administration/Core_functions/index.de.md)<br>
[Coaching: Bildungsprodukte >](../Coaching_Educational_Products.de.md)<br>
[Course Planner: Personen >](../Course_Planner_People.de.md)

**Weiterführend**<br>
[Coaching - Personen >](index.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)

[Zum Seitenanfang ^](#person_detail)
