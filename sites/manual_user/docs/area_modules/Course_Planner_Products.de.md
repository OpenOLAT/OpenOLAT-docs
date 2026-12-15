# Course Planner: Produkte [:octicons-tag-16:{ title="ab Release 20.0 (OO-7834)" }](https://track.frentix.com/issue/OO-7834){:target="_blank"} {: #products}

![Auf der Einstiegsseite des Course Planners führt der Button Produkte in der Gruppe Produkte & Durchführungen zur Liste aller Produkte](assets/course_planner_products_v6_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.09" }

## Was verstehen wir in OpenOlat unter einem Produkt? {: #definition}

Ein Bildungsprodukt ist ein nach innen oder aussen gerichtetes Lernangebot mit Durchführungen. Meist wird ein Produkt mehrfach durchgeführt: Jede Durchführung ist ein Lernangebot derselben Art.

Oft bestehen Produkte aus mehreren Kursen und haben eine bestimmte Struktur oder Abfolge, in der die enthaltenen Kurse kombiniert sind (strukturierte Produkte). Die Kurse und Lernressourcen werden in zeitlicher Abfolge in einer Baumstruktur abgebildet.

Im Kontext von Unternehmen wird statt von "Curriculum" öfter von (Bildungs-)"Produkt" gesprochen. Deshalb wird in OpenOlat in der Regel der Begriff "Produkt" verwendet.

Mit dem Course Planner ist in OpenOlat eine erweiterte, allgemeine Kursplanung integriert. 

[Zum Seitenanfang ^](#products)

---


## Wo werden Produkte verwendet? {: #usage_of_products}

Produkte werden im Course Planner für die Planung eines Bildungsgangs mit mehreren Kursen und Lernressourcen ("Kurspaket") verwendet. Ein Produkt kann dann in mehreren Durchführungen zu verschiedenen Terminen angeboten werden.    

Die Durchführungen eines Produkts können im [Katalog](../../manual_user/area_modules/catalog2.0_angebote.de.md) angeboten werden.

Werden Teilnehmer:innen nicht nur einem einzelnen Kurs als Mitglieder zugeordnet, sondern der [Durchführung](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md) eines Produkts, ist die Mitgliedschaft für die Teilnehmer:innen ersichtlich, wenn sie im Hauptmenü die Option "Kurse" wählen.<br>
Kurse, die einem Produkt zugeordnet sind, erscheinen dort im Bereich "Bildungsprodukte". Durchführungen, die Sie als Favorit markiert haben, stehen dort zusätzlich als eigene Buttons neben "Meine Kurse".

![Unter dem Button Bildungsprodukte finden Teilnehmende die Kurse ihrer Durchführungen, als Favorit markierte Durchführungen stehen als eigene Buttons daneben](assets/course_planner_products_education_programs_v2_de.png){ class="shadow lightbox" title="Bereich Kurse · 2026.10.09" }


[Zum Seitenanfang ^](#products)

---


## Wo und wie werden Produkte aktiviert? {: #activation}

!!! info "Kontakt"

    Für die Aktivierung wenden Sie sich an Ihre Organisation.

Der für die Erstellung von Produkten verwendete Course Planner ist ein Zusatzmodul in OpenOlat und muss zunächst freigeschaltet werden.

Nach der Freischaltung aktivieren Systemadministrator:innen das Modul in der System-Administration und richten es dort ein:<br>
`Administration > Module > Course Planner`


[Zum Seitenanfang ^](#products)

---


## Produkt erstellen {: #create_product}

Zum Erstellen eines Produkts öffnen Sie den Course Planner und dort den Unterbereich "Produkte". Den Button "Produkt erstellen" sehen Kursplaner:innen und Administrator:innen. Die Felder des Dialogs ändern Sie später im Tab "Metadaten" des geöffneten Produkts. Dort speichern Kursplaner:innen, Administrator:innen und die Produktbesitzer:innen dieses Produkts.

![Mit dem Button Produkt erstellen rechts über der Liste legen Sie ein Produkt an, die Tabelle zeigt je Produkt Kennzeichen, Organisation und die Anzahl Durchführungen nach Status](assets/course_planner_products2_v4_de.png){ class="shadow lightbox" title="Seite Produkte im Course Planner · 2026.12.09" }

#### Titel {: #create_product_title}

Die Angabe eines Titels ist zwingend erforderlich.

#### Kennzeichen {: #create_product_reference}

Das Kennzeichen ist ebenfalls ein Pflichtfeld. Es unterscheidet Produkte mit gleichem Titel.

#### Organisation {: #create_product_organisation}

Ist bei Ihnen das Modul "Organisationen" aktiviert, ist die Organisation ein Pflichtfeld: Sie beschränken das neue Produkt damit auf die Verwendung innerhalb einer bestimmten Organisation. Die Organisation des Produkts entscheidet auch, welche Kurse der Dialog "Kurs hinzufügen" einer Durchführung anbietet. Er zeigt Kurse mit dem Verwendungszweck "Verwendung im Course Planner" (siehe [Einstellung in den Kursen des Produkts](#course_settings)). Darunter sind alle Kurse, deren [Administrative Freigabe](../learningresources/Course_Settings_Share/index.de.md#section_share_admin_access) diese Organisation oder eine ihrer Unterorganisationen nennt, auch wenn Sie nicht Mitglied des Kurses sind.

#### Absenzmanagement {: #create_product_absence_management}

Mit der Auswahl "Ein" oder "Aus" bestimmen Sie, ob das Absenzmanagement für dieses Produkt verwendet werden soll. Das Feld erscheint, wenn Systemadministrator:innen das Modul "Termin- und Absenzenverwaltung" eingeschaltet haben, in der System-Administration unter:<br>
`Administration > Module > Termine und Absenzen`

#### Farbe [:octicons-tag-16:{ title="ab Release 21.2 (OO-8355)" }](https://track.frentix.com/issue/OO-8355){:target="_blank"} {: #create_product_color}

Mit einer Farbe erkennen Sie das Produkt auf einen Blick, auch wenn Sie in einer seiner Durchführungen arbeiten. Das Feld mit dem Kennzeichen des Produkts links neben dem Titel erscheint in dieser Farbe: im Kopfbereich des Produkts und im Kopfbereich jeder Durchführung und jedes Elements, das zum Produkt gehört. Durchführungen und Elemente tragen immer die Farbe ihres Produkts.<br>
Die Farbe wählen Sie im Feld "Farbe" des Dialogs "Produkt erstellen" oder später im Tab "Metadaten" des Produkts. Das Feld steht in jedem Produkt bereit. Ein Klick auf das Feld "Farbe" öffnet die Auswahl. Sie zeigt jede Farbe in fünf Abstufungen, von hell nach dunkel geordnet: "Blau sehr hell", "Blau hell", "Blau mittel", "Blau" und "Blau dunkel". Rechts daneben stehen die "Themefarben", die Farben aus dem Erscheinungsbild Ihrer OpenOlat-Instanz.<br>
Ohne Farbe erscheint das Feld mit dem Kennzeichen in der Grundfarbe Ihrer OpenOlat-Instanz. Eine gewählte Farbe entfernen Sie mit dem Button "Keine Farbe" unter der Auswahl. In den Listen und Widgets des Course Planners erkennen Sie das Produkt an seinem Titel oder Kennzeichen.<br>
![Mit dem Feld Farbe wählen Sie eine Farbe aus dem Raster mit fünf Abstufungen je Farbe und den Themefarben rechts daneben, Keine Farbe lässt das Produkt in der Grundfarbe](assets/course_planner_products3_v4_de.png){ class="shadow lightbox" title="Dialog Produkt erstellen · 2026.12.14" }

#### Beschreibung {: #create_product_description}

In diesem Editor für die Beschreibung können Sie neben Text, Bildern und Links auch Videos einfügen oder direkt durch Klick auf den Mikrofon-Button ein Audio aufnehmen.


[Zum Seitenanfang ^](#products)

---


## Produktübersicht filtern und sortieren [:octicons-tag-16:{ title="ab Release 21.0 (OO-9398)" }](https://track.frentix.com/issue/OO-9398){:target="_blank"} {: #product_overview}

Die Liste der Produkte ist nach Relevanz sortiert: zuerst Produkte mit laufenden Durchführungen (in Vorbereitung, provisorisch oder bestätigt), danach Produkte mit abgebrochenen oder beendeten Durchführungen, zuletzt Produkte ohne Durchführungen. Innerhalb dieser Gruppen wird alphabetisch sortiert. So stehen die aktuell relevanten Produkte immer zuoberst. Ein anderes Kriterium wählen Sie über den Sortier-Button, siehe [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md#sorting).

Eine Filterkombination, die Sie öfter brauchen, speichern Sie mit "Filter speichern" als eigenen Filter-Tab, siehe [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md#save_filter).

Welche Filter-Tabs über der Liste stehen, hängt von Ihrer Rolle ab:

- **Kursplaner:innen** sehen den Tab "Alle". Er zeigt alle Produkte, die nicht gelöscht sind.
- **Administrator:innen** sehen die Tabs "Alle", "Aktiv" und "Gelöscht". Vorausgewählt ist "Aktiv" mit den Produkten, die nicht gelöscht sind. "Gelöscht" zeigt die gelöschten Produkte. Anders als bei Kursplaner:innen zeigt "Alle" hier auch die gelöschten Produkte. Im Tab "Alle" filtern Administrator:innen zusätzlich über den Filter "Status".

![Links die Filter Organisation und Mehr..., rechts das Menü mit Filter speichern über dem Sortier-Button mit dem Kriterium Relevanz](assets/course_planner_products_overview_filter_v2_de.png){ class="shadow lightbox" title="Seite Produkte im Course Planner · 2026.12.09" }

[Zum Seitenanfang ^](#products)

---


## Tab Übersicht eines Produkts {: #tab_overview}

Öffnen Sie ein Produkt, zeigt der Tab "Übersicht" drei Widgets, jeweils eingeschränkt auf dieses Produkt:

- **Durchführungen**: die Durchführungen dieses Produkts, mit Kennzahlen, die die Liste der Durchführungen mit dem passenden Tab öffnen. "Alle anzeigen" öffnet die vollständige Liste. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}
- **Termine**: die Termine der laufenden Woche aus diesem Produkt. Das Widget erscheint nur, wenn das Modul "Termine und Absenzen" systemweit eingeschaltet ist.
- **To-do**: die To-dos dieses Produkts, beschrieben unter [Course Planner: To-dos](Course_Planner_Todos.de.md#todo_widget).

Wie Karten, Hauptkennzahl und Einstellungen zusammenspielen, welche Bedienelemente die Kacheln gemeinsam haben und wie Sie die Kacheln anordnen, ist einmal zentral beschrieben: [Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md#key_figures)

[Zum Seitenanfang ^](#products)

---


## Tab Besitzer:innen eines Produkts {: #tab_owners}

Im Tab "Besitzer:innen" eines Produkts fügen Sie mit "Produktbesitzer:in hinzufügen" weitere Produktbesitzer:innen hinzu, mit "Entfernen" nehmen Sie sie wieder heraus. Teilnehmer:innen fügen Sie in der Durchführung hinzu: Jede Durchführung hat andere Teilnehmer:innen, als Mitglieder des Produkts wären sie in allen Durchführungen dabei. Wie Sie Teilnehmer:innen aufnehmen, beschreibt [Durchführungen: Mitglieder](Course_Planner_Implementations/Members.de.md#add_members).

[Zum Seitenanfang ^](#products)

---


## Produkte importieren und exportieren {: #import_product}

Produkte, Durchführungen und Mitgliedschaften lassen sich auch über eine Excel-Datei importieren oder exportieren. Der Import-Assistent prüft die Daten in mehreren Schritten und zeigt vor der Ausführung genau an, was neu erstellt, geändert oder ignoriert wird [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9083)" }](https://track.frentix.com/issue/OO-9083){:target="_blank"}.

Eine Beispieldatei mit einem Produkt und zwei Durchführungen laden Sie im ersten Schritt des Import-Assistenten unter "Importbeispiel" über den Link "Excel Vorlage" herunter, siehe [Schritt 1: Datei auswählen](Course_Planner_Import_Export/index.de.md#step1).

Import und Export übertragen die Angaben eines Produkts ohne seine [Farbe](#create_product_color). Ein importiertes Produkt hat deshalb keine Farbe. Die Farbe wählen Sie nach dem Import im Tab "Metadaten" des Produkts.

!!! note "Import / Export"

    Eine ausführliche Beschreibung finden Sie unter [Course Planner: Import / Export](Course_Planner_Import_Export/index.de.md).

[Zum Seitenanfang ^](#products)

---


## Einstellung in den Kursen des Produkts [:octicons-tag-16:{ title="ab Release 20.0 (OO-8104)" }](https://track.frentix.com/issue/OO-8104){:target="_blank"} {: #course_settings}

Zu einem Produkt gehören im Normalfall mehrere Kurse.
In den Einstellungen jedes Kurses legt das Feld "Verwendungszweck" fest, wie der Kurs eingesetzt wird. Für einen Kurs stehen drei Verwendungszwecke zur Wahl:

* **Eigenständig**: eigenständige Lernressource mit Mitgliederverwaltung
* **Verwendung im Course Planner**: verwaltet durch den Course Planner, ohne eigenständige Mitgliederverwaltung
* **Template**: Template für Kursinhalte, ohne eigenständige Mitgliederverwaltung

Wird ein Kurs über den Course Planner verwaltet, ist der Verwendungszweck "Verwendung im Course Planner". Der Kurs hat dann keine eigenständige Mitgliederverwaltung. Die Mitgliederverwaltung geschieht in diesem Fall in der Mitgliederverwaltung der [Durchführung](../../manual_how-to/course_planner_courses/course_planner_courses.de.md#add_members). Nur Kurse mit diesem Verwendungszweck bietet der Dialog "Kurs hinzufügen" einer Durchführung an.

Sie finden den Verwendungszweck im gewählten Kurs unter:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Verwendung"`

Verwenden Durchführungen oder Elemente den Kurs, führt die "Freigabeübersicht" weiter unten im selben Tab sie im Block "Produkt" auf.

![Der Verwendungszweck Verwendung im Course Planner zeigt, dass Sie die Mitglieder dieses Kurses in der Durchführung verwalten, nicht im Kurs](assets/course_planner_products_share_v4_de.png){ class="shadow lightbox" title="Abschnitt Verwendung im Tab Freigabe · 2026.12.14" }

Der vierte Verwendungszweck "Einbindung" (wiederverwendbare Lernressource, ohne eigenständige Mitgliederverwaltung) steht nur anderen Lernressourcen als Kursen zur Verfügung.

Hat ein Kurs schon Betreuer:innen oder Teilnehmer:innen, lässt sich der Verwendungszweck nicht mehr auf "Verwendung im Course Planner" umstellen. Welche Gründe den Wechsel sperren und wie Sie trotzdem zum Ziel kommen, finden Sie hier:<br>
[Wenn sich der Verwendungszweck nicht ändern lässt >](../../manual_how-to/course_planner_courses/course_planner_courses.de.md#embedding_locked)

[Zum Seitenanfang ^](#products)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Course Planner: Durchführungen >](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../learningresources/Course_Settings_Share/index.de.md)<br>
[Mit Tabellen arbeiten >](../basic_concepts/Table_Concept.de.md)<br>
[Übersichtsseiten und Widgets >](../basic_concepts/Dashboard_Concept.de.md)<br>
[Course Planner: To-dos >](../../manual_user/area_modules/Course_Planner_Todos.de.md)<br>
[Course Planner: Import / Export >](Course_Planner_Import_Export/index.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../manual_how-to/course_planner_courses/course_planner_courses.de.md)

**Weiterführend**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)<br>
[Course Planner: Dashboard >](../../manual_user/area_modules/Course_Planner_Dashboard.de.md)<br>
[Coaching - Bildungsprodukte >](../../manual_user/area_modules/Coaching_Educational_Products.de.md)<br>
[Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? >](../../manual_how-to/course_planner_curriculum/course_planner_curriculum.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Importvorlagen >](../basic_concepts/Import_Templates.de.md)

[Zum Seitenanfang ^](#products)
