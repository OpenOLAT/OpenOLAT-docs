# Videos im Kursbaustein "HTML-Seite" {: #video_html_page}

![Symbol Video hinzufügen / editieren](assets/add_video.png)

Videos, die in den Kursbaustein "HTML-Seite" eingebunden werden, sind direkt eingebundene Videos.<br> (Siehe [Übersicht zu Videos](Video/index.de.md))

Es können in die OpenOlat-Datenbank hochgeladene Videos sein oder Links, z.B. auf YouTube-Videos.<br>
(Bei Videos in HTML-Seiten handelt es sich also nicht um Video-Lernressourcen, d.h. sie sind ohne Annotationen, Quiz, usw.)

Die direkt eingebundenen Videos im Kursbaustein "HTML-Seite" sind im Ablageordner des Kurses abgelegt. Von dort werden sie in den Kursbaustein verlinkt. So eingebettete Videos stehen nur im jeweiligen Kurs zur Verfügung.


## Anzeige der Videos in einer HTML-Seite

Für die Anzeige greift das Tool auf den in OpenOlat integrierten Mediaplayer zurück, was einige Vorteile hat.

1. Der Player erkennt das Format selbst, solange die Video- und Audio-Daten richtig codiert sind.
2. Der Player erkennt, ob Benutzer:innen mit einem HTML5-fähigen und Codec-kompatiblen Mobile-Browser auf das Video zugreifen. In dem Fall werden die Filme mit einem HTML5-Tag versehen und können problemlos auch auf iPad o.ä. angezeigt werden.

OpenOlat unterstützt neben mp4 auch HTML5-Videos, welche in einer HTML-Seite mit externen Werkzeugen eingebunden wurden. In diesem Fall müssen Sie als Autor:in selbst dafür sorgen, dass in den HTML-Tags verschiedene alternative Videoformate angegeben wurden (z.B. m4v und ogg) und dass diese allenfalls auch in unterschiedlichen Auflösungen in OpenOlat abgelegt werden.

OpenOlat unterstützt in diesem Fall das Pseudo-Streaming mittels Progressive Download bzw. Range-Requests.

### Freigegebene Medien-Server [:octicons-tag-16:{ title="ab Release 19.1 (OO-7955)" }](https://track.frentix.com/issue/OO-7955) {: #media_server}

