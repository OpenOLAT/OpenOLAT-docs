# Durchführungen: Katalog [:octicons-tag-16:{ title="ab Release 20.0 (OO-8236)" }](https://track.frentix.com/issue/OO-8236){:target="_blank"} {: #tab_catalog}

Soll man eine Durchführung im Katalog buchen können, erstellen Sie dafür ein [Angebot](../catalog2.0_angebote.de.md), wie für jeden Katalogeintrag.

Sie finden den Tab unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Katalog"`<br>
Der Tab erscheint nur bei der Durchführung selbst, nicht bei ihren untergeordneten Elementen. Ausserdem müssen in der System-Administration die Zugangskontrolle und der Katalog V2 eingeschaltet sein.

Bei den Angebotsarten "Frei verfügbar" und "Zugangscode" legen Sie im Angebot mit dem Schalter "Stornierbar" fest, ob Teilnehmende ihre Buchung selbst stornieren dürfen, jederzeit oder nur bis zum Beginndatum, siehe [Angebotskonzepte: Stornierung](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}

Der Teilbereich "Angebote" zeigt von oben nach unten die Übersicht, die Einstellungen, die Angebote mit dem Button "Angebot hinzufügen" und die Formulare für Buchungsaufträge.

![Die Übersicht, der Abschnitt Einstellungen und die Angebote einer Durchführung mit dem Button Angebot hinzufügen](../assets/course_planner_implementations_tab_catalog1_v2_de.png){ class="shadow lightbox" title="Teilbereich Angebote im Tab Katalog · 2026.09.28" }

