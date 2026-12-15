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
- **Katalog-Priorität bei Sortierung**: Die Priorität bestimmt, wie weit vorne ein Angebot im Katalog erscheint. Über den Button "Bearbeiten" neben dem Wert passen Sie sie an. Die Zeile erscheint nur, wenn die "Sortierung nach Priorität" in der System-Administration eingeschaltet ist: `Administration > Module > Katalog > Tab "Einstellungen"`. [Mehr zur Sortierung nach Priorität >](../catalog2.0_sort_offers.de.md#sorting_microsites_define_priority)

![Die Auswahl Buchung mit Ohne Buchungsauftrag zulässig und Buchungsauftrag erforderlich, darunter die Katalog-Priorität bei Sortierung mit dem Button Bearbeiten](../assets/course_planner_implementations_tab_catalog_settings_v1_de.png){ class="shadow lightbox" title="Abschnitt Einstellungen im Tab Katalog · 2026.09.28" }

## Formulare für Buchungsaufträge [:octicons-tag-16:{ title="ab Release 21.1 (OO-9724)" }](https://track.frentix.com/issue/OO-9724){:target="_blank"} {: #booking_order_forms}

Braucht eine Durchführung beim Buchen mehr als Name und Rechnungsadresse, etwa Essenswünsche, Vorkenntnisse oder eine Mitgliedernummer, holen Formulare diese Informationen beim Buchen eines Angebots ein. Pro Angebot legen Sie fest, welche Formulare zum Einsatz kommen und in welcher Reihenfolge. So kann ein Angebot für Berufstätige andere Fragen stellen als ein Angebot derselben Durchführung für Studierende. Die Antworten liegen danach an drei Orten: beim Formular in der Durchführung, beim Buchungsauftrag und bei der Mitgliedschaft der Person.

Als Formular dient eine [Formular-Lernressource](../../learningresources/Form/index.de.md). Den Abschnitt gibt es nur bei Durchführungen im Course Planner, nicht bei Angeboten eines Kurses oder einer anderen Lernressource. Angebote der Angebotsart PayPal Checkout verwenden keine Formulare. Formulare hinzufügen, verwenden und entfernen können alle, die die Durchführung bearbeiten dürfen; die Rollen nennt die [Rechte-Matrix](../Course_Planner/index.de.md#rights_matrix).

Ein Formular kommt in zwei Stufen zum Einsatz. Zuerst fügen Sie es der Durchführung hinzu, danach schalten Sie es im einzelnen Angebot ein. Ein hinzugefügtes Formular allein wird beim Buchen noch nicht verlangt.

### Formular hinzufügen {: #booking_order_forms_add}

Den Abschnitt "Formulare für Buchungsaufträge" finden Sie unterhalb der Angebote:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Angebote > Button "Formular hinzufügen"`

Zur Auswahl stehen Formular-Lernressourcen mit dem Verwendungszweck "Einbindung", auf die Sie im Autorenbereich zugreifen können. Der Dialog öffnet mit Ihren "Favoriten"; alle anderen Formulare finden Sie unter "Meine Einträge" oder "Suche". Das gewählte Formular steht danach allen Angeboten der Durchführung zur Verfügung, verwendet wird es noch in keinem.

![Die Formulare mit Schrittname, Position je Angebot und den Zählern je Status, dazu Daten exportieren und Formular hinzufügen](../assets/course_planner_implementations_tab_catalog_forms_v1_de.png){ class="shadow lightbox" title="Abschnitt Formulare für Buchungsaufträge im Tab Katalog · 2026.09.28" }

Die Tabelle führt je Formular:

- **Titel** und "Kennzeichen" der Formular-Lernressource.
- **Schrittname**: die Beschriftung, unter der das Formular beim Buchen als Schritt erscheint. Beim Hinzufügen übernimmt OpenOlat den Titel des Formulars. Ein Klick auf den Schrittnamen öffnet "Schrittname bearbeiten"; das Feld darf nicht leer bleiben.
- **Angebot**: je Angebot der Durchführung eine Spalte, beschriftet mit der internen Bezeichnung des Angebots oder, wenn keine gesetzt ist, mit der Angebotsart. Verwendet das Angebot das Formular, steht dort seine Position.
- **#Offen, #Abgeschlossen, #Storniert**: die Anzahl der Formulare je Status. "Offen" ist ein Formular, das zu einem Buchungsauftrag gehört, aber noch nicht ausgefüllt ist. "Abgeschlossen" ist ein ausgefülltes Formular. "Storniert" wird ein Formular, wenn sein Buchungsauftrag storniert wird.

Die Ansichten "Verwendet" und "Nicht verwendet" grenzen die Liste auf Formulare ein, die mindestens ein Angebot verwendet oder keines. Unter den 3 Punkten am Zeilenende öffnet "Formular öffnen" die Formular-Lernressource, "Formular entfernen" nimmt das Formular aus der Durchführung.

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

Die Tabs "Alle", "Offen", "Erledigt", "Bezahlt", "Storniert" und "Fehler" sowie die Filter "Status", "Angebotstyp" und "Angebot" grenzen die Liste ein. Ist die Angebotsart Rechnung verfügbar, kommen die Tabs "Angepasster Preis" und "Adressvorschlag" dazu. "Angepasster Preis" zeigt die Aufträge, deren Preis oder Stornogebühr vom Angebot abweicht, etwa nach "Preis ändern". "Adressvorschlag" zeigt die Aufträge, deren Rechnungsadresse die Person beim Buchen mit "Andere Organisationsadresse" selbst eingegeben hat, statt eine hinterlegte Adresse ihrer Organisation zu wählen. Was die Status bedeuten, welcher Tab welche Status zeigt und was bei welchem Status zu tun ist, beschreibt [Angebotsarten: Status der Buchungsaufträge](../../learningresources/Offer_Types.de.md#order_status). Mit "Buchungsaufträge herunterladen" erhalten Sie die Buchungsaufträge der Durchführung als Excel-Datei. Sie enthält dieselben Spalten mit denselben Voraussetzungen wie der [Report Buchungsaufträge](../Reports_BookingOrders.de.md), bei eingeschalteter [Debitorennummer](../../../manual_admin/administration/Modules_Organisations.de.md#customer_number) also auch die drei Spalten zur Debitorennummer. Anders als die Datei aus einer Reportvorlage enthält sie alle Buchungsaufträge der Durchführung ohne Einschränkung auf einen Zeitraum und kein Arbeitsblatt "Zusatzinformationen", siehe [Aufbau der Datei](../Reports_BookingOrders.de.md#file_structure).

![Der Button Buchungsaufträge herunterladen, Tabs und Filter nach Status, Angebotstyp und Angebot, dazu ein Notiz-Symbol für den Kommentar der Teilnehmer:in](../assets/course_planner_implementations_tab_catalog2_v2_de.png){ class="shadow lightbox" title="Teilbereich Buchungsaufträge im Tab Katalog · 2026.09.30" }

Das Menü am Ende einer Zeile steht bei Aufträgen über "Rechnung" und bietet je nach Status des Auftrags andere Aktionen. Bei einem Auftrag im Status "Offen" mit Preis sind das «Auf "Bezahlt" setzen» und "Preis ändern", bei einem Auftrag im Status "Bezahlt" «Auf "Offen" setzen». Hat der Auftrag keinen Preis, fehlen diese Aktionen. Liegt eine Rechnungsadresse oder ein Adressvorschlag vor, ändern Sie bei einem Auftrag im Status "Offen" mit "Rechnungsadresse ändern" die Adresse. "Buchungsauftrag ausbuchen" steht bei jedem Auftrag im Status "Offen" zur Verfügung, "Stornogebühr ändern" bei einem stornierten Auftrag mit Stornogebühr. Markieren Sie mehrere Aufträge, setzen Sie die Aufträge über "Rechnung" darunter mit den Buttons «Auf "Bezahlt" setzen» oder «Auf "Offen" setzen» auf einmal um.

Verlangt das gebuchte Angebot Formulare, führt die Detailansicht eines Buchungsauftrags den Abschnitt "Formulare für Buchungsaufträge" mit Titel, Kennzeichen, Schrittname, Status und Abgabedatum. Dort lassen sich die Formulare ansehen und, solange ihr Status "Offen" oder "Abgeschlossen" ist, bearbeiten.

Für die Buchhaltung führt die Tabelle die Debitorennummer der Person in der Spalte "Benutzer:in Deb.-Nr." und, wenn die Angebotsart Rechnung in der System-Administration verfügbar ist, die Nummer der Rechnungsadresse in der Spalte "Rechnung Deb.-Nr." rechts neben der Spalte "Rechnungsadresse". Beide Spalten sind ausgeblendet, Sie blenden sie über "Spalten auswählen" ein. Die Nummer der Organisation, zu der die Rechnungsadresse gehört, enthält die Excel-Datei von "Buchungsaufträge herunterladen". Was die drei Nummern unterscheidet, beschreibt [Durchführungen: Mitglieder](Members.de.md#customer_numbers). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9877)" }](https://track.frentix.com/issue/OO-9877){:target="_blank"}

Steht "Benutzer:in Deb.-Nr." nicht unter "Spalten auswählen", fehlt das Attribut Debitorennummer im Verwendungskontext mit der Beschreibung "Booking list". Systemadministrator:innen nehmen es dort auf, siehe [Benutzer:innen-Attribute: Verwendungskontexte](../../../manual_admin/administration/Customizing_User_Properties.de.md#user_properties_context_edit):<br>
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
[Durchführungen: Mitglieder >](Members.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Reports: Buchungsaufträge >](../Reports_BookingOrders.de.md)<br>
[Modul Organisationen (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Customizing: Benutzer:innen-Attribute (Administrationshandbuch) >](../../../manual_admin/administration/Customizing_User_Properties.de.md)

**Weiterführend**<br>
[Course Planner: Durchführungen >](index.de.md)

[Zum Seitenanfang ^](#tab_catalog)
