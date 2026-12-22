# Modul Räume {: #module_rooms}

## Steckbrief

Name | Räume
---------|----------
Verfügbar seit | Release 21.0 (OO-9460)
Voreinstellung | ausgeschaltet
Steuert | Gebäude, Räume und Raumbuchungen an Terminen im Course Planner: [Course Planner: Räume](../../manual_user/area_modules/Course_Planner_Rooms.de.md)
Spezialität / Hinweis | Auf Instanzen, die frentix betreibt, kann die Voreinstellung abweichen.

## Wozu dient das Modul "Räume"? {: #purpose}

Mit dem Modul "Räume" verwalten Sie physische Räume in Gebäuden zentral in OpenOlat und buchen sie für Termine im Course Planner. Standort, Kapazität und Belegung eines Raums sind so an einer Stelle gepflegt und stehen für die Terminplanung zur Verfügung.

## Modul aktivieren {: #activation}

Systemadministrator:innen schalten das Modul in der System-Administration ein:<br>
`Administration > Module > Räume > Einstellungen`

Mit dem Schalter Modul "Räume" schalten Sie das Modul ein. Danach erscheinen die Tabs "Raumplanung", "Räume" und "Gebäude" sowie im Course Planner in der Gruppe "Steuerung" der schreibgeschützte Bereich "Räume".

!!! info "Termine ohne Räume"
    Ist das Modul ausgeschaltet, sind diese Ansichten ausgeblendet und an Terminen lassen sich keine Räume buchen.

### Modulabhängigkeiten [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9641)" }](https://track.frentix.com/issue/OO-9641){:target="_blank"} {: #module_dependencies}

