# Sicherheit {: #security}


Wie viel Schutz eine Instanz braucht, hängt von den Anforderungen Ihrer Organisation ab. In den Sicherheitseinstellungen wägen Systemadministrator:innen Schutz und Wirkung ab: Manche Funktionen sperren auch eingebundene Inhalte wie LTI-Kursbausteine oder externe Seiten. Am besten geschützt ist die Instanz, wenn sämtliche Sicherheitsfunktionen eingeschaltet sind. Sie finden die Einstellungen in der System-Administration unter:<br>
`Administration > Login > Sicherheit`

Oben auf der Seite stehen zwei Schaltflächen nebeneinander, die Segmente "Konfiguration" und "Medien-Server". Ist die Content Security Policy eingeschaltet, kommt das Segment "Content security policy log" dazu. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.


## Konfiguration {: #tab_config}

Im Segment "Konfiguration" schalten Sie die Sicherheitsfunktionen für die ganze Instanz ein oder aus. Mit "Speichern" übernehmen Sie die Änderungen.

![Alle Sicherheitsfunktionen von Dateidownload über SSRF-Mitigation bis Content Security Policy, dazu die Eingabefelder der Direktiven](assets/login_security_tab_config_v4_de.png){ class="shadow lightbox" title="Segment Konfiguration auf der Seite Sicherheit · 2026.12.18" }


### Dateien in Ordnern [:octicons-tag-16:{ title="ab Release 9.3 (OO-922)" }](https://track.frentix.com/issue/OO-922) {: #files}

**Dateidownload in Ordner erzwingen**: Nach einer Neuinstallation ist das Häkchen gesetzt. Lassen Sie es gesetzt, damit OpenOlat Dateien aus Ordnern herunterlädt, statt sie direkt im Browser zu öffnen. Damit verhindern Sie Cross-Site-Scripting (XSS), also dass eine hochgeladene Datei im Browser anderer Personen Schadcode ausführt. Das gilt für HTML-Seiten, JavaScript- und SVG-Dateien sowie für Dateien, deren Typ OpenOlat nicht erkennt. Dieselbe Regel gilt für die Dokumente in den Kursbausteinen "Aufgabe", "Gruppenaufgabe" und "Dateidiskussion". Der Kursbaustein "HTML-Seite" zeigt HTML-Seiten weiterhin im Kurs an.

