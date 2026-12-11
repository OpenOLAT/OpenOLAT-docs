# Angebote erstellen {: #offer_create}

Damit Benutzer:innen Zugang zu einem Kurs, einer Durchführung oder einer Gruppe erhalten, erstellen Sie dafür ein Angebot. Diese Seite zeigt, wo Sie Angebote erstellen, welche Angebotsarten zur Wahl stehen und welche weiteren Bedingungen Sie im Angebot festlegen. Was ein Angebot ist, erklärt die Übersicht [Angebotskonzepte](index.de.md).


## Wo werden Angebote erstellt? {: #create_offers}

Angebote erstellen Sie an drei Orten:

* im Kurs
* in einer Durchführung im Course Planner
* in einer Gruppe unter `Gruppe > Administration > Tab "Freigabe"`, siehe [Gruppenadministration: Tab Freigabe](../../groups/Group_Administration/index.de.md#booking)

Die beiden Unterabschnitte zeigen die Wege für Kurs und Durchführung. Für Gruppen beschreibt die Gruppenadministration den Tab "Freigabe" vollständig.

### Angebotserstellung im Kurs [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-6141)" }](https://track.frentix.com/issue/OO-6141){:target="_blank"} {: #create_offers_course}

Um einen Kurs im Katalog anzubieten, wählen Sie im Tab "Freigabe" bei "Zugang für Teilnehmer:innen" die Option "Buchbare und offene Angebote" und speichern. Danach erstellen Sie die Angebote:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Angebot" > Button "Angebot hinzufügen"`

Der Abschnitt "Angebot" zeigt zuerst die Übersicht, in welchem Katalog der Kurs buchbar ist, und darunter den Button "Angebot hinzufügen" und die Angebote. Hat der Kurs noch kein Angebot, stehen die Angebotsarten zusätzlich als eigene Buttons bereit. Mehr dazu unter [Abschnitt Angebot](../../learningresources/Course_Settings_Share/index.de.md#section_offer).

![Im Abschnitt Angebot erstellen Sie das erste Angebot über den Button "Angebot hinzufügen" oder direkt über die Angebotsarten Ohne Buchung, Frei verfügbar, Zugangscode und PayPal Checkout](../assets/offer_concepts_create_offer_course_v2_de.png){ class="shadow lightbox" title="Tab Freigabe der Kurseinstellungen · 2026.11.09" }

!!! tip "Tipp"

    Wer Ihren Kurs über welches Angebot gebucht hat, sehen Sie unter:<br>
    `Kurs > Administration > Angebotsarten`<br>
    Der Menüpunkt zeigt trotz seines Namens die Buchungsaufträge des Kurses. Er erscheint erst, wenn der Kurs ein Angebot mit Buchung hat, siehe [Angebotsarten: Wann erscheint der Menüpunkt?](../../learningresources/Offer_Types.de.md#menu_visibility).<br>
    [Details zur Angebotskonfiguration >](../../learningresources/Access_configuration.de.md#offer)


### Angebotserstellung im Course Planner [:octicons-tag-16:{ title="ab Release 20.0 (OO-8301)" }](https://track.frentix.com/issue/OO-8301){:target="_blank"} {: #create_offers_implementation}

Um eine Durchführung im Katalog anzubieten, öffnen Sie die Durchführung im Course Planner und wählen:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote`

![Im Tab Katalog einer Durchführung öffnet der Button Angebote die Angebote, darunter erstellen Sie mit "Angebot hinzufügen" ein neues Angebot](../assets/offer_concepts_create_offer_implementation_v2_de.png){ class="shadow lightbox" title="Tab Katalog einer Durchführung im Course Planner · 2026.11.09" }

[zum Seitenanfang ^](#offer_create)

---


## Die Angebotsarten {: #offer_types}

Die Angebotsart legt fest, wie Personen Zugang zu einem Kurs, einer Durchführung oder einer Gruppe erhalten: ohne Buchung, als Gast, mit einer freien Buchung, mit einem Zugangscode oder kostenpflichtig. Welche Angebotsarten zur Wahl stehen, hängt davon ab, ob Sie einen Kurs, eine Durchführung oder eine Gruppe anbieten:

|                       | Mitgliedstatus  |                                 | verfügbar in |
| --------------------- | --------------- |-------------------------------- | --- |
| <b>Ohne Buchung</b>    | ohne  |Mit diesem Angebot ist die Ressource ohne eine Mitgliedschaft für Benutzer:innen zugänglich. | Eigenständiger Kurs |
| <b>Gastzugang</b>    | ohne  | Mit diesem Angebot ist die Ressource für Gäste ohne Registrierung zugänglich. | Eigenständiger herkömmlicher Kurs, kein Lernpfadkurs |
| <b>Frei verfügbar</b>  | Mitgliedschaft | Mit diesem Angebot ist die Ressource buchbar. Die Benutzer:innen erhalten eine entsprechende Mitgliedschaft, die ihnen den Zugang zur Ressource ermöglicht. | Eigenständiger Kurs, Durchführung und Gruppe |
| <b>Zugangscode</b> | Mitgliedschaft | Mit diesem Angebot ist die Ressource mit einem Zugangscode buchbar. Die Benutzer:innen erhalten eine entsprechende Mitgliedschaft, die ihnen den Zugang zur Ressource ermöglicht. | Eigenständiger Kurs, Durchführung und Gruppe |
| <b>PayPal Checkout</b> | Mitgliedschaft | Mit diesem Angebot ist die Ressource mit PayPal kostenpflichtig buchbar. Die Benutzer:innen erhalten eine entsprechende Mitgliedschaft, die ihnen den Zugang zur Ressource ermöglicht. Wer dieses Angebot erstellt, steht unter [PayPal](Offer_Payment.de.md#offer_payed_paypal). | Eigenständiger Kurs, Durchführung und Gruppe ohne Warteliste |
| <b>Rechnung</b> | Mitgliedschaft | Mit diesem Angebot ist die Ressource per Rechnung kostenpflichtig buchbar. Die Benutzer:innen erhalten eine entsprechende Mitgliedschaft, die ihnen den Zugang zur Ressource ermöglicht. | Durchführung |

Die Angebotsart wählen Sie beim Erstellen eines Angebots im Menü neben "Angebot hinzufügen" oder im Dialog, den ein Klick auf "Angebot hinzufügen" öffnet. Der Dialog gruppiert die Angebotsarten nach Mitgliedschaft. Hat der Kurs oder die Durchführung noch kein Angebot, stehen dieselben Angebotsarten unter "Noch kein Angebot erstellt" auch als Buttons bereit. Im Tab "Freigabe" einer Gruppe erstellen Sie Angebote auf dieselbe Weise.

[Angebotsarten eines Kurses im Detail >](../../learningresources/Access_configuration.de.md#offer)

### Angebotsarten für Kurse {: #offer_types_courses}

Ein Kurs mit dem Verwendungszweck "Eigenständig", in der Tabelle oben "Eigenständiger Kurs", bietet "Ohne Buchung", "Frei verfügbar", "Zugangscode" und "PayPal Checkout" zur Wahl. Der Verwendungszweck legt fest, wer die Mitglieder des Kurses verwaltet: Ein Kurs mit "Eigenständig" hat eine eigene Mitgliederverwaltung und lässt sich privat freigeben oder im Katalog anbieten. Bei "Verwendung im Course Planner" verwaltet der Course Planner die Mitglieder. Ein Kurs mit "Template" dient als Template für Kursinhalte und hat keine eigene Mitgliederverwaltung. Den Verwendungszweck wählen Sie beim Erstellen des Kurses im Feld "Verwendungszweck". Später sehen und ändern Sie ihn unter:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Verwendung" > Button "Ändern"`<br>
Steht "Zugang für Teilnehmer:innen" im selben Tab auf "Buchbare und offene Angebote", sperrt der Dialog "Verwendungszweck ändern" den Wechsel zu "Verwendung im Course Planner" und zu "Template". Als Bedingung nennt der Dialog, dass "Zugang für Teilnehmer:innen" auf "Privat" stehen muss, siehe [Abschnitt Verwendung](../../learningresources/Course_Settings_Share/index.de.md#section_usage).

Voraussetzung für Angebote im Kurs ist, dass im Tab "Freigabe" der "Zugang für Teilnehmer:innen" auf "Buchbare und offene Angebote" steht. Den Weg zum Button "Angebot hinzufügen" zeigt [Angebotserstellung im Kurs](#create_offers_course). Ob "PayPal Checkout" zur Wahl steht, hängt vom eingerichteten und eingeschalteten Bezahlungsmodul und von Ihrer Rolle ab, siehe [PayPal](Offer_Payment.de.md#offer_payed_paypal).

![Menü neben Angebot hinzufügen mit Ohne Buchung, Frei verfügbar, Zugangscode und PayPal Checkout, dieselben Angebotsarten als Buttons unter Noch kein Angebot erstellt](../../learningresources/assets/offer_types_course1_v2_de.png){ class="shadow lightbox" title="Abschnitt Angebot im Tab Freigabe eines Kurses · 2026.11.18" }

![Ohne Buchung unter Ohne Mitgliedschaft, Frei verfügbar und Zugangscode unter Mit Mitgliedschaft, PayPal Checkout unter Mit Mitgliedschaft - Kostenpflichtig](../../learningresources/assets/offer_types_course2_v2_de.png){ class="shadow lightbox" title="Dialog Angebot hinzufügen eines Kurses · 2026.11.18" }

In einem herkömmlichen Kurs, also keinem [Lernpfadkurs](../../learningresources/Learning_path_course/index.de.md), steht zusätzlich die Angebotsart "Gastzugang" zur Wahl. Damit öffnen Sie den Kurs für Gäste ohne Registrierung, siehe [Rollen und Rechte: Gastzugang](../guest_access.de.md).

### Angebotsarten für Durchführungen [:octicons-tag-16:{ title="ab Release 20.0 (OO-8236)" }](https://track.frentix.com/issue/OO-8236){:target="_blank"} {: #offer_types_implementations}

Eine Durchführung im Course Planner bietet "Frei verfügbar", "Zugangscode", "Rechnung" und "PayPal Checkout" zur Wahl. Den Weg zu den Angeboten der Durchführung zeigt [Angebotserstellung im Course Planner](#create_offers_implementation). Ob "Rechnung" und "PayPal Checkout" dort zur Wahl stehen, hängt von den eingerichteten und eingeschalteten Bezahlungsmodulen ab, bei "PayPal Checkout" zusätzlich von Ihrer Rolle, siehe [PayPal](Offer_Payment.de.md#offer_payed_paypal) und [Rechnung](Offer_Payment.de.md#offer_payed_invoice).

![Menü neben Angebot hinzufügen mit Frei verfügbar, Zugangscode, Rechnung und PayPal Checkout, dieselben Angebotsarten als Buttons unter Noch kein Angebot erstellt](../../learningresources/assets/offer_types_course_planner1_v2_de.png){ class="shadow lightbox" title="Abschnitt Angebot im Tab Katalog einer Durchführung · 2026.11.18" }

![Frei verfügbar und Zugangscode unter Mit Mitgliedschaft, Rechnung und PayPal Checkout unter Mit Mitgliedschaft - Kostenpflichtig](../../learningresources/assets/offer_types_course_planner2_v2_de.png){ class="shadow lightbox" title="Dialog Angebot hinzufügen einer Durchführung · 2026.11.18" }

### Angebotsarten für Gruppen {: #offer_types_groups}

Eine Gruppe bietet "Frei verfügbar", "Zugangscode" und, für eine kostenpflichtige Buchung, "PayPal Checkout" zur Wahl. Die Angebote erstellen Betreuer:innen der Gruppe unter `Gruppe > Administration > Tab "Freigabe"`. "PayPal Checkout" steht nur zur Wahl, solange im Tab "Beschreibung" der Gruppe die Warteliste ausgeschaltet ist. Umgekehrt lässt sich die Warteliste nicht einschalten, solange die Gruppe ein Angebot "PayPal Checkout" hat. Dazu kommen dieselben Voraussetzungen wie bei Kursen: das eingerichtete und eingeschaltete Bezahlungsmodul und eine der Rollen Autor:in, Lernressourcenverwalter:in oder Administrator:in, siehe [PayPal](Offer_Payment.de.md#offer_payed_paypal).

Den Tab "Freigabe" zeigt eine Gruppe, wenn die Zugangskontrolle eingeschaltet ist. Das legen Systemadministrator:innen in der System-Administration mit der Option "Ressourcen Zugangskontrolle einschalten" fest:<br>
`Administration > Core-Konfiguration > Zugangskontrolle`<br>
Personen mit der Rolle Einladung, die OpenOlat also nur über eine Einladung nutzen, sehen den Tab nicht. Er fehlt auch bei einer Gruppe, die mit einem Kurs mit dem Verwendungszweck "Verwendung im Course Planner" verbunden ist (der Kurs steht im Tab "Kurse" der Gruppe), weil dort der Course Planner die Mitgliedschaften vergibt.

[Angebotsarten einer Gruppe im Detail >](../../groups/Group_Administration/index.de.md#booking)

[zum Seitenanfang ^](#offer_create)

---


## Weitere Randbedingungen für Angebote {: #further_boundary_conditions}

Für Angebote stellen Sie weitere Bedingungen ein. Die meisten Konfigurationsoptionen geben Sie direkt beim Erstellen eines neuen Angebots ein.

![Weitere Bedingungen: "Verfügbar wenn", die Mitgliedschaft "Standard" oder "Mit Bestätigung", der Buchungsbeleg per E-Mail und das automatische Buchen](../assets/offer_concepts_example1_v2_de.png){ class="shadow lightbox" title="Abschnitte Katalog und Mitgliedschaft im Dialog Frei verfügbar einer Durchführung · 2026.11.09" }

* **Verfügbar wenn: Durchführungsstatus "Provisorisch" und "Bestätigt":**<br>
Eine Durchführung muss noch nicht vollständig geplant sein, damit Sie ein Angebot veröffentlichen. Bei Kursen lautet die Standardbedingung Kursstatus "Veröffentlicht".

* **Verfügbar wenn: Benutzerdefinierte Bedingung:**<br>
Das Angebot ist nur in den gewählten Status verfügbar und zusätzlich auf einen Zeitraum begrenzt, mit festen Daten oder relativ zum Durchführungszeitraum. [Details zur Verfügbarkeit >](../../learningresources/Access_configuration.de.md) [:octicons-tag-16:{ title="ab Release 21.0 (OO-9304)" }](https://track.frentix.com/issue/OO-9304){:target="_blank"}

* **Mitgliedschaft Standard:**<br>
Die Mitgliedschaft ist sofort nach der Buchung des Angebots aktiv.

* **Mitgliedschaft mit Bestätigung:**<br>
Die Mitgliedschaft ist zunächst ausstehend, bis sie jemand akzeptiert. Wer das tut, steht unter [Durchführungen anbieten](Offer_Objects.de.md#what_is_offered_implementations). Die Option "Mit Bestätigung" gibt es nur bei Angeboten von Durchführungen, nicht bei Angeboten von Kursen und Gruppen.

* **Buchungsbeleg:**<br>
Mit der Option "E-Mail an Teilnehmer:in senden" erhält die buchende Person nach der Buchung den Buchungsbeleg per E-Mail.

* **Automatisches Buchen:**<br>
OpenOlat erstellt die Mitgliedschaft automatisch, wenn die Person den Kurs öffnet. Beim automatischen Buchen zeigt OpenOlat die Angebotsbeschreibung nicht, und Benutzer:innen sehen nur die Aktion "Öffnen". Verwenden Sie diese Option deshalb nicht zusammen mit anderen Angeboten.

* Auch bei sofort aktiver Mitgliedschaft (Durchführungen, Angebot mit Rechnung) akzeptieren Buchende in der Regel zuerst die Datenschutzbestimmungen und weitere Nutzungsbedingungen. In den Nutzungsbedingungen legen Sie bei Bedarf weitere Rahmenbedingungen fest.

* Eine Durchführung bieten Sie auch an, wenn noch unklar ist, ob sie stattfindet. Beim Erstellen des Angebots muss noch nicht einmal ein Kurs existieren. Einen eigenständigen Kurs bieten Sie dagegen im Kurs an, und das Angebot erscheint erst im Katalog, wenn der Kurs veröffentlicht ist.

* Mit einem Angebot "Zugangscode" buchen Benutzer:innen die Ressource mit einem Zugangscode. Sie erhalten eine entsprechende Mitgliedschaft, die ihnen den Zugang zur Ressource ermöglicht.

[zum Seitenanfang ^](#offer_create)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Angebotskonzepte >](index.de.md)<br>
[Gruppenadministration >](../../groups/Group_Administration/index.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../../learningresources/Course_Settings_Share/index.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Zugangskonfiguration / Freigabe >](../../learningresources/Access_configuration.de.md)<br>
[Bezahlung und Kreditpunkte >](Offer_Payment.de.md)<br>
[Lernpfadkurs - Überblick >](../../learningresources/Learning_path_course/index.de.md)<br>
[Rollen und Rechte: Gastzugang >](../guest_access.de.md)<br>
[Was kann angeboten werden? >](Offer_Objects.de.md)

**Weiterführend**<br>
[Stornierung >](Offer_Cancellation.de.md)<br>
[Katalog 2.0 - Angebote >](../../area_modules/catalog2.0_angebote.de.md)<br>
[Course Planner: Durchführungen >](../../area_modules/Course_Planner_Implementations/index.de.md)

[Zum Seitenanfang ^](#offer_create)
