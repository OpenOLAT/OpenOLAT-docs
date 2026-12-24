# LTI - Externe Plattformen [:octicons-tag-16:{ title="ab Release 15.5 (OO-5205)" }](https://track.frentix.com/issue/OO-5205) {: #LTI_external_platforms}


## OpenOlat als "Tool" {: #openolat_tool}

Wird OpenOlat im Sinn der LTI-Terminologie als "Tool" eingesetzt, werden in OpenOlat vorhandene Kurse auf einem anderen LMS dargestellt. Damit beide Systeme reibungslos miteinander kommunizieren, erfassen Sie in OpenOlat Angaben zu dieser Plattform. Was Plattform und Tool bei LTI bedeuten, erklärt der Abschnitt [Grundlagen](LTI_Integrations/index.de.md#basics).

Systemadministrator:innen konfigurieren das Zusammenspiel mit den anderen Plattformen (auch "platform" im Sinn der LTI-Terminologie) in der System-Administration unter: `Administration > Externe Werkzeuge > LTI`, Segment "Externe Plattformen". Die Segmente sind die vier Schaltflächen, die oben auf der Seite "LTI" nebeneinander stehen. OpenOlat ist dabei das "Tool": Die hier erfassten Plattformen zeigen die Kurse aus OpenOlat an.

![Liste der externen Plattformen mit Name, Plattform-ID, Client-ID und Anzahl Deployments, markiert der Button Neue externe Plattform](assets/LTI_admin_platform_v3_de.png){ class="shadow lightbox" title="Segment Externe Plattformen der Seite LTI in der System-Administration · 2026.10.07" }

Für jede externe Plattform muss eine eigene Konfiguration eingerichtet werden. Verwenden Sie den Button "Neue externe Plattform", um die Verbindung zu einer neuen Plattform anzulegen.

Die Liste zeigt je Plattform den Namen, die Plattform-ID und die Client-ID. Die Spalte "# Deployments" zählt die LTI-Freigaben von Kursen und Gruppen, die diese Plattform nutzen. Mit "Bearbeiten" öffnen Sie die Konfiguration einer Plattform wieder.


!!! info "Wichtig"

    Werden mehrere verschiedene OpenOlat-Kurse von der gleichen externen Plattform genutzt, genügt es, die externe Plattform in der System-Administration nur einmal zu konfigurieren. Die LTI-Freigabe richten Sie je Kurs in dessen Einstellungen ein: `Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "LTI 1.3 Zugangskonfiguration"`. Für Gruppen gilt dasselbe im Tab "Freigabe" der Gruppe. Wer sie einrichten darf, steht unter [Wer kann Deployments hinzufügen?](LTI_Integrations/index.de.md#deployments). Sendet die Plattform für mehrere Kurse dieselbe Deployment-ID, richten Sie für jeden dieser Kurse eine eigene LTI-Freigabe mit dieser Deployment-ID ein. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9092)" }](https://track.frentix.com/issue/OO-9092)


## Konfiguration {: #config}

Ein Muster einer gesamten Konfiguration finden Sie unter [Wie binde ich einen OpenOlat-Kurs in Moodle ein?](../../manual_how-to/LTI_integrate_course_into_moodle/LTI_integrate_course_into_moodle.de.md).

In OpenOlat werden im Dialog "Neue externe Plattform" die folgenden Angaben der externen Plattform erfasst:

| Feld | Bemerkung |
| --------------------- | ---------------------------------------------- |
| Name | Frei definierbar. Pflichtfeld |
| Benutzer:innen mit E-mail Adresse paaren | Standard "Nein". Bei "Ja" verbindet OpenOlat eine Person, die aus der externen Plattform zum ersten Mal zugreift, mit dem bestehenden OpenOlat-Konto, das dieselbe E-Mail-Adresse trägt, statt ein neues Konto anzulegen. Das funktioniert nur, wenn die E-Mail-Adressen im System eindeutig sein müssen und genau ein Konto mit dieser Adresse existiert. Aktivieren Sie die Option nur für Plattformen, denen Sie vertrauen |
| Plattform-ID / Issuer | URL zur externen Plattform. Pflichtfeld |
| Client-ID | Client ID aus dem Dialog "Tool configuration details" in der externen Plattform. Pflichtfeld |
| Anmelde-URL | Von OpenOlat vorgegeben, nur lesbar. Diese URL tragen Sie in der externen Plattform als Initiate login URL ein |
| Umleitungs-URL | Von OpenOlat vorgegeben, nur lesbar. Diese URL tragen Sie in der externen Plattform als Redirection URL ein |
| Öffentlicher Schlüsseltyp | "RSA-Schlüssel" (Standard) oder "Schlüsselsatz-URL". Die Auswahl bestimmt, ob OpenOlat darunter den öffentlichen Schlüssel oder die URL des öffentlichen Schlüsselsatzes anzeigt |
| Öffentlicher Schlüssel / Öffentlicher Schlüsselsatz | Von OpenOlat erzeugt, nur lesbar. Diesen Schlüssel oder diese URL tragen Sie anschliessend in der Tool-Konfiguration der externen Plattform ein |
| Authorization | Aus der externen Plattform: Authentication request URL. Pflichtfeld |
| URL für Zugriffstoken | Aus der externen Plattform: Access token URL. Pflichtfeld |
| URL des öffentlichen Schlüsselbundes | Aus der externen Plattform: Public Keyset URL. Pflichtfeld |


Tragen Sie nach Abschluss des Formulars den öffentlichen Schlüssel auf der externen Plattform in der dortigen Tool-Konfiguration ein.

![Sechs Pflichtfelder für die Angaben der externen Plattform, dazu die von OpenOlat vorgegebene Anmelde-URL, Umleitungs-URL und der erzeugte öffentliche Schlüssel](assets/LTI_admin_platform_config_v2_de.png){ class="lightbox" title="Dialog Neue externe Plattform" }


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[LTI 1.3 Integrationen >](../administration/LTI_Integrations/index.de.md)<br>
[Wie binde ich einen OpenOlat-Kurs in Moodle ein? >](../../manual_how-to/LTI_integrate_course_into_moodle/LTI_integrate_course_into_moodle.de.md)

**Weiterführend**<br>
[Learning Tools Interoperability Core Specification (IMS Global Learning Consortium) >](http://www.imsglobal.org/spec/lti/v1p3/)<br>
[LTI-Zugang zu einem Kurs konfigurieren >](../../manual_user/learningresources/LTI_Share_courses.de.md)<br>
[LTI - Externe Tools >](../administration/LTI_External_tools/index.de.md)<br>
[LTI - Deep Linking >](../administration/LTI_Deeplinking.de.md)<br>
[LTI - Rollen-Mapping >](../administration/LTI_Role_Mapping.de.md)<br>
[Kursbaustein "LTI-Seite" >](../../manual_user/learningresources/Course_Element_LTI_Page.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../../manual_user/groups/LTI_Share_groups.de.md)

[Zum Seitenanfang ^](#LTI_external_platforms)
