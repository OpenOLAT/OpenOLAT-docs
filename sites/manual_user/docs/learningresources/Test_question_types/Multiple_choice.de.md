# :o_icon_o_mi_qtimc: Multiple Choice {: #mc}

Mit einer Multiple-Choice-Frage prüfen Sie, ob die Teilnehmenden alle zutreffenden Antworten erkennen. Die Frage hat mindestens zwei Antworten, eine oder mehrere davon sind richtig, und die Teilnehmenden wählen alle aus, die sie für richtig halten.

Im Testeditor fügen Besitzer:innen des Tests, Administrator:innen und Lernressourcenverwalter:innen die Frage unter `Test > Administration > Testeditor > Elemente hinzufügen > Multiple Choice` hinzu. Im [Fragenpool](../../area_modules/Question_Bank_Create_Questions.de.md) wählen Sie den Typ unter `Fragenpool > Meine Fragen > Frage erstellen` im Feld "Fragetyp".

![Multiple-Choice-Frage, welche Städte in der Schweiz liegen, mit den fünf Antworten Bern, Lyon, Basel, Mailand und Genf, je mit einer Checkbox davor, noch keine gewählt](../assets/test_question_types_multiple_choice_example_v2_de.png){ class="shadow lightbox" title="Multiple Choice aus Sicht der Teilnehmenden · 2026.11.23" }

Geben Sie im Tab "Auswahl" zuerst unter "Titel" einen kurzen Titel und unter "Frage" die Frage ein.

Legen Sie danach fest, ob die Antworten in zufälliger Reihenfolge erscheinen ("Zufällige Reihenfolge"), ob sie vertikal oder horizontal angeordnet sind ("Ausrichtung der Antworten") und ob die Auswahlfelder links oder rechts stehen ("Check-box Ausrichtung").

Erfassen Sie dann die Antworttexte. Mit der Schaltfläche :o_icon_o_icon_add: fügen Sie eine Antwort hinzu, mit der Schaltfläche :o_icon_o_icon_delete: entfernen Sie eine.

Markieren Sie in der Spalte "Korrekt" alle richtigen Antworten. Mit den Pfeilen ändern Sie die Reihenfolge der Antworten.

Legen Sie zum Schluss im [Tab Punkte](../Configure_test_questions.de.md#score) der Frage die Punktzahl fest. Unter "Bewertungsmethode" stehen für Multiple-Choice-Fragen drei Methoden zur Wahl:

* **Alle korrekten Antworten**<br>
Die Teilnehmenden erhalten die "Maximal erreichbare Punktzahl" nur, wenn sie alle richtigen und keine falsche Antwort auswählen. Fehlt eine richtige Antwort oder ist eine falsche ausgewählt, erhalten sie 0 Punkte oder die "Minimal erreichbare Punktzahl", wenn diese über 0 liegt.

* **Punkte pro Antwort**<br>
Im Tab "Punkte" erscheint eine Tabelle der Antworten. Tragen Sie in der Spalte "Punkte" für jede Antwort eigene Punkte ein, auch negative. Die Teilnehmenden erhalten die Summe der Punkte der Antworten, die sie auswählen.

* **Teilpunkte**<br>
OpenOlat addiert für jede richtig markierte Antwort eine gewichtete Punktzahl und zieht für jede falsch markierte Antwort eine gewichtete Punktzahl ab. Die Formel lautet, mit der "Maximal erreichbaren Punktzahl" als maximale Punktzahl:<br>
Punktzahl = maximale Punktzahl * (Anzahl der richtig markierten Antworten / Anzahl der richtigen Antworten) - maximale Punktzahl * (Anzahl der falsch markierten Antworten / Anzahl der falschen Antworten)<br>
Sind alle Antworten richtig, entfällt der Abzug.

Mit "Min. Anzahl möglicher Antworten" und "Max. Anzahl möglicher Antworten" legen Sie im selben Tab fest, wie viele Antworten die Teilnehmenden mindestens und höchstens auswählen. Ist die Höchstzahl erreicht, sperrt OpenOlat die übrigen Antworten, bis die Teilnehmenden ein Häkchen entfernen.

Die "Minimal erreichbare Punktzahl" im selben Tab begrenzt das Ergebnis nach unten, bei neuen Fragen auf 0: Ergibt die Bewertung weniger, erhalten die Teilnehmenden diesen Wert.

## Weiterführende Informationen {: #further_information}

[Fragenpool: Fragen erstellen >](../../area_modules/Question_Bank_Create_Questions.de.md)<br>
[Testfragen konfigurieren >](../Configure_test_questions.de.md)<br>
[Fragetypen >](index.de.md)<br>
[Testeditor >](../Test_editor_QTI_2.1/index.de.md)

[Zum Seitenanfang ^](#mc)
