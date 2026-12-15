# Modul Kurs {: #course}


Im Modul Kurs legen Sie als Systemadministrator:in fest, welche Kursoptionen systemweit zur Verfügung stehen und mit welchen Voreinstellungen neue Kurse starten. Sie finden es in der System-Administration unter:<br>
`Administration > Module > Kurs`

## Steckbrief

Name | Kurs
---------|----------
Verfügbar seit | Release 11.4.2 (2017)
Steuert | Kursoptionen und Voreinstellungen neuer Kurse, etwa den [Tab "Nutzungsbedingungen"](../../manual_user/learningresources/Course_Settings_Disclaimer.de.md) in den Kurseinstellungen

## Tab Einstellungen {: #settings}

Die Kursoptionen legen Sie unter "Moduleinstellungen" fest, die Voreinstellungen für neue Kurse unter "Standardeinstellungen". Der dritte Abschnitt, "Kursbezogene Konfiguration", enthält Links in andere Menüs.

### Moduleinstellungen {: #module_settings}

#### Kursoption aktivieren {: #enable_course_option}

Die Option "Kursbezogene Nutzungsbedingungen und Datenschutzerklärung" gibt Kursbesitzer:innen in den Kurseinstellungen den [Tab "Nutzungsbedingungen"](../../manual_user/learningresources/Course_Settings_Disclaimer.de.md). Dort legen sie Nutzungsbedingungen und eine Datenschutzerklärung fest, die Teilnehmer:innen vor dem Kursbesuch bestätigen.

#### Bewertungsoption aktivieren {: #enable_assessment_option}

Die [bewertbaren Kursbausteine](../../manual_user/learningresources/Assessment_of_course_modules.de.md) haben zwei gemeinsame Eigenschaften, die Sie hier systemweit einstellen:<br>
**Infobox beim Start anzeigen (nur für Test):** Der Kursbaustein "Test" zeigt vor dem Start eine Infobox.<br>
**Bewertungsverlauf anzeigen:** Teilnehmer:innen sehen in bewertbaren Kursbausteinen den Verlauf ihrer Bewertung.

### Standardeinstellungen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9756)" }](https://track.frentix.com/issue/OO-9756){:target="_blank"} {: #default_settings}

Wer neue Kurse anlegt, startet mit den Werten, die hier gesetzt sind, und muss sie nicht in jedem Kurs nachziehen. Die Standardeinstellungen gelten für Kurse, die nach der Änderung neu erstellt werden. Bestehende Kurse behalten ihre Einstellungen, und eine Kopie übernimmt die Einstellungen des Originals.

![Optionen unter Auf Infoseite anzeigen und die Rollen, die neue Kurse als Dozierende anzeigen](assets/modules_course_settings_v2_de.png){ class="shadow lightbox" title="Tab Einstellungen im Modul Kurs · 2026.10.09" }

#### Durchführungszeitraum {: #execution_period}

Hier legen Sie fest, welcher Durchführungszeitraum beim Erstellen eines neuen Kurses vorgewählt ist: "Jederzeit", "Zeitabschnitt", "Beginn- und Enddatum" oder "Eintägig".

!!! tip "Tipp"

    Ist "Zeitabschnitt" gewählt, bestimmen Sie in der System-Administration unter `Administration > Module > Zeitabschnitte` mit "Als Standard für Kurse festlegen", welcher Zeitabschnitt vorgewählt ist.

#### Standard Kursdesign {: #default_course_design}

Hier legen Sie fest, welches Kursdesign beim Erstellen eines neuen Kurses vorgewählt ist: "Mit Lernpfad", "Mit Lernfortschritt" oder "Klassisch".

#### Leistungsnachweis den Teilnehmer:innen anzeigen {: #efficiency_statement}

