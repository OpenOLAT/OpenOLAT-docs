# Modul Audio/Video-Aufnahme {: #module_audio_video_recording}

## Steckbrief

Name | Audio/Video-Aufnahme
---------|----------
Verfügbar seit | Release 17.1.2 (OO-6540)
Voreinstellung | Video-Aufnahme eingeschaltet, Audio-Aufnahme ausgeschaltet
Steuert | Das Aufnehmen von Video und Audio direkt im Browser, siehe [Video aufnehmen](../../manual_user/basic_concepts/Video_Recording.de.md)

## Wozu dient das Modul "Audio/Video-Aufnahme"? {: #purpose}

Hier schalten Systemadministrator:innen die Audio- und Videoaufnahmen ein oder aus, die Benutzer:innen in OpenOlat machen, etwa im Media Center oder in Aufgaben. Sie finden die Einstellungen in der System-Administration unter:<br>
`Administration > Module > Audio/Video-Aufnahme`

Über der Ansicht stehen zwei Schaltflächen nebeneinander, die Segmente "Aufnahme-Konfiguration" und "Konvertierungs-Aufträge". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter.

## Aufnahme-Konfiguration {: #recording_config}

Ist für die Konvertierung ein externer Dienst eingerichtet, konvertiert er die aufgenommenen Audio- und Videodaten automatisch im Hintergrund in ein Format, das mit den meisten Browsern kompatibel ist. Die Seite zeigt dann den Hinweis "Die aufgezeichneten Audio- und Videodaten werden automatisch im Hintergrund von einem externen Dienst in ein Format konvertiert, das mit den meisten Browsern kompatibel ist.", und "Video-Konvertierungs-Modus" und "Audio-Konvertierungs-Modus" lassen sich nicht ändern. Sonst wählen Sie den Modus selbst, wie unten beschrieben.

### Video-Aufnahme einschalten {: #enable_video}

Ist "Video-Aufnahme einschalten" eingeschaltet, können Benutzer:innen an vielen Stellen, an denen Videos verwendet werden, ihre eigenen Videos aufnehmen, zum Beispiel in Aufgaben oder Gruppenaufgaben.

### Audio-Aufnahme einschalten {: #enable_audio}

Ist "Audio-Aufnahme einschalten" eingeschaltet, können Benutzer:innen an vielen Stellen, an denen Audio verwendet wird, ihr eigenes Audio aufnehmen, zum Beispiel in Aufgaben oder Gruppenaufgaben.

### Video-Konvertierungs-Modus [:octicons-tag-16:{ title="ab Release 20.2.2 (OO-9141)" }](https://track.frentix.com/issue/OO-9141){:target="_blank"} {: #video_conversion_mode}

In Webbrowsern aufgenommene Videodateien liegen oft nicht in einem Format vor, das andere Browser abspielen. OpenOlat konvertiert sie deshalb in ein Format, das in allen Browsern funktioniert: MP4 mit dem Codec H.264 für Video und dem Codec AAC für Audio. Im Feld "Video-Konvertierungs-Modus" wählen Sie, wie das geschieht:

- "Abgeschaltet": OpenOlat konvertiert die Videoaufnahmen nicht.
- "Lokal": OpenOlat konvertiert mit dem Tool HandBrakeCLI direkt auf dem Server, auf dem OpenOlat läuft. Das Feld "HandBrakeCLI" zeigt den Pfad zum Tool. Lässt sich HandBrakeCLI nicht aufrufen, meldet OpenOlat "Die lokale Video-Konvertierung ist nicht möglich." Wie Sie HandBrakeCLI installieren, beschreibt die Seite [HandBrakeCLI](../installation/handBrakeCli.md).
- "Service": Ein Konvertierungsdienst übernimmt die Konvertierung. Seine Adresse tragen Sie im Pflichtfeld "Video Conversion Service URL" ein.

### Audio-Konvertierungs-Modus [:octicons-tag-16:{ title="ab Release 20.2.2 (OO-9141)" }](https://track.frentix.com/issue/OO-9141){:target="_blank"} {: #audio_conversion_mode}

In Webbrowsern aufgenommene Audiodateien liegen oft nicht in einem Format vor, das andere Browser abspielen. OpenOlat konvertiert sie deshalb in das Format m4a mit dem Codec AAC, das in allen Browsern funktioniert. Im Feld "Audio-Konvertierungs-Modus" wählen Sie, wie das geschieht:

- "Abgeschaltet": OpenOlat konvertiert die Audioaufnahmen nicht.
- "Lokal": OpenOlat konvertiert mit dem Tool ffmpeg direkt auf dem Server, auf dem OpenOlat läuft. Das Feld "ffmpeg" zeigt den Pfad zum Tool. Lässt sich ffmpeg nicht aufrufen, meldet OpenOlat "Die lokale Audio-Konvertierung ist nicht möglich." Wie Sie ffmpeg installieren, beschreibt die Seite [ffmpeg](../installation/ffmpeg.md).
- "Service": Ein Konvertierungsdienst übernimmt die Konvertierung. Seine Adresse tragen Sie im Pflichtfeld "Audio Conversion Service URL" ein.

## Konvertierungs-Aufträge {: #conversion_jobs}

Dieses Segment enthält Audio- und Videodateien, die auf eine Konvertierung warten oder deren Konvertierung fehlgeschlagen ist.

## Weiterführende Informationen {: #further_information}

[Video aufnehmen >](../../manual_user/basic_concepts/Video_Recording.de.md)<br>
[HandBrakeCLI >](../installation/handBrakeCli.md)<br>
[ffmpeg >](../installation/ffmpeg.md)<br>
[Modul Video >](Modules_Video.de.md)

[Zum Seitenanfang ^](#module_audio_video_recording)
