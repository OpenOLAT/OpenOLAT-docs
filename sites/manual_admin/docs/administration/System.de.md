# System {: #system}

![Menü System in der System-Administration mit zehn Bereichen, darunter Info-Meldungen, Errors, Caches und Scheduler, für Systeminformationen, Wartung und Diagnose](assets/admin_system_overview_v1_de.png){ class="shadow lightbox aside-left-lg" }

Im Bereich "System" der System-Administration erhalten Systemadministrator:innen allgemeine Informationen zum laufenden OpenOlat, etwa zum genutzten Speicher, zu den aktuellen Klickzahlen oder zu den Verzeichnissen. Sie öffnen den Bereich unter `Administration > System`.

Die Startseite des Bereichs zeigt unter anderem, wie viele "Aktive Benutzer:innen" in der letzten Minute und in den letzten 5 Minuten mit OpenOlat gearbeitet haben. Die Zahl zählt auch die Sitzungen der KI-Clients, die über den [MCP-Server](MCP_server.de.md) arbeiten. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912)

Das nebenstehende Bild zeigt die Einträge des Menüs. Jeder Eintrag hat auf dieser Seite einen eigenen Abschnitt.

---

## Info-Meldungen {: #info_message}

Mit einer Meldung informieren Systemadministrator:innen alle Personen, die OpenOlat aufrufen, zum Beispiel über Wartungsarbeiten. Zwei Meldungen stehen zur Wahl:

- "Info Meldung": erscheint auf der Login-Seite neben dem Anmeldebereich.
- "Wartungsmeldung": erscheint auf allen OpenOlat-Seiten.

Beide Meldungen schreiben Sie im HTML-Editor von OpenOlat. Weitere Dokumente, etwa eine PDF-Datei, legen Sie im "Static Ordner" ab, der auf derselben Seite unter den Meldungen steht, und verlinken sie in der Meldung.

