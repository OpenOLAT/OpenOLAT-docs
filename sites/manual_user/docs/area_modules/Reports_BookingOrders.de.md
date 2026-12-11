# Reports: Buchungsaufträge {: #booking_orders_report}

Wollen Sie Buchungen auswerten oder an Ihre Rechnungsstellung übergeben, erzeugen Sie im Course Planner den Report Buchungsaufträge als Excel-Datei, siehe [Course Planner: Reports](Course_Planner_Reports/index.de.md). Er enthält die Buchungsaufträge, die über Angebote von Durchführungen entstanden sind, und führt je Buchungsauftrag die folgenden Spalten. Die drei Spalten zur Debitorennummer enthält er nur, wenn die [Debitorennummer](../../manual_admin/administration/Modules_Organisations.de.md#customer_number) im Modul Organisationen eingeschaltet ist. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736)

Die Spalten zu Kursfortschritt und Absenzen enthält der Report nur, wenn Systemadministrator:innen im Modul Course Planner im Tab "Kursplaner:in" das zugehörige Recht gewählt haben, siehe [Modul Course Planner: Rechte](../../manual_admin/administration/Modules_Course_Planner.de.md#user_overview). Die Spalte "Voraussetzung" nennt das Recht oder die Einstellung, ohne die eine Spalte fehlt.

| Attribut                    | Quelle                 | Beschreibung                                                             | Voraussetzung                                                            |
|-----------------------------|------------------------|--------------------------------------------------------------------------|--------------------------------------------------------------------------|
| Benutzerdaten               | Person                 | Gemäss Konfiguration in der System-Administration unter `Administration > Customizing > Benutzer:innen-Attribute` |                                                                          |
| Debitorennummer             | Person                 | Debitorennummer der Person                                               | Debitorennummer eingeschaltet                                            |
| Mitgliedschaftsstatus       | Person                 | Status in Durchführung oder Kurs (eigenständig)                          |                                                                          |
| Produkt	                  | Produkt                | Titel des Produkts                                                       |                                                                          |
| Kennzeichen                 | Produkt                | Kennzeichen des Produkts                                                 |                                                                          |
| Org ID (Produkt)            | Produkt                | Organisationsidentifikator des Produkts                                   |                                                                          |
| Org name (Produkt)          | Produkt                | Organisationsname des Produkts                                           |                                                                          |
| Durchführung                | Durchführung           | Titel der Durchführung                                                   |                                                                          |
| Kennzeichen                 | Durchführung           | Kennzeichen der Durchführung                                             |                                                                          |
| Durchführungstyp            | Durchführung           | Elementtyp der Durchführung                                              |                                                                          |
| Durchführungsstatus         | Durchführung           | Status der Durchführung                                                  |                                                                          |
| Durchführungsformat	      | Durchführung           | Durchführungsformat der Durchführung                                     |                                                                          |
| Durchführung von            | Durchführung           | Beginn des Durchführungszeitraums der Durchführung                       |                                                                          |
| Durchführung bis            | Durchführung           | Ende des Durchführungszeitraums der Durchführung                         |                                                                          |
| Durchführungsort	          | Durchführung           | Ort der Durchführung                                                     |                                                                          |
| Buchungsnummer	          | Buchungsauftrag        | Nummer des Buchungsauftrags                                              |                                                                          |
| Buchungsstatus	          | Buchungsauftrag        | Status des Buchungsauftrags, mit denselben Wörtern wie in den Listen der Buchungsaufträge, siehe [Angebotsarten: Status der Buchungsaufträge](../learningresources/Offer_Types.de.md#order_status) |                                                                          |
| Angebot	                  | Buchungsauftrag        | Label des gebuchten Angebots                                              |                                                                          |
| Angebotstyp	              | Buchungsauftrag        | Angebotsart des gebuchten Angebots, zum Beispiel "Rechnung"              |                                                                          |
| Kostenstelle	              | Buchungsauftrag        | Kostenstelle des gebuchten Angebots, verwaltet im [Bezahlungsmodul Rechnung](../../manual_admin/administration/Payment_Invoice.de.md) |                                                                          |
| Konto	                      | Buchungsauftrag        | Konto der Kostenstelle des gebuchten Angebots                            |                                                                          |
| PO Nummer	                  | Buchungsauftrag        | Eingegebene PO Nummer beim Buchungsprozess                               |                                                                          |
| Kommentar zur Bestellung    | Buchungsauftrag        | Eingegebener Kommentar beim Buchungsprozess                              |                                                                          |
| Auftragsdatum               | Buchungsauftrag        | Datum der Buchung                                                        |                                                                          |
| Preis	                      | Buchungsauftrag        | Preis beim Zeitpunkt der Buchung                                         |                                                                          |
| Stornogebühr	              | Buchungsauftrag        | Stornogebühr beim Zeitpunkt der Buchung                                  |                                                                          |
| Rechnungsadresse            | Rechnungsadresse       | Identifikator der Rechnungsadresse                                       |                                                                          |
| Debitorennummer Rechnungsadresse | Rechnungsadresse       | Debitorennummer der Rechnungsadresse                                     | Debitorennummer eingeschaltet                                            |
| Name / Firma                | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Zusatz / Abteilung          | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Adresszeile 1               | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Adresszeile 2               | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Adresszeile 3               | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Adresszeile 4               | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Postfach                    | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Region                      | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| PLZ                         | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Ort                         | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Land                        | Rechnungsadresse       | Rechnungsadresse                                                         |                                                                          |
| Org ID (Rechnungsadresse)   | Rechnungsadresse       | Organisationsidentifikator der Rechnungsadresse                           |                                                                          |
| Org name (Rechnungsadresse) | Rechnungsadresse       | Organisationsname der Rechnungsadresse                                   |                                                                          |
| Debitorennummer Organisation | Rechnungsadresse       | Debitorennummer der Organisation, zu der die Rechnungsadresse gehört     | Debitorennummer eingeschaltet                                            |
| Punkte                      | Kursfortschritt/Status | Punktetotal der Durchführung / des Kurses (eigenständig)                 | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Erfolgsstatus               | Kursfortschritt/Status | Kumulierter Status der Durchführung oder des Kurses (eigenständig)      | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Bestanden                   | Kursfortschritt/Status | Anzahl Kurse der Durchführung mit "Bestanden"                            | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Nicht bestanden             | Kursfortschritt/Status | Anzahl Kurse der Durchführung mit "Nicht bestanden"                      | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Keine Angabe                | Kursfortschritt/Status | Anzahl Kurse der Durchführung ohne Bewertung "Bestanden" oder "Nicht bestanden" | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Fortschritt                 | Kursfortschritt/Status | Kumulierter Fortschritt der Durchführung oder des Kurses (eigenständig) | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Zertifikat                  | Kursfortschritt/Status | Anzahl Zertifikate                                                       | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Gültigkeit Zertifikat       | Kursfortschritt/Status | Nächstes Ablaufdatum eines Zertifikates                                  | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Erster Besuch               | Kursfortschritt/Status | Datum des allerersten Besuchs in einem Kurs                              | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Letzter Besuch              | Kursfortschritt/Status | Datum des allerletzten Besuchs in einem Kurs                             | :material-checkbox-marked-outline: "Kursfortschritt und Status anzeigen" |
| Einheiten                   | Absenz                 | Anzahl Einheiten                                                         | :material-checkbox-marked-outline: "Termine und Absenzen anzeigen"       |
| Anwesend                    | Absenz                 | Anzahl "Anwesend"                                                        | :material-checkbox-marked-outline: "Termine und Absenzen anzeigen"       |
| Unentschuldigt              | Absenz                 | Anzahl "Unentschuldigt"                                                  | :material-checkbox-marked-outline: "Termine und Absenzen anzeigen"       |
| Entschuldigt                | Absenz                 | Anzahl "Entschuldigt"                                                    | :material-checkbox-marked-outline: "Termine und Absenzen anzeigen"       |
| Dispensiert                 | Absenz                 | Anzahl "Dispensiert"                                                     | :material-checkbox-marked-outline: "Termine und Absenzen anzeigen"       |


## Weiterführende Informationen {: #further_information}

[Course Planner: Reports >](Course_Planner_Reports/index.de.md)<br>
[Modul Organisationen >](../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Angebotsarten >](../learningresources/Offer_Types.de.md)<br>
[Bezahlungsmodule: Rechnung >](../../manual_admin/administration/Payment_Invoice.de.md)<br>
[Course Planner: Durchführungen >](Course_Planner_Implementations/index.de.md)

[Zum Seitenanfang ^](#booking_orders_report)
