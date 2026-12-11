# Was kann angeboten werden? {: #what_is_offered}

Wie Sie ein Angebot erstellen und wo Benutzer:innen es finden, hängt davon ab, was Sie anbieten. Diese Seite beschreibt den Weg für Kurse, Durchführungen, Gruppen und sonstige Lernressourcen. Was ein Angebot ist, erklärt die Übersicht [Angebotskonzepte](index.de.md).

Angebote gibt es für

- Kurse
- Durchführungen
- Gruppen
- sonstige Lernressourcen

Kurse und Durchführungen erscheinen mit ihrem Angebot im Katalog. Eine sonstige Lernressource bieten Sie als Kurs an, siehe [Sonstige Lernressourcen anbieten](#what_is_offered_other). Gruppen erscheinen unter `Gruppen > Veröffentlichte Gruppen`.


## Kurse anbieten {: #what_is_offered_courses}

Angebote zu einem Kurs erstellen Sie unter:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Angebot" > Button "Angebot hinzufügen"`<br>
Wählen Sie vorher bei "Zugang für Teilnehmer:innen" die Option "Buchbare und offene Angebote" und klicken Sie auf "Speichern". Danach erscheint der Abschnitt "Angebot", und OpenOlat öffnet gleich den Dialog "Angebot hinzufügen" für das erste Angebot. Welche Angebotsarten ein Kurs bietet, zeigt [Angebotsarten für Kurse](Offer_Create.de.md#offer_types_courses).

Ausführliche Informationen über das [Anbieten von Kursen im Katalog finden Sie hier >](../../area_modules/catalog2.0_angebote.de.md)

[zum Seitenanfang ^](#what_is_offered)

---


## Durchführungen anbieten {: #what_is_offered_implementations}

Bieten Sie denselben Kurs mehrmals zu verschiedenen Terminen an, verwenden Sie Durchführungen im Course Planner.

Eine Durchführung schreiben Sie im Katalog auch aus, wenn noch unklar ist, ob sie stattfindet, etwa weil das von der Zahl der Buchungen abhängt. Ein Kurs dafür muss beim Erstellen des Angebots noch nicht existieren. Das Angebot für eine Durchführung erstellen Sie deshalb immer in der Durchführung im Course Planner, nicht in einem Kurs, der für diese Durchführung vorgesehen ist. Kurse lassen sich dafür mit dem Verwendungszweck "Verwendung im Course Planner" speziell für Durchführungen vorsehen und haben dann keine eigene Mitgliederverwaltung, siehe [Angebotsarten für Kurse](Offer_Create.de.md#offer_types_courses).

Benutzer:innen buchen eine Durchführung, indem sie sich aus dem Katalog heraus anmelden (wenn sie schon OpenOlat-Benutzer:in sind) oder sich neu registrieren (wenn sie eine passende Durchführung im externen Katalog gefunden haben, den sie ohne Registrierung ansehen können).

Bei einem Angebot "Rechnung" geben die Interessent:innen beim Buchen ihre Rechnungsadresse und weitere Angaben an. OpenOlat erstellt dabei eine Buchungsnummer. Die Angebotsart "Rechnung" gibt es nur bei Durchführungen im Course Planner, siehe [Rechnung](Offer_Payment.de.md#offer_payed_invoice).

Jede Buchung über ein Angebot hält OpenOlat als Buchungsauftrag fest. Der Buchungsauftrag entsteht erst, wenn die Person die Buchung abschliesst. Wählen Sie im Angebot der Durchführung, gleich welcher Angebotsart, unter "Mitgliedschaft" die Option "Mit Bestätigung", ist die Mitgliedschaft der buchenden Person danach ausstehend, bis jemand sie akzeptiert oder ablehnt. Das geht an zwei Orten:

* **Im Course Planner:** Wer die Mitglieder der Durchführung verwaltet, wählt über der Mitgliederliste "Ausstehend" und entscheidet mit "Akzeptieren" oder "Ablehnen", für alle Personen auf einmal mit "Alle akzeptieren":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Mitglieder`<br>
Siehe [Tab Mitglieder](../../area_modules/Course_Planner_Implementations/Members.de.md#tab_members).
* **Im Coaching:** Ist das Bezahlungsmodul Rechnung eingeschaltet, entscheiden auch Linienvorgesetzte und Ausbildungsverantwortliche mit den Rechten "Buchungen anzeigen" und "Ausstehende Kursbuchungen" in der Detailansicht der buchenden Person im Tab "Buchungen", siehe [Ausstehende Mitgliedschaften genehmigen](../../area_modules/Coaching_Pending_Memberships.de.md#linemanager_educationmanager_confirm_membership).

Mit der Option "Standard" ist die Mitgliedschaft gleich nach der Buchung aktiv.

Ob Teilnehmende eine gebuchte Durchführung selbst stornieren dürfen, legen Sie im Angebot fest, siehe [Stornierung](Offer_Cancellation.de.md#offer_cancellation).

Braucht eine Durchführung beim Buchen weitere Angaben, etwa Essenswünsche oder Vorkenntnisse, kann ein Angebot der Durchführung Formulare verlangen. Die buchende Person füllt sie als Schritte beim Buchen aus, die Antworten stehen danach beim Buchungsauftrag. Das ist nur bei Angeboten von Durchführungen im Course Planner möglich, nicht bei Kursangeboten und nicht bei der Angebotsart PayPal Checkout. [Formulare für Buchungsaufträge >](../../area_modules/Course_Planner_Implementations/Catalog.de.md#booking_order_forms) [:octicons-tag-16:{ title="ab Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"}

Mit Formularen wird die Buchung zu einem Assistenten mit mehreren Schritten, und der Buchungsauftrag entsteht erst im letzten Schritt. [Buchung mit Formularen als Assistent >](../../area_modules/catalog2.0_angebote.de.md#offer_booking_wizard) [:octicons-tag-16:{ title="ab Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"}

Angebote für Durchführungen erstellen Sie im Course Planner unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote`<br>
Welche Angebotsarten eine Durchführung bietet, zeigt [Angebotsarten für Durchführungen](Offer_Create.de.md#offer_types_implementations).

[Mehr über das Anbieten von Durchführungen im Katalog >](../../area_modules/Course_Planner_Implementations/Catalog.de.md#tab_catalog)

[zum Seitenanfang ^](#what_is_offered)

---


## Gruppen anbieten {: #what_is_offered_groups}

Soll sich jemand selbst in eine Gruppe eintragen, etwa in eine Lerngruppe oder eine kursunabhängige Schulung, bieten Sie die Gruppe an. Das Angebot erstellen Sie unter `Gruppe > Administration > Tab "Freigabe"`, welche Angebotsarten zur Wahl stehen, zeigt [Angebotsarten für Gruppen](Offer_Create.de.md#offer_types_groups).

Sobald ein Angebot besteht, erscheint die Gruppe unter `Gruppen > Veröffentlichte Gruppen`. Dort buchen Benutzer:innen sie mit "Beitreten", siehe [Gruppenmitglied werden](../../groups/Group_Membership.de.md). Im Katalog erscheinen Gruppen nicht.

[Mehr über Angebote einer Gruppe >](../../groups/Group_Administration/index.de.md#booking)

[zum Seitenanfang ^](#what_is_offered)

---


## Sonstige Lernressourcen anbieten {: #what_is_offered_other}

Möchten Sie einzelne Videos oder Dokumente im Katalog anbieten, richten Sie dafür je einen Kurs mit nur einem Kursbaustein ein (z.B. Kursbaustein Video oder Kursbaustein Dokument). Achten Sie darauf, dass der Kurs beim Öffnen automatisch zum ersten Kursbaustein wechselt.

Das Angebot erstellen Sie dann wie für jeden anderen eigenständigen Kurs.

Passen Sie Metadaten und Beschreibung dieses Kurses an die enthaltene Lernressource an, damit im Katalog zum Beispiel "Video xy" als Angebot erscheint.


[zum Seitenanfang ^](#what_is_offered)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Angebotskonzepte >](index.de.md)<br>
[Angebote erstellen >](Offer_Create.de.md)<br>
[Katalog 2.0 - Angebote >](../../area_modules/catalog2.0_angebote.de.md)<br>
[Bezahlung und Kreditpunkte >](Offer_Payment.de.md)<br>
[Durchführungen: Mitglieder >](../../area_modules/Course_Planner_Implementations/Members.de.md)<br>
[Coaching - Personen >](../../area_modules/Coaching_People/index.de.md)<br>
[Coaching - Ausstehende Mitgliedschaften >](../../area_modules/Coaching_Pending_Memberships.de.md)<br>
[Stornierung >](Offer_Cancellation.de.md)<br>
[Gruppenmitglied werden >](../../groups/Group_Membership.de.md)<br>
[Gruppenadministration >](../../groups/Group_Administration/index.de.md)

**Weiterführend**<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../../personal_menu/Bookings.de.md)<br>
[Course Planner: Übersicht >](../../area_modules/Course_Planner/index.de.md)<br>
[Wie zeige ich meine Kurse im OpenOlat-Katalog? >](../../../manual_how-to/catalog/catalog.de.md)

[Zum Seitenanfang ^](#what_is_offered)