Welche externen Videoplattformen OpenOlat per Link einbetten darf, legen Systemadministrator:innen in der System-Administration fest: `Administration > Login > Sicherheit > Segment "Medien-Server"`. Ein Video von einer nicht freigegebenen Domäne wird in der HTML-Seite nicht abgespielt. An seiner Stelle erscheint die Meldung "Die Medienressource stammt aus einer eingeschränkten Domäne." Details finden Sie im Administrationshandbuch unter [Sicherheit](../../manual_admin/administration/Login_Security.de.md#tab_mediaserver).


## Video hinzufügen / editieren

Im Kursbaustein "HTML-Seite" steht Ihnen ein HTML-Editor zur Verfügung, über den Sie auch Videos in eine HTML-Seite einbinden können. Ist dem Kursbaustein eine Seite zugewiesen, öffnen Sie den Editor im Kurseditor mit dem Button "Seite bearbeiten":<br>
`Kurs > Administration > Kurseditor > Kursbaustein "HTML-Seite" > Tab "Seiteninhalt" > Seite bearbeiten`

Wie Sie dem Kursbaustein eine Seite zuweisen, beschreibt die Seite [Kursbaustein "HTML-Seite"](../learningresources/Course_Element_HTML_Page.de.md#tab_page_content).

Im Editor finden Sie in der Werkzeugleiste den Button "Video hinzufügen / editieren". Der Button ist ein Symbol, dessen Namen Sie sehen, wenn Sie mit der Maus darauf zeigen.

![Button Video hinzufügen / editieren als erstes Symbol der zweiten Zeile in der Werkzeugleiste: Hier fügen Sie ein Video in die HTML-Seite ein](assets/video_in_html_pages_button_v1_de.png){ class="shadow lightbox" title="HTML-Editor im Kursbaustein HTML-Seite · 2026.12.23" }

Der Button öffnet den Dialog "Video hinzufügen / editieren" (bis 21.2.1: "Movies"). Im Tab "Allgemein" wählen Sie unter "Typ" die Art der Einbindung. Unter "Adresse" geben Sie den Link zum Video ein oder laden über das Symbol rechts vom Feld eine Datei hoch. Unter "Grösse" legen Sie Breite und Höhe des Players in Pixeln fest. Mit "Speichern" fügen Sie das Video in die Seite ein. Danach speichern Sie die HTML-Seite im Editor mit "Speichern" oder "Speichern und schliessen". Einen ausgefüllten Dialog zeigt der Abschnitt [YouTube](#youtube).

Um ein eingefügtes Video zu ändern, klicken Sie es im Editor an und danach den Button "Video hinzufügen / editieren". Der Dialog öffnet sich mit den Angaben dieses Videos.

Mit der Tastatur erreichen Sie den Button so: Steht der Cursor im Text des Editors, gelangen Sie mit Alt+F10 in die Werkzeugleiste, auf dem Mac mit Option+F10. Mit der Tab-Taste springen Sie von Gruppe zu Gruppe, mit den Pfeiltasten von Button zu Button. Der Button "Video hinzufügen / editieren" steht als erster in der Gruppe mit den Buttons zum Einfügen, etwa von Bildern und Links. Ein Screenreader sagt seinen Namen an. Wie Sie den Editor mit der Tastatur bedienen, beschreibt [Barrierefreiheit: Grundsätze](Accessibility_Principals.de.md#tab_order).

!!! tip "Tipp"

    Unter "Vorschau" laden Sie im selben Tab ein Bild hoch, das vor dem Start des Videos in der Seite erscheint.


### Empfohlenes Format

In der Praxis hat sich der mp4 (oder MPEG-4) Container mit dem H.264 Video-Codec für Video und dem mp3 Audio-Codec für Audio etabliert. Aktuelle Versionen von Firefox, Chrome und Safari können solche Videos abspielen.

Die folgenden Optionen stehen Ihnen zur Verfügung:

![Auswahlliste Typ mit den sieben Einträgen Video, Musik, YouTube, Vimeo, Nanoo.tv, http (pseudo) Streamingserver und rtmp Streamingserver](assets/Video_Audio_Typen_DE.png){ class="shadow lightbox" title="Feld Typ im Dialog Video hinzufügen / editieren" }

| Option | Beschreibung |
|---|---|
| Video | Einbindung eines Videos mit spezifischer Codierung. |
| Musik | Einbindung einer Audio-Datei ohne Video. |
| YouTube / Vimeo / Nanoo.tv | Einbindung eines YouTube-, Vimeo- oder Nanoo.tv-Videos. |
| http | Streaming mit Flash-Datei von einem Webserver. |
| rtmp | Streaming mit Flash-Datei von einem speziellen Streaming-Server. |

### Video (.FLV, .F4V, .MP4 und .M4V - h264 kodiert, .AAC sowie .M4A)

Diese Einstellung eignet sich für die Integration von Videos auf OpenOlat am besten. Als Container-Formate, d.h. die Formate, die hochgeladen werden können, eignen sich die folgenden Kennzeichnungen:

| Format Container | Bezeichnung des Containers | Beschreibung |
|---|---|---|
| .FLV | Flash Container | Flash-Videos mit Video und Audio, von Adobe definiert (Achtung: Flash Player muss aktiviert sein) |
| .F4V | | Kein Container, sondern reines Video-Format ohne Audio, von Adobe definiert |
| .MP4 | MPEG-4 | MP4 Video- und Audioformat, von MPEG-Verbund definiert, verschiedene Codecs |
| .M4V | MPEG-4 | MP4 Videoformat mit H.264 Videocodec und MP3 oder AAC Audiocodec; Format für iTunes |

In das Adressfeld können Sie entweder den Link auf das Video direkt eingeben oder die Datei entsprechend hochladen.

!!! tip "Tipp"

    Um optimale Kompatibilität sicherzustellen, sollte ein MPEG-4 Container mit H.264 Kodierung für Video und AAC oder MP3 Kodierung für Audio verwendet werden.

    Als Dateiendung stehen somit .mp4 oder .m4v zur Verfügung, wobei .m4v nicht von allen Geräten abgespielt werden kann.

    Von Flash Filmen wird abgeraten, da diese auf vielen mobilen Geräten wie z.B. dem iPad grundsätzlich nicht abspielbar sind.


### Musik (.MP3)

Für eine reine Audio-Datei wählen Sie unter "Typ" die Option "Musik (.MP3)". Im Feld "Adresse" geben Sie den Link auf die Audio-Datei ein oder laden die Datei hoch. In der HTML-Seite erscheint dann nur eine schmale Steuerungsleiste zum Starten und Anhalten, mit Fortschrittsanzeige. Einen Vollbildmodus gibt es für Audio-Dateien nicht. MP3-Dateien spielen alle gängigen Browser ab.


### YouTube

Ein Video von YouTube binden Sie über seinen Link ein. Öffnen Sie im Editor den Dialog mit dem Button "Video hinzufügen / editieren", wählen Sie unter "Typ" die Option "YouTube" und geben Sie unter "Adresse" den Link zum Video ein.

![Typ YouTube und ein youtu.be-Link im Feld Adresse: Diese zwei Angaben genügen, um ein YouTube-Video einzubinden](assets/video_in_html_pages_youtube_v1_de.png){ class="shadow lightbox" title="Dialog Video hinzufügen / editieren · 2026.12.23" }

Den Link zum Video finden Sie bei YouTube unter "Teilen".

![Kurzlink youtu.be, darunter die Option Start um für eine Startzeit](assets/youtube_share.png){ class="shadow lightbox" title="Tab Teilen eines YouTube-Videos" }

### Vimeo

Auch ein Video von Vimeo binden Sie über seinen Link ein. Wählen Sie im Dialog "Video hinzufügen / editieren" unter "Typ" die Option "Vimeo" und geben Sie unter "Adresse" den Link zum Video ein.

![Typ Vimeo und ein vimeo.com-Link im Feld Adresse: Diese zwei Angaben genügen, um ein Vimeo-Video einzubinden](assets/video_in_html_pages_vimeo_v1_de.png){ class="shadow lightbox" title="Dialog Video hinzufügen / editieren · 2026.12.23" }

Klicken Sie bei Vimeo auf "Share". Das Feld "Link" enthält den Link zum Video.

![Feld Link mit der Videoadresse, daneben Sozial, E-Mail hinzufügen und Einbetten](assets/vimeo_share_DE.png){ class="shadow lightbox" title="Vimeo-Dialog Dieses Video teilen" }

### Nanoo.tv [:octicons-tag-16:{ title="ab Release 12.5.5 (OO-3413)" }](https://track.frentix.com/issue/OO-3413)

Auch ein Video von der Plattform [Nanoo.tv](https://portal.nanoo.tv/) binden Sie über seinen Link ein. Wählen Sie im Dialog "Video hinzufügen / editieren" unter "Typ" die Option "Nanoo.tv" und geben Sie unter "Adresse" den Link zum Video ein. Für die Nutzung und Anzeige der Videos ist ein Nanoo.tv-Account notwendig.

![Typ Nanoo.tv und ein nanoo.tv-Link im Feld Adresse: Diese zwei Angaben genügen, um ein Nanoo.tv-Video einzubinden](assets/video_in_html_pages_nanoo_v1_de.png){ class="shadow lightbox" title="Tab Allgemein im Dialog Video hinzufügen / editieren · 2026.12.23" }

Soll das Video beim Öffnen der Seite von selbst starten, wählen Sie im Tab "Erweitert" die Option "Sofort starten". OpenOlat ruft das Video dann bei Nanoo.tv mit automatischem Start auf. Lassen Sie dafür das Feld "Vorschau" leer: Mit einem Vorschaubild startet das Video erst beim Klick auf die Abspieltaste. Der Buchstabe hinter `/link/` in der Adresse spielt dafür keine Rolle. Die übrigen Einstellungen "Startposition" und "Wiederholen" wirken bei Nanoo.tv nicht.

### http (pseudo) Streamingserver (nur .FLV)

Mit dieser Funktion können Flash-Filme im Format .flv integriert werden. Wenn die Filme am Ursprungsort richtig exportiert werden, enthalten sie eine Indexierung. Mit Hilfe dieses Inhaltsverzeichnisses kann man auch innerhalb des Films schnell an eine beliebige Stelle springen, der Film muss nicht erst komplett geladen werden. Es handelt sich dabei nicht um ein richtiges Streaming, bei diesem muss auch auf dem Server eine entsprechende Streaming-Software installiert sein.

In das Feld "Streamingserver" muss die Adresse des Servers eingegeben werden.

!!! warning "Achtung"

    Da mit dieser Variante der Einbettung die Inhalte nicht auf dem iPad und den meisten anderen mobilen Geräten angesehen werden können, wird dieses Vorgehen **nicht empfohlen**.

### rtmp Streamingserver

Mit dieser Funktion kann ein Flash Streaming-Server genutzt werden. Dabei wird ein spezielles Protokoll verwendet: RTMP - Real Time Messaging Protocol. Als Streaming-Server können verschiedene Produkte verwendet werden, z.B. das Akamai Netzwerk.

Dieses von Adobe entwickelte Protokoll ermöglicht die Übertragung des Videos vom Server zum Flash Player. Häufig kommt es bei dieser Variante aber zu Problemen mit Port-Einstellungen und Firewalls.

!!! warning "Achtung"

    Da mit dieser Variante der Einbettung die Inhalte nicht auf dem iPad und den meisten anderen mobilen Geräten angesehen werden können, wird dieses Vorgehen **nicht empfohlen**.

    Da Flash von den meisten Browsern nicht mehr oder nur sehr eingeschränkt unterstützt wird, sollte generell auf den Einsatz von flashbasierten Videos verzichtet werden.


## Weiterführende Informationen {: #further_information}

[Video: Übersicht >](Video/index.de.md)<br>
[Sicherheit >](../../manual_admin/administration/Login_Security.de.md)<br>
[Nanoo.tv >](https://portal.nanoo.tv/)<br>
[Kursbaustein "HTML-Seite" >](../learningresources/Course_Element_HTML_Page.de.md)<br>
[Barrierefreiheit: Grundsätze >](Accessibility_Principals.de.md)<br>
[Ablageordner >](../learningresources/Storage_folder.de.md)

[Zum Seitenanfang ^](#video_html_page)
