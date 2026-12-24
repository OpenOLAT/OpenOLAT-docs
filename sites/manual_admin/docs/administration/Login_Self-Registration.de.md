# Selbstregistration {: #self-registration}

Mit der Selbstregistrierung legen Personen ihr Konto auf der Login-Seite selbst an. Ob und wie das möglich ist, legen Systemadministrator:innen in der System-Administration fest, unter:<br>
`Administration > Login > Selbstregistration`

Oben auf der Seite stehen drei Schaltflächen nebeneinander, die Segmente "Konfiguration", "Kontoeinstellungen" und "Externe Einbindung". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## Konfiguration [:octicons-tag-16:{ title="ab Release 20.0 (OO-8342)" }](https://track.frentix.com/issue/OO-8342) {: #tab_configuration}

Im Segment "Konfiguration" schalten Sie die Selbstregistrierung ein und bestimmen, wer sich registrieren darf und welche Schritte die Registrierung umfasst.

![Selbstregistration eingeschaltet und auf der Loginseite angezeigt, E-Mail Validierung und Domänen über das Organisationsmodul gesteuert](assets/login_self_registration_tab1_v2_de.png){ class="shadow lightbox" title="Segment Konfiguration der Selbstregistration in der System-Administration · 2026.10.31" }


### Abschnitt "Konfiguration"

Mit dem Schalter "Selbstregistration aktivieren" erlauben Sie die Selbstregistrierung. Eingeschaltet zeigt die Seite zusätzlich die Abschnitte "Selbstregistrierung" und "Einschränkung auf Domäne".

