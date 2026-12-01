# Testfragen konfigurieren {: #configure_test_questions}

Im Testeditor richten Sie jede Testfrage in mehreren Tabs ein: Sie formulieren Frage und Antworten, legen die Punkte fest, ergänzen Feedback und prüfen das Ergebnis in der Vorschau. Zu jedem [Fragetyp](Test_question_types/index.de.md) gibt es die Tabs "Auswahl" (oder den Namen des Fragetyps), "Punkte", "Feedback", "Vorschau", "Vorschau Lösung" und "Metadaten". Im Fragenpool bearbeiten Sie eine Frage in ihrer [Detailansicht](../area_modules/Item_Detailed_View.de.md) mit denselben Tabs, nur ohne "Metadaten": Die Metadaten stehen dort rechts neben dem Editor.

Den Testeditor öffnen Besitzer:innen des Tests, Administrator:innen und Lernressourcenverwalter:innen unter `Test > Administration > Testeditor`. Fragetypen, die in der Liste der [Fragetypen](Test_question_types/index.de.md) mit einem * markiert sind, bewerten Sie manuell: Freitext, Datei hochladen und Zeichnen.

!!! tip "Import von Fragen"

    Neben dem direkten Erstellen können Sie Fragen auch aus dem [Fragenpool](../area_modules/Question_Bank/index.de.md) oder über den [Excelimport](../area_modules/Question_Bank_Import_Questions.de.md#excelimport) aus einer Tabelle in Excel importieren. Fragen aus dem Fragenpool kommen als Kopie in den Test, siehe [Fragen aus dem Fragenpool verwenden](Test_editor_QTI_2.1/index.de.md#questions_from_pool).

![Tabs Auswahl, Punkte, Feedback, Vorschau, Vorschau Lösung und Metadaten einer Single-Choice-Frage](assets/question_editor_tabs_18_de.png){ class="shadow lightbox" title="Tabs einer Testfrage im Testeditor" }

## Tab Auswahl

Im ersten Tab, "Auswahl" oder dem Namen des Fragetyps, geben Sie die eigentliche Fragestellung und die Antwortalternativen ein. Je nach Fragetyp legen Sie hier weitere Einstellungen fest, zum Beispiel ob die Antworten in zufälliger Reihenfolge erscheinen oder wie sie ausgerichtet sind. Für die Antworten der Fragetypen Single Choice, Multiple Choice, Reihenfolge und Kprim stehen in den Tabs "Auswahl" und "Feedback" drei Formatierungsvarianten zur Auswahl:

![Tab Auswahl einer Single-Choice-Frage: über jedem Antwortfeld die drei Formatierungsvarianten Eine Zeile, Mehrere Zeilen und Formatiert, so wählen Sie das Format pro Antwort](assets/test_question_configure_formats_v1_de.png){ class="shadow lightbox" title="Testeditor, Testfrage, Tab Auswahl · 2026.12.01" }

Verwenden Sie die Option "Eine Zeile" (Standardeinstellung), wenn die Antwort nur eine Zeile umfasst und keine Formatierung braucht. Verwenden Sie die Option "Mehrere Zeilen", wenn die Antwort aus zwei oder mehr Zeilen besteht und keine Formatierung braucht. Wählen Sie "Formatiert", wenn die Antwort Bilder, Audios, Videos, Links, mathematische Formeln oder andere Formatierungen enthalten soll, die Sie mit dem HTML-Editor von OpenOlat erstellen.

![HTML-Editor mit Formatierungsleiste für Antworttext im Modus Formatiert](assets/formatiert.jpg){ class="shadow lightbox" title="Antwortfeld im Modus Formatiert" }

## Tab Punkte [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-8321)" }](https://track.frentix.com/issue/OO-8321) {: #score}

Im Tab "Punkte" legen Sie fest, wie oft Teilnehmende eine Frage beantworten dürfen, welche Punktzahl minimal und maximal erreichbar ist und nach welcher Methode OpenOlat die Punkte vergibt.

Folgende Einstellungen stehen zur Verfügung:

* **Anzahl Versuche einschränken:**

    * **Ja**: Geben Sie im Feld "Max. Anzahl Versuche" an, wie oft Teilnehmende diese Frage bearbeiten und speichern dürfen. Die maximale Anzahl erscheint auch während des Tests. Tragen Sie zum Beispiel 1 ein, bearbeiten und speichern Teilnehmende die Frage nur einmal. Änderungen sind danach nicht mehr möglich. Das ist besonders wichtig, wenn Teilnehmende nach dem Speichern ein Feedback zu ihrer Antwort sehen, ihre Antwort aber nicht anhand dieser Rückmeldung überarbeiten sollen.
    * **Nein**: Teilnehmende speichern und korrigieren ihre Antwort auf diese Frage beliebig oft, auch wenn die Sektion oder der Test die Versuche einschränkt. Wie oft Teilnehmende den ganzen Test durchlaufen dürfen, legen Sie unabhängig davon in den [Einstellungen des Tests](Test_settings.de.md#limit_attempts) fest.
    * **Vererbt**: Die Frage übernimmt die Einstellung ihrer Sektion. Steht auch die Sektion auf "Vererbt", gilt die Einstellung der übergeordneten Sektion, des Tabs "Expert" der Test-Ebene oder, bei mehreren Test-Parts, des Formulars "Test part", siehe [Test konfigurieren](Configure_tests.de.md#expert).

* **Minimal erreichbare Punktzahl:** die Untergrenze für das Ergebnis der Frage. Ergibt die Bewertung weniger, setzt OpenOlat das Ergebnis auf diesen Wert. Neue Fragen starten mit 0. Selbst festlegen, auch als negativen Wert, lässt sich die Untergrenze bei Single Choice, Multiple Choice, Matrix, Drag and Drop, True/false, Hottext, Hotspot und Reihenfolge. Wichtig ist sie, wenn die Bewertungsmethode (unten) Punkte abzieht: Mit 0 wird das Ergebnis der Frage auch dann nicht negativ. Bei Kprim, Lückentext, Lückentext numerisch, Lückentext mit Dropdown, Lückentext gemischt, Freitext, Datei hochladen und Zeichnen steht der Wert fest auf 0 und lässt sich nicht ändern.

* **Maximal erreichbare Punktzahl:** die höchste Punktzahl, die in dieser Frage erreichbar ist.

* **Min. Anzahl möglicher Antworten** und **Max. Anzahl möglicher Antworten:** Mit diesen beiden Einstellungen legen Sie fest, wie viele Antworten Teilnehmende mindestens und höchstens auswählen dürfen. Sie erscheinen bei Multiple Choice und Hottext, sobald die Frage mehr als eine Antwort hat. Standardmässig steht "Nicht begrenzt" (min.) beziehungsweise "Beliebig" (max.).

* **Bewertungsmethode:** Für die meisten Fragetypen legen Sie auch fest, wie OpenOlat die Punkte vergibt.

    * Wählen Sie "Alle korrekten Antworten", vergibt OpenOlat nur dann Punkte, wenn alle Antworten richtig sind.
    * Wählen Sie "Punkte pro Antwort", vergeben Sie in der Spalte "Punkte" für jede Antwort die gewünschte Punktzahl und gewichten so individuell. Auch negative Punkte sind möglich. Die maximal erreichbare Punktzahl wird beim Zusammenzählen aber nie überschritten.
    * **Teilpunkte** können für Multiple Choice, Hotspot, Hottext, Drag and Drop, Matrix, Lückentext, Lückentext numerisch, Lückentext gemischt und Lückentext mit Dropdown verwendet werden. Bei der Berechnung wird für jede richtig ausgewählte Antwort automatisch eine gewichtete Punktzahl addiert, während für jede falsch ausgewählte Antwort automatisch eine gewichtete Punktzahl abgezogen wird. OpenOlat rechnet so: Punktzahl = maximal erreichbare Punktzahl × (richtig markierte Antworten / richtige Antworten) − maximal erreichbare Punktzahl × (falsch markierte Antworten / falsche Antworten). Bei den Lückentext-Typen zählen die richtig und die falsch beantworteten Lücken, je geteilt durch die Anzahl aller Lücken. [:octicons-tag-16:{ title="ab Release 18.1 (OO-7231)" }](https://track.frentix.com/issue/OO-7231)
    * Für die Fragetypen Lückentext, Lückentext numerisch und Lückentext gemischt vergeben Sie mit "Punkte pro Antwort und Varianten" zudem für jede Lücke eigene Punkte. Bei Text-Lücken bewerten Sie damit auch die "Alternative Antworten" einzeln, zum Beispiel mit einer reduzierten Punktzahl für eine andere Schreibweise der Lösung.
    * Bei Kprim, Reihenfolge, Freitext, Datei hochladen und Zeichnen steht die Bewertungsmethode nicht zur Verfügung. Bei [Kprim](Test_question_types/Kprim.de.md) und [Reihenfolge](Test_question_types/Order.de.md) ist die Bewertung fest vorgegeben, die Seiten der beiden Typen beschreiben sie. Bei Freitext, Datei hochladen und Zeichnen vergeben Sie die Punkte bei der Korrektur.

    "Teilpunkte" und "Punkte pro Antwort und Varianten" im Vergleich:

    |  | Teilpunkte | Punkte pro Antwort und Varianten |
    |---|------------|----------------------------------|
    | **Punktevergabe** | Automatisch nach gewichteter Formel | Manuell pro Antwort bzw. Variante |
    | **Konfigurationsaufwand** | Keiner | Jede Antwort und Variante einzeln |
    | **Negative Punkte** | Automatischer Abzug für falsche Antworten | Frei konfigurierbar |
    | **Verfügbar für** | Multiple Choice, Hotspot, Hottext, Drag and Drop, Matrix, alle Lückentext-Typen | Lückentext, Lückentext numerisch, Lückentext gemischt |

## Tab Feedback {: #feedback}

Mit Feedback unterstützen Sie Teilnehmende gezielt beim Lernen, besonders wenn Sie einen Test als formatives Assessment oder Selbsttest einsetzen. Pro Frage fügen Sie über das Menü "Feedback hinzufügen" unterschiedliche Arten von Feedback hinzu, vom Lösungshinweis bis zur korrekten Lösung unter bestimmten Bedingungen. Im Selbsttest geben Lösungshinweis, korrekte Lösung und die übrigen Feedbacks den Teilnehmenden bei falschen Antworten Tipps, wie sie auf die richtige Antwort kommen. Auch bei Selbstlerntutorials ist solches Feedback hilfreich.

Diese Varianten von Feedback stehen zur Wahl, auch kombiniert:

* **Lösungshinweis:** Der Lösungshinweis erscheint als Fragezeichen unter der Fragestellung. Teilnehmende klicken auf das Fragezeichen und erhalten den hinterlegten Lösungshinweis. Diese Variante eignet sich zum Beispiel für weitere Links oder Texte, aber nicht unbedingt für die richtige Lösung.
* **Korrekte Lösung:** OpenOlat zeigt diese Lösung automatisch, wenn die Antwort falsch ist.

    !!! info "Spezialfälle: Freitext, Datei hochladen, Zeichnen"
        Bei diesen Fragetypen zeigt OpenOlat die korrekte Lösung während des Tests nicht an. Hinterlegen Sie im Feld "Korrekte Lösung" stattdessen die Musterlösung. Sie erscheint anschliessend bei der Korrektur im [Korrektur-Workflow](Test_correction_workflow.de.md) und im Bewertungswerkzeug sowie in den Resultaten des Tests.

* **Feedback bei Wahl aller korrekten Antworten:** Dieses Feedback erscheint nur, wenn alle Antworten korrekt sind. Hier passt zum Beispiel ein besonderes Lob oder eine Grafik.
* **Feedback bei Wahl einer falschen Antwort:** Dieses Feedback erscheint, wenn mindestens eine Antwort falsch ist. Beispiel: Bei einer Multiple-Choice- oder Kprim-Frage oder einem umfangreichen Lückentext mit 50 Lücken erscheint das Feedback, sobald mindestens eine Antwort falsch ist. Mit dieser Variante ermutigen Sie Teilnehmende zum Beispiel weiterzuarbeiten, auch wenn noch nicht alles korrekt ist.
* **Bedingtes Feedback:** Mit dieser Variante geben Sie ein individuelles Feedback. Je nach Fragetyp hängt das Feedback von den Bedingungen "Punkte", "Lösungsversuche" oder "Antwort" ab. So geben Sie zum Beispiel eine gezielte Rückmeldung auf eine bestimmte Antwort und gehen auf typische Fehler ein. Je nach Bedingung stehen Vergleichsoperatoren wie gleich (=), ungleich (!=), grösser (>) oder kleiner (<) zur Verfügung. Mehrere Bedingungen lassen sich kombinieren.

    ![Drei bedingte Feedbacks mit den Bedingungen Punkte, Lösungsversuche und Antwort: so spielen Bedingung, Vergleichsoperator und Wert zusammen](assets/test_question_configure_conditional_feedback_v1_de.png){ class="shadow lightbox" title="Testeditor, Testfrage, Tab Feedback · 2026.12.01" }

Bei Single Choice heisst "Feedback bei Wahl aller korrekten Antworten" im Menü "Feedback bei Wahl der korrekten Antwort". Bei Freitext, Datei hochladen und Zeichnen stehen statt der Feedbacks bei korrekten und falschen Antworten "Feedback bei Antwort" und "Feedback bei keiner Antwort" zur Wahl.

Für jedes Feedback geben Sie einen "Titel" und im Feld "Feedback" den Text ein. Der Titel ist optional. Ein Feedback ohne Text erscheint nicht: OpenOlat entfernt den leeren Eintrag beim Speichern. Ist kein Feedback hinterlegt, gelangen Teilnehmende mit "Antwort speichern" direkt zur nächsten Frage.

Sobald Teilnehmende den Test gestartet haben, bearbeiten Sie das hinterlegte Feedback weiterhin, neue Feedbacks fügen Sie aber nicht mehr hinzu.

Bei der Bewertungsmethode "Alle korrekten Antworten" zählt in einer Multiple-Choice-Frage auch eine unvollständige Antwort als falsch: Sind keine falschen, aber nicht alle richtigen Antworten angekreuzt, erscheint "Feedback bei Wahl einer falschen Antwort".

Auf Testebene richten Sie im Testeditor im Tab "Feedback" das Gesamtfeedback eines Tests ein. Ob Feedbacks im Test überhaupt erscheinen, legen Sie mit der Option "Feedbacks anzeigen" fest:<br>
`Test > Administration > Einstellungen > Tab "Optionen"`

Was Sie im Testeditor für den ganzen Test einrichten, beschreibt die Seite [Test konfigurieren](Configure_tests.de.md).

## Tab Vorschau

Die Vorschau zeigt die Frage so, wie Teilnehmende sie sehen. Hier prüfen Sie, ob alle Einstellungen stimmen, zum Beispiel die Feedbacks, und ob die Darstellung passt.

## Tab Vorschau Lösung [:octicons-tag-16:{ title="ab Release 11.3 (OO-2517)" }](https://track.frentix.com/issue/OO-2517)

Dieser Tab zeigt die Frage mit der (Muster-)Lösung. Diese Lösung kann später im Test auch als korrekte Lösung erscheinen. Vor allem bei Lückentext-Fragen hilft diese Vorschau, zum Beispiel um eine passende Lückenlänge zu prüfen. In der Lücke steht die Lösung. Alternative Antworten stehen zusätzlich neben der Lücke, ausser sie sind mit 0 oder negativen Punkten bewertet. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9385)" }](https://track.frentix.com/issue/OO-9385)

## Tab Metadaten

Im Tab "Metadaten" hinterlegen Sie weitere Angaben zu jeder Frage. Dazu zählen im Bereich "Allgemein" Angaben zum Thema, zum Fachbereich, zur Sprache, zur Testart und Ähnliches.

Im Bereich "Itemanalyse" geben Sie die durchschnittliche Bearbeitungszeit der Frage, die Schwierigkeit, die Trennschärfe, die benötigte Korrekturzeit und Ähnliches an.

Der Bereich "Technik" zeigt Angaben wie "ID", "Editor", "Format", "Erstellt" und "Letzte Änderung".

Die Metadaten einer Frage im Fragenpool beschreibt die Seite [Fragenpool: Detailansicht einer Frage und Metadaten](../area_modules/Item_Detailed_View.de.md), den Fragenpool selbst die Seite [Fragenpool: Übersicht](../area_modules/Question_Bank/index.de.md).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Fragetypen >](Test_question_types/index.de.md)<br>
[Fragenpool: Detailansicht einer Frage und Metadaten >](../area_modules/Item_Detailed_View.de.md)<br>
[Fragenpool: Übersicht >](../area_modules/Question_Bank/index.de.md)<br>
[Fragenpool: Fragen importieren >](../area_modules/Question_Bank_Import_Questions.de.md)<br>
[Testeditor >](Test_editor_QTI_2.1/index.de.md)<br>
[Test: Einstellungen >](Test_settings.de.md)<br>
[Test konfigurieren >](Configure_tests.de.md)<br>
[Kprim >](Test_question_types/Kprim.de.md)<br>
[Reihenfolge >](Test_question_types/Order.de.md)<br>
[Test: Korrektur-Workflow >](Test_correction_workflow.de.md)

**Weiterführend**<br>
[Tests erstellen >](Test/index.de.md)<br>
[Kursbaustein "Selbsttest" >](Course_Element_Self_Test.de.md)

[Zum Seitenanfang ^](#configure_test_questions)
