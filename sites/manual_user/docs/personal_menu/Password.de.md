# Persönliche Konfiguration: Passwort {: #personal_configuration_password}

![Eintrag Passwort im Abschnitt Konfiguration des persönlichen Menüs, unter den Einträgen Profil und Einstellungen](assets/pers_menu_password_v1_de.png){ class="aside-right lightbox"}

## Steckbrief

Name | Passwort
---------|----------
Icon | :o_icon_o_icon_password:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | Konfiguration
Verwendungszweck | Ihr OpenOlat-Passwort ändern und Ihre API-Keys für die REST-API verwalten
Spezialität / Hinweis | Für Konten, deren Passwort OpenOlat selbst verwaltet; steht auch eingeladenen externen Personen zur Verfügung

Sofern Ihr Konto nicht von einem externen Benutzerverwaltungssystem gesteuert wird (siehe [Login-Konzept](../login_registration/Login_Concept.de.md)), können Sie im persönlichen Menü im Abschnitt "Konfiguration" Ihr Passwort ändern. Geben Sie dazu Ihr bisheriges OpenOlat-Passwort ein und danach zweimal das neue Passwort. Die Kriterien, die das neue Passwort erfüllen muss, zeigt OpenOlat über den Eingabefeldern an.

![Aktuelle Sicherheitsstufe mit Button Sicherheitsstufe wechseln, Kriterien für das neue Passwort und die Felder für bisheriges, neues und bestätigtes Passwort](assets/Passwort_20.png){ class="shadow lightbox" title="Seite Passwort im persönlichen Menü" }

* Systemadministrator:innen können die Erneuerung des Passworts in bestimmten Abständen erzwingen.
* Achten Sie darauf, bei der Vergabe eines neuen Passworts nicht noch einmal das alte Passwort zu verwenden.
* Die Verwendung von vorherigen Passwörtern kann durch Systemadministrator:innen unterbunden werden.
* Wenn Sie Ihr Passwort vergessen haben, können Sie auf der [Login-Seite](../login_registration/Login_Page.de.md) über "Passwort vergessen?" ein neues Passwort anfordern. OpenOlat sendet Ihnen dazu einen 8-stelligen Validierungscode per E-Mail. [:octicons-tag-16:{ title="ab Release 20.0 (OO-8189)" }](https://track.frentix.com/issue/OO-8189)
* Falls in Ihrem System die SMS-Authentifizierung möglich ist und Sie eine Mobiltelefon-Nummer hinterlegt haben, kann der Validierungscode auch per SMS zugestellt werden.
* Sofern von den Systemadministrator:innen aktiviert, können Sie mit "Sicherheitsstufe wechseln" auch Ihre [Sicherheitsstufe](../login_registration/Security_levels.de.md) selbst wechseln.


## API-Keys [:octicons-tag-16:{ title="ab Release 18.1.0 (OO-7290)" }](https://track.frentix.com/issue/OO-7290) {: #api_keys}

Mit einem API-Key greift ein Programm, das Sie selbst nutzen, über die [REST-API](../../manual_admin/administration/REST_API.de.md) mit Ihrem Konto auf OpenOlat zu. Den Abschnitt "API-Keys" sehen Sie auf dieser Seite, wenn die Systemadministrator:innen die REST-API eingeschaltet und das Erzeugen von API-Keys durch Benutzer:innen erlaubt haben.

1. Klicken Sie auf "API-Key hinzufügen".
2. Der Dialog "API-Key für REST-API-Zugang" zeigt die "Client ID" und das "Client Secret". Kopieren Sie beide und legen Sie sie an einem sicheren Ort ab. Das Client Secret zeigt OpenOlat nur dieses eine Mal.
3. Klicken Sie auf "API-Key speichern".

Die Tabelle listet Ihre API-Keys mit "Client ID", "Erstellt" und "Client Secret", das als `***` erscheint. Mit "Löschen" entfernen Sie einen API-Key. Programme, die ihn nutzen, verlieren danach ihren Zugang.

Über der Tabelle steht der Hinweis "Faire Nutzung" [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912): Der Zugriff über die REST-API gehört zu Ihrem persönlichen Konto und zählt wie eine Anmeldung in OpenOlat. Automatisierte Massenabfragen, dauerndes Abfragen im Hintergrund und die Weitergabe eines API-Keys an andere Personen oder Systeme sind nicht erlaubt. OpenOlat begrenzt die Anzahl Anfragen pro Minute, und es gelten die Nutzungsbedingungen Ihrer Organisation.

Für einen KI-Client wie Claude Code erstellen Sie statt eines API-Keys ein MCP-Token in den [Einstellungen im Segment "MCP"](Settings.de.md#tab_mcp).


## Weiterführende Informationen {: #further_information}

[Login-Konzept >](../login_registration/Login_Concept.de.md)<br>
[Login-Seite >](../login_registration/Login_Page.de.md)<br>
[Sicherheitsstufen >](../login_registration/Security_levels.de.md)<br>
[Passwort (Login und Registrierung) >](../login_registration/Password.de.md)<br>
[Passkey >](../login_registration/Passkey.de.md)<br>
[REST-API >](../../manual_admin/administration/REST_API.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](Settings.de.md)

[Zum Seitenanfang ^](#personal_configuration_password)
