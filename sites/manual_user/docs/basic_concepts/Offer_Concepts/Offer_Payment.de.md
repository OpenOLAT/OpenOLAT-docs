# Bezahlung und Kreditpunkte {: #offer_payment}

Soll ein Angebot etwas kosten, buchen Benutzer:innen es mit PayPal oder, bei Durchführungen im Course Planner, per Rechnung. Diese Seite zeigt, welches Bezahlungsmodul dafür eingerichtet sein muss und wer ein kostenpflichtiges Angebot erstellt. Dazu erklärt sie, dass die Kreditpunkte im Katalog kein Zahlungsmittel sind. Was ein Angebot ist, erklärt die Übersicht [Angebotskonzepte](index.de.md).


## Angebote mit Bezahlung {: #offer_payed}

### PayPal [:octicons-tag-16:{ title="ab Release 14.1 (OO-4203)" }](https://track.frentix.com/issue/OO-4203){:target="_blank"} {: #offer_payed_paypal}

Mit dem Bezahlungsmodul PayPal bieten Autor:innen Lerninhalte gegen Bezahlung an. Systemadministrator:innen richten das Modul vorher in der System-Administration unter `Administration > Bezahlungsmodule > PayPal` ein und schalten es ein.

Ist das Bezahlungsmodul PayPal eingerichtet und eingeschaltet, steht die Angebotsart "PayPal Checkout" beim Erstellen eines Angebots zur Verfügung: für Kurse unter `Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Angebot" > Button "Angebot hinzufügen"`, für Durchführungen im Course Planner und für Gruppen in der [Gruppenadministration](../../groups/Group_Administration/index.de.md#booking).

Ein Angebot "PayPal Checkout" erstellen nur Personen mit der Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in. Besitzer:innen eines Kurses und Kursplaner:innen ohne eine dieser drei Rollen sehen unter "Angebot hinzufügen" die übrigen Angebotsarten. Die Rolle Administrator:in ist nicht dieselbe wie die Rolle Systemadministrator:in, die das Bezahlungsmodul einrichtet, siehe [Rollen und Rechte](../Roles/index.de.md).

[Einrichtung des Bezahlungsmoduls PayPal (Administrationshandbuch) >](../../../manual_admin/administration/Payment_PayPal.de.md)


### Rechnung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210){:target="_blank"} {: #offer_payed_invoice}

Die Bezahlung per Rechnung gibt es nur bei Durchführungen im Course Planner.

Bei einem Angebot mit Rechnung ist

* die Mitgliedschaft sofort aktiv oder
* die Mitgliedschaft ist zunächst ausstehend, bis sie jemand akzeptiert. Wer das tut, steht unter [Durchführungen anbieten](Offer_Objects.de.md#what_is_offered_implementations).


![Bei der Mitgliedschaft wählen Sie "Standard", dann ist die Mitgliedschaft sofort aktiv, oder "Mit Bestätigung", dann bleibt sie ausstehend, bis sie jemand akzeptiert](../assets/offer_concepts_invoice_membership_v2_de.png){ class="shadow lightbox" title="Abschnitt Mitgliedschaft im Dialog Rechnung einer Durchführung · 2026.11.09" }


!!! tip "Tipp"

    Die Buchungsaufträge sind je Durchführung gesammelt:<br>
    `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Buchungsaufträge`<br>
    Die Tabs einer Durchführung erscheinen erst, wenn Sie diese in der Tabelle geöffnet haben. Dort exportieren Sie die Buchungsaufträge als Excel-Datei, etwa für die Rechnungserstellung in einem anderen Programm.


[Einrichtung des Bezahlungsmoduls Rechnung (Administrationshandbuch) >](../../../manual_admin/administration/Payment_Invoice.de.md)

[zum Seitenanfang ^](#offer_payment)

---


## Kreditpunkte im Katalog [:octicons-tag-16:{ title="ab Release 20.1.1 (OO-8558)" }](https://track.frentix.com/issue/OO-8558){:target="_blank"} {: #offer_payed_credit_points}

Kreditpunkte sind keine Angebotsart und keine Bezahlart. Ein Kurs vergibt sie, wenn Teilnehmende ihn erfolgreich abschliessen. Wie viele Punkte ein Kurs vergibt, zeigt seine Karte im Katalog mit der Angabe "Kreditpunkte", siehe [Was kann in Angeboten gezeigt werden?](index.de.md#offers_card).

Mit einem Kreditpunktesystem sammeln Teilnehmende Kreditpunkte über verschiedene Lernangebote hinweg, zum Beispiel ECTS oder LearnCoins. Organisationen definieren und benennen eigene Kreditpunktesysteme in der System-Administration unter `Administration > e-Assessment > Kreditpunkte` und schränken sie bei Bedarf ein, etwa nach Rollen oder organisatorischen Bereichen. Zertifikatsprogramme setzen Kreditpunkte zum Beispiel für Rezertifizierungen ein.

[Kreditpunkte systemweit aktivieren (Administrationshandbuch) >](../../../manual_admin/administration/e-Assessment_Credit_Points.de.md)<br>
[Kreditpunkte in Kursen vergeben >](../../learningresources/Course_Settings_Assessment/index.de.md#section_credit_points)<br>
[Kreditpunkte im persönlichen Menü >](../../personal_menu/Credit_Points.de.md)

[zum Seitenanfang ^](#offer_payment)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Angebotskonzepte >](index.de.md)<br>
[Gruppenadministration >](../../groups/Group_Administration/index.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../Roles/index.de.md)<br>
[PayPal Konfiguration (Administrationshandbuch) >](../../../manual_admin/administration/Payment_PayPal.de.md)<br>
[Was kann angeboten werden? >](Offer_Objects.de.md)<br>
[Bezahlungsmodule: Rechnung (Administrationshandbuch) >](../../../manual_admin/administration/Payment_Invoice.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](../../../manual_admin/administration/e-Assessment_Credit_Points.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../../learningresources/Course_Settings_Assessment/index.de.md)<br>
[Persönliche Erfolge/Leistungen: Kreditpunkte >](../../personal_menu/Credit_Points.de.md)

**Weiterführend**<br>
[Angebote erstellen >](Offer_Create.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../../personal_menu/Bookings.de.md)

[Zum Seitenanfang ^](#offer_payment)
