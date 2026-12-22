# Modul Datenschutz {: #data_privacy}

## Steckbrief

Name | Datenschutz
---------|----------
Verfügbar seit | Release 9.0 (2013)
Steuert | Welche Systemrollen die administrativen Benutzer:innen-Properties und den letzten Besuch sehen, dazu die Weitergabe von Kontodaten durch den [Kursbaustein "Externe Seite"](../../manual_user/learningresources/Course_Element_External_Page.de.md)

## Wozu dient das Modul "Datenschutz"? {: #purpose}

Persönliche Angaben einer Person sollen nur die Rollen sehen, die sie für ihre Arbeit brauchen. Hier legen Sie fest, welche Systemrollen solche Angaben sehen und ob der Kursbaustein "Externe Seite" Kontodaten weitergibt. Systemadministrator:innen finden die Einstellungen in der System-Administration unter:<br>
`Administration > Module > Datenschutz`

## Einstellungen {: #settings}

Sie legen fest, welche Systemrollen die administrativen Benutzer:innen-Properties sehen dürfen, zum Beispiel bei der Kontensuche oder in Listen. Welche Benutzer:innen-Properties als administrativ gelten, legen Sie bei den Benutzer:innen-Attributen fest, siehe [Customizing: Benutzer:innen-Attribute](Customizing_User_Properties.de.md#user_properties_context_edit).

Ebenso legen Sie fest, welche Systemrollen den letzten Besuch der Benutzer:innen sehen dürfen.

Der Kursbaustein "Externe Seite" kann im HTTP Header der Anfrage Daten zum aktuellen Konto an das externe System übermitteln, um gewisse Lernszenarien umzusetzen (Anmeldename, E-Mail, Vorname, Nachname, aktuelle IP-Adresse der Benutzer:innen). Legen Sie hier fest, ob OpenOlat diese Daten übermittelt. frentix empfiehlt, die Weitergabe ausgeschaltet zu lassen. OpenOlat übermittelt die Daten nur, wenn der Kursbaustein die Seite mit "Eingebettet (Quelle verborgen)" anzeigt, siehe [Modul Externe Seite](Modules_External_Page.de.md#data_transfer).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Externe Seite" >](../../manual_user/learningresources/Course_Element_External_Page.de.md)<br>
[Customizing: Benutzer:innen-Attribute >](Customizing_User_Properties.de.md)<br>
[Modul Externe Seite >](Modules_External_Page.de.md)

**Weiterführend**<br>
[Wie setze ich rechtliche Zustimmungspflichten um? >](../../manual_how-to/legal_consents/legal_consents.de.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md)<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#data_privacy)
