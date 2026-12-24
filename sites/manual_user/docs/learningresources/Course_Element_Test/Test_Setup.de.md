# Test einrichten {: #config}

Sie haben einen Test in Ihren Kurs eingebunden und legen nun fest, welchen Test der Kursbaustein zeigt, wann Teilnehmende ihn bearbeiten, wer korrigiert und welche Resultate sie danach sehen. Diese Seite richtet sich an Kursbesitzer:innen und beschreibt die Einstellungen des [Kursbausteins "Test"](index.de.md) im Kurseditor, Tab für Tab in der Reihenfolge der Oberfläche. Was folgt, sobald der Test im Kurs eingebunden ist, vom Austauschen eines Tests bis zum Archivieren der Ergebnisse, beschreibt die Seite [Tests auswerten und verwalten](Test_Results.de.md).


Den Kurseditor öffnen Besitzer:innen des Kurses, Lernressourcenverwalter:innen und Administrator:innen sowie Personen mit dem Recht "Kurseditor". Öffnen Sie den Kurseditor über `Kurs > Administration > Kurseditor`. Fügen Sie einen Kursbaustein "Test" hinzu oder wählen Sie einen bereits hinzugefügten Kursbaustein "Test". Sie sehen nun die folgenden Tabs:

![Zehn Tabs zur Konfiguration eines Kursbausteins Test, von Titel und Beschreibung bis Erinnerungen, der Tab Korrektor:innen ausgegraut](../assets/course_element_test_editor_tabs_v2_de.png){ class="shadow lightbox" title="Kursbaustein Test im Kurseditor · 2026.12.17" }

Die Tabs "Titel und Beschreibung" sowie "Layout" sind bei allen Kursbausteinen gleich. Der Tab "Korrektor:innen" ist nur aktiv, wenn im Abschnitt "Korrektur" die Option "Manuell durch Korrektor:innen" gewählt ist. Der Tab "Badges" kommt hinzu, wenn im Kurs die Vergabe von Badges aktiviert ist.



## Tab "Lernpfad" [:octicons-tag-16:{ title="ab Release 15.0 (OO-4206)" }](https://track.frentix.com/issue/OO-4206) {: #tab_learning_path}

Im Tab "Lernpfad" legen Sie unter "Durchführung" fest, ob der Test im Lernpfadkurs "Obligatorisch" oder "Freiwillig" ist oder ob der Kursbaustein gar nicht erscheint ("Ausgenommen"). Mit "Ausnahmen einschalten" gilt für bestimmte Personen oder Gruppen eine andere Durchführung. Zudem legen Sie ein "Freigabedatum", ein Datum unter "Zu bearbeiten bis" sowie die voraussichtliche "Bearbeitungszeit (Minuten)" fest, mit "Relatives Datum" auch relativ zu einem Ereignis wie dem ersten Kursbesuch. Die Felder dieses Tabs beschreibt die Seite [Lernpfadkurs - Kurseditor](../Learning_path_course_Course_editor.de.md).

Des Weiteren stehen für Tests unter "Erledigungskriterium" folgende Optionen zur Verfügung: "Kursbaustein öffnen", "Bestätigung durch Benutzer:in", "Punkte", "Bestanden" und "Test beendet".

![Feld Erledigungskriterium mit fünf Optionen markiert, gewählt ist Test beendet](../assets/course_element_test_completion_criterion_v1_de.png){ class="shadow lightbox" title="Tab Lernpfad des Kursbausteins Test · 2026.10.01" }

Erst wenn die gewählte Bedingung erfüllt ist, zeigt OpenOlat den Teilnehmenden den Fortschritt in der Lernpfadanzeige und in der Fortschrittsprozentzahl an.