[Zum Seitenanfang ^](#system)



## Aktive Sitzungen {: #active_sessions}

Hier sehen Systemadministrator:innen, wer gerade in OpenOlat angemeldet ist und über welchen Zugang. Über der Ansicht stehen vier Schaltflächen nebeneinander, die Segmente "Sitzungen von Benutzer:innen", "Konfiguration", "Details" und "MCP-Sitzungen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

Das Segment "Sitzungen von Benutzer:innen" listet die Sitzungen der angemeldeten Personen: `Administration > System > Aktive Sitzungen > Segment "Sitzungen von Benutzer:innen"`. Die Spalte "Modus" zeigt, über welchen Zugang eine Sitzung entstanden ist: "web 2.0" für die Weboberfläche, "WebDAV" oder "REST". Dieselbe Person kann deshalb mehrmals in der Liste stehen, etwa mit einer Sitzung in der Weboberfläche und einer WebDAV-Sitzung.

Nicht in der Liste stehen die eigenen Sitzungen für Inhalte, die OpenOlat über die [Inhaltsdomäne](../../manual_user/basic_concepts/Content_Domain.de.md) (separate Adresse für Inhalte) ausliefert.

Im Segment "Konfiguration" begrenzen Sie die Anzahl Sitzungen, legen ihre Timeouts fest und sperren bei Bedarf neue Logins.


### MCP-Sitzungen [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #active_sessions_mcp}

Arbeiten Personen mit einem KI-Client über den [MCP-Server](MCP_server.de.md), sehen Systemadministrator:innen ihre Sitzungen im Segment "MCP-Sitzungen":<br>
`Administration > System > Aktive Sitzungen > Segment "MCP-Sitzungen"`

![Die Liste zeigt pro Konto und Token die Person, den Client, die IP-Adresse, die erste und die letzte Anfrage und Token widerrufen](assets/admin_system_sessions_mcp_v1_de.png){ class="shadow lightbox" title="Segment MCP-Sitzungen der Seite Aktive Sitzungen · 2026.12.16" }

Die Liste hat eine Zeile pro Konto und Token in Verwendung. Arbeitet eine Person mit zwei Clients und zwei Tokens, hat sie zwei Zeilen. Die Spalten zeigen Profilbild, "Person", "Anmeldename", die "Bezeichnung" des Tokens, unter "Client" die Kennung des Programms, mit dem die Person arbeitet (User-Agent), die "IP-Adresse", die "Erste Anfrage" und die "Letzte Anfrage". Ein Klick auf die Person oder den Anmeldenamen öffnet das Konto in der Benutzerverwaltung. Mit "Token widerrufen" machen Sie das Token nach einer Bestätigung ungültig, die Sitzung endet, und jeder Client mit diesem Token verliert seinen Zugang.

Eine MCP-Sitzung endet, wenn der Client eine Zeit lang keine Anfrage mehr sendet, standardmässig 300 Sekunden. Die Dauer legen Sie auf der Seite MCP-Server mit "Sitzungs-Timeout (Sekunden)" fest. Läuft OpenOlat im Cluster auf mehreren Servern, heisst jeder dieser Server Knoten. Die Liste zeigt die Sitzungen des Knotens, auf dem Sie angemeldet sind. "Aktualisieren" lädt die Liste neu. Das Segment "MCP-Sitzungen" erscheint auch, wenn der MCP-Server ausgeschaltet ist.


### Sitzungen pro Kanal [:octicons-tag-16:{ title="ab Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #active_sessions_channels}

Über welchen Weg Personen gerade mit OpenOlat arbeiten, zeigt das Segment "Details" im Abschnitt "Sitzungen pro Kanal":

* "Konten online in der Weboberfläche (Anzeige in der Fusszeile)": dieselbe Zahl, die die Fusszeile von OpenOlat zeigt.
* "Sitzungen der Weboberfläche auf diesem Knoten"
* "REST-Sitzungen auf diesem Knoten"
* "WebDAV-Sitzungen auf diesem Knoten"
* "MCP-Sitzungen auf diesem Knoten (eine pro Konto und Token)"

Eine Person mit einer Sitzung in der Weboberfläche und einem MCP-Client zählt in jedem der beiden Kanäle einmal. Unter "Aktive Benutzer:innen" auf der Startseite von "System" zählt sie zweimal.

[Zum Seitenanfang ^](#system)



## Errors {: #errors}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Einstellung "Log levels".

Im Segment "Fehler" suchen Systemadministrator:innen eine Fehlermeldung nach Fehlernummer und Datum.

Im Segment "Log levels" legen Systemadministrator:innen für jeden Logger fest, wie ausführlich OpenOlat protokolliert: "Error", "Warn", "Info" oder "Debug". Ein Logger protokolliert einen Bereich der Software. "Error" protokolliert nur Fehler, "Debug" am ausführlichsten.

[Zum Seitenanfang ^](#system)



## Log Dateien {: #log_files}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix diese Konfiguration.

Hier finden Systemadministrator:innen die Dateien im Log-Verzeichnis des Servers, je mit Dateiname und Grösse. Ein Klick auf einen Dateinamen lädt die Datei herunter. Die Dateien "olat.log", "catalina.out" und "syncher.log" stehen zuoberst, die übrigen folgen nach dem Datum der letzten Änderung, die neueste zuerst.

[Zum Seitenanfang ^](#system)



## Caches {: #caches}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix diese Konfiguration.

Hier sehen Systemadministrator:innen die Cache-Einstellungen und leeren die OpenOlat-Caches.

[Zum Seitenanfang ^](#system)



## Locks {: #locks}

Hier sehen Systemadministrator:innen die Objekte, die Benutzer:innen gesperrt haben.

[Zum Seitenanfang ^](#system)



## Database ORM {: #database}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix diese Konfiguration.

Die Seite "Database ORM" liefert Statistik-Angaben und listet JPA Queries und JPA Entities.

[Zum Seitenanfang ^](#system)



## Java VM Infos {: #java}

Hier finden Systemadministrator:innen Informationen zum Java Speicher, zu Threads und Umgebungsvariablen und können die Java Garbage Collection starten.

[Zum Seitenanfang ^](#system)



## Scheduler {: #scheduler}

Hier finden Systemadministrator:innen eine Übersicht über Scheduler-Jobs.

[Zum Seitenanfang ^](#system)



## Konfigurationen {: #system_config}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix diese Konfiguration.

Hier finden Systemadministrator:innen eine Auflistung aller Keys der Standard-Variablen und die Modul-Konfigurationen.

[Zum Seitenanfang ^](#system)


## Weiterführende Informationen {: #further_information}

[Inhaltsdomäne >](../../manual_user/basic_concepts/Content_Domain.de.md)<br>
[WebDAV >](WebDAV.de.md)<br>
[REST-API >](REST_API.de.md)<br>
[MCP-Server >](MCP_server.de.md)

[Zum Seitenanfang ^](#system)
