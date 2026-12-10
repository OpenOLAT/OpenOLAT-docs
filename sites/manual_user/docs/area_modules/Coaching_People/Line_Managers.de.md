# Coaching - Personen: Linienvorgesetzte und Ausbildungsverantwortliche {: #line_managers}

Sind Sie in Ihrer Organisation Linienvorgesetzte:r oder Ausbildungsverantwortliche:r, begleiten Sie die Personen Ihrer Organisationseinheit im Coaching: Sie verfolgen ihren Lernfortschritt, legen Konten an und schalten ausstehende Konten frei, buchen Personen in Durchführungen ein und genehmigen ausstehende Mitgliedschaften. Diese Seite beschreibt, was Sie dafür brauchen und wie Sie vorgehen. Was die beiden Rollen unterscheidet, beschreibt [Rollen und Rechte](../../basic_concepts/Roles/index.de.md). Am Ende der Seite beschreiben zwei Abschnitte die Fokus-Buttons "Als Principal" und "Als" mit dem Namen einer eigenen Rolle.<br>
`Coaching > Personen > Fokus "Als Linienvorgesetzte:r"`<br>
`Coaching > Personen > Fokus "Als Ausbildungsverantwortliche:r"`

## Fokus "Als Linienvorgesetzte:r" und "Als Ausbildungsverantwortliche:r" [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-7839)" }](https://track.frentix.com/issue/OO-7839){:target="_blank"} {: #linemanager_educationmanager}

Linienvorgesetzte und Ausbildungsverantwortliche finden im Coaching unter Personen einen zusätzlichen Button, unter dem sie alle Personen finden, für die sie in ihrer Rolle zuständig sind.

![Markierter Fokus-Button Als Linienvorgesetzte:r neben Teilnehmer:innen; für Ausbildungsverantwortliche erscheint an derselben Stelle der Button Als Ausbildungsverantwortliche:r](../assets/coaching_people_line_manager1_v3_de.png){ class="shadow lightbox" title="Personenliste im Coaching · 2026.12.09" }

Was die Detailansicht einer Person unter diesem Fokus zeigt, beschreibt [Coaching - Personen: Detailansicht einer Person](Person_Detail_View.de.md).

