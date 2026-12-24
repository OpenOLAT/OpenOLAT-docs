# Kurseinstellungen - Tab Metadaten {: #tab_metadata}

Im Tab "Metadaten" legen Sie fest, wie die Lernressource heisst und wie sie eingeordnet wird. Mit diesen Angaben finden Interessierte die Lernressource in Listen, im Katalog und in der Suche.

Der Tab "Metadaten" beschreibt, was die Lernressource ist. Der [Tab "Info"](../learningresources/Course_Settings_Info.de.md) beschreibt, wie sie sich Interessierten auf der Infoseite zeigt. Wer den Kurs finden lassen will, arbeitet an den Metadaten, wer ihn erklären will, an der Info.

Der Tab "Metadaten" ist der erste Tab der Einstellungen:<br>
`Kurs > Administration > Einstellungen > Tab "Metadaten"`

![Titel und Kennzeichen als erste Felder im Tab Metadaten, der an erster Stelle der Einstellungen steht](assets/course_settings_metadata_form_v1_de.png){ class="shadow lightbox" title="Tab Metadaten der Kurseinstellungen · 2026.10.09" }

Nach dem Erstellen, Kopieren oder Importieren einer Lernressource öffnet OpenOlat die Einstellungen direkt auf diesem Tab. So prüfen Sie Titel und Kennzeichen gleich zu Beginn. Bearbeiten können den Tab Besitzer:innen der Lernressource, Lernressourcenverwalter:innen und Administrator:innen, bei Kursen ausserdem Personen, denen in der [Mitgliederverwaltung](../learningresources/Members_management.de.md) das Recht "Kurseditor" erteilt wurde.

Jede Lernressource hat diesen Tab. Einzelne Felder gibt es nur bei Kursen oder nur, wenn die System-Administration ein Modul eingeschaltet hat. Das steht beim jeweiligen Feld.

#### Titel [:octicons-tag-16:{ title="ab Release 21.1 (OO-9775)" }](https://track.frentix.com/issue/OO-9775){:target="_blank"} {: #title}

Unter dem Titel erscheint die Lernressource in Listen, im Katalog und in der Suche. Wählen Sie ihn kurz und eindeutig, damit Interessierte die Lernressource wiedererkennen. Der Titel ist ein Pflichtfeld mit höchstens 100 Zeichen. In den Dialogen zum Importieren und Kopieren heisst dasselbe Feld "Titel der Lernressource". Verwaltet ein externes System den Titel, ist das Feld gesperrt.

#### Kennzeichen {: #externalref}

