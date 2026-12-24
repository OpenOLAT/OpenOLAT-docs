# Durchführungen: Struktur [:octicons-tag-16:{ title="ab Release 20.0 (OO-8634)" }](https://track.frentix.com/issue/OO-8634){:target="_blank"} {: #tab_structure}

Eine strukturierte Durchführung zeigt den Tab "Struktur"; den Typ wählen Sie beim Erstellen der Durchführung. In der Baumstruktur bearbeiten Sie jedes Element der Durchführung oder rufen Informationen dazu ab.

Sie finden den Tab unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Struktur"`

![Die Baumstruktur mit dem Menü Erstellen, dem Download, der Spalte Ref. mit Referenzierte Kurse und den Symbolspalten](../assets/course_planner_implementations_tab_structure1_v2_de.png){ class="shadow lightbox" title="Tab Struktur einer Durchführung · 2026.09.28" }

Tabs nach Status und Filter wie "Status", "Typ" und "Durchführungszeitraum" grenzen die Elemente ein. Mit "Alle öffnen" und "Alle schliessen" unter der Tabelle klappen Sie die Baumstruktur ganz auf oder zu.

Die Tabelle im Tab "Struktur" bietet folgende Funktionen:

- **Erstellen**: Unter dem Button "Erstellen" legen Sie weitere Elemente direkt unter der Durchführung an. Das Menü bietet nur die Elementtypen an, die der Elementtyp der Durchführung unter "Kindelemente" zulässt, dazu "Neues Element erstellen". Festgelegt werden sie in der System-Administration unter `Administration > Module > Course Planner > Segment "Elementtypen"`. Das Produkt selbst hat keine Struktur: Sie liegt in der Durchführung und geht mit "Element kopieren" auf eine neue Durchführung über.
- **Download**: Mit dem Download-Button laden Sie die angezeigte Struktur als Excel-Datei herunter.
- **Ref.**: In dieser Spalte zeigen Sie die Inhalte an, die das Element referenziert; der Detailbereich heisst "Referenzierte Kurse".
- **Stundenpläne**: In der Spalte mit dem Kalendersymbol finden Sie die Stundenpläne der Elemente.
- **Absenzen**: In der folgenden Spalte finden Sie die Absenzen, vorausgesetzt, "Absenzmanagement" ist für das Element eingeschaltet, direkt in den Optionen der Einstellungen oder über den Elementtyp.
- **Datenerhebungsvorschau**: Sind in der System-Administration das Modul "Qualitätsmanagement" und die "Datenerhebungsvorschau" eingeschaltet, können Sie bei jedem Element zur zugeordneten Datenerhebungsvorschau springen. Beides finden Sie unter: `Administration > Module > Qualitätsmanagement`.
- **Lernfortschritt**: Die Spalte zeigt den durchschnittlichen Fortschritt aller Teilnehmer:innen über alle Lernpfadkurse dieses Elements. Herkömmliche Kurse liefern keine Daten zum Lernfortschritt.
- **3 Punkte**: Am Zeilenende finden Sie die Aktionen zu einem Element: "In neuem Tab öffnen", "Bearbeiten", "Element verschieben", ein Eintrag zum Erstellen eines Unterelements, beschriftet mit dem Elementtyp (zum Beispiel «Neues Unterelement "Modul" erstellen»), "Element kopieren", "Mitgliederverwaltung" und "Löschen".

![Das Menü der drei Punkte mit allen Aktionen zu einem Element, vom Öffnen in neuem Tab bis zum Löschen](../assets/course_planner_implementations_tab_structure2_v2_de.png){ class="shadow lightbox" title="Menü der drei Punkte im Tab Struktur" }

## Ein Element verschieben [:octicons-tag-16:{ title="ab Release 20.3 (OO-8841)" }](https://track.frentix.com/issue/OO-8841){:target="_blank"} {: #move_element}

Über die Aktion "Element verschieben" unter den 3 Punkten öffnen Sie den Dialog zum Verschieben. Das zu verschiebende Element ist darin zusammen mit seinen Unterelementen farblich hervorgehoben; diese Zeilen lassen sich nicht als Ziel auswählen.

Der Dialog zeigt jede mögliche Zielposition als Radiobutton. Nicht erlaubte Zielpositionen, etwa bei einem nicht kompatiblen Elementtyp, sind ausgegraut und nicht auswählbar.

Nach der Auswahl einer Zielposition erscheinen direkt am Element die Aktionen:

* **Oben**
* **Unten**
* **Unterelement**

Ein Klick auf "Element verschieben" verschiebt das Element.

![Die möglichen Zielpositionen als Radiobuttons mit den Aktionen Oben, Unten und Unterelement, das zu verschiebende Element farbig hervorgehoben](../assets/course_planner_implementations_move_element_v2_de.png){ class="shadow lightbox" title="Dialog Element verschieben" }

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Course Planner: Durchführungen >](index.de.md)

[Zum Seitenanfang ^](#tab_structure)
