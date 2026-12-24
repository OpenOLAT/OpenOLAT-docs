# Stornierung {: #offer_cancellation}

Kann eine Person an einem gebuchten Bildungsprodukt (im Course Planner "Durchführung" genannt) doch nicht teilnehmen, storniert sie ihre Buchung selbst, wenn das Angebot es erlaubt. [:octicons-tag-16:{ title="ab Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397){:target="_blank"} Stornieren lässt sich eine Buchung nur bei einem Angebot einer Durchführung. Bei Kursen und Gruppen treten Teilnehmende stattdessen aus, wenn der Kurs oder die Gruppe es erlaubt:

| Angebot in | Was Teilnehmende tun | Wer es erlaubt | Wo Teilnehmende es finden |
|---|---|---|---|
| Durchführung im Course Planner | Buchung stornieren | Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen im Angebot der Durchführung, siehe die Abschnitte unten | Infoseite der Durchführung, je nach Durchführung Kasten "Mein Bildungsprodukt" oder, bei einer Durchführung vom Typ Einzelkurs, Kasten "Mein Kurs", siehe [Buchung stornieren](../../learningresources/General_Functions_Infopage/My_Educational_Product.de.md#cancel_booking) |
| Kurs | Kurs verlassen | Besitzer:innen des Kurses mit "Teilnehmer:innen können austreten" unter `Kurs > Administration > Einstellungen > Tab "Freigabe"` | Infoseite des Kurses, Kasten "Mein Kurs", siehe [Kurs verlassen](../../learningresources/General_Functions_Infopage/My_Course.de.md#leave_course) |
| Gruppe | Gruppe verlassen | Betreuer:innen der Gruppe mit "Teilnehmer:innen können Gruppe verlassen" unter `Gruppe > Administration > Tab "Mitglieder"` | Spalte "Verlassen" in der Liste unter `Gruppen`, siehe [Gruppe verlassen](../../groups/Leave_a_Group.de.md) |

**Sie nehmen selbst teil und möchten wieder austreten?** Der Weg richtet sich danach, wie Sie dazugekommen sind:

- **Sie haben im Katalog gebucht:** Gehen Sie denselben Weg zurück: `Katalog > "Ihr Angebot" > Mehr erfahren`. Rechts auf der Infoseite steht die Schaltfläche, die zu Ihrer Buchung passt, wenn das Angebot oder der Kurs das Austreten erlaubt:
    - **"Buchung stornieren":** Sie geben Ihre Buchung zurück. Umfasst sie mehrere Kurse (ein Bildungsprodukt, im Course Planner "Durchführung" genannt), stornieren Sie alle zusammen.
    - **"Kurs verlassen":** Sie beenden Ihre Mitgliedschaft in diesem einen Kurs.
- **Ihr Angebot steht nicht mehr im Katalog, zum Beispiel weil die Angebotsdauer abgelaufen ist:** Ihre Buchung finden Sie weiterhin unter `Kurse`. Mehrere Kurse, die Sie zusammen gebucht haben, finden Sie unter `Kurse > Bildungsprodukte > "Ihr Bildungsprodukt" > Mehr erfahren`, sofern Systemadministrator:innen den Bereich eingeschaltet haben. Einen einzelnen Kurs finden Sie unter `Kurse > Meine Kurse > Aktiv > "Ihr Kurs" > Mehr erfahren`. Was Sie gebucht haben, zeigt die Spalte "Inhalt" unter `Persönliches Menü > Persönliche Werkzeuge > Buchungsaufträge`.
- **Jemand hat Sie eingetragen, oder Sie sind über eine Gruppe im Kurs:** Öffnen Sie `Kurse > Meine Kurse > Aktiv > "Ihr Kurs" > Mehr erfahren` und klicken Sie auf "Kurs verlassen". Fehlt die Schaltfläche, wenden Sie sich an Ihre Betreuer:innen.
- **Sie möchten eine Gruppe verlassen:** Die Spalte "Verlassen" steht in der Liste unter `Gruppen > Meine Gruppen`.

**Sie planen Durchführungen im Course Planner?** Ob Teilnehmende stornieren dürfen, stellen Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen im Angebot ein: `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote > Link "Angebot editieren"`. Die Buchung einer anderen Person stornieren Kursplaner:innen, Administrator:innen und Produktbesitzer:innen mit "Buchung stornieren" im Menü der Mitgliederzeile: `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Mitglieder`.

Die folgenden Abschnitte richten sich an Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen, die Rollen des Course Planners, siehe [Rollen und Rechte im Course Planner](../../area_modules/Course_Planner/index.de.md#roles_rights). Ob und bis wann Teilnehmende stornieren, hängt von der Angebotsart und ihrer Einstellung ab. Die Grafik zeigt die Fälle auf einer Zeitachse:

![Zeitachse: wie lange Teilnehmende ihre Buchung je Angebotsart und Einstellung stornieren](../assets/offer_concepts_cancellation_timeline_v1_de.svg){ class="shadow lightbox" title="Stornierung je Angebotsart und Einstellung · 2026.11.11" }

## Frei verfügbar und Zugangscode [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"} {: #offer_cancellation_free_token}

Mit dem Schalter "Stornierbar" entscheiden Sie bei den Angeboten "Frei verfügbar" und "Zugangscode" einer Durchführung, ob Teilnehmende ihre Buchung selbst zurückziehen dürfen. Ist der Schalter aus (Vorgabe), stornieren nur Kursplaner:innen, Administrator:innen und Produktbesitzer:innen eine Buchung. Der Schalter steht im Angebot direkt unter "Angebotsbeschreibung":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote > Link "Angebot editieren"`

Ist er eingeschaltet, wählen Sie unter "Teilnehmende können stornieren":

* **Jederzeit:** Teilnehmende stornieren auch nach dem Beginn und bei einer Durchführung ohne Beginndatum, etwa bei einem laufenden Selbstlernangebot. Diese Option ist vorausgewählt.
* **Bis zum Beginndatum:** Teilnehmende stornieren bis zum Tag vor dem Beginndatum, am Tag des Beginns nicht mehr. So steht die Zahl der Teilnehmenden ab dem Start fest. Hat der Durchführungszeitraum kein Beginndatum, zeigt das Angebot die Warnung "Teilnehmende können nur stornieren, wenn beim Durchführungszeitraum ein Beginndatum angegeben ist!", und Teilnehmende stornieren nicht selbst.

![Bei eingeschaltetem "Stornierbar" wählen Sie "Jederzeit" oder "Bis zum Beginndatum"; ohne Beginndatum im Durchführungszeitraum erscheint eine Warnung](../assets/offer_concepts_cancellation_v1_de.png){ class="shadow lightbox" title="Dialog Frei verfügbar einer Durchführung · 2026.11.09" }

"Jederzeit" gibt es auch beim Durchführungszeitraum und meint dort etwas anderes: Die Durchführung ist an keinen Zeitraum gebunden und hat damit kein Beginndatum, siehe [Durchführung in den Einstellungen](../../area_modules/Course_Planner_Implementations/Settings/Execution.de.md#tab_settings_execution). Bei einer solchen Durchführung stornieren Teilnehmende nur mit der Option "Jederzeit" im Angebot.

Es gilt immer die aktuelle Einstellung des Angebots, auch für Buchungen von früher. Schalten Sie "Stornierbar" aus, sehen auch Teilnehmende, die schon gebucht haben, die Schaltfläche "Buchung stornieren" nicht mehr. Mit dem Update, das diesen Schalter bei "Frei verfügbar" und "Zugangscode" einführt, schaltet OpenOlat "Stornierbar" bei allen bestehenden Angeboten ausser "Rechnung" aus. Sollen Teilnehmende bei einem bestehenden Angebot "Frei verfügbar" oder "Zugangscode" selbst stornieren, schalten Sie "Stornierbar" dort ein.

Welche Angebote stornierbar sind, sehen Sie in der Liste der Angebote unter `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote`. Ein stornierbares Angebot zeigt die Zeile "Stornierbar" mit der gewählten Option, "Jederzeit" oder "Bis zum Beginndatum". Fehlt die Zeile, ist "Stornierbar" ausgeschaltet.

!!! tip "Tipp"

    Ob ein Angebot "Frei verfügbar" oder "Zugangscode" stornierbar ist, zeigt der Katalog den Buchenden nicht. Schreiben Sie die Regel deshalb in die "Angebotsbeschreibung", zum Beispiel "Sie können Ihre Buchung bis zum Tag vor dem Beginn selbst stornieren."

## Stornierungsbedingungen bei Rechnung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9382)" }](https://track.frentix.com/issue/OO-9382){:target="_blank"} {: #offer_invoice_cancellation}

Beim Angebot "Rechnung" legen Sie fest, ob Teilnehmende ihre Buchung stornieren dürfen und ob dafür eine Gebühr anfällt.

![Mit eingeschaltetem "Stornierbar" und den Stornierungsbedingungen "Mit Gebühr" geben Sie die Stornogebühr und die Zahl der Tage vor dem Start an, bis zu der Teilnehmende kostenlos stornieren](../assets/offer_concepts_invoice_cancellation_v2_de.png){ class="shadow lightbox" title="Dialog Rechnung einer Durchführung · 2026.12.15" }

* **Kostenstelle:** Oberhalb der Stornierungsoptionen ordnen Sie dem Angebot bei Bedarf eine Kostenstelle zu. Das Feld erscheint nur, wenn im Bezahlungsmodul Rechnung mindestens eine aktivierte Kostenstelle besteht oder das Angebot schon eine trägt. Mit "Ohne Kostenstelle" bleibt das Angebot ohne. Die Kostenstellen verwalten Systemadministrator:innen, siehe [Bezahlungsmodule: Rechnung, Kostenstellen (Administrationshandbuch)](../../../manual_admin/administration/Payment_Invoice.de.md#tab_cost_centers).
* **Stornierbar:** Mit diesem Schalter bestimmen Sie, ob Teilnehmende ihre Buchung stornieren dürfen. Standardmässig ist er eingeschaltet.
* **Stornierungsbedingungen:** Ist das Angebot stornierbar, wählen Sie zwischen "Kostenlos" und "Mit Gebühr".
* **Stornogebühr** (früher "Stornierungsgebühr"): Bei der Auswahl "Mit Gebühr" geben Sie die Höhe der Gebühr an. Mit "Kostenlos stornierbar bis \<Anzahl\> Tage vor Start" definieren Sie zusätzlich eine Frist, bis zu der ohne Gebühr storniert werden kann. Danach stornieren Teilnehmende bis zum Tag vor dem Beginndatum mit Gebühr. Damit die Frist zählt, braucht der Durchführungszeitraum ein "Beginndatum". Fehlt es, stornieren Teilnehmende gar nicht selbst, und das Angebot warnt: "Damit die Frist berücksichtigt werden kann, muss beim Durchführungszeitraum ein Anfangsdatum angegeben werden!"

Bei einem neuen Angebot übernimmt OpenOlat die Vorgaben des Bezahlungsmoduls Rechnung. Ist dort für die Währung, die das Feld "Währung" im neuen Angebot vorschlägt, eine Stornogebühr hinterlegt, ist "Mit Gebühr" mit diesem Betrag vorausgewählt, sonst "Kostenlos". Die Zahl der Tage bei "Kostenlos stornierbar bis" füllt OpenOlat ebenfalls aus den Vorgaben vor. Mit oder ohne Vorgabe tragen Sie Gebühr und Frist im Angebot selbst ein oder ändern sie. Die Vorgaben legen Systemadministrator:innen in der System-Administration unter `Administration > Bezahlungsmodule > Rechnung > Segment "Konfiguration"` fest, siehe [Bezahlungsmodule: Rechnung, Konfiguration (Administrationshandbuch)](../../../manual_admin/administration/Payment_Invoice.de.md#tab_configuration).

Teilnehmende stornieren bis zum Tag vor dem Beginndatum der Durchführung. Ohne Beginndatum im Durchführungszeitraum stornieren sie nicht selbst; die Buchung stornieren dann Kursplaner:innen, Administrator:innen und Produktbesitzer:innen, siehe [Buchung einer anderen Person stornieren](#offer_cancellation_management). Für eine Buchung gelten der Schalter "Stornierbar" und die Stornierungsbedingungen so, wie sie bei der Buchung eingestellt waren; eine spätere Änderung am Angebot betrifft nur neue Buchungen.

Bei "Mit Gebühr" zeigt der Katalog beim Angebot "Kostenlose Stornierung bis zu \<Anzahl\> Tage vor Beginn." oder, ohne Frist, "Nicht kostenlos stornierbar.", und der Dialog der Buchung nennt die Stornogebühr. In der Liste der Angebote unter `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote` zeigt die Zeile "Stornierbar" bei einem stornierbaren Angebot "Kostenlos" oder "Mit Gebühr".

## PayPal Checkout {: #offer_cancellation_paypal}

Eine Buchung mit "PayPal Checkout" stornieren Kursplaner:innen, Administrator:innen und Produktbesitzer:innen. Das Angebot hat keinen Schalter "Stornierbar", eine Stornierung durch Teilnehmende lässt sich deshalb nicht einstellen. Wie sie dabei vorgehen, steht unter [Buchung einer anderen Person stornieren](#offer_cancellation_management).

## Buchung einer anderen Person stornieren [:octicons-tag-16:{ title="ab Release 20.0 (OO-8326)" }](https://track.frentix.com/issue/OO-8326){:target="_blank"} {: #offer_cancellation_management}

Wer die Mitglieder der Durchführung verwaltet, also Kursplaner:innen, Administrator:innen und Produktbesitzer:innen, storniert eine Buchung im Tab "Mitglieder" mit "Buchung stornieren" im Menü der Mitgliederzeile:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Mitglieder`<br>
Das geht bei jeder Angebotsart, auch bei "PayPal Checkout", und unabhängig vom Schalter "Stornierbar". Voraussetzung ist ein Buchungsauftrag der Person, siehe [Tab Mitglieder](../../area_modules/Course_Planner_Implementations/Members.de.md#tab_members). Hat die Person keinen, etwa weil sie direkt eingetragen wurde, fehlt "Buchung stornieren" im Menü; Sie nehmen sie dann mit "Entfernen" aus der Durchführung.

[Zum Seitenanfang ^](#offer_cancellation)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Infoseite: Mein Bildungsprodukt >](../../learningresources/General_Functions_Infopage/My_Educational_Product.de.md)<br>
[Infoseite: Mein Kurs >](../../learningresources/General_Functions_Infopage/My_Course.de.md)<br>
[Gruppe verlassen >](../../groups/Leave_a_Group.de.md)<br>
[Course Planner: Übersicht >](../../area_modules/Course_Planner/index.de.md)<br>
[Durchführungen: Einstellungen - Durchführung >](../../area_modules/Course_Planner_Implementations/Settings/Execution.de.md)<br>
[Bezahlungsmodule: Rechnung (Administrationshandbuch) >](../../../manual_admin/administration/Payment_Invoice.de.md)<br>
[Durchführungen: Mitglieder >](../../area_modules/Course_Planner_Implementations/Members.de.md)

**Weiterführend**<br>
[Angebotskonzepte >](index.de.md)<br>
[Bezahlung und Kreditpunkte >](Offer_Payment.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../../learningresources/Course_Settings_Share/index.de.md)

[Zum Seitenanfang ^](#offer_cancellation)
