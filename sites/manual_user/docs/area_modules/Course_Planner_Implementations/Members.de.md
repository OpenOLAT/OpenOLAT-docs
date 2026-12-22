# Durchführungen: Mitglieder [:octicons-tag-16:{ title="ab Release 20.3 (OO-8514)" }](https://track.frentix.com/issue/OO-8514){:target="_blank"} {: #tab_members}

An jeder Durchführung eines Produkts nehmen andere Teilnehmer:innen teil. Deshalb werden Teilnehmer:innen Mitglieder einer bestimmten Durchführung, nicht einzelner Kurse und nicht des Produkts. Sie bestimmen, ob sie Mitglieder der gesamten Durchführung oder nur eines Elements darunter werden, siehe [Tab Struktur](Structure.de.md#tab_structure).

Sie finden den Tab unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Mitglieder"`

Über der Mitgliederliste wählen Sie, welche Personen die Liste zeigt. "Aktiv" zeigt die heutigen Mitglieder, "Ausstehend" die Personen mit einer ausstehenden Mitgliedschaft und "Mitglieder-Historie" jede Änderung einer Mitgliedschaft mit Datum. "Nichtmitglieder" zeigt Personen, deren Mitgliedschaft in dieser Durchführung beendet ist, zum Beispiel weil sie entfernt wurden oder ihre Mitgliedschaft abgelehnt oder storniert wurde. Wer eine ausstehende Mitgliedschaft hat, steht nicht dort, sondern unter "Ausstehend".

Kann eine Person doch nicht teilnehmen, stornieren Sie ihre Buchung mit "Buchung stornieren" unter den 3 Punkten am Ende ihrer Zeile. Die Aktion erscheint, wenn die Person einen Buchungsauftrag hat, also nur in der Durchführung selbst, und wirkt unabhängig davon, ob das Angebot Teilnehmenden das Stornieren erlaubt, siehe [Angebotskonzepte: Buchung einer anderen Person stornieren](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation_management).

In der Mitgliederliste zeigt ein Notiz-Symbol in der Spalte "Teilnehmer:inkommentar", ob zur Buchung ein Kommentar der Teilnehmer:in vorliegt; auch der Spaltenkopf zeigt nur das Symbol. Ein Klick darauf öffnet den Kommentar. Dieselbe Angabe führt die Tabelle der Buchungsaufträge im Tab Katalog in der Spalte "Kommentar Teilnehmer:in" [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9484)" }](https://track.frentix.com/issue/OO-9484){:target="_blank"}.

![Ein Notiz-Symbol in der Mitgliederliste zeigt, bei welcher Teilnehmer:in ein Kommentar zur Buchung vorliegt](../assets/course_planner_implementations_tab_members_v2_de.png){ class="shadow lightbox" title="Tab Mitglieder · 2026.09.30" }

Wer die Buchung einer Person prüfen will, öffnet die Details ihrer Mitgliedschaft in der Mitgliederliste. Bei Teilnehmer:innen zeigen die Details ihre Buchungsaufträge, also ihre Buchungen über ein Angebot. Ist die Mitgliedschaft ausstehend und der Buchungsauftrag weder storniert noch ausgebucht, steht dort zudem der Button "Buchung stornieren". Beides erscheint nur, wenn Sie die Durchführung selbst geöffnet haben: Angebote gibt es nur für die ganze Durchführung, deshalb wird immer sie gebucht. Eine Mitgliedschaft in einem Element darunter weisen Sie dagegen selbst zu, ohne Buchungsauftrag. Haben Sie ein Element geöffnet, etwa ein Modul, wechseln Sie mit [Gehe zu…](index.de.md#navigation) zur Durchführung.

Hat die Person ein Angebot mit [Formularen für Buchungsaufträge](Catalog.de.md#booking_order_forms) gebucht, zeigt die Detailansicht unterhalb der Buchungsaufträge den Abschnitt "Formulare für Buchungsaufträge". Die Tabelle führt je Formular Titel, Kennzeichen, Schrittname, Buchungsauftrag, Status und Abgabedatum. Mit "Formular ansehen" öffnen Sie die Antworten, mit "Formular bearbeiten" korrigieren Sie sie, solange das Formular den Status "Offen" oder "Abgeschlossen" hat.

![Der Abschnitt Formulare für Buchungsaufträge unterhalb der Buchungsaufträge, mit zwei abgeschlossenen Formularen samt Schrittname, Buchungsauftrag und Abgabedatum](../assets/course_planner_implementations_member_details_forms_v1_de.png){ class="shadow lightbox" title="Detailansicht einer Mitgliedschaft im Tab Mitglieder · 2026.09.28" }

In der Mitgliederliste sehen Sie auch, unter welcher Nummer die Buchhaltung eine Person führt: in der Spalte "Benutzer:in Deb.-Nr.". Die Spalte steht zur Wahl, wenn Systemadministrator:innen die [Debitorennummer](../../../manual_admin/administration/Modules_Organisations.de.md#customer_number) im Modul Organisationen eingeschaltet haben. Sie ist standardmässig ausgeblendet, Sie blenden sie über "Spalten auswählen" ein. Ist für eine Person eine Debitorennummer erfasst, zeigen auch die Details ihrer Mitgliedschaft die Nummer, beschriftet mit "Debitorennummer Benutzer:in". Welche Nummer eine Spalte meint, beschreibt [Drei Debitorennummern](#customer_numbers). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}

!!! info "Mitgliederverwaltung im Course Planner"
    Weil Sie die Mitglieder im Course Planner in der Durchführung verwalten, gibt es in den Einstellungen der Kurse den Verwendungszweck "Verwendung im Course Planner":<br>
    `Kurs > Administration > Einstellungen > Tab Freigabe > Abschnitt Verwendung`

Ein Kurs mit diesem Verwendungszweck hat keine eigene Mitgliederverwaltung. Seine Mitglieder verwalten Sie ausschliesslich in der Durchführung im Course Planner.

## Drei Debitorennummern [:octicons-tag-16:{ title="ab Release 21.2 (OO-9877)" }](https://track.frentix.com/issue/OO-9877){:target="_blank"} {: #customer_numbers}

Ein Buchungsauftrag kann bis zu drei Debitorennummern tragen: die der Person, die der Rechnungsadresse und die der Organisation, zu der die Rechnungsadresse gehört. Damit Ihre Buchhaltung beim Erstellen der Rechnung die richtige Nummer übernimmt, sagt der Anfang jeder Beschriftung, welche Nummer in der Spalte steht: "Benutzer:in", "Rechnung" oder "Org."; "Deb.-Nr." steht kurz für Debitorennummer.

| Debitorennummer | in Tabellen | in der Rechnungsadresse | im Export |
|---|---|---|---|
| der Person | "Benutzer:in Deb.-Nr." | | "Debitorennummer Benutzer:in" |
| der Rechnungsadresse | "Rechnung Deb.-Nr." | erste Zeile "Deb.-Nr.:" | "Rechnung Deb.-Nr." |
| der Organisation, zu der die Rechnungsadresse gehört | "Org. Deb.-Nr." (nur im Schritt "Übersicht" beim [Hinzufügen](#add_members)) | | "Org. Deb.-Nr. (Rechnungsadresse)" |

Alle Spalten zur Debitorennummer stehen zur Wahl, wenn Systemadministrator:innen die [Debitorennummer](../../../manual_admin/administration/Modules_Organisations.de.md#customer_number) im Modul Organisationen eingeschaltet haben. Sie sind standardmässig ausgeblendet, Sie blenden sie über "Spalten auswählen" ein. Die Nummer der Rechnungsadresse und die der Organisation gibt es nur bei Buchungen mit der Angebotsart Rechnung, denn nur dort hat ein Buchungsauftrag eine Rechnungsadresse. Steht "Benutzer:in Deb.-Nr." in einer Tabelle nicht zur Wahl, fehlt das Attribut Debitorennummer im Verwendungskontext dieser Tabelle, siehe [Benutzer:innen-Attribute: Verwendungskontexte](../../../manual_admin/administration/Customizing_User_Properties.de.md#user_properties_context_edit). Den Export erhalten Sie mit "Buchungsaufträge herunterladen" im [Tab Katalog](Catalog.de.md#tab_catalog_booking_orders) oder als [Report Buchungsaufträge](../Reports_BookingOrders.de.md).

In den Details einer Mitgliedschaft führt die Tabelle der Buchungsaufträge die Spalten "Rechnungsadresse" und "Rechnung Deb.-Nr.". Beide sind ausgeblendet und stehen zur Wahl, wenn die Angebotsart Rechnung in der System-Administration verfügbar ist.

## Mitglieder hinzufügen {: #add_members}

Um Teilnehmer:innen zu einer Durchführung als Mitglieder hinzuzufügen, verwenden Sie:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Mitglieder > Button "Teilnehmer:innen hinzufügen"`

![Der Button Teilnehmer:innen hinzufügen rechts über der Mitgliederliste, mit dem der Assistent zur Aufnahme startet](../assets/course_planner_implementations_add_member_v2_de.png){ class="shadow lightbox" title="Tab Mitglieder einer Durchführung · 2026.10.02" }

Der Assistent führt durch die Schritte "Benutzersuche", "Buchungsauftrag", "Mitgliedschaft", "Übersicht" und "Benachrichtigung". Den Schritt "Buchungsauftrag" gibt es nur, wenn die Durchführung Angebote hat.

Im Schritt "Buchungsauftrag" wählen Sie das Angebot, über das die Teilnehmer:innen aufgenommen werden. Hat das Angebot die Angebotsart Rechnung, legt der Schritt auch die Rechnungsadresse fest:

- Gehören alle ausgewählten Personen denselben Organisationen an, zeigt der Schritt das Feld "Rechnungsadresse". Gibt es für diese Organisationen genau eine Rechnungsadresse, ist sie schon eingetragen. Mit "Rechnungsadresse auswählen" wählen Sie eine Adresse oder wechseln sie. Ist für die Adresse eine Debitorennummer erfasst, steht sie unter dem Identifikator der Adresse als erste Zeile mit "Deb.-Nr.:".
- Gehören die Personen unterschiedlichen Organisationen an, setzt OpenOlat die Rechnungsadresse für jede Person automatisch. Sie passen sie bei Bedarf im Schritt "Übersicht" an.

![Schritt Buchungsauftrag mit dem gewählten Angebot Rechnung, darunter das Feld Rechnungsadresse mit der Debitorennummer als erster Adresszeile und dem Button Rechnungsadresse auswählen](../assets/course_planner_implementations_add_member_billing_address_v1_de.png){ class="shadow lightbox" title="Schritt Buchungsauftrag im Assistenten Teilnehmer:innen hinzufügen · 2026.12.15" }

Verwendet das Angebot Formulare, folgt für jedes Formular ein eigener Schritt, beschriftet mit seinem Schrittnamen. Diese Schritte liegen zwischen den Schritten "Buchungsauftrag" und "Mitgliedschaft" und erscheinen, sobald Sie den Schritt "Buchungsauftrag" mit "Weiter" verlassen. Sie füllen die Formulare einmal aus, OpenOlat speichert die Antworten für jede ausgewählte Person an deren eigenem Buchungsauftrag. Die Option "Ohne Buchungsauftrag" erscheint nur, wenn die Durchführung im Tab Katalog auf [Ohne Buchungsauftrag zulässig](Catalog.de.md#tab_catalog_settings) steht. Mit dieser Option entsteht kein Buchungsauftrag, und es folgen keine Schritte für Formulare.

![Zwei Schritte für Formulare zwischen den Schritten Buchungsauftrag und Mitgliedschaft](../assets/course_planner_implementations_add_member_forms_v1_de.png){ class="shadow lightbox" title="Schritt eines Formulars im Assistenten Teilnehmer:innen hinzufügen · 2026.10.02" }

Im Schritt "Übersicht" prüfen Sie vor dem Abschluss, ob jede Person über die richtige Rechnungsadresse gebucht wird. Bei einem Angebot mit der Angebotsart Rechnung zeigt die Tabelle die Spalten "Organisationen" und "Rechnungsadresse". Gehört die gewählte Rechnungsadresse zu einer Organisation, zeigt "Organisationen" nur diese Organisation. Bei einer persönlichen Rechnungsadresse oder ohne Rechnungsadresse zeigt die Spalte alle Organisationen der Person, und "Org. Deb.-Nr." bleibt leer. Ist die Debitorennummer eingeschaltet, blenden Sie über "Spalten auswählen" zusätzlich "Benutzer:in Deb.-Nr.", "Org. Deb.-Nr." und "Rechnung Deb.-Nr." ein, siehe [Drei Debitorennummern](#customer_numbers).

## Einladung und Mitgliedschaftsanfragen [:octicons-tag-16:{ title="ab Release 20.3 (OO-9156)" }](https://track.frentix.com/issue/OO-9156){:target="_blank"} {: #invitation_flow}

Wenn Teilnehmer:innen einer Durchführung zugewiesen werden, erhalten sie je nach Kontext eine Systembenachrichtigung per E-Mail:

- **Kurs**: Benachrichtigung mit Link in den Kursbereich
- **Produkt**: Benachrichtigung mit Link in den Kursbereich
- **Gruppe**: Benachrichtigung mit Link in den Gruppenbereich

Im Kursbereich, im Gruppenbereich sowie direkt auf der Infoseite des Kurses oder der Durchführung erscheint die Hinweisbox "Anfragen zur Mitgliedschaft akzeptieren". Teilnehmer:innen können die Anfrage dort annehmen oder ablehnen. Eine Annahme ist an allen drei Stellen gleichermassen möglich. Mit "Später" schliessen sie die Hinweisbox, ohne zu entscheiden.

![Die Hinweisbox Anfragen zur Mitgliedschaft akzeptieren mit den Aktionen Details, Akzeptieren und Ablehnen](../assets/course_planner_implementations_accept_membership_v1_de.png){ class="shadow lightbox" title="Kursbereich einer eingeladenen Person" }

!!! info "Wichtig"

    Ob eine Bestätigung durch die eingeladenen Personen erforderlich ist, hängt von der Konfiguration der Reservierungspflicht ab. Details dazu finden Sie im Abschnitt zur Bestätigung der Mitgliedschaft weiter unten.

Für Systemadministrator:innen: [Systemweite Konfiguration der Einladung >](../../../manual_admin/administration/Modules_Groups.de.md#accept_membership)

## Bestätigung der Mitgliedschaft {: #confirm_membership}

Sollen Linienvorgesetzte oder Ausbildungsverantwortliche über eine Teilnahme entscheiden, braucht es eine Buchung über ein Angebot. Wählen Sie im [Angebot](../catalog2.0_angebote.de.md) der Durchführung unter "Mitgliedschaft" die Option "Mit Bestätigung". Wer über dieses Angebot gebucht wird, erhält eine ausstehende Mitgliedschaft. Linienvorgesetzte und Ausbildungsverantwortliche mit den nötigen Rechten akzeptieren sie im Coaching oder lehnen sie ab, siehe [Ausstehende Mitgliedschaften genehmigen](../Coaching_Pending_Memberships.de.md#linemanager_educationmanager_confirm_membership). Bei Bezahlung mit PayPal gibt es diese Option nicht: Dort ist die Buchung mit der Zahlung sofort abgeschlossen.

Fügen Sie Teilnehmer:innen selbst hinzu, gilt dasselbe, wenn Sie im Assistenten im Schritt "Buchungsauftrag" ein solches Angebot wählen. Der Schritt "Mitgliedschaft" bietet dann keine eigene Wahl zur Bestätigung.

Wählen Sie im Schritt "Buchungsauftrag" die Option "Ohne Buchungsauftrag", entscheiden Sie im Schritt "Mitgliedschaft" zwischen "Standard" und "Mit Bestätigung". Mit "Standard" ist die Mitgliedschaft sofort aktiv. Mit "Mit Bestätigung" legen Sie unter "Bestätigung durch" fest, ob "Administrative Rollen" oder die "Teilnehmer:in" selbst bestätigt, und unter "Bestätigung bis" das Datum, bis zu dem die Bestätigung erfolgen muss. Eine so entstandene ausstehende Mitgliedschaft hat keinen Buchungsauftrag. Sie erscheint deshalb nicht im Coaching, und Linienvorgesetzte oder Ausbildungsverantwortliche können sie dort nicht bestätigen.

![Die Wahl zwischen Standard und Mit Bestätigung, dazu Bestätigung durch administrative Rollen und das Feld Bestätigung bis](../assets/course_planner_implementations_confirm_member_v1_de.png){ class="shadow lightbox" title="Schritt Mitgliedschaft des Assistenten Teilnehmer:innen hinzufügen" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Durchführungen: Struktur >](Structure.de.md)<br>
[Stornierung >](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md)<br>
[Course Planner: Durchführungen >](index.de.md)<br>
[Durchführungen: Katalog >](Catalog.de.md)<br>
[Modul Organisationen (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Customizing: Benutzer:innen-Attribute (Administrationshandbuch) >](../../../manual_admin/administration/Customizing_User_Properties.de.md)<br>
[Reports: Buchungsaufträge >](../Reports_BookingOrders.de.md)<br>
[Modul Gruppen (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Groups.de.md)<br>
[Katalog 2.0 - Angebote >](../catalog2.0_angebote.de.md)<br>
[Coaching - Ausstehende Mitgliedschaften >](../Coaching_Pending_Memberships.de.md)

[Zum Seitenanfang ^](#tab_members)
