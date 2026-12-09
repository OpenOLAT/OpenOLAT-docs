# Ordner ansehen {: #folder_view}

In einem Ordner mit vielen Dateien und Unterordnern behalten Sie den Überblick, wenn Sie wissen, was die Buttons über der Dateiliste zeigen. Diese Seite erklärt, wie Sie zwischen Ordner- und Dateiansicht wechseln, woran Sie erkennen, wo Sie stehen, wie Sie die Liste darstellen, Dateien finden und gesperrte Dateien erkennen. Einen Überblick über alle Buttons gibt die Seite [Ordnerkonzept](index.de.md).


## Ordner- oder Dateiansicht wählen [:octicons-tag-16:{ title="ab Release 19.0 (OO-7490)" }](https://track.frentix.com/issue/OO-7490){:target="_blank"} {: #view}

Oben links im Ordner wechseln Sie mit den Buttons "Ordner" und "Dateien" zwischen zwei Ansichten:

- **Ordner** zeigt, was im geöffneten Ordner liegt: Unterordner und Dateien. Ein Klick auf einen Unterordner öffnet ihn.
- **Dateien** zeigt alle Dateien des Ordners auf einmal, ab der obersten Ebene und aus allen Unterordnern, ohne Ordnerstruktur. So finden Sie eine Datei, ohne zu wissen, in welchem Unterordner sie liegt.

Den Button "Dateien" zeigt OpenOlat nur in Ordnern, deren Unterordner es auf einmal durchsuchen kann. Fasst ein Ordner mehrere Ablagen unter einer Ebene zusammen, zum Beispiel im File Hub "Persönliche Dateien" oder "Kurse", fehlt der Button, und Sie öffnen die Unterordner in der Ordneransicht einzeln. Im Ablageordner eines Kurses zeigt OpenOlat den Button.

In der Dateiansicht schränken die Tabs "Von mir" und "Für mich" die Anzeige ein: "Von mir" zeigt die Dateien, die Sie selbst hochgeladen oder erstellt haben, "Für mich" die Dateien aller anderen. "Alle" hebt die Einschränkung wieder auf. Mehrere Dateien auf einmal [verschieben oder kopieren](Folder_Files.de.md#bulk_actions) Sie in der Ordneransicht.

=== "Ordneransicht"

    ![Markierter Button Ordner, die Liste zeigt Unterordner und Dateien mit Typ, Grösse und Dateistatus, Kursbaustein Ordner im Kurs](../assets/folder_concept_view_folder_v2_de.png){ class="shadow lightbox" title="Kursbaustein Ordner im Kurs · 2026.11.03" }

=== "Dateiansicht"

    ![Markierter Button Dateien und markierte Filter-Tabs Alle, Von mir und Für mich, die Liste zeigt alle Dateien der Unterordner ohne Ordnerstruktur, Kursbaustein Ordner im Kurs](../assets/folder_concept_view_files_v2_de.png){ class="shadow lightbox" title="Kursbaustein Ordner im Kurs · 2026.11.03" }

In der Ordneransicht zeigt die [Krümelnavigation](../../learningresources/Design_possibilities_of_courses_and_course_elements.de.md#tab-layout) unter den Buttons, in welchem Ordner Sie sich befinden. Ein Klick auf einen Ordnernamen in der Krümelnavigation bringt Sie direkt auf diese Ebene.


## Kachel- oder Tabellenansicht {: #display}

Wie viel Sie zu jeder Datei sehen, wählen Sie rechts über der Liste mit zwei Symbolen. Links davon steht der Sortier-Button. Sein linker Teil zeigt, wonach die Liste sortiert ist, zum Beispiel nach "Titel", und ein Klick darauf kehrt die Richtung um. Sein rechter Teil öffnet das Menü mit allen Sortierkriterien, siehe [Mit Tabellen arbeiten](../Table_Concept.de.md#sorting). Das linke Symbol mit den vier Quadraten öffnet die Kachelansicht (beim Darüberfahren "Listenansicht"). Sie ist voreingestellt und zeigt jede Datei als Kachel mit Vorschaubild oder Symbol. Das 3-Punkte-Menü einer Kachel steht unter dem Vorschaubild rechts neben dem Titel. Checkboxen zum Auswählen zeigt die Kachelansicht nicht; für [Massenaktionen](Folder_Files.de.md#bulk_actions) wechseln Sie in die Tabellenansicht. Das rechte Symbol öffnet die Tabellenansicht (beim Darüberfahren "Tabellenansicht"). Sie zeigt die Einträge in Spalten, zum Beispiel mit Typ, Grösse und "Dateistatus". Welche Spalten erscheinen, wählen Sie in der Tabellenansicht über das Zahnrad. OpenOlat merkt sich Ihre Wahl.


## Suche [:octicons-tag-16:{ title="ab Release 19.0 (OO-7552)" }](https://track.frentix.com/issue/OO-7552){:target="_blank"} {: #search}

Die Suchfunktion in Ordnern sucht nach

* Dateinamen,
* Beschreibung und
* Ersteller:in

im aktuellen Ordner mit seinen Unterordnern. Es ist keine Volltextsuche, also keine Suche z.B. innerhalb von Word-Dateien.


## Dateistatus [:octicons-tag-16:{ title="ab Release 19.0 (OO-7492)" }](https://track.frentix.com/issue/OO-7492){:target="_blank"} {: #status}

Ob jemand eine Datei gerade bearbeitet oder ob sie gesperrt ist, sehen Sie in der Tabellenansicht in der Spalte "Dateistatus". Ist die Spalte nicht sichtbar, blenden Sie sie in der Tabellenansicht über das Zahnrad ein.

Bearbeitet jemand eine Datei gerade, trägt sie den Status "Wird gerade bearbeitet".

Den Status "Gesperrt" setzen Sie in den [Metadaten](Folder_Files.de.md#metadata). Die Metadaten öffnen Sie im 3-Punkte-Menü am Ende einer Zeile mit "Metadaten". Bearbeiten kann sie, wer im Ordner Dateien hochladen und bearbeiten darf. Wer im Ordner nur lesen darf, sieht sie in einer Nur-Lese-Ansicht.

Eine neu hochgeladene Datei trägt zunächst das Label "Neu". So finden Sie sie sofort wieder, um sie zum Beispiel zu verschieben oder zu kopieren. Das Label sieht nur die Person, die die Datei hochgeladen hat. Es verschwindet, sobald sie den Ordner einmal verlassen hat.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Ordnerkonzept >](index.de.md)<br>
[Dateien in Ordner >](Folder_Files.de.md)<br>
[Gestalterische Möglichkeiten von Kursen und Kursbausteinen >](../../learningresources/Design_possibilities_of_courses_and_course_elements.de.md)<br>
[Mit Tabellen arbeiten >](../Table_Concept.de.md)

**Weiterführend**<br>
[Papierkorb >](Folder_Trash.de.md)<br>
[Ordnerarten >](Folder_Types.de.md)<br>
[Suche im File Hub >](../Search_in_FileHub.de.md)<br>
[Allgemeines zur Suche >](../Search_General/index.de.md)

[Zum Seitenanfang ^](#folder_view)
