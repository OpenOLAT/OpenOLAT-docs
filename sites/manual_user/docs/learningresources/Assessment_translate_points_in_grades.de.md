# Einstufung/Noten {: #rating_grades}

[:octicons-tag-16:{ title="ab Release 16.2 (OO-6009)" }](https://track.frentix.com/issue/OO-6009)

Vergibt ein bewertbarer Kursbaustein wie ein Test oder eine Aufgabe Punkte, kann OpenOlat diese Punkte auch in Noten umrechnen.

Die Einstufung ergänzt die Bewertung: Ohne Einstufung besteht die Bewertung eines Kursbausteins aus Punkten und gegebenenfalls "Bestanden". Mit Einstufung kommt die Note dazu, und das Bewertungssystem bestimmt, ob die Punktzahl als bestanden gilt. Was Bewertung, Korrektur und Einstufung unterscheidet, steht unter [Bewertung, Korrektur und Einstufung](../area_modules/Coaching_Assessment_Orders.de.md#assessment_terms).

Kursbesitzer:innen können die Funktion im Kurseditor aktivieren und dort konfigurieren.


## Konfigurieren eines Kursbausteins für Einstufungen und Noten

!!! tip "Voraussetzung"

    Systemadministrator:innen haben das Modul Einstufung/Noten in der System-Administration unter `Administration > e-Assessment > Einstufung/Noten` eingeschaltet, und mindestens ein Bewertungssystem ist aktiviert.

1. **Einstufung/Noten für einen Kursbaustein aktivieren**<br>
Gehen Sie in den Kurseditor und wählen Sie den Kursbaustein, für den die Einstufung aktiviert werden soll. Im Tab "Bewertung" können Sie die Einzelheiten einrichten
(bei Tests im Tab "Test-Konfiguration"). Achten Sie darauf, dass auch "Punkte vergeben" aktiviert ist, und aktivieren Sie "Bewertung mit Einstufung/Noten".
2. **Zuweisung wählen**<br>
Sie können zwischen manueller und automatischer Zuweisung wählen. Bei der Zuweisung "Automatisch bei Punktänderungen" vergibt OpenOlat die Note selbst. Bei der Zuweisung "Manuell" löst die betreuende Person die Zuordnung aus und macht sie für die Teilnehmenden sichtbar. Die offenen Fälle sammelt das Coaching unter [Bewertungsaufträge](../area_modules/Coaching_Assessment_Orders.de.md#tab_open_classifications_scores) im Segment "Offene Einstufungen/Noten". Betreuende ohne Besitzrecht weisen dort zu, solange die Option "Einstufung/Noten zuweisen" eingeschaltet ist. Die Option ist standardmässig eingeschaltet. In Lernpfadkursen schalten Kursbesitzer:innen sie unter `Kurs > Administration > Einstellungen > Tab "Bewertung"` im [Abschnitt Berechtigungen](Course_Settings_Assessment/index.de.md#section_assessment_rights) aus oder ein, herkömmliche Kurse haben diesen Abschnitt nicht.

3. **Bewertungsskala auswählen und anpassen**<br>
Definieren Sie die minimalen und maximalen Punkte (speichern) und klicken Sie auf "Bewertungsskala bearbeiten". Es öffnet sich das Fenster "Bewertungsskala bearbeiten". Beim ersten Öffnen steht im Feld "Bewertungssystem" das [Standard-Bewertungssystem](../../manual_admin/administration/Assessment_translate_points_in_grades_admin.de.md#default_rating_system), das Systemadministrator:innen in der System-Administration für die Instanz festlegen. [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9596)" }](https://track.frentix.com/issue/OO-9596) Mit "Ändern" wählen Sie ein anderes aktiviertes Bewertungssystem. Anschliessend passen Sie die Bewertungsskala weiter an. Änderungen an der Bewertungsskala gelten sofort, auch ohne Publikation des Kurses.

    ![Beim ersten Öffnen ist das Standard-Bewertungssystem vorausgewählt, hier noten.de mit Bestanden mit 4, darunter Punktebereiche je Note und das Diagramm, das Punkte und Noten zuordnet](assets/assessment_translate_points_in_grades_rating_scale_v1_de.png){ class="shadow lightbox" title="Dialog Bewertungsskala bearbeiten · 2026.10.22" }

4. **Speichern**

[Zum Seitenanfang ^](#rating_grades)

---

## Grenzwerte der Bewertungsskala lesen {: #grade_boundaries}

In der Bewertungsskala wird jeder Note bzw. Stufe ein Punktebereich mit einem "von"- und einem "bis"-Wert zugeordnet. Die Spalte "Punkte" zeigt diesen Bereich, die Spalte daneben die zugehörige Note. Diese zweite Spalte trägt das Label des Bewertungssystems als Überschrift, bei noten.ch und noten.de zum Beispiel "Note".

Bei automatisch berechneten Skalen kann der "bis"-Wert einer Stufe mit dem "von"-Wert der nächsthöheren Stufe übereinstimmen. Ein und derselbe Punktewert erscheint dann in zwei aufeinanderfolgenden Zeilen. In diesem Fall gilt:

!!! info "So wird der Grenzwert gelesen"

    Der Grenzwert gehört immer zur höheren Stufe. Der "von"-Wert einer Stufe ist also eingeschlossen, der "bis"-Wert ausgeschlossen (der "bis"-Wert zählt bereits zur nächsthöheren Stufe).

**Beispiel** (Bewertungssystem noten.ch, erreichbare Punkte 0 bis 5):

| Punkte | Note |
| ------ | ---- |
| 3.25 bis 3.75 | 4.5 |
| 3.75 bis 4.25 | 5 |

Ein Ergebnis von genau 3.75 Punkten ergibt die Note 5 und nicht die Note 4.5, weil der Grenzwert zur höheren Stufe zählt. Ein Ergebnis von 3.74 Punkten ergibt dagegen die Note 4.5.

[Zum Seitenanfang ^](#rating_grades)

---

## Noten im Bewertungswerkzeug [:octicons-tag-16:{ title="ab Release 16.2 (OO-6008)" }](https://track.frentix.com/issue/OO-6008)

Die Bewertungsskala zeigt sich auch im Bewertungswerkzeug.

* **Segment "Übersicht" eines Kursbausteins**:<br>
Die Kennzahlen der Bewertung enthalten auch die Noten, dazu die Normalverteilung und wichtige Einstellungen.

* **Segment "Teilnehmer:innen" eines Kursbausteins**:<br>
Die Noten stehen in einer eigenen Spalte hinter der Punktzahl. Blenden Sie die Spalte bei Bedarf über das Zahnrad-Symbol ein. Ist die Zuweisung auf "Manuell" gestellt, weisen Sie die Noten hier zu.

Um die Bewertungsskala nachträglich anzupassen, klicken Sie im Segment "Teilnehmer:innen" über der Liste auf "Bewertungsskala anpassen". OpenOlat berechnet bereits vergebene Noten mit der neuen Skala neu und zeigt Ihnen die Änderungen, bevor Sie bestätigen. Bei der Zuweisung "Manuell" wählen Sie im selben Ablauf, wer neu eine Note erhält.

[Zum Seitenanfang ^](#rating_grades)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Bewertungsaufträge >](../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)<br>
[e-Assessment Administration: Einstufung/Noten >](../../manual_admin/administration/Assessment_translate_points_in_grades_admin.de.md)

**Weiterführend**<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)<br>
[Das Bewertungsformular >](The_assessment_form.de.md)<br>
[Tests auf Kursebene >](Tests_at_course_level.de.md)

[Zum Seitenanfang ^](#rating_grades)
