# Datenschutz {: #data_protection}

Die seit dem 25. Mai 2018 gültige Datenschutz-Grundverordnung (DSGVO) der EU
regelt den Schutz der Daten von Benutzer:innen. Zwei ihrer Anforderungen erfüllen
Sie in OpenOlat mit eigenen Werkzeugen: Sie exportieren die gespeicherten Daten
einer Person, und Sie löschen Konten samt ihren Daten.

## Löschen von Benutzer:innen und Benutzerdaten [:octicons-tag-16:{ title="ab Release 12.5 (OO-3476)" }](https://track.frentix.com/issue/OO-3476) {: #deletion_overview}

Konten löschen Administrator:innen über die [Benutzerverwaltung](index.de.md). Zusätzlich löscht OpenOlat Konten selbst, wenn Systemadministrator:innen das im automatischen Kontolebenszyklus eingestellt haben.

Beim Löschen wird ein Konto nicht aus der Datenbank entfernt, sondern anonymisiert. Der Anmeldename wird durch eine anonyme Kennung ersetzt, die Profildaten werden geleert. Bei Personen mit einer administrativen Rolle bleiben Vorname und Nachname erhalten, damit ihre Aktionen nachvollziehbar bleiben. Welche Rollen das sind, listet die Seite [Benutzer:in löschen](Delete_User.de.md#name_retention) auf.

Welche Daten dabei gelöscht, anonymisiert oder erhalten werden, zeigt die Tabelle auf der Seite [Benutzer:in löschen](Delete_User.de.md#del_properties) im Detail.

Einträge im Audit-Log der REST-API, die eine gelöschte Person betreffen, bleiben erhalten, bis die dort eingestellte Aufbewahrung sie löscht, siehe [REST-API: Audit-Log](../administration/REST_API.de.md#audit-log).

[Zum Seitenanfang ^](#data_protection)

---


## Automatischer Kontolebenszyklus [:octicons-tag-16:{ title="ab Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460) {: #account_lifecycle}

Der automatische Kontolebenszyklus ist das Instrument für die fristgerechte Löschung. Er läuft in zwei Schritten: Deaktivierung und Löschung. Die Deaktivierung richtet sich nach der letzten Anmeldung, die Löschung nach der Zeit seit der Deaktivierung. Unabhängig davon deaktiviert der Kontoablauf ein Konto an seinem hinterlegten Ablaufdatum. Die Fristen und die Benachrichtigungen zu jedem Schritt legt die System-Administration fest:<br>
`Administration > Lebenszyklen > Konto`

Die Deaktivierung sperrt nur die Anmeldung. Das Konto bleibt mit allen Daten erhalten und lässt sich reaktivieren. Erst die Löschung anonymisiert das Konto und entfernt Daten. Ob OpenOlat auch die Löschung automatisch ausführt oder ob Administrator:innen sie manuell auslösen, legt der Schalter "Inaktive Konten löschen" fest. Wie die manuelle Löschung geht, beschreibt die Seite [Benutzer:in löschen](Delete_User.de.md#delete_user_var2).

[Details zum automatischen Kontolebenszyklus >](../administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)

[Zum Seitenanfang ^](#data_protection)

---


## Export von Benutzerdaten [:octicons-tag-16:{ title="ab Release 12.5 (OO-3489)" }](https://track.frentix.com/issue/OO-3489) {: #export_user_data}

Für jedes Konto lässt sich ein Export der in OpenOlat hinterlegten Benutzerdaten erstellen. Der Export dient einzig zur Information, welche Daten OpenOlat über die Person speichert und verarbeitet. Ein gelöschtes Konto lässt sich damit nicht wiederherstellen.

Am Export sind zwei Personen mit je eigenen Handlungen beteiligt: wer ihn auslöst, und die Person, deren Daten exportiert werden. Die Grafik zeigt, wer was tut und wo die Datei am Ende liegt.

![Ablauf über drei Bahnen: Auslösen in der Benutzerverwaltung, Erstellen im Hintergrund, Abholen im Segment Personendaten](assets/user_data_export_flow_v1_de.svg){ class="shadow lightbox" title="Ablauf des Datenexports nach Rollen" }

### Export auslösen {: #export_trigger}

Den Export lösen Administrator:innen, Benutzerverwalter:innen, Rollenverwalter:innen und Principals aus, jeweils für die Konten, die sie verwalten dürfen. Öffnen Sie das Konto und wählen Sie in der Werkzeugleiste "Daten exportieren":<br>
`Benutzerverwaltung > "Konto der Person" > Werkzeugleiste "Daten exportieren"`

Im Dialog «Kontendaten von "Vorname Nachname" exportieren» wählen Sie unter "Export Elemente" aus, was der Export enthalten soll. Mindestens ein Element ist Pflicht. Starten Sie den Lauf mit "Start Export".

Der Export läuft im Hintergrund und kann mehrere Stunden dauern. Solange er läuft, ist kein zweiter Export für dasselbe Konto möglich. Pro Konto existiert höchstens ein Export: ein neuer Auftrag ersetzt den vorherigen.

### Benachrichtigung und Link {: #export_notification}

Sobald der Export bereit ist, erhalten Sie als auslösende Person eine E-Mail mit dem Betreff «Export von "Vorname Nachname" ist fertig». Sie enthält den Link zu den Daten, der auch im Dialog unter "Link zu Daten" steht.

Der Link führt die betroffene Person direkt zum Segment "Personendaten" ihrer Einstellungen. Leiten Sie den Link an die Person weiter. Die betroffene Person selbst erhält keine E-Mail.

### Export abholen {: #export_download}

Die betroffene Person findet die Datei unter:<br>
`Persönliches Menü > Einstellungen > Segment "Personendaten"`

Dort steht die Schaltfläche "Dateien herunterladen" bereit. Die Datei heisst «Archive.zip» und enthält je gewähltem Element einen Ordner. Mehr zu diesem Segment: [Persönliche Konfiguration: Einstellungen](../../manual_user/personal_menu/Settings.de.md#tab_user_data)

!!! info "Wichtig"
    Nur die betroffene Person kann die Datei herunterladen. Wer den Export ausgelöst hat, hat keinen Zugriff darauf, auch nicht in der Rolle Benutzerverwalter:in.

Der Export bleibt einen Monat abrufbar. Danach löscht OpenOlat die Datei automatisch, und es ist ein neuer Export nötig.

Benutzer:innen können den Export nicht selbst auslösen. Im Segment "Personendaten" steht ein Link, der eine E-Mail an den Support der Instanz öffnet. Damit fordern sie eine Übersicht ihrer Daten nach Artikel 15 DSGVO an.

### Daten, die exportiert werden können {: #exportable_data}

Im Dialog stehen diese Elemente zur Auswahl:

* Abonnements
* Alle Dokumente im private / public Ordner
* Alle Stammdaten/Attribute, inklusive "versteckte" Stammdaten
* Aufgabe
* Blogs und Podcasts
* Buchungsaufträge
* Chat
* Dateidiskussion
* ePortfolio Mappen
* Foren
* Kalendareinträge
* Kommentare und Bewertungen
* Leistungsnachweise
* Logs
* Mail
* Nutzungsbedingungen
* Persönliche Notizen
* Profilbild
* Teilnehmer:innen Ordner
* Zertifikate
* Zugehörigkeit zu Gruppen
* Zugehörigkeit zu Kursen

![Pflichtfeld Export Elemente mit 22 Kontrollkästchen, darüber der Link zu Daten, darunter Start Export](assets/data_protection_export_dialog_v1_de.png){ class="shadow lightbox" title="Dialog Kontendaten exportieren" }

[Zum Seitenanfang ^](#data_protection)

---


## Weitere Datenschutz-Funktionen

### Drucken der Nutzungsbedingungen [:octicons-tag-16:{ title="ab Release 12.5 (OO-3521)" }](https://track.frentix.com/issue/OO-3521) {: #print_terms_of_use}

Benutzer:innen drucken die Nutzungsbedingungen an zwei Stellen aus: beim Anmelden im Dialog "Nutzungsbedingungen", solange ihre Zustimmung aussteht, und danach jederzeit in den persönlichen Einstellungen:<br>
`Persönliches Menü > Einstellungen > Segment "Nutzungsbedingungen"`

Der Link «Drucken "Nutzungsbedingungen"» steht an beiden Stellen rechts unter dem Text der Nutzungsbedingungen.

![Markierter Druck-Link rechts unter dem Bedingungstext, darunter Zustimmungsdatum und Schaltfläche Konto löschen beantragen](assets/data_protection_terms_settings_v1_de.png){ class="shadow lightbox" title="Segment Nutzungsbedingungen der persönlichen Einstellungen" }

### Löschung des eigenen Kontos beantragen [:octicons-tag-16:{ title="ab Release 13.2 (OO-3520)" }](https://track.frentix.com/issue/OO-3520) {: #request_account_deletion}

Benutzer:innen, die den Nutzungsbedingungen nicht mehr zustimmen, beantragen mit der Schaltfläche "Konto löschen beantragen" die Löschung ihres Kontos. Die Schaltfläche steht unterhalb des Zustimmungsdatums in den persönlichen Einstellungen:<br>
`Persönliches Menü > Einstellungen > Segment "Nutzungsbedingungen"`

Nach dem Klick bestätigt OpenOlat mit "Die Anfrage wurde erfolgreich abgeschickt." Der Antrag geht als E-Mail an eine hinterlegte Adresse und nennt Konto-ID, Anmeldename und Namen. Das Konto löschen danach Administrator:innen in der Benutzerverwaltung, der Antrag selbst löst keine automatische Löschung aus.

Die Schaltfläche erscheint nur, wenn die System-Administration diesen Weg freigegeben und eine Empfängeradresse hinterlegt hat:<br>
`Administration > Module > Anfrage Konto löschen`

Das Segment selbst beschreibt die Seite [Persönliche Konfiguration: Einstellungen](../../manual_user/personal_menu/Settings.de.md#tab_terms_of_use).

### Sichtbarkeit von E-Mail-Adressen in OpenOlat [:octicons-tag-16:{ title="ab Release 12.5 (OO-3518)" }](https://track.frentix.com/issue/OO-3518) {: #visibility_of_e-mail}

E-Mail-Adressen anderer Benutzer:innen sind in OpenOlat nur für administrative Benutzer:innen, nicht aber für normale Benutzer:innen sichtbar.

[Zum Seitenanfang ^](#data_protection)

---


## Weiterführende Informationen {: #further_information}

[Benutzerverwaltung >](index.de.md)<br>
[Benutzer:in löschen >](Delete_User.de.md)<br>
[REST-API >](../administration/REST_API.de.md)<br>
[Automatischer Kontolebenszyklus >](../administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../../manual_user/personal_menu/Settings.de.md)<br>
[Nutzungsbedingungen >](../../manual_user/basic_concepts/Terms_Of_Use.de.md)<br>
[Media Center: Konzept >](../../manual_user/basic_concepts/Media_Center_Concept/index.de.md)

[Zum Seitenanfang ^](#data_protection)
