# Fragenpool: Fragen erstellen {: #create_questions}

![Die als Favorit markierten Frageitems mit Fachbereich, Typ und Format, darüber die Filter und die Aktionen für Test, Listen, Export und Freigabe, so finden Sie markierte Fragen schnell wieder](assets/question_create_favorites_v1_de.png){ class="shadow lightbox" title="Bereich Meine Favoriten im Fragenpool · 2026.11.04" }

## Übersicht über vorhandene Fragen {: #question_list}

Die Tabelle zeigt die Fragen, die im Fragenpool abgelegt sind. Welche Spalten sie anzeigt, wählen Sie über das Zahnrad-Symbol.

Besonders relevante Fragen können Sie als Favorit markieren und so schnell wiederfinden. Eine weitere Möglichkeit ist, mehrere Fragen in Listen zu organisieren und so eine individuelle Ordnung für Ihre Fragen aufzubauen.

Sie können Fragen im Bereich "Meine Fragen", in einer Liste oder in einer Gruppenfreigabe erstellen oder importieren. Dabei legt OpenOlat jedes Frageitem unter "Meine Fragen" ab und referenziert es am jeweiligen Ort.

Eine Übersicht der Fragetypen, die erstellt und importiert werden können, finden Sie auf der Seite [Fragetypen](Question_Bank_Question_Types/index.de.md).

