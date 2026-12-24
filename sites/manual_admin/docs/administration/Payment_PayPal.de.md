# PayPal Konfiguration {: #PayPal}

Mit dem Bezahlungsmodul PayPal bieten Autor:innen Kurse und Gruppen kostenpflichtig an. Käufer:innen bezahlen dabei über ihr PayPal-Konto oder mit Kreditkarte. Für die Kreditkarte brauchen sie kein eigenes PayPal-Konto, wenn in der Konfiguration die Option "PayPal Smart Buttons" gewählt ist (Schritt 4 unter ["In OpenOlat"](#paypal_in_openolat)). Die Kontoangaben von PayPal, die OpenOlat für alle Bezahlungen verwendet, hinterlegen Systemadministrator:innen in der System-Administration unter:<br>
`Administration > Bezahlungsmodule > PayPal`

Dort stehen über der Ansicht zwei Schaltflächen nebeneinander, die Segmente "Konto" und "Transaktionen". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Unter "Konto" tragen Sie die Kontoangaben ein, unter "Transaktionen" [prüfen Sie die Bezahlungen](#transactions).

Für die Bezahlung über PayPal braucht Ihre Organisation ein PayPal-Geschäftskonto. Ein solches Konto erstellen Sie bei PayPal ohne weitere Kosten. In diesem Konto erstellen Sie anschliessend eine API-Berechtigung: die Zugangsdaten, mit denen OpenOlat im Namen Ihrer Organisation Zahlungen bei PayPal auslöst. Sie besteht aus der "Client ID" und dem "Client secret" (Schlüssel). Beide Werte hinterlegen Sie in der PayPal-Konfiguration von OpenOlat, damit OpenOlat die Bezahlungen der Käufer:innen auf das Konto Ihrer Organisation abwickelt. Weiter unten finden Sie die Schritte dazu.

## Verwendung in Kursen und Gruppen [:octicons-tag-16:{ title="ab Release 14.1 (OO-4203)" }](https://track.frentix.com/issue/OO-4203) {: #usage_courses_groups}

Sollen Teilnehmende einen Kurs oder eine Gruppe erst nach der Bezahlung nutzen, richten Autor:innen dort ein Angebot mit der Angebotsart "PayPal Checkout" ein. Diese Angebotsart steht zur Wahl, sobald PayPal eingeschaltet ist: im Formular "PayPal Checkout konfigurieren" mit dem Häkchen "Ein" bei "PayPal einschalten" (Schritt 3 unter ["In OpenOlat"](#paypal_in_openolat)) oder in der [Zugangskontrolle](Core_functions/index.de.md#access_control) der Core-Konfiguration unter "Verfügbare Angebotsart". Beide Häkchen schalten dieselbe Einstellung. Bei einem Kurs finden Autor:innen die Angebote unter:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe"`<br>
Bei einer Gruppe stehen sie unter:<br>
`Gruppe > Administration > Tab "Freigabe"`<br>
Weitere Informationen finden Sie unter [Zugangskonfiguration / Freigabe](../../manual_user/learningresources/Access_configuration.de.md).

!!! info "Wichtig"
    Je nach Währung, Land und Betrag verlangt PayPal eine Transaktionsgebühr. Sie liegt bei ca. 5 % des Betrags. PayPal zieht sie von dem Betrag ab, den Ihre Organisation erhält.

[Zum Seitenanfang ^](#PayPal)

---


## PayPal API Berechtigung erstellen

Damit OpenOlat Bezahlungen auf Ihr Konto abwickelt, legen Sie zuerst in Ihrem PayPal-Geschäftskonto die Verbindung an und tragen danach die zwei Werte daraus in OpenOlat ein.

### Im PayPal-Geschäftskonto {: #paypal_in_business_account}

Die folgenden Schritte dienen zur Orientierung. Eine Schritt-für-Schritt-Anleitung bietet Ihnen möglicherweise die Hilfe von PayPal.

1. Melden Sie sich in Ihrem PayPal-Geschäftskonto an.
2. Richten Sie eine Onlinezahlung in Ihrem Geschäftskonto ein.
3. Lassen Sie sich eine API-Berechtigung ausstellen.
4. Speichern Sie die Client ID und das Client secret.
5. Stellen Sie sicher, dass die richtige Währung eingestellt ist.

Tipps zu den Einstellungen bei PayPal:

* "Zahlungseingänge in einer anderen Währung zulassen und umrechnen in Schweizer Franken"
* "Doppelte Zahlungen sollten sie vermeiden"

### In OpenOlat {: #paypal_in_openolat}

1. Melden Sie sich mit einem Konto mit der Rolle Systemadministrator:in in OpenOlat an und klicken Sie in der Hauptnavigation auf "Administration".
2. Klicken Sie links in der Navigation auf "Bezahlungsmodule" und dann auf "PayPal". Das Segment "Konto" mit dem Formular "PayPal Checkout konfigurieren" ist geöffnet.
3. Setzen Sie bei "PayPal einschalten" das Häkchen "Ein". Danach zeigt das Formular die übrigen Felder.
4. Wählen Sie bei "Integration" die Option "PayPal Smart Buttons". Nur mit dieser Option bezahlen Käufer:innen mit Kreditkarte, ohne ein PayPal-Konto zu eröffnen.
5. Wählen Sie die "Währung" und geben Sie anschliessend die "Client ID" sowie das "Client secret" (Schlüssel) ein, die Sie zuvor gespeichert haben.
6. Klicken Sie auf "Speichern".

![Formular PayPal Checkout konfigurieren mit gerahmter Währung, Client ID und Client secret: hier tragen Sie die zwei Werte aus Ihrem PayPal-Geschäftskonto ein und speichern sie](assets/payment_paypal_checkout_config_v1_de.png){ class="shadow lightbox" title="Formular PayPal Checkout konfigurieren im Segment Konto · 2026.11.02" }

### Weitere Einstellungen im Formular {: #further_settings}

Zwei weitere Felder im Formular "PayPal Checkout konfigurieren" der System-Administration sind optional. Mit ihnen legen Sie fest, wann Käufer:innen den Zugang erhalten und für welches Land PayPal die Bezahlung anzeigt:

* **Ausstehende Transaktionen**: Manche Zahlungen meldet PayPal zuerst als ausstehend, zum Beispiel weil PayPal sie noch prüft. Mit dem Häkchen "Defaultmässig akzeptieren (Buchung zum Kurs wird durchgeführt)" erhalten Käufer:innen den Zugang zum Kurs oder zur Gruppe bereits in diesem Zustand. Ohne Häkchen erhalten sie den Zugang erst, wenn PayPal die Zahlung abschliesst. Bis PayPal die Zahlung abschliesst, trägt der Buchungsauftrag der Käufer:in den Status "Akzeptiert aber ausstehend", wenn das Häkchen gesetzt ist, sonst "Ausstehend", siehe [Angebotsarten: Status der Buchungsaufträge](../../manual_user/learningresources/Offer_Types.de.md#order_status). Wird eine Zahlung später in PayPal storniert, bleibt die Mitgliedschaft bestehen. Sie beenden sie in der Mitgliederverwaltung des Kurses oder im Tab "Mitglieder" der Gruppe.
* **Vorselektierte Länder**: Mit "PayPal Smart Buttons" zeigt PayPal die Bezahlung in einer Sprache und für ein Land an, zum Beispiel Deutsch für die Schweiz. Die Sprache nimmt OpenOlat aus der Spracheinstellung der Käufer:in. Das Land nimmt OpenOlat aus dieser Liste: das erste Land, das zur Sprache passt. Nennt die Spracheinstellung schon ein Land, etwa bei Portugiesisch für Brasilien, gilt dieses. Bleibt die Liste leer oder passt kein Land, leitet OpenOlat das Land aus der Sprache ab. [:octicons-tag-16:{ title="ab Release 15.3.8 (OO-5200)" }](https://track.frentix.com/issue/OO-5200)

Unter dem Formular steht der Abschnitt "Zusätzliche PayPal-bezogene Einstellungen". Bei "Mehrwertsteuer" führt der Link "Bezahlungsmodule" zu den Angaben zur Mehrwertsteuer, die für alle Bezahlungsmodule gelten, siehe [Bezahlungsmodule: Mehrwertsteuer](Payment_modules/index.de.md#payment_VAT).

[Zum Seitenanfang ^](#PayPal)

---

## Transaktionen prüfen {: #transactions}

Ob eine Bezahlung bei PayPal angekommen ist und welcher Buchungsauftrag in OpenOlat dazu gehört, sehen Sie im Segment "Transaktionen":<br>
`Administration > Bezahlungsmodule > PayPal > Segment "Transaktionen"`

Die Tabelle zeigt je Transaktion den "Status", das "Datum", die "PayPal Bestellung ID", den "Preis (in PayPal)", die "OpenOlat Bestellung ID" und den "OpenOlat Status". "Status" ist der Stand der Zahlung bei PayPal, "OpenOlat Status" der Stand der Transaktion in OpenOlat. Die "OpenOlat Bestellung ID" ist die Buchungsnummer des Buchungsauftrags. Dazu kommen Name, Adresse und Mobiltelefonnummer der buchenden Person, auch im Export der Tabelle, etwa für die Buchhaltung. [:octicons-tag-16:{ title="ab Release 20.1.8 (OO-8970)" }](https://track.frentix.com/issue/OO-8970)

Mit den Filtern über der Tabelle grenzen Sie die Liste nach dem Status ein, zum Beispiel auf "Fehler" oder "Abgebrochen". Die Suche findet einzelne Transaktionen. Ein Klick auf die PayPal Bestellung ID oder die OpenOlat Bestellung ID öffnet die Details der Transaktion, unter anderem mit "Käufer", "Capture ID" und "Invoice ID". Unter der Capture ID und der Invoice ID führt PayPal die Zahlung, damit finden Sie sie in Ihrem PayPal-Konto wieder.

[Zum Seitenanfang ^](#PayPal)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)<br>
[Zugangskonfiguration / Freigabe >](../../manual_user/learningresources/Access_configuration.de.md)<br>
[Angebotsarten >](../../manual_user/learningresources/Offer_Types.de.md)<br>
[Bezahlungsmodule: Übersicht >](Payment_modules/index.de.md)

**Weiterführend**<br>
[Angebotskonzepte >](../../manual_user/basic_concepts/Offer_Concepts/index.de.md)<br>
[Bezahlungsmodule: Rechnung >](Payment_Invoice.de.md)

[Zum Seitenanfang ^](#PayPal)