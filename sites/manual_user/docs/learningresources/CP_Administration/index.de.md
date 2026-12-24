# CP-Lerninhalt {: #cp_administration}

Mit einem CP-Lerninhalt stellen Sie ein Lernmodul bereit, das aus mehreren Seiten mit eigener Navigation besteht. Sie erstellen es einmal, binden es danach in beliebig viele Kurse ein und verwenden es bei Bedarf auch in einer anderen Lernplattform.

## Steckbrief

Name | CP-Lerninhalt
---------|----------
Icon | :o_icon_o_FileResource-IMSCP_icon:
Verfügbar seit | Release 7.1 oder früher
Zweck | Ein Lernmodul aus mehreren Seiten erstellen und in mehreren Kursen nutzen
Im Kurs | Kursbaustein "CP-Lerninhalt"
Spezialität / Hinweis | Die Lernressource "SCORM 1.2" trägt dasselbe Symbol. Zeigen Sie im Autorenbereich mit der Maus auf das Symbol, nennt OpenOlat den Namen des Typs.

CP steht für Content Packaging, ein standardisiertes E-Learning-Format des [IMS bzw. 1EdTech Consortium](https://de.wikipedia.org/wiki/IMS_Content_Packaging "IMS bzw. 1EdTech Consortium"). OpenOlat unterstützt IMS CP 1.1. Haben Sie ein fertiges Paket aus einem Autorenwerkzeug im Format SCORM, nutzen Sie dafür die Lernressource [SCORM 1.2](../SCORM_Administration.de.md).

Einen neuen CP-Lerninhalt legen Sie unter `Autorenbereich > Erstellen > CP-Lerninhalt` an und füllen ihn im [CP Editor](../CP_Editor.de.md) mit Seiten. Ein vorhandenes CP-Paket laden Sie als ZIP-Datei hoch: `Autorenbereich > Datei importieren`. In einen Kurs binden Sie den CP-Lerninhalt mit dem [Kursbaustein "CP-Lerninhalt"](../Course_Element_CP_Learning_Content.de.md) ein.

[Zum Seitenanfang ^](#cp_administration)

---


## Menü "Administration" {: #administration}

Im Menü "Administration" des CP-Lerninhalts bearbeiten Sie seine Seiten und legen fest, wie OpenOlat sie anzeigt und wer den CP-Lerninhalt verwenden darf. Das Menü sehen Besitzer:innen der Lernressource sowie Personen mit der [Organisationsrolle](../../basic_concepts/Roles/index.de.md#org) Lernressourcenverwalter:in oder Administrator:in. Für "Kopieren" und "Löschen" brauchen Sie auch als Besitzer:in die Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in, und zwar in der Organisation, der die Lernressource zugeordnet ist. Fehlen Ihnen die beiden Menüpunkte, wenden Sie sich an Ihre Organisation.

Die Tabellen folgen dem Menü: Jede Tabelle entspricht einer Gruppe, die das Menü mit einer Linie abtrennt. Die Titel über den Tabellen stehen nur hier im Handbuch.

**CP-Lerninhalt einrichten und Mitglieder verwalten**

Menüpunkt | Wozu
---------|----------
[Einstellungen](#settings) | Titel und Beschreibung, Freigabe, Speicherplatz und Anzeige festlegen.
[Mitgliederverwaltung](../Members_management.de.md) | Weitere Besitzer:innen eintragen. Bei eigenständiger Verwendung verwalten Sie hier auch Betreuer:innen und Teilnehmer:innen.

**Inhalt bearbeiten und weitergeben**

Menüpunkt | Wozu
---------|----------
<a id="edit_content"></a>[Inhalt editieren](../CP_Editor.de.md) | Seiten im CP Editor hinzufügen, importieren, verschieben und bearbeiten. Verwaltet ein externes System den Inhalt, ist der Menüpunkt nicht anwählbar.
[Angebotsarten](../Offer_Types.de.md) | Sehen, wer den CP-Lerninhalt über ein Angebot gebucht hat. Aktiv ist der Menüpunkt nur, wenn ein solches Angebot besteht.
[Kopieren](../Course_Copy.de.md) | Eine Kopie des CP-Lerninhalts anlegen, etwa als Ausgangspunkt für ein ähnliches Modul.
[Inhalt exportieren](../Export_Content.de.md) | Den CP-Lerninhalt als ZIP-Datei herunterladen, als Sicherung oder für den Import in eine andere OpenOlat-Instanz.

**Angaben zum CP-Lerninhalt nachschlagen**

Menüpunkt | Wozu
---------|----------
[Über diesen CP-Lerninhalt](../Technical_Information_on_Resources_and_Usage.de.md) | Nachschlagen, welche ID der CP-Lerninhalt hat, wem er gehört und in welchen Kursen er eingebunden ist.

**CP-Lerninhalt löschen**

Menüpunkt | Wozu
---------|----------
[Löschen](../Course_Delete.de.md) | Den CP-Lerninhalt löschen. Er steht danach im Autorenbereich im Tab "Gelöscht", sein Inhalt lässt sich von dort wiederherstellen.

[Zum Seitenanfang ^](#cp_administration)

---


## Einstellungen {: #settings}

Die Einstellungen öffnen Sie unter:<br>
`CP-Lerninhalt > Administration > Einstellungen`

Die Einstellungspunkte folgen der Reihenfolge der Tabs:

Einstellungspunkt | Wozu
---------|----------
[Metadaten](../Course_Settings_Metadata.de.md) | Angaben wie Autor:innen, Sprache, Zeitaufwand und Lizenz hinterlegen.
[Info](../Course_Settings_Info.de.md) | Titel, Beschreibung und Bild für die Infoseite festlegen.
[Freigabe](../Course_Settings_Share/index.de.md) | Festlegen, wer den CP-Lerninhalt verwenden darf und ob er in Kurse eingebunden oder eigenständig angeboten wird.
[Katalog](../Course_Settings_Catalog.de.md) | Den CP-Lerninhalt in den Katalog eintragen. Der Tab erscheint nur, wenn der Katalog in der Version 1 eingeschaltet und der Verwendungszweck "Eigenständig" gewählt ist.
[Quota](#tab_quota) | Den Speicherplatz (Quota) begrenzen. Den Tab sehen nur einige Rollen, siehe [Tab "Quota"](#tab_quota).
[Layout](#tab_layout) | Festlegen, wie OpenOlat die Seiten anzeigt.
[Optionen](../Course_Settings_Options.de.md) | Festlegen, ob Teilnehmende noch Zugriff haben, wenn der CP-Lerninhalt den Status "Beendet" hat. Der Tab fehlt, wenn im Tab "Freigabe" der Verwendungszweck "Einbindung" gewählt ist.

Die Links führen zu den Kurseinstellungen. Was dort steht, gilt auch für den CP-Lerninhalt; Felder, die es nur bei Kursen gibt, sind dort gekennzeichnet.

### Tab "Quota" {: #tab_quota}

Bilder, Videos und PDF-Dateien lassen einen CP-Lerninhalt schnell wachsen. Im Tab "Quota" legen Sie fest, wie viel Speicherplatz er höchstens belegen darf: "Quota (KB)" begrenzt den ganzen Lerninhalt, "Upload-Limite (KB)" eine einzelne hochgeladene Datei.

Den Tab sehen Administrator:innen, Systemadministrator:innen, Lernressourcenverwalter:innen, Benutzerverwalter:innen und Rollenverwalter:innen. Brauchen Sie als Autor:in mehr Speicherplatz, wenden Sie sich an Ihre Organisation.

Unter den Feldern listet der Tab die systemweiten "Default Quotas" und hebt die Zeile "Lernressourcen" hervor. Ohne eigene Quota gilt für den CP-Lerninhalt dieser Standardwert. Mit "Auf Default Quota zurücksetzen" stellen Sie ihn wieder her. Die Standardwerte legen Systemadministrator:innen fest, siehe [Dateien und Ordner](../../../manual_admin/administration/Files_and_Folders.de.md#files_and_folders_quotas).

### Tab "Layout" {: #tab_layout}

Im Tab "Layout" legen Sie fest, wie OpenOlat die Seiten des CP-Lerninhalts anzeigt, zum Beispiel ob das Layout von OpenOlat auf die Seiten angewendet wird und wie hoch die Anzeigefläche ist. Die Einstellungen gelten, wenn Sie den CP-Lerninhalt direkt öffnen. Ausserdem übernimmt sie der Kursbaustein "CP-Lerninhalt", wenn dort im Tab "Anzeige Inhalt" unter "Standardwerte übernehmen" die Option "Aus Layouteinstellungen der Lernressource übernehmen" gewählt ist.

Der Tab zeigt dieselben Felder wie der Tab "Anzeige Inhalt" im Kursbaustein "HTML-Seite": "Anzeigemodus", "JavaScript hinzufügen", "Glossarbegriffe einbinden", "Höhe Anzeigefläche", "Layout anpassen", "Zeichensatz Inhalt" und "Zeichensatz JavaScript". Die Felder beschreibt der Abschnitt [Tab Anzeige Inhalt](../Course_Element_HTML_Page.de.md#layout).

[Zum Seitenanfang ^](#cp_administration)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[CP-Lerninhalt erstellen >](../CP_Editor.de.md)<br>
[Kursbaustein "CP-Lerninhalt" >](../Course_Element_CP_Learning_Content.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)<br>
[Mitgliederverwaltung >](../Members_management.de.md)<br>
[Angebotsarten >](../Offer_Types.de.md)<br>
[Kopieren (eines Kurses) >](../Course_Copy.de.md)<br>
[Inhalt exportieren >](../Export_Content.de.md)<br>
[Über diesen Kurs: Technische Informationen und Verwendung >](../Technical_Information_on_Resources_and_Usage.de.md)<br>
[Löschen (eines Kurses/einer Lernressource) >](../Course_Delete.de.md)<br>
[Kurseinstellungen - Tab Metadaten >](../Course_Settings_Metadata.de.md)<br>
[Kurseinstellungen - Tab Info >](../Course_Settings_Info.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../Course_Settings_Share/index.de.md)<br>
[Kurseinstellungen - Tab Katalog >](../Course_Settings_Catalog.de.md)<br>
[Kurseinstellungen - Tab Optionen >](../Course_Settings_Options.de.md)<br>
[Dateien und Ordner >](../../../manual_admin/administration/Files_and_Folders.de.md)<br>
[Kursbaustein "HTML-Seite" >](../Course_Element_HTML_Page.de.md)

**Weiterführend**<br>
[SCORM 1.2 >](../SCORM_Administration.de.md)<br>
[Wie erstelle ich ein Content Package? >](../../../manual_how-to/content_package/content_package.de.md)

[Zum Seitenanfang ^](#cp_administration)
