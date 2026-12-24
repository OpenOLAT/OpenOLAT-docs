# Modul Livestream {: #livestream}

## Steckbrief

Name | Livestream
---------|----------
Verfügbar seit | Release 14.0 (OO-4043)
Voreinstellung | ausgeschaltet
Steuert | Den [Kursbaustein "Video-Livestream"](../../manual_user/learningresources/Course_Element_Video_Livestream.de.md)

## Wozu dient das Modul "Livestream"? {: #purpose}

Wollen Autor:innen Veranstaltungen live in einen Kurs übertragen, machen Sie hier den Kursbaustein "Video-Livestream" verfügbar und richten den Player ein, der die Streams abspielt. Systemadministrator:innen finden die Einstellungen in der System-Administration unter:<br>
`Administration > Module > Livestream`

Über der Ansicht stehen drei Schaltflächen nebeneinander, die Segmente "Einstellungen", "URL Vorlagen" und "Paella player". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## Einstellungen {: #livestream_settings}

Im Segment "Einstellungen" schalten Sie den Kursbaustein und die Option "Multistream" (zwei Streams je Termin) ein und legen unter "Initialwerte" die Vorgaben für neue Kursbausteine fest. Die Einstellungen im Einzelnen beschreibt die Seite [Kursbaustein "Video-Livestream"](../../manual_user/learningresources/Course_Element_Video_Livestream.de.md).

## URL Vorlagen [:octicons-tag-16:{ title="ab Release 15.3 (OO-5163)" }](https://track.frentix.com/issue/OO-5163){:target="_blank"} {: #livestream_url_templates}

Läuft ein Livestream immer unter derselben Adresse, etwa aus einem Hörsaal, hinterlegen Sie die Adresse hier als Vorlage. Wer im Kursbaustein einen Termin erfasst, wählt die Vorlage dann nach ihrem Namen aus und muss die Adresse nicht kennen.

Mit "URL Vorlage erstellen" legen Sie eine Vorlage an. "Name" ist der Eintrag in der Auswahlliste des Termins, "URL 1" und "URL 2" sind die Adressen der beiden Streams. Mindestens eine der beiden URLs ist nötig. Mit "Bearbeiten" und "Löschen" in der Tabelle ändern oder entfernen Sie eine Vorlage.

Ändern Sie die Adresse einer Vorlage, zeigen laufende Livestreams die neue Adresse auch bei Terminen, die schon mit dieser Vorlage erfasst sind. Löschen Sie eine Vorlage, behalten die Termine die zuletzt gespeicherte Adresse. Die Auswahl der Vorlagen erscheint im Termin nur, wenn mindestens eine Vorlage besteht.

## Paella player [:octicons-tag-16:{ title="ab Release 15.5 (OO-5786)" }](https://track.frentix.com/issue/OO-5786){:target="_blank"} {: #livestream_paella}

OpenOlat spielt die Livestreams im Paella Player ab. Im Feld "Player config (JSON)" passen Sie die Konfiguration des Players an, zum Beispiel das Layout und die Plugins. Die Variable `$profilePlayerPluginConfig` setzt die Auswahl unter "Stream" aus dem Kursbaustein in die Konfiguration ein: "Beide Streams anzeigen", "Stream 1 anzeigen" oder "Stream 2 anzeigen". Eine Änderung gilt nach dem Speichern, ohne Neustart.

## Weiterführende Informationen {: #further_information}

[Kursbaustein "Video-Livestream" >](../../manual_user/learningresources/Course_Element_Video_Livestream.de.md)<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#livestream)
