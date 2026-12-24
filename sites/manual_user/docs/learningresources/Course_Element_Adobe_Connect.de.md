# Kursbaustein "Adobe Connect" {: #adobe_connect}


## Steckbrief

Name | Adobe Connect
---------|----------
Icon | :o_icon_o_vc_icon:
Verfügbar seit | Release 14.0 (OO-3888)
Funktionsgruppe | [Kommunikation und Kollaboration](Course_Elements/Communication_and_Collaboration/index.de.md)
Verwendungszweck | Integration der Webkonferenz-Software Adobe Connect
Bewertbar | nein
Spezialität / Hinweis | Adobe Connect ist eine kommerzielle Software. Um den Kursbaustein zu nutzen, ist eine separate Lizenz und ein Serverhosting erforderlich.



## Tool Spezifisches

Standardmässig sind Kursbesitzer:innen und Betreuer:innen Adobe Connect Verwalter:innen und Teilnehmende sind Connect Teilnehmende ohne weitere Rechte.

Im Connect Raum stehen diverse Elemente (Pods) zur Verfügung, die miteinander kombiniert und in "Layouts" organisiert werden können. So können u.a. Präsentationsdateien hochgeladen und auch ein Veranstaltungsmitschnitt aktiviert werden. Sowohl die hochgeladenen Präsentationsdateien als auch die Aufzeichnungen sind in OpenOlat für die Kursbesitzer:innen und Betreuer:innen sichtbar und können den Teilnehmenden alle oder teilweise zur Verfügung gestellt werden.

![Button "Meeting beitreten", darunter im Bereich Inhalt die Aufzeichnung und die Präsentationsdateien mit dem Button "Dateien bereitstellen"](assets/connect_aufzeichnung.png){ class="shadow lightbox" title="Meeting im Kursbaustein Adobe Connect" }

## Konfiguration im Kurseditor

Hier steht der Tab "Konfiguration" für weitere Einstellungen zur Verfügung:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Adobe Connect" > Tab "Konfiguration"`

## Konfiguration in der Kursansicht {: #konfiguration-im-kursrun-geschlossener-editor}

Nachdem Sie den Kursbaustein hinzugefügt haben, erstellen Sie als Kursbesitzer:in im Kurs bei geschlossenem Kurseditor ein Meeting. Öffnen Sie dazu den Kursbaustein: Über seiner Ansicht stehen zwei Schaltflächen nebeneinander, die Segmente "Meetings" und "Konfiguration". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Klicken Sie im Segment "Konfiguration" auf den Button "Meeting hinzufügen":<br>
`Kurs > Kursbaustein "Adobe Connect" > Segment "Konfiguration" > Button "Meeting hinzufügen"`

Anschliessend erscheint der folgende Dialog:

![Felder Name, Beschreibung, Vorlage, Typ "Dauernd", Beginn- und Enddatum mit Vorlauf- und Nachlaufzeit](assets/connect_meeting_hinzufuegen.jpg){ class="shadow lightbox" title="Dialog Meeting hinzufügen" }

Das Meeting erscheint unter dem eingetragenen Namen im Segment "Meetings". Die Beschreibung ist sichtbar, sobald jemand das Meeting auswählt.

Bietet Ihr Adobe-Connect-Server Vorlagen für Räume an, wählen Sie eine davon oder "Keine Vorlage". Legen Sie auch fest, ob das Meeting dauernd oder nur zu einem bestimmten Termin zur Verfügung steht. Damit Teilnehmende einem Meeting mit Termin schon vor dem Beginn beitreten können, tragen Sie eine Vorlaufzeit in Minuten ein. Bei Bedarf ergänzen Sie eine Nachlaufzeit.

Den Zugang zum Kursbaustein regeln Sie wie bei allen anderen Kursbausteinen im Kurseditor über die Tabs "Sichtbarkeit" und "Zugang".

Ein Kursbaustein "Adobe Connect" kann mehrere unterschiedlich konfigurierte Meetings enthalten. Ob alle Meetings in denselben oder in verschiedene Adobe Connect Räume führen, legen Systemadministrator:innen fest: `Administration > Externe Werkzeuge > Adobe Connect`.

Das Segment "Meetings" zeigt die eingerichteten Meetings in derselben Übersicht, die auch Betreuer:innen und Teilnehmende sehen. Anstehende und dauernde Meetings stehen in der Liste "Zukünftige Meetings", vergangene in der Liste "Alte Meetings".

![Listen Zukünftige Meetings und Alte Meetings mit Beginn- und Enddatum, in jeder Zeile der Link "Auswählen"](assets/connect_meetings.jpg){ class="shadow lightbox" title="Segment Meetings im Kursbaustein Adobe Connect" }

"Auswählen" öffnet das Meeting. Als Kursbesitzer:in oder Betreuer:in gelangen Sie von dort in das virtuelle Klassenzimmer mit allen Werkzeugen des Raums. Der Button heisst je nach Stand des Meetings "Meeting starten", "Meeting beitreten" oder "Zum Meeting Raum gehen". Teilnehmende melden sich beim ersten Aufruf mit "Anmelden" für das Meeting an, OpenOlat richtet dabei bei Bedarf ihr Konto auf dem Adobe-Connect-Server ein. Danach gelangen sie mit "Meeting beitreten" in das virtuelle Klassenzimmer.

!!! note "Link zu weiteren Infos"

    Adobe Connect Anbieter Webseite: <https://www.adobe.com/de/products/adobeconnect.html>

    Nutzt Ihre Hochschule für Adobe Connect den [DFN Server](https://www.conf.dfn.de/anleitungen-und-dokumentation/adobe-connect) des Deutschen Forschungsnetzes, finden Sie dort Anleitungen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kommunikation und Kollaboration >](Course_Elements/Communication_and_Collaboration/index.de.md)<br>
[Adobe Connect (Anbieter-Website)](https://www.adobe.com/de/products/adobeconnect.html)<br>
[DFN Server](https://www.conf.dfn.de/anleitungen-und-dokumentation/adobe-connect)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "GoToMeeting" >](Course_Element_GoToMeeting.de.md)<br>
[Virtuelle Klassenzimmer >](../basic_concepts/Virtual_classrooms.de.md)<br>
[Externe Werkzeuge: Adobe Connect >](../../manual_admin/administration/External_Tools_Adobe_Connect.de.md)

[Zum Seitenanfang ^](#adobe_connect)
