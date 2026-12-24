# Wie binde ich einen OpenOlat-Kurs in Moodle ein? {: #LTI_integrate_course_into_moodle}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Sie haben einen Kurs in OpenOlat erstellt und möchten diesen ausserhalb Ihres OpenOlat auf einer Moodle-Plattform anbieten?<br>
    Die folgende Anleitung zeigt Ihnen das Vorgehen Schritt für Schritt.

??? abstract "Zielgruppe"

    [x] Autor:innen [ ] Betreuer:innen  [ ] Teilnehmer:innen [ ] Administrator:innen [x] Systemadministrator:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen

??? abstract "Erwartete Vorkenntnisse"

    * Administrationshandbuch: [LTI 1.3 Integrationen im Überblick >](../../manual_admin/administration/LTI_Integrations/index.de.md)
    * Administrationshandbuch: [LTI - Externe Plattformen >](../../manual_admin/administration/LTI_External_platforms.de.md)
    * Benutzerhandbuch: [LTI-Zugang zu einem Kurs konfigurieren >](../../manual_user/learningresources/LTI_Share_courses.de.md)


---

Zur Anzeige eines OpenOlat-Kurses auf einer anderen Plattform, in der nachstehenden Anleitung ist das Moodle, wird eine Verbindung nach dem Standard LTI 1.3 (Learning Tools Interoperability) hergestellt.<br>

Damit die Benutzer:innen der Moodle-Plattform von ihrem System aus auf den OpenOlat-Kurs zugreifen können, müssen die beiden Plattformen miteinander kommunizieren und auf Seite OpenOlat muss der Kurs (und nur dieser Kurs) für diesen Zugriff von aussen freigegeben werden.


## Voraussetzungen {: #conditions}

Für die Konfiguration brauchen Sie in beiden Systemen einen Administrator-Zugang. In OpenOlat ist das die Rolle Systemadministrator:in. Mit ihr öffnen Sie die System-Administration, in der Sie die externe Plattform erfassen. Wer einen Kurs über LTI freigeben darf, legen Systemadministrator:innen dort ebenfalls fest: `Administration > Externe Werkzeuge > LTI > Segment "Konfiguration"`. Konfigurieren Sie am besten beide Systeme gleichzeitig, weil bestimmte Dialoge in beiden Systemen direkt nacheinander auszufüllen sind.

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

---


## Ablauf der Konfiguration {: #config_process}