[Zum Seitenanfang ^](#line_managers)

---

## Erweiterte Personensicht [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9168)" }](https://track.frentix.com/issue/OO-9168){:target="_blank"} {: #linemanager_educationmanager_extended_view}

In der Personenliste unter dem Fokus "Als Linienvorgesetzte:r" bzw. "Als Ausbildungsverantwortliche:r" werden alle Benutzer:innen der Organisation angezeigt, standardmässig einschliesslich ihrer Unterorganisationen, unabhängig von deren Rolle. Ausgenommen sind Personen mit der Rolle Gast oder Einladung.

Hat eine Person ausser der Rolle Autor:in weitere Rollen, erscheint in der Detailansicht ein Hinweis mit Icon: "Aufgrund zusätzlicher organisatorischer Rollen ist die Verwaltung für diese Person eingeschränkt." In diesem Fall gilt:

* Die Tabs "Profil" und "Konto" sind nur lesend zugänglich.
* Die Aktion "Passwort zurücksetzen" steht nicht zur Verfügung.

[Zum Seitenanfang ^](#line_managers)

---

## Voraussetzungen {: #linemanager_educationmanager_conditions}

Den zusätzlichen Fokus-Button "Als Linienvorgesetzte:r" bzw. "Als Ausbildungsverantwortliche:r" sehen Sie, wenn die Voraussetzungen 1 und 2 erfüllt sind. Was Sie unter dem Button sehen und tun können, bestimmt Voraussetzung 3.

**Voraussetzung 1:**
Das Modul "Organisationen" muss in der System-Administration aktiviert sein.<br> `Administration > Module > Organisationen`

**Voraussetzung 2:**
Ihnen selbst muss die Rolle zugewiesen sein. Das erledigen Administrator:innen in der Benutzerverwaltung:<br> `Benutzerverwaltung > Person auswählen > Tab Rollen`

**Voraussetzung 3:**
Systemadministrator:innen erteilen Ihrer Rolle in der System-Administration die Rechte, die Sie brauchen. Ohne Recht fehlt der zugehörige Tab oder Button. Um ausstehende Mitgliedschaften zu genehmigen, braucht Ihre Rolle das Recht "Buchungen anzeigen" und das darunter eingerückte Recht "Ausstehende Kursbuchungen". Das zweite lässt sich erst setzen, wenn das erste gesetzt ist:<br>
`Administration > Module > Organisationen > Tab Organisationsstruktur > "Organisationseinheit (oberste Ebene)" > Tab Linienvorgesetzte bzw. Ausbildungsverantwortliche > Optionen "Buchungen anzeigen" und "Ausstehende Kursbuchungen"`<br>
Was jedes Recht bewirkt, beschreibt [Modul Organisationen: Die Rechte im Einzelnen](../../../manual_admin/administration/Modules_Organisations.de.md#rights_linemanager).

[Zum Seitenanfang ^](#line_managers)

---

## Konto für Mitarbeiter:innen anlegen [:octicons-tag-16:{ title="ab Release 20.0.1 (OO-8491)" }](https://track.frentix.com/issue/OO-8491){:target="_blank"} {: #linemanager_educationmanager_create_account}

Im Coaching finden Sie als Linienvorgesetzte:r bzw. Ausbildungsverantwortliche:r rechts oben den Button "Konto erstellen". Sie öffnen damit ein Formular zum Erfassen der notwendigen Angaben, um noch nicht registrierte Personen in OpenOlat aufzunehmen.

Ob dieser Button zur Verfügung steht, wird in der System-Administration festgelegt. Die Option "Konten erstellen" ist unter "Profil editieren" eingerückt, das unter "Profil anzeigen" eingerückt ist. Sie lässt sich erst setzen, wenn diese beiden Rechte gesetzt sind:<br>
`Administration > Module > Organisationen > Tab Organisationsstruktur > "Organisationseinheit (oberste Ebene)" > Tab Linienvorgesetzte bzw. Ausbildungsverantwortliche > Option "Konten erstellen"`

Ein durch Linienvorgesetzte oder Ausbildungsverantwortliche angelegtes Konto enthält automatisch eine Zuordnung der neu registrierten Person zur Organisationseinheit der Linienvorgesetzten bzw. Ausbildungsverantwortlichen.

![Markierter Button Konto erstellen rechts oben; gewählt ist der Fokus Als Linienvorgesetzte:r mit den Filter-Tabs Alle, Relevant, Ohne Kurse und Noch zu bestätigen](../assets/coaching_people_line_manager2_v3_de.png){ class="shadow lightbox" title="Personenliste im Coaching · 2026.12.09" }

[Zum Seitenanfang ^](#line_managers)

---

## Ausstehende Konten aktivieren {: #linemanager_educationmanager_activate_accounts}

Hat sich eine neue Person selbst registriert, legt OpenOlat ihr Konto je nach Einstellung der [Selbstregistrierung](../../../manual_admin/administration/Login_Self-Registration.de.md#account_status) mit dem Status "Ausstehend" an. Mit einem ausstehenden Konto kann sich die Person noch nicht anmelden. Als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r schalten Sie solche Konten im Coaching selbst frei, ohne die Benutzerverwaltung.

Rechts oben auf der Seite "Personen", unabhängig vom gewählten Fokus-Button, erscheint dafür der Button "Ausstehende Konten aktivieren". Er erscheint, wenn Ihre Rolle das Recht "Aktivieren von Konten" hat und in Ihren Organisationen mindestens ein Konto ausstehend ist. Ein Klick öffnet die Liste der ausstehenden Konten. So schalten Sie ein Konto frei:

1. Kreuzen Sie die Personen in der ersten Spalte an.
2. Klicken Sie über der Liste auf "Status ändern".
3. Wählen Sie im Dialog unter "Status" den neuen Status, in der Regel "Aktiv".
4. Bestätigen Sie im Dialog mit "Status ändern".

Fehlt der Button, obwohl ausstehende Konten vorliegen, bitten Sie Ihre Systemadministrator:innen, Ihrer Rolle das Recht "Aktivieren von Konten" zu erteilen. Das Recht ist unter "Profil anzeigen" eingerückt und lässt sich erst setzen, wenn "Profil anzeigen" gesetzt ist:<br>
`Administration > Module > Organisationen > Tab Organisationsstruktur > "Organisationseinheit (oberste Ebene)" > Tab Linienvorgesetzte bzw. Ausbildungsverantwortliche > Option "Aktivieren von Konten"`<br>
Was das Recht bewirkt, beschreibt [Modul Organisationen: Die Rechte im Einzelnen](../../../manual_admin/administration/Modules_Organisations.de.md#rights_linemanager).

[Zum Seitenanfang ^](#line_managers)

---

## Teilnehmer:innen im Auftrag einbuchen {: #linemanager_educationmanager_book_participants}

Möchten Sie als Linienvorgesetzte:r bzw. Ausbildungsverantwortliche:r eine bereits in OpenOlat registrierte Person in eine Durchführung einbuchen, wählen Sie die Person im Coaching und klicken auf den Button "Buchen im Namen von". Dort wählen Sie die Durchführung, an der die Person teilnehmen soll. Zur Wahl stehen nur Durchführungen, keine Kurse oder anderen Lernressourcen. Angebote mit PayPal oder PayPal Checkout erscheinen dort nicht.

Ob dieser Button zur Verfügung steht, wird in der System-Administration festgelegt. Die Option "Im Namen von jemandem buchen" ist unter "Buchungen anzeigen" eingerückt und lässt sich erst setzen, wenn "Buchungen anzeigen" gesetzt ist:<br>
`Administration > Module > Organisationen > Tab Organisationsstruktur > "Organisationseinheit (oberste Ebene)" > Tab Linienvorgesetzte bzw. Ausbildungsverantwortliche > Option "Im Namen von jemandem buchen"`

Personen mit einer [eigenen Rolle](../../basic_concepts/Assign_Roles.de.md#role_assignment_relations) sehen den Button ebenfalls, wenn der Rolle dasselbe Recht zugeteilt ist.

Verwendet das Angebot Formulare, führt OpenOlat Sie durch den [Assistenten der Buchung](../catalog2.0_angebote.de.md#offer_booking_wizard). Sie füllen die Formulare stellvertretend aus. Die Antworten gehören zum Buchungsauftrag der gebuchten Person, nicht zu Ihrem. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"}

![Markierter Button Buchen im Namen von rechts über den Tabs der Detailansicht einer betreuten Person](../assets/coaching_people_line_manager3_v2_de.png){ class="shadow lightbox" title="Detailansicht einer Person im Coaching · 2026.10.26" }


**Beispiel 1:**<br>
Eine neue Mitarbeiterin soll im nächsten Monat einige Einführungskurse absolvieren.

**Beispiel 2:**<br>
Ihre Mitarbeiter:innen sind verpflichtet, Sicherheitskurse oder Compliancekurse zu absolvieren. Weil Sie als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r verantwortlich sind, buchen Sie alle Personen selbst ein.

[Zum Seitenanfang ^](#line_managers)

---

## Ausstehende Mitgliedschaften genehmigen [:octicons-tag-16:{ title="ab Release 20.1.5 (OO-8892)" }](https://track.frentix.com/issue/OO-8892){:target="_blank"} {: #linemanager_educationmanager_confirm_membership}

Oft entscheiden Linienvorgesetzte und Ausbildungsverantwortliche, ob Lernende an einer Bildungsmassnahme teilnehmen können. Mit den nötigen Rechten (siehe [Voraussetzungen](#linemanager_educationmanager_conditions)) akzeptieren sie ausstehende Mitgliedschaften im Coaching oder lehnen sie ab.

Wählen Sie dazu im Coaching die betreffende Person. Hat sie eine ausstehende Mitgliedschaft, zeigt ihre Detailansicht einen Hinweis mit dem Link "Zur Bestätigung gehen". Er öffnet im Tab "Buchungen" die Liste "Ausstehende Mitgliedschaften". Ein Klick auf das Plus-Symbol am Anfang einer Zeile klappt die Details der Mitgliedschaft auf.

Rechts oben in den aufgeklappten Details entscheiden Sie mit den Buttons "Akzeptieren" und "Ablehnen" über die Mitgliedschaft.

Alternativ benutzen Sie den Link in der Benachrichtigung. Sind das Modul Course Planner und die Angebotsart "Rechnung" eingeschaltet und haben Sie das Recht "Ausstehende Kursbuchungen", führt zusätzlich der Button "Ausstehende Mitgliedschaften" in der Gruppe "Steuerung" der Einstiegsseite des Coachings zu einer Liste aller offenen Mitgliedschaften; ihr Suchfeld kennt den Stern `*` als Platzhalter.

![Weg zur Entscheidung über eine ausstehende Mitgliedschaft: Link Zur Bestätigung gehen, Tab Buchungen mit Ausstehende Mitgliedschaften und die Buttons Akzeptieren und Ablehnen, alle markiert](../assets/coaching_people_line_manager4_v2_de.png){ class="shadow lightbox" title="Tab Buchungen einer Person im Coaching · 2026.10.26" }

!!! info "Wie kommt es zu ausstehenden Mitgliedschaften?"

    Im Coaching erscheinen ausstehende Mitgliedschaften in Durchführungen, die über ein Angebot gebucht wurden, bei dem unter "Mitgliedschaft" die Option "Mit Bestätigung" gewählt ist. Gebucht hat entweder die Person selbst im Katalog, Sie mit "Buchen im Namen von" oder jemand im Course Planner, der beim Hinzufügen der Person im Schritt "Buchungsauftrag" ein solches Angebot gewählt hat.

    Fügt jemand die Person im Course Planner mit "Ohne Buchungsauftrag" hinzu und wählt im Schritt "Mitgliedschaft" die Option "Mit Bestätigung", ist die Mitgliedschaft zwar ausstehend. Im Coaching erscheint sie aber weder im Hinweis noch in der Liste, weil kein Buchungsauftrag dazu besteht.

    Mehr dazu: [Bestätigung der Mitgliedschaft im Course Planner >](../Course_Planner_Implementations.de.md#confirm_membership)

[Zum Seitenanfang ^](#line_managers)

---

## Kontrollaufgaben {: #linemanager_educationmanager_observe}

Sind Sie Linienvorgesetzte:r oder Ausbildungsverantwortliche:r, können Sie sich über die Lernfortschritte innerhalb Ihrer Organisationseinheit jederzeit im Coaching informieren. Auch eine automatische Benachrichtigung über alle erhaltenen Zertifikate ist möglich.

Als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r erhalten Sie grundsätzlich Leserechte. Bearbeiten dürfen in den Kursen die Betreuenden und Kursbesitzer:innen.

**Beispiele:**<br>

* Sie sehen, wer welche Kurse besucht, können aber nicht auf Checklisten, Aufgaben usw. innerhalb der Kurse zugreifen, um die Eintragungen der Teilnehmenden zu sehen.
* Sie können sich erhaltene Badges und andere Leistungsdaten anzeigen lassen, aber selbst keine Badges vergeben.
* Sie können sich Absenzen anzeigen lassen, aber nicht selbst erfassen. Das übernehmen die Kursbesitzer:innen und Betreuer:innen. Absenzenreports erstellen Sie dagegen selbst, sofern Ihre Organisation das Recht dazu hat, siehe [Coaching - Reports](../Coaching_Reports/index.de.md#booking_absence_templates).
* Sie können das Kreditpunkteguthaben und die Transaktionen einer Person einsehen, aber keine Kreditpunkte gutschreiben, abziehen oder stornieren. So sehen Sie zum Beispiel, ob jemand genug Kreditpunkte für die Rezertifizierung in einem Zertifikatsprogramm gesammelt hat. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"}

In der Detailansicht einer Person finden Sie diese Angaben in eigenen Tabs: die besuchten Kurse im Tab [Kurse](Person_Detail_View.de.md#tab_courses), die erhaltenen Badges im Tab [Badges](Person_Detail_View.de.md#tab_badges), die Absenzen im Tab [Termine & Abwesenheiten](Person_Detail_View.de.md#tab_lectures) und die Kreditpunkte im Tab [Kreditpunkte](Person_Detail_View.de.md#tab_credit_points). Welcher Tab zu welchem Recht gehört, beschreibt die [Detailansicht einer Person](Person_Detail_View.de.md#person_detail_view_tabs) bei jedem Tab.

Möchten Sie als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r bestimmte Rechte, können Sie diese von Systemadministrator:innen einrichten lassen. Der nachstehende Screenshot zeigt, welche Optionen Systemadministrator:innen im Tab "Linienvorgesetzte:r" einer Organisation setzen können. (Für Ausbildungsverantwortliche bestehen die gleichen Optionen.)

![Rechte der Rolle Linienvorgesetzte:r als Checkbox-Liste, von Kurse und CPL-Produkte anzeigen bis "Passwort zurücksetzen" Aktion anzeigen, alle gesetzt](../assets/coaching_people_line_manager5_v2_de.png){ class="shadow lightbox" title="Tab Linienvorgesetzte:r einer Organisation · 2026.10.26" }

Was jedes dieser Rechte bewirkt, beschreibt das Administrationshandbuch unter [Modul Organisationen: Linienvorgesetzte](../../../manual_admin/administration/Modules_Organisations.de.md#edit_linemanager).

[Zum Seitenanfang ^](#line_managers)

---

## Fokus "Als Principal" {: #scope_principal}

Haben Sie in einer Organisation die Rolle Principal, zeigt Ihnen der Fokus-Button "Als Principal" alle Benutzer:innen der Organisationen, in denen Sie diese Rolle haben. Wie in der [erweiterten Personensicht](#linemanager_educationmanager_extended_view) fehlen Personen mit der Rolle Gast oder Einladung. Die Liste öffnet mit dem Filter-Tab "Alle".

Principals sehen, ändern aber nichts, siehe [Rollen und Rechte](../../basic_concepts/Roles/index.de.md). Rechte für das Coaching setzen Systemadministrator:innen nur für Linienvorgesetzte, Ausbildungsverantwortliche und eigene Rollen, nicht für Principals. Unter "Als Principal" zeigt die Detailansicht einer Person deshalb keine Tabs.

[Zum Seitenanfang ^](#line_managers)

---

## Fokus mit einer eigenen Rolle {: #scope_relation}

Sind Ihnen über eine [eigene Rolle](../../basic_concepts/Assign_Roles.de.md#role_assignment_relations) Personen zugeordnet, etwa als Mentor:in, erscheint ein Fokus-Button "Als" mit dem Namen dieser Rolle, zum Beispiel Als "Mentor:in". Er zeigt die Personen, die Ihnen über diese Beziehung zugeordnet sind. Über der Liste steht der Filter-Tab "Alle" und, wenn die Rolle das Recht "Ausstehende Kursbuchungen" trägt, der Filter-Tab "Noch zu bestätigen".

Was Sie unter diesem Fokus sehen und tun dürfen, legen Systemadministrator:innen an der Rolle selbst fest:<br>
`Administration > Module > Rolle Person zu Person`<br>
Die Detailansicht einer Person zeigt wie unter "Als Linienvorgesetzte:r" die Tabs, für die Ihre Rolle das Recht hat, siehe [Coaching - Personen: Detailansicht einer Person](Person_Detail_View.de.md#person_detail_view_tabs).

[Zum Seitenanfang ^](#line_managers)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)<br>
[Coaching - Personen: Detailansicht einer Person >](Person_Detail_View.de.md)<br>
[Modul Organisationen >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Selbstregistration >](../../../manual_admin/administration/Login_Self-Registration.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../../basic_concepts/Assign_Roles.de.md)<br>
[Katalog 2.0 - Angebote >](../catalog2.0_angebote.de.md)<br>
[Course Planner: Durchführungen >](../Course_Planner_Implementations.de.md)<br>
[Coaching: Reports >](../Coaching_Reports/index.de.md)

**Weiterführend**<br>
[Coaching - Personen >](index.de.md)<br>
[Coaching: Auftragsverwaltung >](../Coaching_Order_Management.de.md)<br>
[Coaching: Bildungsprodukte >](../Coaching_Educational_Products.de.md)

[Zum Seitenanfang ^](#line_managers)
