# LTI - Deep Linking {: #LTI_deeplinking}


OpenOlat unterstützt Deep Linking entsprechend dem [LTI 1.3 Deep-Linking Protokoll](https://www.imsglobal.org/spec/lti-dl/v2p0).

## Funktionsbeschreibung {: #functional_description}

Deep Linking ist ein Dienst von LTI 1.3. Damit wählen Autor:innen im Kursbaustein "LTI-Seite" einen bestimmten Inhalt eines externen Tools aus, statt nur dessen Startadresse einzutragen. Die Kursteilnehmer:innen landen dann direkt bei diesem Inhalt.

**Beispiel:**<br>
Statt im Kursbaustein einen Link zu einem Buch anzugeben und die Lernenden ein empfohlenes Kapitel selbst suchen zu lassen (Scrollen), kann direkt ein bestimmtes Kapitel angezeigt werden.

Wählen Autor:innen im Kursbaustein unter "LTI-Version" den Eintrag "LTI 1.3", steht die Inhaltsauswahl immer zur Verfügung. Bei einem vorkonfigurierten Tool steht sie nur zur Verfügung, wenn Systemadministrator:innen beim Tool "Deep-Linking aktivieren" eingeschaltet haben. Die Angaben zur Verbindung übernimmt der Kursbaustein dann aus der Konfiguration des Tools, und Autor:innen wählen nur noch den Inhalt aus.

## Unterstützte Inhaltstypen {: #available_features}

Nach der Inhaltsauswahl schickt das Tool die gewählten Inhalte an OpenOlat zurück. OpenOlat nimmt diese Inhaltstypen (Content Types) und Eigenschaften (Properties) an:

* Content Types
    * ResourceLink
    * Link
    * Image
    * File
    * HTML
* Properties
    * type
    * url
    * title
    * text
    * thumbnail
    * window
    * iframe


## Konfiguration {: #configuration}

### Globale Konfiguration {: #global_configuration}

Systemadministrator:innen richten ein Tool für alle Kurse im Segment "Externe Tools" ein: [LTI - Externe Tools](LTI_External_tools/index.de.md). Mit dem Schalter "Deep-Linking aktivieren" geben sie für dieses Tool die Inhaltsauswahl frei. Wählen Autor:innen das Tool im Kursbaustein "LTI-Seite", erscheint dort der Button "Inhalt auswählen".

Den Schalter "Deep-Linking aktivieren" finden Sie in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > LTI > Segment "Externe Tools" > Button "Bearbeiten"`

![Schalter Deep-Linking aktivieren auf EIN](assets/LTI_admin_deeplinking_activate_v2_de.png){ class="shadow lightbox" title="Dialog eines Tools im Segment Externe Tools · 2026.11.06" }

### Konfiguration im Kurs {: #course_configuration}

Im Kursbaustein wählen Kursbesitzer:innen unter "LTI-Version" "LTI 1.3" oder eines der vorkonfigurierten Tools:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "LTI-Seite" > Tab "Seiteninhalt"`

Wählen Sie ein vorkonfiguriertes Tool, übernimmt OpenOlat die Angaben zur Verbindung aus dessen Konfiguration und trägt die URL des Tools selbst ein.

![Auswahlliste LTI Version mit dem Wert LTI 1.3](assets/LTI_page_content_version_v1_de.png){ class="shadow lightbox" title="Tab Seiteninhalt des Kursbausteins LTI-Seite" }

![Geöffnete Auswahlliste LTI Version mit den beiden LTI-Versionen und darunter den vorkonfigurierten Tools](assets/LTI_page_content_version_select_v1_de.png){ class="shadow lightbox" title="Auswahlliste LTI Version im Tab Seiteninhalt" }


Beim Speichern erzeugt OpenOlat bei "LTI 1.3" die Client-ID und die Deployment-ID, bei einem vorkonfigurierten Tool nur die Deployment-ID. Diese Angaben geben Sie an den Anbieter des Tools weiter, damit die Konfiguration im eingebundenen Tool abgeschlossen werden kann.

!!! tip "Tipp"

    Damit die Deployment-ID erzeugt wird, muss eine Änderung im Tab "Seiteninhalt" zuerst gespeichert werden. Das gilt für "LTI 1.3" und für ein vorkonfiguriertes Tool unter "LTI-Version".

Der Button "Inhalt auswählen" erscheint bei "LTI 1.3" und bei einem vorkonfigurierten Tool, bei dem "Deep-Linking aktivieren" eingeschaltet ist. Nutzbar wird er, sobald Client-ID und Deployment-ID vorliegen. Er öffnet die Inhaltsauswahl des externen Tools. Die dort gewählten Inhalte erscheinen anschliessend im Feld "Ressourcen". [:octicons-tag-16:{ title="ab Release 18.1 (OO-7173)" }](https://track.frentix.com/issue/OO-7173)


### Seitenaufruf {: #page_view}

Soll der Kursbaustein "LTI-Seite" den externen Inhalt sofort starten, wählen Sie im Kurseditor im Tab "Seiteninhalt" die Option "Inhalt automatisch starten". Andernfalls erscheint ein Button, mit dem die Lernenden die eingebundene Seite selbst starten.

![Checkbox Inhalt automatisch starten, darüber die ausgefüllten Felder URL, Client-ID und Deployment-ID](assets/LTI_page_content_launch_v1_de.png){ class="shadow lightbox" title="Tab Seiteninhalt des Kursbausteins LTI-Seite" }



## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[LTI 1.3 Deep-Linking Protokoll (IMS Global Learning Consortium) >](https://www.imsglobal.org/spec/lti-dl/v2p0)<br>
[LTI - Externe Tools >](../administration/LTI_External_tools/index.de.md)

**Weiterführend**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[LTI 1.3 Integrationen >](../administration/LTI_Integrations/index.de.md)<br>
[LTI - Externe Plattformen >](../administration/LTI_External_platforms.de.md)<br>
[LTI - Rollen-Mapping >](../administration/LTI_Role_Mapping.de.md)<br>
[LTI-Zugang zu einem Kurs konfigurieren >](../../manual_user/learningresources/LTI_Share_courses.de.md)<br>
[Kursbaustein "LTI-Seite" >](../../manual_user/learningresources/Course_Element_LTI_Page.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../../manual_user/groups/LTI_Share_groups.de.md)

[Zum Seitenanfang ^](#LTI_deeplinking)
