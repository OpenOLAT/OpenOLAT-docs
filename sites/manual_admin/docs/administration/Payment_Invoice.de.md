# Bezahlungsmodule: Rechnung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210){:target="_blank"} {: #invoice}

Verkaufen Sie Durchführungen im Course Planner gegen Rechnung, buchen Interessierte im Katalog und bezahlen später. OpenOlat sammelt beim Buchen die Angaben, die Ihre Buchhaltung für die Rechnung braucht, etwa Rechnungsadresse und Preis. Mit der Excel-Datei der Buchungsaufträge übergeben Sie diese Angaben an das Programm, in dem Ihre Buchhaltung die Rechnungen schreibt.

OpenOlat selbst erstellt keine Rechnungen. Entsprechend lassen sich auch Mahnungen in OpenOlat weder erstellen noch verwalten.

Das Bezahlungsmodul finden Sie in der System-Administration unter:<br>
`Administration > Bezahlungsmodule > Rechnung`

Der Menüpunkt hat die Tabs "Konfiguration", mit dem Abschnitt "Defaults" für die Stornogebühr (dort "Annullierungsgebühr"), und "Kostenstellen". Eingeschaltet wird die Rechnung in der [Zugangskontrolle](Core_functions/index.de.md#access_control) der Core-Konfiguration: Ist dort unter "Verfügbare Angebotsart" die Angebotsart "Rechnung" gewählt, steht sie in den Angeboten von Durchführungen zur Wahl.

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

Ist die [Debitorennummer](Modules_Organisations.de.md#customer_number) im Modul Organisationen eingeschaltet, enthält die Excel-Datei drei Debitorennummern: die der Person, die der Rechnungsadresse und die der Organisation, zu der die Rechnungsadresse gehört. So ordnet Ihre Buchhaltung jede Buchung direkt dem richtigen Konto zu. Die Datei hat dieselben Spalten wie der Report Buchungsaufträge; alle Spalten beschreibt die Seite [Reports: Buchungsaufträge](../../manual_user/area_modules/Reports_BookingOrders.de.md). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"}

[Zum Seitenanfang ^](#invoice)

---


## Weiterführende Informationen {: #further_information}

[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Modul Organisationen >](Modules_Organisations.de.md)<br>
[Angebotsarten >](../../manual_user/learningresources/Offer_Types.de.md)<br>
[Durchführungen: Katalog >](../../manual_user/area_modules/Course_Planner_Implementations/Catalog.de.md)<br>
[Reports: Buchungsaufträge >](../../manual_user/area_modules/Reports_BookingOrders.de.md)

[Zum Seitenanfang ^](#invoice)