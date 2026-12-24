# Fragebogen Statistiken {: #survey_statistics}

Wer in einem Kurs Umfragen durchführt, sieht in den Fragebogen Statistiken, wie die Befragten geantwortet haben. Sie werten dort alle Umfragen des Kurses an einem Ort aus, drucken die Ergebnisse oder laden sie herunter.

Sie öffnen die Fragebogen Statistiken in der Kurs-Administration unter:<br>`Kurs > Administration > Fragebogen Statistiken`

![Menüpunkt Fragebogen Statistiken im geöffneten Menü Administration eines Kurses markiert](assets/statistics_survey_v1_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses" }

Der Menüpunkt erscheint, sobald der Kurs einen Kursbaustein "Umfrage" enthält. Enthält der Kurs mehrere Umfragen, wählen Sie links die gewünschte. Die Auswertung einer einzelnen Umfrage öffnen Sie auch direkt im [Kursbaustein "Umfrage"](Course_Element_Survey.de.md#view_survey_results).

## Eine Umfrage auswerten {: #evaluate_survey}

Über der Auswertung stehen vier Schaltflächen nebeneinander, die Segmente "Übersicht", "Tabellen", "Diagramme" und "Einzelne Formulare". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter:

* **Übersicht**: wie viele Personen den Fragebogen ausgefüllt haben, in welchem Zeitraum sie ihn abgegeben haben und wie lange sie dafür brauchten.
* **Tabellen**: die Antworten zu jeder Frage als Tabelle. Bei Rubriken, also Fragen mit einer Bewertungsskala, kommen Median, Varianz und Standardabweichung dazu.
* **Diagramme**: die Antworten zu jeder Frage als Diagramm, bei Rubriken mit denselben Kennwerten.
* **Einzelne Formulare**: jeder ausgefüllte Fragebogen für sich.

Mit "Drucken", "Export PDF" und "Export Excel" über den Segmenten drucken Sie die Auswertung oder laden sie herunter. "Export PDF" erscheint nur, wenn in der System-Administration der [PDF-Dienst](../../manual_admin/administration/External_Tools_PDF_Generator.de.md) eingeschaltet ist.

Ob die Auswertung anonym ist, hängt vom Formular ab. Ohne Angaben zur Person steht statt eines Namens zum Beispiel "Teilnehmer:in 1". Enthält das Formular das Element ["Angaben zur befragten Person"](Form_Elements/index.de.md#form_element_info), zeigt die Auswertung die Angaben, die es erfasst, etwa Vorname, Nachname oder E-Mail.

## Wer die Ergebnisse sieht {: #access}

Den Menüpunkt sehen Besitzer:innen und Betreuer:innen des Kurses, Lernressourcenverwalter:innen, Administrator:innen, Principals, Kursplaner:innen und Klassenlehrer:innen. Weitere Mitglieder sehen ihn, wenn ihnen das Recht "Statistiken" erteilt wurde, siehe [Vergabe zusätzlicher Rechte](Members_management.de.md#additional_rights).

Ob jemand die Ergebnisse einer Umfrage sieht, legen Sie als Besitzer:in je Umfrage mit "Resultate sichtbar für" fest:<br>`Kurs > Administration > Kurseditor > Kursbaustein "Umfrage" > Tab "Umfrage"`

Wer selbst an der Umfrage teilnehmen darf, sieht die Ergebnisse erst, nachdem er oder sie den Fragebogen ausgefüllt hat.

Zeigt OpenOlat statt der Ergebnisse die Meldung, dass Sie keinen Zugang zu den Statistiken dieser Umfrage haben, füllen Sie zuerst den Fragebogen aus oder bitten Sie die Besitzer:innen des Kurses um die Freigabe.

[Zum Seitenanfang ^](#survey_statistics)

---

## Weiterführende Informationen {: #further_information}

[Kursbaustein "Umfrage" >](Course_Element_Survey.de.md)<br>
[Externe Werkzeuge: PDF Generator >](../../manual_admin/administration/External_Tools_PDF_Generator.de.md)<br>
[Formular-Elemente >](Form_Elements/index.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Teststatistiken >](Statistics_Test.de.md)<br>
[Kursstatistiken >](Statistics_Course.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](Course_Archiving/index.de.md)

[Zum Seitenanfang ^](#survey_statistics)