[Zum Seitenanfang ^](#config)



## Tab "Test-Konfiguration" {: #tab_configuration}

Solange Sie keinen Test ausgewählt haben, zeigt der Tab "Test-Konfiguration" den Hinweis "Noch kein Test ausgewählt" und bietet drei Wege an:

* **Auswählen**: Sie verbinden den Kursbaustein mit einem Test, der bereits als Lernressource besteht.
* **Erstellen**: Sie legen eine neue Lernressource Test an, die OpenOlat gleich mit dem Kursbaustein verbindet.
* **Import**: Sie importieren einen Test, der als Datei vorliegt.

Mit "Auswählen" öffnet sich der Dialog "Test auswählen". Er zeigt zuerst die Ansicht "Meine Tests" mit allen Tests, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Tests und dann auf "Auswählen", um den Test dem Kursbaustein zuzuordnen. Die übrigen Ansichten des Dialogs beschreibt der Abschnitt [Lernressource auswählen](../General_Configuration_of_Course_Elements.de.md#select_learning_resource).

Ist der Kursbaustein bereits mit einem Test verbunden, zeigt der Tab "Test-Konfiguration" den Titel des Tests und darunter Angaben wie "Fragetypen", "Erreichbare Punkte", "Erfolgsstatus ausgeben" und "Durchläufe in diesem Kurs". Mit "Vorschau" öffnen Sie eine Vorschau des Tests. Mit dem Button "Lernressource bearbeiten" öffnen Sie die Lernressource Test. Dort fügen Sie einem neuen Test die Fragen hinzu oder bearbeiten bestehende Fragen. Den Button sehen Besitzer:innen des Tests, Lernressourcenverwalter:innen und Administrator:innen.

![Der verbundene Test mit Fragetypen, Punkten und Punkteschwelle; hier öffnen Sie die Vorschau, ersetzen den Test oder bearbeiten seine Fragen](../assets/course_element_test_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Test, Tab Test-Konfiguration · 2026.12.24" }

Mit "Ersetzen" wählen Sie einen anderen Test aus. Um einen Test zu importieren, klicken Sie auf den Pfeil daneben und dann auf "Import". Haben Teilnehmende den Test bereits bearbeitet, weist OpenOlat Sie beim Ersetzen darauf hin. Die bisherigen Resultate speichern Sie dann als Archivdatei. Was beim Ersetzen mit bisherigen Testläufen und Bewertungen geschieht, beschreibt der Abschnitt [Bereits bearbeitete Tests austauschen](Test_Results.de.md#tab_replace_tests).

Unter den Angaben zum Test legen Sie den Testzeitraum fest, danach die Bewertung, die Korrektur und unter "Report", welche Resultate die Teilnehmenden sehen. Die folgenden Abschnitte beschreiben diese Einstellungen in der Reihenfolge des Tabs.

### Testzeitraum festlegen [:octicons-tag-16:{ title="ab Release 12.3 (OO-3146)" }](https://track.frentix.com/issue/OO-3146) {: #assessment_period}

Während des Testzeitraums lässt sich der Test starten. Sobald die "bis-Zeit" erreicht ist, beendet OpenOlat den Test automatisch, auch wenn die definierte Zeitbeschränkung noch nicht abgelaufen ist. Ist "Relatives Datum" eingeschaltet, legen Sie statt eines fixen Datums ein relatives Datum fest, zum Beispiel x Tage nach dem ersten Kursbesuch. Wie Testzeitraum und Prüfungsmodus zusammenwirken, zeigt [Wie hängen die Zeiten einer Prüfung zusammen?](../../../manual_how-to/exam_preparation/exam_preparation.de.md#exam_times)

Ist hier nichts aktiviert, ist der Test jederzeit zugänglich, sofern an anderer Stelle keine Einschränkung besteht, zum Beispiel unter "Sichtbarkeit" bei herkömmlichen Kursen oder durch eine sequenzielle Reihenfolge bei Lernpfadkursen.

### Abschnitt Konfiguration Bewertung {: #section_test}

Unter der Legende "Konfiguration Bewertung" legen Sie fest, ob OpenOlat den Test mit Einstufung/Noten bewertet und ob er in die Kurs-Bewertung einfliesst. Sind für den Test bereits Bewertungen vorhanden, zeigt OpenOlat "Bewertung mit Einstufung/Noten" und "Bei Kurs-Bewertung berücksichtigen" schreibgeschützt an. Mit "Bearbeitungsmodus aktivieren" machen Sie die Einstellungen wieder bearbeitbar, siehe [Schreibschutz der Bewertungskonfiguration](../Course_Elements/index.de.md#assessment_config_read_only). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

#### Bewertung mit Einstufung/Noten {: #grading}

Wählen Sie eine der vorgegebenen Bewertungsskalen, zum Beispiel Noten, Niveaustufen oder Emojis, und passen Sie bei Bedarf die Details an, zum Beispiel die "Punkte Untergrenze" einer Stufe. Entscheiden Sie auch, ob OpenOlat die Stufe automatisch zuordnet und den Teilnehmenden anzeigt oder ob Betreuer:innen sie manuell zuordnen.

#### Bei Kurs-Bewertung berücksichtigen {: #include_in_course_assessment}

Den Schalter gibt es in [Lernpfadkursen](../Learning_path_course/index.de.md). Ist er eingeschaltet, fliesst der Test in die Kurs-Bewertung ein.

#### Skalierungsfaktor für Kurs-Bewertung {: #score_scaling}

Das Feld erscheint, wenn die Kurs-Bewertung die Punkte mit Gewichtung zusammenzählt und "Bei Kurs-Bewertung berücksichtigen" eingeschaltet ist. OpenOlat multipliziert die Punkte des Tests für die Kurs-Bewertung mit diesem Faktor. Mehr dazu unter [Kursbewertung mit Punkten: Summe mit Gewichtung](../Course_Settings_Assessment/index.de.md#evaluation_with_points_weighting).


### Abschnitt Korrektur {: #section_correction}

Unter "Korrektur" legen Sie fest, wer die Testläufe korrigiert und wann die Teilnehmenden ihre Bewertung sehen. Die Korrektur ist ein Schritt der Bewertung: Wer korrigiert, vergibt die Punkte, daraus entsteht die Bewertung des Tests. Was Bewertung, Korrektur und Einstufung unterscheidet, steht unter [Bewertung, Korrektur und Einstufung](../../area_modules/Coaching_Assessment_Orders.de.md#assessment_terms).

![Feld Korrektur mit drei Optionen markiert, gewählt ist die manuelle Korrektur durch Kursbetreuer:in oder -besitzer:in, darunter Freigabe Bewertung](../assets/course_element_test_correction_v1_de.png){ class="shadow lightbox" title="Abschnitt Korrektur im Tab Test-Konfiguration · 2026.10.01" }

#### Korrektur {: #correction_mode}

Die Korrektur läuft automatisch oder manuell. Drei Optionen stehen zur Auswahl:<br>"Automatisch": OpenOlat korrigiert alle Fragen direkt, das Resultat ist sofort für die Teilnehmenden sichtbar.<br>"Manuell durch Kursbetreuer:in oder -besitzer:in": Die Korrektur übernehmen die Betreuer:innen oder Besitzer:innen des Kurses. Für jede abgeschlossene Bearbeitung entsteht ein Auftrag im Coaching unter [Bewertungsaufträge](../../area_modules/Coaching_Assessment_Orders.de.md#tab_open_assessments), im Segment "Offene Bewertungen".<br>"Manuell durch Korrektor:innen": Die Korrektur übernehmen die Korrektor:innen, die in der Lernressource Test eingetragen sind. Ihre Aufträge erscheinen im Coaching unter [Bewertungsaufträge](../../area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments); betreuen sie selbst Kurse, dort im Segment "Korrekturaufträge". Mit dieser Wahl aktiviert OpenOlat im Kurseditor auch den Tab "Korrektor:innen", der zeigt, wer dem Test als Korrektor:in zugeordnet ist.<br><br>Enthält der Test Freitext, Datei hochladen, Zeichnen oder einen anderen manuell auszuwertenden [Fragetyp](../Test_question_types/index.de.md), ist eine manuelle Korrektur zwingend. Sie wählen sie bei Bedarf auch für einen Test, der nur aus automatisch auswertbaren Fragetypen besteht. Wann die Teilnehmenden das Resultat einer manuellen Korrektur sehen, legen Sie unter [Freigabe Bewertung](#release_assessment) fest.

!!! info "Wichtig"

    Die Option "Manuell durch Korrektor:innen" steht zur Auswahl, wenn in der Lernressource Test der [Korrektur-Workflow](../Test_correction_workflow.de.md) eingeschaltet ist. Korrektor:innen werden unabhängig vom Kursbaustein direkt an der Lernressource Test verwaltet und gelten kursübergreifend. Ist der Korrektur-Workflow eingeschaltet und eine andere Option gewählt, zeigt der Abschnitt "Korrektur" einen Hinweis: Mit dieser Einstellung entstehen keine Korrekturaufträge, empfohlen ist "Manuell durch Korrektor:innen".

#### Freigabe Bewertung {: #release_assessment}

Das Feld erscheint bei den beiden manuellen Optionen. Mit "Freigegeben" sehen die Teilnehmenden die Bewertung direkt nach der manuellen Korrektur, mit "Nicht freigegeben", sobald Sie die Bewertung freigeben. Bis dahin steht der Eintrag im Coaching unter "Bewertungsaufträge" im Segment [Freizugebende Bewertungen](../../area_modules/Coaching_Assessment_Orders.de.md#tab_assessments_to_be_released).


### Abschnitt Report {: #section_report}

Hier legen Sie fest, ob und in welcher Form die Teilnehmenden ihre Testergebnisse und ihren Leistungsstatus sehen.

#### Leistungsübersicht auf Test-Startseite anzeigen {: #show_score_info}

Wenn diese Option angewählt ist, sehen die Teilnehmenden auf der Startseite des Tests die Punkte und weitere Leistungsinformationen wie Erfolgsstatus, Anzahl der Lösungsversuche und die erreichte Stufe der Bewertungsskala.<br><br>Neben der Leistungsübersicht zeigt OpenOlat den Teilnehmenden auf Wunsch auch die konkrete Testauswertung an, dauerhaft auf der Test-Startseite und direkt nach der Bearbeitung.

#### Resultate auf Test-Startseite anzeigen {: #show_results_on_homepage}

In dieser Auswahlliste legen Sie fest, ob und unter welchen Bedingungen die Testauswertung auf der Startseite des Tests erscheint. Bei "Immer" stehen die Resultate direkt nach Beenden des Tests zur Verfügung, bei "Nein" erscheinen sie gar nicht. Bei den übrigen Optionen legen Sie mit "Von" und "Bis" fest, in welchem Zeitraum die Resultate erscheinen: nur bei nicht bestandenem Test, nur bei bestandenem Test, mit verschiedenen Zeiträumen für beide Fälle oder mit einem gemeinsamen Zeitraum.<br>![Auswahlliste Resultate auf Test-Startseite anzeigen mit sechs Optionen von Nein bis Wenn nicht bestanden oder bestanden](../assets/Test_Report_config.png){ class="shadow lightbox" title="Abschnitt Report im Tab Test-Konfiguration" }

#### Resultate nach Abgabe des Tests anzeigen {: #show_results_on_finish}

Ist dieses Kontrollkästchen aktiviert, sehen die Teilnehmenden die Testauswertung direkt nach der Abgabe.

#### Übersicht Resultate {: #results_overview}

Hier wählen Sie, in welcher Form die Ergebnisse erscheinen. Die Auswahl gilt für beide Anzeigen. Das Feld erscheint, sobald "Resultate nach Abgabe des Tests anzeigen" aktiviert oder unter "Resultate auf Test-Startseite anzeigen" eine andere Option als "Nein" gewählt ist.<br>![Fünf Kontrollkästchen unter Übersicht Resultate markiert, von Testzusammenfassung bis Lösung](../assets/course_element_test_report_summary_v1_de.png){ class="shadow lightbox" title="Abschnitt Report im Tab Test-Konfiguration · 2026.10.01" }<br>"Testzusammenfassung": zeigt unter anderem die erreichte Prozentzahl, die Bearbeitungsdauer, die Anzahl der bearbeiteten Fragen, die erreichte Punktzahl und den Status.<br>"Sektionszusammenfassung": ist nur relevant, wenn ein Test auch [Sektionen](../Configure_tests.de.md#section) enthält.<br>"Fragezusammenfassung": zeigt den Titel der Frage und die jeweils erreichten Punkte oder den passenden Prozentwert, aber nicht die Fragestellung selbst.<br>"Antwort, von Teilnehmer:in abgegeben": zeigt die Frage, alle Antwortoptionen und die Wahl der Teilnehmenden, allerdings keine Bewertung, ob die Antwort richtig oder falsch ist. Ist dies gewünscht, kombinieren Sie die Option mit weiteren Feedback-Optionen.<br>"Lösung": enthält die korrekten Antworten.<br>Je nach Kombination der Anzeigeoptionen erhalten die Teilnehmenden unterschiedliche Arten von Feedback.


[Zum Seitenanfang ^](#config)


## Tab "Optionen" {: #tab_options}

Binden Sie einen Test in einen Kurs ein, übernimmt OpenOlat standardmässig die Einstellungen aus der Konfiguration der Lernressource Test (siehe [Test: Einstellungen](../Test_settings.de.md) und [Test konfigurieren](../Configure_tests.de.md)). Im Tab "Optionen" ist deshalb "Konfiguration von Lernressource übernehmen" vorausgewählt, und der Tab zeigt die Einstellungen der Lernressource Test an.

Wollen Sie die Einstellungen für den im Kurs eingebundenen Test ändern, wählen Sie "Konfiguration anpassen" und passen die Einstellungen an. Beispielsweise definieren Sie eine Zeitbeschränkung, schränken die Anzahl der Lösungsversuche ein oder erlauben Gästen, den Test zu absolvieren. Darüber hinaus konfigurieren Sie verschiedene Darstellungsoptionen.

Ist die Option "Fragetitel anzeigen" nicht markiert, die Menü-Navigation aber erlaubt, zeigt die Navigation statt der wirklichen Titel nur anonymisierte Titel.

!!! info "Wichtig"

    Diese Anpassungen gelten für den Test in diesem Kursbaustein. Die Lernressource Test behält ihre eigene Konfiguration.

Zusätzlich richten Sie für den Test einen Informationstext (HTML-Seite) ein, den die Teilnehmenden auf der Startseite des Tests oberhalb der Start-Schaltfläche sehen. Klicken Sie dafür im Tab "Optionen" im Bereich "Informationstext (HTML-Seite)" auf "Erstellen", "Auswählen" oder "Import".

Aktivieren Sie "Verlinkung in gesamtem Ablageordner zulassen", wenn Sie im Informationstext zum Beispiel auf andere HTML-Dateien oder Grafiken verlinken möchten. Mit dieser Einstellung können versierte Teilnehmer:innen aber auch Einsicht in den gesamten Ablageordner des Kurses erhalten.


[Zum Seitenanfang ^](#config)


## Tab "Kommunikation" [:octicons-tag-16:{ title="ab Release 16.2.0 (OO-5966)" }](https://track.frentix.com/issue/OO-5966) {: #tab_communication}

Hier legen Sie fest, ob Teilnehmende während des Tests live Anfragen per Chat an die Betreuer:innen oder Besitzer:innen des Kurses senden dürfen. Das ist nur sinnvoll, wenn während eines definierten Testzeitraums auch betreuende Personen die Testdurchführung beobachten, zum Beispiel bei Online-Prüfungen oder synchronen Zulassungsprüfungen per Test.


[Zum Seitenanfang ^](#config)


## Tab "HighScore" [:octicons-tag-16:{ title="ab Release 11.3 (OO-2133)" }](https://track.frentix.com/issue/OO-2133) {: #tab_highscore}

Hier aktivieren und konfigurieren Sie für einen Test eine Highscore-Übersicht. Diese Übersicht vergleicht die Testergebnisse der Teilnehmenden und ordnet das individuelle Ergebnis im Vergleich ein.

![Highscore anzeigen mit relativem Datum, Anfangsdatum und Anonymisierung, darunter vier Anzeigeoptionen](../assets/course_element_test_highscore_v2_de.png){ class="shadow lightbox" title="Tab HighScore des Kursbausteins Test · 2026.12.17" }

Aktivieren Sie zuerst "Highscore anzeigen". Unter "Anfangsdatum (optional)" legen Sie fest, ab wann die Rangliste erscheint. Mit "Relatives Datum" geben Sie dieses Datum relativ zu einem Ereignis an, zum Beispiel zum ersten Kursbesuch. Mit "Daten der Benutzer:innen anonymisieren" erscheinen die Teilnehmenden in der Rangliste ohne Vor- und Nachnamen.

Darunter wählen Sie, was angezeigt wird: "Gratulationstitel", "Siegertreppchen", "Histogramm" und "Liste der besten Teilnehmer:innen". Mindestens eine Anzeigeoption muss aktiviert sein. Für die Liste legen Sie zusätzlich fest, ob alle oder nur die besten Teilnehmer:innen erscheinen und wie viele. Wie die Rangliste in Kursbausteinen funktioniert und wann sie erscheint, beschreibt die Seite [Kursbausteine](../Course_Elements/index.de.md#highscore).


[Zum Seitenanfang ^](#config)


## Tab "Korrektor:innen" [:octicons-tag-16:{ title="ab Release 15.0 (OO-4442)" }](https://track.frentix.com/issue/OO-4442) {: #tab_correctors}

Der Tab ist aktiv, wenn im Abschnitt "Korrektur" die Option "Manuell durch Korrektor:innen" gewählt ist, sonst ist er ausgegraut. Er zeigt die Konfiguration des Korrektur-Workflows und die Korrektor:innen, die in der Lernressource Test eingetragen sind. Über den Link zur Lernressource des Tests ändern Sie diese Angaben.


[Zum Seitenanfang ^](#config)



## Tab "E-Mail-Bestätigung" [:octicons-tag-16:{ title="ab Release 17.2.0 (OO-6672)" }](https://track.frentix.com/issue/OO-6672) {: #tab_email_confirmation}

Aktivieren Sie die "E-Mail-Bestätigung", wenn die Teilnehmenden nach Abgabe des Tests eine Bestätigung erhalten sollen. Eine Kopie der E-Mail geht auf Wunsch auch an die Besitzer:innen des Kurses, die zuständigen Betreuer:innen oder an externe E-Mail-Adressen.

Für den Text der E-Mail verwenden Sie die Vorlage und einen voreingestellten Betreff mit dem Titel des Kursbausteins. Alternativ ändern Sie beides: Wählen Sie dazu bei "Vorlage" die Option "Eigener Text", um den Text zu bearbeiten oder komplett zu ändern.

Im Text der E-Mail verwenden Sie auch Variablen wie Name oder Punktezahl. Welche Variablen zur Verfügung stehen, zeigt nach der Wahl von "Eigener Text" der Tooltip am Hilfe-Symbol neben dem Feld "E-Mail Text": `$firstName`, `$lastName`, `$fullName`, `$email`, `$username`, `$courseName`, `$courseDescription`, `$courseUrl`, `$courseElementName`, `$attempt`, `$score`, `$maxScore`, `$passed` und `$grading`. Wie Variablen in E-Mail-Texten wirken, beschreibt der [Kursbaustein "E-Mail"](../Course_Element_EMail.de.md#einsatz-von-variablen).


[Zum Seitenanfang ^](#config)


## Tab "Erinnerungen" [:octicons-tag-16:{ title="ab Release 16.0.0 (OO-5447)" }](https://track.frentix.com/issue/OO-5447) {: #tab_reminders}

Hier konfigurieren Sie Erinnerungen per E-Mail nach bestimmten Kriterien. Wie Sie Erinnerungen einrichten und versenden, beschreibt die Seite [Erinnerungen](../Course_Reminders.de.md).


[Zum Seitenanfang ^](#config)


## Tab "Badges" [:octicons-tag-16:{ title="ab Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #tab_badges}

Haben Besitzer:innen des Kurses unter `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"` die Vergabe von Badges aktiviert, zeigt der Kurseditor zu diesem Kursbaustein den Tab "Badges". Dort erstellen Sie einen Badge eigens für diesen Kursbaustein. Wie Badges entstehen und vergeben werden, beschreibt die Seite [Badges](../OpenBadges/index.de.md).


[Zum Seitenanfang ^](#config)


---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Test" >](index.de.md)<br>
[Tests auswerten und verwalten >](Test_Results.de.md)<br>
[Lernpfadkurs - Kurseditor >](../Learning_path_course_Course_editor.de.md)<br>
[Kursbausteine im Kurseditor >](../General_Configuration_of_Course_Elements.de.md)<br>
[Kursbausteine im Überblick >](../Course_Elements/index.de.md)<br>
[Wie bereite ich eine Online-Prüfung vor? >](../../../manual_how-to/exam_preparation/exam_preparation.de.md)<br>
[Lernpfadkurs - Überblick >](../Learning_path_course/index.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../Course_Settings_Assessment/index.de.md)<br>
[Fragetypen >](../Test_question_types/index.de.md)<br>
[Coaching - Bewertungsaufträge >](../../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Test: Korrektur-Workflow >](../Test_correction_workflow.de.md)<br>
[Test konfigurieren >](../Configure_tests.de.md)<br>
[Test: Einstellungen >](../Test_settings.de.md)<br>
[Kursbaustein "E-Mail" >](../Course_Element_EMail.de.md)<br>
[Erinnerungen >](../Course_Reminders.de.md)<br>
[Badges >](../OpenBadges/index.de.md)

**Weiterführend**<br>
[Badges erstellen und bearbeiten >](../OpenBadges/Create_and_Edit_Badges.de.md)<br>
[Tests auf Kursebene >](../Tests_at_course_level.de.md)<br>
[Kursbaustein "Selbsttest" >](../Course_Element_Self_Test.de.md)<br>
[Testfragen konfigurieren >](../Configure_test_questions.de.md)

[Zum Seitenanfang ^](#config)