Verlangt die Instanz für die Rolle Benutzer:in die Mindeststufe "Stufe 2 - Passkey", erstellen Personen bei der Selbstregistrierung einen Passkey statt eines Passworts, siehe [Passwort und Authentifizierung](Login_Password_and_Authentication.de.md#use_security_levels_passkey).


### Abschnitt "Selbstregistrierung"

#### Auf Loginseite anzeigen {: #show_on_login_page }

Ist die Option angekreuzt, zeigt die Login-Seite den Link "Hier registrieren". Ohne die Option erreichen Personen die Selbstregistrierung zum Beispiel über ein Angebot im Katalog oder über den [Code für die Registrierung](#registration_code).


#### Schritt Kontoüberprüfung {: #account_check_step }

Wer schon ein OpenOlat-Konto hat, soll es weiter benutzen können, statt ein zweites anzulegen. Mit "Im Registrierungsprozess nach bestehenden Accounts fragen" zeigt OpenOlat in einem zusätzlichen Schritt die Frage "Haben Sie unsere Produkte bereits verwendet?". Wer "Ja, ich habe sie schon einmal benutzt." wählt, erreicht über ein Formular den Support, der die Angaben mit dem bestehenden Konto abgleicht. [:octicons-tag-16:{ title="ab Release 20.0 (OO-8243)" }](https://track.frentix.com/issue/OO-8243)

#### Schritt E-Mail Validierung {: #email_validation_step }

Ist der Schritt angekreuzt, sendet OpenOlat bei der Selbstregistrierung einen Bestätigungscode an die eingegebene E-Mail-Adresse. Mit diesem Code setzt die Person die Registrierung fort. Ist im [Modul Organisationen](Modules_Organisations.de.md) die E-Mail-Domänen-Zuordnung eingeschaltet, ist der Schritt immer eingeschaltet, und die Option zeigt "Wird durch das Organisationsmodul gesteuert".


### Abschnitt "Einschränkung auf Domäne" [:octicons-tag-16:{ title="ab Release 8.1.1 (OO-226)" }](https://track.frentix.com/issue/OO-226)

Soll sich nur registrieren, wer eine E-Mail-Adresse Ihrer Organisation hat, schalten Sie "Domänen Einschränkung" ein und tragen die erlaubten Domänen in die "Domänenliste" ein. Ist im Modul Organisationen die E-Mail-Domänen-Zuordnung eingeschaltet, bearbeiten Sie die Domänen dort, siehe [Modul Organisationen](Modules_Organisations.de.md). Der Abschnitt zeigt dann statt Schalter und Domänenliste den Link "Zum Organisationsmodul" und eine Tabelle mit den Domänen jeder Organisation.


### Abschnitt "Gültigkeitsdauer der Logindaten"

Hier begrenzen Sie, wie lange Bestätigungscodes und Einladungslinks gelten:

* "Gültigkeitsdauer in Minuten (GUI)": gilt für den Bestätigungscode, den OpenOlat bei der Selbstregistrierung per E-Mail sendet.
* "Gültigkeitsdauer in Stunden (REST)": gilt für den Einladungslink zum Setzen der Zugangsdaten, den Administrator:innen, Benutzerverwalter:innen und Rollenverwalter:innen in der Benutzerverwaltung im Reiter "Passwort" versenden, siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md). Der Wert gilt auch für Registrierungen und Passwortänderungen über die REST-Schnittstelle.

Nach Ablauf braucht die Person einen neuen Code oder einen neuen Link. [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9139)" }](https://track.frentix.com/issue/OO-9139)


[Zum Seitenanfang ^](#self-registration)

---


## Kontoeinstellungen {: #tab_account_settings}

Im Segment "Kontoeinstellungen" bestimmen Sie, wie OpenOlat ein neues Konto aus der Selbstregistrierung anlegt, etwa mit welcher Organisation, welchem Status und welchen Kursen.

![Heimatorganisation über das Organisationsmodul gesteuert, fünf leere Bedingungen für ausstehende Konten, leere Kursliste mit Warnung, Standardwert selfreg für ein Kontoattribut](assets/login_self_registration_tab2_v2_de.png){ class="shadow lightbox" title="Segment Kontoeinstellungen der Selbstregistration in der System-Administration · 2026.10.31" }


### Abschnitt "Konfiguration Konto"

Was hier eingetragen ist, übernimmt OpenOlat in jedes neue Konto aus der Selbstregistrierung:

#### "Heimatorganisation der Benutzer" {: #home_organisation }

OpenOlat ordnet neue Benutzer:innen automatisch der hier angegebenen Organisation zu. Weitere Organisationen ordnen Sie später in der Benutzerverwaltung zu.<br>
Ist im [Modul Organisationen](Modules_Organisations.de.md) die E-Mail-Domänen-Zuordnung eingeschaltet, zeigt das Feld "Wird durch das Organisationsmodul gesteuert". OpenOlat ordnet die Person dann der Organisation zu, deren E-Mail-Domäne zu ihrer Adresse passt. Passen mehrere Organisationen, wählt die Person bei der Registrierung eine davon aus.

#### Kontostatus {: #account_status }

**Aktiv:** Nach der Selbstregistrierung steht OpenOlat sofort zur Verfügung.<br>
**Ausstehend:** Eine Administrator:in oder Benutzerverwalter:in schaltet das Konto nach der Selbstregistrierung noch frei.<br>
**Ausstehend, wenn eines der folgenden Kontoattribute zutrifft:** Trifft eine der Bedingungen zu, erhält das Konto den Status "Ausstehend", sonst "Aktiv". Sie legen bis zu fünf Bedingungen fest, je mit "Konto-Attributename" und "Konto-Attributewert". Das Kontoattribut der neuen Person muss genau diesen Wert haben, gross- oder kleingeschrieben. Bei "E-Mail" und "Institutions-E-Mail" genügt es, wenn die Adresse den Wert enthält. Mit "E-Mail" und dem Wert `example.com` prüfen Sie zum Beispiel alle Konten dieser Domäne vor dem Freischalten.

#### E-Mail Benachrichtigung für ausstehende Konten {: #pending_account_notification }

Damit Konten mit dem Status "Ausstehend" rasch geprüft und freigeschaltet werden, tragen Sie hier die E-Mail-Adresse einer verantwortlichen Person ein, sinnvollerweise einer Administrator:in oder Benutzerverwalter:in.

#### In Kurse buchen {: #book_into_courses }

Ist die Option eingeschaltet, macht OpenOlat die Personen, die sich selbst registrieren, automatisch zu Mitgliedern der Kurse in der "Kursliste".

#### Kursliste {: #course_list }

Mit "Kurse wählen" fügen Sie der Liste Kurse hinzu, mit "Entfernen" nehmen Sie einen Kurs heraus. Die Liste gilt für die Option "In Kurse buchen". Voraussetzung ist die Angebotsart "Automatische Buchungen" in der Core-Konfiguration unter [Zugangskontrolle](Core_functions/index.de.md#access_control). Ist sie ausgeschaltet, zeigt die Kursliste eine Warnung.

#### Kontoablauf in Tagen {: #account_expiration_days }

Die Anzahl Tage, nach denen ein Konto aus der Selbstregistrierung abläuft. OpenOlat trägt das Datum im neuen Konto als "Kontoablauf" ein, siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md#account_expiration). Bleibt das Feld leer, gilt das Konto unbefristet.


### Abschnitt "Kontoattribute" [:octicons-tag-16:{ title="ab Release 8.1.2 (OO-261)" }](https://track.frentix.com/issue/OO-261)

Nach der Selbstregistrierung weist OpenOlat einem Kontoattribut auf Wunsch einen Standardwert zu. Damit erkennen Sie selbstregistrierte Benutzer:innen einfach und unterscheiden sie zum Beispiel von LDAP-Benutzer:innen.

#### Standardwert aktivieren {: #enable_default_value }

Ist die Option eingeschaltet, weist OpenOlat dem gewählten Kontoattribut automatisch den angegebenen Standardwert zu.

#### Kontoattribut {: #account_attribute }

Kontoattribut, das den Standardwert erhalten soll.

#### Standardwert {: #default_value }

Wert, den OpenOlat dem gewählten Kontoattribut bei der Selbstregistrierung zuweist.


[Zum Seitenanfang ^](#self-registration)

---


## Externe Einbindung {: #tab_external_integration}

Möchten Sie Personen gezielt zur Selbstregistrierung einladen, finden Sie im Segment "Externe Einbindung" die Adresse dafür.

![Adresse für die direkte Selbstregistrierung im Feld Code für die Registrierung, mit Schaltflächen zum Kopieren und für einen QR-Code](assets/login_self_registration_tab3_v2_de.png){ class="shadow lightbox" title="Segment Externe Einbindung der Selbstregistration in der System-Administration · 2026.10.31" }

### Abschnitt "Externe Einbindung"

#### Code für die Registrierung {: #registration_code }

Über die hier angegebene Adresse öffnen Personen die Selbstregistrierung direkt, etwa aus einer Website oder einer E-Mail. Mit dem ersten Symbol hinter der Adresse ("In Zwischenablage kopieren") kopieren Sie sie, mit dem zweiten ("QR-Code anzeigen") zeigen Sie sie als QR-Code. Mit "PNG herunterladen" speichern Sie den QR-Code als Bild, etwa für einen Aushang. Mehr dazu unter [Links kopieren und als QR-Code weitergeben](../../manual_user/basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982)<br>
Verwendungsbeispiel:<br>
Ist die Option "Auf Loginseite anzeigen" ausgeschaltet, laden Sie Personen mit dieser Adresse zur Selbstregistrierung ein.

!!! info "frentix-Kund:innen"

    Das Feld erscheint, solange der Link zur Selbstregistrierung in der Serverkonfiguration, der Konfigurationsdatei der Installation, eingeschaltet ist. Das ist der Standard. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix Änderungen an der Serverkonfiguration.

[Zum Seitenanfang ^](#self-registration)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Passwort und Authentifizierung >](Login_Password_and_Authentication.de.md)<br>
[Modul Organisationen >](Modules_Organisations.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)<br>
[Navigation >](../../manual_user/basic_concepts/Navigation.de.md)

**Weiterführend**<br>
[Login: Übersicht >](Login/index.de.md)<br>
[Login-Seite >](../../manual_user/login_registration/Login_Page.de.md)

[Zum Seitenanfang ^](#self-registration)

