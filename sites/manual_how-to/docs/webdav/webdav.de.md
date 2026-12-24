# Wie kann ich mittels WebDAV Dateien übertragen? {: #webdav}

## Was ist WebDAV?

WebDAV steht für "Web-based Distributed Authoring and Versioning" und ist ein
offener Standard zur Übermittlung von Dateien im Internet. OpenOlat
unterstützt dieses Protokoll und ermöglicht so einen einfachen Dateitransfer
von Ihrem Rechner zu OpenOlat-Ordnern.

!!! info "Vorteile von WebDAV"

    Ohne WebDAV können Dateien nur über herkömmliche Upload-Formulare in OpenOlat hochgeladen werden. Dabei wählen Sie entweder jede Datei einzeln oder mehrere gezippte Dateien aus.

    Mit WebDAV hingegen können Sie von Ihrem Rechner bequem mehrere Dateien oder komplette Ordnerstrukturen in OpenOlat-Ordner, z.B. in den Ablageordner eines Kurses kopieren.

## Auf welche OpenOlat-Ordner kann mit WebDAV zugegriffen werden?

Mit WebDAV kann nicht auf alle Ordner und Dateien einer OpenOlat-Installation von aussen zugegriffen werden. Nur die nachstehend aufgeführten Ordner sind WebDAV-fähige Ordner.

