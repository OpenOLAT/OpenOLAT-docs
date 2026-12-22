# Modul Lernressource {: #learning_resource}

## Steckbrief

Name | Lernressource
---------|----------
Verfügbar seit | Release 10.0 (2014)
Steuert | Funktionen, die Kurse und andere Lernressourcen gemeinsam haben, etwa Kommentar, Bewertung und Mitgliedschaft beantragen: [Lernressourcen: Allgemeines](../../manual_user/learningresources/General_Information/index.de.md)
Spezialität / Hinweis | In älteren Releases heisst der Menüpunkt "Repository". [:octicons-tag-16:{ title="ab Release 20.3 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

## Wozu dient das Modul "Lernressource"? {: #purpose}

Im Modul Lernressource legen Systemadministrator:innen systemweite Einstellungen und Vorgaben für Kurse und andere Lernressourcen fest, etwa für Kommentar, Bewertung und das Beantragen der Mitgliedschaft. Sie finden das Modul in der System-Administration unter:<br>
`Administration > Module > Lernressource`

![Weg zum Modul Lernressource über die Einträge Module und Lernressource, im Tab Einstellungen hervorgehoben die Kontrollkästchen Kommentar, Bewertung und Mitgliedschaft beantragen](assets/modules_learning_resource_tab_settings_v3_de.png){ class="shadow lightbox" title="Tab Einstellungen im Modul Lernressource · 2026.12.22" }

[Zum Seitenanfang ^](#learning_resource)

---

## Tab Einstellungen {: #tab_settings}

Der Tab "Einstellungen" enthält die Abschnitte Einstellungen, Standardeinstellung, Benachrichtigung und Standard-Rollenpriorität.

### Abschnitt Einstellungen {: #section_settings}

Im Abschnitt "Einstellungen" schalten Systemadministrator:innen Funktionen für alle Kurse ein oder aus: den Bereich "In Vorbereitung", "Kommentar", "Bewertung" und "Mitgliedschaft beantragen". Unter "Taxonomie" wählen sie die Taxonomien für den Katalog. Was jede Einstellung bewirkt, beschreiben die folgenden Abschnitte.

### Bereich "In Vorbereitung" unter "Kurse" {: #in_preparation}

Ist das Kontrollkästchen angekreuzt, sehen Teilnehmende unter "Kurse" die Vorauswahl "In Vorbereitung" mit den Kursen, die noch nicht veröffentlicht sind:

![Filter "In Vorbereitung" aktiviert, ein Kurs in Vorbereitung in der Liste](assets/modules_learning_resource_tab_settings_section_v1_de.png){ class="shadow lightbox" title="Bereich Kurse" }

### Kurssuche {: #course_search}

Die [Kurssuche](../../manual_user/basic_concepts/Search_in_Course.de.md) wird pro Kurs konfiguriert, nicht in diesem Modul. Kursbesitzer:innen aktivieren sie unter `Kurs > Administration > Einstellungen > Tab "Toolbar"`. Danach erscheint der Button "Kurssuche" in der Toolbar des Kurses.

![Checkbox Kurssuche aktiviert und hervorgehoben](assets/modules_learning_resource_course_search_setting_v1_de.png){ class="shadow lightbox" title="Tab Toolbar der Kurseinstellungen" }

Wie Kursbesitzer:innen die Kurssuche und die weiteren Werkzeuge der Toolbar aktivieren, beschreibt die Seite [Toolbar](../../manual_user/learningresources/Course_Settings_Toolbar.de.md#show_icons).

[Zum Seitenanfang ^](#learning_resource)

---

### Kommentar {: #comment}

Auf der Infoseite eines Kurses können Benutzer:innen einen Kommentar schreiben. Die Infoseite öffnen sie im Kurs über den Link "Infoseite" in der Toolbar.

![Hervorgehobener Button Infoseite](assets/modules_repository_course_info_v2_de.png){ class="shadow lightbox" title="Toolbar eines Kurses" }

Dafür zeigt die Infoseite unten ein Eingabefeld.

![Hervorgehobener Bereich Kommentare mit dem Eingabefeld "Schreiben Sie einen Kommentar..."](assets/modules_repository_course_comment_v3_de.png){ class="shadow lightbox" title="Infoseite eines Kurses · 2026.10.30" }

Ob das Eingabefeld erscheint, schalten Systemadministrator:innen in diesem Modul mit dem Kontrollkästchen "Kommentar" systemweit ein oder aus.

[Zum Seitenanfang ^](#learning_resource)

---

### Bewertung {: #rating}

Auf der Infoseite eines Kurses können Benutzer:innen den Kurs auch mit Sternen bewerten. Die Sterne stehen im Bereich "Bewertung".

![Hervorgehobene Bewertung mit fünf anklickbaren Sternen](assets/modules_repository_course_review_v3_de.png){ class="shadow lightbox" title="Infoseite eines Kurses · 2026.10.30" }

Ob die Sterne zur Bewertung eines Kurses erscheinen, schalten Systemadministrator:innen in diesem Modul mit dem Kontrollkästchen "Bewertung" systemweit ein oder aus.

[Zum Seitenanfang ^](#learning_resource)

---

### Mitgliedschaft beantragen {: #request_membership}

Öffnet jemand einen Kurs, auf den er keinen Zugriff hat, erscheint ein Hinweis mit dem Button "Mitgliedschaft beantragen". Ein Klick darauf schickt eine E-Mail an alle Besitzer:innen des Kurses.

![Button Mitgliedschaft beantragen neben Zurück](assets/modules_repository_request_membership_v2_de.png){ class="shadow lightbox" title="Hinweisseite für Personen ohne Mitgliedschaft" }

Ob der Button erscheint, schalten Systemadministrator:innen in diesem Modul mit dem Kontrollkästchen "Mitgliedschaft beantragen" systemweit ein oder aus.

[Zum Seitenanfang ^](#learning_resource)

---

### Taxonomie [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9214)" }](https://track.frentix.com/issue/OO-9214){:target="_blank"} {: #taxonomy}

Wählen Sie unter "Taxonomie" eine Taxonomie, steht ihre Struktur im Katalog zur Verfügung. Dafür muss die Taxonomie zuerst erarbeitet und eingerichtet sein.

!!! tip "Grundlage"
    Taxonomien erstellen Sie in der System-Administration unter `Administration > Module > Taxonomie`.

Hier wählen Sie die Taxonomien des Katalogs. Das [Modul Katalog](Modules_Catalog_2.0.de.md#tab_settings) zeigt sie im Tab "Einstellungen" unter "Taxonomie" nur als Links an.

Launcher sind die konfigurierbaren Abschnitte der Startseite des Katalogs; ein Launcher vom Typ "Taxonomieebene" zeigt die Ebenen einer Taxonomie ([Launchertyp "Taxonomieebene"](Modules_Catalog_2.0.de.md#tab_start_page)). Solange ein Launcher des Katalogs eine Taxonomie verwendet, bleibt sie hier gewählt. Beim Versuch, sie abzuwählen, erscheint die Meldung "Die Taxonomie wird noch in einem Launcher des Katalogs verwendet und kann daher nicht abgewählt werden."

Wie Sie Taxonomien erstellen und konfigurieren, beschreibt die Seite [Modul Taxonomie](Modules_Taxonomy.de.md).

[Zum Seitenanfang ^](#learning_resource)

---

### Abschnitt Standardeinstellung [:octicons-tag-16:{ title="ab Release 10.4 (OO-1811)" }](https://track.frentix.com/issue/OO-1811){:target="_blank"}

#### Teilnehmer:innen können austreten {: #allow_leaving_courses}

Mit dieser Option geben Sie vor, ob Teilnehmende neue Kurse selbst verlassen dürfen. Bestehende Kurse behalten ihre Einstellung. Wie Teilnehmende einen Kurs verlassen, beschreibt [Zugangskonfiguration / Freigabe](../../manual_user/learningresources/Access_configuration.de.md#leave_learning_resource). Zur Wahl stehen:<br>
**Jederzeit**<br>
**Nach Kursenddatum oder Status "Beendet"**<br>
**Nie**

!!! tip "Kursspezifisch"
    Kursbesitzer:innen passen die Vorgabe für ihren Kurs an unter:<br>
    `Kurs > Administration > Einstellungen > Tab "Freigabe"`

[Zum Seitenanfang ^](#learning_resource)

---

### Abschnitt Benachrichtigung [:octicons-tag-16:{ title="ab Release 17.2.4 (OO-6739)" }](https://track.frentix.com/issue/OO-6739){:target="_blank"} {: #notification}

Besitzer:innen sollen erfahren, wenn sich der Status ihrer Lernressource ändert. Dafür gibt es das Abonnement "Besitzer:innen über Statuswechsel für Lernressourcen benachrichtigen".

#### Abonnement {: #subscription}

Mit dem Kontrollkästchen "Besitzer:innen über Statuswechsel für Lernressourcen benachrichtigen" legen Sie fest, ob OpenOlat das Abonnement für die Besitzer:innen gleich mit einrichtet, wenn im Autorenbereich ein neuer Kurs oder eine andere Lernressource entsteht. Bereits bestehende Abonnements bleiben davon unberührt.<br>
Alle bestehenden Abonnements schalten Sie mit den Buttons "Bestehende Abonnements aktivieren" und "Bestehende Abonnements deaktivieren" ein oder aus.

[Zum Seitenanfang ^](#learning_resource)

---

### Abschnitt Standard-Rollenpriorität [:octicons-tag-16:{ title="ab Release 20.1.2 (OO-8795)" }](https://track.frentix.com/issue/OO-8795){:target="_blank"}

Diese Einstellung legt die Reihenfolge fest, in der die Rollen priorisiert werden, wenn ein Mitglied beim Zugriff auf die Lernressource mehrere Rollen hat. Die oberste Rolle in der Liste hat die höchste Priorität. Systemrollen haben immer eine niedrigere Priorität als Mitgliedsrollen.

In der Liste stehen die Mitgliedsrollen Besitzer:in, Betreuer:in und Teilnehmer:in. Hat eine Person keine dieser Rollen, öffnet OpenOlat die Lernressource in einer Systemrolle. Deren Reihenfolge ist fest und lässt sich nicht ändern: Principal, Kursplaner:in, Lernressourcenverwalter:in, CPL Klassenlehrer:in, Administrator:in. Wer zum Beispiel ohne Mitgliedsrolle Principal und Lernressourcenverwalter:in ist, startet in der Rolle Principal und wechselt über den [Rollenwechsel](../../manual_user/learningresources/General_Information/index.de.md#role_change) in der Toolbar zur Rolle Lernressourcenverwalter:in.

[Zum Seitenanfang ^](#learning_resource)

---

## Tab Zugang {: #tab_accesss}

Der Tab "Zugang" enthält die Abschnitte Zugang und Status "Beendet".

### Abschnitt Zugang [:octicons-tag-16:{ title="ab Release 21.0 (OO-9576)" }](https://track.frentix.com/issue/OO-9576) {: #section_access}

Wer in einem Kurs (einer Lernressource) Besitzer:in oder Betreuer:in ist, findet diese Lernressource im Bereich "Coaching". Unter "Meine Kurse" stehen nur die Lernressourcen, in denen die Person Teilnehmer:in ist. Im Abschnitt "Zugang" sehen Sie, wie die beiden Bereiche eingestellt sind, und blenden bei Bedarf einen Hinweis dazu ein.

![Meine Kurse und Coaching (Coaching-Werkzeug) je aktiviert für registrierte Konten, darunter der Button Bereichseinstellungen öffnen](assets/modules_learning_resource_tab_access_v3_de.png){ class="shadow lightbox" title="Tab Zugang im Modul Lernressource · 2026.10.09" }

### Hinweis in "Kurse" anzeigen {: #coaching_hint}

Ist dieser Schalter eingeschaltet, erhalten Besitzer:innen und Betreuer:innen unter "Kurse" einen Hinweis zu den Auswirkungen der Zugangseinstellung.

![Toggle-Button Hinweis in "Kurse" anzeigen eingeschaltet](assets/modules_learning_resource_tab_access_hint_v1_de.png){ class="shadow lightbox" title="Tab Zugang im Modul Lernressource" }

![Hinweisbox für Betreuer:innen/Besitzer:innen mit dem Link Zum Coaching-Bereich](assets/Modules_Learning_Resource_user_hint_de_v1.png){ class="shadow lightbox" title="Bereich Kurse" }

### Übersicht Zugangseinstellungen für Bereiche {: #site_access_overview}

Ob die Bereiche "Meine Kurse" und "Coaching" in der Hauptnavigation erscheinen und wer sie sieht, lesen Sie in der "Übersicht Zugangseinstellungen für Bereiche" ab. Sie zeigt in den Zeilen "Meine Kurse" und "Coaching" ("Coaching-Werkzeug"), ob der Bereich aktiviert ist und welche Konten ihn erreichen, zum Beispiel "Aktiviert | Registrierte Konten ohne Gäste/externe Benutzer:innen". Was ein Bereich ist, beschreibt die Seite [Bereiche und Module >](../../manual_user/area_modules/index.de.md).

Über den Button "Bereichseinstellungen öffnen" gelangen Sie direkt zur Seite "Bereiche" der System-Administration:<br>
`Administration > Customizing > Bereiche`

Dort legen Sie die Reihenfolge der Bereiche in der Hauptnavigation fest und bestimmen, für welche Rollen sie sichtbar sind. Den Bereich "Meine Kurse" können Sie dort auch deaktivieren. Der Bereich "Coaching" bleibt dort eingeschaltet, solange "Meine Kurse" nur die Lernressourcen zeigt, in denen die Person Teilnehmer:in ist. So ist OpenOlat standardmässig eingestellt: Besitzer:innen und Betreuer:innen finden ihre Lernressourcen dann nur im Coaching, darum ist beim Bereich "Coaching" die Checkbox "Aktiviert" ausgegraut. Diese Grundeinstellung gehört zur Serverkonfiguration der Instanz, nicht zur System-Administration. Mehr dazu: [Customizing: Bereiche >](Customizing_Sites.de.md#sites)

!!! note "Zugang zur Einstellung"
    Nur Systemadministrator:innen können diese Seite aufrufen und ändern.

[Zum Seitenanfang ^](#learning_resource)

---

### Abschnitt Status "Beendet" [:octicons-tag-16:{ title="ab Release 21.0 (OO-9298)" }](https://track.frentix.com/issue/OO-9298)

Hier legen Sie systemweit fest, welchen Zugriff Teilnehmende auf einen Kurs oder eine Lernressource im Status "Beendet" haben. Diese Einstellung gilt als Standard für alle Kurse und kann pro Kurs überschrieben werden.

* **Nur-Lese-Zugriff:** Der Inhalt steht den Teilnehmenden weiterhin im Lesemodus zur Verfügung.
* **Kein Zugriff:** Die Teilnehmenden haben keinen Zugriff mehr auf die Inhalte. Beim Öffnen erscheint ein Hinweis mit Verweis auf die zuständige Ansprechperson.

Kursbesitzer:innen überschreiben die Einstellung für ihren Kurs unter:<br>
`Kurs > Administration > Einstellungen > Tab "Optionen"`

[Zum Seitenanfang ^](#learning_resource)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Allgemeines >](../../manual_user/learningresources/General_Information/index.de.md)<br>
[Suche in einem Kurs >](../../manual_user/basic_concepts/Search_in_Course.de.md)<br>
[Toolbar >](../../manual_user/learningresources/Course_Settings_Toolbar.de.md)<br>
[Modul Taxonomie >](Modules_Taxonomy.de.md)<br>
[Zugangskonfiguration / Freigabe >](../../manual_user/learningresources/Access_configuration.de.md)<br>
[Bereiche und Module >](../../manual_user/area_modules/index.de.md)<br>
[Customizing: Bereiche >](Customizing_Sites.de.md)

**Weiterführend**<br>
[Coaching - Übersicht >](../../manual_user/area_modules/Coaching/index.de.md)<br>
[Kurseinstellungen - Tab Optionen >](../../manual_user/learningresources/Course_Settings_Options.de.md)

[Zum Seitenanfang ^](#learning_resource)

