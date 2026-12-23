# Modul Taxonomie {: #module_taxonomy}

## Steckbrief

Name | Taxonomie
---------|----------
Verfügbar seit | Release 12.2 (OO-3047)
Steuert | Die Taxonomien, die Katalog, Fragenpool, Dokumentenpool, ePortfolio, Course Planner und Media Center verwenden, siehe [Taxonomie: Bereiche](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md)

## Wozu dient das Modul "Taxonomie"? {: #purpose}

Im Modul Taxonomie bauen Sie die Taxonomien auf, mit denen Katalog, Fragenpool, Dokumentenpool, ePortfolio, Course Planner und Media Center ihre Inhalte ordnen. Das Modul öffnen Systemadministrator:innen in der System-Administration unter:<br>
`Administration > Module > Taxonomie`

!!! note "Was ist eine Taxonomie?"

    In OpenOlat ist eine Taxonomie ein hierarchischer Baum von Begriffen, etwa von Fächern oder Kompetenzen.

    Eine Taxonomie lässt sich in sechs OpenOlat-Bereichen aktivieren und einsetzen:

    * [Dokumentenpool](Modules_Document_pool.de.md)
    * [Fragenpool](../../manual_user/area_modules/Question_Bank/index.de.md)
    * [ePortfolio](eAssessment_ePortfolio.de.md)
    * [Katalog](Modules_Catalog_2.0.de.md)
    * [Course Planner](Modules_Course_Planner.de.md#linked_taxonomies)
    * [Media Center](Modules_Media_Center.de.md#taxonomy)

    Wie die Bereiche ihre Taxonomie wählen und worin sie sich unterscheiden, erklärt die Seite [Taxonomie: Bereiche](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md) im Benutzerhandbuch.

Auf der Übersichtsseite legen Sie mit "Neue Taxonomie erstellen" eine leere Taxonomie an. Mit "Taxonomie importieren" erstellen Sie eine Taxonomie aus einer Datei. So übernehmen Sie die Taxonomie einer anderen OpenOlat-Instanz oder kopieren eine bestehende, siehe [Taxonomie importieren](#import).

Sie können mehrere Taxonomien erstellen und für verschiedene Zwecke aktivieren. Die Übersicht zeigt je Taxonomie, für welche Bereiche sie aktiviert ist. [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

![Karten der Taxonomien mit Aktivierungsstatus pro Bereich, darunter die Buttons Neue Taxonomie erstellen und Taxonomie importieren: welcher Bereich welche Taxonomie verwendet und wo Sie eine anlegen](assets/modules_taxonomy_entry_v3_de.png){ class="shadow lightbox" title="Seite Taxonomie im Menü Module · 2026.12.23" }

Eine Taxonomie bildet zum Beispiel eine Fächer-, Handlungsfeld- oder Kompetenzstruktur ab. Zusätzlich ordnen Sie Benutzer:innen Kompetenzen zu. Im Dokumentenpool und, bei eingeschaltetem Beurteilungsprozess, im Fragenpool bestimmen die Kompetenzen, auf welche Taxonomieebenen eine Person zugreift, siehe [Taxonomie: Kompetenzen](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Competences.de.md).

Ein Beispiel ist die Taxonomie «Fächer» von der Seite [Taxonomie](../../manual_user/basic_concepts/Taxonomy_Concept/index.de.md#what_is_a_taxonomy), hier im Tab "Ebenen" mit eingeblendeter Spalte "Ebenentyp" (siehe [Ebenentypen](#level_types)):

![Taxonomie Fächer im Tab Ebenen, Sprachen und MINT vom Ebenentyp HANDLUNGSFELD, die Fächer darunter vom Ebenentyp FACH: wie eine Fächerstruktur in OpenOlat aussieht](assets/modules_taxonomy_structure_example_v1_de.png){ class="shadow lightbox" title="Tab Ebenen der Taxonomie Fächer · 2026.12.07" }

## Metadaten {: #metadata}

Beim Erstellen einer Taxonomie geben Sie Kennzeichen und Titel ein, die Beschreibung ist freiwillig. Im Tab "Metadaten" bearbeiten Sie diese Angaben später. Dort steht auch die ID, die OpenOlat automatisch vergibt, und die Externe ID, wenn ein externes Verwaltungssystem die Taxonomie angelegt hat.

![Tab Metadaten einer Taxonomie mit den Feldern ID, Externe ID, Kennzeichen, Titel und Beschreibung](assets/modules_taxonomy_metadata_v1_de.png){ class="shadow lightbox" title="Tab Metadaten einer Taxonomie" }

## Ebenentypen {: #level_types}

Mit Ebenentypen unterscheiden Sie Arten von Taxonomieebenen und steuern, wie Ebenen einer Art im Dokumentenpool, im ePortfolio und in den Leistungsnachweisen eingesetzt werden. So legen Sie beispielsweise die Ebenentypen Handlungsfeld und Fach an und ordnen Fach dem Handlungsfeld als Untertyp zu. Ein Ebenentyp muss dabei nicht immer an derselben Stelle oder auf derselben Stufe der Taxonomiestruktur stehen.

Im Tab "Ebenentypen" erstellen Sie mit "Neuer Ebenentyp erstellen" einen neuen Typ. Jeder Ebenentyp trägt die folgenden Angaben.

![Tab Ebenentypen der Taxonomie Fächer mit den Ebenentypen FACH und HANDLUNGSFELD und dem Button Neuer Ebenentyp erstellen: wo Sie Ebenentypen anlegen und ihre Einstellungen auf einen Blick sehen](assets/modules_taxonomy_level_types_v1_de.png){ class="shadow lightbox" title="Tab Ebenentypen einer Taxonomie · 2026.12.07" }

#### Kennzeichen {: #level_type_identifier}

Pflichtfeld, Kürzel für den Ebenentyp. Dieses Kennzeichen wird in der Tabelle im Tab "Ebenen" in der Spalte "Ebenentyp" angezeigt. Die Spalte ist nicht voreingestellt, Sie blenden sie über das Zahnrad über der Tabelle unter "Spalten auswählen" ein. Wählen Sie ein eindeutiges und logisches Kennzeichen.

#### Titel {: #level_type_display_name}

Der Titel des Ebenentyps gilt für alle Sprachen und wird an unterschiedlichen Stellen verwendet: Katalog 2.0, Dokumentenpool, ePortfolio.

#### CSS-Klasse {: #level_type_css_class}

Ist im Theme eine passende CSS-Klasse hinterlegt, tragen Sie sie hier ein. Die CSS-Klasse bestimmt das Icon, mit dem Taxonomieebenen dieses Typs im Dokumentenpool erscheinen. Den Namen der Klasse erhalten Sie von der Stelle, die das Theme Ihrer Instanz pflegt. Ohne Eintrag zeigt der Dokumentenpool sein Standard-Icon.

#### Sichtbar {: #level_type_visible}

Legt fest, ob Taxonomieebenen dieses Typs im Dokumentenpool erscheinen. Ohne Häkchen blendet der Dokumentenpool die Ebene aus und zeigt ihre Unterebenen eine Stufe höher an. Im Modul Dokumentenpool heisst dieselbe Einstellung "In Dokumentenpool verwenden".

#### Kompetenzen {: #level_type_competences}

Wenn aktiviert, lassen sich Taxonomieebenen dieses Typs im ePortfolio einem Eintrag als Kompetenz zuordnen.

#### Leistungsnachweise {: #level_type_achievements}

Wenn aktiviert, gruppieren Taxonomieebenen dieses Typs die Leistungsnachweise in den persönlichen Werkzeugen nach Fachbereichen, siehe [Taxonomie: Fachbereiche in den Leistungsnachweisen](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Subjects.de.md#evidence_of_achievements).

#### Beschreibung {: #level_type_description}

Eine kurze Beschreibung des Ebenentyps (optional).

#### Untertypen {: #level_type_sub_types}

Hier wählen Sie aus den bestehenden Ebenentypen die Untertypen aus. Die Untertypen wirken, wenn Sie eine bestehende Taxonomieebene bearbeiten: Das Feld "Typ" bietet dann nur die Untertypen an, die der Ebenentyp der nächsten übergeordneten Ebene erlaubt. Liegt eine Ebene zum Beispiel unter einer Ebene vom Typ Handlungsfeld, steht für sie der Typ Fach zur Wahl. Beim Erstellen einer Taxonomieebene stehen alle Ebenentypen zur Wahl.

## Taxonomieebenen erstellen {: #taxonomy}

Im Tab "Ebenen" erstellen, importieren und exportieren Sie die einzelnen Taxonomieebenen und sehen ihre Struktur. "Neue Taxonomieebene erstellen" öffnet den gleichnamigen Dialog mit diesen Angaben:

![Dialog "Neue Taxonomieebene erstellen" mit den Feldern Pfad, Kennzeichen, Typ, Sortierung, Titel und Beschreibung sowie dem Abschnitt Bilder mit Teaserbild und Hintergrundbild](assets/modules_taxonomy_level_create_v1_de.png){ class="shadow lightbox" title="Dialog Neue Taxonomieebene erstellen" }

#### Pfad {: #level_path}

Im Feld "Pfad" wählen Sie aus einer Liste, unter welcher Taxonomieebene die neue Taxonomieebene steht.

#### Kennzeichen {: #level_identifier}

Pflichtfeld, Kürzel für die Ebene.

#### Typ {: #level_type}

Optional wählen Sie hier einen zuvor erstellten Ebenentyp.

#### Sortierung {: #level_sort_order}

Ganze Zahl, nach der OpenOlat die Taxonomieebenen aufsteigend sortiert, zum Beispiel 1, 2, 3, 4.

#### Titel {: #level_display_name}

Der Titel ist sprachabhängig, Sie erfassen ihn je Sprache in einem eigenen Tab. Er wird an unterschiedlichen Stellen verwendet: Katalog 2.0, Dokumentenpool, ePortfolio.

#### Beschreibung {: #level_description}

Beschreibung der Taxonomieebene, ebenfalls je Sprache. Der Katalog zeigt sie unter der Ebene an.

#### Teaserbild {: #level_teaser_image}

Der Katalog zeigt das Teaserbild auf der Kachel der Taxonomieebene. Im Bereich "Bilder" laden Sie das Bild als Datei hoch. Beste Resultate mit der Grösse 240x100px, maximal 2 MB.

#### Hintergrundbild {: #level_background_image}

Der Katalog zeigt das Hintergrundbild im Kopf der Microsite der Taxonomieebene. Im Bereich "Bilder" laden Sie das Bild als Datei hoch. Beste Resultate mit der Grösse 1324x240px, maximal 5 MB.

### Struktur im Tab Ebenen {: #levels_structure}

Der Tab "Ebenen" zeigt danach die hierarchische Struktur.

![Ausgeklappte Liste der Taxonomie ABC im Tab "Ebenen" mit den Spalten Ebene, Kennzeichen, Externe ID und Unterebenen](assets/modules_taxonomy_levels_overview_v1_de.png){ class="shadow lightbox" title="Tab Ebenen einer Taxonomie" }

### Kompetenzen {: #competences}

!!! tip "Kompetenzen"
    Öffnen Sie eine Taxonomieebene und weisen Sie Benutzer:innen Kompetenzen zu: die Kompetenzen Unterrichten, Haben und Ziel im Tab "Kompetenzen", die Kompetenz Verwalten im Tab "Verwaltung". Welche Rechte eine Kompetenz öffnet, beschreibt die Liste unten.

OpenOlat unterscheidet vier Kompetenztypen:

* **Unterrichten** ("Dozieren"): Benutzer:innen mit der Kompetenz Unterrichten sind für diese Taxonomieebene befähigt. Meist bedeutet dies, dass sie Fachwissen haben, das sie weitergeben können. Die Kompetenz Unterrichten weisen Sie von Hand zu, oder ein externes Verwaltungssystem trägt sie ein. Diese Kompetenz steuert den Zugriff sowohl im [Dokumentenpool](Modules_Document_pool.de.md) als auch, bei eingeschaltetem Beurteilungsprozess, im Fragenpool.
* **Verwalten**: Benutzer:innen mit der Kompetenz Verwalten verwalten diesen Teil der Taxonomie. Die Kompetenz Unterrichten brauchen sie dafür nicht. Im Fragenpool öffnet die Kompetenz Verwalten bei eingeschaltetem Beurteilungsprozess den Zugang zu den Fachbereichen und zu finalen Fragen, in der Katalog-Verwaltung das Bearbeiten der Taxonomieebene.
* **Haben**: Sobald eine Person in ihrem [ePortfolio](../../manual_user/area_modules/Portfolio_General_Information.de.md) einem Eintrag über "Kompetenzen hinzufügen" eine Kompetenz zuordnet, trägt OpenOlat ihr die Kompetenz Haben automatisch ein. Von Hand weisen Sie die Kompetenz Haben im Tab "Kompetenzen" der Taxonomieebene zu.
* **Ziel**: Die Person strebt diese Kompetenz an. Sie sieht die Kompetenz Ziel in den persönlichen Werkzeugen unter "Kompetenzen".


[Zum Seitenanfang ^](#module_taxonomy)

## Taxonomie exportieren [:octicons-tag-16:{ title="ab Release 17.2.0 (OO-6417)" }](https://track.frentix.com/issue/OO-6417){:target="_blank"} {: #export}

Der Export schreibt eine Taxonomie mit Ebenentypen, Taxonomieebenen, Übersetzungen und Bildern in eine ZIP-Datei. Damit übernehmen Sie die Taxonomie von der Testinstanz auf die Produktion, siehe [Taxonomie importieren](#import). Viele Titel und Übersetzungen auf einmal ändern Sie in der Excel-Datei, die in der ZIP-Datei liegt, siehe [Importdatei bearbeiten](#import_edit_file).

Öffnen Sie im Tab "Ebenen" das Drei-Punkte-Menü rechts neben dem Button "Neue Taxonomieebene erstellen" und wählen Sie "Taxonomie exportieren". OpenOlat lädt die ZIP-Datei herunter. Ihr Name enthält das Kennzeichen der Taxonomie und das Datum, zum Beispiel "Taxonomy_FAECHER_20261222.zip".

![Geöffnetes Drei-Punkte-Menü rechts über der Liste der Taxonomieebenen mit den Einträgen Taxonomie exportieren und Taxonomie importieren: wo Sie Export und Import starten](assets/modules_taxonomy_export_v2_de.png){ class="shadow lightbox" title="Drei-Punkte-Menü im Tab Ebenen · 2026.12.23" }

Die ZIP-Datei enthält:

- **taxonomy.xlsx:** die Taxonomie als Excel-Datei mit drei Blättern. Das Blatt "Ebenen" führt eine Zeile je Taxonomieebene, mit Titel und Beschreibung in jeder erfassten Sprache. Das Blatt "Ebenentypen" enthält die Ebenentypen mit ihren Einstellungen, das Blatt "Informationen" die Metadaten der Taxonomie und Angaben zum Export. Blattnamen und Spaltennamen erscheinen in der Sprache Ihrer Benutzeroberfläche. Der Import liest Blätter und Spalten nach ihrer Reihenfolge und nimmt die Datei in jeder Sprache an.
- **media:** ein Ordner mit allen Teaser- und Hintergrundbildern.
- **readme.md:** eine englische Anleitung zum Bearbeiten der Datei.

Die folgenden Angaben sind im Export nicht enthalten. Auf einer anderen Instanz erfassen Sie sie neu:

- [Kompetenzen](#competences) der Benutzer:innen und Verwalter:innen der Taxonomieebenen
- Zuordnungen der Taxonomieebenen zu Kursen, Fragen und anderen Objekten
- Dokumente des Dokumentenpools und der Inhalt des Tabs ["Lost+found"](#lost_found)

### Export und Import in Fragenpool und Katalog-Verwaltung {: #import_export_access}

Wer die Fachbereiche des Fragenpools oder des Katalogs pflegt, findet das Drei-Punkte-Menü mit "Taxonomie exportieren" und "Taxonomie importieren" auch dort:

- **Fragenpool:** `Fragenpool > Administration > Fachbereich`, siehe [Fragenpool: Administration](../../manual_user/area_modules/Question_Bank_Administration.de.md#subject).
- **Katalog-Verwaltung:** `Katalog > Katalog-Verwaltung > "Ihre Taxonomie" > Tab Ebenen`, für Administrator:innen und die Rollen, die im [Modul Katalog](Modules_Catalog_2.0.de.md#v2_admin) unter "Taxonomie bearbeitbar von" gewählt sind. Das Drei-Punkte-Menü setzt das Recht für die ganze Taxonomie voraus. Personen mit der Kompetenz Verwalten bearbeiten die ihnen zugeteilten Taxonomieebenen einzeln.

[Zum Seitenanfang ^](#module_taxonomy)

## Taxonomie importieren [:octicons-tag-16:{ title="ab Release 21.2 (OO-9860)" }](https://track.frentix.com/issue/OO-9860){:target="_blank"} {: #import}

Mit dem Import erstellen oder ändern Sie viele Taxonomieebenen auf einmal. Sie übernehmen damit eine Taxonomie von der Testinstanz auf die Produktion, duplizieren eine Taxonomie, spielen in Excel bearbeitete Titel und Übersetzungen ein oder lesen eine Liste aus einem anderen System ein.

"Taxonomie importieren" steht an zwei Orten. Der Ort entscheidet, was der Import bewirkt:

- **Neue Taxonomie:** Der Button "Taxonomie importieren" auf der Übersichtsseite unter `Administration > Module > Taxonomie` erstellt aus der Datei eine neue Taxonomie. So duplizieren Sie auch eine Taxonomie: Sie exportieren sie und importieren die ZIP-Datei hier.
- **Bestehende Taxonomie:** Der Eintrag "Taxonomie importieren" im Drei-Punkte-Menü des Tabs "Ebenen" ergänzt und aktualisiert die Ebenentypen und Taxonomieebenen der geöffneten Taxonomie. Titel, Beschreibung und Externe ID der Taxonomie selbst bearbeiten Sie im Tab "Metadaten".

![Der Import auf der Übersichtsseite erstellt eine Taxonomie, der im Tab Ebenen ändert die geöffnete](assets/modules_taxonomy_import_steps_v1_de.svg){ class="shadow lightbox" title="Zwei Einstiege in den Taxonomie-Import und ihre Schritte · 2026.12.22" }

### Geeignete Dateien {: #import_files}

Welche Datei Sie hochladen, hängt davon ab, woher die Daten kommen und ob Bilder dazugehören:

Datei | Was der Import übernimmt | Geeignet für
---|---|---
ZIP-Datei eines Exports | Ebenentypen, Taxonomieebenen und Bilder | Umzug auf eine andere Instanz, Kopie, neue Bilder
taxonomy.xlsx | Ebenentypen und Taxonomieebenen | geänderte Titel, Übersetzungen und neue Ebenen
CSV-Datei | Taxonomieebenen | Listen aus einem anderen System

Die CSV-Datei braucht dieselben Spalten in derselben Reihenfolge wie das Blatt "Ebenen", die Kopfzeile ist freiwillig. Den Aufbau sehen Sie in der Beispieldatei aus dem ersten Schritt des Assistenten. Speichern Sie die CSV-Datei mit der Zeichenkodierung UTF-8 und mit Semikolon, Komma oder Tabulator als Trennzeichen.

Ein Teaserbild darf höchstens 2 MB gross sein, ein Hintergrundbild höchstens 5 MB und die Tabelle in der ZIP-Datei höchstens 100 MB. ZIP-Dateien, die Sie mit Release 21.1 oder früher exportiert haben, liest der Import ebenfalls.

### Ablauf des Imports {: #import_steps}

Der Assistent zeigt vor dem Import, was sich ändert. Erst mit "Fertigstellen" schreibt OpenOlat die Daten in die Taxonomie.

1. **Datei hochladen:** Laden Sie die Datei im Feld "Datei" hoch. Der Link "Beispiel herunterladen" neben "Beispiel" lädt die Excel-Datei taxonomy_example.xlsx als Vorlage herunter. Sie zeigt den Aufbau an zwei Ebenentypen und drei Taxonomieebenen mit deutschen und englischen Titeln.

    ![Schritt Datei hochladen mit dem Link Beispiel herunterladen über dem Feld für die Datei: So holen Sie sich vor dem Ausfüllen eine Vorlage mit den richtigen Spalten](assets/modules_taxonomy_import_upload_v1_de.png){ class="shadow lightbox" title="Schritt Datei hochladen im Assistenten Taxonomie importieren · 2026.12.23" }

2. **Taxonomie** (nur bei einer neuen Taxonomie): Prüfen Sie Kennzeichen und Titel. OpenOlat schlägt die Werte aus der Datei vor. Verwendet eine andere Taxonomie das Kennzeichen bereits, hängt OpenOlat eine Zahl an, zum Beispiel "-2". Sie können ein anderes Kennzeichen eintragen.
3. **Ebenentypen prüfen:** Kontrollieren Sie, welche Ebenentypen neu sind und welche sich ändern.
4. **Taxonomieebenen prüfen:** Kontrollieren Sie die Taxonomieebenen auf dieselbe Weise.
5. **Importmodus** (nur bei einer bestehenden Taxonomie): Wählen Sie, ob der Import neue Einträge erstellt, bestehende aktualisiert oder beides, siehe [Importmodus](#import_mode).

In den beiden Prüfschritten trägt jede Zeile einen Status:

- **Neu:** Der Eintrag steht bisher erst in der Datei.
- **Geändert:** Die Zahl in Klammern nennt, wie viele Werte sich ändern. "Geändert (3)" steht für drei Werte. Ein Klick darauf zeigt je Wert den aktuellen Stand und den Stand der Datei.
- **Unverändert:** Datei und Taxonomie stimmen überein.
- **Fehler:** Der Import lässt diese Zeile und alle Ebenen darunter aus und übernimmt die übrigen Zeilen. Den Grund nennt die Spalte "Meldungen", zum Beispiel eine fehlende übergeordnete Ebene, einen Pfad mit falschem Kennzeichen am Ende oder eine neue Ebene ohne Titel. Korrigieren Sie die Datei und laden Sie sie erneut hoch.

![Taxonomieebenen mit den Status Unverändert, Geändert, Fehler und Neu, zu Geändert (3) der aktuelle Wert neben dem Wert der Datei: So erkennen Sie vor dem Import, was sich ändert](assets/modules_taxonomy_import_review_v1_de.png){ class="shadow lightbox" title="Schritt Taxonomieebenen prüfen im Assistenten Taxonomie importieren · 2026.12.23" }

Bestehende Taxonomieebenen erkennt der Import am Pfad, bestehende Ebenentypen am Kennzeichen. Steht in der Datei ein anderer Pfad oder ein anderes Kennzeichen, gilt die Zeile als neu. Kennzeichen und Position bestehender Ebenen ändern Sie deshalb im Tab "Ebenen".

Eine Taxonomieebene kann in der Spalte "Typ" einen Ebenentyp nennen, den es noch nicht gibt. Der Import erstellt diesen Ebenentyp und verwendet das Kennzeichen als Titel. Der Assistent weist mit einer Warnung darauf hin. Den Titel ändern Sie danach im Tab "Ebenentypen".

Wollen Sie eine Zeile vom Import ausnehmen, löschen Sie sie vor dem Hochladen aus der Datei.

### Importmodus {: #import_mode}

Beim Import in eine bestehende Taxonomie bestimmt der Importmodus, was mit neuen und bestehenden Ebenentypen und Taxonomieebenen geschieht:

- **Nur aktualisieren:** Bestehende Einträge erhalten die Werte der Datei, neue Zeilen lässt der Import aus. Geeignet, wenn Sie nur Titel, Übersetzungen oder Bilder nachführen.
- **Nur neue hinzufügen:** Der Import erstellt die neuen Einträge. Geeignet, wenn die Werte in der Taxonomie aktueller sind als in der Datei.
- **Neue hinzufügen und bestehende aktualisieren:** Beides zusammen. Dieser Modus ist vorgewählt.

![Schritt Importmodus mit den drei Karten Nur aktualisieren, Nur neue hinzufügen und Neue hinzufügen und bestehende aktualisieren: Die Beschreibung auf der Karte hilft bei der Wahl](assets/modules_taxonomy_import_mode_cards_v1_de.png){ class="shadow lightbox" title="Schritt Importmodus im Assistenten Taxonomie importieren · 2026.12.23" }

![Zwei der drei Modi erstellen neue Einträge, zwei aktualisieren geänderte, keiner löscht etwas](assets/modules_taxonomy_import_mode_v1_de.svg){ class="shadow lightbox" title="Wirkung der drei Importmodi · 2026.12.22" }

Eine Taxonomieebene oder ein Ebenentyp ohne Zeile in der Datei bleibt in jedem Modus in der Taxonomie. Löschen Sie nicht mehr benötigte Ebenen im Tab "Ebenen".

!!! warning "Achtung"

    Leere Zellen löschen beim Aktualisieren den bestehenden Wert, zum Beispiel die Beschreibung, den Typ oder die Sortierung. Gehen Sie deshalb von einem aktuellen Export aus und ändern Sie nur die gewünschten Zellen. Einzig bei "Teaserbild" und "Hintergrundbild" bleibt mit einer leeren Zelle das bestehende Bild erhalten.

Verwaltet ein externes System Teile der Taxonomie, sperrt es einzelne Felder mit [managed Flags](REST_API.de.md#managed). Bei bestehenden Einträgen ändern Sie gesperrte Felder im externen System. Neue Einträge übernehmen die managed Flags aus der Datei.

### Nach dem Import {: #import_result}

OpenOlat meldet, wie viele Ebenentypen und Taxonomieebenen der Import erstellt und aktualisiert hat. Erscheint die Meldung "Der Import ist fehlgeschlagen.", ist die Taxonomie auf dem Stand vor dem Import.

Eine neue Taxonomie aktivieren Sie danach in jedem Bereich, der sie verwenden soll. Der Katalog verwendet die Taxonomien der Lernressourcen: Wählen Sie die neue Taxonomie in der System-Administration unter `Administration > Module > Lernressource` im Feld "Taxonomie" aus. Eine Taxonomieebene erscheint im Katalog, sobald ein Angebot sie als Fachbereich trägt, siehe [Launcher und Microsite im Katalog](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Catalog.de.md#launcher). Die Einstellungen der anderen Bereiche nennt die Seite [Taxonomie: Bereiche](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md#area_settings).

[Zum Seitenanfang ^](#module_taxonomy)

## Importdatei bearbeiten {: #import_edit_file}

Viele Titel, Übersetzungen, Taxonomieebenen oder Bilder bearbeiten Sie in der Datei taxonomy.xlsx auf einmal. Exportieren Sie dazu die Taxonomie und entpacken Sie die ZIP-Datei. Bauen Sie eine Taxonomie von Grund auf in Excel auf, beginnen Sie mit der Beispieldatei aus dem Schritt "Datei hochladen".

Formatieren Sie in Excel zuerst alle Zellen als Text. Sonst wird aus dem Kennzeichen "0042" die Zahl "42". Behalten Sie die Kopfzeile und die Reihenfolge der Spalten bei. Bestehende Titel und Beschreibungen überschreiben Sie direkt in ihrer Zelle.

Der folgende Auszug aus dem Blatt "Ebenen" zeigt eine Ebene mit ihrer Unterebene in zwei Sprachen. In der Datei stehen dazwischen weitere Spalten, zum Beispiel für Sortierung und Beschreibung:

Pfad | Kennzeichen | Typ | Sprache | Titel | Sprache | Titel
---|---|---|---|---|---|---
/MATH/ | MATH | S | de | Mathematik | en | Mathematics
/MATH/GEO/ | GEO | T | de | Geometrie | en | Geometry

### Ebenen und Übersetzungen ergänzen {: #import_add_structure}

1. Fügen Sie im Blatt "Ebenen" für jede neue Taxonomieebene eine Zeile ein.
2. Tragen Sie unter "Pfad" die Kennzeichen von der obersten Ebene bis zur neuen Ebene ein, zum Beispiel "/MATH/GEO/" für die Ebene "GEO" unter "MATH". Die übergeordnete Ebene steht in der Taxonomie oder in einer anderen Zeile der Datei.
3. Tragen Sie unter "Kennzeichen" den letzten Teil des Pfads ein, im Beispiel "GEO".
4. Füllen Sie "Sprache" und "Titel" aus, zum Beispiel "de" und "Geometrie". Eine neue Ebene braucht in mindestens einer Sprache einen Titel.
5. Für eine weitere Sprache ergänzen Sie am Ende der Tabelle die drei Spalten "Sprache", "Titel" und "Beschreibung". Verwenden Sie den Code einer Sprache, die auf Ihrer Instanz aktiviert ist, etwa "en" oder "fr".
6. Speichern Sie die Datei und laden Sie sie im Import hoch.

### Bilder hinzufügen {: #import_add_media}

Teaser- und Hintergrundbilder zeigt der [Katalog 2.0](../../manual_user/area_modules/catalog2.0/index.de.md) bei der Taxonomieebene. Viele Bilder auf einmal importieren Sie mit der ZIP-Datei:

1. Kopieren Sie die Bilder in den Ordner "media" des entpackten Exports.
2. Tragen Sie im Blatt "Ebenen" den Pfad des Bilds unter "Teaserbild" oder "Hintergrundbild" ein, zum Beispiel "media/geometrie.png". Mehrere Taxonomieebenen können dasselbe Bild verwenden.
3. Speichern Sie die Datei taxonomy.xlsx und packen Sie sie zusammen mit dem Ordner "media" wieder als ZIP-Datei.
4. Laden Sie die ZIP-Datei im Import hoch. Für Bilder zu bestehenden Taxonomieebenen wählen Sie einen Importmodus, der bestehende Einträge aktualisiert.

[Zum Seitenanfang ^](#module_taxonomy)

## Automatische Zuordnung per KI [:octicons-tag-16:{ title="ab Release 21.0 (OO-9428)" }](https://track.frentix.com/issue/OO-9428){:target="_blank"} {: #ai_matching}

Die KI liest aus einem Bild oder einem Text heraus, worum es inhaltlich geht, und ordnet das Ergebnis selbständig einer Taxonomieebene zu. Sie vergleicht dabei die Bedeutung, nicht den Wortlaut. Ein englischer Text findet deshalb auch eine deutsch benannte Ebene, ein Synonym findet die gemeinte Ebene, und ein verwandter Begriff findet die inhaltlich nächste.

Die Zuordnung wirkt beim Hochladen eines Bildes im [Media Center](../../manual_user/basic_concepts/Media_Center_Items.de.md#metadata_ai) und beim [Import von Markdown-Dateien in den Content Editor](../../manual_user/basic_concepts/Content_Editor/Editor_Import.de.md#markdown). Das Ergebnis steht im Feld "Themen/Fachbereiche" der Metadaten und lässt sich dort ändern. Eine Taxonomieebene, die an einem Medium oder an einer Lernressource hängt, heisst dort Fachbereich.

OpenOlat durchsucht die Taxonomien, die für das Media Center ausgewählt sind. Welche das sind, legen Sie in der System-Administration unter `Administration > Module > Media Center` im Feld "Verknüpfte Taxonomien" fest, siehe [Modul Media Center: Taxonomie](Modules_Media_Center.de.md#taxonomy). Ist dort keine Taxonomie ausgewählt, durchsucht OpenOlat die Taxonomien, die unter `Administration > Module > Lernressource` ausgewählt sind. Die Übersicht unter `Administration > Module > Taxonomie` zeigt je Taxonomie, für welche Bereiche sie aktiviert ist; beim Media Center steht in diesem Fall "nicht aktiviert".

### Voraussetzungen {: #ai_matching_requirements}

Die Zuordnung per Einbettungsmodell braucht drei Einstellungen im KI-Modul, siehe [Externe Werkzeuge: KI-Modul](External_Tools_AI.de.md#ai_functions):

* Die KI-Funktion "Taxonomie-Zuordnung (Embeddings)" ist aktiviert.
* Ein KI-Anbieter ist gewählt, der ein Einbettungsmodell anbietet.
* Ein Einbettungsmodell ist gewählt.

Fehlt eine dieser Einstellungen, ordnet OpenOlat eine Ebene nur dann zu, wenn das Ergebnis der KI wortgleich mit dem Titel oder dem Kennzeichen der Ebene ist. Gross- und Kleinschreibung spielt dabei keine Rolle.

### Womit die KI vergleicht {: #ai_matching_maintenance}

Titel und Beschreibung einer Taxonomieebene entscheiden, ob die KI sie findet. Beide pflegen Sie in der System-Administration unter `Administration > Module > Taxonomie` im Tab "Ebenen", nicht im Media Center.

OpenOlat vergleicht das Ergebnis der KI mit drei Angaben je Taxonomieebene, und zwar auf Deutsch und auf Englisch:

* dem Titel,
* dem Titel zusammen mit den übergeordneten Ebenen,
* dem Titel, den übergeordneten Ebenen und der Beschreibung zusammen.

Die dritte Angabe entfällt, wenn die Ebene keine Beschreibung hat. Eine Ebene mit sprechendem Titel und einer Beschreibung wird deshalb zuverlässiger gefunden als eine Ebene, die nur ein Kürzel trägt. Pflegen Sie beide Angaben auch in der zweiten Sprache.

### Zusammenspiel von KI und Fachbereichen {: #ai_matching_interplay}

Welchen Fachbereich ein Medium erhält, hängt vom Auslöser ab:

| Auslöser | Was OpenOlat zuordnet | Was dafür nötig ist |
|---|---|---|
| Button "Metadaten mit KI generieren" beim Hochladen eines Bildes | den am besten passenden Fachbereich, genau einen | Die KI-Funktion "Bildbeschreibungs-Generator" liefert, worum es im Bild geht. |
| Import einer Markdown-Datei in den Content Editor | alle passenden Fachbereiche, bis zu drei je Taxonomie | Dieselbe KI-Funktion. Die Zuordnung läuft nach dem Speichern im Hintergrund. |
| Metadaten von Hand erfassen | nichts | Sie wählen den Fachbereich selbst im Feld "Themen/Fachbereiche". |

Die KI liefert also, worum es im Medium geht, und die Taxonomie-Zuordnung sucht dazu den passenden Fachbereich. Ohne die KI-Funktion "Bildbeschreibungs-Generator" bleibt diese Angabe leer, und die Taxonomie-Zuordnung hat nichts zu vergleichen. Der zugeordnete Fachbereich ist ein Vorschlag und lässt sich in den Metadaten jederzeit ändern.

Bleibt das Feld "Themen/Fachbereiche" leer, obwohl die KI Titel, Beschreibung und Tags erzeugt hat, prüfen Sie zuerst, ob für das Media Center eine Taxonomie ausgewählt ist, oder, wenn dort keine ausgewählt ist, in der System-Administration unter `Administration > Module > Lernressource`.

[Zum Seitenanfang ^](#module_taxonomy)

## Lost+found {: #lost_found}

"Lost+found" ist der letzte Tab einer Taxonomie. Löschen Sie eine Taxonomieebene und wählen dabei unter "Zusammenführen in" keine andere Ebene, legt OpenOlat die Dokumente aus ihrem Ordner im Dokumentenpool hier ab, in einem Ordner mit dem Kennzeichen der Ebene.

!!! note "Hinweis"
    Eine gelöschte Taxonomieebene lässt sich nicht wiederherstellen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Modul Dokumentenpool >](Modules_Document_pool.de.md)<br>
[Fragenpool: Übersicht >](../../manual_user/area_modules/Question_Bank/index.de.md)<br>
[e-Assessment Administration: ePortfolio >](eAssessment_ePortfolio.de.md)<br>
[Modul Katalog >](Modules_Catalog_2.0.de.md)<br>
[Modul Course Planner >](Modules_Course_Planner.de.md)<br>
[Modul Media Center >](Modules_Media_Center.de.md)<br>
[Taxonomie: Bereiche >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md)<br>
[Taxonomie: Kompetenzen >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Competences.de.md)<br>
[Taxonomie >](../../manual_user/basic_concepts/Taxonomy_Concept/index.de.md)<br>
[Taxonomie: Fachbereiche >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Subjects.de.md)<br>
[Allgemeines zum Portfolio >](../../manual_user/area_modules/Portfolio_General_Information.de.md)<br>
[Fragenpool: Administration >](../../manual_user/area_modules/Question_Bank_Administration.de.md)<br>
[REST-API >](REST_API.de.md)<br>
[Taxonomie: Katalog >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Catalog.de.md)<br>
[Katalog 2.0: Übersicht >](../../manual_user/area_modules/catalog2.0/index.de.md)<br>
[Media Center: Informationen und Einstellungen zu Einzelmedien >](../../manual_user/basic_concepts/Media_Center_Items.de.md)<br>
[Content Editor: Importieren >](../../manual_user/basic_concepts/Content_Editor/Editor_Import.de.md)<br>
[Externe Werkzeuge: KI-Modul >](External_Tools_AI.de.md)

**Weiterführend**<br>
[Importvorlagen >](../../manual_user/basic_concepts/Import_Templates.de.md)

[Zum Seitenanfang ^](#module_taxonomy)