Hier legen Sie fest, ob der Leistungsnachweis in neuen Kursen eingeschaltet ist. Kursbesitzer:innen ändern die Einstellung je Kurs im [Tab "Bewertung"](../../manual_user/learningresources/Course_Settings_Assessment/index.de.md#section_evidence_of_achievements) der Kurseinstellungen.

#### Auf Infoseite anzeigen {: #default_display_on_info_page}

Hier legen Sie fest, welche Abschnitte die Infoseite eines neuen Kurses zeigt: "Termine", "Lernen Sie Ihre Dozent:innen kennen" und "Zertifikat". Standardmässig sind alle drei Optionen gewählt. Für "Kreditpunkte" gibt es keinen Standardwert, die Option wird in jedem Kurs einzeln gewählt.<br>
"Lernen Sie Ihre Dozent:innen kennen" gilt für neue Kurse als gewählt, solange unter "Als Dozent:innen angezeigte Mitglieder" mindestens eine Rolle gewählt ist. Sollen neue Kurse ohne diesen Abschnitt starten, wählen Sie dort keine Rolle.

#### Als Dozent:innen angezeigte Mitglieder {: #default_taught_by}

Hier legen Sie fest, welche Rollen ein neuer Kurs im Abschnitt "Lernen Sie Ihre Dozent:innen kennen" zeigt: "Dozierende der Termine", "Betreuer:innen" oder "Kursbesitzer:innen". Dieselben Rollen sind vorgewählt, wenn jemand in einem bestehenden Kurs "Lernen Sie Ihre Dozent:innen kennen" neu auswählt. Standardmässig sind "Dozierende der Termine" und "Betreuer:innen" gewählt.<br>
Wie Kursbesitzer:innen die Anzeigeeinstellungen eines einzelnen Kurses ändern, beschreibt [Kurseinstellungen - Tab Info](../../manual_user/learningresources/Course_Settings_Info.de.md#display_settings). Für Durchführungen im Course Planner gelten eigene Standardwerte, siehe [Modul Course Planner](Modules_Course_Planner.de.md#default_settings).

### Kursbezogene Konfiguration {: #course_related_configuration}

Zwei Links führen zu Einstellungen, die Kurse betreffen, aber in anderen Menüs der System-Administration liegen:

- **Einladung externe Benutzer:innen**: Der Link "Login > Anonyme und externe Benutzer:innen" öffnet die Einstellungen für [Anonyme Gäste und externe Benutzer:innen](Guest_and_invitation.de.md#externals).
- **Verwendungszweck für neue Kurse**: Der Link "Module > Course Planner" öffnet den [Verwendungszweck für neue Kurse](Modules_Course_Planner.de.md#default_purpose_new_courses) im Modul Course Planner.

[Zum Seitenanfang ^](#course)

---


## Tab Durchführungsformate [:octicons-tag-16:{ title="ab Release 15.4 (OO-5236)" }](https://track.frentix.com/issue/OO-5236){:target="_blank"} {: #implementation_formats}

Mit Durchführungsformaten ordnen Kursbesitzer:innen ihre Kurse ein, zum Beispiel als "Präsenzveranstaltung", "Selbststudium" oder "Blended Learning". Die Formate, die Sie hier anlegen, stehen in jedem Kurs zur Wahl unter:<br>
`Kurs > Administration > Einstellungen > Tab "Metadaten"`

![Liste der Durchführungsformate mit Identifikator, Übersetzung, CSS Klasse und Anzahl Kurse](assets/modules_course_implementation_formats_v1_de.png){ class="shadow lightbox" title="Tab Durchführungsformate im Modul Kurs" }

[Zum Seitenanfang ^](#course)

---


## Tab Farbkategorien [:octicons-tag-16:{ title="ab Release 16.0 (OO-5544)" }](https://track.frentix.com/issue/OO-5544){:target="_blank"} {: #color_categories}

Mit Farbkategorien gestalten Autor:innen die Kursbausteine farbig. Jede Farbkategorie, die Sie hier anlegen, trägt im Feld "CSS Klasse" den Namen einer CSS-Klasse. Die Farbe selbst legt das Theme der Instanz für diese Klasse fest. Die mitgelieferten Farbkategorien verwenden Klassen, die das Standard-Theme schon definiert; eine neue Klasse braucht eine Anpassung des Themes. Autor:innen wählen sie im Kurseditor im Tab "Layout" eines Kursbausteins.

![Liste der Farbkategorien mit Identifikator, Übersetzung und CSS Klasse](assets/modules_course_color_categories_v1_de.png){ class="shadow lightbox" title="Tab Farbkategorien im Modul Kurs" }

[Zum Seitenanfang ^](#course)

---

## Tab Stil Bilder {: #style_images}

Die Bilder, die hier aufgelistet sind, verwenden Autor:innen im Kurseditor im Tab "Layout" für die Kopfzeile eines Kursbausteins. Mit einer Farbkategorie färben sie das Bild unterschiedlich ein.

![Bibliothek der Stil Bilder für die Gestaltung der Kursbausteine](assets/modules_course_style_images_v1_de.png){ class="shadow lightbox" title="Tab Stil Bilder im Modul Kurs" }

[Zum Seitenanfang ^](#course)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kurseinstellungen - Tab Nutzungsbedingungen >](../../manual_user/learningresources/Course_Settings_Disclaimer.de.md)<br>
[Bewertung von Kursbausteinen >](../../manual_user/learningresources/Assessment_of_course_modules.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../../manual_user/learningresources/Course_Settings_Assessment/index.de.md)<br>
[Kurseinstellungen - Tab Info >](../../manual_user/learningresources/Course_Settings_Info.de.md)<br>
[Modul Course Planner >](Modules_Course_Planner.de.md)<br>
[Anonyme Gäste und externe Benutzer:innen >](Guest_and_invitation.de.md)

**Weiterführend**<br>
[Modul Zeitabschnitte >](Modules_Time_Period.de.md)<br>
[Allgemeine Funktionen: Infoseite >](../../manual_user/learningresources/General_Functions_Infopage/index.de.md)

[Zum Seitenanfang ^](#course)

