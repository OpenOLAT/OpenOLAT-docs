# :o_icon_o_mi_qtigapmixed: Lückentext gemischt [:octicons-tag-16:{ title="ab Release 21.0 (OO-9385)" }](https://track.frentix.com/issue/OO-9385) {: #gap_mixed}

Mit einem Lückentext gemischt prüfen Sie Text, Zahlen und Auswahl in einer einzigen Frage. Text-Lücken, numerische Lücken und Lücken mit Dropdown stehen gemeinsam im selben Fliesstext. So fragen Sie zum Beispiel eine Zahl, einen Begriff zur Auswahl und einen Begriff zum Eintippen zum selben Thema in einer Frage ab, statt mehrere Einzelfragen zu erstellen.

Im Testeditor fügen Besitzer:innen des Tests, Administrator:innen und Lernressourcenverwalter:innen die Frage unter `Test > Administration > Testeditor > Elemente hinzufügen > Lückentext gemischt` hinzu. Im [Fragenpool](../../area_modules/Question_Bank_Create_Questions.de.md) wählen Sie den Typ unter `Fragenpool > Meine Fragen > Frage erstellen` im Feld "Fragetyp".

![Lückentext gemischt mit einer leeren numerischen Lücke, einer geschlossenen Dropdown-Lücke und einer leeren Text-Lücke im selben Satz über die Schweiz](../assets/test_question_types_gap_mixed_example_v2_de.png){ class="shadow lightbox" title="Lückentext gemischt aus Sicht der Teilnehmenden · 2026.11.23" }

Geben Sie im Tab "Lückentext gemischt" unter "Titel" einen kurzen Titel und unter "Frage" den Text ein. Beim Einfügen einer Lücke wählen Sie die Eingabemethode mit dem passenden Icon in der Werkzeugleiste: drei Punkte für "Lückentext", Taschenrechner für "Lückentext numerisch", Dreieck für "Lückentext mit Dropdown". Jede Lücke konfigurieren Sie anschliessend im Dialog "Lücke erstellen" bzw. "Lücke bearbeiten", der dieselben Felder zeigt wie beim jeweiligen einzelnen Fragetyp: [Lückentext](Gap_text.de.md), [Lückentext numerisch](Gap_numerical.de.md) oder [Lückentext mit Dropdown](Gap_dropdown.de.md). Oben im Dialog steht unter "Eingabemethode" die Art der Lücke.

![Die drei Icons Lückentext, Lückentext numerisch und Lückentext mit Dropdown in der Werkzeugleiste der Frage gerahmt, im Fragetext je eine Lücke jeder Art](../assets/test_question_types_gap_mixed_toolbar_v1_de.png){ class="shadow lightbox" title="Lückentext gemischt, Werkzeugleiste im Testeditor · 2026.11.23" }

Enthält die Frage Lücken mit Dropdown, definieren Sie zusätzlich bei Bedarf globale Antwortmöglichkeiten (siehe [Lückentext mit Dropdown](Gap_dropdown.de.md)).

Die Punkte vergeben Sie im [Tab Punkte](../Configure_test_questions.de.md#score) der Frage. Unter "Bewertungsmethode" stehen "Alle korrekten Antworten", "Punkte pro Antwort", "Punkte pro Antwort und Varianten" und "Teilpunkte" zur Wahl. Mit "Punkte pro Antwort" tragen Sie unter "Punkte pro Antwortmöglichkeit" in der Spalte "Punkte" eigene Punkte ein: je Text-Lücke und numerische Lücke einen Wert, bei einer Lücke mit Dropdown einen Wert für jede ihrer Antworten. Mit "Punkte pro Antwort und Varianten" vergeben Sie zusätzlich eigene Punkte für die Varianten der Text-Lücken. Haben mindestens zwei Text-Lücken dieselbe Lösung oder dieselbe Variante, erscheint die Option "Doppelte Eingaben erlauben" wie beim [Lückentext](Gap_text.de.md).

Neue Fragen der Typen Lückentext und Lückentext numerisch nehmen nur ihre eigene Art von Lücke auf. Bestehende Fragen dieser Typen, die schon Text- und numerische Lücken zusammen enthalten, zeigen oben im Tab des Fragetyps einen Hinweis. Mit der Aktion "Zu 'Lückentext gemischt' konvertieren" wandeln Sie eine solche Frage in den Fragetyp Lückentext gemischt um.

## Weiterführende Informationen {: #further_information}

[Fragenpool: Fragen erstellen >](../../area_modules/Question_Bank_Create_Questions.de.md)<br>
[Lückentext >](Gap_text.de.md)<br>
[Lückentext numerisch >](Gap_numerical.de.md)<br>
[Lückentext mit Dropdown >](Gap_dropdown.de.md)<br>
[Testfragen konfigurieren >](../Configure_test_questions.de.md)<br>
[Fragetypen >](index.de.md)<br>
[Testeditor >](../Test_editor_QTI_2.1/index.de.md)

[Zum Seitenanfang ^](#gap_mixed)
