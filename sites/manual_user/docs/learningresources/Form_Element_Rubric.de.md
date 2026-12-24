# Das Formular-Element Rubrik

Mit einer Rubrik beantworten oder bewerten Personen mehrere Fragen auf derselben Bewertungsskala. Die Rubrik ist ein Element der Lernressource "Formular" und steht überall zur Verfügung, wo OpenOlat Formulare einsetzt:

* [Kursbaustein "Umfrage"](../learningresources/Course_Element_Survey.de.md)
* [Kursbaustein "Formular"](../learningresources/Course_Element_Form.de.md)
* [Kursbaustein "Bewertung"](Forms_in_Rubric_Scoring.de.md)
* [Kursbaustein "Aufgabe" mit Peer-Review](Course_Element_Task/Task_Peer_Review.de.md#peer_review_rubric)
* [Portfolio 2.0 Vorlage](Forms_in_the_ePortfolio_template.de.md)

## Einsatzbeispiele für Rubriken

In OpenOlat setzen Sie Rubriken zum Beispiel ein, um

* den Zustimmungsgrad zu einer Fragestellung abzufragen

  ![Rubrik mit Radiobuttons fragt Zustimmungsgrad zu Aussagen ab, sechs Antwortstufen von Zustimmung bis "Keine Antwort möglich"](assets/Rubrik_Beispiel1.jpg){ class="shadow lightbox" title="Rubrik beim Ausfüllen, Beispiel Zustimmungsgrad" }

<br>

* Ausprägungen zwischen zwei extremen Skalen abzufragen

  ![Rubrik mit Schiebereglern zwischen zwei Skalen-Enden, z. B. "in Präsenz" gegenüber "Online" und "alleine" gegenüber "gemeinsam mit Anderen"](assets/Rubrik_Beispiel2.jpg){ class="shadow lightbox" title="Rubrik beim Ausfüllen, Beispiel zwei Skalen-Enden" }

<br>

* Bewertungsraster für die Arbeiten der Teilnehmer:innen zu erstellen

  ![Bewertungsraster für eine Projektarbeit mit den Kriterien Inhalt, Innovation und Technik, je auf einer Skala von 1 bis 5 Punkten](assets/Rubrik_Beispiel3.jpg){ class="shadow lightbox" title="Rubrik beim Ausfüllen, Beispiel Bewertungsraster" }

<br>

* Teilnehmer:innen ihre Stärken und Schwächen selbst einschätzen zu lassen

  ![Selbsteinschätzung mit Schiebereglern zwischen Stärke und Schwäche für Kriterien wie Kreativität, Problemlösekompetenz und Spontanität](assets/Rubrik_Beispiel4.jpg){ class="shadow lightbox" title="Rubrik beim Ausfüllen, Beispiel Selbsteinschätzung" }

<br>

* Punkte je Kriterium zu vergeben

  ![Rubrik vergibt 0 bis 4 Punkte je Kriterium, Spaltenbeschriftungen mit Zahl und Bewertungstext wie "3 gut das passt"](assets/rubrik_skalentexte.jpg){ class="shadow lightbox" title="Rubrik beim Ausfüllen, Beispiel Punkte je Kriterium" }

<br>

* in einem Peer-Review andere Teilnehmer:innen zu bewerten oder Arbeiten durch Betreuer:innen bewerten zu lassen

  ![Rubrik im Peer-Review-Formular bewertet Thesen und Argumentation auf einer Skala von -- bis ++, mit Kommentarfeld je Frage](assets/Rubrik_Peer-Review.png){ class="shadow lightbox" title="Rubrik beim Ausfüllen, Beispiel Peer-Review" }

<br>

Eine Rubrik fügen Sie im [Formulareditor](Form_Editor/index.de.md) über "Inhalt hinzufügen" in das Formular ein und konfigurieren sie danach.


## Rubrik-Konfiguration im Formulareditor {: #rubric_configuration}

Eine Rubrik besteht aus Zeilen und Spalten: Die Zeilen tragen die Kriterien, Aussagen oder Fragen, die Spalten die Stufen der Bewertungsskala.

![Spaltenbeschriftung mit dem Wert je Spalte, dazu je Zeile Eine Zeile, Mehrere Zeilen und Formatiert, das Gewicht, die Verschiebepfeile und der Papierkorb](assets/formular_rubik17a.png){ class="shadow lightbox" title="Konfiguration einer Rubrik" }

Geben Sie unter "Spaltenbeschriftung" für jede Spalte die Stufe der Bewertungsskala ein, zum Beispiel sehr gut, gut, mittel, schlecht, sehr schlecht. Jede Spalte hat einen Wert, den Sie im Tab "Erweitert" des Rubrik-Inspektors unter "[Skalentyp](#rubric_scale_type)" festlegen. Der Inspektor ist das verschiebbare Fenster mit den Einstellungen der ausgewählten Rubrik.

Geben Sie in den Zeilen die Kriterien, Aussagen oder Fragen ein. Weitere Zeilen ergänzen Sie mit "Frage hinzufügen". Über jedem Textfeld wählen Sie mit "Eine Zeile", "Mehrere Zeilen" oder "Formatiert", ob der Text einzeilig, mehrzeilig oder formatiert ist. Mit den Doppelpfeilen nach oben und unten verschieben Sie eine Zeile, mit dem Papierkorb löschen Sie sie. Die letzte verbleibende Zeile lässt sich nicht löschen. Im Feld "Gewicht" geben Sie einer Zeile mehr Bedeutung: Ein Kriterium mit doppeltem oder dreifachem Gewicht zählt bei der Punktevergabe entsprechend mehr. Mit dem Gewicht 0 zählt eine Frage nicht zur Punktzahl, die maximal erreichbare Punktzahl sinkt entsprechend. In der Statistik des Kursbausteins "Bewertung" bleibt eine Frage mit dem Gewicht 0 sichtbar.

In einem Kurs kann eine Rubrik automatisch eine Punktzahl ergeben. Das nutzen der Kursbaustein "[Bewertung](../learningresources/Course_Element_Assessment.de.md)" und die Peer-Reviews im Kursbaustein "[Aufgabe](../learningresources/Course_Element_Task/index.de.md)".

Sollen Personen zwischen zwei Gegensätzen wählen, klicken Sie rechts neben der Spaltenbeschriftung auf den waagrechten Doppelpfeil "Ende einblenden". Jede Zeile hat dann links und rechts eine eigene Beschriftung, etwa "in Präsenz" und "Online", und die Skala liegt dazwischen. Mit "Ende ausblenden" entfernen Sie die rechte Beschriftung wieder.

![Rubrik mit einer Beschriftung an beiden Enden jeder Zeile und je einem eigenen Zeilenlabel wie "Audio Qualität", aktiviert über den Pfeil oben rechts](assets/Rubrik_2_enden.jpg){ class="shadow lightbox" title="Konfiguration einer Rubrik mit Beschriftung an beiden Enden" }


!!! info "Wichtig"

    Das Gewicht einer Zeile können Sie ändern, solange das Formular noch für keine Bewertung verwendet wurde, auch wenn es bereits in einem Kursbaustein eingebunden ist. Sobald ein Kursbaustein "Bewertung" oder "Aufgabe" das Formular für die Bewertung einer Person verwendet hat, ist das Gewicht gesperrt. Der Formulareditor zeigt dann die Meldung "Die Ressource wird bereits verwendet. Die Bearbeitung ist beschränkt."

## Einstellungen im Rubrik-Inspektor {: #rubric_inspector}

Im Rubrik-Inspektor legen Sie in den Tabs "Generell", "Erweitert", "Stil" und "Layout" fest, wie die Rubrik aussieht und wie OpenOlat sie auswertet.

![Im Tab Generell legen Sie Typ, Schritte, Beschreibung der Kriterien, Kommentar pro Frage, Pflicht und Keine Antwort möglich fest](assets/form_element_rubric_inspector_general_v1_de.png){ width="235" class="shadow lightbox" title="Tab Generell des Rubrik-Inspektors · 2026.11.09" }

Den Rubrik-Inspektor ziehen Sie an seiner Kopfzeile an eine andere Stelle des Formulars. So verdeckt er keine Elemente, an denen Sie gerade arbeiten.

### Generell {: #rubric_general}

Im Tab "Generell" legen Sie fest, wie die Person je Zeile bewertet und welche Angaben sie machen muss. Die Form der Bewertung wählen Sie unter "Typ".

#### Typ {: #rubric_type}

* **Diskret mit Radio**: Je Zeile wählt die Person genau einen Radio-Button. Die Spaltenbeschriftung wird angezeigt. Nur bei diesem Typ können Sie die Kriterien für einzelne Bewertungsfelder genauer beschreiben.
* **Diskret mit Sternen**: Je Zeile vergibt die Person Sterne. Die Spaltenbeschriftung erscheint nur, wenn auch "Keine Antwort möglich" eingeschaltet ist.
* **Diskret mit Slider**: Die Person schiebt einen Regler auf eine Stufe der Skala. Die Spaltenbeschriftung wird angezeigt. Dieser Typ eignet sich besonders für Zeilen mit einer Beschriftung an beiden Enden.
* **Kontinuierlich**: Wie "Diskret mit Slider", aber ohne Stufen. Eine Spaltenbeschriftung gibt es nicht.

#### Schritte {: #rubric_steps}

Das Feld "Schritte" legt die Anzahl der Spalten fest, beim Typ "Diskret mit Sternen" die höchste Anzahl Sterne. Eine kontinuierliche Rubrik hat keine Schritte.

#### Beschreibung der Kriterien {: #rubric_criteria_description}

Den Schalter "Beschreibung der Kriterien" gibt es nur beim Typ "Diskret mit Radio". Ist er eingeschaltet, öffnet das Stiftsymbol ein Eingabefeld, in dem Sie für jedes Kriterium eine genauere Beschreibung hinterlegen. So sieht die Person beim Ausfüllen, was eine Stufe bedeutet.<br>
![Das Stiftsymbol der Zeile öffnet ein Eingabefeld, in dem Sie je Wert der Skala beschreiben, was die Stufe bedeutet](assets/form_element_rubric_criteria_description_v1_de.png){ class="shadow lightbox" title="Rubrik mit Beschreibung der Kriterien · 2026.11.09" }

#### Kommentar pro Frage {: #rubric_comment_per_question}

Mit dem Schalter "Kommentar pro Frage" erhält jede Zeile ein Freitextfeld, in dem die Person ihre Bewertung kommentiert.

#### Pflicht {: #rubric_obligation}

Unter "Pflicht" legen Sie fest, ob die Rubrik "Obligatorisch" oder "Freiwillig" ist.

#### Keine Antwort möglich {: #rubric_no_answer}

Der Schalter "Keine Antwort möglich" fügt die Spalte "Keine Antwort möglich" hinzu. So gilt eine Zeile auch ohne Bewertung als beantwortet, etwa wenn ein Kriterium für eine Person nicht zutrifft.

### Erweitert {: #rubric_extended}

Im Tab "Erweitert" legen Sie fest, unter welchem Namen die Rubrik erscheint und mit welchen Werten die Reports und die Analyse des Formulars rechnen.

#### Name {: #rubric_name}

Unter "Name" geben Sie der Rubrik einen Namen. Rubriken ohne Namen nummeriert der Report durch.

!!! tip "Tipp"

    Wenn Sie planen, ein Formular mit [Verzweigungen und Frageregeln](../learningresources/Form_Question_Rules.de.md) zu erstellen, sollten Sie für Einzelauswahl- und Mehrfachauswahl-Elemente unbedingt einen sinnvollen Namen vergeben. Das erleichtert Ihnen später die Zuordnung.

#### Anzeige des Namens {: #rubric_name_display}

Unter "Anzeige des Namens" wählen Sie, ob der Name "In Durchführung" und "In Reports" erscheint.

#### Skalentyp {: #rubric_scale_type}

Unter "Skalentyp" wählen Sie die Werte der Spalten: eine aufsteigende, absteigende oder symmetrische Likert-Skala, zum Beispiel "Aufsteigende Likert-Skala (1 bis x)". Die Reports und die Analyse des Formulars verwenden diese Werte.

#### Positive Bewertung {: #rubric_positive_rating}

Unter "Positive Bewertung" legen Sie mit "Links" oder "Rechts" fest, an welchem Ende der Skala die positive Bewertung liegt. Das Trenddiagramm richtet seine Darstellung danach aus.

#### Ungenügend, Neutral, Gut {: #rubric_rating_ranges}

In den Feldern "Ungenügend", "Neutral" und "Gut" legen Sie mit einer unteren und einer oberen Grenze fest, welche Werte als ungenügend, neutral oder gut gelten. Die Reports und die Analyse des Formulars verwenden diese Bereiche.

### Stil {: #rubric_style}

Im Tab "Stil" stellen Sie die Rubrik in eine [Hinweis-Box](Form_Elements/index.de.md#form_element_alert_box), zum Beispiel um eine besonders wichtige Rubrik hervorzuheben.

### Layout {: #rubric_layout}

Im Tab "Layout" legen Sie den Abstand der Rubrik zu den übrigen Elementen des Formulars fest.


## Bewertungen im Radar-Diagramm vergleichen {: #rubric_radar}

Haben mehrere Personen dieselbe Rubrik ausgefüllt, zeigt das Radar-Diagramm auf einen Blick, wo ihre Bewertungen übereinstimmen und wo sie auseinandergehen. So sehen Sie zum Beispiel, bei welchem Kriterium eine Person deutlich strenger urteilt als die anderen. Im Peer-Review heissen die Bewertungen "Beurteilungen", im Portfolio "Einschätzungen".

Jedes Kriterium der Rubrik, also jede Zeile, bildet eine Achse des Diagramms und ist mit dem Text der Zeile beschriftet. Je weiter aussen ein Punkt auf der Achse liegt, desto weiter rechts auf der Skala hat die Person gewählt. Hat eine Zeile an [beiden Enden einen Text](#rubric_configuration), etwa links "in Präsenz" und rechts "Online", heisst die Achse "Online": Ein Punkt weit aussen bedeutet eine Bewertung nahe bei "Online". Jede Bewertung erscheint als farbige Fläche, die Legende nennt die Person dazu. Die Skala reicht bis zur Zahl, die im Feld "Schritte" steht, beim Typ "Kontinuierlich" bis 100.

Das Diagramm braucht mindestens drei Zeilen. Hat die Rubrik nur eine oder zwei, zeigt OpenOlat die Bewertungen stattdessen als farbige Punkte auf der Skala jeder Zeile.

![Radar-Diagramm mit vier Kriterien als Achsen und je einer farbigen Fläche pro Reviewer:in. Wo die Punkte auf einer Achse auseinanderliegen, urteilen die beiden unterschiedlich](assets/form_element_rubric_radar_v1_de.png){ class="shadow lightbox" title="Peer-Review, Fenster Beurteilung - Alle Reviewer:innen · 2026.12.09" }

Das Radar-Diagramm steht an zwei Orten zur Verfügung:

* **Peer-Review im Kursbaustein "Aufgabe"**: Teilnehmende klicken im Schritt "Peer-Review - Erhaltene Beurteilungen" auf "Alle Beurteilungen anzeigen". Betreuer:innen öffnen im Segment "Teilnehmer:innen" eine Person und wählen im Schritt "Peer-Review" im Segment "Erhaltene Beurteilungen" im Drei-Punkte-Menü "Beurteilungen anzeigen". Das Fenster "Beurteilung - Alle Reviewer:innen" zeigt jede Rubrik zuerst als Tabelle. Rechts über der Tabelle wechseln Sie mit dem Button "Radar-Diagramm" :o_icon_o_icon_radar_chart: zum Diagramm und mit "Tabellenansicht" :o_icon_o_icon_table: zurück. Beide Buttons zeigen nur ein Symbol, ihren Namen sehen Sie, wenn Sie mit der Maus darauf zeigen. Mehr dazu unter [Ergebnisse des Peer-Reviews ansehen](Course_Element_Task/Task_Peer_Review.de.md#process_task_view_reviews).
* **Formular in einer Portfolio 2.0 Vorlage**, wenn die Autor:in in der Aufgabe die Einschätzung "Selbsteinschätzung und Fremdeinschätzung" gewählt hat: Über dem Formular stehen Schaltflächen nebeneinander: ein Segment für die Selbsteinschätzung, eines für jede Fremdeinschätzung und das Segment "Auswertung". Das Segment "Auswertung" zeigt jede Rubrik des Formulars als Radar-Diagramm. Mehr dazu unter [Formular in der Portfolio 2.0 Vorlage](Forms_in_the_ePortfolio_template.de.md). Wann Sie die Segmente sehen, hängt von Ihrer Rolle ab:
    * **Besitzer:in des Portfolios**: sobald Sie den Eintrag mit dem Formular publiziert und Personen für die Fremdeinschätzung freigegeben haben.
    * **Betreuer:innen und weitere Personen, die eine Fremdeinschätzung abgeben**: sobald Sie Ihre eigene Einschätzung abgeschlossen haben. Voraussetzung ist, dass die Autor:in in der Aufgabe die Option "Selbsteinschätzung an eingeladenen Benutzer:innen anzeigen" eingeschaltet hat. Das Diagramm zeigt Ihre Einschätzung neben der Selbsteinschätzung, Betreuer:innen sehen auch die übrigen Fremdeinschätzungen.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Umfrage"](../learningresources/Course_Element_Survey.de.md)<br>
[Kursbaustein "Formular"](../learningresources/Course_Element_Form.de.md)<br>
[Formular als Rubrik-Bewertung](Forms_in_Rubric_Scoring.de.md)<br>
[Aufgabe mit Peer-Review](Course_Element_Task/Task_Peer_Review.de.md)<br>
[Formular in der Portfolio 2.0 Vorlage](Forms_in_the_ePortfolio_template.de.md)<br>
[Der Formulareditor](Form_Editor/index.de.md)<br>
[Kursbaustein "Bewertung"](../learningresources/Course_Element_Assessment.de.md)<br>
[Kursbaustein "Aufgabe"](Course_Element_Task/index.de.md)<br>
[Frageregeln in Formularen](../learningresources/Form_Question_Rules.de.md)<br>
[Formular-Elemente](Form_Elements/index.de.md)

**Weiterführend**<br>
[Formulare - Übersicht](Form/index.de.md)<br>
[Wie erstelle ich eine Formular-Lernressource?](../../manual_how-to/create_a_form/create_a_form.de.md)

[Zum Seitenanfang ^](#das-formular-element-rubrik)


