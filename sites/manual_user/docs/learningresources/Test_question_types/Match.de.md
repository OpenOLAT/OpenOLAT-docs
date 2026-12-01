# :o_icon_o_mi_qtimatch: Matrix [:octicons-tag-16:{ title="ab Release 11.2 (OO-2343)" }](https://track.frentix.com/issue/OO-2343) {: #matrix}

Mit einer Matrix-Frage prüfen Sie mehrere Zuordnungen auf einmal in einer Tabelle. Die Teilnehmenden kreuzen je Zeile an, welche Spalte zutrifft, als Single Choice oder als Multiple Choice pro Zeile.

Im Testeditor fügen Besitzer:innen des Tests, Administrator:innen und Lernressourcenverwalter:innen die Frage unter `Test > Administration > Testeditor > Elemente hinzufügen > Matrix` hinzu. Im [Fragenpool](../../area_modules/Question_Bank_Create_Questions.de.md) wählen Sie den Typ unter `Fragenpool > Meine Fragen > Frage erstellen` im Feld "Fragetyp".

![Matrix-Frage mit vier Kantonen als Zeilen, den vier Landessprachen von Deutsch bis Rätoromanisch als Spalten und einer leeren Checkbox in jeder Zelle](../assets/test_question_types_match_example_v1_de.png){ class="shadow lightbox" title="Matrix aus Sicht der Teilnehmenden · 2026.11.23" }

Geben Sie im Tab "Matrix" zuerst unter "Titel" den Titel und unter "Frage" die Frage ein.

Legen Sie danach unter "Zufällige Reihenfolge" fest, ob Zeilen und Spalten in zufälliger Reihenfolge erscheinen. Unter "Typ" wählen Sie, ob pro Zeile Single Choice oder Multiple Choice gilt. Die Teilnehmenden sehen in beiden Fällen in jeder Zelle eine Checkbox.

Tragen Sie dann die Beschriftungen der Spalten und der Zeilen in die Tabelle ein. Weitere Spalten und Zeilen ergänzen Sie mit "Kolonne hinzufügen" und "Zeile hinzufügen". Wählen Sie zum Schluss pro Zeile die korrekten Antworten: bei Single Choice eine Antwort pro Zeile, bei Multiple Choice eine oder mehrere.

Die Punkte legen Sie im [Tab Punkte](../Configure_test_questions.de.md#score) der Frage fest. Als Antwort zählt dabei jede angekreuzte Zelle. Unter "Bewertungsmethode" stehen für diesen Fragetyp drei Methoden zur Wahl:

* **Alle korrekten Antworten**<br>
Die Teilnehmenden erhalten die "Maximal erreichbare Punktzahl" nur, wenn sie alle richtigen und keine falsche Antwort auswählen. Fehlt eine richtige Antwort oder ist eine falsche ausgewählt, erhalten sie 0 Punkte oder die "Minimal erreichbare Punktzahl", wenn diese über 0 liegt.

* **Punkte pro Antwort**<br>
Im Tab "Punkte" erscheint eine Tabelle mit denselben Zeilen und Spalten wie im Tab "Matrix". Tragen Sie in jede Zelle Punkte ein, auch negative. Die Teilnehmenden erhalten die Summe der Punkte aller Zellen, die sie ankreuzen.

* **Teilpunkte**<br>
OpenOlat addiert für jede richtig markierte Antwort eine gewichtete Punktzahl und zieht für jede falsch markierte Antwort eine gewichtete Punktzahl ab. Die Formel lautet, mit der "Maximal erreichbaren Punktzahl" als maximale Punktzahl:<br>
Punktzahl = maximale Punktzahl * (Anzahl der richtig markierten Antworten / Anzahl der richtigen Antworten) - maximale Punktzahl * (Anzahl der falsch markierten Antworten / Anzahl der falschen Antworten)

Die "Minimal erreichbare Punktzahl" im selben Tab begrenzt das Ergebnis nach unten, bei neuen Fragen auf 0: Ergibt die Bewertung weniger, erhalten die Teilnehmenden diesen Wert.

## Weiterführende Informationen {: #further_information}

[Fragenpool: Fragen erstellen >](../../area_modules/Question_Bank_Create_Questions.de.md)<br>
[Testfragen konfigurieren >](../Configure_test_questions.de.md)<br>
[Fragetypen >](index.de.md)<br>
[Testeditor >](../Test_editor_QTI_2.1/index.de.md)

[Zum Seitenanfang ^](#matrix)
