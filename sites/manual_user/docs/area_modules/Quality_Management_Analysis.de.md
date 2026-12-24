# Qualitätsmanagement: Analyse {: #Quality_Management_Analysis}


## Reports und Analysen [:octicons-tag-16:{ title="ab Release 13.0 (OO-3687)" }](https://track.frentix.com/issue/OO-3687) {: #reports_analysis}

Eine [Datenerhebung](Quality_Management_Data_Collections.de.md) kann z.B. über mehrere Kurse hinweg durchgeführt werden.
Zu jeder Datenerhebung gibt es einen Report.

![Eine Datenerhebung verknüpft ein Formular mit Kursen, Betreuer:innen und Curricula und liefert einen Report für den Befragungszeitraum](assets/quality_management_case2_v1_de.png){ class="lightbox" title="Datenerhebung im Modul Qualitätsmanagement" }

Das Analyse-Werkzeug kann **über mehrere Datenerhebungen/Reports hinweg** eine Auswertung vornehmen.

![Zwei Datenerhebungen mit demselben Formular liefern je einen Report, das Analyse-Werkzeug fasst beide zu einer Analyse zusammen](assets/quality_management_analysis_v2_de.png){ class="lightbox" title="Vom Formular zur Analyse" }

!!! info "Wichtig"

    Reports werden immer bei Aufruf aus den aktuell vorhandenen Daten der Datenbank zusammengestellt und angezeigt. Es wird also kein Dokument erzeugt, sondern der aktuelle Status angezeigt. (Wird ein Dokument benötigt, müsste das über einen Export erstellt werden.)

    Eine Analyse ist sozusagen ein Sammelreport, der aus dem Zusammenführen mehrerer Report-Abfragen entsteht.

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse öffnen {: #open_analysis}

Um Analysen des Qualitätsmanagements einzusehen, klicken Sie auf den Link **"Analyse-Werkzeug öffnen"** im Abschnitt Analyse.

![Abschnitt Analyse mit dem Link Analyse-Werkzeug öffnen und Eintrag Qualitätsmanagement im Menü Mehr markiert](assets/quality_management_analysis_menu1_v1_de.png){ class="shadow lightbox" title="Startseite des Qualitätsmanagements" }

Anschliessend wählen Sie Ihre Analyse aus und klicken dort auf **"Öffnen"**.

![Karte einer gespeicherten Analyse mit Erstellungsdatum, erster und letzter Datenerhebung, Anzahl Datenerhebungen und Teilnahmen sowie dem Link Öffnen](assets/quality_management_analysis_menu2_v1_de.png){ class="shadow lightbox" title="Bereich Analyse im Qualitätsmanagement" }


Eine Analyse kann nur aus Datenerhebungen/Reports erstellt werden, die das gleiche Formular als Grundlage haben (um Vergleichbarkeit zu gewährleisten). Werden verschiedene Formulare verwendet, benötigt es pro Formular auch eine eigene Analyse.

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analysieren von Datenerhebungen {: #analyzing_data_collections}

Sobald Sie das Analyse-Werkzeug öffnen, stellt OpenOlat die Analyse aus den aktuellen Daten zusammen.

Das Analyse-Werkzeug wertet die Daten aus verschiedenen [Datenerhebungen](Quality_Management_Data_Collections.de.md) aus. Es sind die gleichen Daten, die auch der Report einer einzelnen Datenerhebung verwendet.

Qualitätsverwalter:innen und Administrator:innen haben jederzeit Zugriff auf die Reports, auch während eine Datenerhebung noch läuft und weitere Befragungsergebnisse eingehen können.
In Analysen, die einem "Sammelreport" aus mehreren Datenerhebungen entsprechen, werden dagegen nur abgeschlossene Datenerhebungen angezeigt.

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Datenquellen {: #data_source}

Für die Datengrundlage einer Analyse gelten die folgenden Regeln:

* Für Analysen werden nur aus bereits beendeten [Datenerhebungen](Quality_Management_Data_Collections.de.md) Daten berücksichtigt. (Eine Datenerhebung schliesst sich am Ende des definierten Zeitfensters selbst ab.)

* Sowohl bei Datenerhebungen als auch bei Analysen werden nur Daten berücksichtigt, die der Organisation der Qualitätsverwalter:in entstammen.

* Mit Filtern kann eine Auswahl getroffen werden. Für Analysen werden dann die im Filter definierten Erhebungen als Datenquelle berücksichtigt. Wenn keine Eingrenzung durch einen Filter besteht, berücksichtigt OpenOlat alle Erhebungen, die mit dem Formular dieser Analyse durchgeführt wurden.

![Filterbereich mit Datenerhebungen von und bis, Beurteilungsgegenstand, Organisation und Rolle der Teilnehmer:innen, geöffnet über den Button Filter rechts oben](assets/quality_management_analysis_filter_v1_de.png){ class="shadow lightbox" title="Tab Übersicht einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Wer hat Zugriff auf Analysen? {: #access}

Auf Analysen greifen Qualitätsverwalter:innen, Administrator:innen und Principals zu. Principals sehen die Analysen nur. Eine Ansicht hält die gewählten Filter und Einstellungen einer Analyse fest. Ansichten speichern und löschen ("Ansicht speichern", "Ansicht löschen") Qualitätsverwalter:innen und Administrator:innen.

Sie können die Analysen über die Hauptnavigation aufrufen unter:<br>
`Qualitätsmanagement > Analyse`

Werden Organisationen genutzt, dann gilt: <br>
Sowohl bei Datenerhebungen als auch bei Analysen sehen Qualitätsverwalter:innen nur die Daten der Organisationen, für die sie die Rolle haben.

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Der Farbcode in Analysen {: #color_code}

**Welche Farbcodes gibt es?**<br>
Innerhalb des Qualitätsmanagements werden 3 Farben für 3 Kategorien verwendet:

* grün = Gut
* gelb = Neutral
* rot = Ungenügend


**Wo sind diese Farbcodes zu finden?**<br>
Die Beurteilung wird in den einzelnen Reports und in der Analyse verwendet, z.B. in der Heatmap.
Zudem basieren die Kriterien einiger Datenerhebungsgeneratoren auf diesen Bereichseinteilungen.


**Einstellung: Wann erscheint welcher Farbcode?**<br>
Die 3 Kategorien "Gut", "Neutral" und "Ungenügend" werden im Rubrik-Element definiert und voneinander abgegrenzt:

Gehen Sie dazu folgendermassen vor:

- Formular im Autorenbereich auswählen und öffnen
- Formular editieren: `Formular > Administration > Formulareditor`
- Rubrik-Element selektieren
- Inspektor öffnen (Klick auf das Zahnrad-Icon links oben beim Auswahlrahmen)
- Im Inspektor das Tab "Erweitert" wählen
- Geben Sie dort die Werte für "Ungenügend", "Neutral" und "Gut" ein.

![Tab Erweitert im Inspektor der Rubrik mit den Wertebereichen Ungenügend, Neutral und Gut markiert, dazu das Zahnrad-Icon des Rubrik-Elements](assets/quality_management_analysis_colorcode_definition_v1_de.png){ class="lightbox" title="Rubrik-Element im Formulareditor" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse: Tab Übersicht {: #tab_overview}

Die ersten 4 Tabs (Übersicht, Tabellen, Diagramme, Einzelne Formulare) zeigen das Gleiche wie die gleichnamigen Segmente im [Report einer Datenerhebung](Quality_Management_Data_Collections.de.md#tab_report). Die Analyse wertet jedoch mehrere Datenerhebungen zusammen aus.

Der Tab "Übersicht" beginnt mit den Kennzahlen, zum Beispiel der Rücklaufquote. Darunter folgt für jede Rubrik ein Diagramm:

* Jeder Balken zeigt den Durchschnitt einer Frage über alle Datenerhebungen.
* Der Balken T zeigt den Durchschnitt aller Fragen der Rubrik.
* Was die Farben der Balken bedeuten, steht unter [Der Farbcode in Analysen](#color_code).

Zuunterst zeigt das Diagramm "Bearbeitungsdauer", wie lange die Teilnehmer:innen für das Formular gebraucht haben.

![Kennzahlen mit Anzahl Datenerhebungen und Rücklaufquote, Balkendiagramm Gesamttotal Rubriken mit rot und grün eingefärbten Balken je Frage und dem Balken T](assets/quality_management_analysis_overview_v1_de.png){ class="shadow lightbox" title="Tab Übersicht einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---



## Analyse: Tab Tabellen {: #tab_table}

In der tabellarischen Darstellung werden alle Antworten aller Elemente des Formulars detailliert aufgeführt.

![Tabelle mit den Antworten je Frage in den Spalten 1 bis 6, Anzahl, Median, Varianz, Standardabweichung und farbig markiertem Durchschnitt](assets/quality_management_analysis_tables_v1_de.png){ class="shadow lightbox" title="Tab Tabellen einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse: Tab Diagramme {: #tab_diagram}

Die Diagramme gründen auf den gleichen Daten wie die tabellarische Darstellung.

![Balkendiagramm der Antwortverteilung je Frage mit den Kennzahlen Anzahl Antworten, Median, Varianz, Standardabweichung und Durchschnitt](assets/quality_management_analysis_graphs_v1_de.png){ class="shadow lightbox" title="Tab Diagramme einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse: Tab Einzelne Formulare {: #tab_forms}

Für Einsichtnahme in die Datengrundlage, können auch die Formulare der einzelnen Teilnehmer:innen angesehen werden.

![Liste der Teilnehmer:innen mit Vorname und Nachname und einem Auge-Icon zum Öffnen des einzelnen Formulars](assets/quality_management_analysis_single_form_v1_de.png){ class="shadow lightbox" title="Tab Einzelne Formulare einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse: Tab Heatmap {: #tab_heatmap}

In der Heatmap werden die problematischen Stellen visualisiert und schneller ersichtlich.
Die Daten können dort nach verschiedenen Kriterien gruppiert und gefiltert werden.

Die Verwendung der Farben und ihre Zuordnung zu einem bestimmten Qualitätsbereich (gut, neutral, ungenügend) wird im Rubrik-Element des Formulars definiert.

Die Grösse der Punkte symbolisiert die Anzahl der Antworten.

Mit diesen Hilfsmitteln wird ein Vergleichen ermöglicht.

![Heatmap mit drei Gruppierungen und der Option Nur ungenügende, je Datenerhebung farbige Punkte für die Fragen F1 bis F7, den Durchschnitt und Trend Detail](assets/quality_management_analysis_heatmap_filter_v1_de.png){ class="shadow lightbox" title="Tab Heatmap einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse: Tab Trend [:octicons-tag-16:{ title="ab Release 13.2 (OO-3777)" }](https://track.frentix.com/issue/OO-3777) {: #tab_trend}

In der **Heatmap** sieht man ob eine **Gesamtbewertung** über die gesamte Zeitdauer gut oder schlecht ist.

Im **Trend** sieht man dagegen, ob ein Beurteilungsgegenstand **im Verlauf der Zeit** unterschiedlich beurteilt worden ist.

Wurden Massnahmen eingeleitet, wird im Trend ersichtlich, ob und ab wann die Massnahmen etwas genützt haben.

![Trend mit Gruppierung nach Beurteilungsgegenstand Kurs, zeitlicher Gruppierung Jahr und Durchschnittswerten 2019 bis 2023 mit Pfeilsymbolen für die Entwicklung](assets/quality_management_analysis_trend3_v1_de.png){ class="shadow lightbox" title="Tab Trend einer Analyse" }

[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analysen drucken und exportieren {: #print_export}

Für Export (pdf, Excel) und Ausdruck der erstellten Analysen stehen rechts oben mehrere Buttons zur Verfügung.

![Buttons Export Excel, Export PDF und Drucken rechts oben markiert](assets/quality_management_analysis_export_v1_de.png){ class="shadow lightbox" title="Tab Übersicht einer Analyse" }


[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Analyse für Organisationen {: #analysis_for_org_units}

Eine Analyse für eine bestimmte Organisation setzt das Modul "Organisationen" voraus. Systemadministrator:innen schalten es in der System-Administration ein:<br>
`Administration > Module > Organisationen`

Die Rolle Qualitätsverwalter:in lässt sich dann für einzelne Organisationen vergeben. So greifen Qualitätsverwalter:innen nur auf die Daten der Organisationen zu, für die sie die Rolle haben. Wie Sie eine Rolle auf eine Organisation begrenzen, beschreibt die Seite [Rollen und Rechte](../basic_concepts/Roles/index.de.md#orgunit).

Haben Qualitätsverwalter:innen Zugriff auf mehrere oder alle Organisationen, schränken sie beim Erstellen einer Datenerhebung die Befragung auf die gewünschten Organisationen ein. Dazu wählen sie im Tab "Konfiguration" der Datenerhebung im Feld "Organisationen" die Organisationen aus.

![Auswahlliste Organisationen mit OpenOLAT und drei untergeordneten Organisationen markiert](assets/quality_management_analysis_orgunit_v1_de.png){ class="shadow lightbox" title="Tab Konfiguration einer Datenerhebung" }


[Zum Seitenanfang ^](#Quality_Management_Analysis)

---


## Weiterführende Informationen {: #further_information}

[Qualitätsmanagement: Datenerhebung >](Quality_Management_Data_Collections.de.md)<br>
[Der Formulareditor >](../learningresources/Form_Editor/index.de.md)<br>
[Qualitätsmanagement: Übersicht >](Quality_Management/index.de.md)<br>
[Das Formular-Element Rubrik >](../learningresources/Form_Element_Rubric.de.md)<br>
[Qualitätsmanagement: Datenerhebungsgeneratoren >](Quality_Management_Data_Collection_Generators.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)

[Zum Seitenanfang ^](#Quality_Management_Analysis)
