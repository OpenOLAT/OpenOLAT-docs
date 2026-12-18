# SharePoint / OneDrive {: #sharepoint_onedrive}

!!! info "frentix-Kund:innen"

    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Aktivierung.

Mit der Integration holen Benutzer:innen Dateien aus SharePoint und OneDrive nach OpenOlat und legen, je nach Konfiguration, Dateien aus OpenOlat dort ab. SharePoint und OneDrive erscheinen als Buttons im Dialog "Dateien hinzufügen", etwa in Ordnern im File Hub, im Media Center, in Projekten und bei Kommentaren, und beim Kopieren einer Datei aus OpenOlat. Voraussetzung ist, dass Ihre Organisation die erforderlichen Lizenzen von Microsoft hat.


## SharePoint [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7510)" }](https://track.frentix.com/issue/OO-7510){:target="_blank"} {: #sharepoint}

Die Anmeldung über "Microsoft Azure AD" (Single Sign-on, SSO), Microsoft Teams und SharePoint nutzen dieselbe App bei Microsoft: die App, die Sie für den Cloud-Login "Microsoft Azure Active Directory" registrieren, siehe [Cloud-Login: Microsoft Azure Active Directory](Login_Cloud_Login.de.md#azure).


### Voraussetzung

Voraussetzung für SharePoint ist die Anmeldung über "Microsoft Azure AD": OpenOlat greift mit dem Microsoft-Konto der angemeldeten Person auf die Dateien zu. SharePoint und OneDrive erscheinen deshalb nur für Personen, die sich über "Microsoft Azure AD" angemeldet haben. Microsoft hat den Dienst Azure Active Directory in Microsoft Entra ID umbenannt. Für SharePoint ergänzen Sie in derselben App nur die entsprechenden Berechtigungen.

!!! tip "Tipp"

    Bei dieser Gelegenheit lässt sich auch "Office for the web" einschalten, mit dem Personen Word-, Excel- und PowerPoint-Dateien direkt im Browser anzeigen und bearbeiten. Dafür braucht die App bei Microsoft keine Änderung. Sie schalten es in der System-Administration ein unter `Administration > Externe Werkzeuge > Dokumenteneditoren`, Tab "Office for the web", siehe [Externe Werkzeuge: Dokumenteneditoren](External_Tools_-_Administration/index.de.md#dokumenteneditoren).


### Abfolge der Konfiguration

1. Registrieren Sie OpenOlat bei Microsoft als App, siehe [Cloud-Login: Microsoft Azure Active Directory](Login_Cloud_Login.de.md#azure).
2. Ergänzen Sie bei Microsoft in der App die Berechtigungen für die Anmeldung und für SharePoint. Nutzen Sie das Modul Microsoft Teams und dessen Funktion "Terminaufzeichnung", kommen die Berechtigungen für Teams dazu, siehe [Modul Microsoft Teams: Voraussetzungen](Teams_module.de.md#prerequisites).
3. Erzeugen Sie bei Microsoft den geheimen Clientschlüssel für OpenOlat, in OpenOlat heisst das Feld dafür "Client secret", siehe [Cloud-Login: Geheimen Clientschlüssel bei Microsoft erzeugen](Login_Cloud_Login.de.md#azure_client_secret).
4. Fügen Sie in OpenOlat im Cloud-Login "Microsoft Azure Active Directory" hinzu und tragen Sie "Client ID" und "Client secret" ein. Den Cloud-Login finden Sie in der System-Administration unter `Administration > Login > Cloud-Login`.
5. Melden Sie sich selbst über "Microsoft Azure AD" bei OpenOlat an. Die Suche nach Sites im nächsten Schritt läuft mit diesem Konto.
6. Schalten Sie in OpenOlat das Modul "Microsoft SharePoint / OneDrive" ein und tragen Sie die Sites ein, die Personen sehen sollen, siehe [Konfiguration von Microsoft SharePoint Integration](#sharepoint_config).


### Konfiguration von Microsoft SharePoint Integration {: #sharepoint_config}

In der Konfiguration legen Sie fest, wer SharePoint und OneDrive in OpenOlat nutzt und welche Sites und Dateien dabei erscheinen. Sie finden sie in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > Microsoft SharePoint / OneDrive`

Die Felder erscheinen schrittweise. Ist das Modul eingeschaltet, erscheinen "SharePoint", "OneDrive" und "Liste von ausgeschlossenen Labels". Ist zusätzlich "SharePoint" eingeschaltet, erscheinen "Hochladen", "SharePoint aktivieren für…", "Liste von erlaubten Sites und Drives" und "Liste von ausgeschlossenen Sites und drives". Alle Änderungen gelten erst, wenn Sie "Speichern" klicken.

![Modul, SharePoint, Hochladen und OneDrive markiert, darunter Rollenauswahl und Listen der Sites und Drives: Hier schalten Sie das Modul sowie SharePoint und OneDrive einzeln ein](assets/sharepoint_config_v2_de.png){ class="shadow lightbox" title="Seite Microsoft SharePoint / OneDrive in der System-Administration · 2026.11.27" }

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
Die Liste ist eine Tabelle mit einer Zeile je Site oder Drive. Die Überschriften der Spalten stehen auch in der deutschen Oberfläche englisch. Zwei Spalten tragen dieselbe Überschrift "Site Name": Die erste zeigt den Anzeigenamen der Site, die zweite ihren technischen Namen bei Microsoft. "Drive Name" zeigt den Namen der Dokumentbibliothek. Ist diese Zelle leer, steht die ganze Site mit allen ihren Dokumentbibliotheken in der Liste. Die Spalten "Site ID" und "Drive ID" sind standardmässig ausgeblendet.<br>
Neue Einträge fügen Sie mit dem Button "Sites oder Drives hinzufügen" hinzu. Mit "Entfernen" in der Zeile und einer Bestätigung nehmen Sie eine Site oder einen Drive wieder aus der Liste.

#### Sites oder Drives hinzufügen {: #add_sites_or_drives}

Der Button "Sites oder Drives hinzufügen" ("Add sites or drives") öffnet den Dialog "Suche Sites und Drives". Geben Sie einen Suchbegriff ein, etwa den Namen der Site. Die gefundenen Sites erscheinen als Baum, unter jeder Site ihre Dokumentbibliotheken. Markieren Sie die gewünschten Sites oder Dokumentbibliotheken und klicken Sie im Dialog auf "Sites oder Drives hinzufügen". Einträge kommen nur über diesen Dialog in die Liste.<br>
Eine markierte Site bringt alle ihre Dokumentbibliotheken mit, eine markierte Dokumentbibliothek nur sich selbst. Stehen von einer Site sowohl die Site als auch einzelne Drives in der Liste, erscheinen nur diese Drives.<br>
Die Suche läuft mit dem Microsoft-Konto, mit dem Sie angemeldet sind. Melden Sie sich deshalb vorher über "Microsoft Azure AD" an: Sind Sie mit Benutzername und Passwort angemeldet, melden Sie sich ab und auf der Login-Seite über "Microsoft Azure AD" wieder an. Sonst zeigt OpenOlat statt des Dialogs die Warnung "Sie müssen sich mit Microsoft Azure einloggen, um durch die SharePoint Sites und Drives zu suchen." Scheitert die Suche bei Microsoft, meldet OpenOlat "SharePoint kann nicht die Suchanfrage bearbeiten."

#### Liste von ausgeschlossenen Sites und drives {: #excluded_sites}

Blendet Dokumentbibliotheken der erlaubten Sites nach ihrem Namen aus. Tragen Sie je Zeile einen Namen ein. OpenOlat blendet in allen erlaubten Sites jede Dokumentbibliothek aus, deren Name genau einem Eintrag entspricht. Gross- und Kleinschreibung spielt dabei keine Rolle. Tragen mehrere Sites eine Dokumentbibliothek mit demselben Namen, verschwindet sie deshalb überall. Gilt der Ausschluss nur für eine Site, nehmen Sie stattdessen in die "Liste von erlaubten Sites und Drives" nur die gewünschten Drives dieser Site auf.

#### Liste von ausgeschlossenen Labels {: #excluded_labels}

Hält vertrauliche Dokumente aus OpenOlat heraus. Tragen Sie je Zeile den angezeigten Namen einer [Vertraulichkeitsbezeichnung](https://learn.microsoft.com/de-de/purview/sensitivity-labels) von Microsoft ein (englisch "sensitivity label"), etwa "Streng vertraulich". OpenOlat blendet in SharePoint und OneDrive Dateien und Ordner aus, die bei Microsoft eine Vertraulichkeitsbezeichnung mit diesem Namen tragen, sofern die Bezeichnung Schutzeinstellungen anwendet, etwa eine Verschlüsselung.

---

## OneDrive {: #onedrive}

OneDrive richten Sie gleich ein wie SharePoint: mit derselben App bei Microsoft und derselben Anmeldung über "Microsoft Azure AD". Im Modul "Microsoft SharePoint / OneDrive" schalten Sie dazu "OneDrive" ein, siehe [OneDrive](#onedrive_enabled).

Jede Person sieht unter "OneDrive" ihr eigenes OneDrive. Es steht allen Personen offen, die sich über "Microsoft Azure AD" angemeldet haben, ohne Rollenauswahl und ohne Liste der Sites. Dateien legen sie dort unabhängig vom Feld "Hochladen" ab. Die "Liste von ausgeschlossenen Labels" gilt auch für OneDrive, siehe [Liste von ausgeschlossenen Labels](#excluded_labels).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Cloud-Login >](Login_Cloud_Login.de.md)<br>
[Externe Werkzeuge: Übersicht >](External_Tools_-_Administration/index.de.md)<br>
[Modul Microsoft Teams >](Teams_module.de.md)<br>
[Microsoft: Informationen zu Vertraulichkeitsbezeichnungen >](https://learn.microsoft.com/de-de/purview/sensitivity-labels)

**Weiterführend**<br>
[Persönliche Werkzeuge: File Hub >](../../manual_user/personal_menu/File_Hub.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../../manual_user/personal_menu/Media_Center.de.md)

[Zum Seitenanfang ^](#sharepoint_onedrive)

