# Bezahlungsmodule: Rechnung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210){:target="_blank"} {: #invoice}

Verkaufen Sie [Durchführungen](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md) im Course Planner gegen Rechnung, buchen Interessierte im Katalog und bezahlen später. OpenOlat sammelt beim Buchen die Angaben, die Ihre Buchhaltung für die Rechnung braucht, etwa Rechnungsadresse und Preis. Mit der Excel-Datei der Buchungsaufträge übergeben Sie diese Angaben an das Programm, in dem Ihre Buchhaltung die Rechnungen schreibt.

Rechnungen und Mahnungen erstellen Sie im Programm Ihrer Buchhaltung.

Das Bezahlungsmodul finden Sie in der System-Administration unter:<br>
`Administration > Bezahlungsmodule > Rechnung`

Eingeschaltet wird die Rechnung in der [Zugangskontrolle](Core_functions/index.de.md#access_control) der Core-Konfiguration: Ist dort unter "Verfügbare Angebotsart" die Angebotsart "Rechnung" gewählt, steht sie in den Angeboten von Durchführungen zur Wahl.

Öffnen Sie den Menüpunkt "Rechnung", stehen über der Ansicht zwei Schaltflächen nebeneinander, die Segmente "Konfiguration" und "Kostenstellen". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Im Segment [Konfiguration](#tab_configuration) legen Sie fest, mit welchen Stornierungsbedingungen neue Angebote starten. Im Segment [Kostenstellen](#tab_cost_centers) verwalten Sie die Kostenstellen, die den Angeboten zugeordnet werden.

---


## Konfiguration {: #tab_configuration}

!!! info "frentix-Kund:innen"

    Welche Währungen für Rechnungen zur Wahl stehen und welche ein neues Angebot vorschlägt, ist Teil der Serverkonfiguration und gilt nach einer Änderung erst ab dem nächsten Neustart. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Im Segment "Konfiguration" legen Sie einmal fest, mit welcher Frist und welcher Gebühr neue Angebote mit der Angebotsart "Rechnung" starten. Wer ein Angebot anlegt, findet diese Werte dann schon ausgefüllt.

Der Abschnitt "Defaults" enthält die Vorgaben:

* **Kostenlos stornierbar bis (Tage vor Start):** Eine ganze Zahl ab 1, gezählt vor dem Beginndatum der Durchführung. OpenOlat füllt damit im neuen Angebot die Frist "Kostenlos stornierbar bis … Tage vor Start" aus. Das Angebot zeigt die Frist, sobald dort "Mit Gebühr" gewählt ist.
* **Stornogebühr (CHF) und weitere Währungen:** Für jede Währung, die für Rechnungen zur Wahl steht, gibt es ein eigenes Feld, etwa "Stornogebühr (EUR)" (früher "Annullierungsgebühr (EUR)"). Standardmässig sind das 22 Währungen von AUD bis USD, und ein neues Angebot schlägt CHF vor. Steht für die vorgeschlagene Währung ein Betrag, ist im neuen Angebot "Mit Gebühr" mit diesem Betrag ausgewählt, sonst "Kostenlos". Wechselt jemand im Angebot die Währung, setzt OpenOlat die Vorgabe der neuen Währung ein, sofern die Stornogebühr dort noch der bisherigen Vorgabe entspricht.

Die Vorgaben gelten für neu angelegte Angebote. Kopieren Sie eine Durchführung mit ihren Angeboten, übernehmen die kopierten Angebote Frist, Gebühr und Kostenstelle des Originals. Wie Frist und Gebühr im Angebot wirken, beschreibt [Stornierungsbedingungen bei Rechnung](../../manual_user/basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_invoice_cancellation).

Im Abschnitt "Zusätzliche rechnungsbezogene Einstellungen" führt bei "Mehrwertsteuer" der Link "Bezahlungsmodule" zu den Angaben zur Mehrwertsteuer, die für alle Bezahlungsmodule gelten, siehe [Bezahlungsmodule: Mehrwertsteuer](Payment_modules/index.de.md#payment_VAT).

[Zum Seitenanfang ^](#invoice)

---


## Kostenstellen {: #tab_cost_centers}

Eine Kostenstelle ist die Stelle im Rechnungswesen Ihrer Organisation, der Ihre Buchhaltung eine Buchung zuordnet. Ordnen Sie einem Angebot "Rechnung" eine Kostenstelle zu, erkennt Ihre Buchhaltung an jedem Buchungsauftrag, welcher Stelle sie die Einnahme zuordnet. Name und Konto der Kostenstelle stehen in den Listen der Buchungsaufträge (Spalten "Kostenstelle" und "Konto", standardmässig ausgeblendet, einblenden über die Tabelleneinstellungen mit dem Zahnrad), in der Excel-Datei der Buchungsaufträge und im [Report Buchungsaufträge](../../manual_user/area_modules/Reports_BookingOrders.de.md).

Die Liste im Segment "Kostenstellen" zeigt die Spalten "Name", "Konto", "Aktiviert" (Häkchen) und "Anzahl Angebote". Wer zusätzlich die Rolle Administrator:in hat, kann in den Tabelleneinstellungen auch die Spalte "ID" einblenden.

![Liste der Kostenstellen mit Konto, Häkchen Aktiviert und Anzahl Angebote, das Menü der Zeile mit Bearbeiten, Deaktivieren und Löschen](assets/payment_invoice_cost_centers_v1_de.png){ class="shadow lightbox" title="Segment Kostenstellen im Bezahlungsmodul Rechnung · 2026.12.15" }

Mit "Erstellen" öffnen Sie den Dialog "Kostenstelle bearbeiten", denselben Dialog wie beim Bearbeiten. Füllen Sie die Felder aus und klicken Sie auf "Speichern":

* **Name:** Pflichtfeld. Unter diesem Namen steht die Kostenstelle in der Auswahl im Angebot und in den Buchungsaufträgen.
* **Konto:** Optional, etwa die Kontonummer Ihrer Buchhaltung.
* **Aktiviert:** Schalter mit "Ein" und "Aus", standardmässig auf "Ein". Wirksam ist er nur beim Erstellen. Beim Bearbeiten zeigt der Dialog ihn ausgegraut; den Zustand wechseln Sie dann über das Menü der Zeile.

Das Menü der Zeile enthält "Bearbeiten", "Deaktivieren" oder "Aktivieren" und "Löschen":

* **Deaktivieren:** Die Kostenstelle ist für neue Zuordnungen gesperrt. Angebote, die sie schon tragen, behalten sie; die Auswahl im Angebot zeigt dann ihren Namen mit dem Zusatz "(deaktiviert)". Hat die Kostenstelle Angebote, fragt der Dialog "Kostenstelle deaktivieren" mit der Zahl der Angebote nach.
* **Löschen:** Erscheint nur, wenn "Anzahl Angebote" 0 ist. Der Dialog "Kostenstelle löschen" weist darauf hin, dass sich das Löschen nicht rückgängig machen lässt.

!!! info "Wichtig"

    Buchungsaufträge, Listen, Excel-Datei und Reports lesen Name und Konto erst beim Anzeigen oder Herunterladen aus der Kostenstelle des Angebots. Ändern Sie Name oder Konto einer Kostenstelle oder die Kostenstelle eines Angebots, zeigen auch frühere Buchungsaufträge dieses Angebots den neuen Wert. Sollen frühere Buchungen ihre Angaben behalten, lassen Sie die bisherigen Angebote bei ihrer Kostenstelle: Erstellen Sie für neue Angebote eine neue Kostenstelle und deaktivieren Sie die alte.

Die Kostenstelle ordnen Sie im Angebot "Rechnung" einer Durchführung im Feld "Kostenstelle" zu:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote`<br>
Das Feld erscheint, sobald mindestens eine Kostenstelle aktiviert ist. Mehr dazu unter [Stornierung: Stornierungsbedingungen bei Rechnung](../../manual_user/basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_invoice_cancellation).

[Zum Seitenanfang ^](#invoice)

---


## Buchungsauftrag mit Rechnung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8211)" }](https://track.frentix.com/issue/OO-8211){:target="_blank"} {: #booking_order_with_invoice}

Buchungsaufträge mit Rechnung entstehen nur über Angebote einer Durchführung im Course Planner. Wer im Course Planner die Durchführung verwaltet, hinterlegt dafür ein Angebot mit der Angebotsart "Rechnung"; welche Rollen das sind, beschreibt [Rollen und Rechte im Course Planner](../../manual_user/area_modules/Course_Planner/index.de.md#roles_rights). Im Katalog sehen Interessierte das Angebot mit seinem Preis und buchen es dort. Wer noch nicht angemeldet ist, meldet sich beim Buchen an oder registriert sich. Den Ablauf der Buchung beschreibt [Katalog 2.0 - Angebote](../../manual_user/area_modules/catalog2.0_angebote.de.md#offer_booking).

Beim Buchen öffnen die Interessierten mit "Rechnungsadresse auswählen" die Auswahl der Rechnungsadresse. Unter "Organisationsadressen" stehen die Adressen ihrer Organisationen, unter "Persönliche Adressen" ihre eigenen. Mit "Neue persönliche Adresse hinzufügen" erfassen sie eine weitere eigene Adresse. Fehlt die passende Adresse der Organisation, geben sie diese mit "Andere Organisationsadresse" von Hand ein. OpenOlat speichert sie als Adressvorschlag, nicht als Adresse der Organisation: In den Buchungsaufträgen der Durchführung zeigt der Tab "Adressvorschlag" diese Aufträge, und mit "Rechnungsadresse ändern" ersetzt die Verwaltung der Durchführung den Vorschlag durch eine hinterlegte Adresse der Organisation. Die Adressen der Organisationen pflegen Systemadministrator:innen im [Modul Organisationen](Modules_Organisations.de.md). Den Bereich "Organisationsadressen" mit "Andere Organisationsadresse" zeigt OpenOlat nur bei eingeschaltetem Modul Organisationen.

Ausserdem geben die Interessierten bei Bedarf eine "Bestellnummer (PO-Nummer)" und einen "Kommentar" an und schliessen mit "Kostenpflichtig buchen" ab. OpenOlat legt dabei einen Buchungsauftrag mit einer Buchungsnummer an, und die Person wird Mitglied der Durchführung, bei einem Angebot "Mit Bestätigung" erst nach der Bestätigung.

Der Buchungsauftrag steht danach auf "Offen". Nach dem Zahlungseingang setzt ihn, wer im Course Planner die Durchführung verwaltet, mit «Auf "Bezahlt" setzen» auf "Bezahlt". Eine Forderung, die nicht mehr eingefordert wird, schreibt diese Person mit "Buchungsauftrag ausbuchen" ab. Der Auftrag steht dann auf "Ausgebucht", was hier abgeschrieben heisst, nicht dass keine Plätze mehr frei sind. Die Mitgliedschaft der Person bleibt dabei bestehen. Was die Status bedeuten, beschreibt [Angebotsarten: Status der Buchungsaufträge](../../manual_user/learningresources/Offer_Types.de.md#order_status).

Die Buchungen gelten der Durchführung, nicht einem Kurs. Den zugehörigen OpenOlat-Kurs können Sie deshalb auch erst erstellen, wenn feststeht, dass die Durchführung stattfindet.

Die Buchungsaufträge einer Durchführung stehen im Course Planner unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Buchungsaufträge`

Mit "Buchungsaufträge herunterladen" laden Sie sie als Excel-Datei herunter. Die Liste und ihre Aktionen beschreibt [Course Planner: Durchführungen](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.de.md#tab_catalog_booking_orders).

Ist die [Debitorennummer](Modules_Organisations.de.md#customer_number) im Modul Organisationen eingeschaltet, enthält die Excel-Datei drei Debitorennummern: die der Person, die der Rechnungsadresse und die der Organisation, zu der die Rechnungsadresse gehört. So ordnet Ihre Buchhaltung jede Buchung direkt dem richtigen Konto zu. Alle Spalten der Datei beschreibt die Seite [Reports: Buchungsaufträge](../../manual_user/area_modules/Reports_BookingOrders.de.md#columns). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}

[Zum Seitenanfang ^](#invoice)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)<br>
[Stornierung >](../../manual_user/basic_concepts/Offer_Concepts/Offer_Cancellation.de.md)<br>
[Bezahlungsmodule: Übersicht >](Payment_modules/index.de.md)<br>
[Reports: Buchungsaufträge >](../../manual_user/area_modules/Reports_BookingOrders.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Modul Organisationen >](Modules_Organisations.de.md)<br>
[Angebotsarten >](../../manual_user/learningresources/Offer_Types.de.md)<br>
[Durchführungen: Katalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.de.md)

**Weiterführend**<br>
[PayPal Konfiguration >](Payment_PayPal.de.md)<br>
[Bezahlung und Kreditpunkte >](../../manual_user/basic_concepts/Offer_Concepts/Offer_Payment.de.md)<br>
[Angebotskonzepte >](../../manual_user/basic_concepts/Offer_Concepts/index.de.md)

[Zum Seitenanfang ^](#invoice)