# Kursbaustein "vitero" {: #vitero}

## Steckbrief

Name | vitero
---------|----------
Icon | :o_icon_o_vitero_icon:
Verfügbar seit | Release 8.0
Funktionsgruppe | [Kommunikation und Kollaboration](Course_Elements/Communication_and_Collaboration/index.de.md)
Verwendungszweck | Integration der Webkonferenz-Software vitero
Bewertbar | nein
Spezialität / Hinweis | Kommerzielle Software, Lizenz und Serverhosting erforderlich



## Tool Spezifisches

Mit dem Kursbaustein "vitero" binden Sie das vitero System für Web Conferencing, E-Collaboration, Live-E-Learning und Language Learning in Ihren Kurs ein. vitero (virtual team room) stellt virtuelle Teamräume bereit, für die Sie im Kurs Termine anlegen. Welche Raumgrössen zur Wahl stehen, bestimmt die Lizenz des angebundenen vitero Servers.

Im virtuellen Sitzungsraum kommunizieren die Teilnehmenden über Textchat, Audio und Video und teilen Dokumente und den Desktop. Das vitero System eignet sich für virtuelle Teamsitzungen, aber auch zum Beispiel für Frontalvorlesungen. Besitzer:innen und Betreuer:innen des Kurses, die Sie in einen Termin eintragen, erhalten in vitero die Rolle "Gruppenleiter:in". Mehr zu den Funktionen des vitero Systems erfahren Sie auf der [Homepage der vitero GmbH](http://www.vitero.de/).

## Konfiguration im Kurseditor

Damit sich Teilnehmende aus dem Kurs online treffen, legen Sie als Kursbesitzer:in Termine an. Zu jedem Termin gehört ein Teamraum, der Online-Raum von vitero. Die Terminverwaltung dafür öffnen Sie im Kurseditor oder im Kurs selbst:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "vitero" > Tab "Konfiguration"`<br>
`Kurs > Kursbaustein "vitero" > Segment "Terminverwaltung"`

Die Terminverwaltung listet die Termine des Kursbausteins auf. Mit "Auslastung Teamräume" sehen Sie, welche Termine heute und morgen in den Teamräumen schon gebucht sind, mit Beginn, Ende und Raumgrösse. Mit "Termin anlegen" erstellen Sie einen neuen Termin.

![In der Terminverwaltung sind die Schaltflächen Termin anlegen und Auslastung Teamräume hervorgehoben, darüber die noch leere Terminliste](assets/course_element_vitero_config_v1_de.png){ class="shadow lightbox" title="Tab Konfiguration im Kurseditor · 2026.12.24" }

## Termin anlegen {: #konfiguration-im-kursrun-geschlossener-editor}

Tragen Sie unter "Titel" den Namen des Termins ein. Geben Sie unter "Beginn" und "Ende" das Start- und Enddatum des Termins ein und wählen Sie die "Raumgrösse". Unter "Zeitpuffer vor Terminbeginn" legen Sie fest, wie viele Minuten vor Beginn der Raum öffnet. Unter "Zeitpuffer nach Terminende" legen Sie fest, wie viele Minuten nach dem Ende vitero den Termin endgültig schliesst.

Mit der Option "Einschreibung durch Benutzer:innen" können sich alle Teilnehmenden mit Zugriff auf den Kursbaustein selbst eintragen, solange Plätze frei sind. Möchten Sie die Teilnehmenden als Besitzer:in selbst eintragen, lassen Sie die Option ausgeschaltet.

Mit der Option "Inspire" Client legen Sie fest, dass Teilnehmende den Teamraum mit "Inspire" betreten, einem Programm von vitero. Die Option erscheint, sobald sie in der System-Administration unter `Administration > Externe Werkzeuge > vitero` eingeschaltet ist.

Mit "OK" legen Sie den Termin an. Der Dialog trägt auch bei einem neuen Termin den Titel "Bearbeiten":

![Felder eines neuen Termins, darüber der Hinweis, dass sich die Angaben nach dem Speichern nicht mehr verändern lassen](assets/course_element_vitero_create_meeting_v1_de.png){ class="shadow lightbox" title="Dialog Bearbeiten im Kursbaustein vitero · 2026.11.03" }

!!! info "Wichtig"

    Für Teilnehmende sind Termine nur dann sichtbar, wenn sie in diesem Termin eingetragen sind oder der Termin die Option "Einschreibung durch Benutzer:innen" trägt.

!!! warning "Achtung"

    Prüfen Sie die Angaben vor dem Speichern. Wie der Hinweis "Die Angaben können nicht mehr verändert werden!" im Dialog sagt, lassen sie sich danach nicht mehr ändern. Nur die Option "Einschreibung durch Benutzer:innen" schalten Sie auch später noch ein oder aus.

## Weiterführende Informationen {: #further_information}

[Kommunikation und Kollaboration >](Course_Elements/Communication_and_Collaboration/index.de.md)<br>
[vitero GmbH](http://www.vitero.de/)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "BigBlueButton" >](bigbluebutton/index.de.md)<br>
[Externe Werkzeuge: vitero >](../../manual_admin/administration/External_Tools_vitero.de.md)

[Zum Seitenanfang ^](#vitero)

