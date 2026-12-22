# Modul Course Planner {: #module_course_planner}

## Steckbrief

Name | Course Planner
---------|----------
Verfügbar seit | Release 13.0 (OO-3288)
Voreinstellung | eingeschaltet
Steuert | Den Bereich "Course Planner" mit Produkten, Durchführungen und Kursplanung: [Course Planner: Übersicht](../../manual_user/area_modules/Course_Planner/index.de.md)<br>Die Freigabe der Reports des Course Planners über die REST-API für Konten externer Systeme: [Tab Reports über REST](#tab_reports_rest)
Spezialität / Hinweis | Auf Instanzen, die frentix betreibt, kann die Voreinstellung abweichen.

## Wozu dient das Modul "Course Planner"? {: #purpose}

Mit dem Modul "Course Planner" richten Systemadministrator:innen die Kursplanung für die ganze Instanz ein:

* den Course Planner einschalten
* die Voreinstellungen für neue Kurse und Durchführungen festlegen
* die Rechte der Kursplaner:innen bestimmen
* die Elementtypen einrichten
* die Konten externer Systeme wählen, welche die Reports über die REST-API starten

Sie finden das Modul in der System-Administration unter:<br>
`Administration > Module > Course Planner`

Im Course Planner ist ein Produkt die oberste Ebene: Es beschreibt ein Bildungsangebot mit seiner Struktur, etwa einen Lehrgang. Unter dem Produkt hängen die Durchführungen, unter einer Durchführung ihre Elemente, und in die Elemente sind die Kurse eingehängt.

## Aktivierung des Course Planners {: #activation}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Aktivierung.

Der Course Planner ist nach einer Neuinstallation eingeschaltet. Läuft Ihr OpenOlat nicht bei frentix, schalten Systemadministrator:innen ihn im Tab "Einstellungen" mit dem Schalter [Modul "Course Planner"](#enable_course_planner) selbst ein oder aus. Ist er eingeschaltet, zeigt der Bereich "Kurse" auf Wunsch auch die Produkte, siehe [Produkte in "Kurse"](#product_in_my_courses).

[Zum Seitenanfang ^](#module_course_planner)

---

## Tab Einstellungen {: #tab_course_planner}

Im Tab "Einstellungen" schalten Systemadministrator:innen den Course Planner ein und legen fest, mit welchen Voreinstellungen neue Kurse und Durchführungen starten. Sie finden ihn in der System-Administration unter: `Administration > Module > Course Planner`. Neben "Einstellungen" erscheinen die Tabs "Kursplaner:in", "Elementtypen" und "Reports über REST", sobald das Modul eingeschaltet ist.

Fünf Einstiege öffnen dieselbe Liste der Produkte und Durchführungen:

* `Kurse > Bildungsprodukte` für Teilnehmer:innen
* `Coaching > Bildungsprodukte` für Betreuer:innen und Kursbesitzer:innen
* `Coaching > Personen > "Person" > Bildungsprodukte` als Betreuer:in oder Kursbesitzer:in
* derselbe Weg `Coaching > Personen > "Person" > Bildungsprodukte` als Linienvorgesetzte:r oder Ausbildungsverantwortliche:r
* `Benutzerverwaltung > "Person" > Bildungsprodukte` für Benutzerverwalter:innen, Rollenverwalter:innen, Administrator:innen und Principals

Den ersten Einstieg, `Kurse > Bildungsprodukte`, schaltet die Option [Produkte in "Kurse"](#product_in_my_courses) ein oder aus.

![Fünf Einstiege führen auf dieselbe Liste der Durchführungen, ein Klick auf den Titel öffnet ihre Struktur.](assets/modules_course_planner_entry_points_v1_de.svg){ class="shadow lightbox" title="Einstiege in die Liste der Durchführungen" }

### Moduleinstellungen {: #module_settings}

#### Modul "Course Planner" {: #enable_course_planner }

Dieser Schalter schaltet das gesamte Modul ein oder aus. Ist er ausgeschaltet, blendet OpenOlat die übrigen Einstellungen dieses Tabs und die Tabs "Kursplaner:in", "Elementtypen" und "Reports über REST" aus.

#### Produkte in "Kurse" {: #product_in_my_courses }

Alle Teilnehmer:innen finden in der Hauptnavigation den Bereich "Kurse". Ist die Option Produkte in "Kurse" unter "Option aktivieren" gewählt, zeigt dieser Bereich den Teilnehmer:innen auch ihre Produkte.

### Konfiguration {: #configuration_section}

#### Verknüpfte Taxonomien {: #linked_taxonomies }

Von den im Modul "Taxonomie" erstellten Taxonomien können hier diejenigen ausgewählt werden, die auch im Course Planner verfügbar sein sollen.

!!! tip "Tipp"

    Die hier gewählten Taxonomien sollten die gleichen sein, wie die im Katalog verwendeten. Nur dann kann im Katalog auch nach diesen Taxonomien gesucht werden.

### Standardeinstellungen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9756)" }](https://track.frentix.com/issue/OO-9756){:target="_blank"} {: #default_settings}

Neue Kurse und Durchführungen starten mit den Werten, die Sie hier einmal festlegen. Wer sie anlegt, muss sie nicht einzeln nachziehen. Die Standardwerte gelten für Kurse und Durchführungen, die nach der Änderung neu angelegt werden.

![Standardeinstellungen mit dem Verwendungszweck für neue Kurse, den Optionen für die Infoseite und den Rollen für Lernen Sie Ihre Dozent:innen kennen](assets/modules_course_planner_settings_v1_de.png){ class="shadow lightbox" title="Tab Einstellungen im Modul Course Planner · 2026.10.09" }

#### Verwendungszweck für neue Kurse {: #default_purpose_new_courses }

Ein Kurs ist entweder eigenständig oder für die Einbindung in ein Produkt vorgesehen. Hier legen Sie fest, welcher Verwendungszweck für einen neuen Kurs vorgewählt ist.<br>
**Eigenständig**: Ein eigenständiger Kurs besitzt eine eigene Mitgliederverwaltung. Wie Teilnehmer:innen Zugang erhalten, legt im Kurs die Einstellung "Zugang für Teilnehmer:innen" im Tab "Freigabe" fest: Mit "Privat" tragen zum Beispiel Kursbesitzer:innen sie als Mitglied ein, mit "Buchbare und offene Angebote" buchen sie den Kurs selbst, etwa mit einem Zugangscode oder über den Katalog ([Zugangskonfiguration / Freigabe](../../manual_user/learningresources/Access_configuration.de.md)).<br>
**Verwendung im Course Planner**: Wird der Kurs in ein Produkt eingebunden, vergibt und verwaltet der Course Planner die Mitgliedschaften. Der Kurs benötigt dann keine zweite, eigenständige Mitgliederverwaltung.

!!! tip "Tipp"

    Wird der Course Planner umfassend eingesetzt, empfiehlt sich hier die Einstellung "Verwendung im Course Planner".

#### Auf Infoseite anzeigen {: #default_display_on_info_page}

Hier legen Sie fest, welche Abschnitte die Infoseite einer neuen Durchführung zeigt: "Gliederung", "Termine", "Lernen Sie Ihre Dozent:innen kennen" und "Zertifikat". Standardmässig sind alle vier Optionen gewählt. Für "Kreditpunkte" gibt es keinen Standardwert, die Option wird an jeder Durchführung einzeln gewählt.<br>
"Lernen Sie Ihre Dozent:innen kennen" gilt für neue Durchführungen als gewählt, solange unter "Als Dozent:innen angezeigte Mitglieder" mindestens eine Rolle gewählt ist. Sollen neue Durchführungen ohne diesen Abschnitt starten, wählen Sie dort keine Rolle.

#### Als Dozent:innen angezeigte Mitglieder {: #default_taught_by}

Hier legen Sie fest, welche Rollen eine neue Durchführung im Abschnitt "Lernen Sie Ihre Dozent:innen kennen" zeigt: "Dozierende der Termine", "Betreuer:innen" oder "Kursbesitzer:innen". Dieselben Rollen sind vorgewählt, wenn jemand an einer bestehenden Durchführung "Lernen Sie Ihre Dozent:innen kennen" neu auswählt. Standardmässig sind "Dozierende der Termine" und "Betreuer:innen" gewählt.<br>
Wie die Anzeigeeinstellungen einer einzelnen Durchführung geändert werden, beschreibt [Course Planner: Durchführungen](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Infos.de.md#tab_settings_infos).

!!! info "Standardwerte für die Infoseite wirken nur auf neue Durchführungen"

    Die beiden Standardwerte für die Infoseite gelten für Durchführungen und Elemente, die nach der Änderung angelegt werden. Bestehende Durchführungen behalten ihre eigene Einstellung, und eine Kopie übernimmt die Einstellung der Vorlage. Kurse übernehmen diese Werte nicht, ihre Standardwerte für die Infoseite legen Sie im [Modul Kurs](Modules_Course.de.md#default_settings) fest.

[Zum Seitenanfang ^](#module_course_planner)

---

## Tab Kursplaner:in {: #tab_course_planner_role}

Im Tab "Kursplaner:in" legen Sie fest, was Kursplaner:innen im Course Planner über die Mitglieder ihrer Produkte sehen: welche Spalten ihre Reports enthalten und ob sie die Kreditpunkte einer Person lesen. Der Tab zeigt oben die "Organisationsrolle" mit dem festen Wert "Kursplaner:in", darunter die Liste "Rechte". Er erscheint, sobald das Modul eingeschaltet ist.

### Rechte [:octicons-tag-16:{ title="ab Release 21.2 (OO-9985)" }](https://track.frentix.com/issue/OO-9985){:target="_blank"} {: #user_overview }

Die Liste "Rechte" führt drei Häkchen: "Kursfortschritt und Status anzeigen", "Termine und Absenzen anzeigen" und "Kreditpunkte anzeigen". Standardmässig sind die ersten beiden gesetzt, "Kreditpunkte anzeigen" nicht.

Die ersten beiden Rechte bestimmen, welche Spalten der [Report Buchungsaufträge](../../manual_user/area_modules/Reports_BookingOrders.de.md) im Course Planner enthält:

- **Kursfortschritt und Status anzeigen**: die Spalten von "Punkte" bis "Letzter Besuch", darunter "Erfolgsstatus", "Fortschritt" und "Zertifikat".
- **Termine und Absenzen anzeigen**: die Spalten "Einheiten", "Anwesend", "Unentschuldigt", "Entschuldigt" und "Dispensiert".

Ist eines der beiden Rechte nicht gewählt, fehlen seine Spalten in allen Reports der Kategorie Buchungsaufträge.

Ist "Kreditpunkte anzeigen" gesetzt, sehen Kursplaner:innen unter `Course Planner > Personen` in der Detailansicht einer Person den Tab "Kreditpunkte" und lesen dort ihre Kreditpunkte. Voraussetzung ist das eingeschaltete [Modul Kreditpunkte](e-Assessment_Credit_Points.de.md). Ohne Häkchen fehlt der Tab. Produktbesitzer:innen ohne die Rolle Kursplaner:in sehen den Tab auch mit Häkchen nicht. Das Häkchen gilt nur im Course Planner; das gleichnamige Recht für Betreuende im Coaching setzen Sie an der Organisation oder an einer Rolle. Mehr dazu unter [Course Planner: Personen](../../manual_user/area_modules/Course_Planner_People.de.md#tab_credit_points).

[Zum Seitenanfang ^](#module_course_planner)

---
## Tab Elementtypen {: #tab_element_types}

### Übersicht der Elementtypen [:octicons-tag-16:{ title="ab Release 21.0 (OO-8924)" }](https://track.frentix.com/issue/OO-8924){:target="_blank"} {: #element_types_overview}

Elementtypen definieren, welche Elemente ein Produkt enthalten kann und geben diesen Elementen eine Bedeutung. Beim Anlegen der Elementtypen kann eine hierarchische Struktur abgebildet werden. Ein Beispiel für ein hierarchisches Produkt: Ein Lehrgang enthält Semester, ein Semester enthält Module, ein Modul enthält Kurse.

Die Übersichtstabelle zeigt alle angelegten Elementtypen. Ein Elementtyp wird über das :o_icon_o_icon_edit:-Symbol bearbeitet. Über das Mehr-Menü (⋮) der Zeile kopieren oder löschen Sie den Typ.

**Tabellenspalten:**

| Spalte | Bedeutung |
|---|---|
| Titel | Der Name des Elementtyps |
| Kennzeichen | Der eindeutige Wert, der den Elementtyp von gleichnamigen Typen unterscheidet |
| Status | Ob der Typ für neue Elemente zur Auswahl steht: "Aktiv" oder "Inaktiv" |
| Verwendung als | Funktion des Elementtyps im Produkt: "Durchführung", "Element" oder "Durchführung oder Element (legacy)" |
| Unterelemente | Ob Elemente dieses Typs Unterelemente enthalten können |
| Inhalt | Welchen Kursinhalt Elemente dieses Typs tragen: "Kein Inhalt", "Einzelkurs" oder "Kurs-Bundle" |
| #Verwendungen | Anzahl der im System vorhandenen Elemente dieses Typs |
| #Eltern | Anzahl übergeordneter Elementtypen, die diesen Typ als Kindelement zulassen |
| #Kinder | Anzahl der Elementtypen, die als Kindelemente dieses Typs definiert sind |

![Übersichtstabelle der Elementtypen mit Verwendung, Unterelementen, Inhalt und Anzahl Verwendungen, darüber die Buttons zum Erstellen neuer Typen](assets/modules_course_planner_element_types_v2_de.png){ class="shadow lightbox" title="Tab Elementtypen im Modul Course Planner · 2026.10.09" }


[Zum Seitenanfang ^](#module_course_planner)

---


### Elementtyp erstellen und bearbeiten {: #create_element_types}

Zwei Buttons legen neue Elementtypen an: "Typ für Durchführung erstellen" und "Typ für Element erstellen". Die Wahl des Buttons bestimmt die Verwendung des Typs und lässt sich im Dialog nicht mehr ändern. Einen bestehenden Typ öffnen Sie über das :o_icon_o_icon_edit:-Symbol.

![Titel, Kennzeichen, Beschreibung, die Features und die Konfiguration von Unterelementen und Inhalt eines neuen Typs für Durchführungen](assets/modules_course_planner_element_type_create_v1_de.png){ class="shadow lightbox" title="Dialog Typ für Durchführung erstellen" }

#### Titel (Pflichtfeld) {: #element_type_title }

Der Name des Elementtyps, der bei der Auswahl beim Anlegen eines Elements angezeigt wird.

#### Kennzeichen (Pflichtfeld) {: #element_type_identifier }

Ein eindeutiger Wert, der Elemente mit gleichem Titel unterscheidet. Erscheint bei der Erstellung eines neuen Elements als Auswahloption.

#### CSS-Klasse {: #element_type_css_class }

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Erstellung eigener Layouts.

Über das Feld "CSS-Klasse" hinterlegen Sie ein eigenes Layout für Elemente dieses Typs.

#### Beschreibung {: #element_type_description }

Erklärender Text zum Elementtyp.

#### Features {: #element_type_features }

* **Absenzmanagement**: Kursplaner:innen erhalten auf Elementen dieses Typs den Tab "Absenzen" und können die Absenzen aller Teilnehmer:innen einsehen. Voraussetzung: Das [Modul Termine und Absenzen](Modules_Events_and_Absences.de.md) ist eingeschaltet.
* **Stundenplan**: Vereint alle Kurskalender-Termine der dem Produkt-Element zugeordneten Kurse.
* **Fortschritt**: Zeigt den Lernfortschritt in Lernpfadkursen als Kreisdiagramm. Bei mehreren Unterelementen wird der Durchschnitt der Unterelemente berechnet.

### Konfiguration {: #configuration }

Im Abschnitt "Konfiguration" legen Sie die Struktur fest.

#### Verwendung als {: #for_use_as }

Zeigt die Funktion von Elementen dieses Typs im Produkt. Der Wert ergibt sich aus dem gewählten Button und ist nicht editierbar.<br>
**Durchführung**: Elemente dieses Typs sind Durchführungen (das oberste Elternelement direkt unter dem Produkt). Sie verfügen über einen Durchführungszeitraum und sind der Ausgangspunkt für Automatisierungsregeln.<br>
**Element**: Elemente dieses Typs sind Unterelemente unterhalb einer Durchführung und haben keinen eigenen Durchführungszeitraum.<br>
**Durchführung oder Element (legacy)**: Elemente dieses Typs können sowohl als Durchführung als auch als Unterelement verwendet werden. Diesen Wert tragen bestehende Produktstrukturen; für neue Typen steht er nicht zur Wahl.

#### Unterelemente {: #subelements }

* **Nein**: Elemente dieses Typs stehen eigenständig, ohne Unterelemente.
* **Ja**: Elemente dieses Typs können Unterelemente enthalten.

#### Inhalt {: #content }

* **Kein Inhalt**: Das Element trägt keinen Kurs. Es ist ein reines Strukturelement, vergleichbar mit dem Kursbaustein "Struktur".
* **Einzelkurs**: Das Element hat genau einen Kurs.
* **Kurs-Bundle**: Das Element kann mehrere Kurse haben.

#### Elternelemente und Kindelemente {: #parent_and_child_elements }

Bei einem bestehenden Typ bestimmen Sie hier, unter welchen Typen er eingesetzt werden darf und welche Typen ihm untergeordnet werden können. So entsteht die Hierarchie eines Produkts.

#### Status {: #status }

* **Aktiv**: Der Typ steht beim Anlegen neuer Elemente zur Auswahl.
* **Inaktiv**: Der Typ ist ausgeblendet und steht für neue Elemente nicht mehr zur Auswahl. Bestehende Elemente dieses Typs bleiben erhalten.


[Zum Seitenanfang ^](#module_course_planner)

---


### Automatisierungsregeln je Elementtyp [:octicons-tag-16:{ title="ab Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452){:target="_blank"} {: #automation_rules}

Für jeden Elementtyp lassen sich Automatisierungsregeln hinterlegen. Diese Regeln gelten als Vorlage für alle Elemente dieses Typs: Elemente können die Vorlage übernehmen oder individuell überschreiben (siehe [Automatisierung in den Einstellungen einer Durchführung](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation)).

**Automatisierungsregeln konfigurieren**

Öffnen Sie den gewünschten Elementtyp über das :o_icon_o_icon_edit:-Symbol und schalten Sie im Abschnitt "Automatisierung" den Schalter "Automatisierung" ein. Die Tabelle darunter zeigt die Regeln des Elementtyps. Neue Regeln lassen sich nicht hinzufügen: Sie schalten jede Regel in der Spalte "Regel" ein oder aus. Die Bedingung einer Regel, etwa Auslöser und relatives Datum, passen Sie über das Mehr-Menü (⋮) der Zeile mit "Automationsregel bearbeiten" an. Die Tabs über der Tabelle grenzen sie ein: "Alle" zeigt jede Regel, "Relevant" nur die eingeschalteten, "Durchführung" oder "Element" und "Inhalt" die Regeln des jeweiligen Kontexts.

Bei Elementtypen mit der Verwendung "Durchführung oder Element (legacy)" zeigt der Abschnitt nur einen Hinweis. Durchführungen und Elemente dieses Typs lassen sich nicht automatisieren. Wer eine Durchführung automatisieren will, weist ihr einen Elementtyp mit der Verwendung "Durchführung" zu, bei einem Element einen mit der Verwendung "Element".

![Schalter Automatisierung eingeschaltet, Regeltabelle mit je einem Schalter pro Regel in der Spalte Regel](assets/modules_course_planner_element_type_automation_v1_de.png){ class="shadow lightbox" title="Abschnitt Automatisierung im Dialog eines Elementtyps" }

Die Spalten der Tabelle beschreiben jede Regel:

* **Kontext**: Worauf die Regel wirkt. "Durchführung" oder "Element" steht für das Objekt selbst, "Inhalt" für seine Kurse.
* **Automatisierung**: Was die Regel tut. "Statusänderung" setzt den Status auf den Wert der Spalte "Zielstatus", "Instanziierung" erstellt Kurse aus den Vorlagen der Durchführung oder des Elements.
* **Bedingung**: Wann die Regel greift. Im Dialog "Automatisierungsregel bearbeiten" wählen Sie dafür einen "Auslöser":
  * **Bei Statuswechsel**: Die Regel greift, sobald die Durchführung oder das Element einen der Status unter "Bei Status" hat.
  * **Zeitgesteuert**: Die Regel greift zum Zeitpunkt, den Sie unter "Relatives Datum" vor oder nach dem Beginn oder Ende des Durchführungszeitraums festlegen. "Nur wenn aktueller Status" beschränkt sie auf bestimmte Status.

Kontext, Automatisierung und Zielstatus einer Regel stehen fest, im Dialog ändern Sie nur die Bedingung. Die eingeschalteten Regeln laufen einmal täglich.


[Zum Seitenanfang ^](#module_course_planner)

---

## Tab Reports über REST [:octicons-tag-16:{ title="ab Release 21.2 (OO-10065)" }](https://track.frentix.com/issue/OO-10065){:target="_blank"} {: #tab_reports_rest}

Ein externes System, etwa eine Software, die Buchungen an das CRM weitergibt, holt die Reports des Course Planners regelmässig ab und braucht dafür nur Lesezugriff. Im Tab "Reports über REST" legen Systemadministrator:innen fest, welche Konten solcher Systeme die Reports des Course Planners über die REST-API starten. Ein Konto in dieser Liste erhält die Daten aller Produkte und [Zertifikatsprogramme](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md) des gesamten Systems und arbeitet ausschliesslich über die REST-API. Der Tab erscheint, sobald das Modul eingeschaltet ist.

Administrator:innen, Kursplaner:innen, Produktbesitzer:innen und Principals starten die Reports über die REST-API ohne Eintrag in dieser Liste. Sie arbeiten mit ihren eigenen Rechten und erhalten die Daten, die sie in OpenOlat sehen.

![Konten externer Systeme und Personen mit Reportrechten starten die Reports über die REST-API und erhalten unterschiedliche Daten](assets/modules_course_planner_reports_rest_v1_de.svg){ class="shadow lightbox" title="Reports des Course Planners über die REST-API · 2026.12.17" }

### Liste der Konten {: #reports_rest_list}

Die Liste zeigt je Konto "Nachname", "Vorname", "Benutzername", "E-Mail" und "Hinzugefügt am". Solange niemand eingetragen ist, steht dort "Es wurden noch keine Benutzer:innen hinzugefügt."

### Konten hinzufügen {: #reports_rest_add}

Mit dem Button "Benutzer:innen hinzufügen" öffnen Sie den Dialog "Benutzer:innen auswählen" und wählen ein oder mehrere Konten. OpenOlat nimmt ein Konto auf, wenn es sich ausschliesslich mit einem API-Schlüssel (in der Oberfläche "API-Key") anmeldet und als einzige Rolle Benutzer:in hat. Diese Regel schützt Personen vor dem Verlust ihres Zugangs: Ein Konto in dieser Liste meldet sich nur noch mit seinem API-Schlüssel an der REST-API an, die Anmeldung im Browser und über WebDAV ist gesperrt. Ein externes System erhält deshalb ein eigenes Konto, wie unter [Externes System anbinden](#reports_rest_connect) beschrieben. Beim Hinzufügen beendet OpenOlat die offenen Sitzungen des Kontos.

Ein Konto mit einer anderen Anmeldung oder einer weiteren Rolle weist OpenOlat ab und nennt den Grund:

- **Anmeldung**: "Nicht hinzugefügt: ... Diese Benutzer:innen haben ein Passwort oder eine andere Anmeldung als einen API-Key und würden den Zugang zu OpenOlat verlieren."
- **Rolle**: "Nicht hinzugefügt: ... Diese Benutzer:innen haben weitere Rollen und würden den Zugang zu OpenOlat verlieren."

### Konten entfernen {: #reports_rest_remove}

Ein Konto entfernen Sie mit "Entfernen" in seiner Zeile, mehrere gewählte Konten mit dem Button "Entfernen" unter der Liste. Der Dialog "Benutzer:innen entfernen" fragt: "Wollen Sie die gewählten Benutzer:innen aus der Liste entfernen? Sie können danach keine Reports mehr über die REST-API starten." Beim Entfernen löscht OpenOlat die Reports, die das Konto über die REST-API erzeugt hat. Danach gelten für das Konto wieder dieselben Anmelderegeln wie für alle Benutzer:innen.

### Externes System anbinden {: #reports_rest_connect}

So erhält ein externes System Zugang zu den Reports des Course Planners. Voraussetzung ist die eingeschaltete [REST-API](REST_API.de.md).

1. Legen Sie in der Benutzerverwaltung mit "Konto erstellen" ein Konto für das externe System an, siehe [Einzelnes Konto erstellen](../usermanagement/Create_User.de.md#create_account). Entfernen Sie bei "OpenOlat-Passwort" das Häkchen bei "anlegen". Das neue Konto erhält die Rolle Benutzer:in; belassen Sie es bei dieser einzigen Rolle.<br>
`Benutzerverwaltung > Kontosuche`
2. Öffnen Sie im Konto den Tab "Authentifizierungen", und erzeugen Sie mit "API-Key hinzufügen" einen API-Schlüssel. OpenOlat zeigt den Schlüssel nur einmal an. Übergeben Sie ihn dem externen System. Mehr dazu: [REST-API: API-Schlüssel für REST-Zugriff](REST_API.de.md#api_key)<br>
`Benutzerverwaltung > "Konto der Person" > Tab "Authentifizierungen"`
3. Öffnen Sie den Tab "Reports über REST", und nehmen Sie das Konto mit "Benutzer:innen hinzufügen" auf:<br>
`Administration > Module > Course Planner > Tab "Reports über REST"`

Das externe System startet mit diesem Schlüssel die Reports des Course Planners. Seine Reports stehen nur ihm selbst über die REST-API zur Verfügung, der Bereich "Generierter Report" im Course Planner zeigt die Reports aus der Oberfläche. OpenOlat löscht einen Report über die REST-API 2 Tage nach seinem Start. Ein Konto führt höchstens 3 Reports gleichzeitig aus; einen weiteren startet es, sobald einer davon fertig ist. Die Konten dieser Liste erhalten ausschliesslich die Reports des Course Planners.

Welche Endpunkte die REST-API für die Reports anbietet, beschreibt ihre Dokumentation, siehe [REST-API: Dokumentation](REST_API.de.md#documentation).

[Zum Seitenanfang ^](#module_course_planner)

---

## Daten in den Course Planner importieren [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9083)" }](https://track.frentix.com/issue/OO-9083){:target="_blank"} {: #import}

Wer einen Course Planner mit vielen Produkten und Durchführungen aufbaut oder in grosser Zahl aktualisiert, muss sie nicht einzeln erfassen: Kursplaner:innen und Administrator:innen lesen Produkte, Durchführungen, Benutzer:innen und Mitgliedschaften mit dem Import-Assistenten aus einer Excel-Datei ein. Der Import ist keine Einstellung der System-Administration. Den Assistenten starten Sie auf der Einstiegsseite des Course Planners über das Mehr-Menü (⋮) oben rechts mit dem Eintrag "Importieren".

Wie der Assistent die Datei Schritt für Schritt prüft und was er anlegt oder ändert, beschreibt im Benutzerhandbuch die Seite [Course Planner: Import / Export](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md). Alle Fehler- und Warnungsmeldungen sowie die Feldregeln der Excel-Datei listet die [Course Planner: Import/Export - Referenz](../../manual_user/area_modules/Course_Planner_Import_Export_Reference.de.md).

[Zum Seitenanfang ^](#module_course_planner)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Durchführungen: Einstellungen - Infos >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Infos.de.md)<br>
[Durchführungen: Einstellungen - Automatisierung >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md)<br>
[Modul Kurs >](Modules_Course.de.md)<br>
[Reports: Buchungsaufträge >](../../manual_user/area_modules/Reports_BookingOrders.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](e-Assessment_Credit_Points.de.md)<br>
[Course Planner: Personen >](../../manual_user/area_modules/Course_Planner_People.de.md)<br>
[Modul Termine und Absenzen >](Modules_Events_and_Absences.de.md)<br>
[REST-API >](REST_API.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Konto erstellen >](../usermanagement/Create_User.de.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md)<br>
[Course Planner: Import/Export - Referenz >](../../manual_user/area_modules/Course_Planner_Import_Export_Reference.de.md)

**Weiterführend**<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)<br>
[Course Planner: Produkte >](../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)

[Zum Seitenanfang ^](#module_course_planner)