1. [Setup "External Tool" in Moodle](#setup_step1)
2. [Setup "Externe Plattform" in OpenOlat](#setup_step2)
3. [LTI-Freigabe des Kurses in OpenOlat](#setup_step3)
4. [Einbinden des externen Tools (=OpenOlat) im Moodle-Kurs](#setup_step4)
5. [Verbindungstest](#setup_step5)


## 1. Setup "External Tool" in Moodle  {: #setup_step1}

Die externen Tools verwalten Sie in Moodle unter folgendem Pfad:<br>
`Site administration > Plugins > External Tool > Manage Tools`

![Markierter Eintrag External tool mit Manage tools im Tab Plugins](assets/LTI_integrate_course_into_moodle-setup1_v1_en.png){ class="shadow lightbox" title="Site administration in Moodle" }

Für die Konfiguration mit OpenOlat ist die Option "configure a tool manually" zu wählen.

![Markierter Link configure a tool manually zum manuellen Anlegen eines externen Tools](assets/LTI_integrate_course_into_moodle-setup2_v1_en.png){ class="shadow lightbox" title="Seite Manage tools in Moodle" }


Folgende Parameter sind als Mindestanforderung im Dialog zu definieren:

| Feld					| Bemerkung |
| --------------------- | ---------------------------------------------- |
| Tool name				| Frei definierbar |
| Tool URL				| Direkt-Link zu OpenOlat-Kurs. <br> Die URL hat folgendes Format: `https://<OpenOlat-URL>/auth/RepositoryEntry/<Kurs-ID>` <br>(Achten Sie darauf, dass kein / am Ende der URL eingefügt wird.) |
| LTI Version			| LTI 1.3 |
| Client ID				| Wird erst nach dem Speichern in dieser Maske ersichtlich |
| Public key type		| RSA key |
| Public key			| Wird in OpenOlat generiert, kann erst nachträglich eingetragen werden |
| Initiate Login URL	| Anmelde-URL, Format: `https://<OpenOlat-URL>/lti/login_initiation` |
| Redirection URL(s)	| Umleitungs-URL, Format: `https://<OpenOlat-URL>/lti/login` |
| Tool Configuration Usage| Show in activity chooser and as a preconfigured tool |
| Default Launch Container	| New window (OpenOlat unterstützt die Ausführung der Kurse nur in einem neuen Fenster.) |

![Ausgefülltes Formular mit Tool-URL, LTI-Version, öffentlichem Schlüssel, Anmelde-URL und Umleitungs-URL](assets/LTI_integrate_course_into_moodle-setup3_v1_en.png){ class="shadow lightbox" title="Formular External tool configuration in Moodle" }

Nach dem Speichern können Sie weitere Details in der Übersicht über den Detail-Link im LTI-Tool abrufen. Die Details werden beim Setup der externen Plattform in OpenOlat benötigt:

![Platform ID, Client ID, Deployment ID und die drei URLs für Schlüsselsatz, Zugriffstoken und Authentifizierung](assets/LTI_integrate_course_into_moodle-setup4_v1_en.png){ class="shadow lightbox" title="Dialog Tool configuration details in Moodle" }

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

---


## 2. Setup "Externe Plattform" in OpenOlat {: #setup_step2}

LTI 1.3 verwalten Sie in der System-Administration von OpenOlat unter folgendem Pfad:<br>
`Administration > Externe Werkzeuge > LTI`

Prüfen Sie zuerst im Segment "Konfiguration" zwei Einstellungen:

- Das Modul "LTI 1.3" ist eingeschaltet.
- Die Rolle der Person, die den Kurs freigibt, darf ein Deployment hinzufügen. Ein Deployment verbindet den Kurs mit der Moodle-Instanz, Sie legen es in [Schritt 3](#setup_step3) an.

![Eingeschaltetes Modul LTI 1.3 mit Plattform-ID und Organisation, darunter die Rollen, die ein Deployment hinzufügen dürfen](assets/LTI_integrate_course_into_moodle-setup5_v2_de.png){ class="shadow lightbox" title="Segment Konfiguration der LTI-Administration" }

Im Segment "Externe Plattformen" erfassen Sie die Moodle-Instanz mit dem Button "Neue externe Plattform":

| Feld					| Bemerkung |
| --------------------- | ---------------------------------------------- |
| Name				| Frei definierbar |
| Benutzer:innen mit E-Mail-Adresse paaren | Standard "Nein": Beim ersten Zugriff aus Moodle legt OpenOlat für jede Person ein neues Konto an. "Ja" verbindet sie mit dem bestehenden Konto, das dieselbe E-Mail-Adresse trägt, siehe [Externe Plattformen](../../manual_admin/administration/LTI_External_platforms.de.md). |
| Plattform-ID / Issuer	| URL zur Moodle-Instanz |
| Client-ID				| Client ID aus dem Dialog "Tool configuration details" in Moodle |
| Anmelde-URL, Umleitungs-URL | Von OpenOlat vorgegeben, nur lesbar. Es sind die Adressen, die Sie in Schritt 1 in Moodle eingetragen haben. |
| Öffentlicher Schlüsseltyp | RSA-Schlüssel |
| Öffentlicher Schlüssel | Von OpenOlat erzeugt, nur lesbar |
| Authorization	 		| Aus Moodle: Authentication request URL |
| URL für Zugriffstoken	| Aus Moodle: Access token URL |
| URL des öffentlichen Schlüsselbundes | Aus Moodle: Public Keyset URL |


![Ausgefülltes Formular mit Name, Plattform-ID, Client-ID, öffentlichem Schlüssel und den drei URLs aus Moodle](assets/LTI_integrate_course_into_moodle-setup6_v2_de.png){ class="shadow lightbox" title="Dialog Plattform editieren in OpenOlat" }

Kopieren Sie nach dem Speichern den Inhalt des Felds "Öffentlicher Schlüssel" und fügen Sie ihn in Moodle in der Tool-Konfiguration aus [Schritt 1](#setup_step1) im Feld "Public key" ein.

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

---


## 3. LTI-Freigabe des Kurses in OpenOlat {: #setup_step3}

Einen OpenOlat-Kurs (oder eine OpenOlat-Gruppe) geben Sie in den Einstellungen unter folgendem Pfad frei:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "LTI 1.3 Zugangskonfiguration"`

![Abschnitt LTI 1.3 Zugangskonfiguration mit dem Button Neues Deployment hinzufügen und dem eingerichteten Deployment](assets/LTI_integrate_course_into_moodle-setup7_v2_de.png){ class="shadow lightbox" title="Tab Freigabe der Kurseinstellungen" }

Ergänzen Sie mit dem Button "Neues Deployment hinzufügen" ein Deployment für den Kurs (oder die Gruppe):

| Feld					| Bemerkung |
| --------------------- | ---------------------------------------------- |
| Plattform				| Auswahl der konfigurierten Moodle-Instanz |
| Deployment-ID 		| Aus Moodle: Deployment ID aus dem Dialog "Tool configuration details". Dieselbe Deployment-ID darf in mehreren Kursen derselben Plattform stehen, im selben Kurs nur einmal. |
| Tool URL				| Von OpenOlat vorgegeben, nur lesbar. Die Tool URL des externen Tools in Moodle aus Schritt 1 muss mit dieser Adresse beginnen. |
| Anmelde-URL, Umleitungs-URL | Von OpenOlat vorgegeben, nur lesbar. Dieselben Adressen stehen in Moodle aus Schritt 1 unter Initiate Login URL und Redirection URL(s). |
| Öffentlicher Schlüssel | Der öffentliche Schlüssel der gewählten Plattform, nur lesbar. Es ist derselbe Schlüssel wie im Dialog der externen Plattform aus Schritt 2. Mit "Öffentlicher Schlüsseltyp" wechselt die Anzeige zwischen "RSA-Schlüssel" und "Schlüsselsatz-URL". |

![Markierte Felder Deployment-ID und Tool URL, die Tool URL mit der Adresse des Kurses vorgegeben](assets/LTI_integrate_course_into_moodle-setup8_v3_de.png){ class="shadow lightbox" title="Dialog Neues Tool hinzufügen in OpenOlat · 2026.10.07" }

Sollen mehrere OpenOlat-Kurse über dieselbe Deployment-ID erreichbar sein, geben Sie jeden Kurs einzeln frei. Mehr dazu im Benutzerhandbuch unter:<br>
[Eine Deployment-ID für mehrere Kurse >](../../manual_user/learningresources/LTI_Share_courses.de.md#deployment_id_several_courses)

Mehr zum Abschnitt LTI 1.3 Zugangskonfiguration finden Sie im Benutzerhandbuch unter:<br>
[Kurseinstellungen - Tab Freigabe >](../../manual_user/learningresources/Course_Settings_Share/index.de.md#section_LTI)

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

---


## 4. Einbinden des externen Tools (=OpenOlat) im Moodle-Kurs {: #setup_step4}

Im Moodle-Kurs kann nun das externe Tool (OpenOlat) eingefügt werden.

![Suche nach External tool mit einem Treffer, zum Hinzufügen einer Aktivität](assets/LTI_integrate_course_into_moodle-setup9_v1_en.png){ class="shadow lightbox" title="Dialog Add an activity or resource in Moodle" }

Der konfigurierte OpenOlat-Kurs lässt sich hier im externen Tool auf Moodle als "preconfigured tool" auswählen.

![Ausgewähltes vorkonfiguriertes Tool im Feld Preconfigured tool](assets/LTI_integrate_course_into_moodle-setup10_v1_en.png){ class="shadow lightbox" title="Seite Adding a new External tool in Moodle" }

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

---


## 5. Verbindungstest {: #setup_step5}

Ob die Konfiguration geklappt hat, lässt sich mit einem einfachen Test-Aufruf prüfen.

![Das eingebundene externe Tool als Link im Kursabschnitt General](assets/LTI_integrate_course_into_moodle-setup11_v1_en.png){ class="shadow lightbox" title="Kursseite in Moodle" }

Der Link in Moodle sollte den gewünschten OpenOlat-Kurs in einem neuen Fenster öffnen.

!!! warning "Achtung"

    Wenn Sie schon in einem anderen Tab in OpenOlat eingeloggt sind, werden Sie dort ausgeloggt.


Im OpenOlat-Kurs können Sie den Test-Aufruf in der Mitgliederverwaltung verifizieren: Der LTI-Aufruf hat ein neues Konto angelegt und der Gruppe "LTI: Name der Plattform" hinzugefügt.

![Neu angelegtes Konto mit der Rolle Gruppenbetreuer:in in der Gruppe LTI: fxTest Moodle](assets/LTI_integrate_course_into_moodle-setup12_v1_de.png){ class="shadow lightbox" title="Mitgliederverwaltung des Kurses" }

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[LTI 1.3 Integrationen >](../../manual_admin/administration/LTI_Integrations/index.de.md)<br>
[LTI - Externe Plattformen >](../../manual_admin/administration/LTI_External_platforms.de.md)<br>
[LTI Zugang zu einem Kurs konfigurieren >](../../manual_user/learningresources/LTI_Share_courses.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../../manual_user/learningresources/Course_Settings_Share/index.de.md)

**Weiterführend**<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../../manual_user/groups/LTI_Share_groups.de.md)<br>
[Kursbaustein "LTI-Seite" >](../../manual_user/learningresources/Course_Element_LTI_Page.de.md)<br>
[LTI - Externe Tools >](../../manual_admin/administration/LTI_External_tools/index.de.md)<br>
[LTI - Deep Linking >](../../manual_admin/administration/LTI_Deeplinking.de.md)<br>
[LTI - Rollen-Mapping >](../../manual_admin/administration/LTI_Role_Mapping.de.md)

[Zum Seitenanfang ^](#LTI_integrate_course_into_moodle)

