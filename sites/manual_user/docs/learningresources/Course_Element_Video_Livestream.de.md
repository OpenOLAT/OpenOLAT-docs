# Kursbaustein "Video-Livestream" {: #livestream}

## Steckbrief

Name | Video-Livestream
---------|----------
Icon | :o_icon_o_livestream_icon:
Verfügbar seit | Release 14.0 (OO-4043)
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Anzeige eines Video-Livestreams (von Systemadministrator:innen eingerichtet)
Bewertbar | nein
Spezialität / Hinweis |


Mit dem Kursbaustein "Video-Livestream" übertragen Sie eine Veranstaltung live in Ihren Kurs, etwa eine Vorlesung aus dem Hörsaal. Der Player erscheint zur geplanten Zeit von selbst. Mit der Vorlaufzeit steht er schon einige Minuten vor dem Beginn bereit, mit der Nachlaufzeit bleibt er nach dem Ende noch sichtbar. Unter dem Player stehen Titel, Datum und Uhrzeit des Termins und die Liste "Anstehende Livestreams".

![Während der Sendezeit steht der Player bereit, darunter Titel, Datum und Uhrzeit des Termins sowie die nächsten Livestreams](assets/course_element_video_livestream_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Video-Livestream aus Sicht der Teilnehmenden · 2026.12.24" }

Wann der Player erscheint, bestimmen die Termine im Kurskalender, siehe [Livestreams als Termine im Kalender](#events).

**Anwendungsbeispiele:**

* Regelmässige Beobachtung von Wetter-Webcams mit einem Auswertungsauftrag im folgenden Kursbaustein (zum Beispiel im Kursbaustein "Checkliste")
* Regelmässige Tierbeobachtung per Webcam mit einem Protokollauftrag (zum Beispiel im Kursbaustein "Dokument")
* Übertragung einer Vorlesung mit zwei Live-Kameras (erste Kamera auf die vortragende Person, zweite Kamera auf die Präsentation)

## Vorbereitung durch Systemadministrator:innen

Systemadministrator:innen finden die Konfiguration in der System-Administration unter: `Administration > Module > Livestream`.<br>
Dort aktivieren sie den Kursbaustein. Für zwei gleichzeitige Livestreams schalten sie zusätzlich die Option "Multistream" ein und legen das Zeichen fest, das die beiden Adressen eines Termins trennt. Unter Initialwerte hinterlegen sie die Vor- und Nachlaufzeit in Minuten, das Bearbeitungsrecht für Betreuer:innen sowie den anzuzeigenden Stream als Vorgabe für neue Kursbausteine.

![Einstellungen des Kursbausteins Video-Livestream mit Initialwerten für Vor- und Nachlaufzeit und der Auswahl des Streams](assets/course_element_livestream_admin_settings_v2_de.png){ class="shadow lightbox" title="Seite Livestream im Menü Module · 2026.11.03" }

Über den Einstellungen stehen drei Schaltflächen nebeneinander, die Segmente "Einstellungen", "URL Vorlagen" und "Paella player". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Die Segmente "URL Vorlagen" und "Paella player" beschreibt das Administrationshandbuch unter [Modul Livestream](../../manual_admin/administration/Modules_Livestream.de.md#livestream).


## Tab "Konfiguration"

Wie lange vor und nach einem Termin der Livestream sichtbar ist und wer die Termine pflegt, legen Sie als Autor:in im Kurseditor fest. Nach dem Einfügen des Kursbausteins öffnen Sie dafür den Tab "Konfiguration":<br>
`Kurs > Administration > Kurseditor > Kursbaustein wählen > Tab "Konfiguration"`

Füllen Sie "Vorlaufzeit (in Minuten)" und "Nachlaufzeit (in Minuten)" aus, beide sind Pflichtfelder. Mit "Betreuer:in darf Termine bearbeiten" erlauben Sie Betreuer:innen, die Termine zu bearbeiten. Mit Multistream überträgt ein Termin zwei Streams, etwa die vortragende Person und die Präsentation. Haben Systemadministrator:innen Multistream eingeschaltet, wählen Sie unter "Stream", ob der Player beide nebeneinander zeigt oder nur einen. Klicken Sie zum Schluss auf "Speichern".

![Vorlaufzeit und Nachlaufzeit bestimmen, wie lange vor und nach dem Termin der Livestream sichtbar ist; darunter das Recht für Betreuer:innen und die Auswahl des Streams](assets/course_element_video_livestream_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Video-Livestream, Tab Konfiguration · 2026.12.24" }

## Livestreams als Termine im Kalender {: #events}

Einen Livestream planen Sie wie einen Termin: mit Beginn, Ende und der Adresse des Streams. Zur geplanten Zeit zeigt der Kursbaustein den Stream von selbst. Der Kursbaustein liest die Termine aus dem Kurskalender und aus den Kalendern der Gruppen, die mit dem Kurs verbunden sind. Er berücksichtigt nur Termine, bei denen das Feld "URL Live Stream" ausgefüllt ist. Welche Termine eine Person sieht, richtet sich nach der [Sichtbarkeit](../personal_menu/Calendar.de.md#visibility) des Termins.

Die Termine erfassen Sie im Kursbaustein selbst. Öffnen Sie ihn dafür im Kurs, nicht im Kurseditor, und klicken Sie oben auf das Segment "Termine bearbeiten", eine der Schaltflächen über dem Inhalt. Es zeigt den Kalender mit allen Terminen. Im Termin tragen Sie Titel, Beginn und Ende ein und im Feld "URL Live Stream" die Adresse des Streams. Die Adresse führt direkt zum Videostream und endet auf ".m3u8" oder ".mp4". Die Adresse einer Webseite, auf der ein Livestream läuft, etwa bei YouTube, spielt der Player nicht ab. Das Feld "URL Live Stream" erscheint nur hier im Kursbaustein, nicht im Kurskalender. Ist Multistream eingeschaltet, tragen Sie zwei Adressen ein, getrennt durch das "URL Trennzeichen". Vorgegeben ist ein Komma, Systemadministrator:innen können ein anderes Zeichen festlegen.

Wer das Segment "Termine bearbeiten" sieht, hängt von der Rolle ab:

* **Besitzer:innen** des Kurses sehen es immer.
* **Betreuer:innen** sehen es, wenn im Tab "Konfiguration" die Option "Betreuer:in darf Termine bearbeiten" eingeschaltet ist. Termine des Kurskalenders bearbeiten sie dort, wenn zusätzlich in den Kurseinstellungen im Tab "Toolbar" die Option ["Betreuer:innen dürfen den Kalender bearbeiten"](Course_Settings_Toolbar.de.md#calendar) eingeschaltet ist. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9968)" }](https://track.frentix.com/issue/OO-9968)

Sind in der System-Administration unter `Administration > Module > Livestream > Segment "URL Vorlagen"` Vorlagen hinterlegt, wählen Sie unter "URL Live Stream" eine Vorlage aus der Liste, statt die Adresse einzutippen. Mit dem Häkchen "Manuell" bei "Live Stream Auswahl" tragen Sie die Adresse wieder selbst ein. Ändert sich die Adresse einer Vorlage, zeigt der Kursbaustein bei laufenden Livestreams die neue Adresse [:octicons-tag-16:{ title="ab Release 15.3 (OO-5163)" }](https://track.frentix.com/issue/OO-5163){:target="_blank"}.

## Ansicht für Teilnehmende {: #view}

Öffnen Teilnehmende den Kursbaustein, sehen sie direkt den laufenden Livestream. Er erscheint schon während der Vorlaufzeit vor dem Beginn und bleibt bis zum Ablauf der Nachlaufzeit sichtbar. Läuft kein Termin, erscheint die Meldung "Aktuell wird kein Livestream ausgestrahlt." Darunter listet "Anstehende Livestreams" die nächsten Termine mit Titel, Beginn, Ende, Ort und Beschreibung. Die Ansicht aktualisiert sich alle 10 Sekunden von selbst.

Besitzer:innen und Betreuer:innen finden dieselbe Ansicht im Segment "Live Streams". Daneben stehen das Segment ["Termine bearbeiten"](#events), sofern die Person Termine bearbeiten darf, und das Segment "Statistik". Die Statistik listet unter "Ausgestrahlte Livestreams" die laufenden und vergangenen Termine mit der Zahl der Zuschauer.

## Weiterführende Informationen {: #further_information}

[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "Opencast" >](Course_Element_Opencast.de.md)<br>
[Kursbaustein "Kalender" >](Course_Element_Calendar.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../personal_menu/Calendar.de.md)<br>
[Modul Livestream >](../../manual_admin/administration/Modules_Livestream.de.md)

[Zum Seitenanfang ^](#livestream)

