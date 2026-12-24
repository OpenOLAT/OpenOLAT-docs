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

Kursbesitzer:innen setzen Daten im Bewertungswerkzeug und im Lernpfad-Werkzeug zurück, bis der Kurs den Status "Beendet" erhält.

Sollen auch Betreuer:innen Daten zurücksetzen, erteilt ihnen ein:e Kursbesitzer:in die Berechtigung dafür, für jedes der beiden Werkzeuge einzeln.

**Berechtigung für das Bewertungswerkzeug**

1. Öffnen Sie im Kurs die Rechte: `Kurs > Administration > Mitgliederverwaltung > Rechte`.
2. Kreuzen Sie in der Zeile der Kursbetreuer:innen oder der Betreuer:innen einer Gruppe das Recht "Bewertungs-Werkzeug" an. Es gilt für alle Personen in dieser Rolle.
3. Klicken Sie auf "Speichern".

Mit diesem Recht sehen und bewerten die Betreuer:innen alle Teilnehmer:innen des Kurses und können in Tests auch alle Daten löschen. Mehr dazu: [Recht "Bewertungs-Werkzeug" >](Members_management.de.md#right_assessment_tool)

**Berechtigung für das Lernpfad-Werkzeug**

In Lernpfadkursen setzen Sie Daten auch über den Eintrag "Lernpfad" in der Toolbar zurück, siehe [Zurücksetzen im Lernpfad-Werkzeug](#members_learning_path). So geben Sie den Betreuer:innen diese Möglichkeit:

1. Öffnen Sie im Kurs die Einstellungen zur Bewertung: `Kurs > Administration > Einstellungen > Tab "Bewertung"`.
2. Wählen Sie im [Abschnitt "Berechtigungen"](Course_Settings_Assessment/index.de.md#section_assessment_rights) unter "Betreuende können" die Option "Daten von Teilnehmenden zurücksetzen".
3. Klicken Sie auf "Speichern".

[Zum Seitenanfang ^](#reset_data)

---


## Daten zurücksetzen mit dem Assistenten {: #wizard}

Mit dem Assistenten ("Wizard") setzen Sie die Daten mehrerer Teilnehmer:innen und Kursbausteine in einem Durchgang zurück. Sie starten ihn im Bewertungswerkzeug mit dem Button "Daten zurücksetzen" oben rechts: `Kurs > Administration > Bewertungswerkzeug`. Der gleichnamige Button über der Tabelle der Teilnehmer:innen erscheint erst, wenn Sie Personen markiert haben, und setzt ohne Assistent zurück, siehe [unten](#members).

![Bewertungswerkzeug mit dem Button "Daten zurücksetzen" oben rechts, über den Sie den Assistenten starten](assets/assessment_tool_reset_data_wizard1_v2_de.png){ class="shadow lightbox" title="Bewertungswerkzeug > Übersicht · 2026.12.18" }

![Schritt "Allgemeine Auswahl" mit den vorausgewählten Optionen "Gesamter Kurs" und "Alle Teilnehmer:innen", die Sie auf ausgewählte Kursbausteine oder Teilnehmer:innen einschränken können](assets/assessment_tool_reset_data_wizard2_v2_de.png){ class="shadow lightbox" title="Assistent Daten zurücksetzen, Schritt Allgemeine Auswahl · 2026.12.18" }

Im ersten Schritt "Allgemeine Auswahl" sind "Gesamter Kurs" und "Alle Teilnehmer:innen" vorausgewählt. Wählen Sie "Ausgewählte Kursbausteine" oder "Ausgewählte Teilnehmer:innen", führt Sie der Assistent zusätzlich durch die Schritte "Auswahl Kursbausteine" oder "Auswahl Teilnehmer:innen". Im letzten Schritt "Bestätigung" kreuzen Sie an, dass Sie die Folgen verstehen. Erst dann setzt OpenOlat die Daten zurück.

![Schritt "Auswahl Kursbausteine" mit der Liste, in der Sie die Kursbausteine ankreuzen, deren Daten OpenOlat zurücksetzt](assets/assessment_tool_reset_data_wizard3_v2_de.png){ class="shadow lightbox" title="Assistent Daten zurücksetzen, Schritt Auswahl Kursbausteine · 2026.12.18" }

[Zum Seitenanfang ^](#reset_data)

---


## Daten bestimmter Teilnehmer:innen ohne Assistent zurücksetzen {: #members}

### Zurücksetzen im Bewertungswerkzeug {: #members_assessment_tool}

Sollen bestimmte Personen einen Kursbaustein oder den ganzen Kurs wiederholen, setzen Sie die Daten dieser Personen im Bewertungswerkzeug gemeinsam zurück.

1. Öffnen Sie das Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug` und wählen Sie links den Kursbaustein. Um die Daten des ganzen Kurses zurückzusetzen, wählen Sie links den Kurstitel.
2. Wählen Sie oben das Segment "Teilnehmer:innen".
3. Markieren Sie in der ersten Spalte die Kontrollkästchen der Teilnehmer:innen, deren Daten Sie zurücksetzen.
4. Klicken Sie über der Tabelle auf "Daten zurücksetzen". Der Button erscheint, sobald Sie mindestens eine Person markiert haben.
5. Kreuzen Sie im Dialog an, dass Sie die [Folgen](#impact) verstehen, und bestätigen Sie mit "Daten zurücksetzen".

![Kursbaustein im Bewertungswerkzeug mit Segment "Teilnehmer:innen", zwei markierten Personen und dem Button "Daten zurücksetzen" über der Tabelle](assets/assessment_tool_reset_data_member1_v2_de.png){ class="shadow lightbox" title="Bewertungswerkzeug > Kursbaustein > Teilnehmer:innen · 2026.12.18" }

### Zurücksetzen im Lernpfad-Werkzeug {: #members_learning_path}

1\. Klicken Sie im Kurs in der Toolbar auf "Lernpfad". Den Eintrag gibt es nur in [Lernpfadkursen](Learning_path_course/index.de.md).

![Toolbar eines Lernpfadkurses mit dem Eintrag "Lernpfad", der das Lernpfad-Werkzeug öffnet](assets/assessment_tool_reset_data_member2_v2_de.png){ class="shadow lightbox" title="Kurs > Toolbar · 2026.12.18" }

2\. Es öffnet sich eine Teilnehmerliste. Wählen Sie eine:n Teilnehmer:in in der Tabelle.

![Liste der Teilnehmer:innen im Lernpfad-Werkzeug mit Fortschritt und Bestanden-Status, aus der Sie eine Person öffnen](assets/assessment_tool_reset_data_member3_v2_de.png){ class="shadow lightbox" title="Kurs > Lernpfad · 2026.12.18" }

3\. Klicken Sie auf ein 3-Punkte-Icon am Ende einer Zeile. Dort finden Sie die Option "Daten zurücksetzen". Sie können die Daten dieser Person für einzelne Kursbausteine zurücksetzen oder für den Kurs als Ganzes, wenn Sie das oberste Icon für den Gesamtkurs wählen.

![Lernpfad einer Person mit dem 3-Punkte-Menü eines Kursbausteins und der Option "Daten zurücksetzen"](assets/assessment_tool_reset_data_member4_v2_de.png){ class="shadow lightbox" title="Kurs > Lernpfad > Person · 2026.12.18" }


[Zum Seitenanfang ^](#reset_data)

---

## Daten bestimmter Kursbausteine ohne Assistent zurücksetzen {: #course_elements}

Soll ein einzelner Kursbaustein für alle neu beginnen, wählen Sie ihn im Bewertungswerkzeug und markieren alle Teilnehmer:innen mit dem Kontrollkästchen im Tabellenkopf. Die Schritte sind dieselben wie beim [Zurücksetzen im Bewertungswerkzeug](#members_assessment_tool).

Je nach Kursbaustein setzt OpenOlat folgende Daten zurück:

* Fortschritt
* Anzahl Versuche
* Testdurchläufe (im Kursbaustein "Test" bleiben sie als ungültig markiert erhalten)
* Punkte und Erfolgsstatus
* Freigabe der Bewertung für die Teilnehmer:innen
* Informationen über gesendete Erinnerungen (beim Zurücksetzen des ganzen Kurses)

Vorher erstellt OpenOlat ein Archiv mit dem Leistungsnachweis und den exportierten Daten der Kursbausteine, das Ihr Browser als ZIP-Datei herunterlädt. Setzen Sie den ganzen Kurs zurück, steht das Archiv zusätzlich im Leistungsnachweis der Teilnehmenden zum Download bereit.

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

Setzen Sie den ganzen Kurs zurück, bewahrt OpenOlat den bisherigen Leistungsnachweis als eigene Version auf. Die Teilnehmer:innen sehen ihn weiterhin in ihrem persönlichen Menü unter [Leistungsnachweise](../personal_menu/Evidence_of_Achievements.de.md). Setzen Sie nur einzelne Kursbausteine zurück, gilt der aktuelle Leistungsnachweis weiter.

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkung auf Zertifikate {: #impact_on_certificates}

Wenn der gesamte Kurs zurückgesetzt ist, wird das Zertifikat nach erfolgreicher Kursdurchführung erneut ausgestellt. 

Einmal erworbene Zertifikate werden bei den Daten der Teilnehmer:in gespeichert und sind im persönlichen Menü weiterhin einsehbar. Auch wenn ein Zertifikat abgelaufen ist oder ein Kurs ganz gelöscht wurde. 

[Zum Seitenanfang ^](#reset_data)

---


### Auswirkung auf Kursbausteine {: #impact_on_course_elements}

Was OpenOlat zurücksetzt und was es vorher ins Archiv exportiert, hängt vom Kursbaustein ab.

Baustein | Auswirkung
---------|----------
Aufgabe | Alle Workflow-Daten (Zuweisung, Dokumente, Fristverlängerungen) zurückgesetzt; Export aller Dokumente ins Archiv
Bewertung | Formular zurückgesetzt; Export der Ergebnisse ins Archiv
Blog | Einträge bleiben erhalten
Checkliste | Alle Checkboxen zurückgesetzt; Export der Ergebnisse ins Archiv
Dateidiskussion | Dateien, Themen und Beiträge bleiben erhalten
Einschreibung | Einschreibungen in Gruppen werden entfernt
Formular | Formular zurückgesetzt; Export der Ergebnisse ins Archiv
Forum | Themen und Beiträge bleiben erhalten
Gruppenaufgabe | Wenn die gesamte Gruppe zurückgesetzt wird: Alle Workflow-Daten (Zuweisung, Dokumente, Fristverlängerungen) zurückgesetzt; Export aller Dokumente für jeden Teilnehmer ins Archiv
LTI | Bewertungsformular zurückgesetzt
Ordner | Inhalte bleiben erhalten
Podcast | Einträge bleiben erhalten
Portfolio-Aufgabe | Link zur Portfolioaufgabe entfernt
SCORM | Versuche zurückgesetzt; Export der Versuche (csv-Datei) ins Archiv
Selbsttest | Anzahl Versuche zurückgesetzt; Testdurchläufe bleiben bestehen
Struktur | Punktestand zurückgesetzt (nur herkömmlicher Kurs)
Teilnehmer:innen Ordner | Ordner zurückgesetzt; Export aller eingereichten und zurückgegebenen Dateien ins Archiv
Terminplanung | Anmeldungen bleiben erhalten
Test | Alle Versuche zurückgesetzt; Testdurchläufe bleiben bestehen und werden als ungültig markiert; Export der Testergebnisse ins Archiv
Themenvergabe | Themen-Zuweisungen bleiben erhalten
Themenbörse | Zuordnungen und Einschreibungen bleiben erhalten
Übung | Übungsdaten und Durchführungen werden endgültig gelöscht
Umfrage | Teilnahme zurückgesetzt, die Umfrage lässt sich erneut ausfüllen; bisherige Antworten bleiben erhalten
Video-Aufgabe | Alle Versuche zurückgesetzt; Durchführungen bleiben bestehen und werden als ungültig markiert
Wiki | Einträge bleiben erhalten

Den Export ins Archiv erstellt OpenOlat bei jedem Zurücksetzen, auch wenn er leer ist.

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

Sollen Teilnehmer:innen einen Test wiederholen, setzen Sie die Daten zurück. Die bisherigen Testdurchläufe, also die gespeicherten Antworten und Resultate jedes Versuchs, bleiben Ihnen als ungültig markiert erhalten. Mit "Alle Daten löschen" entfernen Sie die Testdurchläufe endgültig, zum Beispiel nach einem Probelauf.

Beides finden Sie im Bewertungswerkzeug beim Kursbaustein "Test" im Segment "Teilnehmer:innen":

* **"Daten zurücksetzen" oben rechts:** öffnet den Assistenten.
* **"Daten zurücksetzen" über der Tabelle:** erscheint, sobald Sie eine Person markiert haben.
* **"Alle Daten löschen":** steht im 3-Punkte-Menü in der Buttonleiste unter den Segmenten.

![Kursbaustein "Test" im Bewertungswerkzeug mit "Daten zurücksetzen" oben rechts, "Daten zurücksetzen" über der Tabelle und "Alle Daten löschen" im 3-Punkte-Menü](assets/assessment_tool_reset_data_distinguish_v2_de.png){ class="shadow lightbox" title="Bewertungswerkzeug > Kursbaustein Test · 2026.12.18" }

Die Tabelle vergleicht die drei Bedienelemente am Beispiel eines Tests mit höchstens drei erlaubten Versuchen.

| Frage | "Daten zurücksetzen"<br>oben rechts | "Daten zurücksetzen"<br>über der Tabelle | "Alle Daten löschen"<br>im 3-Punkte-Menü |
| ----------------- | ----------------- | ----------------- | ----------------- |
| Wie gehen Sie vor? | Sie wählen im Assistenten ("Wizard") Kursbausteine und Teilnehmer:innen aus. | Sie markieren die Personen in der Tabelle und klicken auf den Button. | Sie wählen den Eintrag im Menü und bestätigen, dass OpenOlat die Daten endgültig löscht. |
| Für wen und wo gilt es? | Ohne weitere Auswahl für alle Teilnehmer:innen und alle Kursbausteine: "Gesamter Kurs" und "Alle Teilnehmer:innen" sind vorausgewählt. | Nur für die markierten Personen und nur in diesem Kursbaustein. | Für alle Teilnehmer:innen, nur in diesem Kursbaustein. |
| Was setzt OpenOlat zurück? | Die Zahl der Versuche auf 0, dazu "Bestanden" und die übrigen Werte aus [dieser Liste](#course_elements). Alle haben wieder drei Versuche. | Die Zahl der Versuche auf 0, dazu "Bestanden" und die übrigen Werte aus [dieser Liste](#course_elements). Die markierten Personen haben wieder drei Versuche. | Punkte, "Bestanden" und die Zahl der Versuche. Alle haben wieder drei Versuche. |
| Was geschieht mit den bisherigen Testdurchläufen? | Sie bleiben im Bewertungswerkzeug sichtbar und sind als ungültig markiert. | Sie bleiben im Bewertungswerkzeug sichtbar und sind als ungültig markiert. | OpenOlat löscht sie endgültig. |
| Gibt es ein Archiv? | Ja, Ihr Browser lädt es als ZIP-Datei herunter. | Ja, Ihr Browser lädt es als ZIP-Datei herunter. | Ja, Ihr Browser lädt es als ZIP-Datei herunter. |


[Zum Seitenanfang ^](#reset_data)

---


## Weiterführende Informationen {: #further_information}

[Mitgliederverwaltung >](Members_management.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Persönliche Erfolge/Leistungen: Leistungsnachweise >](../personal_menu/Evidence_of_Achievements.de.md)<br>
[Bewertungswerkzeug: Teilnehmer:innen >](Assessment_tool_tab_Users.de.md)<br>
[Kurs löschen >](Course_Delete.de.md)<br>
[Benutzer:in löschen >](../../manual_admin/usermanagement/Delete_User.de.md)

[Zum Seitenanfang ^](#reset_data)



