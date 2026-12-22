# Modul Anfrage Konto löschen {: #request_account_deletion}

## Steckbrief

Name | Anfrage Konto löschen
---------|----------
Verfügbar seit | Release 13.2 (OO-3520)
Voreinstellung | ausgeschaltet
Steuert | Den Button "Konto löschen beantragen" im [Tab "Nutzungsbedingungen"](../../manual_user/personal_menu/Settings.de.md#tab_terms_of_use) der persönlichen Einstellungen und die Frage nach dem Löschen der Daten, wenn eine Person die Nutzungsbedingungen nicht akzeptiert
Spezialität / Hinweis | Auf Instanzen, die frentix betreibt, kann die Voreinstellung abweichen.

## Wozu dient das Modul "Anfrage Konto löschen"? {: #purpose}

Sollen Benutzer:innen die Löschung ihres eigenen Kontos beantragen können, erlauben Sie das hier. Als Systemadministrator:in finden Sie die Einstellungen in der System-Administration unter:<br>
`Administration > Module > Anfrage Konto löschen`

Im Abschnitt "Konto löschen anfragen" wählen Sie bei "Anfragen zum Löschen des Kontos erlauben", wann Benutzer:innen die Löschung ihres Kontos beantragen können:<br>
**Jederzeit**: Der Tab "Nutzungsbedingungen" der persönlichen Einstellungen zeigt den Button "Konto löschen beantragen".<br>
**Wenn die Person die Nutzungsbedingungen nicht akzeptiert**: Akzeptiert eine Person die Nutzungsbedingungen nicht, fragt OpenOlat sie, ob ihre Daten gelöscht werden sollen. Bestätigt sie die Löschung, gibt es zwei Fälle: Hat sie sich schon einmal angemeldet, öffnet OpenOlat das Formular für die Anfrage. Meldet sie sich zum ersten Mal an, löscht OpenOlat ihr Konto sofort und ohne weitere Meldung. Ein späterer Anmeldeversuch endet mit "Anmeldename oder Passwort falsch".

Den Dialog "Nutzungsbedingungen" zeigt OpenOlat standardmässig allen Benutzer:innen beim ersten Login ([Nutzungsbedingungen der OpenOlat-Plattform](../../manual_user/basic_concepts/Terms_Of_Use.de.md#terms_of_use_platform)). Seinen Text passen Sie mit dem [Sprachanpassungswerkzeug](Customizing_Language_Adaption_Tool.de.md) an.

Das Modul ist eingeschaltet, sobald mindestens eine der beiden Optionen gewählt ist. Nach einer Neuinstallation ist keine gewählt und das Modul damit ausgeschaltet. Ist eine Option gewählt, ist das Feld "E-Mail für Anfrage" Pflicht. An diese Adresse schickt die Person ihre Anfrage über ein vorausgefülltes Formular.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Persönliche Konfiguration: Einstellungen >](../../manual_user/personal_menu/Settings.de.md)

**Weiterführend**<br>
[Datenschutz >](../usermanagement/Data_protection.de.md)<br>
[Benutzer:in löschen >](../usermanagement/Delete_User.de.md)<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#request_account_deletion)
