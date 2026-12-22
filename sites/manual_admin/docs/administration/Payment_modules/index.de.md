# Bezahlungsmodule: Übersicht {: #payment}

## Steckbrief

Name | Bezahlungsmodule
---------|----------
Verfügbar seit | Release 14.1 (2019)

## Wozu dient das Menü "Bezahlungsmodule"? {: #purpose}

![Menü Bezahlungsmodule mit den Einträgen Rechnung und PayPal in der System-Administration](../assets/admin_payment_overview_v3_de.png){ class="shadow lightbox aside-left-lg" }

Sollen Personen für einen Kurs, eine Gruppe oder eine Durchführung im Course Planner bezahlen, richten Systemadministrator:innen dafür ein Bezahlungsmodul ein. Sie finden die Bezahlungsmodule in der System-Administration unter:<br>
`Administration > Bezahlungsmodule`

Zur Verfügung stehen zwei Bezahlungsmodule: Rechnung und PayPal. Die Angaben zur Mehrwertsteuer legen Sie einmal für beide fest. In Angeboten stehen die Angebotsarten "Rechnung" und "PayPal Checkout" zur Wahl, wenn sie in der [Zugangskontrolle](../Core_functions/index.de.md#access_control) der Core-Konfiguration unter "Verfügbare Angebotsart" gewählt sind.

Die Kreditpunkte, die Teilnehmende für bestandene Kurse erhalten, richten Sie im Menü e-Assessment ein, siehe [e-Assessment Administration: Kreditpunkte](../e-Assessment_Credit_Points.de.md).

---

## Rechnung [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-8210)" }](https://track.frentix.com/issue/OO-8210) {: #payment_invoice}

Mit der Angebotsart "Rechnung" buchen Benutzer:innen eine Durchführung im Course Planner und bezahlen später gegen Rechnung. Diese Angebotsart steht bei den Angeboten einer Durchführung zur Wahl.

[Zu den Details >](../Payment_Invoice.de.md)<br>
[Zum Seitenanfang ^](#payment)

---

## PayPal [:octicons-tag-16:{ title="ab Release 14.1 (OO-4203)" }](https://track.frentix.com/issue/OO-4203) {: #payment_paypal}

Mit der Angebotsart "PayPal Checkout" bezahlen Käufer:innen ein Angebot online, mit Kreditkarte oder über ihr PayPal-Konto. Dafür hinterlegen Sie im Formular "PayPal Checkout konfigurieren" die Client ID und das Client secret, die Sie vorher im PayPal-Geschäftskonto Ihrer Organisation erstellen. OpenOlat übernimmt von PayPal die Bestätigung einer Zahlung. Wird eine Zahlung später in PayPal storniert, bleibt die Mitgliedschaft in OpenOlat bestehen, bis Sie sie selbst beenden.

[Zu den Details >](../Payment_PayPal.de.md)<br>
[Zum Seitenanfang ^](#payment)

---


## Mehrwertsteuer für alle Bezahlungsmodule {: #payment_VAT}

Zeigen Ihre Angebote den Preis mit Mehrwertsteuer an, legen Sie die Angaben dazu einmal für alle Bezahlungsmodule fest. Sie stehen auf der Seite "Bezahlungsmodule", die sich mit einem Klick auf den Eintrag "Bezahlungsmodule" im Menü links öffnet. Die Angaben dienen nur der Anzeige: OpenOlat ergänzt den Preis eines Angebots um einen Zusatz wie "inkl. 8.1% MwSt". Den Preis selbst ändert OpenOlat nicht, Käufer:innen bezahlen den Betrag, der im Angebot steht.

* **Mehrwertsteuer**: Steht der Schalter auf "Ein", erscheinen die übrigen Felder.
* **Option**: "Inklusiv" weist aus, dass der Preis die Mehrwertsteuer enthält, "Exklusiv", dass sie nicht enthalten ist. [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-8456)" }](https://track.frentix.com/issue/OO-8456)
* **Mehrwertsteuer-Identifikationsnummer**: Hier hinterlegen Sie die Nummer Ihrer Organisation. OpenOlat zeigt sie nirgends an; neben dem Preis erscheint nur der Zusatz zur Mehrwertsteuer.
* **Mehrwertsteuersatz**: Der Satz in Prozent, zum Beispiel 8.1. Ohne Satz lautet der Zusatz nur "inkl. MwSt" oder "exkl. MwSt".
* **Beispiel**: Zeigt den Zusatz so, wie er neben dem Preis erscheint.

Schalter, Option und Satz speichert OpenOlat sofort.

![Schalter Mehrwertsteuer auf Ein mit Option, Nummer und Satz: das Feld Beispiel zeigt den Zusatz, den Käufer:innen neben dem Preis lesen](../assets/admin_payment_overview_vat_v2_de.png){ class="shadow lightbox" title="Seite Bezahlungsmodule in der System-Administration · 2026.11.30" }

[Zum Seitenanfang ^](#payment)

---

## Weiterführende Informationen {: #further_information}

[Angebotsarten >](../../../manual_user/learningresources/Offer_Types.de.md)<br>
[Angebotskonzepte >](../../../manual_user/basic_concepts/Offer_Concepts/index.de.md)

[Zum Seitenanfang ^](#payment)
