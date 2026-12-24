# SharePoint / OneDrive {: #sharepoint_onedrive}

!!! info "frentix-Kund:innen"

    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Aktivierung.

Mit der Integration holen Benutzer:innen Dateien aus SharePoint und OneDrive nach OpenOlat und legen Dateien aus OpenOlat dort ab. Zum Holen erscheinen die Buttons "SharePoint" und "OneDrive" im Dialog "Dateien hinzufügen", etwa in Ordnern im File Hub, im Media Center, in Projekten und bei Kommentaren. Zum Ablegen erscheinen sie beim Kopieren einer Datei aus OpenOlat, für SharePoint mit eingeschaltetem Feld "[Hochladen](#upload)".


## SharePoint [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7510)" }](https://track.frentix.com/issue/OO-7510){:target="_blank"} {: #sharepoint}

SharePoint nutzt die App bei Microsoft, die für den Cloud-Login "Microsoft Azure Active Directory" registriert ist, siehe [Cloud-Login: Microsoft Azure Active Directory](Login_Cloud_Login.de.md#azure). Über dieselbe App laufen die Anmeldung mit dem Microsoft-Konto (Single Sign-on, SSO) und Microsoft Teams. Auf der Login-Seite von OpenOlat heisst dieser Cloud-Login "Microsoft Azure AD". Bei Microsoft finden Sie den Dienst unter dem Namen Microsoft Entra ID.


### Voraussetzung

Voraussetzung für SharePoint ist die Anmeldung über "Microsoft Azure AD": OpenOlat greift mit dem Microsoft-Konto der angemeldeten Person auf die Dateien zu. SharePoint und OneDrive erscheinen deshalb nur für Personen, die sich über "Microsoft Azure AD" angemeldet haben. Wer sich sonst mit Benutzername und Passwort von OpenOlat anmeldet, wählt dafür auf der Login-Seite "Microsoft Azure AD".

Die App bei Microsoft richtet die Administration Ihres Mandanten bei Microsoft ein, samt den Berechtigungen für SharePoint und OneDrive. Der Mandant ist die Microsoft-365-Umgebung Ihrer Organisation.


### Abfolge der Konfiguration

Für die Anbindung tauschen Sie mit der Administration Ihres Mandanten vier Angaben aus. Von Microsoft erhalten Sie "Client ID", "Client secret" und "Verzeichnis-ID (Mandant)" und tragen sie in OpenOlat ein. Von OpenOlat geht die "Umleitungs-URI" an Microsoft, die Adresse, an die Microsoft eine Person nach der Anmeldung zurückschickt.

1. Lassen Sie OpenOlat bei Microsoft als App registrieren. Sie erhalten dann die "Client ID", die Kennung dieser App, und die "Verzeichnis-ID (Mandant)", die Kennung Ihres Mandanten, siehe [Cloud-Login: Microsoft Azure Active Directory](Login_Cloud_Login.de.md#azure).
2. Geben Sie die "Umleitungs-URI" weiter, damit sie bei Microsoft in der App eingetragen wird. OpenOlat zeigt sie von Anfang an in der System-Administration unter `Administration > Login > Cloud-Login` im Abschnitt "Login via OAuth, Cloud-Dienste und soziale Netzwerke". Ein Klick in das Feld markiert die Adresse zum Kopieren. Jede Installation von OpenOlat hat ihre eigene Umleitungs-URI. Wenn Sie eine Test- und eine Produktivinstanz anbinden, geben Sie beide Adressen weiter, siehe [Cloud-Login: Umleitungs-URI bei Microsoft eintragen](Login_Cloud_Login.de.md#azure_redirect_uri).
3. Lassen Sie bei Microsoft den geheimen Clientschlüssel für OpenOlat erzeugen. Mit ihm und der "Client ID" weist sich OpenOlat bei Microsoft aus. In OpenOlat heisst das Feld dafür "Client secret", siehe [Cloud-Login: Geheimen Clientschlüssel bei Microsoft erzeugen](Login_Cloud_Login.de.md#azure_client_secret).
4. Fügen Sie in OpenOlat unter `Administration > Login > Cloud-Login` über das Menü "Weitere Aktionen" den Eintrag "Microsoft Azure Active Directory" hinzu, siehe [Cloud-Login: Identitätsanbieter hinzufügen](Login_Cloud_Login.de.md#add_provider).
5. Tragen Sie im neuen Abschnitt die Pflichtfelder "Client ID" und "Client secret" ein. Tragen Sie auch die "Verzeichnis-ID (Mandant)" ein, damit sich nur Personen Ihres Mandanten anmelden. Dieses Feld ist freiwillig: Bleibt es leer, steht die Anmeldung allen Personen mit einem Microsoft-365-Konto offen, siehe [Cloud-Login: Mandant bei Microsoft nachschlagen](Login_Cloud_Login.de.md#azure_tenant). Klicken Sie danach auf "Speichern".
6. Melden Sie sich selbst über "Microsoft Azure AD" bei OpenOlat an. Die Suche nach Sites im nächsten Schritt läuft mit diesem Konto. Stimmen E-Mail-Adresse oder Anmeldename überein, verknüpft OpenOlat die Anmeldung mit Ihrem bestehenden Konto, und Sie behalten Ihre Rollen, siehe [Cloud-Login: Erster Login und neue Konten](Login_Cloud_Login.de.md#first_login).
7. Schalten Sie unter `Administration > Externe Werkzeuge > Microsoft SharePoint / OneDrive` das Modul und "SharePoint" ein und fügen Sie die Sites (bei Microsoft "SharePoint-Websites") hinzu, die Personen sehen sollen, siehe [Konfiguration von Microsoft SharePoint Integration](#sharepoint_config).

Ist auch das Modul "Microsoft Teams" eingeschaltet, kommen Berechtigungen für Teams dazu. OpenOlat fragt sie bei der Anmeldung über "Microsoft Azure AD" selbst ab, siehe [Modul Microsoft Teams: Voraussetzungen](Teams_module.de.md#prerequisites).

!!! tip "Tipp"

    Mit "Office for the web" bearbeiten Ihre Benutzer:innen Word-, Excel- und PowerPoint-Dateien direkt im Browser. Es hat eine eigene Konfiguration, unabhängig von der App aus dem Cloud-Login. Sie schalten es in der System-Administration ein unter `Administration > Externe Werkzeuge > Dokumenteneditoren > Segment "Office for the web"`, siehe [Externe Werkzeuge: Dokumenteneditoren](External_Tools_Document_Editors.de.md).


### Konfiguration von Microsoft SharePoint Integration {: #sharepoint_config}

In der Konfiguration legen Sie fest, wer SharePoint und OneDrive in OpenOlat nutzt und welche Sites und Dateien dabei erscheinen. Sie finden sie in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > Microsoft SharePoint / OneDrive`

Die Felder erscheinen schrittweise. Ist das Modul eingeschaltet, erscheinen "SharePoint", "OneDrive" und "Liste von ausgeschlossenen Labels". Ist zusätzlich "SharePoint" eingeschaltet, erscheinen "Hochladen", "SharePoint aktivieren für…", "Liste von erlaubten Sites und Drives" und "Liste von ausgeschlossenen Sites und Drives". Alle Änderungen gelten erst, wenn Sie "Speichern" klicken.

![Modul, SharePoint, Hochladen und OneDrive markiert: Hier schalten Sie das Modul, SharePoint und OneDrive einzeln ein](assets/sharepoint_config_v3_de.png){ class="shadow lightbox" title="Seite Microsoft SharePoint / OneDrive in der System-Administration · 2026.12.23" }

#### Modul "Microsoft SharePoint / OneDrive" {: #module_enabled}

Schaltet die Anbindung an Microsoft für die ganze Instanz ein oder aus. Ist das Modul ausgeschaltet, zeigt OpenOlat weder den Button "SharePoint" noch den Button "OneDrive", und die übrigen Felder sind ausgeblendet. Speichern Sie mit ausgeschaltetem Modul, speichert OpenOlat auch "SharePoint", "Hochladen" und "OneDrive" als ausgeschaltet. Nach dem Wiedereinschalten schalten Sie diese Felder deshalb erneut ein. Die Listen der Sites und der Ausschlüsse bleiben dabei erhalten.

#### SharePoint {: #sharepoint_enabled}

Zeigt im Dialog "Dateien hinzufügen" den Button "SharePoint". Ihn sehen Personen, deren Rolle unter "SharePoint aktivieren für…" angekreuzt ist und die sich über "Microsoft Azure AD" angemeldet haben. Massgebend ist die Anmeldung der laufenden Sitzung. Unter "SharePoint" erscheinen die Sites und Dokumentbibliotheken aus der "Liste von erlaubten Sites und Drives".

#### Hochladen [:octicons-tag-16:{ title="ab Release 19.1.0 (OO-7855)" }](https://track.frentix.com/issue/OO-7855){:target="_blank"} {: #upload}

Mit dem Kontrollkästchen "Hochladen von Dateien in SharePoint erlauben" bietet OpenOlat SharePoint auch als Ziel an, wenn eine Person eine Datei aus OpenOlat kopiert, etwa in einem Ordner mit "Kopieren nach...". Ohne Häkchen dient SharePoint nur als Quelle im Dialog "Dateien hinzufügen". Ob das Ablegen in einer Site gelingt, entscheidet die Berechtigung der Person bei Microsoft, und es zeigt sich erst beim Versuch.

#### OneDrive {: #onedrive_enabled}

Zeigt den Button "OneDrive" mit dem persönlichen OneDrive der Person. Ihn sehen alle Personen, die sich über "Microsoft Azure AD" angemeldet haben. Sie holen Dateien aus OneDrive und legen Dateien dort ab, unabhängig vom Feld "Hochladen".

#### SharePoint aktivieren für… {: #roles}

Bestimmt, welche Rollen SharePoint nutzen: "Systemadministrator:in", "Administrator:in", "Lernressourcenverwalter:in", "Autor:in" und "Benutzer:in". Eine der angekreuzten Rollen genügt. Standardmässig sind "Administrator:in", "Lernressourcenverwalter:in" und "Autor:in" angekreuzt. Massgebend sind die Rollen der Person in OpenOlat, nicht ihre Rolle in einem Kurs. Kreuzen Sie zum Beispiel "Autor:in" an und lassen "Benutzer:in" leer, nutzen Autor:innen SharePoint, Teilnehmende mit der Rolle "Benutzer:in" allein dagegen nicht. Eine Person mit beiden Rollen nutzt SharePoint, weil eine angekreuzte Rolle genügt. Die Auswahl gilt für SharePoint; OneDrive steht allen angemeldeten Personen offen.

#### Liste von erlaubten Sites und Drives {: #allowed_sites}

Legt fest, welche Inhalte Personen unter "SharePoint" sehen. Eine Site (bei Microsoft "SharePoint-Website") enthält eine oder mehrere Dokumentbibliotheken. Ein Drive ist eine solche Dokumentbibliothek. Steht eine Site ohne Drive in der Liste, erscheinen alle ihre Dokumentbibliotheken. Stehen einzelne Drives einer Site in der Liste, erscheinen nur diese. Inhalte erscheinen unter "SharePoint" erst, wenn die Liste mindestens einen Eintrag hat.<br>
Die Liste ist eine Tabelle mit einer Zeile je Site oder Drive. Zwei Spalten tragen dieselbe Überschrift "Site Name": Die erste zeigt den Anzeigenamen der Site, die zweite ihren technischen Namen bei Microsoft. "Drive Name" zeigt den Namen der Dokumentbibliothek. Ist diese Zelle leer, steht die ganze Site mit allen ihren Dokumentbibliotheken in der Liste. Die Spalten "Site ID" und "Drive ID" sind standardmässig ausgeblendet.<br>
Neue Einträge fügen Sie mit dem Button "Sites oder Drives hinzufügen" hinzu, siehe [Sites oder Drives hinzufügen](#add_sites_or_drives). Mit "Entfernen" in der Zeile und einer Bestätigung nehmen Sie eine Site oder einen Drive wieder aus der Liste.

#### Liste von ausgeschlossenen Sites und Drives {: #excluded_sites}

Blendet Dokumentbibliotheken der erlaubten Sites nach ihrem Namen aus. Tragen Sie je Zeile einen Namen ein. OpenOlat blendet in allen erlaubten Sites jede Dokumentbibliothek aus, deren Name genau einem Eintrag entspricht. Gross- und Kleinschreibung spielt dabei keine Rolle. Tragen mehrere Sites eine Dokumentbibliothek mit demselben Namen, verschwindet sie deshalb überall. Gilt der Ausschluss nur für eine Site, nehmen Sie stattdessen in die "Liste von erlaubten Sites und Drives" nur die gewünschten Drives dieser Site auf.

#### Liste von ausgeschlossenen Labels {: #excluded_labels}

Hält vertrauliche Dokumente aus OpenOlat heraus. Tragen Sie je Zeile den angezeigten Namen einer [Vertraulichkeitsbezeichnung](https://learn.microsoft.com/de-de/purview/sensitivity-labels) von Microsoft ein (englisch "sensitivity label"), etwa "Streng vertraulich". OpenOlat blendet in SharePoint und OneDrive Dateien und Ordner aus, die bei Microsoft eine Vertraulichkeitsbezeichnung mit diesem Namen tragen, sofern die Bezeichnung Schutzeinstellungen anwendet, etwa eine Verschlüsselung.

### Sites oder Drives hinzufügen {: #add_sites_or_drives}

Über eine Suche wählen Sie die Sites und Dokumentbibliotheken ("Drives") aus, die Personen unter "SharePoint" sehen. Die Suche läuft mit dem Microsoft-Konto, mit dem Sie angemeldet sind. Melden Sie sich deshalb vorher über "Microsoft Azure AD" an. Sind Sie mit Benutzername und Passwort angemeldet, melden Sie sich ab und auf der Login-Seite über "Microsoft Azure AD" wieder an. Wie diese Anmeldung mit Ihrem bestehenden Konto verknüpft wird, lesen Sie unter [Cloud-Login: Erster Login und neue Konten](Login_Cloud_Login.de.md#first_login).

Klicken Sie unter `Administration > Externe Werkzeuge > Microsoft SharePoint / OneDrive` bei "Liste von erlaubten Sites und Drives" auf "Sites oder Drives hinzufügen". Geben Sie im Dialog "Suche Sites und Drives" einen Suchbegriff ein, etwa den Namen der Site, und klicken Sie auf die Lupe. Die gefundenen Sites erscheinen als Baum, unter jeder Site ihre Dokumentbibliotheken. Markieren Sie die gewünschten Sites oder Dokumentbibliotheken und klicken Sie im Dialog auf "Sites oder Drives hinzufügen".

![Suche nach "Schulung": Die gefundene Site ist markiert, ihre Dokumentbibliothek darunter lässt sich einzeln markieren](assets/sharepoint_search_sites_v1_de.png){ class="shadow lightbox" title="Dialog Suche Sites und Drives in der System-Administration · 2026.12.24" }

Eine markierte Site bringt alle ihre Dokumentbibliotheken mit, eine markierte Dokumentbibliothek nur sich selbst. Enthält die Liste eine Site und zusätzlich einzelne ihrer Dokumentbibliotheken, erscheinen nur diese Dokumentbibliotheken. Klicken Sie zum Schluss in der Konfiguration auf "Speichern", damit die neuen Einträge gelten.

Sind Sie ohne "Microsoft Azure AD" angemeldet, zeigt OpenOlat statt des Dialogs die Warnung "Sie müssen sich mit Microsoft Azure einloggen, um durch die SharePoint Sites und Drives zu suchen." Scheitert die Suche bei Microsoft, meldet OpenOlat "SharePoint kann die Suchanfrage nicht bearbeiten." Die Ursache steht dann in der Logdatei von OpenOlat.

---

## OneDrive {: #onedrive}

OneDrive richten Sie gleich ein wie SharePoint: mit derselben App bei Microsoft und derselben Anmeldung über "Microsoft Azure AD". Im Modul "Microsoft SharePoint / OneDrive" schalten Sie dazu "OneDrive" ein, siehe [OneDrive](#onedrive_enabled).

Jede Person sieht unter "OneDrive" ihr eigenes OneDrive. Es steht allen Personen offen, die sich über "Microsoft Azure AD" angemeldet haben, ohne Rollenauswahl und ohne Liste der Sites. Dateien legen sie dort unabhängig vom Feld "Hochladen" ab. Die "Liste von ausgeschlossenen Labels" gilt auch für OneDrive, siehe [Liste von ausgeschlossenen Labels](#excluded_labels).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Cloud-Login >](Login_Cloud_Login.de.md)<br>
[Externe Werkzeuge: Dokumenteneditoren >](External_Tools_Document_Editors.de.md)<br>
[Modul Microsoft Teams >](Teams_module.de.md)<br>
[Microsoft: Informationen zu Vertraulichkeitsbezeichnungen >](https://learn.microsoft.com/de-de/purview/sensitivity-labels)

**Weiterführend**<br>
[Persönliche Werkzeuge: File Hub >](../../manual_user/personal_menu/File_Hub.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../../manual_user/personal_menu/Media_Center.de.md)

[Zum Seitenanfang ^](#sharepoint_onedrive)

