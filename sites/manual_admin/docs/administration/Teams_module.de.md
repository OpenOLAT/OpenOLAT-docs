# Modul Microsoft Teams {: #teams_module}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix diese Konfiguration.

Microsoft Teams ist die Webkonferenz-Lösung von Microsoft. In Kursen und Gruppen legen Besitzer:innen und Betreuer:innen damit Online-Termine an, zu denen die Teilnehmenden aus OpenOlat heraus beitreten. Welche Arten von Online-Terminen dabei zur Wahl stehen, legen Systemadministrator:innen für die ganze Instanz fest, zum Beispiel ob jeder Termin ein Datum braucht und damit im Kalender erscheint.

Sie konfigurieren das Modul in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > Microsoft Teams`

Über der Ansicht stehen drei Schaltflächen nebeneinander, die Segmente "Konfiguration", "Online-Termine" und "Kalender". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

![Menüpunkt Microsoft Teams unter Externe Werkzeuge: Modul eingeschaltet, für fünf Orte freigegeben, Online-Termine ohne Datum/permanent auf Aus, Felder für Zugangsdaten unkenntlich](assets/teams_module_overview_v1_de.png){ class="shadow lightbox" title="Modul Microsoft Teams in der System-Administration · 2026.11.27" }

Die Voraussetzungen für die Anbindung an Microsoft 365 beschreibt der Abschnitt [Voraussetzungen](#prerequisites). Wie Besitzer:innen und Betreuer:innen einzelne Online-Termine anlegen, steht im Benutzerhandbuch im Kapitel [Kursbaustein "Microsoft Teams"](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md). Wie die Rollen Organizer, Presenter und Attendee in einem Teams-Meeting vergeben werden und was die Moderator-Einstellung bewirkt, steht dort im Abschnitt [Rollen in MS Teams](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md#teams_roles).

---

## Voraussetzungen {: #prerequisites}

Bevor Sie das Modul einschalten, braucht Ihre Organisation bei Microsoft einen Mandanten (Tenant) mit den erforderlichen Microsoft Teams Lizenzen. Der Mandant ist die Microsoft-365-Umgebung Ihrer Organisation in Microsoft Entra ID, dem früheren Azure Active Directory.

Microsoft Teams nutzt dieselbe App bei Microsoft wie die Anmeldung mit dem Microsoft-Konto. Die App ist die Registrierung von OpenOlat im Microsoft Entra Admin Center, oft Azure-App genannt. Sie richten sie für den Cloud-Login ein: In der System-Administration unter `Administration > Login > Cloud-Login` heisst diese Anbindung "Microsoft Azure Active Directory", auf der Login-Seite heisst der Eintrag "Microsoft Azure AD", siehe [Cloud-Login: Microsoft Azure Active Directory](Login_Cloud_Login.de.md#azure). Eigene Zugangsdaten für Microsoft Teams braucht OpenOlat nicht, auch wenn das Segment "Konfiguration" solche Felder zeigt, siehe [Anwendungs-ID (Client), Geheimer Clientschlüssel, Tenant GUID](#tenant_credentials).

Damit Personen Online-Termine eröffnen können, melden sie sich in OpenOlat mit ihrem Microsoft-Konto der Organisation an (Anmeldung über "Microsoft Azure AD"). OpenOlat erstellt die Online-Termine über die Programmierschnittstelle von Microsoft (Microsoft Graph API) im Namen der angemeldeten Person. Wer sich anders anmeldet, etwa mit OpenOlat-Benutzername und Passwort, sieht beim Online-Termin den Hinweis, dass das Eröffnen die Anmeldung mit dem Microsoft-Konto braucht.

Sollen auch Teilnehmende Online-Termine starten, zum Beispiel eine Lerngruppe ohne Betreuer:in, braucht OpenOlat zusätzlich ein Microsoft-Konto aus dem Mandanten Ihrer Organisation. Es ist die Voraussetzung dafür, dass Teilnehmende Online-Termine eröffnen können. Hinterlegt wird die ID, die das Konto bei Microsoft hat (Object ID). Lassen Sie sie von der Person eintragen, die Ihre Serverkonfiguration verwaltet, denn das Konto lässt sich nur dort hinterlegen. Ohne diese Angabe fehlt in den Online-Terminen die Einstellung "Teilnehmer:innen können den Termin eröffnen", und es starten nur Personen, die Online-Termine verwalten dürfen, in Kursen also Besitzer:innen und Betreuer:innen. Was sie einstellen und was für Teilnehmende gilt, beschreibt die Anleitung [Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.de.md)

Welche Berechtigungen OpenOlat bei dieser Anmeldung von Microsoft verlangt, hängt vom Modul und von der Terminaufzeichnung ab:

- **Immer:** die Grundberechtigungen jeder Anmeldung, also Profil, E-Mail-Adresse und Lesen des eigenen Kontos.
- **Modul "Microsoft Teams" eingeschaltet:** zusätzlich die Berechtigung, Online-Termine anzulegen (`OnlineMeetings.ReadWrite`). Diese Berechtigung kommt laut [Microsoft](https://learn.microsoft.com/de-de/graph/permissions-reference) ohne Administratorzustimmung aus.
- **Zusätzlich Funktion "Terminaufzeichnung" eingeschaltet:** dazu die Berechtigung, Aufzeichnungen zu lesen (`OnlineMeetingRecording.Read.All`). Sie braucht laut [Microsoft](https://learn.microsoft.com/de-de/graph/permissions-reference) die Zustimmung der Administration Ihres Mandanten. Fehlt sie, scheitert die Anmeldung für Personen ohne Administratorrechte im Mandanten, siehe [Berechtigung und Zustimmung bei Microsoft einrichten](#recording_permission).

Bleibt das Modul ausgeschaltet, weil Ihre Organisation Microsoft Teams in OpenOlat nicht nutzt, fragt die Anmeldung nur die Grundberechtigungen ab.

[Zum Seitenanfang ^](#teams_module)

---

## Konfiguration [:octicons-tag-16:{ title="ab Release 15.4 (OO-5124)" }](https://track.frentix.com/issue/OO-5124) {: #tab_config}

Im Segment "Konfiguration" schalten Sie Microsoft Teams für die Instanz ein. Sie bestimmen, wo und mit welchen Varianten Online-Termine entstehen dürfen. Zudem legen Sie fest, ob OpenOlat ihre Aufzeichnungen übernimmt.

### Konfiguration der Microsoft-Teams-Integration {: #teams_config}

Die Felder "Aktivieren für" und "Online-Termine ohne Datum/permanent" erscheinen erst, wenn das Modul eingeschaltet ist.

![Modul eingeschaltet, markiert sind Aktivieren für mit fünf Orten und Online-Termine ohne Datum/permanent auf Ein, Zugangsdaten unkenntlich](assets/teams_module_config_v1_de.png){ class="shadow lightbox" title="Segment Konfiguration im Modul Microsoft Teams · 2026.10.02" }

#### Modul "Microsoft Teams" {: #module_enabled}

Schaltet Microsoft Teams für die ganze Instanz ein oder aus. Ist das Modul ausgeschaltet, steht der Kursbaustein "Microsoft Teams" im Kurseditor nicht zur Auswahl.

#### Aktivieren für {: #activate_for}

Gibt Microsoft Teams einzeln für die Orte frei, an denen Online-Termine entstehen: Kursbaustein "Microsoft Teams", "Kurs Termine", Kursbaustein "Terminplanung", "Gruppen" und "Betreuer:innen-Chat".

#### Online-Termine ohne Datum/permanent [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9666)" }](https://track.frentix.com/issue/OO-9666) {: #permanent_meetings}

Bestimmt, ob in Kursen und Gruppen permanente Reservierungen entstehen dürfen. Eine permanente Reservierung ist ein Online-Termin ohne Beginn und Ende: Er steht dauerhaft offen, erscheint aber in keinem Kalender.<br>
Mit "Ein" (Standard) bietet die Auswahl "Online-Termin hinzufügen" die Variante "Permanente Reservierung hinzufügen" an. Mit "Aus" fehlt diese Variante im Kursbaustein "Microsoft Teams", im Gruppenwerkzeug "Microsoft Teams" und im Kurswerkzeug "Teams". Jeder neue Online-Termin braucht dann Beginn und Ende und erscheint im Kalender. Das hilft Organisationen, die alle Online-Termine planen und im Kalender überblicken wollen.<br>
Bestehende permanente Reservierungen bleiben erhalten, wenn Sie die Option auf "Aus" stellen. Sie lassen sich weiterhin öffnen, bearbeiten und ohne Datum speichern.<br>
Das Modul BigBlueButton kennt dieselbe Einstellung unter dem Namen "Online-Termine ohne Datum", siehe [Modul BigBlueButton](BigBlueButton_module.de.md#tab_config).

#### Anwendungs-ID (Client), Geheimer Clientschlüssel, Tenant GUID {: #tenant_credentials}

Diese drei Felder zeigt das Segment nur, wenn in der Serverkonfiguration Zugangsdaten zu einem Mandanten hinterlegt sind. OpenOlat zeigt sie nur an. Online-Termine entstehen über die Anmeldung der Person mit ihrem Microsoft-Konto und die App aus dem Cloud-Login, siehe [Voraussetzungen](#prerequisites). Massgebend ist die App aus dem Cloud-Login, auch wenn diese Felder eine andere Anwendungs-ID zeigen. Ändern lassen sich die Felder nur in der Serverkonfiguration.

### Terminaufzeichnung [:octicons-tag-16:{ title="ab Release 21.1 (OO-9665)" }](https://track.frentix.com/issue/OO-9665) {: #meeting_recording}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix das Ein- und Ausschalten der Funktion. Berechtigung und Zustimmung in Azure erteilt die Administration Ihres Mandanten bei Microsoft.

Sollen Aufzeichnungen von Online-Terminen in OpenOlat bereitstehen und nach Plan wieder gelöscht werden, schalten Sie hier die Terminaufzeichnung ein. OpenOlat holt dann die fertigen Aufzeichnungen aus Microsoft Teams ab, legt sie beim Online-Termin ab und zeigt sie den gewählten Rollen. Ohne die Funktion bleibt eine Aufzeichnung in Microsoft Teams. Was Besitzer:innen und Betreuer:innen je Online-Termin einstellen, steht im Benutzerhandbuch im Abschnitt [Terminaufzeichnung](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md#meeting_recording).

Der Abschnitt erscheint erst, wenn das Modul eingeschaltet ist. Die vier Einstellungen nach dem Schalter erscheinen erst, wenn die Funktion "Terminaufzeichnung" eingeschaltet ist.

![Abschnitt Terminaufzeichnung mit eingeschalteter Funktion, hervorgehoben die vier Standardeinstellungen zu Terminaufzeichnung, Start der Aufzeichnung, automatischer Veröffentlichung und Löschfrist](assets/teams_module_recording_v2_de.png){ class="shadow lightbox" title="Abschnitt Terminaufzeichnung im Segment Konfiguration · 2026.12.23" }

#### Funktion "Terminaufzeichnung" {: #recording_enabled}

Schaltet die Terminaufzeichnung für die ganze Instanz ein oder aus. Ist sie ausgeschaltet, fehlen die Einstellungen zur Aufzeichnung in jedem Online-Termin, und OpenOlat holt keine Aufzeichnung ab. Das gilt auch für Online-Termine, die früher mit eingeschalteter Terminaufzeichnung gespeichert wurden. Bereits abgeholte Aufzeichnungen bleiben gespeichert, die Online-Termine zeigen sie aber nicht an, und die automatische Löschung ruht, bis die Funktion wieder eingeschaltet ist. Standardmässig ist die Funktion ausgeschaltet. [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9953)" }](https://track.frentix.com/issue/OO-9953)<br>
Zum Einschalten braucht OpenOlat in der Serverkonfiguration einen Schlüssel zum Schutz der Zugriffs-Token. Fehlt er, zeigt der Abschnitt eine Warnung, der Schalter lässt sich nicht einschalten, und OpenOlat lädt keine Aufzeichnungen herunter.<br>
Vor dem Einschalten braucht es Berechtigung und Zustimmung bei Microsoft, siehe [Berechtigung und Zustimmung bei Microsoft einrichten](#recording_permission).

#### Terminaufzeichnung (Standard) {: #recording_default}

Standardwert für neue Online-Termine, "Ein" oder "Aus". Standardmässig ist "Aus" gewählt. Besitzer:innen und Betreuer:innen können den Standardwert je Online-Termin ändern.

#### Aufzeichnung starten (Standard) {: #recording_auto_start}

Standardwert, wann die Aufzeichnung beginnt: "Automatisch, sobald der Online-Termin beginnt" oder "Manuell durch die Sitzungsleitung". Sitzungsleitung ist die Person, die den Online-Termin eröffnet. Standardmässig ist "Manuell durch die Sitzungsleitung" gewählt.

#### Aufzeichnung automatisch veröffentlichen für (Standard) {: #recording_publishing}

Standardwert, für welche Rollen eine Aufzeichnung nach dem Online-Termin sichtbar ist: "Besitzer:innen / Betreuer:innen", "Teilnehmer:innen des Kurses / der Gruppe", "Alle Teilnehmer:innen des Online-Termins (ausser Gäste)" und "Gäste". Ist keine Rolle angekreuzt, veröffentlicht OpenOlat neue Aufzeichnungen nicht automatisch. Besitzer:innen und Betreuer:innen veröffentlichen sie dann nach dem Online-Termin von Hand mit "Veröffentlichen".

#### Aufzeichnungen automatisch löschen {: #recording_deletion}

Anzahl Tage, nach denen OpenOlat eine Aufzeichnung löscht. Die Oberfläche nennt die Frist "Tage nach Termin-Ende", OpenOlat zählt die Tage ab dem Ende der Aufzeichnung. So gilt die Frist auch für Aufzeichnungen aus permanenten Reservierungen, die kein Termin-Ende haben. OpenOlat prüft das einmal täglich in der Nacht. Bleibt das Feld leer oder steht dort 0, löscht OpenOlat keine Aufzeichnung automatisch.<br>
Gelöscht wird nur die Aufzeichnung, nie der Online-Termin. Aufzeichnungen, die Besitzer:innen oder Betreuer:innen als "Aufzeichnung nicht löschbar" markiert haben, bleiben erhalten.

### Berechtigung und Zustimmung bei Microsoft einrichten {: #recording_permission}

Die Funktion "Terminaufzeichnung" verändert die Anmeldung über "Microsoft Azure AD". Sind das Modul "Microsoft Teams" und die Funktion "Terminaufzeichnung" eingeschaltet, verlangt OpenOlat bei jeder dieser Anmeldungen von Microsoft zusätzlich die Berechtigung, Aufzeichnungen von Online-Terminen zu lesen. Diese Berechtigung trägt die Administration Ihres Mandanten bei Microsoft in der App ein, über die sich OpenOlat bei Microsoft anmeldet (Azure-App). Es ist die App, deren "Client ID" in der System-Administration unter `Administration > Login > Cloud-Login` bei "Microsoft Azure Active Directory" steht, siehe [Cloud-Login: Microsoft Azure Active Directory](Login_Cloud_Login.de.md#azure).

Laut [Microsoft](https://learn.microsoft.com/de-de/entra/identity-platform/quickstart-configure-app-access-web-apis) liegt die Berechtigung im Microsoft Entra Admin Center unter:<br>
`Entra ID > App-Registrierungen > "Ihre App" > API-Berechtigungen > Berechtigung hinzufügen > Microsoft Graph > Delegierte Berechtigungen`<br>
Dort wird `OnlineMeetingRecording.Read.All` gewählt und mit "Berechtigungen hinzufügen" abgeschlossen. Mit dieser delegierten Berechtigung liest OpenOlat die Aufzeichnungen im Namen der angemeldeten Person.

Wirksam wird die Berechtigung erst, wenn die Administration Ihres Mandanten bei Microsoft ihr zustimmt. Laut [Microsoft](https://learn.microsoft.com/de-de/graph/permissions-reference) braucht `OnlineMeetingRecording.Read.All` diese Administratorzustimmung. Erteilen darf sie laut [Microsoft](https://learn.microsoft.com/de-de/entra/identity/enterprise-apps/grant-admin-consent) eine Person mit der Rolle "Cloudanwendungsadministrator" oder "Anwendungsadministrator" bei Microsoft. Sie öffnet dieselbe App und klickt unter "API-Berechtigungen" auf die Schaltfläche für die Administratorzustimmung. Fehlt die Zustimmung, verlangt Microsoft bei der Anmeldung die Genehmigung einer Administratorin oder eines Administrators. Für Personen ohne Administratorrechte im Mandanten scheitert die Anmeldung über "Microsoft Azure AD" dann. [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9888)" }](https://track.frentix.com/issue/OO-9888)

![Drei Stufen von Berechtigungen bei der Anmeldung über Azure AD, für die dritte braucht es die Zustimmung im Mandanten](assets/teams_module_azure_permissions_v1_de.svg){ class="shadow lightbox" title="Berechtigungen der Anmeldung über Microsoft Azure AD · 2026.11.12" }

Gehen Sie deshalb in dieser Reihenfolge vor, sobald der Schlüssel in der Serverkonfiguration hinterlegt ist:

1. Lassen Sie in Azure die Berechtigung eintragen und ihr zustimmen.
2. Halten Sie ein Konto der System-Administration bereit, das sich mit OpenOlat-Benutzername und Passwort anmelden kann: Es ist der Weg zurück, falls die Zustimmung fehlt.
3. Schalten Sie in OpenOlat die Funktion "Terminaufzeichnung" ein und speichern Sie. Ab der nächsten Anmeldung über "Microsoft Azure AD" fragt OpenOlat die Berechtigung ab.

Verlangt Microsoft bei der Anmeldung über "Microsoft Azure AD" unerwartet die Genehmigung einer Administratorin oder eines Administrators, prüfen Sie zuerst, ob die Funktion "Terminaufzeichnung" eingeschaltet ist. Scheitert die Anmeldung, weil die Zustimmung fehlt, gibt es zwei Wege zurück: Die Administration Ihres Mandanten bei Microsoft erteilt die Zustimmung, oder eine Systemadministratorin oder ein Systemadministrator schaltet die Funktion "Terminaufzeichnung" aus und speichert. Für den zweiten Weg braucht es eine Anmeldung bei OpenOlat ohne Azure AD, zum Beispiel mit OpenOlat-Benutzername und Passwort. Leitet OpenOlat beim Aufruf automatisch zu Microsoft weiter, erreichen Sie diese Anmeldung über die Adresse Ihrer Installation mit dem Zusatz `/maintenance/`, siehe [Cloud-Login: Automatische Umleitung](Login_Cloud_Login.de.md#automatic_redirect).

---

## Online-Termine {: #tab_online-meetings}

Im Segment "Online-Termine" behalten Sie alle Online-Termine von Microsoft Teams in der Instanz im Blick und räumen nicht mehr benötigte Termine auf.

Die Tabelle zeigt je Termin "Name", "Ohne Datum", "Beginn", "Ende" und "Kontext". Über die Suche finden Sie einzelne Termine. Mit "Löschen" entfernen Sie einen Termin, oder mehrere markierte Termine gesammelt. OpenOlat löscht dabei auch den Kalendereintrag und die übernommenen Aufzeichnungen.

Ein Klick auf den Kontext öffnet die Gruppe oder den Kurs, in dem der Termin angelegt ist. Bei einem Termin aus einem Kursbaustein öffnet er direkt diesen Kursbaustein. Bei Online-Terminen, die über die Option "Kurs Termine" entstehen, bleibt die Spalte "Kontext" leer.

![Alle Online-Termine der Instanz mit Kontext als Link zu Kurs oder Gruppe und Löschen je Zeile, bei einem Teil der Termine bleibt Kontext leer](assets/teams_module_meetings_v1_de.png){ class="shadow lightbox" title="Segment Online-Termine im Modul Microsoft Teams · 2026.10.02" }

---

## Kalender {: #tab_calendar}

Im Segment "Kalender" sehen Sie, wann viele Online-Termine gleichzeitig stattfinden, und erkennen Engpässe früh. Die Ansicht öffnet in der Woche und zeigt alle Online-Termine von Microsoft Teams mit Beginn und Ende. Permanente Reservierungen erscheinen hier nicht, weil sie kein Datum haben.

Über "Monat", "Woche", "Tag" und "Jahr" wechseln Sie die Ansicht. "Jahr" listet die Online-Termine des Jahres untereinander auf.

![Ansicht Woche mit allen Online-Terminen von Microsoft Teams, gleichzeitige Termine stehen nebeneinander](assets/teams_module_calendar_v1_de.png){ class="shadow lightbox" title="Segment Kalender im Modul Microsoft Teams · 2026.10.02" }

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Microsoft Teams" >](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md)<br>
[Cloud-Login >](Login_Cloud_Login.de.md)<br>
[Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams? >](../../manual_how-to/teams_participants_open/teams_participants_open.de.md)<br>
[Microsoft: Berechtigungsreferenz für Microsoft Graph >](https://learn.microsoft.com/de-de/graph/permissions-reference)<br>
[Modul BigBlueButton >](BigBlueButton_module.de.md)<br>
[Microsoft: App-Registrierung und API-Berechtigungen >](https://learn.microsoft.com/de-de/entra/identity-platform/quickstart-configure-app-access-web-apis)<br>
[Microsoft: Mandantenweite Administratorzustimmung erteilen >](https://learn.microsoft.com/de-de/entra/identity/enterprise-apps/grant-admin-consent)

**Weiterführend**<br>
[Gruppenwerkzeuge >](../../manual_user/groups/Using_Group_Tools.de.md)<br>
[Virtuelle Klassenzimmer >](../../manual_user/basic_concepts/Virtual_classrooms.de.md)

[Zum Seitenanfang ^](#teams_module)