Um potenzielle Teilnehmer:innen auf ein Angebot im Katalog aufmerksam zu machen, verschicken Sie einen Direktlink auf das Angebot, zum Beispiel per E-Mail. Sie finden die Links in der Übersicht der Angebote, Zeile "Zugang", Link "Links" (je Durchführung im Tab Katalog). Der Dialog "Links" führt je einen Direktlink für den externen und den internen Katalog. Neben jedem Link stehen die Schaltflächen "In Zwischenablage kopieren" und "QR-Code anzeigen", siehe [Links kopieren und als QR-Code weitergeben](../../basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

![Dialog Links mit je einem Direktlink für den externen und den internen Katalog, je mit den Schaltflächen zum Kopieren und für den QR-Code; beim externen Katalog ist der QR-Code eingeblendet](../assets/course_planner_implementations_tab_catalog3_v3_de.png){ class="shadow lightbox" title="Dialog Links im Tab Katalog · 2026.11.09" }

## Einstellungen {: #tab_catalog_settings}

Im Abschnitt "Einstellungen" unter der Übersicht legen Sie fest, ob jede Teilnahme an dieser Durchführung über ein Angebot gebucht sein muss und wie weit vorne die Durchführung im Katalog erscheint.

- **Buchung**: Die Einstellung legt fest, ob beim Hinzufügen von Teilnehmer:innen im Course Planner zwingend eine Buchung über ein Angebot nötig ist. Mit "Ohne Buchungsauftrag zulässig" (Standard) bietet der Assistent im Tab Mitglieder auch die Aufnahme ohne Angebot an. Mit "Buchungsauftrag erforderlich" fehlt diese Möglichkeit, jede Aufnahme läuft über ein Angebot. Die Einstellung gilt für die ganze Durchführung, nicht für ein einzelnes Angebot.
- **Katalog-Priorität bei Sortierung**: Die Priorität bestimmt, wie weit vorne ein Angebot im Katalog erscheint. Über den Button "Bearbeiten" neben dem Wert passen Sie sie an. Die Zeile erscheint nur, wenn die "Sortierung nach Priorität" in der System-Administration eingeschaltet ist: `Administration > Module > Katalog > Segment "Einstellungen"`. [Mehr zur Sortierung nach Priorität >](../catalog2.0_sort_offers.de.md#sorting_microsites_define_priority)

![Die Auswahl Buchung mit Ohne Buchungsauftrag zulässig und Buchungsauftrag erforderlich, darunter die Katalog-Priorität bei Sortierung mit dem Button Bearbeiten](../assets/course_planner_implementations_tab_catalog_settings_v1_de.png){ class="shadow lightbox" title="Abschnitt Einstellungen im Tab Katalog · 2026.09.28" }

## Formulare für Buchungsaufträge [:octicons-tag-16:{ title="ab Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #booking_order_forms}

Braucht eine Durchführung beim Buchen mehr als Name und Rechnungsadresse, etwa Essenswünsche, Vorkenntnisse oder eine Mitgliedernummer, holen Formulare diese Informationen beim Buchen eines Angebots ein. Pro Angebot legen Sie fest, welche Formulare zum Einsatz kommen und in welcher Reihenfolge. So kann ein Angebot für Berufstätige andere Fragen stellen als ein Angebot derselben Durchführung für Studierende. Die Antworten liegen danach an drei Orten: beim Formular in der Durchführung, beim [Buchungsauftrag](#tab_catalog_booking_orders) und bei der Mitgliedschaft der Person, siehe [Antworten ansehen und exportieren](#booking_order_forms_answers).

Ein Formular kommt in zwei Stufen zum Einsatz. Zuerst fügen Sie es der Durchführung hinzu, danach schalten Sie es im einzelnen Angebot ein. Beim Buchen verlangt wird es erst in diesem zweiten Schritt.

Als Formular dient eine [Formular-Lernressource](../../learningresources/Form/index.de.md). Den Abschnitt gibt es nur bei Durchführungen im Course Planner. Formulare richten Sie in allen Angebotsarten ausser PayPal Checkout ein. Formulare hinzufügen, verwenden und entfernen können alle, die die Durchführung bearbeiten dürfen; die Rollen nennt die [Rechte-Matrix](../Course_Planner/index.de.md#rights_matrix).

### Formular hinzufügen {: #booking_order_forms_add}

Den Abschnitt "Formulare für Buchungsaufträge" finden Sie unterhalb der Angebote:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Formulare für Buchungsaufträge > Formular hinzufügen`

Der Dialog "Formular auswählen" öffnet in der Ansicht "Meine Formulare"; weitere Formulare finden Sie unter "Alle", "Für mich freigegeben" und "Suchen", siehe [Lernressource auswählen](../../learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource). Klicken Sie auf die Zeile des Formulars und dann auf "Auswählen". [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-7574)" }](https://track.frentix.com/issue/OO-7574){:target="_blank"} Zur Auswahl stehen Formular-Lernressourcen jedes [Verwendungszwecks](../../learningresources/Course_Settings_Share/index.de.md#section_usage). Fehlt dem gewählten Formular der Status "Veröffentlicht" oder der Verwendungszweck "Einbindung", empfiehlt ein Tipp im Dialog diese Einstellungen; mit "Auswählen" übernehmen Sie das Formular trotzdem. [:octicons-tag-16:{ title="ab Release 21.2.1 (OO-10202)" }](https://track.frentix.com/issue/OO-10202){:target="_blank"}

Das gewählte Formular steht danach allen Angeboten der Durchführung zur Verfügung.

![Die Formulare mit Schrittname, Position je Angebot und den Zählern je Status, dazu Daten exportieren und Formular hinzufügen](../assets/course_planner_implementations_tab_catalog_forms_v1_de.png){ class="shadow lightbox" title="Abschnitt Formulare für Buchungsaufträge im Tab Katalog · 2026.09.28" }

Die Tabelle führt je Formular:

- **Titel** und "Kennzeichen" der Formular-Lernressource.
- **Schrittname**: die Beschriftung, unter der das Formular beim Buchen als Schritt erscheint. Beim Hinzufügen übernimmt OpenOlat den Titel des Formulars. Ein Klick auf den Schrittnamen öffnet "Schrittname bearbeiten"; das Feld verlangt einen Text.
- **Angebot**: je Angebot der Durchführung eine Spalte, beschriftet mit der internen Bezeichnung des Angebots oder ersatzweise mit der Angebotsart. Verwendet das Angebot das Formular, steht dort seine Position.
- **#Offen, #Abgeschlossen, #Storniert**: die Anzahl der Formulare je Status. "Offen" ist ein Formular, das zu einem Buchungsauftrag gehört und auf das Ausfüllen wartet. "Abgeschlossen" ist ein ausgefülltes Formular. "Storniert" wird ein Formular, wenn sein Buchungsauftrag storniert wird.

Die Ansicht "Verwendet" zeigt die Formulare, die mindestens ein Angebot verwendet, die Ansicht "Nicht verwendet" die übrigen. Unter den 3 Punkten am Zeilenende öffnet "Formular öffnen" die Formular-Lernressource, "Formular entfernen" nimmt das Formular aus der Durchführung, siehe [Formular deaktivieren oder entfernen](#booking_order_forms_remove).

### Formular im Angebot verwenden {: #booking_order_forms_offer}

Damit ein Formular beim Buchen verlangt wird, schalten Sie es im Angebot ein. Öffnen Sie dazu das Angebot zum Bearbeiten. Hat die Durchführung Formulare, zeigt der Dialog den Abschnitt "Formulare für Buchungsaufträge". Dort legen Sie fest, welche Formulare für das Angebot verwendet werden und in welcher Reihenfolge.

- **Verwenden**: Der Schalter nimmt das Formular in dieses Angebot auf. Er steht zunächst auf aus.
- **Position**: Mit den Pfeilen bestimmen Sie die Reihenfolge der verwendeten Formulare und damit die Reihenfolge der Schritte beim Buchen.
- **Titel, Kennzeichen und Schrittname** dienen der Orientierung. Den Schrittnamen ändern Sie in der Tabelle der Durchführung.

OpenOlat übernimmt die Änderungen, wenn Sie das Angebot speichern.

![Zwei verwendete Formulare mit eingeschaltetem Schalter Verwenden und den Pfeilen für die Position, darunter ein nicht verwendetes Formular](../assets/course_planner_implementations_offer_forms_v1_de.png){ class="shadow lightbox" title="Abschnitt Formulare für Buchungsaufträge im Dialog eines Angebots · 2026.09.28" }

Haben bereits Personen das Angebot gebucht, legt OpenOlat beim Einschalten für ihre Buchungsaufträge je ein Formular mit dem Status "Offen" an. Diese Personen zählen unter "#Offen", bis jemand das Formular über "Formular bearbeiten" ausfüllt.

### Formulare beim Buchen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"} {: #booking_order_forms_booking}

Bucht eine Person ein Angebot, das Formulare verwendet, führt OpenOlat sie durch einen Assistenten. Jedes Formular ist ein eigener Schritt, beschriftet mit dem Schrittnamen und in der Reihenfolge der Position. Das gilt für die Angebotsarten Frei verfügbar, Zugangscode und Rechnung. Die Buchung ist erst abgeschlossen, wenn alle Formulare ausgefüllt sind; die Antworten stehen danach mit dem Status "Abgeschlossen" beim Buchungsauftrag. Auch beim [Hinzufügen von Teilnehmer:innen](Members.de.md#add_members) im Tab Mitglieder erscheinen die Formulare des gewählten Angebots als Schritte. Wie die buchende Person den Assistenten durchläuft, beschreibt [Buchung mit Formularen als Assistent](../catalog2.0_angebote.de.md#offer_booking_wizard).

### Antworten ansehen und exportieren {: #booking_order_forms_answers}

Klappen Sie in der Tabelle der Durchführung die Zeile eines Formulars auf, erscheinen alle Personen mit Angebot, Buchungsauftrag, Status und Abgabedatum. Die Ansichten "Offen", "Abgeschlossen" und "Storniert" und der Filter "Status" grenzen die Liste ein. "Formular öffnen" öffnet die Formular-Lernressource in einem neuen Browser-Tab, "Exportieren" lädt die Antworten dieses einen Formulars herunter. Ist die [Debitorennummer](../../../manual_admin/administration/Modules_Organisations.de.md#customer_number) eingeschaltet, blenden Sie über "Spalten auswählen" die Spalte "Benutzer:in Deb.-Nr." mit der Debitorennummer der Person ein.

![Die aufgeklappte Zeile eines Formulars mit den Personen, ihrem Angebot, Buchungsauftrag, Status und Abgabedatum und den Ansichten Offen, Abgeschlossen und Storniert](../assets/course_planner_implementations_tab_catalog_forms_details_v1_de.png){ class="shadow lightbox" title="Aufgeklapptes Formular im Abschnitt Formulare für Buchungsaufträge · 2026.09.28" }

"Formular ansehen" zeigt das ausgefüllte Formular. Darüber stehen die Durchführung und die Person sowie Angebot, Buchungsauftrag, Abgabedatum und Status. "Formular bearbeiten" unter den 3 Punkten korrigiert die Antworten, solange das Formular den Status "Offen" oder "Abgeschlossen" hat. Ein storniertes Formular lässt sich nur ansehen.

![Ein ausgefülltes Formular, darüber die Durchführung und die Person sowie Angebot, Buchungsauftrag, Abgabedatum und Status](../assets/course_planner_implementations_form_view_v1_de.png){ class="shadow lightbox" title="Ansicht eines ausgefüllten Formulars · 2026.09.28" }

"Daten exportieren" oberhalb der Tabelle lädt die Antworten aller angezeigten Formulare herunter. Je Formular entsteht eine Excel-Datei mit den Blättern "Antwort - Abgeschlossen" und "Antwort - Alle". Bei mehreren Formularen, bei einem Formular mit dem Element "Datei hochladen" oder bei konfiguriertem PDF-Service erhalten Sie eine ZIP-Datei. Sie enthält die Excel-Dateien, die hochgeladenen Dateien und bei konfiguriertem PDF-Service jedes Formular als PDF.

Dieselben Formulare mit Status und Abgabedatum führen auch die Detailansicht eines [Buchungsauftrags](#tab_catalog_booking_orders) und die Detailansicht einer [Mitgliedschaft](Members.de.md#tab_members).

### Formular deaktivieren oder entfernen {: #booking_order_forms_remove}

Ein Formular lässt sich auf zwei Arten aus dem Buchen nehmen. Sie unterscheiden sich darin, was mit den abgegebenen Formularen geschieht:

- **Verwenden ausschalten** im Dialog des Angebots: Das Formular wird bei der Buchung dieses Angebots nicht mehr verwendet. Die abgegebenen Formulare bleiben bestehen. Liegen bereits abgegebene Formulare vor, bestätigen Sie den Schritt im Dialog "Formular deaktivieren".
- **Formular entfernen** in der Tabelle der Durchführung: Das Formular verlässt die Durchführung und alle ihre Angebote. OpenOlat löscht die abgegebenen Formulare.

!!! danger "Achtung"
    "Formular entfernen" löscht alle abgegebenen Formulare dieses Formulars. Sollen die Antworten erhalten bleiben, schalten Sie stattdessen "Verwenden" in den Angeboten aus oder exportieren Sie die Daten vorher.

## Buchungsaufträge [:octicons-tag-16:{ title="ab Release 20.0 (OO-8318)" }](https://track.frentix.com/issue/OO-8318){:target="_blank"} {: #tab_catalog_booking_orders}

Hat die Durchführung Angebote, finden Sie die Buchungsaufträge und ihre Details im Tab "Katalog" im Teilbereich "Buchungsaufträge".

Tabs und Filter grenzen die Liste ein:

- **Tabs nach Status:** "Alle", "Offen", "Erledigt", "Bezahlt", "Storniert" und "Fehler"
- **Tabs für Rechnungen:** "Angepasster Preis" zeigt die Aufträge, deren Preis oder Stornogebühr vom Angebot abweicht, etwa nach "Preis ändern". "Adressvorschlag" zeigt die Aufträge, deren Rechnungsadresse die Person beim Buchen mit "Andere Organisationsadresse" selbst eingegeben hat, statt eine hinterlegte Adresse ihrer Organisation zu wählen. Beide Tabs erscheinen, wenn die Angebotsart Rechnung in der System-Administration verfügbar ist.
- **Filter:** "Status", Angebotsart ("Angebotstyp") und "Angebot"

Was die Status bedeuten, welcher Tab welche Status zeigt und was bei welchem Status zu tun ist, beschreibt [Angebotsarten: Status der Buchungsaufträge](../../learningresources/Offer_Types.de.md#order_status). Hat die Person beim Buchen einen Kommentar eingegeben, steht in ihrer Zeile ein Notiz-Symbol ("Kommentar Teilnehmer:in"). Ein Klick darauf öffnet den Kommentar.

Mit "Buchungsaufträge herunterladen" erhalten Sie alle Buchungsaufträge der Durchführung als Excel-Datei. Spalten, Voraussetzungen und Aufbau der Datei beschreibt [Reports: Buchungsaufträge](../Reports_BookingOrders.de.md#file_structure).

![Der Button Buchungsaufträge herunterladen, Tabs und Filter nach Status, Angebotstyp und Angebot, dazu ein Notiz-Symbol für den Kommentar der Teilnehmer:in](../assets/course_planner_implementations_tab_catalog2_v2_de.png){ class="shadow lightbox" title="Teilbereich Buchungsaufträge im Tab Katalog · 2026.09.30" }

Bei Aufträgen über "Rechnung" bietet das Menü am Ende der Zeile Aktionen, die vom Status des Auftrags abhängen:

- **Status "Offen":** "Buchungsauftrag ausbuchen". Hat der Auftrag einen Preis, kommen «Auf "Bezahlt" setzen» und "Preis ändern" dazu. Liegt eine Rechnungsadresse oder ein Adressvorschlag vor, ändern Sie die Adresse mit "Rechnungsadresse ändern".
- **Status "Bezahlt":** «Auf "Offen" setzen», bei einem Auftrag mit Preis
- **Stornierter Auftrag mit Stornogebühr:** "Stornogebühr ändern"

Mehrere Aufträge über "Rechnung" setzen Sie auf einmal um: Markieren Sie die Aufträge und klicken Sie auf «Auf "Bezahlt" setzen» oder «Auf "Offen" setzen».

Verlangt das gebuchte Angebot Formulare, führt die Detailansicht eines Buchungsauftrags den Abschnitt "Formulare für Buchungsaufträge" mit Titel, Kennzeichen, Schrittname, Status und Abgabedatum. Dort lassen sich die Formulare ansehen und, solange ihr Status "Offen" oder "Abgeschlossen" ist, bearbeiten.

Für die Buchhaltung führt die Tabelle die Debitorennummer der Person in der Spalte "Benutzer:in Deb.-Nr." und, wenn die Angebotsart Rechnung in der System-Administration verfügbar ist, die Nummer der Rechnungsadresse in der Spalte "Rechnung Deb.-Nr." rechts neben der Spalte "Rechnungsadresse". Beide Spalten sind ausgeblendet, Sie blenden sie über "Spalten auswählen" ein. Die Nummer der Organisation, zu der die Rechnungsadresse gehört, enthält die Excel-Datei von "Buchungsaufträge herunterladen". Was die drei Nummern unterscheidet, beschreibt [Durchführungen: Mitglieder](Members.de.md#customer_numbers). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9877)" }](https://track.frentix.com/issue/OO-9877){:target="_blank"}

Unter "Spalten auswählen" steht "Benutzer:in Deb.-Nr.", sobald das Attribut Debitorennummer im Verwendungskontext mit der Beschreibung "Booking list" aufgenommen ist. Das erledigen Systemadministrator:innen, siehe [Benutzer:innen-Attribute: Verwendungskontexte](../../../manual_admin/administration/Customizing_User_Properties.de.md#user_properties_context_edit):<br>
`Administration > Customizing > Benutzer:innen-Attribute > Tab "Verwendungskontexte"`

Hat ein Buchungsauftrag eine Rechnungsadresse mit erfasster Debitorennummer, zeigt seine Detailansicht die Nummer als erste Zeile der Rechnungsadresse, beschriftet mit "Deb.-Nr.:".

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Katalog 2.0 - Angebote >](../catalog2.0_angebote.de.md)<br>
[Stornierung >](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md)<br>
[Navigation >](../../basic_concepts/Navigation.de.md)<br>
[Katalog 2.0 - Sortierung/Reihenfolge >](../catalog2.0_sort_offers.de.md)<br>
[Formulare - Übersicht >](../../learningresources/Form/index.de.md)<br>
[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Kursbausteine im Kurseditor >](../../learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../../learningresources/Course_Settings_Share/index.de.md)<br>
[Durchführungen: Mitglieder >](Members.de.md)<br>
[Modul Organisationen (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Reports: Buchungsaufträge >](../Reports_BookingOrders.de.md)<br>
[Customizing: Benutzer:innen-Attribute (Administrationshandbuch) >](../../../manual_admin/administration/Customizing_User_Properties.de.md)

**Weiterführend**<br>
[Course Planner: Durchführungen >](index.de.md)<br>
[Der Formulareditor >](../../learningresources/Form_Editor/index.de.md)

[Zum Seitenanfang ^](#tab_catalog)
