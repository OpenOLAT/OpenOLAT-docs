# Modul Kurs {: #course}

## Steckbrief

Name | Kurs
---------|----------
Verfügbar seit | Release 11.4.2 (2017)
Steuert | Kursoptionen und Voreinstellungen neuer Kurse, etwa den [Tab "Nutzungsbedingungen"](../../manual_user/learningresources/Course_Settings_Disclaimer.de.md) in den Kurseinstellungen, sowie die [Farbkategorien](#color_categories) für Kurse und Kursbausteine

## Wozu dient das Modul "Kurs"? {: #purpose}

Im Modul Kurs legen Sie als Systemadministrator:in fest, welche Kursoptionen systemweit zur Verfügung stehen und mit welchen Voreinstellungen neue Kurse starten. Sie finden es in der System-Administration unter:<br>
`Administration > Module > Kurs`

Über der Ansicht stehen vier Schaltflächen nebeneinander, die Segmente "Einstellungen", "Durchführungsformate", "Farbkategorien" und "Stil Bilder". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## Einstellungen {: #settings}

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

![Optionen unter Auf Infoseite anzeigen und die Rollen, die neue Kurse als Dozierende anzeigen](assets/modules_course_settings_v2_de.png){ class="shadow lightbox" title="Segment Einstellungen im Modul Kurs · 2026.10.09" }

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


## Durchführungsformate [:octicons-tag-16:{ title="ab Release 15.4 (OO-5236)" }](https://track.frentix.com/issue/OO-5236){:target="_blank"} {: #implementation_formats}

Mit Durchführungsformaten ordnen Kursbesitzer:innen ihre Kurse ein, zum Beispiel als "Präsenzveranstaltung", "Selbststudium" oder "Blended Learning". Die Formate, die Sie hier anlegen, stehen in jedem Kurs zur Wahl unter:<br>
`Kurs > Administration > Einstellungen > Tab "Metadaten"`

![Liste der Durchführungsformate mit Identifikator, Übersetzung, CSS Klasse und Anzahl Kurse](assets/modules_course_implementation_formats_v1_de.png){ class="shadow lightbox" title="Segment Durchführungsformate im Modul Kurs" }

[Zum Seitenanfang ^](#course)

---


## Farbkategorien [:octicons-tag-16:{ title="ab Release 16.0 (OO-5544)" }](https://track.frentix.com/issue/OO-5544){:target="_blank"} {: #color_categories}

Mit Farbkategorien kennzeichnen Autor:innen Kursbausteine farbig, etwa damit zusammengehörige Bausteine als Gruppe erkennbar sind. Eine Farbkategorie ist eine Farbe mit einem Namen, den Sie hier festlegen. Autor:innen wählen sie im Kurseditor im [Tab "Layout"](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md#layout) eines Kursbausteins unter "Farbkategorie", als Vorgabe für den ganzen Kurs im Tab "Layout" der Kurseinstellungen. Ein Kursbaustein merkt sich seine Kategorie: Ändern Sie hier die Farbe einer Kategorie, zeigen alle Kursbausteine mit dieser Kategorie die neue Farbe.

Die Liste zeigt je Kategorie "Identifikator", "Übersetzung", "Status", "Farbe" und "CSS Klasse". Die CSS Klasse ist der technische Name, unter dem das Theme die Farbe darstellt; OpenOlat setzt sie passend zur gewählten Farbe. Mit den Pfeilen unter "Position" ändern Sie die Reihenfolge der Kategorien. Mit "Bearbeiten" öffnen Sie eine Kategorie. Kategorien, die Sie selbst angelegt haben, entfernen Sie mit "Löschen".

![Die acht mitgelieferten Farbkategorien mit Farbpunkt in der Farbe ihres Namens, CSS Klasse o_swatch_… und leerer Spalte Löschen](assets/modules_course_color_categories_v2_de.png){ class="shadow lightbox" title="Segment Farbkategorien im Modul Kurs · 2026.12.18" }

Eine neue Kategorie legen Sie mit "Kategorie hinzufügen" an. Pflichtfelder sind "Identifikator" und "Farbe". Unter dem Identifikator speichert OpenOlat die Kategorie; Sie legen ihn einmal beim Anlegen fest. Unter "Status" schalten Sie die Kategorie mit "Aktiviert" oder "Deaktiviert" ein oder aus. Eine deaktivierte Kategorie verschwindet aus der Auswahl der Autor:innen, und Kursbausteine mit dieser Kategorie erscheinen farblos. In den Feldern "Übersetzung" tragen Sie den Namen je Sprache ein, etwa unter "Übersetzung Deutsch (de)". Das Feld "Farbe" öffnet ein Raster mit jeder der 14 Farben der [Farbauswahl](../../manual_user/basic_concepts/Accessibility_Colors.de.md#color_chooser) und jeder Themefarbe in fünf Stufen, am Beispiel Blau "Blau sehr hell", "Blau hell", "Blau mittel", "Blau" und "Blau dunkel". Die Farben des Rasters gehören zu jedem [Theme](Customizing_Layout.de.md); die gewählte Farbe gilt deshalb sofort. Mit "Bearbeiten" öffnen Sie denselben Dialog als "Kategorie bearbeiten". [:octicons-tag-16:{ title="ab Release 21.2 (OO-9993)" }](https://track.frentix.com/issue/OO-9993)

![Farbraster des Felds Farbe mit fünf Stufen je Farbe, von sehr hell bis dunkel, rechts die vier Themefarben; gewählt ist Rot](assets/modules_course_color_categories_edit_v1_de.png){ class="shadow lightbox" title="Dialog Kategorie bearbeiten · 2026.12.17" }

Die acht mitgelieferten Kategorien tragen eine Farbe des Rasters, die zu ihrem Namen passt: "Dunkelblau" die Stufe "Blau dunkel", "Hellblau" die Stufe "Blau mittel", "Hellgrün" die Stufe "Grün mittel", "Dunkelgrün" die Stufe "Grün dunkel". "Violett", "Rot", "Orange" und "Gelb" tragen den Grundton ihrer Farbe.

Eine selbst angelegte Kategorie aus einem Release vor 21.2 kann eine eigene CSS Klasse tragen, die im Theme Ihrer Instanz festgelegt ist. Der Dialog zeigt diese Klasse unter "CSS Klasse" mit dem Hinweis "Die Kategorie behält diese CSS Klasse, bis Sie eine Farbe auswählen." Die Kategorie zeigt dann die Farbe, die das Theme für diese Klasse festlegt, und das Feld "Farbe" ist freiwillig. Wählen Sie eine Farbe, ersetzt sie die Klasse.

[Zum Seitenanfang ^](#course)

---

## Stil Bilder {: #style_images}

Die Bilder, die hier aufgelistet sind, verwenden Autor:innen im Kurseditor im Tab "Layout" für die Kopfzeile eines Kursbausteins. Mit einer Farbkategorie färben sie das Bild unterschiedlich ein.

![Bibliothek der Stil Bilder für die Gestaltung der Kursbausteine](assets/modules_course_style_images_v1_de.png){ class="shadow lightbox" title="Segment Stil Bilder im Modul Kurs" }

[Zum Seitenanfang ^](#course)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kurseinstellungen - Tab Nutzungsbedingungen >](../../manual_user/learningresources/Course_Settings_Disclaimer.de.md)<br>
[Bewertung von Kursbausteinen >](../../manual_user/learningresources/Assessment_of_course_modules.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../../manual_user/learningresources/Course_Settings_Assessment/index.de.md)<br>
[Kurseinstellungen - Tab Info >](../../manual_user/learningresources/Course_Settings_Info.de.md)<br>
[Modul Course Planner >](Modules_Course_Planner.de.md)<br>
[Anonyme Gäste und externe Benutzer:innen >](Guest_and_invitation.de.md)<br>
[Kursbausteine im Kurseditor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Barrierefreiheit: Farben >](../../manual_user/basic_concepts/Accessibility_Colors.de.md)<br>
[Customizing: Darstellung >](Customizing_Layout.de.md)

**Weiterführend**<br>
[Modul Zeitabschnitte >](Modules_Time_Period.de.md)<br>
[Allgemeine Funktionen: Infoseite >](../../manual_user/learningresources/General_Functions_Infopage/index.de.md)<br>
[Gestalterische Möglichkeiten von Kursen und Kursbausteinen >](../../manual_user/learningresources/Design_possibilities_of_courses_and_course_elements.de.md)

[Zum Seitenanfang ^](#course)

