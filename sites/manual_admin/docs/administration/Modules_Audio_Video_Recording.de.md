# Modul Audio/Video-Aufnahme {: #module_audio_video_recording}

Hier schalten Systemadministrator:innen die Audio- und Videoaufnahmen ein oder aus, die an verschiedenen Stellen in OpenOlat möglich sind. Sie finden die Einstellungen in der System-Administration unter:<br>
`Administration > Module > Audio/Video-Aufnahme`

Ist für die Konvertierung ein externer Dienst eingerichtet, konvertiert er die aufgezeichneten Audio- und Videodaten automatisch im Hintergrund in ein Format, das mit den meisten Browsern kompatibel ist. Die Seite zeigt dann diesen Hinweis, und "Video-Konvertierungs-Modus" und "Audio-Konvertierungs-Modus" lassen sich nicht ändern. Sonst lässt sich die Konvertierung lokal auf dem Server einschalten, wie unten beschrieben.

## Aufnahmekonfigurationen {: #recording_config}

### Videoaufzeichnung aktivieren

Wenn Sie die Videoaufzeichnung aktivieren, können Benutzer:innen an vielen Stellen, an denen Videos verwendet werden, wie z. B. in Aufgaben oder Gruppenaufgaben, ihre eigenen Videos aufzeichnen.

### Audioaufzeichnung aktivieren

Wenn Sie die Audioaufzeichnung aktivieren, können Benutzer:innen an vielen Stellen, an denen Audio verwendet wird, wie z. B. in Aufgaben oder Gruppenaufgaben, ihr eigenes Audio aufzeichnen.

### Lokale Videokonvertierung aktivieren

In Webbrowsern aufgezeichnete Videodateien liegen oft nicht in einem Format vor, das in anderen Browsern verwendet werden kann. Dies erfordert die Konvertierung von Videos aus dem Originalformat in ein Format, das in allen Browsern funktioniert. MP4 mit dem Codec H.264 für Video und dem Codec AAC für Audio ist ein Format, das diese Anforderung erfüllt.

Es ist möglich, diese Konvertierung mit dem Tool **HandBrakeCLI** direkt auf dem Server durchzuführen, auf dem OpenOlat läuft. Sie können diese Option nur aktivieren, wenn HandBrakeCLI auf dem Server installiert und über den Standardpfad verfügbar ist.

Wie Sie HandBrakeCLI lokal installieren, erfahren Sie im Kapitel [HandBrakeCLI](../installation/handBrakeCli.md).

### Lokale Audiokonvertierung aktivieren

In Webbrowsern aufgezeichnete Audiodateien liegen oft nicht in einem Format vor, das in anderen Browsern verwendet werden kann. Dies erfordert die Konvertierung von Audiodateien aus dem Originalformat in ein Format, das in allen Browsern funktioniert. **m4a** mit dem Codec **aac** ist ein Format, das diese Anforderung erfüllt.

Es ist möglich, diese Konvertierung direkt auf dem Server, auf dem OpenOlat läuft, mit dem Tool **ffmpeg** durchzuführen. Sie können diese Option nur aktivieren, wenn ffmpeg auf dem Server installiert und über den Standardpfad verfügbar ist.

Wie Sie ffmpeg lokal installieren, erfahren Sie im Kapitel [ffmpeg](../installation/ffmpeg.md).

## Konvertierungs-Aufträge {: #conversion_jobs}

Dieser Bereich enthält Audio- und Videodateien, die auf eine Konvertierung warten oder die nicht erfolgreich konvertiert werden konnten.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[HandBrakeCLI >](../installation/handBrakeCli.md)<br>
[ffmpeg >](../installation/ffmpeg.md)

**Weiterführend**<br>
[Modul Video >](Modules_Video.de.md)<br>
[Video aufnehmen >](../../manual_user/basic_concepts/Video_Recording.de.md)

[Zum Seitenanfang ^](#module_audio_video_recording)
