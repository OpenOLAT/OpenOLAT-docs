# Passwort und Authentifizierung {: #password_and_authentication}

Systemadministrator:innen legen hier fest, wie sich Kontoinhaber:innen bei OpenOlat anmelden, welche Regeln ein Passwort erfüllen muss und wann es zu ändern ist. Die Einstellungen liegen in der System-Administration unter:<br>
`Administration > Login > Passwort und Authentifizierung`

Oben auf der Seite stehen drei Schaltflächen nebeneinander, die Segmente "Authentifizierung", "Passwort-Syntax" und "Richtlinie zur Passwortänderung". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## Authentifizierung [:octicons-tag-16:{ title="ab Release 18.1.2 (OO-7418)" }](https://track.frentix.com/issue/OO-7418) {: #tab-authentication}

Im Segment "Authentifizierung" bestimmen Sie, wie die Login-Seite das OpenOlat-Login anbietet und mit welchem zweiten Faktor sich Kontoinhaber:innen zusätzlich ausweisen. Das Segment gliedert sich in die Abschnitte "Konfiguration", "One Time Code" und "Sicherheitsstufen / Passkey". Jede Änderung in diesem Segment gilt sofort.

![OpenOlat Login als Eingabefeld, One Time Code aus, Passkey ein, Stufe 1 für alle Rollen ausser Benutzerverwalter:innen mit Stufe 2](assets/login_password_and_authentication_auth_v5_de.png){ class="shadow lightbox" title="Segment Authentifizierung in der System-Administration · 2026.12.22" }

### Konfiguration [:octicons-tag-16:{ title="ab Release 18.1.2 (OO-7394)" }](https://track.frentix.com/issue/OO-7394) {: #configuration}

#### OpenOlat Login {: #openolat_login}

Mit den Optionen "Als Eingabefeld" und "Als Login-Button" legen Sie fest, wie die Login-Seite das OpenOlat-Login anzeigt. Mit "Als Login-Button" zeigt die Login-Seite statt des Eingabefeldes für den Anmeldenamen eine Schaltfläche, die das Eingabefeld öffnet.<br>
**Zweck:**<br>
Melden sich die meisten Personen über ein anderes Anmeldeverfahren an, wählen Sie "Als Login-Button". Ein Eingabefeld verleitet Benutzer:innen dazu, sofort ihren (falschen) Anmeldenamen einzugeben. Stehen dagegen alle Anmeldeverfahren als Schaltflächen nebeneinander, wählen sie zuerst das passende.<br>
![Login-Seite mit Eingabefeld, daneben dieselbe Seite mit dem Button Mit OpenOlat Konto anmelden](assets/login_password_and_authentication_login_v2_de.png){ class="shadow lightbox" title="Login-Seite von OpenOlat · 2026.12.24" }

### One Time Code [:octicons-tag-16:{ title="ab Release 21.0 (OO-9509)" }](https://track.frentix.com/issue/OO-9509) {: #one_time_code}

#### One Time Code verwenden {: #use_one_time_code}

Mit der Option "One Time Code verwenden" aktivieren Sie einen zweiten Faktor per E-Mail. Nach Eingabe von Benutzername und Passwort erhalten Kontoinhaber:innen einen 8-stelligen Bestätigungscode per E-Mail und schliessen die Anmeldung mit diesem Code auf einer Validierungsseite ab.<br>
Ohne aktiven Passkey ist der One Time Code der zweite Faktor für alle Anmeldungen mit dem OpenOlat-Passwort. Ist zusätzlich Passkey aktiviert, dient der One Time Code als Ausweichlösung für Kontoinhaber:innen ohne hinterlegten Passkey.<br>
Voraussetzung ist eine gültige E-Mail-Adresse am Konto sowie ein funktionsfähig konfigurierter E-Mail-Versand in OpenOlat, damit der Code zugestellt werden kann.

### Sicherheitsstufen / Passkey [:octicons-tag-16:{ title="ab Release 18.1 (OO-7180)" }](https://track.frentix.com/issue/OO-7180) {: #security_levels_passkey}

Konten mit weitreichenden Rechten schützen Sie besser, wenn Sie für ihre Rolle eine höhere Sicherheitsstufe verlangen. OpenOlat hat ein dreistufiges Sicherheitskonzept:<br>
**Stufe 1 - Passwort**<br>
**Stufe 2 - Passkey**<br>
**Stufe 3 - Passwort & Passkey (2FA)**

Ein Passkey ist ein digitaler Schlüssel, der auf dem Gerät der Person gespeichert ist und das Passwort ersetzt, siehe [Passkey](../../manual_user/login_registration/Passkey.de.md). 2FA steht für Zwei-Faktor-Authentifizierung: Die Anmeldung verlangt Passwort und Passkey.

Wie Kontoinhaber:innen ihre Sicherheitsstufe wechseln, beschreibt die Seite [Sicherheitsstufen](../../manual_user/login_registration/Security_levels.de.md).

