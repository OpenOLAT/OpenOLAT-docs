# LTI 1.3 Integrationen {: #LTI_integrations}

## Steckbrief

Name | LTI
---------|----------
Verfügbar seit | Release 15.5 (OO-5205)
Voreinstellung | Modul "LTI 1.3" ausgeschaltet

## Wozu dient der Menüpunkt "LTI"? {: #purpose}

Mit LTI (Learning Tools Interoperability) verbinden Sie OpenOlat mit anderen Lernplattformen: Autor:innen binden externe Tools in Kurse ein, und Kurse oder Gruppen aus OpenOlat lassen sich in einem anderen LMS anbieten. Systemadministrator:innen schalten dafür in der System-Administration das Modul "LTI 1.3" ein. Danach erfassen sie die anderen Systeme und legen fest, wer Kurse und Gruppen freigeben darf. Die ältere Version "LTI 1.0 / 1.1" steht im Kursbaustein "LTI-Seite" auch ohne dieses Modul zur Wahl.

Sie finden die Seite "LTI" in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > LTI`

---

## Segmente {: #settings_items}

Oben auf der Seite "LTI" stehen vier Schaltflächen nebeneinander, die Segmente. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Die Tabelle zeigt, wozu jedes Segment dient:

| Segment | Wozu |
|---|---|
| Konfiguration | LTI 1.3 einschalten, die Organisation für neue Konten wählen und festlegen, wer LTI-Freigaben ("Deployments") für Kurse und Gruppen hinzufügen darf. Diese Seite beschreibt das Segment: [LTI aktivieren](#activate_lti), [Deployments](#deployments) |
| Externe Plattformen | Andere LMS erfassen, für die OpenOlat als Tool Kurse und Gruppen bereitstellt: [LTI - Externe Plattformen](../LTI_External_platforms.de.md) |
| Externe Tools | Tools erfassen, die Autor:innen im Kursbaustein "LTI-Seite" als vorkonfiguriertes Tool wählen: [LTI - Externe Tools](../LTI_External_tools/index.de.md). Wie Autor:innen damit einen bestimmten Inhalt des Tools auswählen, beschreibt [LTI - Deep Linking](../LTI_Deeplinking.de.md). |
| Rollen-Mapping | Festlegen, welche LTI-Rollen Kursbesitzer:innen im Kursbaustein "LTI-Seite" zuweisen dürfen, und die Standardwerte für neue Kursbausteine setzen: [LTI - Rollen-Mapping](../LTI_Role_Mapping.de.md) |

## Grundlagen {: #basics}

Wer OpenOlat mit einem anderen System verbindet, legt zuerst fest, welches System den Inhalt anbietet und welches ihn anzeigt. Davon hängen die Einstellungen und die unterstützten Dienste ab. LTI nennt die beiden Rollen so:

* **Plattform** (entspricht Client): das LMS, in das der externe Inhalt eingebunden wird.
* **Tool** (entspricht Host): das LMS oder die Applikation, die einen Inhalt anderen zur Verfügung stellt.

OpenOlat kann beide Rollen einnehmen: Als Tool stellt OpenOlat einen Kurs oder eine Gruppe für ein anderes LMS bereit. Als Plattform zeigt OpenOlat den Inhalt eines externen Tools im Kurs an, über den Kursbaustein "LTI-Seite".

![OpenOlat als Tool stellt einen Kurs für die Plattform eines anderen LMS bereit, OpenOlat als Plattform nutzt den Inhalt eines Tools aus einem anderen LMS](../assets/lti_platform_tool_v1_de.svg){ class="shadow lightbox" title="Rollen Tool und Plattform zwischen zwei Systemen · 2026.11.04" }

## Unterstützte LTI-Dienste {: #supported_services}

Wer ein externes Tool oder eine andere Plattform an OpenOlat anbinden will, sieht hier auf einen Blick, ob OpenOlat den benötigten LTI-Dienst unterstützt und in welcher Richtung. Welche Dienste OpenOlat unterstützt, hängt davon ab, ob OpenOlat ein externes Tool einbindet (Plattform) oder einen Kurs oder eine Gruppe für eine andere Plattform bereitstellt (Tool). Die Dienste für Punkte, Mitgliederliste und Inhaltsauswahl fasst der Standard unter dem Namen LTI Advantage zusammen.

![Start und Punkte in beiden Richtungen, Mitgliederliste und Inhaltsauswahl nur mit OpenOlat als Plattform](../assets/lti_supported_services_v1_de.svg){ class="shadow lightbox" title="LTI-Dienste in beiden Richtungen · 2026.11.04" }

| Dienst | OpenOlat als Plattform (Kursbaustein "LTI-Seite") | OpenOlat als Tool (LTI-Freigabe eines Kurses oder einer Gruppe) |
|---|---|---|
| Start des Tools (LTI 1.3, Resource Link Launch) | ja, über den [Kursbaustein "LTI-Seite"](../../../manual_user/learningresources/Course_Element_LTI_Page.de.md) | ja, für [Kurse](../../../manual_user/learningresources/LTI_Share_courses.de.md) und [Gruppen](../../../manual_user/groups/LTI_Share_groups.de.md). OpenOlat legt beim ersten Aufruf ein Konto an. |
| Bewertungsdienst (Assignment and Grade Services, AGS) | ja, wenn im Kursbaustein "Punkte übertragen" eingeschaltet ist. Das Tool liest die Bewertungsspalte des Kursbausteins und die Resultate und sendet Punkte an OpenOlat. | ja, aus Kursen. OpenOlat sendet das Ergebnis des ganzen Kurses an die Plattform, bei jeder Änderung der Punkte und nur für Teilnehmer:innen. Aus Gruppen sendet OpenOlat keine Ergebnisse. |
| LTI-Dienst für Namen und Rollen (Names and Role Provisioning Service, NRPS 2.0) | ja. OpenOlat stellt dem Tool die Liste aller Teilnehmer:innen des Kurses zum Abfragen bereit, mit Vorname, Nachname, E-Mail-Adresse und der LTI-Rolle "Learner". OpenOlat bietet den Dienst bei jedem Kursbaustein mit "LTI 1.3" und bei jedem vorkonfigurierten Tool an, dafür braucht es keine Einstellung. Die Checkboxen "Vorname/Name übertragen" und "E-Mail-Adresse übertragen" im Kursbaustein gelten nur für den Start des Tools, nicht für diese Liste. | nein. OpenOlat speichert die Adresse dieses Dienstes der Plattform, fragt die Mitgliederliste aber nicht ab. |
| Deep Linking 2.0 (Inhaltsauswahl) | ja, mit dem Button "Inhalt auswählen" im Kursbaustein. Er erscheint bei "LTI 1.3" und bei einem vorkonfigurierten Tool, bei dem "Deep-Linking aktivieren" eingeschaltet ist: [LTI - Deep Linking](../LTI_Deeplinking.de.md) [:octicons-tag-16:{ title="ab Release 18.1 (OO-7173)" }](https://track.frentix.com/issue/OO-7173) | nein. OpenOlat bietet der Plattform keine Inhaltsauswahl an. |
| LTI 1.0 / 1.1 (Start mit "Schlüssel" und "Passwort", Punkte über Basic Outcomes) | ja. Das Tool sendet Punkte als Wert von 0 bis 1. | nein |

## LTI aktivieren {: #activate_lti}

Damit Autor:innen im Kursbaustein "LTI-Seite" die Version "LTI 1.3" wählen und Kurse oder Gruppen freigeben können, muss das Modul "LTI 1.3" eingeschaltet sein. Systemadministrator:innen schalten es in der System-Administration ein, unter `Administration > Externe Werkzeuge > LTI`, Segment "Konfiguration". Die Checkbox "Eingeschaltet" beim Modul "LTI 1.3" steht ganz oben in diesem Segment.

![Markierter Menüeintrag LTI unter Externe Werkzeuge und markierte Checkbox Eingeschaltet beim Modul LTI 1.3](../assets/LTI_admin_config_v3_de.png){ class="shadow lightbox" title="Segment Konfiguration der Seite LTI in der System-Administration · 2026.10.07" }

Nach dem Einschalten zeigt das Segment zwei weitere Felder und darunter die Einstellungen, wer Deployments hinzufügen darf (siehe [Deployments](#deployments)):

| Feld | Bemerkung |
|---|---|
| Plattform-ID | Die URL, mit der sich OpenOlat gegenüber externen Systemen identifiziert. Von OpenOlat vorgegeben und hier nur lesbar, in der Regel die Domain der Instanz. |
| Organisation | Die Organisation, der OpenOlat die Benutzerkonten zuordnet, die beim Zugriff aus einer externen Plattform neu angelegt werden. Vorgewählt ist die Standard-Organisation, genau eine Organisation muss gewählt sein. |

Mit "Speichern" übernehmen Sie die Einstellungen.

## Deployments {: #deployments}

**Was ist ein Deployment?**

Ein Deployment ist die Bereitstellung eines Tools in einer Plattform. Es legt fest, in welchem Umfang die Plattform das Tool zur Verfügung stellt. Kontext heisst bei LTI der Ort, aus dem die Plattform das Tool aufruft, meist ein Kurs:

* Einsatz in einem einzelnen Kurs
* Einsatz im gesamten System
* Einsatz nur für den aktuellen Kontext
* Einsatz generell ermöglicht (auch für zukünftige Kontexte)

Im Tool heisst das Gegenstück LTI-Freigabe: Ist OpenOlat das Tool, gibt eine LTI-Freigabe genau einen Kurs oder eine Gruppe für eine externe Plattform frei. In der Oberfläche heisst sie Deployment, etwa beim Button "Neues Deployment hinzufügen".

**Gilt eine Deployment-ID für mehrere Kurse?** [:octicons-tag-16:{ title="ab Release 21.1 (OO-9092)" }](https://track.frentix.com/issue/OO-9092)

Ja, wenn OpenOlat das Tool ist. Eine externe Plattform sendet oft für mehrere Kurse dieselbe Deployment-ID, nämlich wenn sie das Tool als gemeinsames Deployment führt. Die Deployment-ID der externen Plattform tragen Sie in der LTI-Freigabe jedes Kurses und jeder Gruppe ein, die die Plattform erreichen soll. Eindeutig sein muss sie nur je Plattform und Kurs beziehungsweise je Plattform und Gruppe. Welchen Kurs OpenOlat beim Aufruf öffnet, erkennt OpenOlat an der Adresse, die die Plattform mitschickt: [Eine Deployment-ID für mehrere Kurse](../../../manual_user/learningresources/LTI_Share_courses.de.md#deployment_id_several_courses)

Ist OpenOlat selbst die Plattform, verwendet es eine gemeinsame Deployment-ID bei der Option "Mit Shared Deployment" und beim Kopieren eines Kursbausteins "LTI-Seite", siehe [Globales oder lokales Deployment](../LTI_External_tools/index.de.md#deployment_scope).

**Wer kann Deployments hinzufügen?** [:octicons-tag-16:{ title="ab Release 17.0 (OO-6300)" }](https://track.frentix.com/issue/OO-6300)

Systemadministrator:innen bestimmen in der System-Administration im Segment "Konfiguration" unter `Administration > Externe Werkzeuge > LTI`, wer Deployments hinzufügen darf. Die Einstellung gibt es getrennt für Kurse und für Gruppen.

**Kurs**

* "Rolle kann Deployment hinzufügen": Administrator:innen dürfen es immer. Zusätzlich lassen sich Lernressourcenverwalter:innen freischalten.
* "Besitzer:in mit Autorenrecht kann Deployment hinzufügen": "Für alle Kurse aktivieren" oder "Muss pro Kurs aktiviert werden". Pro Kurs aktivieren es Administrator:innen und Lernressourcenverwalter:innen unter `Kurs > Administration > Einstellungen > Tab "Optionen"`.

**Gruppe**

* "Rolle kann Deployment hinzufügen": Administrator:innen dürfen es immer. Zusätzlich lassen sich Gruppenverwalter:innen freischalten.
* "Gruppenbetreuer:in mit Autorenrecht kann Deployment hinzufügen": "Für alle Gruppen aktivieren" oder "Muss pro Gruppe aktiviert werden". Pro Gruppe aktivieren es Administrator:innen und Gruppenverwalter:innen in der Administration der Gruppe im Tab "Optionen".

![Markierte Bereiche Kurs und Gruppe mit den Rollen und Freigaben, die ein Deployment hinzufügen dürfen](../assets/LTI_admin_deploy_v3_de.png){ class="shadow lightbox" title="Segment Konfiguration der Seite LTI · 2026.10.07" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[LTI - Externe Plattformen >](../../administration/LTI_External_platforms.de.md)<br>
[LTI - Externe Tools >](../../administration/LTI_External_tools/index.de.md)<br>
[LTI - Deep Linking >](../../administration/LTI_Deeplinking.de.md)<br>
[LTI - Rollen-Mapping >](../../administration/LTI_Role_Mapping.de.md)<br>
[Kursbaustein "LTI-Seite" >](../../../manual_user/learningresources/Course_Element_LTI_Page.de.md)<br>
[LTI-Zugang zu einem Kurs konfigurieren >](../../../manual_user/learningresources/LTI_Share_courses.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../../../manual_user/groups/LTI_Share_groups.de.md)

**Weiterführend**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[Wie binde ich einen OpenOlat-Kurs in Moodle ein? >](../../../manual_how-to/LTI_integrate_course_into_moodle/LTI_integrate_course_into_moodle.de.md)

[Zum Seitenanfang ^](#LTI_integrations)
