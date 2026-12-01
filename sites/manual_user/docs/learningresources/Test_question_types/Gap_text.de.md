# :o_icon_o_mi_qtifib: Lückentext {: #gap}

Mit einer Lückentext-Frage prüfen Sie, ob die Teilnehmenden fehlende Begriffe in einem Text selbst eintippen. Der Text enthält Lücken, in welche die Teilnehmenden ihre Antwort schreiben.

Im Testeditor fügen Besitzer:innen des Tests, Administrator:innen und Lernressourcenverwalter:innen die Frage unter `Test > Administration > Testeditor > Elemente hinzufügen > Lückentext` hinzu. Im [Fragenpool](../../area_modules/Question_Bank_Create_Questions.de.md) wählen Sie den Typ unter `Fragenpool > Meine Fragen > Frage erstellen` im Feld "Fragetyp".

![Lückentext zu den Hauptorten der Kantone Tessin, Wallis und Graubünden mit drei leeren Lücken im Satz](../assets/test_question_types_gap_text_example_v1_de.png){ class="shadow lightbox" title="Lückentext aus Sicht der Teilnehmenden · 2026.11.23" }

Geben Sie im Tab "Lückentext" unter "Titel" einen kurzen Titel und unter "Frage" den Text ein. Lücken fügen Sie mit dem Icon mit den drei Punkten ("Lückentext") in der Werkzeugleiste des Felds "Frage" ein, dabei öffnet sich der Dialog "Lücke erstellen". Ist im Text ein Wort markiert, übernimmt OpenOlat es als "Lösung". Mit einem Klick auf eine bestehende Lücke öffnen Sie den Dialog "Lücke bearbeiten". Oben im Dialog zeigt "Eingabemethode" die Art der Lücke, hier "Lückentext". Die Art legt das Icon fest, mit dem Sie die Lücke eingefügt haben.

Für jede Lücke legen Sie folgende Einstellungen fest:

* "Lösung": Tragen Sie hier die richtige Lösung ein.
* <a id="alternatives"></a>"Alternative Antworten": Mit diesem Schalter erfassen Sie weitere akzeptierte Lösungen als Varianten. "Antwort hinzufügen" ergänzt je ein Feld. "Mehrfach hinzufügen" erfasst mehrere Varianten auf einmal, getrennt durch ein wählbares "Trennzeichen".
* "Anzeige":
    * "Platzhalter": Hier tragen Sie bei Bedarf einen Text ein, den die Teilnehmenden in der leeren Lücke sehen.
    * "Lückenlänge": Hier tragen Sie eine Länge in Zeichen für das Lückenfeld ein, zum Beispiel zur Formatierung. Die Länge der Eingabe begrenzt sie nicht.
    * "Vorschau": Zeigt an einem Beispielsatz direkt im Dialog, wie die Lücke mit Platzhalter und Lückenlänge erscheint.
* <a id="corrections"></a>"Optionen": Mit den Kontrollkästchen unter "Korrektur" legen Sie fest, wie streng OpenOlat die Antworten automatisch korrigiert:
    * "Gross- und Kleinschreibung beachten": Ist die Option gewählt, zählt die Gross- und Kleinschreibung. Sonst spielt sie für die Korrektur keine Rolle.
    * "Leerzeichen ignorieren": Leerzeichen, Tabulatoren und Zeilenumbrüche in der Antwort spielen keine Rolle, auch fehlende. Bei der Lösung "log in" gelten so "login" und eine Eingabe mit doppeltem Leerzeichen als richtig. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9560)" }](https://track.frentix.com/issue/OO-9560)
    * "Wildcard (*)": Das Zeichen * steht in der Lösung für "etwas oder nichts" und funktioniert auch in den Varianten. So deckt die Lösung "col*r" die Schreibweisen "color", "colour" und "colr" ab. Tippen die Teilnehmenden selbst ein * ein, zählt es als normales Zeichen. Eine Lösung, die nur aus Wildcards besteht, nimmt OpenOlat beim Speichern nicht an. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9384)" }](https://track.frentix.com/issue/OO-9384)

![Lösung "col*r" und die angekreuzte Option Wildcard (*) unter Korrektur, beide gerahmt](../assets/test_question_types_gap_wildcard_v1_de.png){ class="shadow lightbox" title="Dialog Lücke bearbeiten bei Lückentext · 2026.11.10" }

Die Punkte vergeben Sie im [Tab Punkte](../Configure_test_questions.de.md#score) der Frage. Unter "Bewertungsmethode" stehen "Alle korrekten Antworten", "Punkte pro Antwort", "Punkte pro Antwort und Varianten" und "Teilpunkte" zur Wahl. Mit "Punkte pro Antwort" erhält jede Lücke eigene Punkte: Unter "Punkte pro Antwortmöglichkeit" tragen Sie sie je Lücke in der Spalte "Punkte" ein. Die Varianten einer Lücke zählen dabei gleich viel wie ihre Lösung. Mit "Punkte pro Antwort und Varianten" vergeben Sie zusätzlich für jede Variante eigene Punkte, höchstens so viele wie für die Lösung.

Haben mindestens zwei Lücken dieselbe Lösung oder dieselbe Variante, erscheint im Tab "Punkte" zusätzlich die Option "Doppelte Eingaben erlauben". Steht sie auf "Nein", wertet OpenOlat eine Antwort, welche die Teilnehmenden in mehrere Lücken eintragen, nur in einer dieser Lücken als richtig. Mit "Ja" zählt sie in jeder Lücke.

## Weiterführende Informationen {: #further_information}

[Fragenpool: Fragen erstellen >](../../area_modules/Question_Bank_Create_Questions.de.md)<br>
[Testfragen konfigurieren >](../Configure_test_questions.de.md)<br>
[Fragetypen >](index.de.md)<br>
[Testeditor >](../Test_editor_QTI_2.1/index.de.md)

[Zum Seitenanfang ^](#gap)
