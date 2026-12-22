# Zugangskonfiguration / Freigabe {: #access-configuration}

Damit Teilnehmende einen Kurs sehen und nutzen können, veröffentlichen Sie ihn und richten den Zugang ein. Beides legen Besitzer:innen der Lernressource fest: den Publikationsstatus im Menü "Status" der Toolbar, den Zugang im Tab "Freigabe" der Einstellungen.

## Status der Veröffentlichung [:octicons-tag-16:{ title="ab Release 13.0 (OO-3584)" }](https://track.frentix.com/issue/OO-3584){:target="_blank"}

Eine neu erstellte Lernressource hat den Publikationsstatus "Vorbereitung" und ist nur für ihre Besitzer:innen zugänglich. Im Menü "Status" der Toolbar ändern Sie den Status und machen die Lernressource weiteren Personen zugänglich:

![Status Vorbereitung auf der Schaltfläche, im geöffneten Menü Review, Freigabe Betreuer:innen, Veröffentlicht und Beendet](assets/access_configuration_course_status_v2_de.png){ class="thumbnail lightbox" title="Menü Status einer Lernressource" }

Publikationsstatus | Zugriff |
---|---|
Vorbereitung | Nur Besitzer:innen dieser Lernressource haben Zugriff. |
Review | Nur Besitzer:innen dieser Lernressource haben Zugriff. Der Status zeigt an, dass die Vorbereitung abgeschlossen ist und die Besitzer:innen die Inhalte vor der Freigabe überprüfen. |
Freigabe Betreuer:innen | Besitzer:innen und Betreuer:innen dieser Lernressource haben Zugriff. |
Veröffentlicht | Alle Mitglieder der Lernressource haben Zugriff. Der Kurs steht unter "Kurse" im Tab "Aktiv". |
Beendet | Die Zugriffsart der Mitglieder richtet sich nach der Einstellung für den Status "Beendet": "Nur-Lese-Zugriff" oder "Kein Zugriff", siehe [Kurszyklus: Beenden und löschen](#course_lifecycle). |

!!! info "Wichtig"

    Hat ein Kurs den Status "Vorbereitung", "Review" oder "Freigabe Betreuer:innen", erscheint er bei seinen Teilnehmenden unter `Kurse > In Vorbereitung`. Sie können ihn aber erst nach der Veröffentlichung öffnen, auch die Toolbar bleibt ihnen bis dahin verschlossen. Den Bereich "In Vorbereitung" schaltet die System-Administration im [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md#tab_settings) ein oder aus; voreingestellt ist er eingeschaltet.

Wer eine Lernressource nutzen darf, legen Sie im Tab "Freigabe" fest:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe"`

Die folgenden Abschnitte beschreiben die Optionen.

## Tab Freigabe

### Angebotsarten konfigurieren und Angebote erstellen

Ob Teilnehmende einen Kurs selbst buchen oder von Ihnen eingetragen werden, entscheiden Sie unter "Zugang für Teilnehmer:innen":<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe"`

![Einstellung Zugang für Teilnehmer:innen mit den Optionen Privat und Buchbare und offene Angebote, gewählt ist Buchbare und offene Angebote](assets/access_configuration_booking_v1_de.png){ class="shadow lightbox" title="Tab Freigabe der Kurseinstellungen · 2026.11.30" }

Mit "Privat" tragen Besitzer:innen oder Personen mit dem Recht zur Mitgliederverwaltung die Teilnehmenden selbst ein.

Mit "Buchbare und offene Angebote" buchen Teilnehmende den Kurs oder die Lernressource selbst. Je nach Angebot geben sie dafür einen Zugangscode ein.

[Details zum Tab "Freigabe" >](Course_Settings_Share/index.de.md)

### Lernressource verlassen [:octicons-tag-16:{ title="ab Release 10.2 (OO-1405)" }](https://track.frentix.com/issue/OO-1405) {: #leave_learning_resource}

Wer einen Kurs freiwillig belegt hat, möchte ihn oft auch selbst wieder verlassen können. Mit der Einstellung "Teilnehmer:innen können austreten" im Tab "Freigabe" legen Sie fest, ob und wann Teilnehmende das dürfen. Die Einstellung erscheint beim Verwendungszweck "Eigenständig", siehe [Kurseinstellungen - Tab Freigabe](Course_Settings_Share/index.de.md#sections_by_usage). Zur Wahl stehen:

* "Jederzeit": Teilnehmende können den Kurs jederzeit verlassen.
* "Nach Kursenddatum oder Status "Beendet"": Wurde ein Durchführungszeitraum festgelegt, dürfen Teilnehmende den Kurs nach Ablauf dieses Zeitraums verlassen. Unabhängig davon dürfen sie den Kurs verlassen, sobald er den Status "Beendet" hat. Ohne Durchführungszeitraum ist das Verlassen also erst im Status "Beendet" möglich. Bei sonstigen Lernressourcen heisst die Option "Status "Beendet"". [:octicons-tag-16:{ title="ab Release 20.3 (OO-9272)" }](https://track.frentix.com/issue/OO-9272)
* "Nie": Teilnehmende können den Kurs nicht selbst verlassen. Bei Bedarf tragen Besitzer:innen sie aus.

Welche Option bei neuen Lernressourcen voreingestellt ist, legt die System-Administration im [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md#allow_leaving_courses) fest. Ohne eigene Vorgabe ist es "Jederzeit".

Dürfen Teilnehmende den Kurs verlassen, wählen sie in der Kurs-Toolbar im Menü "Mein Kurs" den Eintrag "Kurs verlassen". Den gleichen Weg bietet die Infoseite im Kasten "Mein Kurs" mit der Schaltfläche "Kurs verlassen", siehe [Infoseite: Mein Kurs](General_Functions_Infopage/My_Course.de.md#leave_course).

![Eintrag Kurs verlassen im geöffneten Menü Mein Kurs der Kurs-Toolbar, abgesetzt unter einer Trennlinie](assets/toolbar_my_course_leave_menu_v1_de.png){ class="shadow lightbox" title="Menü Mein Kurs in der Kurs-Toolbar · 2026.10.20" }

### Administrative Freigabe {: #administrative-release}

Im Tab "Freigabe" ordnen Sie den Kurs im Feld "Administrative Freigabe" einer oder mehreren Organisationen zu. Davon hängt ab, wer in diesen Organisationen ausser den Mitgliedern auf den Kurs zugreift, etwa die Lernressourcenverwalter:innen. Was die einzelnen Rollen dürfen und welche Organisationen zur Auswahl stehen, beschreibt die Seite [Kurseinstellungen - Tab Freigabe](Course_Settings_Share/index.de.md#section_share_admin_access).

Die Autor:innen dieser Organisationen erhalten die Rechte, die Sie im Tab "Freigabe" unter "Autor:innen können" festlegen. Mit mindestens einem dieser Rechte finden sie die Lernressource ab dem Status "Review" im Autorenbereich.

Autor:innen können | Erklärung
:-----|:------------------
einbinden | Lernressourcen wie zum Beispiel Glossar, Formular, Video oder Test lassen sich in Kurse dieser Autor:innen einbinden. Bei Kursen heisst die Option "in Gruppen einbinden": Der Kurs lässt sich in Gruppen einbinden.
kopieren | Die Autor:innen können die Lernressource kopieren und die Kopie weiterverwenden und verändern.
Inhalt exportieren | Die Autor:innen können die Lernressource herunterladen und wieder in OpenOlat importieren.

!!! warning "Achtung"

    Die Optionen "einbinden" und "kopieren" eignen sich, wenn Sie eine Lernressource anderen Autor:innen als Vorlage oder gutes Beispiel bereitstellen möchten. Bei Kursen ist "in Gruppen einbinden" selten sinnvoll: Andere Autor:innen können den Kurs dann in ihre Gruppen einbinden, und die Mitglieder dieser Gruppen werden Mitglieder des Kurses. Vermeiden Sie es deshalb dort.

    Jedes dieser Rechte gilt für alle Autor:innen der Organisationen, denen der Kurs zugeordnet ist. Prüfen Sie deshalb vorher, ob Sie das wirklich wollen.



## Angebot / Angebote erstellen [:octicons-tag-16:{ title="ab Release 17.0 (OO-6141)" }](https://track.frentix.com/issue/OO-6141) {: #offer}

Sollen Teilnehmende einen Kurs selbst buchen, erstellen Sie dafür ein Angebot. Das ist möglich, sobald Sie unter "Zugang für Teilnehmer:innen" die Option "Buchbare und offene Angebote" gewählt haben. Den Abschnitt "Angebot" zeigt der Tab "Freigabe" nur bei Lernressourcen mit dem Verwendungszweck "Eigenständig", siehe [Kurseinstellungen - Tab Freigabe](Course_Settings_Share/index.de.md#sections_by_usage). [:octicons-tag-16:{ title="ab Release 18.2 (OO-7277)" }](https://track.frentix.com/issue/OO-7277)

![Bereich Angebot mit dem Button Angebot hinzufügen, einem Angebot Zugangscode und einem Angebot für Gäste mit dem Feld Externer Link - Gast und den Schaltflächen für Kopieren und QR-Code](assets/access_configuration_offers_v1_de.png){ class="shadow lightbox" title="Abschnitt Angebot im Tab Freigabe · 2026.11.09" }

Angebote sind unabhängig vom Publikationsstatus des Kurses im [Katalog](../area_modules/catalog2.0_angebote.de.md) sichtbar, sobald ihre Verfügbarkeit es zulässt (siehe unten, Abschnitt "Verfügbarkeit des Angebots steuern"). Im Angebot beschränken Sie unter "Freigegeben für" auf einzelne Organisationen oder Unterorganisationen, wer es sieht und bucht.

Ein Angebot legt fest, wer den Kurs oder die Lernressource unter welchen Bedingungen buchen kann. Buchen steht dabei für belegen, einschreiben oder einkaufen.

Klicken Sie auf "Angebot hinzufügen" und wählen Sie die Angebotsart.

!!! info "Wichtig"

    Einen Zugang für OpenOlat-Gäste (Personen ohne OpenOlat-Konto) können Sie nur in herkömmlichen Kursen einrichten, nicht in [Lernpfadkursen](Learning_path_course/index.de.md).

### Angebotsoptionen

Im Menü "Angebot hinzufügen" stehen diese Angebotsarten zur Wahl:

![Symbol Zugangscode](assets/key.png){ class="size24" } **Zugangscode**

Mit "Zugangscode" beschränken Sie die Buchung auf einen bestimmten Personenkreis. Nur wer den Code kennt, kann die Lernressource buchen. Den Code tragen Sie im Angebot im Feld "Zugangscode" ein. Die Besitzer:innen verteilen den Code ausserhalb von OpenOlat, etwa vorab per E-Mail oder bei Blended-Learning-Veranstaltungen an der Tafel. Die buchende Person gibt den Code einmal ein, vor dem ersten Öffnen des Kurses.

![Symbol Frei verfügbar](assets/gift.png){ class="size24" } **Frei verfügbar**

Wählen Sie diese Option, wenn keine weiteren Einschränkungen gelten. Alle OpenOlat-Benutzer:innen, für die das Angebot freigegeben ist, können die Lernressource buchen und nutzen. Die buchende Person wird Teilnehmer:in der Lernressource. Ist im Angebot "Automatisches Buchen" eingeschaltet, leitet OpenOlat die Person direkt in den Kurs, ohne dass sie im Buchungsdialog noch ausdrücklich bucht. Im Unterschied zu "Ohne Buchung" sehen die Besitzer:innen, wer den Kurs gebucht hat, unter `Kurs > Administration > Angebotsarten`, siehe [Angebotsarten](Offer_Types.de.md).

![Symbol PayPal Checkout](assets/cc-paypal.png){ class="size24" } **PayPal Checkout**

Mit "PayPal Checkout" ist die Buchung kostenpflichtig. Sie legen einen Betrag fest, den die buchende Person mit einem PayPal-Konto oder einer Kreditkarte (Visa/Mastercard) bezahlt. Die Option erscheint, sobald Systemadministrator:innen PayPal in der System-Administration [eingerichtet](../../manual_admin/administration/Payment_PayPal.de.md) haben: `Administration > Bezahlungsmodule > PayPal`. Welche Rolle Sie für ein Angebot "PayPal Checkout" brauchen, steht unter [Angebotskonzepte: PayPal](../basic_concepts/Offer_Concepts/Offer_Payment.de.md#offer_payed_paypal).

![Symbol Ohne Buchung](assets/notBooking.jpg){ class="size24" } **Ohne Buchung**

Mit diesem Angebot öffnen alle OpenOlat-Benutzer:innen, für die das Angebot freigegeben ist, den Kurs, ohne ihn zu buchen. Sie werden dabei nicht Mitglied und erscheinen deshalb nicht in der Mitgliederverwaltung.

![Symbol Gastzugang](assets/guest.jpg){ class="size24" } **Gastzugang**

Ein Angebot "Gastzugang" gibt es bei Kursen nur im herkömmlichen Kurs. Es gilt nur für Gäste und lässt sich nicht auf Unterorganisationen einschränken. So geben Sie den Kurs auch Personen ganz ohne OpenOlat-Konto frei. Eine Lernressource hat höchstens ein Angebot "Gastzugang": Sobald es besteht, bietet "Angebot hinzufügen" die Angebotsart nicht mehr an.

Das Angebot für Gäste zeigt im Feld "Externer Link - Gast" den Link, den Sie an Gäste weitergeben. Mit "In Zwischenablage kopieren" übernehmen Sie ihn in eine E-Mail, mit "QR-Code anzeigen" zeigen Sie ihn als QR-Code, siehe [Links kopieren und als QR-Code weitergeben](../basic_concepts/Navigation.de.md#url_field). Wie Gäste damit in den Kurs gelangen, beschreibt [Rollen und Rechte: Gastzugang](../basic_concepts/guest_access.de.md#course_level). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

### Details zur Angebotskonfiguration

Ein Angebot lässt sich zeitlich begrenzen: Wählen Sie unter "Verfügbar wenn" die Option "Benutzerdefinierte Bedingung" und setzen Sie ein Datum unter "Ab", "Bis" oder beiden, siehe [Verfügbarkeit des Angebots steuern](#offer_availability). Ohne Datum hängt die Verfügbarkeit nur vom Status ab. Sie können Angebote jederzeit nachträglich anpassen.

Sie können auch mehrere Angebote einrichten. Die buchende Person wählt dann zwischen ihnen, achten Sie deshalb auf aussagekräftige Beschreibungen. So kombinieren Sie zum Beispiel Zugangscodes für Personen aus unterschiedlichen Kontexten, oder Sie machen einen Kurs bis zu einem bestimmten Termin frei verfügbar und danach nur noch mit Zugangscode zugänglich.

!!! warning "Achtung"

    Ein Datum unter "Ab" oder "Bis" begrenzt nur die Buchung, nicht den Durchführungszeitraum der Lernressource. Wer eine Lernressource gebucht hat, steht in der Liste der Teilnehmenden. Ab diesem Zeitpunkt entscheidet allein diese Liste, ob die Person Zugang hat.

    Ein abgelaufenes Angebot ändert deshalb nichts an einer bestehenden Teilnahme. Als Besitzer:in können Sie jederzeit Personen zur Liste der Teilnehmenden hinzufügen oder daraus entfernen. Eine entfernte Person kann sich durch erneutes Buchen wieder eintragen.


Sie können Angebote jederzeit löschen. Bereits erstellte Buchungsaufträge bleiben davon unberührt.

### Verfügbarkeit des Angebots steuern [:octicons-tag-16:{ title="ab Release 21.0 (OO-9304)" }](https://track.frentix.com/issue/OO-9304) {: #offer_availability}

Die Verfügbarkeit stellen Sie im Angebot selbst ein. Klicken Sie auf "Angebot hinzufügen" und wählen Sie die Angebotsart, oder öffnen Sie ein bestehendes Angebot.

Zuoberst steht das Feld "Interne Bezeichnung". Der Name ist nur intern sichtbar und hilft Ihnen, mehrere Angebote derselben Lernressource auseinanderzuhalten. Darunter gliedert sich das Angebot in die Abschnitte "Katalog" (mit "Veröffentlicht in", "Freigegeben für" und "Verfügbar wenn") und "Mitgliedschaft" (mit "Buchungsbeleg", einer E-Mail an die buchende Person, und "Automatisches Buchen").

Im Abschnitt "Katalog" legen Sie mit der Einstellung "Verfügbar wenn" fest, wann das Angebot buchbar ist. Zur Wahl stehen:

* **Kursstatus "Veröffentlicht"** (Voreinstellung): Das Angebot ist buchbar, sobald der Kurs den Status "Veröffentlicht" hat.
* **"Benutzerdefinierte Bedingung"**: Sie legen die Bedingungen selbst fest.

Bei der benutzerdefinierten Bedingung erscheinen unter "Die Bedingungen sind erfüllt:" diese Felder:

* **"Status ist":** die Status, in denen das Angebot buchbar sein soll. Bei einem Kurs stehen "Vorbereitung", "Review", "Freigabe Betreuer:innen" und "Veröffentlicht" zur Wahl, mehrere gleichzeitig sind möglich. Wer vor der Veröffentlichung bucht, ist damit schon Teilnehmer:in und öffnet den Kurs, sobald er den Status "Veröffentlicht" hat.
* **"Ab" / "Bis":** grenzen den Verfügbarkeitszeitraum zusätzlich ein. Je Grenze wählen Sie einen Modus:
    * **"Statusgesteuert":** es gilt allein der gewählte Status, ohne Datumsgrenze.
    * **"Absolutes Datum":** ein festes Datum.
    * **"Relatives Datum":** ein Datum relativ zum Durchführungszeitraum. Über "Regel festlegen" bestimmen Sie den Abstand, zum Beispiel drei Tage vor dem Beginn des Durchführungszeitraums. Damit ein relatives Datum wirksam wird, muss der [Durchführungszeitraum](Course_Settings_Execution.de.md#execution_period) der Lernressource gesetzt sein.

![Verfügbar wenn auf Benutzerdefinierte Bedingung, Ab als relatives Datum drei Tage vor Beginn des Durchführungszeitraums](assets/access_configuration_offer_availability_v1_de.png){ class="shadow lightbox" title="Abschnitt Katalog eines Angebots" }

So wird ein Angebot beispielsweise erst kurz vor Kursbeginn buchbar oder schliesst automatisch einige Tage vor Kursende, ohne dass Sie feste Daten pflegen müssen.

Ob ein Angebot gerade buchbar ist, sehen Sie im Abschnitt "Angebot" rechts neben seinem Titel:

* "Buchbar": Die Bedingungen unter "Verfügbar wenn" sind erfüllt.
* "Geplant": Das Datum unter "Ab" ist noch nicht erreicht.
* "Beendet": Das Datum unter "Bis" ist vorbei. Der Publikationsstatus der Lernressource ändert sich dadurch nicht.
* "Nicht verfügbar": Die Lernressource hat keinen der Status, die das Angebot verlangt.

## Freigabeübersicht

Ob die Freigabe so wirkt wie gewollt, prüfen Sie am Ende des Tabs "Freigabe": `Kurs > Administration > Einstellungen > Tab "Freigabe"`. Die Freigabeübersicht zeigt auf einen Blick, wer auf den Kurs Zugriff hat und mit welchen Gruppen und mit welchen Durchführungen des Course Planner er verknüpft ist. Was die einzelnen Blöcke zeigen, beschreibt [Kurseinstellungen - Tab Freigabe](Course_Settings_Share/index.de.md#section_share_overview).

![Zugriff und Verwendung eines Kurses auf einen Blick: Anzahl Mitglieder, je administrative Rolle die Zahl der Personen mit ihrem Recht, die zugeordnete Gruppe und die Produktdurchführungen](assets/course_settings_share_overview_v3_de.png){ class="shadow lightbox" title="Freigabeübersicht im Tab Freigabe · 2026.12.22" }

## Kurszyklus: Beenden und löschen {: #course_lifecycle}

Ist ein Kurs vorbei, beenden oder löschen Sie ihn, auf Wunsch auch beides nacheinander.

Wenn Sie einen Kurs beenden, richtet sich der Zugriff der Kursmitglieder nach der Einstellung für den Status "Beendet": Bei "Nur-Lese-Zugriff" bleibt der Kurs im Lesemodus zugänglich, bei "Kein Zugriff" sehen die Teilnehmenden die Inhalte nicht mehr. Diese Voreinstellung gibt die System-Administration vor. Pro Kurs überschreiben Sie sie unter `Kurs > Administration > Einstellungen > Tab "Optionen"`, siehe [Kurseinstellungen - Tab Optionen](Course_Settings_Options.de.md). [:octicons-tag-16:{ title="ab Release 21.0 (OO-9298)" }](https://track.frentix.com/issue/OO-9298)

Alle Benutzerdaten bleiben bestehen. Im Menüpunkt "Kurse" steht der Kurs nicht mehr im Tab "Aktiv", sondern im Tab "Beendet" gleich nebenan.

![Menüpunkt Kurse, Tab "Beendet" mit einem beendeten Kurs: durchgestrichenes Symbol vor dem Titel und Hinweis "Dieser Kurs wurde beendet"](assets/access_configuration_courses_finished_v1_de.png){ class="shadow lightbox" title="Kurse, Tab Beendet" }

Im Autorenbereich erkennen Sie den beendeten Kurs am Status "Beendet" und am durchgestrichenen Kreis neben dem Kurssymbol.

Falls der Kurs wieder geöffnet werden soll, wählen Sie im Kurs im Menü "Status" der Toolbar einen anderen Status, zum Beispiel "Veröffentlicht".

### Kurs löschen

Unter `Kurs > Administration > Löschen` bzw. über das 3-Punkte-Menü ![Symbol Aktionsmenü](assets/Action%20menu.png) im Autorenbereich löschen Sie eine Lernressource. OpenOlat verschiebt sie in den Tab "Gelöscht", der wie ein Papierkorb funktioniert.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Modul Lernressource >](../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](Course_Settings_Share/index.de.md)<br>
[Infoseite: Mein Kurs >](General_Functions_Infopage/My_Course.de.md)<br>
[Katalog 2.0 - Angebote >](../area_modules/catalog2.0_angebote.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Angebotsarten >](Offer_Types.de.md)<br>
[PayPal Konfiguration >](../../manual_admin/administration/Payment_PayPal.de.md)<br>
[Angebotskonzepte >](../basic_concepts/Offer_Concepts/index.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Rollen und Rechte: Gastzugang >](../basic_concepts/guest_access.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](Course_Settings_Execution.de.md)<br>
[Kurseinstellungen - Tab Optionen >](Course_Settings_Options.de.md)

**Weiterführend**<br>
[Toolbar: Mein Kurs >](../learningresources/Toolbar_My_Course.de.md)<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)

[Zum Seitenanfang ^](#access-configuration)
