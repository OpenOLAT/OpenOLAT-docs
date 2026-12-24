# LTI - Externe Tools [:octicons-tag-16:{ title="ab Release 15.5 (OO-5205)" }](https://track.frentix.com/issue/OO-5205) {: #LTI_external_tools}

## OpenOlat als Plattform {: #openolat_platform}

Wird OpenOlat im Sinn der LTI-Terminologie als Plattform eingesetzt, stellt OpenOlat Kurse anderer LMS oder andere Applikationen (Tools) dar. Dazu dient in OpenOlat der Kursbaustein "LTI-Seite". Was Plattform und Tool bei LTI bedeuten, erklärt der Abschnitt [Grundlagen](../LTI_Integrations/index.de.md#basics).

Systemadministrator:innen schalten in der System-Administration unter `Administration > Externe Werkzeuge > LTI`, Segment "Konfiguration", das Modul "LTI 1.3" ein: [LTI aktivieren](../LTI_Integrations/index.de.md#activate_lti). Die Segmente sind die vier Schaltflächen, die oben auf der Seite "LTI" nebeneinander stehen. Anschliessend richten Systemadministrator:innen im Segment "Externe Tools" die Kommunikation und die sichere Verbindung zu jedem Tool ein.

![Liste der externen Tools mit Name, Tool URL und Client-ID, markiert der Button Neues Tool hinzufügen](../assets/LTI_admin_tools_v3_de.png){ class="shadow lightbox" title="Segment Externe Tools der Seite LTI in der System-Administration · 2026.10.07" }

**Beispiele für externe Tools:**

* Online-Kurse von anderen Anbietern
* Simulationen
* Lernkarteien
* Apps
* Interaktive Übungen
* Lernspiele

Für jedes externe Tool wird eine eigene Konfiguration angelegt. Verwenden Sie den Button "Neues Tool hinzufügen", um die Verbindung zu einem neuen Tool anzulegen. Die Liste zeigt je Tool den Namen in der Spalte "Tool", die "Tool URL" und die "Client-ID". Mit "Bearbeiten" öffnen Sie die Konfiguration eines Tools wieder.

!!! info "Wichtig"

    Wird ein externes Tool in mehreren OpenOlat-Kursen genutzt, genügt es, das Tool in der System-Administration einmal zu konfigurieren. Die weitere Konfiguration pro Kurs legen die Kursbesitzer:innen im Kurseditor fest, im [Kursbaustein "LTI-Seite"](../../../manual_user/learningresources/Course_Element_LTI_Page.de.md), Tab "Seiteninhalt". Ist das Modul "LTI 1.3" eingeschaltet, richten Kursbesitzer:innen ein Tool für einen einzelnen Kurs auch direkt im Kursbaustein ein. Dort wählen sie im Feld "LTI-Version" den Wert "LTI 1.3".

## Konfiguration {: #config}

Ein vollständig durchgespieltes Beispiel für die Gegenrichtung, in der OpenOlat als Tool einen Kurs für Moodle bereitstellt, zeigt die Anleitung [Wie binde ich einen OpenOlat-Kurs in Moodle ein?](../../../manual_how-to/LTI_integrate_course_into_moodle/LTI_integrate_course_into_moodle.de.md)

Unter "Neues Tool hinzufügen" erfassen Sie die folgenden Parameter des externen Tools:

| Feld | Bemerkung |
|---|---|
| Name des Tools | Frei definierbar |
| Tool URL | URL zum externen Tool |
| Client-ID | Wird von OpenOlat generiert. Übertragen Sie den Wert in die Konfiguration des externen Tools. |
| Mit Shared Deployment | Bestimmt, ob das Tool als globales oder lokales Deployment eingebunden wird, siehe [Globales oder lokales Deployment](#deployment_scope). Ist die Option aktiviert, generiert OpenOlat eine Deployment ID, mit der das Tool identifiziert wird. |
| Deployment ID | Wird nur bei aktiviertem Shared Deployment angezeigt. Einige LTI Tools verwenden eine Deployment ID, andere nicht. |
| Öffentlicher Schlüsseltyp | Auswahl "RSA-Schlüssel" oder "Schlüsselsatz-URL", je nachdem, ob der Anbieter des Tools einen Schlüssel oder die Adresse seines Schlüsselsatzes liefert |
| Öffentlicher Schlüssel | Der öffentliche Schlüssel des externen Tools. Beim Schlüsseltyp "Schlüsselsatz-URL" heisst das Feld "Öffentlicher Schlüsselsatz" und nimmt die URL des Schlüsselsatzes auf. |
| URL der Authentifizierungsanforderung | Eingabefeld für die Adresse des externen Tools, über die OpenOlat die Anmeldung startet. Sie erhalten sie vom Anbieter des Tools. Das gleichnamige Feld weiter unten zeigt dagegen die Adresse von OpenOlat. |
| Umleitungs-URI(s) | Eine URI pro Zeile. Nach erfolgreicher Authentifizierung leitet OpenOlat auf diese URI um. OpenOlat ruft sie in einem iFrame, in einem separaten Browserfenster oder in einem Tab auf. Das Tool leitet von dort mit HTTP 302 oder ähnlich weiter, und am Ende wird das LTI Tool angezeigt. |
| Deep-Linking aktivieren | Schaltet die Inhaltsauswahl für dieses Tool ein: Wählen Autor:innen das Tool im Kursbaustein "LTI-Seite", erscheint dort der Button "Inhalt auswählen". Damit wählen sie einen bestimmten Inhalt des Tools aus, siehe [LTI - Deep Linking](../LTI_Deeplinking.de.md). |
| Plattform-ID | Eine von OpenOlat generierte URL, die OpenOlat selbst identifiziert. |
| URL der Authentifizierungsanforderung | Von OpenOlat vorgegeben, nur lesbar. Teil der OAuth-Authentifizierung. Das Tool ruft damit OpenOlat auf (Callback). |
| URL für Zugriffstoken | Ebenfalls Teil der OAuth-Authentifizierung. Das Tool fordert damit von OpenOlat ein JWT (JSON Web Token) an. Das ist der zweite Schritt der OAuth-Authentifizierung. |
| URL des öffentlichen Schlüsselbundes | OAuth arbeitet mit einem Schlüsselpaar aus privatem und öffentlichem Schlüssel. Unter dieser URL liefert OpenOlat seinen öffentlichen Schlüssel aus. |

Die letzten vier Werte generiert OpenOlat. Der Dialog zeigt sie nur an. Übertragen Sie sie zusammen mit der Client-ID in die Konfiguration des externen Tools.

![Eingabefelder für das externe Tool oben, darunter die von OpenOlat vorgegebenen Werte Client-ID, Plattform-ID und drei URLs](../assets/LTI_admin_tool_config_v2_de.png){ class="shadow lightbox" title="Dialog Neues Tool hinzufügen" }

### Globales oder lokales Deployment [:octicons-tag-16:{ title="ab Release 18.1 (OO-7343)" }](https://track.frentix.com/issue/OO-7343) {: #deployment_scope}

Über die Option "Mit Shared Deployment" legen Sie fest, wie das externe Tool eingebunden wird:

* **Aktiviert (globales Deployment):** OpenOlat erzeugt eine gemeinsame Deployment ID. Dasselbe Tool kann damit in mehreren Kursen wiederverwendet werden, ohne es pro Kurs neu konfigurieren zu müssen.
* **Deaktiviert (lokales Deployment):** Für jeden Kursbaustein "LTI-Seite" wird ein eigenes Deployment angelegt. Das Tool ist dann nur dort verfügbar.

Die Option "Mit Shared Deployment" legen Sie beim Anlegen des Tools fest. Nachträglich können Sie sie nicht mehr ändern.

Wird ein Kursbaustein "LTI-Seite" mit lokalem Deployment kopiert, teilen sich Original und Kopie danach ein gemeinsames Deployment. Das gilt auch, wenn der ganze Kurs kopiert oder der Kursbaustein in einen anderen Kurs importiert wird. Beide senden dann dieselbe Deployment ID an das Tool. Ist das Tool ein anderes OpenOlat, nimmt es dieselbe Deployment ID für mehrere Kurse an: [Gilt eine Deployment-ID für mehrere Kurse?](../LTI_Integrations/index.de.md#deployments) [:octicons-tag-16:{ title="ab Release 21.1 (OO-9092)" }](https://track.frentix.com/issue/OO-9092)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[LTI 1.3 Integrationen >](../LTI_Integrations/index.de.md)<br>
[Kursbaustein "LTI-Seite" >](../../../manual_user/learningresources/Course_Element_LTI_Page.de.md)<br>
[Wie binde ich einen OpenOlat-Kurs in Moodle ein? >](../../../manual_how-to/LTI_integrate_course_into_moodle/LTI_integrate_course_into_moodle.de.md)<br>
[LTI - Deep Linking >](../LTI_Deeplinking.de.md)

**Weiterführend**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[LTI - Externe Plattformen >](../LTI_External_platforms.de.md)<br>
[LTI - Rollen-Mapping >](../LTI_Role_Mapping.de.md)<br>
[LTI-Zugang zu einem Kurs konfigurieren >](../../../manual_user/learningresources/LTI_Share_courses.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../../../manual_user/groups/LTI_Share_groups.de.md)

[Zum Seitenanfang ^](#LTI_external_tools)
