# LTI - Rollen-Mapping [:octicons-tag-16:{ title="ab Release 20.2 (OO-9003)" }](https://track.frentix.com/issue/OO-9003) {: #LTI_role_mapping}

Beim Aufruf eines externen Tools sendet OpenOlat die LTI-Rollen der aufrufenden Person mit. Welche LTI-Rollen eine Person erhält, hängt von ihrer Kursrolle ab. Kursbesitzer:innen legen diese Zuordnung im Kurseditor fest, im [Kursbaustein "LTI-Seite"](../../manual_user/learningresources/Course_Element_LTI_Page.de.md), Tab "Seiteninhalt". Systemadministrator:innen begrenzen in der System-Administration, welche LTI-Rollen Kursbesitzer:innen dabei zur Wahl haben, und setzen die Standardwerte für neue Kursbausteine.

## Zuordnung im Kurseditor {: #course_editor}

Kursbesitzer:innen ordnen die LTI-Rollen im Kurseditor zu:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "LTI-Seite" > Tab "Seiteninhalt"`

Dort erhalten die drei Kursrollen "Besitzer:innen", "Betreuer:innen" und "Teilnehmer:innen" je eine oder mehrere der sechs LTI-Rollen: "Lerner", "Instruktor", "Administrator:in", "Assistent Lehrperson", "Inhaltsersteller" und "Mentor". Die LTI-Rollen gelten nur im aufgerufenen Tool. Die LTI-Rolle "Administrator:in" ist deshalb nicht die Rolle Administrator:in von OpenOlat. Was eine LTI-Rolle im Tool erlaubt, legt das Tool fest. Ein neu angelegter Kursbaustein übernimmt die Standardwerte aus der System-Administration. Beim Kopieren eines Kursbausteins oder eines Kurses bleibt die bestehende Zuordnung erhalten.

LTI-Rollen, die die System-Administration nicht freigegeben hat, sind für Kursbesitzer:innen ausgegraut. Personen mit der OpenOlat-Rolle Administrator:in oder Lernressourcenverwalter:in in der Organisation, der der Kurs zugeordnet ist, können alle LTI-Rollen zuweisen. Im folgenden Beispiel ist die LTI-Rolle "Administrator:in" für alle drei Kursrollen gesperrt:

![Spalte der LTI-Rolle Administrator:in für Besitzer:innen, Betreuer:innen und Teilnehmer:innen ausgegraut und markiert, die übrigen fünf LTI-Rollen bleiben wählbar](assets/LTI_role_mapping_course_element_editor_admin_disabled_v2_de.png){ class="shadow lightbox" title="Tab Seiteninhalt des Kursbausteins LTI-Seite · 2026.12.18" }

Beim Aufruf des Kursbausteins sendet OpenOlat die LTI-Rollen zusammen mit der Deployment-ID und den weiteren konfigurierten Attributen, zum Beispiel der E-Mail-Adresse, an das Tool.

## Einstellungen in der System-Administration {: #administration}

!!! info "frentix-Kund:innen"
    Das Rollen-Mapping passen Sie im Segment "Rollen-Mapping" selbst an. Nur die Ausgangswerte sind Teil der Serverkonfiguration, der Konfigurationsdatei der Installation, und gelten nach einer Änderung erst ab dem nächsten Neustart von OpenOlat. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Systemadministrator:innen legen in der System-Administration unter `Administration > Externe Werkzeuge > LTI`, Segment "Rollen-Mapping", die Grenzen und Standardwerte fest. Die Segmente sind die vier Schaltflächen, die oben auf der Seite "LTI" nebeneinander stehen. Das Segment "Rollen-Mapping" enthält vier Felder:

| Feld | Bemerkung |
|---|---|
| Konfigurierbar durch Kursbesitzer:innen | Die LTI-Rollen, die Kursbesitzer:innen im Kurseditor zuweisen dürfen. Die übrigen LTI-Rollen sind im Kurseditor ausgegraut. |
| Standardeinstellungen für Besitzer:innen | Die LTI-Rollen, die ein neuer Kursbaustein "LTI-Seite" der Kursrolle Besitzer:in vorbelegt. |
| Standardeinstellungen für Betreuer:innen | Die Vorbelegung für die Kursrolle Betreuer:in. |
| Standardeinstellungen für Teilnehmer:in | Die Vorbelegung für die Kursrolle Teilnehmer:in. |

In der Standardkonfiguration dürfen Kursbesitzer:innen alle LTI-Rollen ausser der LTI-Rolle "Administrator:in" zuweisen. Ein neuer Kursbaustein "LTI-Seite" ist so vorbelegt:

* Kursrolle Besitzer:in mit "Instruktor", "Administrator:in", "Assistent Lehrperson", "Inhaltsersteller" und "Mentor". Die LTI-Rolle "Administrator:in" ist hier gesetzt, für Kursbesitzer:innen aber gesperrt.
* Kursrolle Betreuer:in mit "Instruktor", "Assistent Lehrperson" und "Mentor".
* Kursrolle Teilnehmer:in mit "Lerner".

Das folgende Bild zeigt eine Instanz mit angepassten Standardeinstellungen: Besitzer:innen ohne "Administrator:in", Teilnehmer:innen zusätzlich mit "Mentor". Mit "Speichern" übernehmen Sie Ihre Auswahl, sie gilt dann vor der Serverkonfiguration.

![Konfigurierbar durch Kursbesitzer:innen ohne die LTI-Rolle Administrator:in, darunter die Standardeinstellungen je Kursrolle](assets/LTI_role_mapping_admin_v1_de.png){ class="shadow lightbox" title="Segment Rollen-Mapping der Seite LTI · 2026.11.06" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "LTI-Seite" >](../../manual_user/learningresources/Course_Element_LTI_Page.de.md)

**Weiterführend**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[LTI 1.3 Integrationen >](../administration/LTI_Integrations/index.de.md)<br>
[LTI - Externe Tools >](../administration/LTI_External_tools/index.de.md)<br>
[LTI - Externe Plattformen >](../administration/LTI_External_platforms.de.md)<br>
[LTI - Deep Linking >](../administration/LTI_Deeplinking.de.md)<br>
[LTI-Zugang zu einem Kurs konfigurieren >](../../manual_user/learningresources/LTI_Share_courses.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../../manual_user/groups/LTI_Share_groups.de.md)

[Zum Seitenanfang ^](#LTI_role_mapping)