Klicken Personen im Ordner auf den Namen einer solchen Datei, lädt OpenOlat sie herunter. Wer im Ordner Dateien bearbeiten darf, öffnet HTML-Dateien im 3-Punkte-Menü mit "Bearbeiten", siehe [HTML-Dateien öffnen](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.de.md#open_html). Andere Dateien, etwa PDF- oder Word-Dokumente, öffnen sich weiterhin mit einem Klick.


### HTTP-Header {: #headers}

**Frame Einbettung per JavaScript verhindern**: Diese Funktion ist dauerhaft eingeschaltet. Aus Kompatibilitätsgründen können einige Komponenten von OpenOlat (TinyMCE) nicht in einem Frame dargestellt werden.

**Frame Einbettung mit HTTP header X-FRAME-OPTIONS=SAMEDOMAIN verhindern**: Wählen Sie diese Sicherheitsfunktion, um das Laden von OpenOlat in einem Frame oder iFrame zu verhindern. Damit verhindern Sie Cross-Frame-Scripting (XFS), also dass eine fremde Webseite OpenOlat unbemerkt einbettet und Eingaben abfängt. Soll OpenOlat in einer anderen Webseite erscheinen, lassen Sie diese Funktion ausgeschaltet.

**Verhindern HTTPS zu HTTP downgrade mit HTTP Header**: Der Browser ruft die Plattform ausschliesslich über HTTPS auf, auch wenn ein Link auf HTTP zeigt. OpenOlat sendet dafür den Header `Strict-Transport-Security`, gültig für ein Jahr und einschliesslich Subdomains.

**Verhindert Browser Script und Style Dateien mit HTTP Header zu raten**: Der Browser hält sich an den vom Server gemeldeten Dateityp, statt ihn aus dem Inhalt zu erraten. OpenOlat sendet dafür den Header `X-Content-Type-Options: nosniff`.


### Schutz vor gefälschten Anfragen [:octicons-tag-16:{ title="ab Release 15.0 (OO-4636)" }](https://track.frentix.com/issue/OO-4636) {: #csrf}

**Cross-Site Request Forgery (CSRF) Schutz**: Diese Konfiguration erhöht die Sicherheit gegen gefälschte Anfragen, die im Namen einer angemeldeten Person von einer fremden Webseite aus gestellt werden.

**SameSite cookie**: Bestimmt, wann der Browser das Sitzungscookie mitsendet, an dem OpenOlat eine angemeldete Person erkennt. Mit `Strict` sendet er es nur bei Aufrufen innerhalb von OpenOlat, mit `Lax` auch, wenn eine Person einem Link von einer anderen Webseite folgt, mit `None` bei allen Aufrufen von anderen Webseiten.


### SSRF-Mitigation [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310) {: #ssrf}

An mehreren Stellen tragen Personen in OpenOlat eine Internetadresse ein, die danach der Server selbst abruft, etwa beim Import eines Kalenders via URL oder beim Einbinden eines externen Blogs. Mit einer präparierten Adresse könnte jemand den Server dazu bringen, Dienste im internen Netz Ihrer Organisation abzurufen. Davor schützt die Checkbox "SSRF-Mitigation" (Server-Side Request Forgery). Über der Checkbox steht der Hinweis "Lokale Adressen sind in Kalender-URLs, externen Seiten, LTI, Badges… nicht erlaubt." Sie finden die Checkbox im Segment "Konfiguration" in einem eigenen Abschnitt, unter "SameSite cookie" und über "Content Security Policy (CSP)":<br>
`Administration > Login > Sicherheit > Segment "Konfiguration"`

**Eingeschaltet**: OpenOlat löst jede eingegebene Adresse auf und ruft nur Adressen im öffentlichen Internet ab. Adressen des Servers selbst (Loopback), lokale und private Netzbereiche sowie ihre IPv6-Entsprechungen weist OpenOlat ab. Die Prüfung gilt für jede Weiterleitung, nicht nur für den ersten Aufruf. Zugelassen sind nur die Protokolle HTTP und HTTPS.

**Ausgeschaltet**: OpenOlat ruft jede eingegebene Adresse ab, auch eine Adresse im internen Netz.

!!! warning "Standardwert nach Neuinstallation und Update"
    Bei einer Neuinstallation ist "SSRF-Mitigation" eingeschaltet. Bei einer bestehenden Instanz schaltet das Update auf Release 21.1.0 den Schutz aus, damit eingerichtete Kalender und Feeds aus dem internen Netz weiter funktionieren. Instanzen, deren Serverkonfiguration den Wert ausdrücklich festlegt, behalten diesen Wert. Prüfen Sie nach dem Update, ob die Checkbox gewählt ist, und schalten Sie den Schutz bei Bedarf ein.

Der Schutz prüft die Adressen, die Personen selbst eingeben:

- Kalender, die Personen mit "Kalender via URL importieren" einbinden, und ihr regelmässiger Abgleich, siehe [Kalender](../../manual_user/personal_menu/Calendar.de.md#add_to_list)
- externe Blogs und Podcasts, siehe [Wie erstelle ich einen Blog?](../../manual_how-to/blog/blog.de.md#external_blog) und [Wie erstelle ich einen Podcast?](../../manual_how-to/podcast/podcast.de.md)
- den Kursbaustein "Externe Seite" in der Darstellung "Eingebettet (Quelle verborgen)", siehe [Kursbaustein "Externe Seite"](../../manual_user/learningresources/Course_Element_External_Page.de.md)
- die Bereiche "Externe Seite n°1" und "Externe Seite n°2" mit gewählter Checkbox "iFrame", zwei eigene Einträge der Hauptnavigation, siehe [Customizing: Bereiche](Customizing_Sites.de.md#sites)
- LTI, Videos aus einer URL, die Prüfung eines Badges und Bilder aus dem Netz beim Markdown-Import in den Content Editor

Für Autor:innen und Teilnehmende zeigt sich der Schutz beim Eintragen einer Adresse: OpenOlat weist eine Adresse aus dem internen Netz ab. Die Meldung lautet gleich wie bei einer falschen Adresse oder einem Netzwerkfehler.

Dienste, deren Adresse in der System-Administration hinterlegt ist, zum Beispiel OnlyOffice, BigBlueButton, Zoom oder Opencast, erreicht OpenOlat weiterhin, auch im internen Netz.

Läuft der ausgehende Verkehr des Servers über einen Proxy, muss der Proxy die Hostnamen prüfen. OpenOlat prüft dann das Protokoll und Adressen, die als IP-Adresse in der URL stehen. Adressen, die laut Serverkonfiguration am Proxy vorbeigehen, prüft OpenOlat vollständig.

Einzelne IP-Adressen, Adressbereiche und Hostnamen lassen sich trotz eingeschaltetem Schutz freigeben, zum Beispiel ein Kalenderserver im Netz Ihrer Organisation. Diese Ausnahmen sind Teil der Serverkonfiguration, eine Änderung gilt ab dem nächsten Neustart. Löst der Server seinen eigenen Hostnamen auf eine lokale Adresse auf, gehört auch dieser dorthin. Sonst scheitert der Import eines Kalenders derselben Instanz via URL.

!!! info "frentix-Kund:innen"
    Die Serverkonfiguration ist die Konfigurationsdatei der Installation. Diese Datei pflegt die Stelle, die OpenOlat betreibt. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.


### Content Security Policy [:octicons-tag-16:{ title="ab Release 12.4.1 (OO-3415)" }](https://track.frentix.com/issue/OO-3415) {: #csp}

**Content Security Policy (CSP)**: Legt fest, aus welchen Quellen der Browser Inhalte für OpenOlat laden darf.

!!! warning "Auswirkung auf Inhalte"
    Diese Konfiguration kann Inhalte wie den LTI-Kursbaustein, die externe Seite und die HTML-Seite sperren. Die Kursbausteine card2brain, edubase, edubook, GoToMeeting (im Hinweis der Oberfläche "GoToTraining"), openmeeting, vitero und PayPal werden zurzeit nicht unterstützt.

Ist die Content Security Policy eingeschaltet, erscheinen zusätzlich die Checkbox "Report only" sowie die Eingabefelder der einzelnen Direktiven. Mit "Report only" lädt der Browser die Inhalte weiterhin und meldet die Verstösse nur. So führen Sie die Content Security Policy ein, ohne Inhalte zu sperren:

1. Schalten Sie "Content Security Policy (CSP)" und "Report only" ein.
2. Prüfen Sie nach einiger Zeit im Segment "Content security policy log", welche Quellen der Browser meldet.
3. Tragen Sie die Quellen, die Ihre Kurse brauchen, bei der gemeldeten Direktive ein.
4. Schalten Sie "Report only" aus. Ab jetzt sperrt der Browser alle übrigen Quellen.

??? info "Die einzelnen Direktiven"
    Für jede Direktive können Sie eigene Quellen hinterlegen, jeweils als Adresse in der Form `https://example.com`. Unter dem Eingabefeld zeigt OpenOlat den Wert, der immer enthalten ist und durch Ihre Eingabe ergänzt wird.

    | Direktive | Gilt für |
    |---|---|
    | `default-src` | alle Inhaltstypen ohne eigene Direktive |
    | `form-action` | Ziele, an die Formulare gesendet werden |
    | `script-src` | JavaScript |
    | `style-src` | Stylesheets |
    | `img-src` | Bilder |
    | `font-src` | Schriften |
    | `connect-src` | Verbindungen aus dem Browser, etwa für Datenabrufe im Hintergrund |
    | `frame-src` | Seiten, die OpenOlat in einem Frame einbindet |
    | `frame-ancestors` | Seiten, die OpenOlat selbst einbinden dürfen |
    | `media-src` | Audio und Video |
    | `object-src` | eingebettete Objekte |



[Zum Seitenanfang ^](#security)


## Content security policy log {: #tab_csp-log}

Im Segment "Content security policy log" sehen Sie, welche Verstösse gegen die Content Security Policy der Browser meldet. Es erscheint, sobald die Content Security Policy eingeschaltet ist. Jeder Eintrag nennt das Datum, die verletzte Direktive, die blockierte Adresse und die Seite, auf der es geschah. Brauchen Ihre Kurse eine blockierte Quelle, tragen Sie sie im Segment "Konfiguration" bei dieser Direktive ein.

![Liste der gemeldeten Verstösse, je mit Datum, Direktive, blockierter URI und Referrer](assets/login_security_tab_csp-log_v2_de.png){ class="shadow lightbox" title="Segment Content security policy log auf der Seite Sicherheit · 2026.10.20" }


[Zum Seitenanfang ^](#security)


## Medien-Server [:octicons-tag-16:{ title="ab Release 19.1 (OO-7955)" }](https://track.frentix.com/issue/OO-7955) {: #tab_mediaserver}

Im Segment "Medien-Server" legen Sie fest, von welchen Plattformen Personen Videos über eine URL in OpenOlat einbinden dürfen. Im Feld "Modus" erlaubt "Alle erlauben" jede Plattform. Mit "Konfigurieren" gelten nur die Plattformen, die Sie unter "Freigegebene Medien-Server" wählen, zur Wahl stehen YouTube, Vimeo und nanoo.tv. Weitere Plattformen ergänzen Sie unter "Frei definierbare Medien-Server" mit dem Button "Medien-Server hinzufügen", je mit Name und Domäne.

![Modus Konfigurieren gewählt, YouTube, Vimeo und nanoo.tv freigegeben, darunter der Button Medien-Server hinzufügen](assets/login_security_tab_mediaserver_v2_de.png){ class="shadow lightbox" title="Segment Medien-Server auf der Seite Sicherheit · 2026.10.20" }


[Zum Seitenanfang ^](#security)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Dateien in Ordner >](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../../manual_user/personal_menu/Calendar.de.md)<br>
[Wie erstelle ich einen Blog? >](../../manual_how-to/blog/blog.de.md)<br>
[Wie erstelle ich einen Podcast? >](../../manual_how-to/podcast/podcast.de.md)<br>
[Kursbaustein "Externe Seite" >](../../manual_user/learningresources/Course_Element_External_Page.de.md)<br>
[Customizing: Bereiche >](Customizing_Sites.de.md)

**Weiterführend**<br>
[Login: Übersicht >](Login/index.de.md)<br>
[Modul Video >](Modules_Video.de.md)<br>
[Modul Externe Seite >](Modules_External_Page.de.md)

[Zum Seitenanfang ^](#security)
