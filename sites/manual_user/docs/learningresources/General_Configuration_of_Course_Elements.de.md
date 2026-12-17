# Kursbausteine im Kurseditor {: #course_elements_course_editor}

:octicons-device-camera-video-24: **Video-Einführung**: [Kursbausteine einfügen](<https://www.youtube.com/embed/AJ76e3urdKA>){:target="_blank"}

:octicons-device-camera-video-24: **Video-Einführung**: [Kursbausteine konfigurieren](<https://www.youtube.com/embed/SAkzzoOQEoQ>){:target="_blank"}


## Übersicht der Konfiguration [:octicons-tag-16:{ title="ab Release 18.2 (OO-7496)" }](https://track.frentix.com/issue/OO-7496){:target="_blank"}

Die Konfigurationsübersicht zeigt auf einen Blick, wie der Kurs und seine Kursbausteine eingestellt sind. Sie steht im Kurseditor ganz oben in der linken Navigation. Die Übersicht ist eine Tabelle. Welche Spalten sie zeigt, wählen Sie selbst in der Liste "Spalten auswählen" der Tabelle.

Um einen Kursbaustein anzupassen, klicken Sie ihn an und gelangen direkt zu seiner Konfiguration. Wählen Sie mehrere Kursbausteine aus, erscheint der Button "Konfiguration ändern". Damit übernehmen Sie bestimmte Änderungen für alle gewählten Kursbausteine. Welche Änderungen möglich sind, hängt vom Kursbaustein und vom Kursdesign ab, also davon, ob es ein Lernpfadkurs oder ein herkömmlicher Kurs ist.

![Checkboxen Ändern für Anzeige, Kurs-Bewertung, Bearbeitungszeit und Durchführung, die für alle markierten Kursbausteine gemeinsam gelten](assets/general_configuration_change_configuration_v1_de.png){ class="shadow lightbox" title="Dialog Konfiguration ändern in der Konfigurationsübersicht · 2026.11.10" }

!!! tip "Tipp"

    Blenden Sie nicht alle Spalten ein, sondern gezielt die, die Ihnen den gewünschten Überblick geben. So bleibt die Anzeige übersichtlich. Die Spalte "Beschreibung" lohnt sich nur, wenn die Kursbausteine dort keine langen Texte tragen. Die Spalte "Punkte vergeben" ist nur für bewertbare Kursbausteine relevant: Sie zeigt, ob der jeweilige Kursbaustein Punkte vergibt.


## Hinzufügen von Kursbausteinen

Einen Kurs bauen Sie aus Kursbausteinen auf. Sie können beliebig viele Kursbausteine einfügen, auch mehrere desselben Typs, und sie beliebig verschachteln. Achten Sie dabei auf einen didaktisch durchdachten Aufbau, in dem sich die Teilnehmenden leicht zurechtfinden.

Um einen Kursbaustein dem Kurs hinzuzufügen, wählen Sie im Kurseditor "Kursbausteine einfügen" und klicken auf den gewünschten [Kursbaustein](Course_Elements/index.de.md). OpenOlat fügt ihn in der linken Navigation direkt nach dem Kursbaustein ein, den Sie vorher dort gewählt haben, auf derselben Ebene. Ist ganz oben der Kurs selbst gewählt, steht der neue Kursbaustein am Ende des Kurses. Mit Drag&Drop verschieben Sie Kursbausteine jederzeit an den gewünschten Ort.

Zwei Einträge unter "Kursbausteine einfügen" sind Assistenten und legen mehrere Kursbausteine in einem Schritt an: [Mehrere HTML-Seiten](Course_Element_Multiple_HTML_Pages.de.md) erzeugt aus den ausgewählten Dateien des [Ablageordners](Storage_folder.de.md) je einen Kursbaustein "HTML-Seite", [Mehrere Checklisten](Course_Element_Multiple_Checklists.de.md) legt mehrere Checklisten nach derselben Vorlage an.

Wählen Sie vor dem Einfügen in der linken Navigation den Kursbaustein, hinter dem der neue stehen soll. Dann müssen Sie den neuen Kursbaustein nicht mehr verschieben. Alle Kursbausteine lassen sich verschieben, duplizieren und löschen. Wie das geht, beschreibt die Seite [Löschen, Verschieben und Kopieren von Kursbausteinen](../learningresources/Deleting_Moving_and_Copying_Course_Elements.de.md).

Nach dem Einfügen richten Sie den Kursbaustein in seinen Tabs ein.


## Konfigurationstabs von Kursbausteinen

Jeden Kursbaustein richten Sie in mehreren Tabs ein. Die Tabs "Titel und Beschreibung" und "Layout" hat jeder Kursbaustein. In herkömmlichen Kursen kommen die Tabs "Sichtbarkeit" und "Zugang" dazu, in [Lernpfadkursen](Learning_path_course/index.de.md) der Tab "Lernpfad".

Dazu kommen ein oder mehrere Tabs, in denen Sie die Funktion des jeweiligen Kursbausteins einrichten.

### Tab "Titel und Beschreibung" {: #desc}

Im Tab "Titel und Beschreibung" legen Sie fest, wie der Kursbaustein heisst und wofür er gedacht ist.

Das Feld "Titel" ist ein Pflichtfeld. Der Titel beschreibt den Kursbaustein genauer, empfohlen sind höchstens 75 Zeichen. Die Kursansicht zeigt ihn, wenn Sie im Tab "Layout" die Anzeige des Titels gewählt haben. In der Kursnavigation erscheint er, wenn Sie mit der Maus über den Eintrag fahren.

Der "Titel im Kursmenü" ist der Name des Kursbausteins in der linken Kursnavigation. Er ist auf 25 Zeichen beschränkt. Wählen Sie einen möglichst kurzen Text von ein bis zwei Wörtern, sonst wird die linke Navigation zu breit und unübersichtlich. Bleibt das Feld leer, zeigt die Kursnavigation den Titel, gekürzt auf 25 Zeichen.

Verwenden Sie in beiden Titelfeldern keine Schrägstriche und Punkte. Solche Sonderzeichen können beim Archivieren von Kursen zu Problemen führen.

Im Feld "Beschreibung" erläutern Sie, wofür der Kursbaustein gedacht ist. Drei bis vier Sätze genügen in der Regel. Für umfangreiche Inhalte, Aufgabenstellungen oder weitere Informationen ist das Feld nicht gedacht.

Wenn Sie den Bereich "Erweiterte Informationen eingeben" aufklappen, stehen drei weitere Felder zur Verfügung:

- **Lernziele:** Hier nennen Sie konkrete Lernziele für diesen Kursbaustein. Das lohnt sich besonders bei Kursbausteinen mit komplexeren Aktionen und bei Strukturbausteinen, die mehrere Kursbausteine und Aktivitäten bündeln.
- **Anweisungen:** Hier sagen Sie den Teilnehmenden, wie sie den Kursbaustein nutzen sollen.
- **Hinweise für die Betreuer:innen:** Hier stellen Sie Informationen für alle Betreuer:innen bereit. Teilnehmende sehen sie nicht.

Im Tab "Titel und Beschreibung" finden Sie auch die ID des jeweiligen Kursbausteins. Möchten Sie direkt auf diesen Kursbaustein verweisen, etwa aus einer E-Mail oder aus einer Seite im Kurs, finden Sie die Links dazu ebenfalls hier: Klappen Sie den Bereich "Link auf diesen Kursbaustein setzen" auf.

![Aufgeklappter Bereich mit dem externen Link und den Schaltflächen zum Kopieren und für den QR-Code, darunter der kursinterne Link als einfaches Feld ohne Schaltflächen](assets/general_configuration_course_element_link_v1_de.png){ class="shadow lightbox" title="Bereich Link auf diesen Kursbaustein setzen im Tab Titel und Beschreibung · 2026.11.09" }

**Externer Link:** Mit diesem Link verweisen Sie von einem anderen OpenOlat-Kurs oder von ausserhalb von OpenOlat auf diesen Kursbaustein, etwa in einer E-Mail oder auf einer HTML-Seite. Mit "In Zwischenablage kopieren" übernehmen Sie den Link. Mit "QR-Code anzeigen" zeigen Sie ihn als QR-Code, zum Beispiel auf einem Arbeitsblatt, das direkt zum Kursbaustein führt. Wie das geht, steht unter [Links kopieren und als QR-Code weitergeben](../basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

**Kursinterner Link (nicht in neuem Fenster öffnen):** Mit diesem Link verweisen Sie aus einer HTML-Seite im selben Kurs auf diesen Kursbaustein. Setzen Sie ihn dort als href-Attribut. Der Link steht in einem einfachen Feld: Ein Klick hinein markiert ihn ganz, kopieren Sie ihn dann mit <kbd>Ctrl</kbd>+<kbd>C</kbd> oder unter macOS mit <kbd>Cmd</kbd>+<kbd>C</kbd>.

Die ID-Nummer links oben im Tab brauchen Sie, wenn Sie in den Regeln eines anderen Kursbausteins auf diesen verweisen, etwa im Expertenmodus der Sichtbarkeit. Jeder Kursbaustein hat eine eigene ID-Nummer.

![ID-Nummer des Kursbausteins links oben im Tab, über den Feldern Titel und Titel im Kursmenü](assets/general_configuration_course_element_id_v1_de.png){ class="shadow lightbox" title="Tab Titel und Beschreibung eines Kursbausteins · 2026.11.10" }

### Tab "Layout" [:octicons-tag-16:{ title="ab Release 16.0 (OO-5520)" }](https://track.frentix.com/issue/OO-5520){:target="_blank"} {: #layout}

Im Tab "Layout" bestimmen Sie, wie der Kursbaustein in der Kursansicht erscheint. Unter "Anzeige" legen Sie fest, ob die Kursansicht den "Titel" zeigt und ob sie "Beschreibung, Lernziele und Anweisungen anzeigen" soll.

Unter "Hintergrundbild" wählen Sie das Bild zur Überschrift des Kursbausteins. Zur Wahl stehen "Kurs Standard" (das Bild aus dem Tab "Layout" der Kurseinstellungen), "Vererbt" und "Kursbaustein spezifisch". Mit "Kursbaustein spezifisch" laden Sie ein eigenes Bild hoch ("Bild hochladen"), wählen eines aus der Bibliothek ("Bild aus Bibliothek") oder verzichten auf ein Bild ("Ohne"). Dieselbe Auswahl zwischen "Kurs Standard", "Vererbt" und "Kursbaustein spezifisch" haben Sie bei "Stil Hintergrundbild" und "Farbkategorie". Als Stil zeigt OpenOlat das Bild mit "Verlauf", "Rechts", "Links" oder "Vollflächig". Unter "Farbkategorie" wählen Sie eine Farbe ("Kategorie auswählen") oder schalten die Farbkennzeichnung ab ("Ohne").

Die "Vorschau" zeigt sofort, wie die Überschrift des Kursbausteins im Kurs aussieht und wie der Kursbaustein in der Übersicht eines Struktur-Kursbausteins erscheint.

![Anzeige, Hintergrundbild, Stil und Farbkategorie eines Kursbausteins mit Vorschau seiner Überschrift](assets/general_configuration_course_element_tab_layout_v1_de.png){ class="shadow lightbox" title="Tab Layout eines Kursbausteins · 2026.11.10" }

### Tab "Sichtbarkeit" und "Zugang" der herkömmlichen Kurse {: #access}

Über die Tabs "Sichtbarkeit" und "Zugang" bestimmen Sie, wer einen Kursbaustein und alle untergeordneten Kursbausteine nutzen kann. Schränken Sie den Zugang ein, sehen alle Kursmitglieder den Kursbaustein, öffnen können ihn aber nur bestimmte Personen. Schränken Sie die Sichtbarkeit ein, sehen die ausgeschlossenen Personen den Kursbaustein gar nicht.

Ist ein Kursbaustein für Teilnehmende sichtbar, aber nicht zugänglich, ergänzen Sie im Tab "Sichtbarkeit" unter "Information wenn sichtbar und kein Zugang" eine Erläuterung. Sie erklärt allen ausgeschlossenen Personen, warum der Zugang gesperrt ist.

In den meisten Fällen genügt es, entweder die Sichtbarkeit oder den Zugang zu beschränken.

Folgende Einschränkungen stehen in beiden Tabs zur Wahl:

* Für Teilnehmende gesperrt
* Datumsabhängig
* Gruppenabhängig
* Bewertungsabhängig
* Attributsabhängig
* Nur im Prüfungsmodus

**Für Teilnehmende gesperrt**: Alle Personen, die ausschliesslich als Kurs- oder Gruppenteilnehmer:innen eingetragen sind, haben keinen Zugriff auf diesen Kursbaustein. So machen Sie bestimmte Bereiche zum Beispiel zunächst nur für die Lehrenden sichtbar.

**Datumsabhängig**: Hier legen Sie ein Start- und/oder Enddatum mit Uhrzeit für die Sichtbarkeit bzw. den Zugang fest. So schalten Sie zum Beispiel einen Fragebogen erst zum Ende des Kurses frei oder stellen Lehrmaterialien wöchentlich getaktet zur Verfügung.

**Gruppenabhängig**: Damit stellen Sie einen Kursbaustein nur einer bestimmten Gruppe zur Verfügung. Oft ist es sinnvoll, die Gruppenabhängigkeit auf einen Strukturbaustein anzuwenden und alle Kursbausteine für diese Gruppe darunter einzuordnen.

**Bewertungsabhängig**: Damit stellen Sie Kursbausteine oder Bereiche abhängig von anderen bewertbaren Kursbausteinen bereit, etwa von Tests, Aufgaben, Portfolioaufgaben, Checklisten oder Bewertungen. OpenOlat prüft dabei eine Mindestpunktzahl oder das Ergebnis "bestanden" eines anderen Kursbausteins. So schalten Sie zum Beispiel bestimmte Bereiche des Kurses erst frei, wenn eine Person einen bestimmten Test bestanden hat.

**Attributsabhängig**: Damit stellen Sie einen Kursbaustein nur Personen mit bestimmten Merkmalen ihrer Hochschule oder Institution zur Verfügung, zum Beispiel nur Angehörigen einer bestimmten Universität oder Studienrichtung. Jede Regel besteht aus einem "Attribut", einem "Operator" wie "hat exakt den Wert" oder "enthält den Wert" und einem "Wert". Mit "+" fügen Sie weitere Regeln hinzu. Unter "Regeln verknüpft mit" legen Sie fest, ob alle Regeln zutreffen müssen ("UND") oder ob eine genügt ("ODER"). Die Attribute übermittelt die Hochschule oder Institution, wenn sich die Person über Shibboleth (AAI) anmeldet. Die Regel greift deshalb nur bei Personen, die sich über Shibboleth anmelden. Die Option erscheint nur, wenn Ihre OpenOlat-Instanz die Anmeldung über Shibboleth anbietet und Attribute dafür eingerichtet sind. Für die Einrichtung wenden Sie sich an Ihre Organisation. Mehr zu den Attributen finden Sie im Abschnitt [Einsatz von AAI-Attributen](Access_Restrictions_in_the_Expert_Mode.de.md#einsatz-von-aai-attributen).

**Nur im Prüfungsmodus**: Wählen Sie diese Einstellung, wenn Kursbausteine nur während einer Prüfung im Prüfungsmodus sichtbar oder zugänglich sein sollen. Weitere Informationen finden Sie im Abschnitt [Prüfungsmodus](../learningresources/Assessment_mode.de.md).

**Regeln auch bei Besitzer:innen und Betreuer:innen anwenden**: Aktivieren Sie diese Option, damit eine Einschränkung auch für Besitzer:innen und Betreuer:innen gilt. Ohne Häkchen sehen Besitzer:innen, Betreuer:innen und Administrator:innen den Kursbaustein immer, unabhängig von den eingestellten Sichtbarkeitsregeln.

???+ info "Konfigurationsbeispiel zur Einschränkung der Sichtbarkeit"

    Die Sichtbarkeit eines Bausteins ist "Gruppenabhängig" für Gruppe "A" konfiguriert. Die (De-)Aktivierung der Option "Regeln auch bei Besitzer:innen und Betreuer:innen anwenden" wirkt sich für die verschiedenen Rollen wie folgt auf die Sichtbarkeit aus:

    Rolle | :fontawesome-regular-square: Regeln auch bei Besitzer:innen / Betreuer:innen anwenden | :fontawesome-regular-square-check: Regeln auch bei Besitzer:innen / Betreuer:innen anwenden
    ---------|----------|---------
    Teilnehmer:innen Gruppe "A" | :fontawesome-regular-eye: | :fontawesome-regular-eye:
    Betreuer:innen Gruppe "A" | :fontawesome-regular-eye: | :fontawesome-regular-eye:
    Teilnehmer:innen Gruppe "B"| :fontawesome-regular-eye-slash: | :fontawesome-regular-eye-slash:
    Betreuer:innen Gruppe "B" | :fontawesome-regular-eye: | :fontawesome-regular-eye-slash:
    Teilnehmer:innen des Kurses | :fontawesome-regular-eye-slash: | :fontawesome-regular-eye-slash:
    Betreuer:innen des Kurses | :fontawesome-regular-eye: | :fontawesome-regular-eye-slash:
    Besitzer:innen des Kurses | :fontawesome-regular-eye: | :fontawesome-regular-eye-slash:

!!! note "Hinweis"

    Bei Personen mit mehreren Rollen wirken sich die Zugangs- bzw. Sichtbarkeitsbeschränkungen entsprechend der aktuell ausgewählten Rolle aus.

Über den Button "Expertenmodus anzeigen" gelangen Sie zu einem Eingabefeld, in dem Sie komplexere Regeln nach Ihren Bedürfnissen festlegen. Die Syntax beschreibt die Seite [Zugriffsbeschränkungen im Expertenmodus](Access_Restrictions_in_the_Expert_Mode.de.md). Sie können auch zuerst eine Grundeinstellung im einfachen Modus festlegen und die Regel dann im Expertenmodus erweitern. Im Expertenmodus verknüpfen Sie verschiedene Einschränkungen sehr differenziert. Ein Beispiel: Ein Kursbaustein öffnet sich erst ab einem bestimmten Datum, und nur, wenn die Person zwei Tests bestanden hat, in einer Checkliste mindestens 10 Punkte erreicht hat oder Mitglied einer bestimmten Gruppe ist.

Alle Einschränkungen eines Kursbausteins gelten auch für seine untergeordneten Kursbausteine.

Beim [Kursbaustein "Struktur"](Course_Element_Structure.de.md) hinterlegen Sie im Tab "Zugang" zusätzlich ein Passwort. Den Strukturbaustein und alle untergeordneten Kursbausteine öffnen dann nur Personen, die das Passwort eingeben. So machen Sie zum Beispiel Zusatzinhalte nur Personen zugänglich, die dafür bezahlt haben, oder schalten Kursbausteine für bestimmte Level im Rahmen von Game-based Learning frei.

Diese Einschränkungen gibt es nur in herkömmlichen Kursen. Brauchen Sie solche gezielten Freigaben, verwenden Sie einen herkömmlichen Kurs. In Lernpfadkursen steuern Sie die Freigabe im Tab "Lernpfad", den die Seite [Lernpfadkurs - Kurseditor](../learningresources/Learning_path_course_Course_editor.de.md) beschreibt.

## Lernressource auswählen [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-7574)" }](https://track.frentix.com/issue/OO-7574){:target="_blank"} {: #select_learning_resource}

Viele Kursbausteine zeigen eine Lernressource, die Sie im [Autorenbereich](../area_modules/Authoring/index.de.md) verwalten, zum Beispiel ein Formular, einen Test oder ein Video. Im Dialog zum Auswählen finden Sie diese Lernressource und binden sie in den Kursbaustein ein. Sie öffnen den Dialog im Tab des Kursbausteins mit "Auswählen" oder, wenn schon eine Lernressource eingebunden ist, mit "Ersetzen". Sein Titel nennt den Typ der Lernressource, zum Beispiel "Formular auswählen".

Klicken Sie in der Liste auf die Zeile der gewünschten Lernressource und dann auf "Auswählen". Mit "Abbrechen" schliessen Sie den Dialog. Eine neue Lernressource legen Sie direkt im Tab des Kursbausteins an: mit "Erstellen", "Import" oder, je nach Kursbaustein, "Per URL einbinden", solange noch keine Lernressource eingebunden ist, danach über den Pfeil neben "Ersetzen", soweit der Kursbaustein diese Wege dort anbietet.

Die Ansichten über der Liste ordnen die Lernressourcen nach ihrer Herkunft. Je nach Ansicht zeigt der Dialog Lernressourcen im Status "Vorbereitung", "Review", "Freigabe Betreuer:innen" und "Veröffentlicht".

| Ansicht | Zeigt |
|---|---|
| "Alle" | alle Lernressourcen dieses Typs, die Sie einbinden dürfen: Ihre eigenen, auch im Status "Vorbereitung", und die für Sie freigegebenen |
| "Meine Formulare", "Meine Tests", "Meine Videos" usw. | die Lernressourcen, deren Besitzer:in Sie sind. In dieser Ansicht öffnet der Dialog. |
| "Für mich freigegeben" | Lernressourcen anderer Besitzer:innen, die für Sie zum Einbinden freigegeben sind |
| "Suchen" | dieselben Lernressourcen wie "Alle", sobald Sie einen Suchbegriff eingeben oder einen Filter wählen |

Mit den Filtern über der Liste grenzen Sie die Auswahl ein:

- "Favoriten" zeigt die Lernressourcen, die Sie als Favoriten markiert haben.
- "Verwendungszweck" zeigt Lernressourcen mit dem Verwendungszweck "Eigenständig" (mit eigener Mitgliederverwaltung) oder "Einbindung".
- "Status" zeigt Lernressourcen im gewählten [Status](Course_Settings_Toolbar.de.md#status): "Vorbereitung", "Review", "Freigabe Betreuer:innen" oder "Veröffentlicht". Unter "Für mich freigegeben" stehen "Review", "Freigabe Betreuer:innen" und "Veröffentlicht" zur Wahl.

Über "Mehr..." schalten Sie weitere Filter zu: "Meine Ressourcen" beschränkt die Liste auf Ihre eigenen Lernressourcen, etwa in der Ansicht "Suchen". "Autor:in / Besitzer:in" sucht nach dem Namen der Besitzer:innen. Sind für Lernressourcen Fachbereiche eingerichtet, finden Sie dort auch "Fachbereich Pfade".

Die Ansicht "Suchen" zeigt zuerst "Suche starten". Geben Sie einen Suchbegriff ein oder wählen Sie einen Filter, dann erscheinen die Treffer. Zeigt eine Ansicht "Kein Ergebnis gefunden", setzen Sie mit "Filter zurücksetzen" alle Filter zurück.

Fehlt der gewählten Lernressource der Status "Veröffentlicht" oder der Verwendungszweck "Einbindung", erscheint unten im Dialog der Tipp "Wir empfehlen, eine Lernressource mit folgenden Einstellungen zu benutzen:" mit den fehlenden Einstellungen. Der Tipp ist eine Empfehlung: Mit "Auswählen" übernehmen Sie die Lernressource trotzdem. Eine Lernressource mit dem Verwendungszweck "Einbindung" ist dafür gemacht, in Kursbausteinen eingebunden zu werden: Ihre Mitglieder kommen aus dem Kurs, in dem sie eingebunden ist. Wie die Besitzer:innen den Verwendungszweck festlegen, steht unter [Verwendungszweck einer Lernressource vorsehen](General_Functions_Concept.de.md#usage). [:octicons-tag-16:{ title="ab Release 21.2.1 (OO-10201)" }](https://track.frentix.com/issue/OO-10201){:target="_blank"}

![Der Hinweis im Dialog zeigt vor dem Auswählen, welche Einstellungen dem gewählten Formular fehlen: Status Veröffentlicht und Verwendungszweck Einbindung](assets/general_configuration_select_learning_resource_v1_de.png){ class="shadow lightbox" title="Dialog Formular auswählen im Kurseditor · 2026.12.17" }

!!! note "Warum eine Lernressource fehlt"

    Die Lernressource einer anderen Person sehen Sie als Autor:in unter "Alle", "Für mich freigegeben" und "Suchen", wenn alle drei Bedingungen erfüllt sind:

    - Die Besitzer:innen der Lernressource haben unter "Autor:innen können" das Recht "einbinden" gesetzt, siehe [Autor:innen können](Course_Settings_Share/index.de.md#section_share_authors).
    - Die Lernressource gehört einer Organisation an, in der Sie Autor:in sind.
    - Der Status der Lernressource ist "Review", "Freigabe Betreuer:innen" oder "Veröffentlicht".

Administrator:innen und Lernressourcenverwalter:innen sehen unter "Alle" und "Suchen" zusätzlich die Lernressourcen ihrer Organisationen, auch solche anderer Besitzer:innen im Status "Vorbereitung".

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Assistent "Mehrere HTML-Seiten" >](Course_Element_Multiple_HTML_Pages.de.md)<br>
[Ablageordner >](Storage_folder.de.md)<br>
[Assistent "Mehrere Checklisten" >](Course_Element_Multiple_Checklists.de.md)<br>
[Löschen, Verschieben und Kopieren von Kursbausteinen >](Deleting_Moving_and_Copying_Course_Elements.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Zugriffsbeschränkungen im Expertenmodus >](Access_Restrictions_in_the_Expert_Mode.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](Assessment_mode.de.md)<br>
[Kursbaustein "Struktur" >](Course_Element_Structure.de.md)<br>
[Lernpfadkurs - Kurseditor >](Learning_path_course_Course_editor.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Funktionskonzept Kurse und Lernressourcen >](General_Functions_Concept.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](Course_Settings_Share/index.de.md)

**Weiterführend**<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Kurseinstellungen >](Course_Settings/index.de.md)

**youtube**<br>
[Kursbausteine einfügen](<https://www.youtube.com/embed/AJ76e3urdKA>)<br>
[Kursbausteine konfigurieren](<https://www.youtube.com/embed/SAkzzoOQEoQ>)

[Zum Seitenanfang ^](#course_elements_course_editor)
