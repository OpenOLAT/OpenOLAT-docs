# SCORM 1.2 {: #scorm_administration}

Ein SCORM-Paket, das Sie gekauft oder mit einem Autorenwerkzeug erstellt haben, bringen Sie als Lernressource "SCORM 1.2" nach OpenOlat. Sie importieren es einmal und binden es danach in Kurse ein. Dasselbe Paket läuft auch in anderen Lernplattformen, die SCORM 1.2 unterstützen.

## Steckbrief

Name | SCORM 1.2
---------|----------
Icon | :o_icon_o_FileResource-SCORMCP_icon:
Verfügbar seit | Release 7.1 oder früher
Zweck | Ein fertiges Lernpaket importieren und in mehreren Kursen nutzen
Im Kurs | Kursbaustein "SCORM 1.2"
Spezialität / Hinweis | Die Lernressource "CP-Lerninhalt" trägt dasselbe Symbol. Zeigen Sie im Autorenbereich mit der Maus auf das Symbol, nennt OpenOlat den Namen des Typs.

SCORM steht für "Sharable Content Object Reference Model", ein standardisiertes E-Learning-Format der ["Advanced Distributed Learning Initiative" (ADL)](http://www.adlnet.gov/). OpenOlat unterstützt die Version 1.2. Möchten Sie den Lerninhalt direkt in OpenOlat bearbeiten, nutzen Sie stattdessen einen [CP-Lerninhalt](CP_Administration/index.de.md).

Das Paket laden Sie als ZIP-Datei hoch: `Autorenbereich > Datei importieren`. In einen Kurs binden Sie es mit dem [Kursbaustein "SCORM 1.2"](Course_Element_SCORM_Learning_Content.de.md) ein. Den Inhalt eines SCORM-Pakets ändern Sie im Autorenwerkzeug, also ausserhalb von OpenOlat, und laden die neue Fassung mit [SCORM ersetzen](#replace_scorm) hoch.

[Zum Seitenanfang ^](#scorm_administration)

---


## Menü "Administration" {: #administration}

Im Menü "Administration" der Lernressource ersetzen Sie das SCORM-Paket durch eine neue Fassung und legen fest, wie OpenOlat es anzeigt und wer es verwenden darf. Das Menü sehen Besitzer:innen der Lernressource sowie Personen mit der [Organisationsrolle](../basic_concepts/Roles/index.de.md#org) Lernressourcenverwalter:in oder Administrator:in. Für "Kopieren" und "Löschen" brauchen Sie auch als Besitzer:in die Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in, und zwar in der Organisation, der die Lernressource zugeordnet ist. Fehlen Ihnen die beiden Menüpunkte, wenden Sie sich an Ihre Organisation.

Die Tabellen folgen dem Menü: Jede Tabelle entspricht einer Gruppe, die das Menü mit einer Linie abtrennt. Die Titel über den Tabellen stehen nur hier im Handbuch.

**Lernressource einrichten, Paket ersetzen und weitergeben**

Menüpunkt | Wozu
---------|----------
[Einstellungen](#settings) | Titel und Beschreibung, Freigabe und Anzeige festlegen.
[Mitgliederverwaltung](Members_management.de.md) | Weitere Besitzer:innen eintragen. Bei eigenständiger Verwendung verwalten Sie hier auch Betreuer:innen und Teilnehmer:innen.
[Angebotsarten](Offer_Types.de.md) | Sehen, wer die Lernressource über ein Angebot gebucht hat. Aktiv ist der Menüpunkt nur, wenn ein solches Angebot besteht.
[SCORM ersetzen](#replace_scorm) | Eine neue Fassung des SCORM-Pakets hochladen. Alle Kurse, die es einbinden, zeigen danach die neue Fassung.
[Kopieren](Course_Copy.de.md) | Eine Kopie der Lernressource anlegen, etwa um eine neue Fassung des Pakets zuerst getrennt auszuprobieren.
[Inhalt exportieren](Export_Content.de.md) | Das SCORM-Paket als ZIP-Datei herunterladen, als Sicherung oder für den Import in eine andere OpenOlat-Instanz.

**Angaben zur Lernressource nachschlagen**

Menüpunkt | Wozu
---------|----------
[Über dieses SCORM 1.2](Technical_Information_on_Resources_and_Usage.de.md) | Nachschlagen, welche ID die Lernressource hat, wem sie gehört und in welchen Kursen sie eingebunden ist.

**Lernressource löschen**

Menüpunkt | Wozu
---------|----------
[Löschen](Course_Delete.de.md) | Die Lernressource löschen. Sie steht danach im Autorenbereich im Tab "Gelöscht", ihr Inhalt lässt sich von dort wiederherstellen.

[Zum Seitenanfang ^](#scorm_administration)

---


## SCORM ersetzen [:octicons-tag-16:{ title="ab Release 18.1.1 (OO-7096)" }](https://track.frentix.com/issue/OO-7096) {: #replace_scorm}

Haben Sie ein SCORM-Paket überarbeitet, ersetzen Sie es in der bestehenden Lernressource. Die Lernressource bleibt dieselbe. Die Kurse, die sie einbinden, zeigen danach das neue Paket. Sie öffnen den Dialog unter:<br>
`SCORM 1.2 > Administration > SCORM ersetzen`

Wählen Sie im Feld "SCORM Datei Upload" die ZIP-Datei des neuen SCORM-Pakets aus. OpenOlat prüft die Datei gleich nach der Auswahl. Ist sie ein gültiges SCORM-Paket, wird der Button "SCORM ersetzen" aktiv, und ein Klick darauf ersetzt das bisherige Paket. Erkennt OpenOlat die Datei nicht, meldet der Dialog, dass das Format oder die Version nicht unterstützt wird.

Ist die Lernressource bereits in Kursen eingebunden, nennt der Dialog die Anzahl dieser Kurse. Das Ersetzen eines bereits verwendeten Pakets kann zu Inkonsistenzen führen. Prüfen Sie danach die Konfiguration der Kursbausteine "SCORM 1.2", die das Paket einbinden, siehe [Kursbaustein "SCORM 1.2"](Course_Element_SCORM_Learning_Content.de.md#editor_tab_learning_content).

[Zum Seitenanfang ^](#scorm_administration)

---


## Einstellungen {: #settings}

Die Einstellungen öffnen Sie unter:<br>
`SCORM 1.2 > Administration > Einstellungen`

Die Einstellungspunkte folgen der Reihenfolge der Tabs:

Einstellungspunkt | Wozu
---------|----------
[Metadaten](Course_Settings_Metadata.de.md) | Angaben wie Autor:innen, Sprache, Zeitaufwand und Lizenz hinterlegen.
[Info](Course_Settings_Info.de.md) | Titel, Beschreibung und Bild für die Infoseite festlegen.
[Freigabe](Course_Settings_Share/index.de.md) | Festlegen, wer die Lernressource verwenden darf und ob sie in Kurse eingebunden oder eigenständig angeboten wird.
[Katalog](Course_Settings_Catalog.de.md) | Die Lernressource in den Katalog eintragen. Der Tab erscheint nur, wenn der Katalog in der Version 1 eingeschaltet und der Verwendungszweck "Eigenständig" gewählt ist.
[Layout](#tab_layout) | Festlegen, wie OpenOlat das Paket anzeigt.
[Optionen](Course_Settings_Options.de.md) | Festlegen, ob Teilnehmende noch Zugriff haben, wenn die Lernressource den Status "Beendet" hat. Der Tab fehlt, wenn im Tab "Freigabe" der Verwendungszweck "Einbindung" gewählt ist.

Die Links führen zu den Kurseinstellungen. Was dort steht, gilt auch für die Lernressource "SCORM 1.2"; Felder, die es nur bei Kursen gibt, sind dort gekennzeichnet.

### Tab "Layout" {: #tab_layout}

Im Tab "Layout" legen Sie fest, wie OpenOlat das SCORM-Paket anzeigt, zum Beispiel unverändert im Anzeigemodus "Standard" oder mit dem Layout von OpenOlat. Die Einstellungen gelten, wenn Sie die Lernressource direkt öffnen. Ausserdem übernimmt sie der Kursbaustein "SCORM 1.2", wenn dort im Tab "Anzeige Inhalt" unter "Standardwerte übernehmen" die Option "Aus Layouteinstellungen der Lernressource übernehmen" gewählt ist.

Der Tab zeigt dieselben Felder wie der Tab "Anzeige Inhalt" des Kursbausteins: "Anzeigemodus", "JavaScript hinzufügen", "Glossarbegriffe einbinden", "Höhe Anzeigefläche", "Layout anpassen", "Zeichensatz Inhalt" und "Zeichensatz Javascript". Die Felder beschreibt der Abschnitt [Tab "Anzeige Inhalt"](Course_Element_SCORM_Learning_Content.de.md#editor_tab_display_content). Für SCORM-Pakete ist der Anzeigemodus "Standard" empfohlen, weil das Paket seine eigene Gestaltung mitbringt.

[Zum Seitenanfang ^](#scorm_administration)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "SCORM 1.2" >](Course_Element_SCORM_Learning_Content.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Angebotsarten >](Offer_Types.de.md)<br>
[Kopieren (eines Kurses) >](Course_Copy.de.md)<br>
[Inhalt exportieren >](Export_Content.de.md)<br>
[Über diesen Kurs: Technische Informationen und Verwendung >](Technical_Information_on_Resources_and_Usage.de.md)<br>
[Löschen (eines Kurses/einer Lernressource) >](Course_Delete.de.md)<br>
[Kurseinstellungen - Tab Metadaten >](Course_Settings_Metadata.de.md)<br>
[Kurseinstellungen - Tab Info >](Course_Settings_Info.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](Course_Settings_Share/index.de.md)<br>
[Kurseinstellungen - Tab Katalog >](Course_Settings_Catalog.de.md)<br>
[Kurseinstellungen - Tab Optionen >](Course_Settings_Options.de.md)

**Weiterführend**<br>
[CP-Lerninhalt >](CP_Administration/index.de.md)<br>
[Bewertung von Kursbausteinen >](Assessment_of_course_modules.de.md)

[Zum Seitenanfang ^](#scorm_administration)
