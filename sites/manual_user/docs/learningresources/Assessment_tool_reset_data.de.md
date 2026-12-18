# Bewertungswerkzeug - Daten zurücksetzen {: #reset_data}

Sollen Teilnehmer:innen einen Kurs oder einzelne Kursbausteine noch einmal von vorn bearbeiten, setzen Sie ihre Daten zurück. Ein Assistent (in OpenOlat "Wizard") führt Sie dabei Schritt für Schritt: Sie setzen die Daten für den gesamten Kurs oder nur für ausgewählte Kursbausteine zurück, für alle oder nur für ausgewählte Teilnehmer:innen.

Die Daten [bestimmter Teilnehmer:innen](#members) oder [Kursbausteine](#course_elements) setzen Sie auch ohne Assistent zurück.

Je nach Kursbaustein und Kurskonfiguration setzt OpenOlat zum Beispiel den Fortschritt, die Anzahl Versuche, Punkte, den Erfolgsstatus, die Freigabe der Bewertung und Erinnerungen zurück.


## Datensicherung vor dem Zurücksetzen {: #backup}

Bevor die Daten endgültig zurückgesetzt werden, können die alten Ergebnisse heruntergeladen und gespeichert werden. 

### Sicherung des gesamten Kurses {: #backup_course}

Unter `Kurs > Administration > Archivierung & Reports` können Sie Reports der Kursresultate generieren. 

![Kursarchivierung mit den Optionen "Alle Archive", "Gesamtarchive" und "Teilarchive"](assets/assessment_tool_reset_data_backup_course_v1_de.png){ class="shadow lightbox" title="Archivierung in der Kurs-Administration" }


### Sicherung eines Kursbausteins "Test" {: #backup_test}

Die Daten eines Kursbausteins "Test" können im Bewertungswerkzeug als zip-Datei heruntergeladen und gespeichert werden.

![Button "Resultate exportieren" in der Toolleiste über der Teilnehmerliste](assets/assessment_tool_reset_data_backup_course_element_test1_v1_de.png){ class="shadow lightbox" title="Kursbaustein Test im Bewertungswerkzeug" }

Die erzeugten zip-Dateien sind dann im unteren Bereich des Bildschirms aufgelistet und können heruntergeladen werden.

![Exportoptionen "Standard" und "Erweitert - mit PDF" sowie Liste bereits erstellter Exportdateien zum Herunterladen](assets/assessment_tool_reset_data_backup_course_element_test2_v1_de.png){ class="shadow lightbox" title="Dialog Export Resultate" }

[Zum Seitenanfang ^](#reset_data)

---


## Voraussetzung/Berechtigung zum Zurücksetzen {: #authorization}

**Kursbesitzer:innen** können Daten immer zurücksetzen.

**Betreuende** können Daten nur zurücksetzen, wenn sie die Berechtigung dafür erhalten haben. Dazu muss ein:e Kursbesitzer:in

1. Kurs öffnen → Administration → Einstellungen
2. Tab "Bewertung" aufrufen
3. Unter "Betreuer:innen können" die Option "Daten zurücksetzen" aktivieren
4. Speichern

[Zum Seitenanfang ^](#reset_data)

---


## Daten zurücksetzen mit dem Assistenten {: #wizard}

Mit dem Assistenten ("Wizard") setzen Sie die Daten mehrerer Teilnehmer:innen und Kursbausteine in einem Durchgang zurück. Sie starten ihn im Bewertungswerkzeug mit dem Button "Daten zurücksetzen" oben rechts: `Kurs > Administration > Bewertungswerkzeug`. Der gleichnamige Button über der Tabelle der Teilnehmer:innen erscheint erst, wenn Sie Personen markiert haben, und setzt ohne Assistent zurück, siehe [unten](#members).

![Button "Daten zurücksetzen" oben rechts](assets/assessment_tool_reset_data_wizard1_v1_de.png){ class="shadow lightbox" title="Übersicht des Bewertungswerkzeugs" }

![Wahl zwischen "Gesamter Kurs"/"Ausgewählte Kursbausteine" und "Alle Teilnehmer:innen"/"Ausgewählte Teilnehmer:innen"](assets/assessment_tool_reset_data_wizard2_v1_de.png){ class="shadow lightbox" title="Schritt Allgemeine Auswahl im Assistenten" }

Im ersten Schritt "Allgemeine Auswahl" sind "Gesamter Kurs" und "Alle Teilnehmer:innen" vorausgewählt. Wählen Sie "Ausgewählte Kursbausteine" oder "Ausgewählte Teilnehmer:innen", führt Sie der Assistent zusätzlich durch die Schritte "Auswahl Kursbausteine" oder "Auswahl Teilnehmer:innen". Im letzten Schritt "Bestätigung" kreuzen Sie an, dass Sie die Folgen verstehen. Erst dann setzt OpenOlat die Daten zurück.

![Liste der Kursbausteine zum Ankreuzen](assets/assessment_tool_reset_data_wizard3_v1_de.png){ class="shadow lightbox" title="Schritt Auswahl Kursbausteine im Assistenten" }

[Zum Seitenanfang ^](#reset_data)

---


## Daten bestimmter Teilnehmer:innen ohne Assistent zurücksetzen {: #members}

### Zurücksetzen im Bewertungswerkzeug {: #members_assessment_tool}

![Schritte 1 bis 4 markiert: Kursbaustein wählen, Tab "Teilnehmer:innen", Checkbox-Auswahl und Button "Daten zurücksetzen"](assets/assessment_tool_reset_data_member1_v1_de.png){ class="shadow lightbox" title="Kursbaustein im Bewertungswerkzeug" }

1. Öffnen Sie das Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug` und wählen Sie den Kursbaustein.<br>
Wählen Sie das Wurzelelement des Kurses (oberste Ebene), beziehen sich die folgenden Schritte auf alle Kursbausteine.
2. Tab Teilnehmer:innen wählen
3. Markieren Sie in der ersten Spalte die Kontrollkästchen der Teilnehmer:innen, deren Daten Sie zurücksetzen.
4. Sobald mindestens 1 Person selektiert ist, erscheinen über der Tabelle weitere Buttons.
Nach Klick auf den Button "Daten zurücksetzen" werden nach einer Sicherheitsabfrage die Daten der selektierten Personen zurückgesetzt.

### Zurücksetzen im Lernpfad-Werkzeug {: #members_learning_path}

1\. Klicken Sie im Kurs in der Toolbar auf "Lernpfad". Den Eintrag gibt es nur in [Lernpfadkursen](Learning_path_course/index.de.md).

![Menüpunkt "Lernpfad" hervorgehoben](assets/assessment_tool_reset_data_member2_v1_de.png){ class="shadow lightbox" title="Toolbar des Kurses" }

2\. Es öffnet sich eine Teilnehmerliste. Wählen Sie eine:n Teilnehmer:in in der Tabelle.

![Teilnehmerliste mit Fortschritt und Bestehensstatus](assets/assessment_tool_reset_data_member3_v1_de.png){ class="shadow lightbox" title="Lernpfad-Werkzeug des Kurses" }

3\. Klicken Sie auf ein 3-Punkte-Icon am Ende einer Zeile. Dort finden Sie die Option "Daten zurücksetzen". Sie können die Daten dieser Person für einzelne Kursbausteine zurücksetzen oder für den Kurs als Ganzes, wenn Sie das oberste Icon für den Gesamtkurs wählen.

![Kontextmenü einer Teilnehmerin mit Option "Daten zurücksetzen"](assets/assessment_tool_reset_data_member4_v1_de.png){ class="shadow lightbox" title="Lernpfad-Detailansicht" }


[Zum Seitenanfang ^](#reset_data)

---

## Daten bestimmter Kursbausteine ohne Assistent zurücksetzen {: #course_elements}

Je nach Kursbaustein werden folgende Daten zurückgesetzt, respektive annulliert:

* Fortschritt
* Anzahl Versuche
* Testdurchläufe
* Punkte und Erfolgsstatus
* Freigabe Bewertung
* Erinnerungen

Beim Zurücksetzen wird eine entsprechende Archivdatei mit den relevanten Daten erstellt und im Anschluss heruntergeladen. Das Archiv steht zusätzlich als Download im Leistungsnachweis der Teilnehmenden zur Verfügung.

[Zum Seitenanfang ^](#reset_data)

---


## Auswirkung des Zurücksetzens {: #impact}


### Auswirkungen im Bewertungsformular {: #impact_on_assessment_form}

Attribut | Auswirkung
---------|----------
Status | wird auf "Nicht gestartet" gesetzt
Freigabe Bewertungsstatus | wird auf "Nicht freigegeben" gesetzt
Anzahl Lösungsversuche | wird auf 0 zurückgesetzt
Punktzahl | wird zurückgesetzt
Erfolgsstatus | wird auf "Keine Angabe" gesetzt
Kommentar für andere Betreuende | wird zurückgesetzt; Export erfolgt als "assessment_coach_comment.txt" ins Archiv
Individueller Kommentar / Kommentar für Teilnehmer | wird zurückgesetzt; Export erfolgt als "assessment_comment.txt" ins Archiv
Individuelle Bewertungsdokumente | werden zurückgesetzt

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkungen auf Kommentare & Bewertungen {: #impact_on_comments_ratings}

Kommentare und Bewertungen an Kursbausteinen und am Kurs bleiben erhalten.

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkung auf Kurserinnerungen {: #impact_on_reminders}

Die Informationen über gesendete Erinnerungen werden gelöscht. (Gilt nur, wenn der gesamte Kurs zurückgesetzt wird.)

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkung auf Leistungsnachweise {: #impact_on_evidence_of_achievements}

Der Leistungsnachweis wird zum Zeitpunkt des Resets versioniert. Er bleibt im persönlichen Menü einsehbar.

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkung auf Zertifikate {: #impact_on_certificates}

Wenn der gesamte Kurs zurückgesetzt ist, wird das Zertifikat nach erfolgreicher Kursdurchführung erneut ausgestellt. 

Einmal erworbene Zertifikate werden bei den Daten der Teilnehmer:in gespeichert und sind im persönlichen Menü weiterhin einsehbar. Auch wenn ein Zertifikat abgelaufen ist oder ein Kurs ganz gelöscht wurde. 

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkung auf Kursbausteine {: #impact_on_course_elements}

Das Zurücksetzen der Daten wirkt sich individuell auf einzelne Kursbausteine aus.

Sofern der Kursbaustein einen Export ins Archiv auslöst, wird dieser immer erstellt, auch wenn keine Daten vorhanden sind.

Baustein | Auswirkung
---------|----------
Aufgabe | Alle Workflow-Daten (Zuweisung, Dokumente, Erweiterungen) zurückgesetzt; Export aller Dokumente ins Archiv
Bewertung | Formular zurückgesetzt; Export der Ergebnisse ins Archiv
Blog | Einträge bleiben erhalten
Checkliste | Alle Checkboxen zurückgesetzt; Export der Ergebnisse ins Archiv
Dateidiskussion | Dateien, Themen und Beiträge bleiben erhalten
Einschreibung | Einschreibungen in Gruppen werden entfernt
Formular | Formular zurückgesetzt; Export der Ergebnisse ins Archiv
Forum | Themen und Beiträge bleiben erhalten
Gruppenaufgabe | Wenn gesamte Gruppe zurückgesetzt wird: Alle Workflow-Daten (Zuweisung, Dokumente, Erweiterungen) zurückgesetzt; Export aller Dokumente für jeden Teilnehmer ins Archiv
LTI | Bewertungsformular zurückgesetzt
Ordner | Inhalte bleiben erhalten
Podcast | Einträge bleiben erhalten
Portfolio-Aufgabe | Link zur Portfolioaufgabe entfernt
SCORM | Versuche zurückgesetzt; Export der Versuche (csv-Datei) ins Archiv
Selbsttest | Alle Durchführungen zurückgesetzt
Struktur | Punktestand zurückgesetzt (nur herkömmlicher Kurs)
Teilnehmer:innen Ordner | Ordner zurückgesetzt; Export aller eingereichten und zurückgegebenen Dateien ins Archiv
Terminplanung | Anmeldungen bleiben erhalten
Test | Alle Versuche zurückgesetzt; Testdurchführungen bleiben bestehen und werden als ungültig markiert; Export der Testergebnisse ins Archiv
Themenvergabe | Themen-Zuweisungen werden entfernt
Themenbörse | Zuordnungen und Einschreibungen werden zurückgesetzt
Übung | Übungsdaten und -versuche zurückgesetzt; Testdurchführungen bleiben bestehen und werden als ungültig markiert; Export der Testergebnisse ins Archiv
Umfrage | Reset für alle Teilnehmenden: Zurückgesetzt und Export ins Archiv; Reset für einzelne Teilnehmende: Kein Zurücksetzen und Export, da Umfragen anonym sind
Video-Aufgabe | Alle Versuche zurückgesetzt; Durchführungen bleiben bestehen und werden als ungültig markiert; Export der Testergebnisse ins Archiv
Wiki | Einträge bleiben erhalten

[Zum Seitenanfang ^](#reset_data)

---


## Daten, die nicht zurückgesetzt werden {: #no_reset}

Die folgenden Elemente werden beim Zurücksetzen nicht gelöscht:

* Mitgliedschaftsdaten (Ausnahme: Gruppenmitgliedschaft aus dem Kursbaustein "Einschreibung")
* Logging-Daten
* Benachrichtigungsabonnements
* Chat-Protokolle
* Hochgeladene Dateien in einem öffentlichen Bereich (z. B. Ordnerbaustein)
* Forenbeiträge und andere Kommentare
* Erstellte Blog- oder Podcast-Einträge der Benutzer:innen
* Hinzugefügte Wiki-Einträge der Benutzer:innen
* Hinzugefügte Glossareinträge der Benutzer:innen

[Zum Seitenanfang ^](#reset_data)

---


## Unterschied: "Daten zurücksetzen" - "Alle Daten löschen" {: #reset_vs_delete}


Wenn Sie im Bewertungswerkzeug einen Kursbaustein "Test" gewählt haben, stehen Ihnen sowohl Möglichkeiten zum Zurücksetzen als auch zum Löschen der Daten zur Verfügung. Worin bestehen die Unterschiede?

![Drei Bedienelemente markiert: "Daten zurücksetzen" mit Assistent, "Daten zurücksetzen" ohne Assistent und "Alle Daten löschen"](assets/assessment_tool_reset_data_distinguish_v1_de.png){ class="shadow lightbox" title="Kursbaustein Test im Bewertungswerkzeug" }

| Daten zurücksetzen<br>mit Assistent<br>(1 im Bild) | Daten für ausgewählte einzelne Teilnehmer:innen ohne Assistent zurücksetzen<br>(2 im Bild) | Alle Daten löschen<br>(3 im Bild) |
| ----------------- | ----------------- | ----------------- |
| Mit diesem Button öffnen Sie den Assistenten ("Wizard").<br>OpenOlat setzt die Daten nach Ihren Angaben im Assistenten zurück. | Mit diesem Button werden nur die Daten der selektierten Teilnehmer:innen zurückgesetzt.<br>&nbsp; | Mit diesem Button werden alle bisher in diesem Kursbaustein gemachten Eingaben von allen Teilnehmer:innen komplett gelöscht. |
|<b>Beispiel: |<b>Alle haben 3 Versuche, den Test zu bestehen.| |
| Im Assistenten sind "Gesamter Kurs" und "Alle Teilnehmer:innen" vorausgewählt. Ohne weitere Auswahl wird bei allen Teilnehmer:innen und in allen Kursbausteinen die Zahl der Versuche wieder auf 0 gesetzt. Auch "Bestanden" und die übrigen Werte aus [dieser Liste](#course_elements) werden zurückgesetzt. Die Daten der bereits gemachten Lösungsversuche ("Test-Runs") bleiben jedoch erhalten und weiterhin im Bewertungswerkzeug sichtbar. | Sie wählen in der Liste eine Person aus und klicken auf "Daten zurücksetzen". Nur bei dieser Person und nur in diesem Kursbaustein wird die Zahl der Versuche wieder auf 0 gesetzt. Auch "Bestanden" und die übrigen Werte aus [dieser Liste](#course_elements) werden zurückgesetzt. Die anderen Teilnehmer:innen und die anderen Kursbausteine behalten ihre Daten. Die Test-Runs bleiben auch hier erhalten. | Alle Daten der bereits gemachten Lösungsversuche ("Test-Runs") werden bei allen Teilnehmer:innen gelöscht. Punkte, "Bestanden" und die Zahl der Versuche setzt OpenOlat zurück. Vorher erstellt OpenOlat ein Archiv der Daten, das Ihr Browser als ZIP-Datei herunterlädt.<br>&nbsp;<br>&nbsp; |


[Zum Seitenanfang ^](#reset_data)

---


## Weiterführende Informationen {: #further_information}

[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Bewertungswerkzeug: Teilnehmer:innen >](Assessment_tool_tab_Users.de.md)<br>
[Kurs löschen >](Course_Delete.de.md)<br>
[Benutzer:in löschen >](../../manual_admin/usermanagement/Delete_User.de.md)

[Zum Seitenanfang ^](#reset_data)



