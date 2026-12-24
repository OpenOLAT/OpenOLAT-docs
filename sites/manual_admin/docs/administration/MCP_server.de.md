# MCP-Server {: #mcp_server}

Wer mit einem KI-Client wie Claude Code arbeitet, möchte ihn nach den eigenen Kursen, den Terminen der Woche oder den offenen To-dos fragen, ohne Listen aus OpenOlat zu kopieren. Über den MCP-Server greift der KI-Client im Namen einer Person auf OpenOlat zu. MCP steht für Model Context Protocol, ein offenes Protokoll, über das KI-Clients Funktionen anderer Systeme aufrufen. Diese Funktionen heissen Tools. Der Client liest, was die Person in OpenOlat sehen darf, und ändert in Projekten und To-dos, was sie dort ändern darf. Die Organisation behält dabei die Kontrolle: Sie bestimmt, wer welche Tools erhält, begrenzt die Anfragen und widerruft bei Bedarf den Zugang.

Ein KI-Client meldet sich mit einem persönlichen MCP-Token am MCP-Server an, einem geheimen Schlüssel. Personen erstellen ihr Token selbst in den [Einstellungen des persönlichen Menüs](../../manual_user/personal_menu/Settings.de.md#tab_mcp). Welche Tools der Client damit aufruft, bestimmen die aktiven Profile, die für die Person gelten. Zugang erhalten registrierte Konten. Gäste und eingeladene Personen arbeiten über die Weboberfläche. Eine Anfrage scheitert, wenn das Token widerrufen oder abgelaufen ist, wenn der MCP-Server ausgeschaltet ist oder wenn für die Person kein aktives Profil gilt. Stellt ein Konto zu viele Anfragen, weist der Server sie vorübergehend ab, siehe [Limite für Anfragen](#configuration_rate_limit). Die Tools eines Moduls erhält der Client, sobald das Modul eingeschaltet ist.

![Kette vom KI-Client mit MCP-Token über MCP-Server und passende aktive Profile zu den Tools und den Rechten der Person, darunter die drei Fälle, in denen eine Anfrage scheitert](assets/admin_core_config_mcp_access_chain_v1_de.svg){ class="shadow lightbox" title="Vom KI-Client zum Recht in OpenOlat · 2026.12.16" }

Systemadministrator:innen richten den MCP-Server in der System-Administration ein, unter:<br>
`Administration > Core-Konfiguration > MCP-Server`

Oben auf der Seite stehen vier Schaltflächen nebeneinander, die Segmente. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. In diesen Segmenten arbeiten Sie:

* "Konfiguration": den standardmässig ausgeschalteten MCP-Server einschalten und die Werte für Tokens, Limiten und das Audit-Log festlegen, siehe [Konfiguration](#configuration).
* "Profile": festlegen, welche Personen welche Tools erhalten, siehe [Profile](#profiles).
* "Tokens": alle MCP-Tokens aller Personen einsehen und widerrufen, siehe [Tokens](#tokens).
* "Audit-Log": die protokollierten Aufrufe des MCP-Servers auswerten, siehe [Audit-Log](#audit_log).

[Zum Seitenanfang ^](#mcp_server)

---


## Konfiguration [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #configuration}

Im Segment "Konfiguration" schalten Sie den MCP-Server ein und legen fest, wie lange Tokens gelten, wie viele Anfragen ein Konto stellen darf und was das Audit-Log festhält. Die Abschnitte "Tokens", "Limite für Anfragen (Rate Limiting)" und "Audit-Log" erscheinen nach dem Einschalten. Ihre Änderungen übernehmen Sie mit "Speichern".


### MCP-Server einschalten {: #configuration_server}

Mit dem Schalter "MCP-Server" machen Sie den Server für KI-Clients erreichbar. Eingeschaltet zeigt der Abschnitt die "Endpunkt-URL", die Adresse, mit der sich ein Client verbindet, und im Feld "Claude Code" den Befehl, der Claude Code mit OpenOlat verbindet. Die Person führt ihn im Terminal ihres Geräts aus und ersetzt dabei den Platzhalter `<token>` durch ihr persönliches Token.

Nur bei eingeschaltetem Server nimmt OpenOlat Anfragen an und zeigt das Segment "MCP" in den Einstellungen der Personen und den Tab "MCP" in der Benutzerverwaltung.


### Tokens {: #configuration_tokens}

Der Abschnitt "Tokens" legt fest, wer Tokens erstellt und wie lange sie gelten:

* "Self-Service" mit der Option "Personen dürfen Tokens erstellen": Personen, für die ein aktives Profil gilt, erstellen ihre Tokens selbst in den Einstellungen. Standardmässig eingeschaltet. Administrator:innen, Benutzerverwalter:innen und Systemadministrator:innen erstellen Tokens unabhängig von dieser Option im [Tab "MCP" der Benutzerverwaltung](../usermanagement/Configure_User.de.md#mcp) und übergeben sie der Person. Dort entsteht ein Token auch für eine Person, für die noch kein aktives Profil gilt. Ihr Client ruft damit Tools auf, sobald ein Profil gilt.
* "Maximale Anzahl Tokens pro Konto": standardmässig 5, 0 für unbegrenzt. Die Grenze gilt für beide Wege, für den Self-Service und für die Benutzerverwaltung.
* "Gültigkeit der Tokens (Tage)": standardmässig 365, 0 für unbegrenzt. OpenOlat weist abgelaufene Tokens ab und löscht sie jede Nacht.
* "Sitzungs-Timeout (Sekunden)": standardmässig 300. Eine MCP-Sitzung ist die laufende Verbindung eines Clients mit seinem Token. Nach so vielen Sekunden ohne Anfrage endet sie. Mit der nächsten Anfrage beginnt eine neue Sitzung. Die laufenden Sitzungen sehen Sie unter [Aktive Sitzungen](System.de.md#active_sessions_mcp) im Segment "MCP-Sitzungen".


### Limite für Anfragen {: #configuration_rate_limit}

Der Abschnitt "Limite für Anfragen (Rate Limiting)" schützt OpenOlat vor Clients, die zu viele Anfragen stellen. Der Schalter "Limite für Anfragen" ist standardmässig eingeschaltet. Er zeigt vier Werte:

* "Anfragen pro Minute pro Konto": standardmässig 120. Ein Profil legt für seine Personen bei Bedarf einen eigenen Wert fest, siehe [Profil erstellen und bearbeiten](#profile_edit).
* "Maximale parallele Anfragen pro Konto": standardmässig 2.
* "Maximale parallele Anfragen pro Knoten": standardmässig 32, für alle Konten zusammen auf einem Server. Läuft OpenOlat im Cluster auf mehreren Servern, heisst jeder dieser Server Knoten. Der Wert hält Server und Datenbank für die Arbeit in der Weboberfläche frei. 0 schaltet diese Begrenzung aus.
* "Anfragen pro Minute pro IP-Adresse (ohne Authentifizierung)": standardmässig 30. Der Wert gilt für Anfragen ohne gültiges Token und für Anfragen mit einem Token, für dessen Person kein aktives Profil gilt.

Eine Anfrage über der Limite weist der Server mit dem HTTP-Status 429 (zu viele Anfragen) ab. Die Antwort sagt dem Client im Header Retry-After, wann er es wieder versuchen kann. OpenOlat zählt die Anfragen pro Knoten. Im Cluster ist die wirksame Limite deshalb der eingestellte Wert mal die Anzahl Knoten, bei 120 Anfragen pro Minute und zwei Knoten also 240.


### Audit-Log {: #configuration_audit_log}

Der Abschnitt "Audit-Log" legt fest, welche Anfragen an den MCP-Server OpenOlat protokolliert. Mit dem Schalter "Audit-Log" schalten Sie das Protokoll ein, standardmässig ist es eingeschaltet. Eingeschaltet hält es jeden Aufruf eines Tools fest, das Daten ändert, und jede abgewiesene oder fehlgeschlagene Anfrage. Dazu erscheinen zwei Optionen:

* "Lesende Aufrufe protokollieren": hält zusätzlich die Aufrufe lesender Tools fest und die Anfragen, mit denen ein Client die Verbindung aufbaut und die Liste seiner Tools abruft, eine Zeile pro Anfrage. Standardmässig ausgeschaltet. Eingeschaltet wächst das Audit-Log schnell. Schalten Sie die Option deshalb nur ein, um einen Client mit vielen Anfragen zu untersuchen, und danach wieder aus.
* "Tool-Argumente speichern": speichert die Werte, die der Client einem Tool übergibt. Standardmässig eingeschaltet. Die Werte geheimer Felder wie Passwörter oder Tokens maskiert OpenOlat. Mit "Maximale Grösse der Argumente (Bytes)" begrenzen Sie die gespeicherte Menge, standardmässig 16384 Bytes.

Der Abschnitt zeigt an, nach wie vielen Tagen OpenOlat die Einträge löscht. Den Wert legen Sie auf der Seite REST-API mit "Aufbewahrung (Tage, 0 = unbegrenzt)" fest. Das Feld erscheint dort, wenn "REST-API-Zugang" und das Audit-Log der REST-API eingeschaltet sind. Der Wert gilt für die Einträge der REST-API und des MCP-Servers. Ohne REST-API gilt der zuletzt gespeicherte Wert, standardmässig 365 Tage. Mehr dazu unter [REST-API: Aufbewahrung](REST_API.de.md#audit_log_retention).

[Zum Seitenanfang ^](#mcp_server)

---


## Profile [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #profiles}

Ein Profil legt fest, welche Tools eine Gruppe von Personen erhält. MCP-Zugang hat eine Person, für die mindestens ein aktives Profil gilt. Gelten mehrere aktive Profile, erhält sie die Tools aller dieser Profile zusammen. Die Tools arbeiten mit den Rechten der Person.

Das Segment "Profile" listet alle Profile mit den Spalten "Name", "Kennung", "Typ", "Organisationen", "Aktiv", "Tools", "Mitglieder" mit der Anzahl Mitglieder, "Anfragen pro Minute" und "Mitgliederliste". Mit "Profil erstellen" legen Sie ein neues Profil an. Ein Klick auf den Namen oder auf "Bearbeiten" öffnet ein bestehendes Profil.


### Rollenprofil und Personenprofil {: #profile_types}

Ein Profil gilt auf eine von zwei Arten:

* "Rollenprofil": gilt für alle Personen mit einer der gewählten Rollen, zum Beispiel für alle Autor:innen. Passt, wenn eine ganze Personengruppe dieselben Tools erhalten soll.
* "Personenprofil": gilt für die Personen, die Sie als Mitglieder hinzufügen. Passt für einen Pilotversuch mit einzelnen Personen oder für Tools, die Daten ändern.

Beide Arten gelten nur in den Organisationen, die Sie im Profil wählen, und in allen Organisationen darunter. Ein Rollenprofil wirkt, wenn die Person eine der Rollen in einer dieser Organisationen hat. Ein Personenprofil wirkt, wenn die Person Mitglied ist und in einer dieser Organisationen die Rolle Benutzer:in hat.


### Profil erstellen und bearbeiten {: #profile_edit}

Der Dialog "Profil erstellen" hat zwei Abschnitte. Im Abschnitt "Allgemein" stehen diese Angaben:

* "Kennung": 3 bis 64 Kleinbuchstaben, Ziffern und Bindestriche. An der Kennung erkennen Sie das Profil in der Liste und unter "Zugang einer Person prüfen". Sie legen sie nur beim Erstellen fest.
* "Name" und "Beschreibung": sagen den Systemadministrator:innen und in der Benutzerverwaltung, wozu das Profil dient.
* "Aktiv": nur aktive Profile geben Tools. Ein neues Profil ist zuerst ausgeschaltet. So stellen Sie es in Ruhe zusammen und schalten es ein, wenn es fertig ist.
* "Typ": "Rollenprofil" oder "Personenprofil", siehe [Rollenprofil und Personenprofil](#profile_types). Den Typ legen Sie nur beim Erstellen fest.
* "Organisationen": die Organisationen, in denen das Profil gilt. Das Feld erscheint, wenn das Modul Organisationen eingeschaltet ist. Für ein neues Profil ist die [Standardorganisation](Modules_Organisations.de.md#edit_metadata) vorgewählt. Ist das Modul ausgeschaltet, gilt ein neues Profil in der Standardorganisation.
* "Rollen": nur beim Rollenprofil, die Rollen, für die das Profil gilt.
* "Anfragen pro Minute": ersetzt für die Personen dieses Profils den Standardwert aus dem Segment "Konfiguration", von 1 bis 100000. Bleibt das Feld leer, gilt der Standardwert. Gelten für eine Person mehrere Profile mit einem Wert, gilt der höchste.

Im Abschnitt "Tools" wählen Sie die Tools des Profils, siehe [Tools wählen](#profile_tools). Mit "Speichern" übernehmen Sie das Profil.


### Tools wählen {: #profile_tools}

Der Abschnitt "Tools" zeigt die Tools als Baum. Jede Tool-Gruppe, etwa "Kurse" oder "Projekte", bildet einen Zweig. Darunter steht in der Spalte "Objekt" je eine Zeile für die Art von Daten, mit denen die Tools arbeiten, etwa "Meine Kurse" oder "Notizen". Die Spalte "Lesen" enthält das Tool, das diese Daten liest, die Spalte "Ändern" das Tool, das sie erstellt, ändert oder löscht. Jedes Tool hat ein Kontrollkästchen mit seinem technischen Namen, etwa `course_query`. Neben jeder Tool-Gruppe wählt "Nur lesende Tools wählen" die lesenden Tools der Gruppe und hebt die Wahl der ändernden auf. "Alle Tools wählen" wählt alle Tools der Gruppe. Für ein Profil, das nur liest, klicken Sie bei jeder Tool-Gruppe auf "Nur lesende Tools wählen".

![Im Abschnitt Tools je Tool-Gruppe die lesenden Tools in der Spalte Lesen und die ändernden in der Spalte Ändern anhaken, neben jeder Gruppe Nur lesende Tools wählen und Alle Tools wählen](assets/admin_core_config_mcp_profile_tools_v1_de.png){ class="shadow lightbox" title="Abschnitt Tools im Dialog Profil erstellen unter Administration > Core-Konfiguration > MCP-Server · 2026.12.16" }

Gehört ein Tool zu einem ausgeschalteten Modul, steht daneben "nicht verfügbar: Das Modul ist ausgeschaltet". OpenOlat bietet ein solches Tool den Clients an, sobald das Modul eingeschaltet ist. Was jedes Tool tut und welches Modul es braucht, steht unter [Tool-Gruppen](#tool_groups).

Kommen mit einem Update neue Tools dazu, wählen Sie sie im Profil, wenn die Personen sie erhalten sollen.


### Mitglieder eines Personenprofils {: #profile_members}

Bei einem Personenprofil öffnet "Mitglieder bearbeiten" in der Spalte "Mitgliederliste" die Liste der Mitglieder. Mit "Personen hinzufügen" nehmen Sie Personen auf, mit "Entfernen" nehmen Sie eine Person heraus. Das Profil wirkt für Mitglieder, die in einer seiner Organisationen die Rolle Benutzer:in haben. Eine entfernte Person behält den MCP-Zugang, wenn ein anderes aktives Profil für sie gilt.

Administrator:innen und Benutzerverwalter:innen nehmen Personen ihrer Organisationen auch im [Tab "MCP" der Benutzerverwaltung](../usermanagement/Configure_User.de.md#mcp) mit dem Schalter "Mitglied" in ein Personenprofil auf.


### Profil löschen {: #profile_delete}

Mit "Löschen" entfernen Sie ein Profil endgültig. Im Dialog "Profil löschen" bestätigen Sie mit dem Kontrollkästchen "Ich habe verstanden, dass das Profil endgültig gelöscht wird." und dem Button "Profil löschen". Personen, die nur über dieses Profil MCP-Zugang haben, verlieren ihn sofort. Möchten Sie ein Profil nur vorübergehend stilllegen, schalten Sie stattdessen "Aktiv" aus.


### Zugang einer Person prüfen {: #access_check}

Fragt eine Person, warum ihr Client ein Tool nicht aufruft, klicken Sie im Segment "Profile" auf den Button "Zugang einer Person prüfen". Sie suchen die Person und sehen ihren MCP-Zugang:

* "Passende Profile": die Kennungen der aktiven Profile, die für die Person gelten.
* "Anfragen pro Minute": der Wert, der für sie gilt, mit dem Vermerk, ob er aus dem Segment "Konfiguration" oder aus einem Profil stammt.
* "MCP-Tokens dieser Person": die Anzahl ihrer Tokens.
* "Aktivierte Tools": die Tools aller passenden Profile, nach Tool-Gruppen geordnet. Tools, die Daten ändern, tragen den Vermerk "ändert Daten".

Gilt kein aktives Profil, meldet die Prüfung "Kein MCP-Zugang: Für dieses Konto gilt kein aktives Profil." Ist der MCP-Server ausgeschaltet, sagt die Prüfung, dass das Ergebnis gilt, sobald er eingeschaltet ist. Mit "Andere Person prüfen" prüfen Sie die nächste Person.

[Zum Seitenanfang ^](#mcp_server)

---


## Standardprofile [:octicons-tag-16:{ title="ab Release 21.2 (OO-9911)" }](https://track.frentix.com/issue/OO-9911) {: #default_profiles}

Beim ersten Start nach der Installation oder nach dem Update auf Release 21.2 legt OpenOlat vier Profile an, sofern noch kein Profil besteht. Sie zeigen typische Zuteilungen und dienen als Ausgangspunkt für eigene Profile. Alle vier sind ausgeschaltet und mit der Standardorganisation verknüpft. Sie wirken, sobald der MCP-Server eingeschaltet ist und Sie sie aktivieren. Das Personenprofil "Project pilot" braucht dazu noch Mitglieder, siehe [Mitglieder eines Personenprofils](#profile_members). Ihre Namen stehen auch in der deutschen Oberfläche englisch.

![Je Standardprofil auf einen Blick, welche der sechs Tool-Gruppen es nur liest und welche es liest und ändert](assets/admin_core_config_mcp_default_profiles_v1_de.svg){ class="shadow lightbox" title="Standardprofile und ihre Tool-Gruppen · 2026.12.16" }

| Profil | Gilt für | Tools |
|--------|----------|-------|
| Learner | Rollenprofil für Benutzer:innen | "Allgemein", "Kurse", "Termine / Absenzen", "Abonnements" und "To-dos", jeweils lesend |
| Lecture manager | Rollenprofil für Absenzenverwalter:innen | wie Learner |
| Author | Rollenprofil für Autor:innen | wie Learner, dazu die sieben lesenden Tools von "Projekte" |
| Project pilot | Personenprofil für seine Mitglieder | "Allgemein" und "Abonnements" lesend, alle 13 Tools von "Projekte" und beide Tools von "To-dos", lesend und ändernd |

In der Spalte "Kennung" des Segments "Profile" und unter "Passende Profile" in "Zugang einer Person prüfen" erscheinen sie mit ihren Kennungen `default-learner`, `default-lecturemanager`, `default-author` und `default-project-pilot`.

Sie bearbeiten, aktivieren und löschen die Standardprofile wie jedes andere Profil. Brauchen Sie ein gelöschtes Standardprofil wieder, legen Sie es mit diesen Angaben als eigenes Profil an.

[Zum Seitenanfang ^](#mcp_server)

---


## Tool-Gruppen {: #tool_groups}

Die 19 Tools des MCP-Servers stehen im Profil-Editor in sechs Gruppen. Jedes Tool arbeitet wie die entsprechende Ansicht der Oberfläche und mit den Rechten der Person. Tools, deren Namen auf `_query` enden, lesen Daten. Tools, deren Namen auf `_modify` enden, ändern Daten. Gehört ein Tool zu einem ausgeschalteten Modul, bietet OpenOlat es den Clients erst an, wenn das Modul eingeschaltet ist.


### Allgemein [:octicons-tag-16:{ title="ab Release 21.2 (OO-9911)" }](https://track.frentix.com/issue/OO-9911) {: #tool_group_general}

Das Tool `openolat_whoami` (Objekt "Konto") sagt dem Client, für wen er handelt: Konto, Rollen, passende Profile und die Tools, die die Person erhält. Es steht immer zur Verfügung.


### Kurse [:octicons-tag-16:{ title="ab Release 21.2 (OO-9913)" }](https://track.frentix.com/issue/OO-9913) {: #tool_group_courses}

Das Tool `course_query` (Objekt "Meine Kurse") liest die Kurse, die die Person unter "Meine Kurse" sieht: als Teilnehmer:in, Betreuer:in oder Besitzer:in, direkt, über eine Gruppe oder über ein Curriculumselement. Der Client filtert nach laufenden, kommenden und beendeten Kursen. Zu einem Kurs liefert das Tool Beschreibung, Status, Durchführungszeitraum und den eigenen Fortschritt, soweit OpenOlat ihn der Person zeigt. Das Tool steht immer zur Verfügung.


### Termine / Absenzen [:octicons-tag-16:{ title="ab Release 21.2 (OO-9914)" }](https://track.frentix.com/issue/OO-9914) {: #tool_group_lectures}

Das Tool `lecture_query` (Objekt "Termine") liest die eigenen Termine als Teilnehmer:in oder als Lehrperson in einem Zeitfenster, standardmässig 14 Tage ab heute, höchstens 366 Tage. Zu jedem Termin liefert es Kurs, Ort, Lehrpersonen und den Status der Absenzenerfassung. Lehrpersonen fragen damit auch nach den beendeten Terminen, deren Absenzen sie noch erfassen müssen. Wer selbst unterrichtet, fragt den Client ausdrücklich nach den Terminen als Lehrperson. Das Tool braucht das [Modul Termine und Absenzen](Modules_Events_and_Absences.de.md).


### Abonnements [:octicons-tag-16:{ title="ab Release 21.2 (OO-9921)" }](https://track.frentix.com/issue/OO-9921) {: #tool_group_subscriptions}

Das Tool `news_query` (Objekt "Neuigkeiten") liest die Neuigkeiten aus den Abonnements der Person, dieselben, die sie im persönlichen Menü unter "Abonnements" und in der E-Mail-Benachrichtigung erhält. Ohne Angabe liest das Tool die Neuigkeiten seit heute 00:00 Uhr Serverzeit, auf Wunsch bis 30 Tage zurück. Der Client filtert nach der Art der Quelle, etwa Forum, Ordner oder Kalender, oder nach einem Kurs, einer Gruppe oder einem Projekt. Eine Person ruft das Tool höchstens 10 Mal pro Minute auf. Das Tool braucht das persönliche Werkzeug "Abonnements" in der Liste "Werkzeug zur Verfügung" der [Persönlichen Werkzeuge](Core_functions/index.de.md#personal_tools).


### Projekte [:octicons-tag-16:{ title="ab Release 21.2 (OO-9915)" }](https://track.frentix.com/issue/OO-9915) {: #tool_group_projects}

Die Gruppe "Projekte" hat 13 Tools für die Objekte Projekte, Notizen, Dateien, Termine, Meilensteine, Entscheide und Timeline. Sieben Tools lesen, sechs ändern:

* Lesen: Projekte, Notizen, Dateien, Termine, Meilensteine, Entscheide und die Timeline eines Projekts.
* Ändern: Projekte anlegen, leer oder als Kopie einer Vorlage, sie bearbeiten, abschliessen und Mitglieder mit ihren Projektrollen aufnehmen oder entfernen. Notizen, Dateien, Termine, auch wiederkehrende, Meilensteine und Entscheide erstellen, ändern und löschen.

Es gelten die Projektrollen und Rechte der Oberfläche. Änderungen über die Tools erscheinen in der Timeline des Projekts. Vorlagen, Organisationen und Bilder eines Projekts bearbeiten Personen in OpenOlat selbst. Die Tools brauchen das [Modul Projekte](Modules_Projects.de.md) und den Bereich "Projekte" in der Hauptnavigation, den Sie unter [Customizing: Bereiche](Customizing_Sites.de.md) freischalten.


### To-dos [:octicons-tag-16:{ title="ab Release 21.2 (OO-9916)" }](https://track.frentix.com/issue/OO-9916) {: #tool_group_todos}

Das Tool `todo_query` liest die eigenen To-dos aus allen Bereichen. Mit `todo_modify` erstellt und bearbeitet der Client persönliche To-dos und To-dos in Projekten. To-dos aus Kursen, Curricula und dem Qualitätsmanagement setzt er auf einen anderen Status oder löscht sie, soweit die Person das in der Oberfläche darf. Die Tools stehen immer zur Verfügung.

[Zum Seitenanfang ^](#mcp_server)

---


## Tokens [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #tokens}

Das Segment "Tokens" listet alle MCP-Tokens aller Personen mit den Spalten "Person", "Anmeldename", "Bezeichnung", "Token-ID", "Erstellt", "Läuft ab", "Protokollierte Anfragen" und "Letzte protokollierte Nutzung". Die Bezeichnung hat die Person beim Erstellen gewählt, sie nennt meist den Client und das Gerät. Die Token-ID bezeichnet das Token, der geheime Wert erscheint nur einmal beim Erstellen.

"Protokollierte Anfragen" und "Letzte protokollierte Nutzung" zählen die Einträge des Audit-Logs. Das sind die Aufrufe von Tools, die Daten ändern, sowie die abgewiesenen und fehlgeschlagenen Anfragen, siehe [Audit-Log](#configuration_audit_log). Aufrufe lesender Tools zählen nur, wenn "Lesende Aufrufe protokollieren" eingeschaltet ist. Auch ein Token ohne protokollierte Anfragen kann also in Gebrauch sein.

Mit "Widerrufen" machen Sie ein Token ungültig, etwa wenn ein Gerät verloren ging. Innerhalb einer Minute weist OpenOlat das Token auf allen Servern ab. Ein Token widerrufen ausserdem:

* die Person selbst in ihren Einstellungen
* Administrator:innen und Benutzerverwalter:innen in der Benutzerverwaltung
* Systemadministrator:innen unter [Aktive Sitzungen](System.de.md#active_sessions)

[Zum Seitenanfang ^](#mcp_server)

---


## Audit-Log [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #audit_log}

REST-API und MCP-Server teilen sich ein Audit-Log. Das Segment "Audit-Log" zeigt daraus die Anfragen an den MCP-Server, der Filter "Kanal" steht dafür auf "MCP". Die Einträge, Filter und Details sind unter [REST-API: Audit-Log](REST_API.de.md#audit-log) beschrieben. Was das Audit-Log festhält, legen Sie im Segment "Konfiguration" fest, siehe [Audit-Log](#configuration_audit_log).

[Zum Seitenanfang ^](#mcp_server)

---


## Faire Nutzung [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #fair_use}

Im Segment "MCP" ihrer Einstellungen sehen Personen mit MCP-Zugang den Hinweis "Faire Nutzung". Er sagt, dass der Zugriff über einen MCP-Client zum persönlichen Konto gehört und gleich gilt wie eine persönliche Anmeldung in OpenOlat. Untersagt sind automatisierte Massenabfragen, dauerndes Abfragen im Hintergrund und die Weitergabe eines Tokens an andere Personen oder Systeme. Es gelten die Nutzungsbedingungen der Organisation. Mit dem Erstellen eines Tokens akzeptiert die Person diese Regeln. Fällt Systemadministrator:innen im Segment "Audit-Log" ein Konto mit vielen Anfragen auf, berufen sie sich auf diesen Hinweis.

[Zum Seitenanfang ^](#mcp_server)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Persönliche Konfiguration: Einstellungen >](../../manual_user/personal_menu/Settings.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[System >](System.de.md)<br>
[REST-API >](REST_API.de.md)<br>
[Modul Organisationen >](Modules_Organisations.de.md)<br>
[Modul Termine und Absenzen >](Modules_Events_and_Absences.de.md)<br>
[Modul Projekte >](Modules_Projects.de.md)<br>
[Customizing: Bereiche >](Customizing_Sites.de.md)<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)

**Weiterführend**<br>
[Externe Werkzeuge: KI-Modul >](External_Tools_AI.de.md)

[Zum Seitenanfang ^](#mcp_server)