[Zum Seitenanfang ^](#create_questions)

## Fragen im Fragenpool erstellen [:octicons-tag-16:{ title="ab Release 9.0.0 (OO-533)" }](https://track.frentix.com/issue/OO-533){:target="_blank"} {: #create}

Über den Button "Frage erstellen" legen Sie im Fragenpool eine neue Frage im Format QTI 2.1 an. OpenOlat speichert sie direkt zur weiteren Nutzung.

![Dialog Frage erstellen mit den Feldern Titel, Fragetyp und Fachbereich, so sehen Sie, welche Angaben eine neue Frage braucht](assets/question_create_types_v1_de.png){ class="shadow lightbox" title="Dialog Frage erstellen im Fragenpool · 2026.11.04" }

Im Dialog "Frage erstellen" geben Sie einen Titel ein und wählen anschliessend den Fragetyp und, falls vorhanden, den Fachbereich. Im Feld "Fragetyp" stehen 16 Fragetypen im Format QTI 2.1 zur Wahl, in dieser Reihenfolge: "Single Choice", "Multiple Choice", "Kprim", "Matrix", "Drag and Drop", "True/false", "Lückentext", "Lückentext numerisch", "Lückentext mit Dropdown", "Lückentext gemischt", "Hotspot", "Freitext", "Datei hochladen", "Zeichnen", "Hottext" und "Reihenfolge". Die so erstellten Fragen übernehmen Sie anschliessend in die Lernressource "Test".

[Zum Seitenanfang ^](#create_questions)

## Fragen mit KI erstellen [:octicons-tag-16:{ title="ab Release 19.0.0 (OO-7787)" }](https://track.frentix.com/issue/OO-7787){:target="_blank"} {: #create_with_AI}

Statt jede Frage selbst zu schreiben, lassen Sie im Fragenpool Fragen mit KI (künstliche Intelligenz) erzeugen. Den Dialog dazu öffnen Sie mit dem Button "KI-Fragen" über der Tabelle Ihrer Fragen, etwa unter "Meine Fragen", neben "Frage erstellen".

!!! info "Wichtig"

    Den Button "KI-Fragen" zeigt OpenOlat, wenn in der System-Administration im [KI-Modul](../../manual_admin/administration/External_Tools_AI.de.md) die KI-Funktion "MC Fragen Generator" (für Multiple-Choice-Fragen) mit einem KI-Anbieter und einem Sprachmodell konfiguriert ist: `Administration > Externe Werkzeuge > KI-Modul > Tab "KI-Funktionen"`. Freitextfragen mit KI-Korrektur erzeugt der Dialog zusätzlich, wenn dort auch die KI-Funktionen "Essay Fragen Generator" und "Essay Bewertung" konfiguriert sind. Für die Aktivierung wenden Sie sich an Ihre Organisation.

Die KI erzeugt die Fragen aus einem Lerntext (in OpenOlat "Quelltext"): dem Text, den Ihre Lernenden durcharbeiten, etwa ein Skript, ein Kapitel oder ein Merkblatt. Was nicht darin steht, kann die KI nicht abfragen.

Den Lerntext geben Sie in einem von zwei Modi vor:

* **"Datei hochladen"**: Sie laden den Lerntext als Markdown-, Text- oder Word-Datei (.docx) hoch, etwa Ihr Skript.
* **"Text einfügen"**: Sie fügen den Lerntext in das Feld "Quelltext" ein.

Wie lang der Lerntext sein darf, gibt die System-Administration im [KI-Modul](../../manual_admin/administration/External_Tools_AI.de.md#ai_function_limits) vor, standardmässig 60000 Zeichen [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9677)" }](https://track.frentix.com/issue/OO-9677){:target="_blank"}. Sind "MC Fragen Generator" und "Essay Fragen Generator" beide aktiv, gilt der kleinere der beiden Werte. Der Dialog nennt die geltende Grenze und weist zu lange Texte zurück.

Anschliessend legen Sie fest, wie viele Fragen erzeugt werden: "Multiple-Choice-Fragen" und, sofern die KI-Funktion "Essay Bewertung" konfiguriert ist, "Essay-Fragen mit KI-Korrektur", also Freitextfragen mit KI-Feedback. Die KI schlägt anhand der Länge des Lerntexts sinnvolle Werte vor, die Sie anpassen können. Mit den Feldern "Bloom-Stufen", "Zielschwierigkeit" und "Lernziele (optional)" steuern Sie, welche Fragen entstehen, wie beim [Import im Content Editor](../basic_concepts/Content_Editor/Editor_Import.de.md#import_ai_quiz); vorausgewählt sind die Bloom-Stufen "Verstehen" und "Anwenden". Mit "Fragen generieren" starten Sie den Vorgang.

Die Generierung läuft im Hintergrund. Sie können den Dialog offen lassen oder schliessen; die neuen Fragen erscheinen unter "Meine Fragen", sobald sie fertig sind. Multiple-Choice-Fragen werden in der Sprache des Lerntexts erstellt [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9355)" }](https://track.frentix.com/issue/OO-9355){:target="_blank"}, Freitextfragen mit KI-Korrektur in der Sprache Ihrer Benutzeroberfläche, wie im Abschnitt [KI-Feedback einer Freitextfrage bearbeiten](#ai_grading) beschrieben. Erzeugte Fragen erhalten einen Status, der sie bis zur fachlichen Prüfung kennzeichnet: "Review", wenn der [Beurteilungsprozess](Question_Bank_Review_Process.de.md) ausgeschaltet ist, und "KI-Draft", wenn er eingeschaltet ist.

Prüfen Sie jede erzeugte Frage auf inhaltliche Korrektheit, bevor Sie sie einsetzen.

[Zum Seitenanfang ^](#create_questions)

## KI-Feedback einer Freitextfrage bearbeiten [:octicons-tag-16:{ title="ab Release 21.0 (OO-9498)" }](https://track.frentix.com/issue/OO-9498){:target="_blank"} {: #ai_grading}

Bei Freitextfragen mit KI-Korrektur legt ein Bewertungs-Kit fest, wie die KI die Antworten im Quiz einer Seite einschätzt. Die KI füllt dieses Bewertungs-Kit bei der Generierung vor, auch das Lernziel und den Quelltext-Auszug; die Lernziele aus dem Dialog "KI-Fragen" lenken dabei, welche Lernziele sie einträgt. Sie können es in der [Detailansicht](Item_Detailed_View.de.md) der Frage im Tab "KI-Feedback" von Hand anpassen. Der Tab erscheint auch bei einer selbst erstellten Freitextfrage. So bauen Sie das Bewertungs-Kit von Anfang an selbst auf.

!!! info "Wichtig"

    OpenOlat zeigt den Tab "KI-Feedback", sobald in der System-Administration im [KI-Modul](../../manual_admin/administration/External_Tools_AI.de.md) die KI-Funktion "Essay Bewertung" aktiviert und mit einem KI-Anbieter und einem Sprachmodell konfiguriert ist: `Administration > Externe Werkzeuge > KI-Modul > Tab "KI-Funktionen"`. Für die Aktivierung wenden Sie sich an Ihre Organisation.

Erzeugte Freitextfragen und ihr Bewertungs-Kit schreibt die KI in der Sprache Ihrer Benutzeroberfläche. Liegt Ihr Lerntext in einer anderen Sprache vor, stellen Sie vor dem Erzeugen die Sprache in Ihren [persönlichen Einstellungen](../personal_menu/Settings.de.md#language) auf die Sprache des Lerntexts um. Haben Sie die Fragen schon erzeugt, prüfen Sie im Tab "KI-Feedback" das Feld "Sprache (BCP-47)" und passen Sie die Texte des Bewertungs-Kits an, auch den Quelltext-Auszug.

OpenOlat benennt diese Funktion für jede Rolle mit dem Wort, das zu ihrer Aufgabe passt: "Essay Bewertung" für die Systemadministration, "KI-Feedback" im Tab der Frage für Autor:innen, "KI-Korrektur" im Dialog, in dem Lernende die Prüfung ihrer Antwort erlauben. Beim Erzeugen legen Sie im Feld "Essay-Fragen mit KI-Korrektur" fest, wie viele Freitextfragen entstehen. Welches Ziel wer wo unter welchem Wort erreicht, zeigt die Tabelle im Abschnitt [Was das KI-Feedback leistet](../../manual_how-to/ai_essay/ai_essay.de.md#concept) der Anleitung zum KI-Feedback.

Fünf Angaben sind Pflicht und tragen einen Stern: "Lernziel", "Quelltext-Auszug", "Musterantwort", "Bloom-Stufe" und "Sprache (BCP-47)". Alle übrigen Angaben sind optional, auch die Schlüsselpunkte und die Bewertungskriterien.

* **"Lernziel"**: das Lernziel, das die Frage prüft.
* **"Quelltext-Auszug"**: der Abschnitt aus dem Lerntext, auf dem die Frage beruht, etwa ein Absatz aus dem Skript. Die KI nutzt ihn als Referenz, wenn sie eine Antwort beurteilt.
* **"Musterantwort"**: die erwartete Referenzantwort.
* **"Korrekturhinweise"**: zusätzliche Vorgaben an die KI.
* **"Bloom-Stufe"**: die kognitive Stufe der Frage.
* **"Sprache (BCP-47)"**: die Sprache, in der Lernende antworten sollen, als Sprach-Tag wie `de`, `en` oder `fr`. Tragen Sie den Sprach-Tag ohne Region ein, also `en` statt `en-US`. OpenOlat belegt das leere Feld mit der Sprache Ihrer Benutzeroberfläche vor. Antworten Lernende in einer anderen Sprache, weist das KI-Feedback darauf hin. Das Feedback selbst schreibt die KI in der Sprache, die die lernende Person in ihren [persönlichen Einstellungen](../personal_menu/Settings.de.md#language) gewählt hat.
* **"Schwierigkeitsgrad (1–5)"**: der Anspruch, den die KI beim Beurteilen anlegt, von 1 (sehr leicht) bis 5 (sehr schwer).
* **"Schlüsselpunkte"**: was eine gute Antwort enthalten muss, je mit einer Beschreibung, einem Gewicht von 0.0 bis 1.0 und der Markierung "erforderlich".
* **"Bewertungskriterien"**: nach welchen Gesichtspunkten die KI die Antwort beurteilt, je mit "Name", "Beschreibung", einem "Bereich" ("Inhalt" oder "Sprache") und einem Gewicht.
* **"Häufige Missverständnisse"**: typische Falsch-Annahmen zur Frage, als Merkliste im Bewertungs-Kit. Soll das KI-Feedback auf eine Falsch-Annahme eingehen, nennen Sie sie zusätzlich in den Korrekturhinweisen.

Eine Zeile gilt als ausgefüllt, sobald ihre Beschreibung, bei Bewertungskriterien ihr Name, eingetragen ist. Sind bei den Schlüsselpunkten oder den Bewertungskriterien Zeilen ausgefüllt, muss die Summe der Gewichte je Tabelle 1.0 ergeben. Den Hinweis dazu zeigt OpenOlat unter beiden Tabellen.

Lässt sich das Bewertungs-Kit nicht speichern, zeigt OpenOlat den Fehler direkt am Feld oder an der Zeile der Tabelle. Ergeben die Gewichte nicht 1.0, steht die Meldung "Summe der Gewichte muss 1.0 ergeben (±0.01)." beim Gewicht der ersten Zeile.

Mit dem Button "Feedback testen" geben Sie eine Beispielantwort ein und sehen in der Vorschau, welches KI-Feedback Lernende erhalten würden. Die Vorschau schreibt das Feedback in der Sprache aus dem Feld "Sprache (BCP-47)". So lässt sich das Bewertungs-Kit vor dem Einsatz feinjustieren.

!!! info "Wo Lernende das KI-Feedback erhalten"

    Das Bewertungs-Kit wirkt ausschliesslich im [Quiz-Element einer Seite](../basic_concepts/Content_Editor/Editor_Quiz.de.md#ai_feedback). Fügen Sie die Freitextfrage dort im Menü "Weitere Aktionen" (3-Punkte-Symbol) des Quiz-Elements mit "Fragen aus Pool importieren" ein. In den Kursbausteinen "Test" und "Selbsttest" wird das Bewertungs-Kit nicht ausgeführt. Dort bleibt die Freitextantwort der manuellen Korrektur im Bewertungswerkzeug vorbehalten.

[Zum Seitenanfang ^](#create_questions)

## Beurteilung durch Fachkolleg:innen [:octicons-tag-16:{ title="ab Release 12.3 (OO-3111)" }](https://track.frentix.com/issue/OO-3111){:target="_blank"} {: #review}

Ist eine Frage in einer ersten Version fertig, geben Sie sie in einen Beurteilungsprozess, in dem Fachkolleg:innen sie prüfen.

[Details zum Beurteilungsprozess >](Question_Bank_Review_Process.de.md)<br>
[Zum Seitenanfang ^](#create_questions)

## Frage in den Pool freigeben {: #share_in_pool}

![Geöffnetes Menü Freigeben mit Export, In Pool freigeben und In Gruppe freigeben, so finden Sie, wo Sie Ihre Frage in einen Pool freigeben](assets/question_create_share_in_pool_v2_de.png){ class="shadow lightbox" title="Menü Freigeben in der Detailansicht einer Frage · 2026.12.01" }

Die Pools legen Administrator:innen und [Poolverwalter:innen](Question_Bank_Administration.de.md#pool) an, oft mehrere. Als Autor:in einer Frage entscheiden Sie in der [Detailansicht](Item_Detailed_View.de.md) der Frage, in welchen Pool Sie sie freigeben. Die Detailansicht öffnen Sie mit einem Klick auf den Titel der Frage in der Tabelle. Dort wählen Sie in der Toolbar: `Freigeben > In Pool freigeben`.

[Details zur Freigabe >](Question_Pool_Sharing_Options.de.md)<br>
[Zum Seitenanfang ^](#create_questions)

## Frage in Gruppe freigeben {: #share_with_group}

Wenn Sie zum Beispiel Fragen gemeinsam entwickeln, können Sie vorab eine [Gruppe](../groups/index.de.md) erstellen. Ihre Fragen sehen andere Personen erst nach einer Freigabe. Geben Sie eine Frage nur für diese Gruppe frei, sehen sie nur die Gruppenmitglieder. Dazu wählen Sie in der Toolbar der Detailansicht: `Freigeben > In Gruppe freigeben`.

[Details zur Freigabe >](Question_Pool_Sharing_Options.de.md)<br>
[Zum Seitenanfang ^](#create_questions)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Fragetypen >](Question_Bank_Question_Types/index.de.md)<br>
[Externe Werkzeuge: KI-Modul >](../../manual_admin/administration/External_Tools_AI.de.md)<br>
[Content Editor: Importieren >](../basic_concepts/Content_Editor/Editor_Import.de.md)<br>
[Fragenpool: Beurteilungsprozess >](Question_Bank_Review_Process.de.md)<br>
[Fragenpool: Detailansicht einer Frage und Metadaten >](Item_Detailed_View.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../personal_menu/Settings.de.md)<br>
[Wie gebe ich Lernenden KI-Feedback auf Freitextantworten im Quiz? >](../../manual_how-to/ai_essay/ai_essay.de.md)<br>
[Content Editor: Quiz und KI-Feedback >](../basic_concepts/Content_Editor/Editor_Quiz.de.md)<br>
[Fragenpool: Administration >](Question_Bank_Administration.de.md)<br>
[Fragenpool: Freigabemöglichkeiten >](Question_Pool_Sharing_Options.de.md)<br>
[Gruppen >](../groups/index.de.md)

**Weiterführend**<br>
[Fragenpool: Fragen importieren >](Question_Bank_Import_Questions.de.md)<br>
[Wie gehe ich vor, wenn ich einen Test erstelle? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.de.md)

[Zum Seitenanfang ^](#create_questions)