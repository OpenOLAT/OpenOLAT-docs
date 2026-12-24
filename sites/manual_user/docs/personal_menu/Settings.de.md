# Persönliche Konfiguration: Einstellungen {: #personal_configuration_settings}

![Eintrag Einstellungen im Abschnitt Konfiguration des persönlichen Menüs, zwischen den Einträgen Profil und Passwort](assets/pers_menu_settings_v1_de.png){ class="aside-right lightbox"}

## Steckbrief

Name | Einstellungen
---------|----------
Icon | :o_icon_o_icon_settings:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | Konfiguration
Verwendungszweck | OpenOlat an Ihre Bedürfnisse anpassen
Spezialität / Hinweis | Erscheint nur, wenn die Administration das Werkzeug freigibt

:octicons-device-camera-video-24: **Video-Einführung**: [Benutzereinstellungen](<https://www.youtube.com/embed/7osBJ99FIN8>){:target="_blank"}

Mit Hilfe der Einstellungen können Sie OpenOlat nach Ihren Bedürfnissen anpassen. Sie finden die Einstellungen im persönlichen Menü unter:<br>
`Persönliches Menü > Einstellungen`

Die Einstellungen sind auf bis zu acht Segmente verteilt. Das sind die Schaltflächen, die oben auf der Seite nebeneinander stehen. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Die Segmente "System", "Personendaten" und "GUI-Einstellungen" sehen Sie immer. "WebDAV", "MCP", "Instant-Messaging", "Nutzungsbedingungen" und "KI-Einstellungen" erscheinen, wenn Ihre Organisation die Funktion eingeschaltet hat.


## System {: #tab_system}

Sie finden das Segment "System" im persönlichen Menü unter:<br>
`Persönliches Menü > Einstellungen > Segment "System"`

![Die vier Abschnitte des Segments System markiert, von den allgemeinen Systemeinstellungen bis zum Zurücksetzen der Einstellungen, so finden Sie jeden hier beschriebenen Abschnitt am Bildschirm wieder](assets/pers_menu_settings_tab_system_v2_de.png){ class="shadow lightbox" title="Segment System der persönlichen Einstellungen · 2026.10.20" }


### Allgemeine Systemeinstellungen {: #general}

In den allgemeinen Systemeinstellungen sehen Sie Ihre Kontodaten. Sie legen hier ausserdem die Sprache, die Benachrichtigungen und die Zustellung Ihrer E-Mails fest.

#### Anmeldename und Rollen {: #username_roles}

Hier sehen Sie Ihren Anmeldenamen und Ihre OpenOlat-Rollen. Beide Angaben sind nur zur Ansicht und lassen sich hier nicht ändern.

#### Sprache {: #language}

Unter "Sprache" wählen Sie, in welcher Sprache OpenOlat Ihnen die Oberfläche zeigt. Die Änderung wirkt ab dem nächsten Login.

!!! info "Wichtig"

    Die Sprache von Kursinhalten wird von der Sprachwahl hier nicht beeinflusst.

#### E-Mail-Benachrichtigung {: #notification_interval}

Unter "E-Mail-Benachrichtigung" legen Sie fest, wie oft Sie höchstens eine E-Mail mit den Neuigkeiten aus Ihren Abonnements erhalten. Zur Auswahl stehen: "ausgeschaltet", "alle zwei Stunden", "alle vier Stunden", "alle zwölf Stunden", "täglich", "wöchentlich" und "monatlich". Treffen Sie keine Wahl, gilt "täglich". Je nach Konfiguration Ihrer OpenOlat-Instanz stehen weniger Intervalle zur Auswahl, oder das Feld erscheint gar nicht.<br>
Die gewählte Häufigkeit ist eine Obergrenze: OpenOlat schickt Ihnen nur dann eine E-Mail, wenn es in Ihren Abonnements etwas Neues gibt. Mit "ausgeschaltet" erhalten Sie keine Benachrichtigungen per E-Mail mehr. Das gilt unabhängig vom Zeitplan der Instanz. Die Neuigkeiten gehen dabei nicht verloren: Ihre Abonnements bleiben bestehen, und Sie sehen die Neuigkeiten jederzeit selbst unter `Persönliches Menü > Abonnements > Tab "Neuigkeiten"` oder über das Glockensymbol im jeweiligen Kursbaustein. Mehr dazu: [Abonnements](Subscriptions.de.md#view_notifications)<br>
Die E-Mail kommt nicht genau dann, wenn Ihr Intervall abläuft. OpenOlat verschickt Benachrichtigungen nur zu festen Zeiten, die für die ganze Instanz gelten, im Standard alle zwei Stunden. Zu jeder dieser Zeiten prüft OpenOlat, ob seit Ihrer letzten E-Mail die gewählte Zeit vergangen ist und ob es seither Neuigkeiten in Ihren Abonnements gibt. Nur wenn beides zutrifft, erhalten Sie eine E-Mail. Ein Beispiel: Sie haben "täglich" gewählt, und Ihre letzte E-Mail kam um 8:10 Uhr. Die nächste E-Mail kommt frühestens 24 Stunden später, mit dem ersten Versand danach. Mehr dazu: [Core-Konfiguration: Benachrichtigungen](../../manual_admin/administration/Core_functions/index.de.md#notifications)<br>
![Benutzer:innen können die E-Mail mit «ausgeschaltet» unterdrücken, obwohl der Versand für die ganze Instanz eingerichtet ist](assets/notifications_delivery_v1_de.svg){ class="shadow lightbox" title="Wer bestimmt, ob eine Benachrichtigung ankommt? · 2026.11.12" }

!!! info "Kontakt"

    Der Zeitplan, nach dem OpenOlat die Benachrichtigungen versendet, ist Teil der Serverkonfiguration. Für eine Änderung wenden Sie sich an Ihre Organisation.

#### E-Mail Versand {: #mail_delivery}

Unter "E-Mail Versand" legen Sie fest, wohin OpenOlat Ihre E-Mails zustellt. Das Feld erscheint nur, wenn Systemadministrator:innen das interne Postfach in der System-Administration eingeschaltet haben: `Administration > Core-Konfiguration > E-Mail`.<br>
**"E-Mails an das interne Postfach zustellen"** ("internes OpenOlat Postfach"): Die Nachrichten bleiben in OpenOlat. Sie lesen sie unter `Persönliches Menü > E-Mail`. In der Benachrichtigungsmail finden Sie zusätzlich einen Hinweis auf neue E-Mails im internen Postfach.<br>
**"E-Mails an das interne Postfach und die Adresse ... zustellen"**: OpenOlat legt jede Nachricht ins Postfach und leitet sie zusätzlich an die angezeigte Adresse weiter. Angezeigt wird die Adresse aus Ihrem Profil. Das ist die dauerhafte Weiterleitung.<br>
Ihre Wahl überschreibt die systemweite Standardeinstellung. Treffen Sie keine Wahl, gilt die Vorgabe der System-Administration: [E-Mail Einstellungen](../../manual_admin/administration/E-Mail_Settings.de.md#e-mail-inbox-and-outbox).<br>
Eine einzelne Nachricht leiten Sie auch ohne diese Einstellung weiter: [Persönliche Werkzeuge: E-Mail](E-Mail.de.md#forward).

#### Zeichensatz für Download {: #charset}

Unter "Zeichensatz für Download" legen Sie fest, in welchem Zeichensatz OpenOlat die Kursdaten archiviert, wenn Sie gelöschte Kursbausteine publizieren oder einen Kurs endgültig löschen. Diese Archive, etwa mit Test- und Fragebogenresultaten, legt OpenOlat in Ihren [persönlichen Dateien](File_Hub.de.md#personal_files) ab. Im Standard ist UTF-8 voreingestellt. UTF-8 enthält die Schriftzeichen aller Sprachen, zum Beispiel auch arabische.

#### Dokumenteneditor {: #document_editor}

Unter "Dokumenteneditor" wählen Sie, mit welchem Editor OpenOlat Ihre Dokumente öffnet. Das Feld erscheint nur, wenn Ihnen mindestens zwei externe Editoren zur Verfügung stehen.


### Spezielle Systemeinstellungen {: #special}

Damit Sie nach dem Login sofort dort weiterarbeiten, wo Ihre Arbeit liegt, legen Sie hier fest, welche Seite OpenOlat nach dem Login öffnet: den zuletzt besuchten Ort oder eine Startseite.

![Sitzung wiederherstellen steht auf Nein, im Feld Startseite ist der Link auf einen eigenen Filter-Tab der Kursliste im Coaching eingetragen](assets/pers_menu_settings_tab_system_special_landing_page_v1_de.png){ class="shadow lightbox" title="Abschnitt Spezielle Systemeinstellungen im Segment System · 2026.10.19" }

### Sitzung wiederherstellen {: #resume_session}

In der Auswahl "Sitzung wiederherstellen" legen Sie fest, was direkt nach dem Login passiert. Ihre Startseite ist die Seite, die Sie unten im Feld "Startseite" festlegen. Haben Sie dort keine festgelegt, ist es die Startseite, die Ihre Organisation für Ihre Rolle eingerichtet hat.

  * "Nein": OpenOlat öffnet nach jedem Login Ihre Startseite. So beginnen Sie immer am selben Ort.
  * "Ja, automatisch": OpenOlat öffnet den Ort, den Sie zuletzt besucht haben. So arbeiten Sie ohne Umweg dort weiter, wo Sie aufgehört haben.
  * "Ja, bei Bedarf": OpenOlat fragt nach dem Login "Wollen Sie Ihre letzte Sitzung wiederherstellen?", und Sie entscheiden bei jedem Login neu. Mit "Ja" gelangen Sie an den zuletzt besuchten Ort, mit "Startseite" auf Ihre Startseite. Gibt es weder Ihre eigene noch eine Startseite Ihrer Organisation, heisst der zweite Button "Nein".

Setzen Sie in dieser Rückfrage das Häkchen "Nicht mehr nachfragen", speichert OpenOlat Ihre Antwort als Einstellung: "Ja" stellt "Sitzung wiederherstellen" auf "Ja, automatisch", "Startseite" oder "Nein" stellt sie auf "Nein".

Haben Sie hier nie etwas gespeichert, ist im Standard "Nein" vorausgewählt: OpenOlat öffnet nach dem Login Ihre Startseite und fragt nicht nach. Eine gespeicherte Wahl bleibt erhalten, bis Sie sie unter ["Einstellungen Zurücksetzen"](#reset) mit der Option "Personalisierung von Bildschirmkomponenten" zurücksetzen. Gespeichert ist sie, sobald Sie in diesem Abschnitt einmal auf "Speichern" geklickt haben, auch wenn Sie dabei nur das Feld "Startseite" geändert haben, oder sobald Sie in der Rückfrage "Nicht mehr nachfragen" gesetzt haben. Möchten Sie nach dem Login dort weiterarbeiten, wo Sie aufgehört haben, wählen Sie "Ja, automatisch" oder "Ja, bei Bedarf" und klicken auf "Speichern" [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9936)" }](https://track.frentix.com/issue/OO-9936){:target="_blank"}.

Gibt es noch keinen zuletzt besuchten Ort, etwa beim ersten Login, öffnet OpenOlat in jedem Fall Ihre Startseite.

Fehlt die Auswahl "Sitzung wiederherstellen", ist die Funktion in der Serverkonfiguration Ihrer OpenOlat-Instanz ausgeschaltet. OpenOlat öffnet dann nach jedem Login Ihre Startseite.


### :o_icon_o_icon_landingpage: Startseite [:octicons-tag-16:{ title="ab Release 10.0 (OO-986)" }](https://track.frentix.com/issue/OO-986) {: #landing_page}

Ihre Organisation kann für jede Rolle eine Startseite einrichten. Haben Sie mehrere Rollen, legt Ihre Organisation fest, welche davon Ihre Startseite bestimmt. Im Feld "Startseite" können Sie eine eigene Startseite festlegen. Sie hat Vorrang vor der Startseite Ihrer Organisation. Damit OpenOlat sie nach jedem Login öffnet, wählen Sie bei "Sitzung wiederherstellen" "Nein". Mehr dazu: [Startseiten nach Rolle](../../manual_admin/administration/Landing_pages.de.md#role_based) und [Was Vorrang vor der Startseite Ihrer Organisation hat](../../manual_admin/administration/Landing_pages.de.md#precedence)

!!! info "Wichtig"

    Eine persönliche Startseite steht nicht in den Regeln, mit denen Ihre Organisation die Startseiten einrichtet. Öffnet OpenOlat nach dem Login eine unerwartete Seite, muss bei einer Anfrage deshalb zuerst geklärt werden, ob eine Regel Ihrer Organisation oder Ihre persönliche Startseite gilt. Diese Abklärung verkürzen Sie, wenn Sie gleich angeben, ob Sie eine persönliche Startseite festgelegt haben.

Bei "Ja, automatisch" blendet OpenOlat das Feld "Startseite" aus.

Am einfachsten öffnen Sie die gewünschte Seite und klicken links unten in der Fusszeile auf das Startseiten-Icon :o_icon_o_icon_landingpage: "Aktuelle Seite im Profil als persönliche Startseite festlegen". Jede OpenOlat-Seite, auf die Sie Zugriff haben, kann so Ihre persönliche Startseite werden. Den Link auf eine bestimmte Seite erhalten Sie auch über die Aktion ["Teilen"](../basic_concepts/Navigation.de.md#share) links unten in der Fusszeile. Wählen Sie dort "Link kopieren" und fügen Sie den Link ins Feld "Startseite" ein [:octicons-tag-16:{ title="ab Release 21.1 (OO-9693)" }](https://track.frentix.com/issue/OO-9693){:target="_blank"}.

Auch einen eigenen Filter-Tab einer Liste können Sie als persönliche Startseite festlegen, zum Beispiel einen gespeicherten Filter der Kursliste im Coaching. Öffnen Sie den Tab und klicken Sie auf das Startseiten-Icon :o_icon_o_icon_landingpage: in der Fusszeile. Wie Sie einen Filter als eigenen Tab speichern, beschreibt die Seite [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md).

![Eigener Filter-Tab in der Kursliste im Coaching, markiert das Startseiten-Icon in der Fusszeile: ein Klick macht diese gefilterte Liste zur persönlichen Startseite](assets/pers_menu_settings_landing_page_icon_v2_de.png){ class="shadow lightbox" title="Seite Kurse im Coaching · 2026.12.10" }

Leeren Sie das Feld "Startseite" und klicken Sie auf "Speichern", gilt wieder die Startseite Ihrer Organisation.


### Persönliche Werkzeuge [:octicons-tag-16:{ title="ab Release 10.0 (OO-988)" }](https://track.frentix.com/issue/OO-988) {: #personal_tools}

Damit Sie häufig benutzte Werkzeuge mit einem Klick erreichen, wählen Sie hier, welche persönlichen Werkzeuge direkt oben in der Hauptnavigation erscheinen, links neben Ihrem Profilbild.<br>
Werkzeuge, die als Symbol in der Hauptnavigation angezeigt werden, sind nicht mehr im persönlichen Menü aufgeführt.

**Beispiel: "Kalender", "Buchungsaufträge", "Hilfe" und "Drucken" sind aus dem persönlichen Menü in die Hauptnavigation verschoben**
![Kalender, Buchungsaufträge, Hilfe und Drucken sind angekreuzt und stehen als Symbole oben rechts in der Hauptnavigation, so sehen Sie, welches Häkchen welches Symbol erzeugt](assets/pers_menu_settings_tab_system_pers_tools_v2_de.png){ class="shadow lightbox" title="Abschnitt Persönliche Werkzeuge im Segment System · 2026.12.01" }

!!! tip "Tipp"

    Versuchen Sie nicht, alle Werkzeuge zu aktivieren, sondern wählen Sie gezielt die Werkzeuge aus, die Sie häufig benutzen. So bleibt die Hauptnavigation übersichtlich.


### Einstellungen zurücksetzen {: #reset}

Möchten Sie Ihre persönlichen Anpassungen rückgängig machen, setzen Sie sie im Abschnitt "Einstellungen Zurücksetzen" auf die Standardeinstellung zurück. Sie finden den Abschnitt im persönlichen Menü unter:<br>
`Persönliches Menü > Einstellungen > Segment "System"`

Sie wählen aus, was zurückgesetzt wird:

* "Personalisierung von Bildschirmkomponenten (Menü, Toolboxen, Tabellen, Portal, Kalender etc.)"
* "Systemeinstellungen (Benachrichtigungen, E-Mail Versand, Zeichensatz etc.)"
* "Sitzung wiederherstellen"

Nach einem Klick auf "Zurücksetzen" meldet OpenOlat Sie automatisch ab, damit die Standardeinstellung wirkt.

Die Option "Personalisierung von Bildschirmkomponenten" setzt alle gespeicherten Anpassungen zurück, die das [Segment "GUI-Einstellungen"](#tab_GUI) auflistet, etwa ausgeblendete Tabellenspalten. Dazu gehören auch:

* Ihre persönliche [Startseite](#landing_page)
* Ihre Wahl bei ["Sitzung wiederherstellen"](#resume_session)
* Ihre Auswahl der [persönlichen Werkzeuge](#personal_tools)
* Ihre [KI-Einstellungen](#tab_ai_settings)

Möchten Sie nur einzelne Anpassungen zurücksetzen, nutzen Sie im Segment "GUI-Einstellungen" die Buttons "Zurücksetzen" oder "Mehrere Einträge zurücksetzen" [:octicons-tag-16:{ title="ab Release 21.1.3 (OO-9948)" }](https://track.frentix.com/issue/OO-9948){:target="_blank"}.

Die Option "Sitzung wiederherstellen" löscht den gespeicherten Ort, den Sie zuletzt besucht haben. Ob OpenOlat diesen Ort beim Login öffnet, legen Sie unter ["Sitzung wiederherstellen"](#resume_session) im Abschnitt "Spezielle Systemeinstellungen" fest.

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## WebDAV {: #tab_webdav}

Mit WebDAV binden Sie OpenOlat als Netzlaufwerk auf Ihrem Computer ein und verwalten dort die Dateien Ihres persönlichen Ordners. Als Autor:in erreichen Sie so auch die Dateien Ihrer Kurse. Die Adresse dafür steht im Segment "WebDAV". Wie Sie das Netzlaufwerk einrichten, beschreibt die Seite [Einsatz von WebDAV](../basic_concepts/Using_WebDAV.de.md).

Unter "Zugangsdaten" sehen Sie Ihren WebDAV-Anmeldenamen. Haben Sie ein OpenOlat-Passwort, verwenden Sie es auch für WebDAV. Haben Sie kein OpenOlat-Passwort, legen Sie mit "Passwort einrichten" ein eigenes WebDAV-Passwort fest.

![WebDAV-Adresse der Instanz und darunter die Zugangsdaten mit WebDAV-Anmeldename, nicht eingerichtetem WebDAV-Passwort und Button Passwort einrichten](assets/pers_menu_settings_tab_webdav_v1_de.png){ class="shadow lightbox" title="Segment WebDAV der persönlichen Einstellungen" }

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## MCP [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #tab_mcp}

Arbeiten Sie mit einem KI-Client wie Claude Code, fragen Sie ihn direkt nach Ihren Kursen, Ihren Terminen der Woche oder Ihren offenen To-dos. Der Client meldet sich dafür mit einem persönlichen MCP-Token an, einem Schlüssel zu Ihrem Konto, und arbeitet in Ihrem Namen. Er sieht und tut nur, was Sie in OpenOlat sehen und tun dürfen. Halten Sie das Token geheim wie ein Passwort.

Sie finden das Segment "MCP" im persönlichen Menü unter:<br>
`Persönliches Menü > Einstellungen > Segment "MCP"`

Das Segment sehen Sie mit einem registrierten Konto, sobald die Administration den [MCP-Server](../../manual_admin/administration/MCP_server.de.md) eingeschaltet hat. Ihren Zugang regelt ein Profil, das die Administration für den MCP-Server anlegt. Es legt fest, welche Funktionen Ihr KI-Client in OpenOlat aufruft. Diese Funktionen heissen Tools. Gilt für Ihr Konto ein aktives Profil, zeigt das Segment den Hinweis "Faire Nutzung" und die Abschnitte "Ihre Tools" und "Ihre Tokens".

![Das Segment MCP zeigt den Hinweis Faire Nutzung, unter Ihre Tools, was Ihr KI-Client lesen und ändern darf, und unter Ihre Tokens jedes Token mit Ablaufdatum](assets/pers_menu_settings_tab_mcp_v1_de.png){ class="shadow lightbox" title="Segment MCP der persönlichen Einstellungen · 2026.12.16" }

Steht im Segment nur "Ihr Konto hat keinen MCP-Zugang. Wenden Sie sich an Ihre Administration.", gilt für Ihr Konto kein aktives Profil. Die Administration Ihrer Organisation teilt Ihnen ein Profil zu oder aktiviert es.


### Faire Nutzung {: #tab_mcp_fair_use}

Unter der Einleitung des Segments steht der Hinweis "Faire Nutzung". Der Zugriff über einen MCP-Client gehört zu Ihrem persönlichen Konto und zählt wie eine Anmeldung in OpenOlat. Nutzen Sie ihn für Ihr eigenes Lernen und Arbeiten. Automatisierte Massenabfragen, dauerndes Abfragen im Hintergrund und die Weitergabe eines Tokens an andere Personen oder Systeme sind nicht erlaubt. Es gelten die Nutzungsbedingungen Ihrer Organisation. Ändert Ihr Client Daten oder weist OpenOlat eine seiner Anfragen ab, steht das standardmässig in einem Audit-Log. Dieses Protokoll sehen die Systemadministrator:innen ein.


### Ihre Tools {: #tab_mcp_tools}

Der Abschnitt "Ihre Tools" zeigt, was Ihr KI-Client in OpenOlat lesen und ändern darf. Die Tools stehen in einem Baum nach Gruppen geordnet, etwa "Kurse" oder "Projekte", mit je einer Spalte "Lesen" und "Ändern". Der Hinweis über dem Baum nennt, wie viele Anfragen pro Minute Ihr Client stellen darf. Je nach Ihren Profilen umfassen die Tools diese Gruppen:

* "Allgemein": für wen der Client handelt und welche Tools Sie erhalten.
* "Kurse": Ihre Kurse aus "Meine Kurse" und die Angaben zu einem Kurs, mit Ihrem Fortschritt, soweit OpenOlat ihn Ihnen zeigt.
* "Termine / Absenzen": Ihre Termine als Teilnehmer:in oder als Lehrperson. Lehrpersonen fragen zusätzlich die Termine ab, deren Absenzen noch zu erfassen sind.
* "Abonnements": die Neuigkeiten aus Ihren Abonnements, höchstens 30 Tage zurück. Diese Neuigkeiten fragt Ihr Client höchstens 10 Mal pro Minute ab.
* "Projekte": Projekte, Notizen, Dateien, Termine, Meilensteine, Entscheide und die Timeline lesen und, mit den ändernden Tools, bearbeiten.
* "To-dos": Ihre To-dos lesen, persönliche To-dos und To-dos in Projekten erstellen und bearbeiten.

Fehlt Ihnen ein Tool, wenden Sie sich an Ihre Administration. Systemadministrator:innen ergänzen es in Ihrem Profil unter `Administration > Core-Konfiguration > MCP-Server > Segment "Profile"`, siehe [Profile](../../manual_admin/administration/MCP_server.de.md#profiles).


### Token erstellen {: #tab_mcp_create_token}

1. Klicken Sie im Abschnitt "Ihre Tokens" auf "Token erstellen".
2. Geben Sie unter "Bezeichnung" einen Namen ein, an dem Sie das Token später erkennen, zum Beispiel "Claude Code auf meinem Laptop".
3. Klicken Sie auf "Erstellen". Damit akzeptieren Sie die faire Nutzung des MCP-Zugriffs.
4. Der Dialog "Neues MCP-Token" zeigt das Token. Kopieren Sie es jetzt mit "Token kopieren". OpenOlat zeigt das Token nur dieses eine Mal.
5. Kopieren Sie für Claude Code unter "Befehl für Claude Code" mit "Befehl kopieren" den fertigen Befehl. Führen Sie ihn auf Ihrem Computer im Terminal aus, dem Fenster für Textbefehle. Damit ist Claude Code mit OpenOlat verbunden.
6. Tragen Sie in einem anderen KI-Client das Token und die Adresse des MCP-Servers ein. Die Adresse steht im Befehl für Claude Code.
7. Schliessen Sie den Dialog mit "Ich habe das Token kopiert".

![Der Dialog Neues MCP-Token zeigt das Token mit Token kopieren und den fertigen Befehl für Claude Code mit Befehl kopieren, Ich habe das Token kopiert schliesst ihn](assets/pers_menu_settings_tab_mcp_token_created_v1_de.png){ class="shadow lightbox" title="Dialog Neues MCP-Token im Segment MCP · 2026.12.16" }

!!! tip "Tipp"

    OpenOlat zeigt das Token nur beim Erstellen. Danach kann es niemand mehr anzeigen, auch die Administration nicht. Fehlt Ihnen das Token später, widerrufen Sie es unter "Ihre Tokens" und erstellen ein neues.

In zwei Fällen steht an der Stelle des Buttons "Token erstellen" ein Hinweis. Steht "Ihre Administration hat das Erstellen von Tokens ausgeschaltet.", erstellt die Administration Ihr Token und übergibt es Ihnen. Steht "Sie haben das Maximum von ... Tokens.", widerrufen Sie zuerst ein Token, das Sie nicht mehr brauchen.


### Ihre Tokens {: #tab_mcp_tokens}

Der Abschnitt "Ihre Tokens" listet Ihre Tokens mit "Bezeichnung", "Token-ID", "Erstellt" und "Läuft ab". Wie lange ein Token gilt, legt die Administration fest. Nach dem Datum unter "Läuft ab" erstellen Sie ein neues Token. Mit "Widerrufen" machen Sie ein Token ungültig, etwa wenn Sie ein Gerät nicht mehr nutzen oder das Token jemand anderem bekannt wurde. Innerhalb einer Minute verliert jeder Client mit diesem Token seinen Zugang.

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## Instant-Messaging {: #tab_instant-messaging}

Im Segment "Instant-Messaging" stellen Sie die [Chat-Funktion](../../manual_admin/administration/Instant_Messaging.de.md) für sich ein. Mit der Option "Kurznachrichten von allen Benutzer:innen empfangen" erlauben Sie allen Benutzer:innen, Ihnen Kurznachrichten zu senden. Unter "Nach dem Einloggen ist mein Status" wählen Sie, mit welchem Status Sie nach dem Login im Chat erscheinen: "Verfügbar", "Bitte nicht stören" oder "Nicht verfügbar".

![Option Kurznachrichten von allen Benutzer:innen empfangen und die drei Status Verfügbar, Bitte nicht stören und Nicht verfügbar, so sehen Sie beide Einstellungen an einem Ort](assets/pers_menu_settings_tab_instant-messaging_v2_de.png){ class="shadow lightbox" title="Segment Instant-Messaging der persönlichen Einstellungen · 2026.12.01" }


[Zum Seitenanfang ^](#personal_configuration_settings)

---


## Nutzungsbedingungen {: #tab_terms_of_use}

Hier lesen Sie die Nutzungsbedingungen nach, denen Sie beim ersten Login zugestimmt haben. Ihren Inhalt legen die Systemadministrator:innen Ihrer OpenOlat-Instanz fest.

Stimmen Sie den Nutzungsbedingungen nicht mehr zu, beantragen Sie hier mit "Konto löschen beantragen" die Löschung Ihres OpenOlat-Kontos. Der Antrag geht als E-Mail an eine von der System-Administration hinterlegte Adresse; die Löschung selbst führt die Benutzerverwaltung aus. Mehr dazu: [Datenschutz](../../manual_admin/usermanagement/Data_protection.de.md#request_account_deletion)

![Text der Nutzungsbedingungen mit dem Datum Ihrer Zustimmung und darunter der Button Konto löschen beantragen, so sehen Sie, wann Sie zugestimmt haben und wo Sie die Löschung beantragen](assets/pers_menu_settings_tab_terms_of_use_v1_de.png){ class="shadow lightbox" title="Segment Nutzungsbedingungen der persönlichen Einstellungen · 2026.12.01" }

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## Personendaten {: #tab_user_data}

Möchten Sie wissen, welche Daten OpenOlat über Sie gespeichert hat, fordern Sie hier einen Export Ihrer Daten nach Artikel 15 DSGVO bei der Betreiberin an. Der Link "Support" öffnet dafür eine E-Mail an den Support.

Sobald der Export bereitsteht, erscheint hier die Schaltfläche "Dateien herunterladen". Die automatische E-Mail dazu erhält die Person, die den Export ausgelöst hat. Der Export bleibt einen Monat zum Herunterladen bereit, danach ist ein neuer Export nötig.

Wie der Export ausgelöst wird und wer das darf, beschreibt die Seite [Datenschutz](../../manual_admin/usermanagement/Data_protection.de.md#export_user_data) im Administrationshandbuch.

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## GUI-Einstellungen {: #tab_GUI}

Hier setzen Sie einzelne gespeicherte Anpassungen der Oberfläche zurück, etwa ausgeblendete Tabellenspalten. Das Segment richtet sich an Expert:innen: Jede Zeile steht für eine Anpassung und nennt sie mit ihrem technischen Namen in den Spalten "Zugeordnete Klasse" und "Key". Mit "Zurücksetzen" setzen Sie die Anpassung dieser Zeile zurück, mit "Mehrere Einträge zurücksetzen" die ausgewählten.

![Tabelle der gespeicherten Anpassungen mit den Spalten Zugeordnete Klasse und Key und je einem Button Zurücksetzen](assets/pers_menu_settings_tab_GUI_v1_de.png){ class="shadow lightbox" title="Segment GUI-Einstellungen der persönlichen Einstellungen" }

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## KI-Einstellungen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9784)" }](https://track.frentix.com/issue/OO-9784){:target="_blank"} {: #tab_ai_settings}

Einige KI-Funktionen von OpenOlat arbeiten automatisch, ohne dass Sie sie aufrufen. Im Segment "KI-Einstellungen" entscheiden Sie für jede dieser Funktionen, ob OpenOlat sie für Ihre Antworten und Bilder nutzen darf. Sie finden das Segment unter:<br>
`Persönliches Menü > Einstellungen > Segment "KI-Einstellungen"`

Das Segment erscheint, sobald mindestens eine der beiden KI-Funktionen "Essay-Bewertung" und "Bildbeschreibungs-Generator" aktiviert ist, und zeigt die Zeilen der aktivierten Funktionen. Systemadministrator:innen aktivieren sie unter `Administration > Externe Werkzeuge > KI-Modul > Segment "KI-Funktionen"`. Für Gäste gilt immer die Vorgabe der System-Administration, sie sehen das Segment nicht.

![Segment KI-Einstellungen mit den markierten Zeilen KI-Feedback zu Freitextantworten und KI-Bildbeschreibungen, je mit den Werten Vorgabe (ein), Ein und Aus, so sehen Sie, welche Wahl für Sie gilt](assets/pers_menu_settings_tab_ai_settings_v1_de.png){ class="shadow lightbox" title="Segment KI-Einstellungen der persönlichen Einstellungen · 2026.10.20" }

Je Funktion steht eine Zeile im Segment:

* **"KI-Feedback zu Freitextantworten"** (KI-Funktion "Essay-Bewertung"): Ihre Antwort auf eine Freitextfrage (Essay-Frage) in einem Quiz geht an die KI, und Sie erhalten ein formatives Feedback, also eine Rückmeldung für Ihr Lernen. Es vergibt keine Punkte und ist keine Note. Mehr dazu: [KI-Feedback zu Freitextantworten](../basic_concepts/Content_Editor/Editor_Quiz.de.md#ai_feedback)
* **"KI-Bildbeschreibungen"** (KI-Funktion "Bildbeschreibungs-Generator"): Für ein Bild, das Sie hochladen, erzeugt OpenOlat mit der KI Titel, Beschreibung, Alternativtext und Tags. Mehr dazu: [Metadaten mit KI generieren](../basic_concepts/Media_Center_Items.de.md#metadata_ai)

In jeder Zeile wählen Sie einen von drei Werten und klicken danach auf "Speichern":

* **"Vorgabe (ein)" oder "Vorgabe (aus)"**: Es gilt, was Systemadministrator:innen in der System-Administration für alle eingestellt haben. Der Klammerzusatz zeigt, ob die Funktion damit für Sie läuft.
* **"Ein"**: Die Funktion läuft für Sie, auch wenn die Vorgabe "aus" lautet.
* **"Aus"**: Die Funktion läuft für Sie nicht, auch wenn die Vorgabe "ein" lautet.

Steht das KI-Feedback auf "Aus", beantworten Sie Freitextfragen wie gewohnt, es erscheint nur kein KI-Feedback. Stehen die KI-Bildbeschreibungen auf "Aus", erzeugt OpenOlat beim Hochladen eines Bildes keine Metadaten im Hintergrund. Den Button "Metadaten mit KI generieren" im Formular können Sie trotzdem jederzeit selbst auslösen.

Solange beim KI-Feedback "Vorgabe (ein)" oder "Vorgabe (aus)" gewählt ist, fragt OpenOlat Sie zu Beginn eines Quiz mit KI-Feedback, ob die KI Ihre Antworten korrigieren darf. Bei "Ein" oder "Aus" fragt OpenOlat nicht. Mehr dazu: [Einwilligung zur KI-Korrektur](../basic_concepts/Content_Editor/Editor_Quiz.de.md#ai_consent)

Ihre Antwort auf diese Frage wirkt auf die Zeile "KI-Feedback zu Freitextantworten":

* "Immer erlauben" stellt die Zeile auf "Ein".
* Mit "Einmal erlauben" oder "Jetzt nicht" bleibt die Zeile auf "Vorgabe", und OpenOlat fragt bei jedem neuen Versuch wieder.

Möchten Sie nach "Immer erlauben" wieder gefragt werden, wählen Sie "Vorgabe" und klicken auf "Speichern". Die Option "Personalisierung von Bildschirmkomponenten" unter ["Einstellungen Zurücksetzen"](#reset) im Segment "System" stellt Ihre KI-Einstellungen wieder auf "Vorgabe".

Welche Vorgabe für alle gilt, legen Systemadministrator:innen im KI-Modul mit dem Schalter "Vorgabe für Personen" fest: [Vorgabe für Personen](../../manual_admin/administration/External_Tools_AI.de.md#ai_user_default)

[Zum Seitenanfang ^](#personal_configuration_settings)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Persönliche Werkzeuge: Abonnements >](Subscriptions.de.md)<br>
[Core-Konfiguration: Übersicht >](../../manual_admin/administration/Core_functions/index.de.md)<br>
[E-Mail Einstellungen >](../../manual_admin/administration/E-Mail_Settings.de.md)<br>
[Persönliche Werkzeuge: E-Mail >](E-Mail.de.md)<br>
[Persönliche Werkzeuge: File Hub >](File_Hub.de.md)<br>
[Startseite >](../../manual_admin/administration/Landing_pages.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Mit Tabellen arbeiten >](../basic_concepts/Table_Concept.de.md)<br>
[Einsatz von WebDAV >](../basic_concepts/Using_WebDAV.de.md)<br>
[MCP-Server >](../../manual_admin/administration/MCP_server.de.md)<br>
[Modul Instant-Messaging >](../../manual_admin/administration/Instant_Messaging.de.md)<br>
[Datenschutz >](../../manual_admin/usermanagement/Data_protection.de.md)<br>
[Content Editor: Quiz und KI-Feedback >](../basic_concepts/Content_Editor/Editor_Quiz.de.md)<br>
[Media Center: Informationen und Einstellungen zu Einzelmedien >](../basic_concepts/Media_Center_Items.de.md)<br>
[Externe Werkzeuge: KI-Modul >](../../manual_admin/administration/External_Tools_AI.de.md)

**Weiterführend**<br>
[Persönliche Konfiguration: Profil >](Profile/index.de.md)<br>
[Persönliche Konfiguration: Passwort >](Password.de.md)<br>
[Persönliche Werkzeuge >](Personal_Tools/index.de.md)<br>
[Chat >](../basic_concepts/Chat.de.md)

**youtube**<br>
[Benutzereinstellungen](<https://www.youtube.com/embed/7osBJ99FIN8>){:target="_blank"}

[Zum Seitenanfang ^](#personal_configuration_settings)