#### Sicherheitsstufen / Passkey verwenden {: #use_security_levels_passkey}

Durch das Einschalten wird die Option für Stufe 2 und 3 aktiviert. Erst dann zeigt der Abschnitt die Einstellungen "Sicherheitsstufe selbständig erhöhen" und "Erforderlicher Wechsel kann übersprungen werden", das Menü "Alle Rollen auf Stufe… setzen" und die Tabelle der Rollen. Bevor Sie Passkey wieder ausschalten, lesen Sie [Passkey wieder ausschalten](#switch_off_passkey).

#### Sicherheitsstufe selbständig erhöhen {: #increase_security_level_independently}

Mit der Option "Kontoinhaber:innen können die Sicherheitsstufe selber erhöhen" können die Kontoinhaber:innen selbst entscheiden, ob sie zu einer höheren Sicherheitsstufe wechseln wollen. Die Mindeststufe ihrer Rolle bleibt die tiefste wählbare Stufe.

#### Erforderlicher Wechsel kann übersprungen werden {: #required_switch_can_be_skipped}

Wenn eine Systemadministrator:in die Sicherheitsstufe erhöht hat, werden die betroffenen Personen bei der Anmeldung aufgefordert, Passkey einzurichten. Diese Einstellung bestimmt, wie oft die betroffenen Personen diese Aufforderung übergehen können: "Nie", "5 Mal", "10 Mal" oder "Unbeschränkt".

#### Alle Rollen auf Stufe… setzen {: #set_all_roles_at_level}

Das Menü setzt alle Rollen der Tabelle in einem Schritt auf die gewählte Stufe: "Stufe 1 - Passwort", "Stufe 2 - Passkey" oder "Stufe 3 - Passwort & Passkey (2FA)". Einzelne Rollen passen Sie danach in der Tabelle an.

#### Rolle {: #role}

Die Tabelle führt jede Rolle in einer Zeile und die drei Sicherheitsstufen als Spalten. Mit der gewählten Stufe definieren Sie die Mindestanforderung für die jeweilige Rolle.

### Passkey wieder ausschalten {: #switch_off_passkey}

Nach dem Ausschalten fragt die Login-Seite nach Anmeldename und Passwort. Konten mit Stufe 2 haben kein Passwort. So behalten alle Kontoinhaber:innen ihren Zugang:

1. Setzen Sie in der Tabelle unter [Rolle](#role) die betroffenen Rollen auf "Stufe 1 - Passwort".
2. Lassen Sie die Option "Kontoinhaber:innen können die Sicherheitsstufe selber erhöhen" eingeschaltet, siehe [Sicherheitsstufe selbständig erhöhen](#increase_security_level_independently). Nur dann zeigt OpenOlat unter `Persönliches Menü > Passwort` den Button "Sicherheitsstufe wechseln".
3. Bitten Sie die Personen mit Stufe 2, dort zu "Stufe 1 - Passwort" zu wechseln. OpenOlat verlangt dabei ein neues Passwort und entfernt danach ihre Passkeys.
4. Schalten Sie Passkey aus. Haben noch Konten Stufe 2, nennt der Dialog "Passkey abschalten" ihre Anzahl. Klären Sie diese Konten zuerst, bevor Sie mit dem Button "Passkey abschalten" bestätigen.

Hat eine Person mit Stufe 2 nach dem Ausschalten keinen Zugang mehr, verweist die E-Mail von "Passwort vergessen?" sie auf ihre Recovery Keys und die Supportstelle. Administrator:innen oder Benutzerverwalter:innen öffnen dann ihr Konto in der Benutzerverwaltung im Reiter "Passwort", siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md#password). Dort gibt es drei Wege:

* **Zugangsdaten erstellen:** Mit "Zugangsdaten erstellen" legen Sie ein Passwort fest. Teilen Sie es der Person auf sicherem Weg mit. Sie ändert es nach der Anmeldung unter `Persönliches Menü > Passwort`.
* **Passkeys löschen:** Löschen Sie im Abschnitt "Passkeys" alle Passkeys der Person. Danach schicken Sie ihr mit "Einladungslink zum Setzen der Zugangsdaten senden" einen Link, mit dem sie ihr Passwort selbst setzt.
* **Passkey vorübergehend einschalten:** Die Person meldet sich mit ihrem Passkey oder einem Recovery Key an, einem Ersatzschlüssel zur einmaligen Verwendung, und wechselt zu "Stufe 1 - Passwort". Einen Recovery Key schicken Sie ihr mit "Recovery Key senden". Danach schalten Sie Passkey wieder aus.

## Passwort-Syntax {: #tab-password-syntax}

Hier legen Sie als Systemadministrator:in fest, welche Kriterien ein Passwort erfüllen muss. Die Regeln gelten, sobald Sie auf "Speichern" klicken.

![Minimallänge 4 und Maximallänge 128, mindestens 1 Buchstabe und 1 Ziffer oder Sonderzeichen, nicht erlaubte Werte ohne Häkchen](assets/login_password_and_authentication_syntax_v4_de.png){ class="shadow lightbox" title="Segment Passwort-Syntax in der System-Administration · 2026.10.31" }

#### Minimallänge {: #minimum_length}

Pflichtfeld. Die kleinste Anzahl Zeichen, die ein Passwort haben muss.

#### Maximallänge {: #maximum_length}

Pflichtfeld. Die grösste Anzahl Zeichen, die ein Passwort haben darf.

#### Buchstaben {: #letters}

Legt fest, wie viele Buchstaben ein Passwort enthalten muss: "Erlaubt", "Mindestens 1", "Mindestens 2", "Mindestens 3" oder "Nicht erlaubt". Mit "Erlaubt" sind Buchstaben freiwillig. Wählen Sie in derselben Liste "Gross- und Kleinbuchstaben separat definieren", erscheinen die Felder "Grossbuchstaben" und "Kleinbuchstaben" mit denselben Werten.

#### Ziffern und Sonderzeichen {: #digits_and_special_signs}

Legt fest, wie viele Ziffern oder Sonderzeichen ein Passwort enthalten muss, mit denselben Werten wie bei "Buchstaben". Wählen Sie in derselben Liste "Ziffern und Sonderzeichen separat definieren", erscheinen die Felder "Ziffern" und "Sonderzeichen".

#### Nicht erlaubte Werte {: #forbidden_values}

OpenOlat weist ein Passwort ab, das den angekreuzten Wert des Kontos enthält, gross- oder kleingeschrieben: "Anmeldename", "Vorname" oder "Nachname".

#### Verwendung von vorherigen Passwörtern verhindern {: #prevent_reuse_of_previous_passwords}

Legt fest, von wie vielen früheren Passwörtern sich ein neues Passwort unterscheiden muss: "ausgeschaltet" oder "für 1 Änderungen" bis "für 15 Änderungen".

#### Vorschau {: #preview}

Die Schaltfläche öffnet den Dialog "Validierung der Passwort-Syntax". Dort prüfen Sie ein Beispielpasswort mit "Validieren" gegen die Regeln, die im Formular eingestellt sind, auch vor dem Speichern.

## Richtlinie zur Passwortänderung [:octicons-tag-16:{ title="ab Release 12.4.1 (OO-3417)" }](https://track.frentix.com/issue/OO-3417) {: #tab-password-change-policy}

Hier legen Sie fest, wie oft Benutzer:innen ihr Passwort ändern müssen. Die Lebensdauer des Passwortes kann pro Rolle festgelegt werden. Ob ein früheres Passwort wiederverwendet werden kann, legt das Feld "Verwendung von vorherigen Passwörtern verhindern" im Segment "Passwort-Syntax" fest. Mit "Speichern" übernehmen Sie die Richtlinie.

Einen Passwortwechsel verlangt OpenOlat von Konten, die sich ausschliesslich mit dem OpenOlat-Passwort anmelden. Ausgenommen sind Konten mit LDAP, Shibboleth oder Cloud-Login sowie Konten mit der Rolle Systemadministrator:in, auch wenn für diese Rolle eine Frist eingetragen ist.

![Gültigkeitsdauer 30 Minuten, Passwortwechsel beim ersten Login aus, keine Frist für ein neues Passwort, auch nicht je Rolle](assets/login_password_and_authentication_pw_change_policies_v5_de.png){ class="shadow lightbox" title="Segment Richtlinie zur Passwortänderung in der System-Administration · 2026.12.22" }

#### Gültigkeitsdauer Passwortänderung in Minuten {: #password_change_validity_period}

Pflichtfeld. Legt fest, wie viele Minuten der Validierungscode gültig bleibt, den OpenOlat im Assistenten "Passwort vergessen?" per E-Mail verschickt.

#### Passwort ändern beim ersten Login {: #change_password_on_first_login}

Mit "Ein" müssen Kontoinhaber:innen ein Passwort, das seit dem Anlegen nie geändert wurde, bei der Anmeldung ändern.

#### Neues Passwort erzwingen nach {: #enforce_new_password_after}

Die Anzahl Tage, nach denen Kontoinhaber:innen ein neues Passwort setzen müssen. Bleibt das Feld leer, gilt das Passwort unbefristet. Darunter tragen Sie für einzelne Rollen eine eigene Frist ein, von "... für Autor:innen" bis "... Systemadministrator:innen". Hat ein Konto mehrere Rollen, gilt die kürzeste eingetragene Frist.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Passkey >](../../manual_user/login_registration/Passkey.de.md)<br>
[Sicherheitsstufen >](../../manual_user/login_registration/Security_levels.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)

**Weiterführend**<br>
[One Time Code >](../../manual_user/login_registration/One_Time_Code.de.md)<br>
[Login: Übersicht >](Login/index.de.md)<br>
[E-Mail Einstellungen >](E-Mail_Settings.de.md)

[Zum Seitenanfang ^](#password_and_authentication)
