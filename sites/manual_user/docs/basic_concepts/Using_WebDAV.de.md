# Einsatz von WebDAV {: #using_webdav}

WebDAV steht für "Web-based Distributed Authoring and Versioning" und ist ein offener Standard zur Übermittlung von Dateien im Internet. OpenOlat unterstützt dieses Protokoll und ermöglicht so einen einfachen Dateitransfer von Ihrem Rechner zu OpenOlat-Ordnern.

!!! info "Vorteile von WebDAV"

    Ohne WebDAV können Dateien nur über herkömmliche Upload-Formulare in OpenOlat hochgeladen werden. Dabei wählen Sie entweder jede Datei einzeln oder mehrere gezippte Dateien aus. Mit WebDAV hingegen kopieren Sie von Ihrem Rechner mehrere Dateien oder komplette Ordnerstrukturen in OpenOlat-Ordner, z.B. in den Ablageordner eines Kurses.

## WebDAV-fähige OpenOlat-Ordner

Über WebDAV greifen Sie auf folgende OpenOlat-Ordner zu. OpenOlat legt die Struktur automatisch an, sobald die Elemente in OpenOlat bestehen:

  * [Persönliche Dateien](../personal_menu/File_Hub.de.md#personal_files) des File Hubs (alle Benutzer:innen)
  * Ordner von [Gruppen](../groups/Using_Group_Tools.de.md)
  * [Ablageordner von Kursen](../learningresources/Storage_folder.de.md) (nur Kursbesitzer:innen)
  * [Kursbaustein "Ordner"](../learningresources/Course_Element_Folder.de.md)
  * [Ressourcenordner](../learningresources/Resource_Folder.de.md) (Besitzer:innen und Betreuer:innen des Ressourcenordners mit Schreibrecht, seine Teilnehmenden mit Leserecht)
  * [Kursarchive](../learningresources/Course_Archiving/index.de.md) (nur Autor:innen, Lernressourcenverwalter:innen und Administrator:innen) [:octicons-tag-16:{ title="ab Release 19.0 (OO-7504)" }](https://track.frentix.com/issue/OO-7504)

Wer in den jeweiligen Ordnern Dateien per WebDAV hochladen darf, hängt von der Konfiguration des Ordners ab.

## Voraussetzungen

Microsoft Windows, macOS, iOS, Android und Linux unterstützen WebDAV für die Dateiübermittlung per Drag & Drop standardmässig. Auch Anwenderprogramme wie Microsoft Office arbeiten mit WebDAV.

Um einen Ordner auf OpenOlat über WebDAV zu erreichen, benötigen Sie:

  * den WebDAV-Link
  * Ihren OpenOlat-Benutzernamen, alternativ die hinterlegte E-Mail-Adresse
  * Ihr OpenOlat-/WebDAV-Passwort

Den WebDAV-Link öffnen Sie in einem Ordner über das 3-Punkte-Menü mit "WebDAV-Link". Das Fenster zeigt den Link mit der Schaltfläche "In Zwischenablage kopieren", siehe [Links kopieren und als QR-Code weitergeben](Navigation.de.md#url_field). Der Ordner zeigt den Eintrag, wenn in der System-Administration unter `Administration > Core-Konfiguration > WebDAV` "WebDAV Links anzeigen" eingeschaltet ist. Denselben Link finden Sie in den [Einstellungen](../personal_menu/Settings.de.md#tab_webdav) Ihres persönlichen Menüs unter:<br>`Persönliches Menü > Einstellungen > Segment "WebDAV"`

Falls Sie mit Shibboleth oder einem Cloud-Login auf OpenOlat zugreifen, richten Sie Ihr WebDAV-Passwort in den Einstellungen im persönlichen Menü ein. Klicken Sie dazu unter `Persönliches Menü > Einstellungen > Segment "WebDAV"` auf die Schaltfläche "Passwort einrichten". Wenn Sie bereits über ein OpenOlat-Passwort verfügen, verwenden Sie dieses für den WebDAV-Zugang.

## Problembehandlung

Bei Problemen gehen Sie die nachfolgenden Punkte durch:

!!! warning "Zu beachten"

    * Je nach Betriebssystem (vor allem Windows) können Dokumente grösser als 50 MB nicht über WebDAV geöffnet werden
    * Das Speichervolumen des WebDAV-Ordners ist begrenzt
    * Überprüfen, ob die Quota überschritten wurde (vor allem, wenn mehrere Dateien zusammen hochgeladen wurden)
    * Dateinamen sind auf 100 Zeichen begrenzt
    * Dateinamen dürfen nicht mehrere Leerschläge hintereinander beinhalten
    * Bei Umlauten in Ordnernamen werden ggf. Unterordner und enthaltene Dokumente nicht angezeigt

## Einrichten der WebDAV-Verbindung

??? abstract "Windows 11 (sowie 7, 8 und 10)"

    1. Starten Sie den Windows Explorer.
    2. Klicken Sie mit der rechten Maustaste auf "Dieser PC".
    3. Wählen Sie "Netzlaufwerk verbinden".
    4. Wählen Sie einen Buchstaben für das Laufwerk.
    5. Wählen Sie ganz unten den Punkt "Verbindung mit einer Webseite herstellen, auf der Sie Dokumente und Bilder speichern können" aus.
    6. Klicken Sie auf "Weiter".
    7. Markieren Sie "Eine benutzerdefinierte Webadresse auswählen".
    8. Klicken Sie auf "Weiter".
    9. Geben Sie den WebDAV-Link ein.
    10. Klicken Sie auf "Weiter".
    11. Geben Sie nun Ihren OpenOlat-Benutzernamen bzw. die hinterlegte E-Mail-Adresse und Ihr Passwort ein.
    12. Klicken Sie auf "Fertigstellen".

??? abstract "Windows Vista"

    1. Klicken Sie im Startmenü auf "Computer".
    2. Klicken Sie im folgenden Fenster in der Menüleiste oben auf "Netzlaufwerk zuordnen" (unter "Weitere Befehle").
    3. Wählen Sie ganz unten den Punkt "Verbindung mit einer Webseite herstellen" aus.
    4. Klicken Sie auf "Weiter".
    5. Markieren Sie "Eine benutzerdefinierte Netzwerkressource auswählen".
    6. Klicken Sie auf "Weiter".
    7. Geben Sie bei der Internet- oder Netzwerkadresse den WebDAV-Link ein.
    8. Klicken Sie auf "Weiter".
    9. Geben Sie nun Ihren OpenOlat-Benutzernamen bzw. die hinterlegte E-Mail-Adresse und Ihr Passwort ein.
    10. Sie können einen Namen für die WebDAV-Verbindung eingeben.
    11. Klicken Sie auf "Fertigstellen".

??? abstract "Mac"

    1. Öffnen Sie im Finder das Menü "Gehe zu" und dann "Mit Server verbinden" und geben Sie dort den WebDAV-Link ein.
    2. Geben Sie nun Ihren OpenOlat-Benutzernamen bzw. die hinterlegte E-Mail-Adresse und Ihr Passwort ein.
    3. Klicken Sie auf "OK".

??? abstract "Linux"

    Für Linux-Benutzer:innen gibt es drei Möglichkeiten:

    1. KDE Plasma: Geben Sie im Dolphin in der Pfadleiste `webdavs://` + WebDAV-Link ein. Es wird nach Benutzername und Passwort gefragt. Sollte die Pfadleiste nicht angezeigt werden, so kann sie jederzeit mit der Taste F6 aktiviert werden. Beispiel: `webdavs://www.olat.uzh.ch/olat/webdav/`.
    2. Gnome: Geben Sie `davs://` + Benutzername oder E-Mail-Adresse + `@` + WebDAV-Link ein. Beispiel: `davs://pmuster@www.olat.uzh.ch/olat/webdav/`.
    3. FUSE: WebDAV-Verzeichnisse können direkt ins Dateisystem gemountet werden (geht auch unter macOS, mehr dazu auf der [FUSE-Website](http://fuse.sourceforge.net "FUSE-Website")).

??? abstract "Alternative"

    Statt der Verbindung über das Betriebssystem können Sie einen WebDAV-Client verwenden. Je nach Umgebung, vor allem bei Windows in Verbindung mit Citrix, arbeitet ein solcher Client stabiler als die direkte WebDAV-Verbindung. Einige Beispiele für WebDAV-Clients:

    * Windows: Cyberduck, WinSCP
    * Mac: Cyberduck, Commander One

## Ordnerstruktur

Wenn Sie die Verbindung erfolgreich eingerichtet haben, öffnet sich auf Ihrem Rechner ein Verzeichnis, das die folgenden Unterverzeichnisse enthält:

  * **coursefolders**: Hier haben Sie Zugriff auf die [Ablageordner](../learningresources/Storage_folder.de.md) aller Kurse, die Sie besitzen. Für jeden Kurs wird automatisch ein WebDAV-Ordner angelegt. Klicken Sie auf den WebDAV-Ordner eines Kurses und Sie sehen die Dateien und die Struktur des jeweiligen Ablageordners und können Dateien hochladen, löschen, ändern usw. Neben den von Ihnen angelegten Dateien und Ordnern legt OpenOlat je nach Konfiguration automatisch weitere Ordner an. Diese erreichen Sie ebenfalls über WebDAV. Den Ablageordner sehen nur die Besitzer:innen eines Kurses. Betreuer:innen und Teilnehmende finden hier nur die Ordner der Kursbausteine "Ordner" sowie eingebundene Ressourcenordner, sofern dieser Zugriff in der System-Administration unter `Administration > Core-Konfiguration > WebDAV` freigeschaltet ist, siehe [WebDAV (Administrationshandbuch)](../../manual_admin/administration/WebDAV.de.md#access_courses).

    * `_other`: Dieser Ordner erscheint nur, wenn in der System-Administration unter `Administration > Core-Konfiguration > WebDAV` "Kurse nach Semesterdaten gruppieren" oder "Kurse nach CPL Elementen gruppieren" eingeschaltet ist. In diesem Ordner befinden sich alle Kurse, welche _keinem_ Semester bzw. Element zugeordnet sind.
    * `_finished`: Dieser Ordner erscheint nur, wenn die Kurse nicht gruppiert werden. In diesem Ordner befinden sich alle Kurse mit dem Status "Beendet".

  * **groupfolders**: Hier finden Sie alle Gruppen, in denen Sie eingetragen sind und auf deren Ordner Sie Zugriff haben.
  * **home**: Ihre persönlichen Dateien mit den Unterordnern "private" und "public".
  * **sharedfolders**: Alle Ressourcenordner, die Sie besitzen oder auf die Sie aufgrund einer Mitgliedschaft zugreifen dürfen. Besitzer:innen und Betreuer:innen erhalten Lese- und Schreibrechte, Teilnehmende nur Leserechte.
  * **mycoursearchives**: Alle [Kursarchive](../learningresources/Course_Archiving/index.de.md), die Sie erstellt haben. Dieser Ordner erscheint nur für Autor:innen, Lernressourcenverwalter:innen und Administrator:innen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Persönliche Werkzeuge: File Hub >](../personal_menu/File_Hub.de.md)<br>
[Gruppenwerkzeuge >](../groups/Using_Group_Tools.de.md)<br>
[Ablageordner >](../learningresources/Storage_folder.de.md)<br>
[Kursbaustein "Ordner" >](../learningresources/Course_Element_Folder.de.md)<br>
[Ressourcenordner >](../learningresources/Resource_Folder.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](../learningresources/Course_Archiving/index.de.md)<br>
[Navigation >](Navigation.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../personal_menu/Settings.de.md)<br>
[FUSE-Website >](http://fuse.sourceforge.net)<br>
[WebDAV (Administrationshandbuch) >](../../manual_admin/administration/WebDAV.de.md)

**Weiterführend**<br>
[Persönliche Konfiguration: Passwort >](../personal_menu/Password.de.md)

[Zum Seitenanfang ^](#using_webdav)
