# :o_icon_o_mi_qtimatch_draganddrop: Drag and Drop [:octicons-tag-16:{ title="ab Release 11.5 (OO-2732)" }](https://track.frentix.com/issue/OO-2732) {: #drag_drop}

Mit einer Drag-and-Drop-Frage prüfen Sie Zuordnungen wie mit einer [Matrix-Frage](Match.de.md). Die Teilnehmenden kreuzen dabei keine Kästchen an, sondern ziehen die Begriffe in die passenden Kategorien.

Im Testeditor fügen Besitzer:innen des Tests, Administrator:innen und Lernressourcenverwalter:innen die Frage unter `Test > Administration > Testeditor > Elemente hinzufügen > Drag and Drop` hinzu. Im [Fragenpool](../../area_modules/Question_Bank_Create_Questions.de.md) wählen Sie den Typ unter `Fragenpool > Meine Fragen > Frage erstellen` im Feld "Fragetyp".

![Drag-and-Drop-Frage mit den vier Begriffen Apfel, Karotte, Birne und Lauch links und den leeren Kategorien Obst und Gemüse rechts](../assets/test_question_types_drag_and_drop_example_v1_de.png){ class="shadow lightbox" title="Drag and Drop aus Sicht der Teilnehmenden · 2026.11.23" }

Geben Sie im Tab "Drag and drop" zuerst unter "Titel" den Titel und unter "Frage" die Frage ein.

Unter "Zufällige Reihenfolge" legen Sie fest, ob Begriffe und Kategorien in zufälliger Reihenfolge erscheinen.

Unter "Typ" wählen Sie "Single choice" oder "Multiple choice". Bei "Single choice" ordnen die Teilnehmenden jeden Begriff höchstens einer Kategorie zu. Bei "Multiple choice" ordnen sie einen Begriff auch mehreren Kategorien zu, jeder Kategorie höchstens einmal. Der Begriff bleibt dabei in der Liste stehen. Eine Kategorie nimmt in beiden Fällen beliebig viele Begriffe auf. Eine Grenze von einem Begriff pro Kategorie lässt sich nicht einstellen.

Unter "Ausrichtung der Antworten" legen Sie fest, wo die zuzuordnenden Begriffe im Verhältnis zu den Kategorien stehen: links, oben, rechts oder unten.

Darunter erfassen Sie in einer Tabelle die Kategorien als Spalten ("Drop-Kategorien"). Das sind die festen Felder, in welche die Teilnehmenden die Begriffe ziehen. In den Zeilen ("Begriffe") erfassen Sie die Begriffe. Eine weitere Spalte ergänzen Sie mit "Kolonne hinzufügen", eine weitere Zeile mit "Zeile hinzufügen". Kreuzen Sie zum Schluss in der Tabelle an, welcher Begriff in welche Kategorie gehört.

Die Punkte legen Sie im [Tab Punkte](../Configure_test_questions.de.md#score) der Frage fest. Als Antwort zählt dabei jede Zuordnung eines Begriffs zu einer Kategorie. Unter "Bewertungsmethode" stehen für diesen Fragetyp drei Methoden zur Wahl:

* **Alle korrekten Antworten**<br>
Die Teilnehmenden erhalten die "Maximal erreichbare Punktzahl" nur, wenn sie alle Begriffe richtig und keinen falsch zuordnen. Fehlt eine richtige Zuordnung oder ist eine falsche gesetzt, erhalten sie 0 Punkte oder die "Minimal erreichbare Punktzahl", wenn diese über 0 liegt.

* **Punkte pro Antwort**<br>
Im Tab "Punkte" erscheint eine Tabelle mit denselben Begriffen und Kategorien wie im Tab "Drag and drop". Jede Zelle steht für die Zuordnung eines Begriffs zu einer Kategorie. Tragen Sie in jede Zelle Punkte ein, auch negative. Die Teilnehmenden erhalten die Summe der Punkte aller Zuordnungen, die sie vornehmen.

* **Teilpunkte**<br>
OpenOlat addiert für jede richtig markierte Antwort eine gewichtete Punktzahl und zieht für jede falsch markierte Antwort eine gewichtete Punktzahl ab. Die Formel lautet, mit der "Maximal erreichbaren Punktzahl" als maximale Punktzahl:<br>
Punktzahl = maximale Punktzahl * (Anzahl der richtig markierten Antworten / Anzahl der richtigen Antworten) - maximale Punktzahl * (Anzahl der falsch markierten Antworten / Anzahl der falschen Antworten)

Die "Minimal erreichbare Punktzahl" im selben Tab begrenzt das Ergebnis nach unten, bei neuen Fragen auf 0: Ergibt die Bewertung weniger, erhalten die Teilnehmenden diesen Wert.

!!! info "Hinweis: Bedienung auf mobilen Geräten"

    Die Teilnehmenden bedienen diesen Fragetyp, indem sie die Begriffe ziehen. Für die Touch-Bedienung ist er nicht optimiert. Er eignet sich am besten für Tests, welche die Teilnehmenden an einem Desktop-Gerät oder Laptop bearbeiten.

## Weiterführende Informationen {: #further_information}

[Matrix >](Match.de.md)<br>
[Fragenpool: Fragen erstellen >](../../area_modules/Question_Bank_Create_Questions.de.md)<br>
[Testfragen konfigurieren >](../Configure_test_questions.de.md)<br>
[Fragetypen >](index.de.md)<br>
[Testeditor >](../Test_editor_QTI_2.1/index.de.md)

[Zum Seitenanfang ^](#drag_drop)