Das Kennzeichen ist eine Kennung, die Sie selbst vergeben, zum Beispiel die Bezeichnung aus dem Vorlesungsverzeichnis oder aus einem gedruckten Kurskatalog. Die Id dagegen vergibt OpenOlat automatisch. Das Kennzeichen erscheint in der Kursübersicht, und die Liste im Autorenbereich führt es als eigene Spalte, nach der Sie sortieren können. Der Import in den Course Planner erkennt Kurse und Templates an ihrem Kennzeichen, siehe [Course Planner: Import / Export](../area_modules/Course_Planner_Import_Export/index.de.md#identifier_matching).<br>
Wird die Lernressource von einem externen System verwaltet, steht das Kennzeichen als Text da und lässt sich nicht ändern.

#### Typ {: #type}

Die Art der Lernressource, zum Beispiel Kurs oder Test. Der Typ ist mit dem Erstellen festgelegt und lässt sich nicht ändern.<br>
Neben dem Typ öffnet ein Button das Fenster "Über diesen Kurs" mit technischen Angaben wie der Id, der Ersteller:in und den Besitzer:innen. Bei anderen Lernressourcen heisst der Button nach deren Typ, zum Beispiel "Über diesen Test". Mehr dazu unter [Über diesen Kurs: Fenster öffnen](../learningresources/Technical_Information_on_Resources_and_Usage.de.md#open) [:octicons-tag-16:{ title="ab Release 21.1 (OO-9760)" }](https://track.frentix.com/issue/OO-9760){:target="_blank"}.

#### Durchführungsformat {: #educational_type}

Mit dem Durchführungsformat ordnen Sie einen Kurs einem Format zu, zum Beispiel Blended Learning oder Selbststudium. Das Format dient der Einordnung, etwa als Filter im Autorenbereich, und ändert nichts am Aufbau des Kurses. Betreuer:innen und Besitzer:innen filtern auch die [Kursliste im Coaching](../area_modules/Coaching_Courses.de.md#courses_filters) nach dem Format und blenden es dort als Spalte ein [:octicons-tag-16:{ title="ab Release 21.0.6 (OO-9879)" }](https://track.frentix.com/issue/OO-9879){:target="_blank"}. Welche Formate zur Wahl stehen, legt die System-Administration unter `Administration > Module > Kurs > Segment "Durchführungsformate"` fest, siehe [Modul Kurs](../../manual_admin/administration/Modules_Course.de.md#implementation_formats). Das Feld gibt es nur bei Kursen.

#### Fachbereiche {: #taxonomy_levels}

Mit den Fachbereichen ordnen Sie die Lernressource thematisch ein. Ist der [Katalog](../area_modules/catalog2.0/index.de.md) eingeschaltet, heisst das Feld "Fachbereiche / Katalog": Die Fachbereiche bestimmen dann auch, in welcher Microsite des Katalogs die Lernressource erscheint.<br>
Das Feld erscheint, wenn die System-Administration das [Modul Taxonomie](../../manual_admin/administration/Modules_Taxonomy.de.md) eingeschaltet und unter `Administration > Module > Lernressource` mindestens eine Taxonomie ausgewählt hat, siehe [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md#tab_settings).

#### Lizenz {: #license}

Mit der Lizenz legen Sie fest, wie andere die Lernressource nutzen dürfen. Das Feld erscheint, wenn die System-Administration Lizenzen für Lernressourcen eingeschaltet hat, unter `Administration > Core-Konfiguration > Lizenzen`. Dort legt sie auch fest, welche Lizenzen zur Wahl stehen und welche bei einer neuen Lernressource vorausgewählt ist, siehe [Lizenzen](../../manual_admin/administration/Licenses.de.md#licences_initial).<br>
OpenOlat bringt diese Lizenzen mit:<br>
CC0, CC BY, CC BY-SA, CC BY-ND, CC BY-NC, CC BY-NC-SA und CC BY-NC-ND<br>
Public domain<br>
All rights reserved<br>
YouTube Lizenz<br>
Freitext<br>
Keine Lizenz<br>
Was hinter den Creative-Commons-Lizenzen steht, erklärt [creativecommons.org](https://creativecommons.org/licenses/?lang=de){:target="_blank"}.<br>
Sobald eine andere Lizenz als "Keine Lizenz" gewählt ist, erscheint das Feld "Lizenzgeber" für die Person oder Organisation, welche die Lizenz vergibt. Mit "Freitext" erscheint zusätzlich das Feld "Lizenztext" für eine eigene Lizenzbeschreibung. Enthält die Lernressource Elemente mit eigener Lizenz, listet OpenOlat diese unter "Details Element-Lizenzen" auf. Wählen Sie dann für die Lernressource eine Lizenz, die mindestens so restriktiv ist wie die Lizenzen der Elemente.<br>
In der Liste des Autorenbereichs zeigt die Spalte "Lizenz" die Lizenz jeder Lernressource. Die Spalte ist ausgeblendet, bis Sie sie über "Spalten auswählen" einblenden. Ein Klick auf den Namen der Lizenz öffnet ein Fenster mit der Lizenz, dem Lizenzgeber und dem Lizenztext, bei Creative-Commons-Lizenzen als Link.<br>
![Eingeblendete Spalte Lizenz mit dem Lizenznamen jeder Lernressource, ein Klick darauf öffnet das Fenster mit Lizenz, Lizenzgeber und Link zum Lizenztext](assets/course_settings_metadata_license_column_v1_de.png){ class="shadow lightbox" title="Tab Meine Einträge im Autorenbereich · 2026.10.09" }

!!! tip "Tipp"

    Überlegen Sie sich genau, unter welche Lizenz Sie einen Kurs oder eine andere Lernressource stellen wollen. Wenn Sie verstärkt OER (Open Educational Resources) erstellen wollen, sind die Creative-Commons-Lizenzen ein passender Ansatz. Beachten Sie aber für alle verwendeten Materialien unbedingt das Urheberrecht, damit Ihre Angaben korrekt sind.

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kurseinstellungen - Tab Info >](../learningresources/Course_Settings_Info.de.md)<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)<br>
[Course Planner: Import / Export >](../area_modules/Course_Planner_Import_Export/index.de.md)<br>
[Über diesen Kurs: Technische Informationen und Verwendung >](../learningresources/Technical_Information_on_Resources_and_Usage.de.md)<br>
[Coaching: Kurse >](../area_modules/Coaching_Courses.de.md)<br>
[Modul Kurs >](../../manual_admin/administration/Modules_Course.de.md)<br>
[Katalog 2.0: Übersicht >](../area_modules/catalog2.0/index.de.md)<br>
[Modul Taxonomie >](../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Modul Lernressource >](../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Lizenzen >](../../manual_admin/administration/Licenses.de.md)<br>
[Creative Commons Lizenzen >](https://creativecommons.org/licenses/?lang=de)

**Weiterführend**<br>
[Kurseinstellungen >](Course_Settings/index.de.md)<br>
[Allgemeine Funktionen: Infoseite >](../learningresources/General_Functions_Infopage/index.de.md)

[Zum Seitenanfang ^](#tab_metadata)