Der Abschnitt "Modulabhängigkeiten" zeigt den Zustand der beiden Module, die Raumbuchungen brauchen: "Course Planner" und "Termine und Absenzen". Räume werden an Terminen im Course Planner gebucht, und diese Termine stellt das Modul "Termine und Absenzen" bereit. Die Raumauswahl erscheint nur an Terminen, die zu einer Durchführung oder einem Element im Course Planner gehören. Je Modul steht dort "Aktiviert" oder "Deaktiviert". Beim Course Planner steht zusätzlich, welche Rollen den Bereich "Course Planner" in der Hauptnavigation erreichen, zum Beispiel "Kursplaner:innen, Produkt- und Elementbesitzer:innen, Zertifikatsprogrammbesitzer:innen". Diese Rollen legen Sie fest unter: [Customizing: Bereiche >](Customizing_Sites.de.md#sites)

Ist eines der beiden Module deaktiviert, entstehen dort keine Raumbuchungen. Gebäude und Räume lassen sich weiter pflegen, die Raumplanung führt dann aber keine Buchungen aus diesem Modul.


## Gebäude [:octicons-tag-16:{ title="ab Release 21.0 (OO-9522)" }](https://track.frentix.com/issue/OO-9522){:target="_blank"} {: #buildings}

Die Gebäude verwalten Sie in der System-Administration unter:<br>
`Administration > Module > Räume > Gebäude`

Jeder Raum gehört zu einem Gebäude. Im Tab "Gebäude" legen Sie die Gebäude Ihrer Organisation an und pflegen deren Stammdaten.

Ein Gebäude hat den Status "Aktiv", "Inaktiv" oder "Gelöscht". Wird ein Gebäude deaktiviert, werden auch alle seine Räume inaktiv. Löschen ist nur bei einem inaktiven Gebäude möglich und entfernt auch dessen Räume. Solange für Räume des Gebäudes noch aktive Buchungen bestehen, ist das Löschen nicht möglich. Mit den vordefinierten Filtern "Alle", "Relevant" (nur aktive Gebäude) und "Gelöscht" steuern Sie, welche Gebäude die Liste zeigt.

Der Button "Erstellen" öffnet den Dialog "Gebäude erstellen" mit den folgenden Angaben:

#### Kennzeichen (Pflichtfeld) {: #building_identifier }

Ein Kürzel oder eine Hausnummer für das Gebäude. Das Kennzeichen wird überall dort angezeigt, wo auf das Gebäude verwiesen wird.

#### Beschreibung {: #building_description }

Ein optionaler Name wie "Hauptgebäude". Ist eine Beschreibung gesetzt, erscheint sie zusätzlich zum Kennzeichen.

#### Farbe {: #building_color }

Eine Farbe zur schnellen Wiedererkennung des Gebäudes in Listen und im Kalender. Welche Farben zur Wahl stehen, zeigt [Barrierefreiheit: Farben](../../manual_user/basic_concepts/Accessibility_Colors.de.md#color_chooser).

#### Organisationseinschränkung {: #building_org_restriction }

Standardmässig steht ein Gebäude der ganzen Organisation zur Verfügung. Ist der Schalter aktiviert, wählen Sie unter "Administrative Freigabe" die Organisationen aus, für die das Gebäude nutzbar sein soll.

#### Standort {: #building_location }

Unter "Adresse" erfassen Sie die Anschrift. "Auf Karte finden" setzt die Position auf der Karte. Über die Karte öffnen Sie den Standort direkt in Apple Maps oder Google Maps.

#### Info-URL und Weitere Informationen {: #building_info }

Optionale Zusatzangaben, etwa ein Link mit weiteren Angaben zum Gebäude oder ein Hinweis wie "Schlüssel beim Empfang beziehen".


## Räume [:octicons-tag-16:{ title="ab Release 21.0 (OO-9524)" }](https://track.frentix.com/issue/OO-9524){:target="_blank"} {: #rooms}

Die Räume verwalten Sie in der System-Administration unter:<br>
`Administration > Module > Räume > Räume`

Im Tab "Räume" legen Sie die einzelnen Räume an und ordnen sie einem Gebäude zu.

In der Raumliste sehen Sie zu jedem Raum unter anderem den "Nächsten Termin" und die "Belegung" (Auslastung des laufenden Monats). Ein Symbol öffnet den "Kalender" des Raums mit seiner Belegung, über "Details" rufen Sie die Vorschau des Raums mit Standort und Karte auf. Neben der Tabellen- steht auch eine Kalenderansicht zur Verfügung.

Ein Klick auf einen Kalendereintrag öffnet das Fenster "Buchung" mit den Angaben zur Raumbuchung. Es steht in jeder Kalenderansicht der Raumplanung und der Raumliste zur Verfügung, hier wie im Course Planner, auch im Kalender einer einzelnen Raumzeile. [:octicons-tag-16:{ title="ab Release 21.0.3 (OO-9715)" }](https://track.frentix.com/issue/OO-9715){:target="_blank"} Was im Fenster steht, beschreibt der Abschnitt [Buchung im Kalender ansehen >](../../manual_user/area_modules/Course_Planner_Rooms.de.md#booking_callout).

Wie beim Gebäude hat ein Raum den Status "Aktiv", "Inaktiv" oder "Gelöscht". Ein inaktiver Raum kann nicht mehr gebucht werden; bereits vorgenommene Buchungen behalten ihre Gültigkeit. Ein Raum lässt sich nicht löschen, solange für ihn aktive Buchungen bestehen.

Der Button "Erstellen" öffnet den Dialog "Raum erstellen". Er bietet unter anderem folgende Felder:

#### Kennzeichen (Pflichtfeld) {: #room_identifier }

Die Angabe, mit der Sie den Raum erkennen, zum Beispiel die Raumnummer.

#### Beschreibung {: #room_description }

Ein optionaler Name des Raums, etwa "Aula".

#### Plätze (Pflichtfeld) {: #room_seats }

Die Anzahl Sitzplätze. Der Wert muss grösser als 0 sein und dient dazu, bei einer Buchung zu wenig Kapazität zu erkennen.

#### Gebäude (Pflichtfeld) {: #room_building }

Das Gebäude, zu dem der Raum gehört. Zur Auswahl stehen die aktiven Gebäude.

#### Weitere Informationen {: #room_notes }

Allgemeine Zusatzangaben zum Raum.

#### Administrative Informationen {: #room_admin_info }

Angaben, die nur für Personen mit einer administrativen Rolle sichtbar sind, zum Beispiel Hinweise zur Ausstattung.


## Raumplanung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9525)" }](https://track.frentix.com/issue/OO-9525){:target="_blank"} {: #room_scheduling}

Die Raumplanung finden Sie in der System-Administration unter:<br>
`Administration > Module > Räume > Raumplanung`

Der Tab "Raumplanung" bündelt alle Raumbuchungen als Übersicht. Filter sowie eine Kalenderansicht stehen zur Verfügung.

Dieselbe Ansicht erreichen Kursplaner:innen und Administrator:innen im Course Planner über den Button "Räume" in der Gruppe "Steuerung":<br>
`Course Planner > Räume`<br>
Sie unterscheidet sich nur durch den Hinweis "Hier können Sie alle Raumbuchungen einsehen.", der allein in der System-Administration über der Tabelle steht. Die Warnungen, die Filter, die aufklappbare Detailansicht einer Buchung und das Fenster "Buchung" in der Kalenderansicht sind dort beschrieben: [Raumplanung im Course Planner: Details >](../../manual_user/area_modules/Course_Planner_Rooms.de.md#room_scheduling)


---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: Räume >](../../manual_user/area_modules/Course_Planner_Rooms.de.md)<br>
[Barrierefreiheit: Farben >](../../manual_user/basic_concepts/Accessibility_Colors.de.md)<br>
[Customizing: Bereiche >](Customizing_Sites.de.md)

**Weiterführend**<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Bereiche und Module >](../../manual_user/area_modules/index.de.md)

[Zum Seitenanfang ^](#module_rooms)