Für jeden Kurs, jede Gruppe und jeden Ordner, den Sie in OpenOlat anlegen, stellt OpenOlat den passenden WebDAV-Ordner automatisch bereit. Sie können auf folgende OpenOlat-Ordner zugreifen:

  * [Persönliche Dateien](../../manual_user/personal_menu/File_Hub.de.md#personal_files) (alle Benutzer:innen)
  * [Ordner von Gruppen](../../manual_user/groups/Using_Group_Tools.de.md) (Gruppenmitglieder)
  * [Ablageordner von Kursen](../../manual_user/learningresources/Storage_folder.de.md) (nur Kursbesitzer:innen)
  * [Kursbaustein "Ordner"](../../manual_user/learningresources/Course_Element_Folder.de.md) (Kursmitglieder)
  * [Ressourcenordner](../../manual_user/learningresources/Course_Settings_Options.de.md) (Besitzer:innen und Betreuer:innen der Lernressource, Teilnehmer:innen nur lesend)

Wer in den jeweiligen Ordnern Dateien per WebDAV hochladen darf, hängt von den Rechten im jeweiligen Ordner ab, etwa davon, ob Teilnehmer:innen im Kursbaustein "Ordner" Dateien hochladen dürfen.

## Welche Voraussetzungen muss ich schaffen?

Microsoft Windows, macOS, iOS, Android und Linux unterstützen WebDAV für
Drag&Drop Dateiübermittlung standardmässig. Inzwischen bieten auch diverse
Anwenderprogramme (z.B. Microsoft Office) WebDAV-Funktionalität an.

Um einen Ordner auf OpenOlat über WebDAV zu erreichen, benötigen Sie:

  * Einen WebDAV-Link: Diesen Link finden Sie unter `Persönliches Menü > Einstellungen > Segment "WebDAV"` oder in einem Ordner im Menü mit den drei Punkten unter "WebDAV-Link"
  * Ihren OpenOlat-Benutzernamen, alternativ die hinterlegte E-Mail-Adresse
  * Ihr OpenOlat-Passwort oder, wenn Sie keines haben, ein eigenes WebDAV-Passwort (siehe Hinweis unten).

!!! info "Hinweis zu Shibboleth und Cloud-Login"

    Falls Sie mit Shibboleth oder einem Cloud-Login auf OpenOlat zugreifen, richten Sie sich Ihr WebDAV-Passwort in den Einstellungen im persönlichen Menü ein:<br>
    `Persönliches Menü > Einstellungen > Segment "WebDAV" > Button "Passwort einrichten"`<br>
    Wenn Sie bereits über ein OpenOlat-Passwort verfügen, verwenden Sie dieses für den WebDAV-Zugang.


## Die WebDAV-Verbindung einrichten

??? abstract "Windows 10 (sowie 7 + 8)"

    1. Starten Sie den Windows Explorer
    2. Klicken Sie mit der rechten Maus auf "Dieser PC"
    3. Wählen Sie "Netzlaufwerk verbinden"
    4. Wählen Sie einen Buchstaben für das Laufwerk.
    5. Wählen Sie ganz unten den Punkt "Verbindung mit einer Webseite herstellen auf der Sie Dokumente und Bilder speichern können" aus.
    6. Klicken Sie auf "Weiter".
    7. Markieren Sie "Eine benutzerdefinierte Webadresse auswählen".
    8. Klicken Sie auf "Weiter".
    9. Geben Sie den WebDAV-Link ein.
    10. Klicken Sie auf "Weiter".
    11. Geben Sie nun Ihren OpenOlat-Benutzernamen bzw. die hinterlegte E-Mail Adresse und Ihr Passwort ein.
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
    9. Geben Sie nun Ihren OpenOlat-Benutzernamen bzw. die hinterlegte E-Mail Adresse und Ihr Passwort ein.
    10. Sie können einen Namen für die WebDAV-Verbindung eingeben.
    11. Klicken Sie auf "Fertigstellen".

??? abstract "Mac"

    1. Öffnen Sie im Finder das Menü "Gehe zu" und dann "Mit Server verbinden." und geben dort den WebDAV-Link ein.
    2. Geben Sie nun Ihren OpenOlat-Benutzernamen bzw. die hinterlegte E-Mail Adresse und Ihr Passwort ein.
    3. Klicken Sie auf "OK"

??? abstract "Linux"

    Für Linux-Benutzer:innen gibt es drei Möglichkeiten:

    1. KDE Plasma: im Dolphin in der Pfadleiste webdavs:// + WebDAV-Link eingeben. Es wird nach Benutzername und Kennwort gefragt. Sollte die Pfadleiste nicht angezeigt werden, so kann sie jederzeit mit der Taste F6 aktiviert werden. Beispiel: <webdavs://www.olat.uzh.ch/olat/webdav/>.

    2. Gnome: `davs:// + benutzername oder emailadresse + @` \+ WebDAV-Link eingeben. Beispiel: `davs://pmuster@www.olat.uzh.ch/olat/webdav/`.
    3. FUSE: WebDAV-Verzeichnisse können direkt ins Filesystem gemountet werden (geht auch unter OSX, mehr dazu auf der [FUSE-Website](http://fuse.sourceforge.net "FUSE-Website")).

??? abstract "Alternative"

    Neben den beschriebenen Verfahren unter "Die WebDAV-Verbindung einrichten"
    kann alternativ ein WebDAV Client eingesetzt werden. Je nach Setting, vor
    allem bei Windows in Verbindung mit Citrix, kann ein solcher Client stabiler
    funktionieren als die direkte WebDAV-Verbindung. Folgend einige Beispiele für
    WebDAV Clients:

    * Windows: Cyberduck, WinSCP
    * Mac: Cyberduck, Commander One


## Auf diese Ordner haben Sie nun Zugriff

Wenn Sie die Verbindung erfolgreich eingerichtet haben, öffnet sich auf Ihrem Rechner ein Verzeichnis, das die folgenden Unterverzeichnisse enthält:

  *  **coursefolders**: Ablageordner und Kursbausteine "Ordner" aller Kurse, die Sie besitzen bzw. deren Mitglied Sie sind. Den Ablageordner eines Kurses sehen nur seine Besitzer:innen. Alle anderen Mitglieder finden hier die Kursbausteine "Ordner" des Kurses.

    * `_other`: Dieser Ordner erscheint nur, wenn Systemadministrator:innen in der System-Administration die Option "Kurse nach Semesterdaten gruppieren" oder "Kurse nach CPL Elementen gruppieren" eingeschaltet haben: `Administration > Core-Konfiguration > WebDAV`. Semesterdaten sind die [Zeitabschnitte](../../manual_admin/administration/Modules_Time_Period.de.md), die ein Kurs als Durchführungszeitraum tragen kann. CPL Elemente sind die Elemente des [Course Planners](../../manual_user/area_modules/Course_Planner/index.de.md). In diesem Ordner befinden sich alle Kurse, die keinem Semester bzw. keinem CPL Element zugeordnet sind.

    * `_finished`: Dieser Ordner erscheint nur, wenn keine dieser beiden Optionen eingeschaltet ist. In diesem Ordner befinden sich alle Kurse mit dem Status "Beendet", gleich ob eine Person den Status gesetzt hat oder der [Kurs-Lebenszyklus](../../manual_admin/administration/Automatic_Course_Lifecycle.de.md). Das sind die Kurse, die im Menü Kurse im Tab "Beendet" erscheinen.

    ![Markierte Option Kurse nach Semesterdaten gruppieren, hier ausgeschaltet](assets/webdav_kurse_nach_semesterdaten_gruppieren_v1_de.png){ class="shadow lightbox" title="Seite WebDAV Zugang in der Core-Konfiguration" }

  *  **groupfolders**: Hier finden Sie alle Gruppen, in denen Sie eingetragen sind und auf deren Ordner Sie Zugriff haben.
  *  **home**: Ihre Persönlichen Dateien mit den Unterordnern "private" und "public". Den Inhalt von "public" sehen andere Personen nur lesend auf Ihrer Visitenkarte unter "Ordner".
  *  **sharedfolders**: Alle Ressourcenordner, die Sie besitzen oder auf die Sie als Teilnehmer:in zugreifen dürfen. Besitzer:innen und Betreuer:innen erhalten Lese- und Schreibrechte, Teilnehmer:innen nur Leserechte.


!!! info "Zu beachten"

    * Je nach Betriebssystem (vor allem Windows) können Dokumente grösser als 50 MB nicht über WebDAV geöffnet werden.
    * Jeder Ordner hat eine Quota, also einen maximalen Speicherplatz. Sie gilt auch beim Hochladen per WebDAV.
    * Dateinamen sind auf 100 Zeichen begrenzt.
    * Dateinamen dürfen nicht mehrere Leerschläge hintereinander enthalten.
    * Erscheint eine Fehlermeldung, prüfen Sie die Punkte oben und ob die Quota überschritten ist, vor allem wenn Sie mehrere Dateien zusammen hochgeladen haben.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Persönliche Werkzeuge: File Hub >](../../manual_user/personal_menu/File_Hub.de.md)<br>
[Gruppenwerkzeuge >](../../manual_user/groups/Using_Group_Tools.de.md)<br>
[Ablageordner >](../../manual_user/learningresources/Storage_folder.de.md)<br>
[Kursbaustein "Ordner" >](../../manual_user/learningresources/Course_Element_Folder.de.md)<br>
[Kurseinstellungen - Tab Optionen >](../../manual_user/learningresources/Course_Settings_Options.de.md)<br>
[FUSE-Website >](http://fuse.sourceforge.net)<br>
[Modul Zeitabschnitte >](../../manual_admin/administration/Modules_Time_Period.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Automatischer Kurs-Lebenszyklus >](../../manual_admin/administration/Automatic_Course_Lifecycle.de.md)

**Weiterführend**<br>
[Einsatz von WebDAV >](../../manual_user/basic_concepts/Using_WebDAV.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../../manual_user/personal_menu/Settings.de.md)<br>
[WebDAV >](../../manual_admin/administration/WebDAV.de.md)

[Zum Seitenanfang ^](#webdav)
