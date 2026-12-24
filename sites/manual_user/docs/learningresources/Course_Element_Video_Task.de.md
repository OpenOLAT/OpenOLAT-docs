# Kursbaustein "Videoaufgabe"  {: #video_task}


## Steckbrief

Name | Videoaufgabe
---------|----------
Icon | ![Videoaufgabe Icon](assets/course_element_videotask_icon.png){ class=size24  }
Verfügbar seit | Release 17.2
Funktionsgruppe | [Wissensüberprüfung](Course_Elements/Assessment/index.de.md)
Verwendungszweck | ermöglicht Beurteilungsaufgaben in einem Video
Bewertbar | ja
Spezialität / Hinweis | Zusätzliche im Video enthaltene Quizzes sind nicht bewertbar


Mit dem Kursbaustein "Videoaufgabe" verwenden Sie Lernressourcen "Video" für interaktive Übungen (formativ) oder für Aufgaben mit Bewertung (summativ). Teilnehmende erkennen im Video relevante Situationen und ordnen ihnen Begriffe zu. Die Abschnitte im Video (Segmente) und die Begriffe legen Sie im Videoeditor der Lernressource "Video" fest. Zur Wahl stehen zwei Übungen und ein Test. Bewertbar ist nur der Test.

Vor dem Start sehen Teilnehmende die Aufgabenstellung, die verwendeten Begriffe, die Anzahl der Videoabschnitte und je nach Modus der Antwortversuche. Mit "Videoaufgabe starten" öffnen sie das Video.

![Vor dem Start sehen Teilnehmende die Aufgabenstellung, die verwendeten Begriffe und die Anzahl Antwortversuche; Videoaufgabe starten öffnet das Video](assets/course_element_video_task_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Videoaufgabe aus Sicht der Teilnehmenden · 2026.12.24" }

[Zum Seitenanfang ^](#video_task)

---


## Aufgabenstellungen [:octicons-tag-16:{ title="ab Release 17.2 (OO-6643)" }](https://track.frentix.com/issue/OO-6643) {: #task_modes}

### Übung: Begriffe zuordnen

![Modus Übung: Begriffe zuordnen gewählt, die Begriffe müssen den Videoabschnitten zugeordnet werden](assets/course_element_video_task_mode_practice_assign_terms_v1_de.png){ width="272" class="shadow lightbox" title="Modus Übung: Begriffe zuordnen im Tab Konfiguration · 2026.11.02" }

In diesem Modus sind die Segmente (Videoabschnitte) im Video markiert.

**Beispiel:**

* Das Video zeigt den Ablauf einer medizinischen Pflegebehandlung.
* Im unteren Bereich des Videos werden Schritte der Behandlung angezeigt.
* Während das Video läuft, klicken Teilnehmende im erkannten Schritt auf die passende Bezeichnung der Massnahme (Begriff).
* Teilnehmende erhalten das Feedback direkt nach der Wahl eines Begriffs.
* Eine manuelle Bewertung durch Betreuer:innen gibt es nicht, damit Teilnehmende ohne Kontrolle üben.

---

### Übung: Situationen erkennen

![Modus Übung: Situationen erkennen gewählt, die Teilnehmenden erkennen die Videoabschnitte, in denen der passende Begriff vorkommt](assets/course_element_video_task_mode_practice_identify_situations_v1_de.png){ width="272" class="shadow lightbox" title="Modus Übung: Situationen erkennen im Tab Konfiguration · 2026.11.02" }

In diesem Modus sind die Segmente (Videoabschnitte) im Video nicht markiert.

**Beispiel:**

* Das Video zeigt ein Beratungsgespräch.
* Im unteren Bereich des Videos sind keine Segmente (Videoabschnitte) markiert.
* Während das Video abgespielt wird, muss die lernende Person erkennen, um welche Gesprächsphase es sich gerade handelt.
* Teilnehmende erhalten das Feedback direkt nach der Wahl eines Begriffs.
* Eine manuelle Bewertung durch Betreuer:innen gibt es nicht, damit Teilnehmende ohne Kontrolle üben.

---

### Test: Situationen erkennen [:octicons-tag-16:{ title="ab Release 17.2 (OO-6686)" }](https://track.frentix.com/issue/OO-6686)

![Modus Test: Situationen erkennen gewählt, wie in der Übung, aber bewertbar](assets/course_element_video_task_mode_test_identify_situations_v1_de.png){ width="272" class="shadow lightbox" title="Modus Test: Situationen erkennen im Tab Konfiguration · 2026.11.02" }

In diesem Modus sind die Segmente (Videoabschnitte) im Video nicht markiert. Im Unterschied zur Übung ist der Test bewertbar.

**Beispiel:**

* Das Video zeigt ein Beratungsgespräch.
* Im unteren Bereich des Videos sind keine Segmente (Videoabschnitte) markiert.
* Während das Video abgespielt wird, muss die lernende Person erkennen, um welche Gesprächsphase es sich gerade handelt.
* Während eines Tests erhalten die Teilnehmer:innen kein Feedback.
* Am Ende zeigt die Leistungsübersicht den Status "Bewertet" und je nach Einstellung im Tab "Bewertung" auch Punkte und Erfolgsstatus. Das detaillierte Bewertungsergebnis sehen nur Besitzer:innen und Betreuer:innen.


!!! info "Wichtig"

    In den beiden Übungen kann das Video zusätzlich Quizfragen zu verschiedenen Zeitpunkten zeigen. Die Auswertung berücksichtigt sie nicht.


[Zum Seitenanfang ^](#video_task)

---

## Übungsmodus - Testmodus

Beim Üben sollen die Ergebnisse anonym bleiben. Betreuer:innen sehen deshalb nur anonym dargestellte Ergebnisse. Im Test sehen Besitzer:innen und Betreuer:innen die Resultate jeder Person.

Mit "Anzahl Lösungsversuche limitieren" begrenzen Sie die Anzahl der Versuche auf 1 bis 9999.

In der Übung "Begriffe zuordnen" begrenzen Sie zusätzlich die "Anzahl Antwortversuche pro Segment" auf 1 bis 5.

---

## Erforderliche Lernressource

Jeder Kursbaustein "Videoaufgabe" braucht eine Lernressource "Video".

Das ist eine MP4-Datei, die Sie im Autorenbereich oder direkt im Kursbaustein hochladen, oder ein Link auf ein Video im Internet, zum Beispiel auf YouTube.

In OpenOlat ergänzen Sie das Video um die Elemente in der Tabelle. Das Video bildet mit diesen Elementen die Lernressource "Video", die im Autorenbereich aufgelistet ist.

Um Segmente (Videoabschnitte) zuordnen zu können, braucht die Videoaufgabe eine Lernressource "Video", in der Segmente angelegt sind.

| Elemente der Lernressource:                  |                                    |
| ----------------- | ---------------------------------- |
| Kapitel           | optional                           |
| Anmerkungen       | optional                           |
| Segmente          | Für eine Videoaufgabe erforderlich |
| Kommentare        | optional                           |
| Quiz              | optional (nicht ausgewertet)       | 


!!! tip "Tipp"

    Verweist die Lernressource "Video" auf einen Link, zum Beispiel auf YouTube, wird die Videoaufgabe unbrauchbar, sobald der Link nicht mehr gültig ist. Laden Sie deshalb wenn möglich eine MP4-Datei in OpenOlat hoch.

[Zum Seitenanfang ^](#video_task)

---

## Videoaufgabe erstellen

### Schritt 1

Legen Sie im Autorenbereich eine Lernressource "Video" an: mit "Datei importieren" aus einer Videodatei oder über den Pfeil "Weitere Aktionen" neben "Datei importieren" mit "Per URL einbinden". Öffnen Sie den Videoeditor und fügen Sie Segmente und Begriffe hinzu. [Mehr dazu >](Learning_resource_Video.de.md#video_segments)

### Schritt 2

Fügen Sie einen Kursbaustein "Videoaufgabe" in den Kurs ein.

### Schritt 3

Öffnen Sie den Tab "Konfiguration" des Kursbausteins und wählen Sie die Lernressource "Video" mit den vorbereiteten Segmenten aus. Solange kein Video ausgewählt ist, zeigt der Tab den Hinweis "Noch kein Video ausgewählt" und bietet drei Wege an:

* **Auswählen**: Sie verbinden den Kursbaustein mit einem Video, das bereits als Lernressource besteht.
* **Import**: Sie laden eine Videodatei hoch. OpenOlat legt daraus eine neue Lernressource "Video" an, deren Segmente Sie danach im Videoeditor anlegen.
* **Per URL einbinden**: Sie binden ein Video über seine Adresse im Internet ein, zum Beispiel von YouTube. OpenOlat legt daraus eine neue Lernressource "Video" an, deren Segmente Sie danach im Videoeditor anlegen.

Mit "Auswählen" öffnet sich der Dialog "Video auswählen". Er zeigt zuerst die Ansicht "Meine Videos" mit allen Videos, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Videos und dann auf "Auswählen", um das Video der Videoaufgabe zuzuordnen. Welche Videos die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).

Ist ein Video ausgewählt, zeigt der Tab seinen Titel und die Zahl der "Begriffe" und "Segmente". Wählen Sie danach unter "Modus" die gewünschte [Aufgabenstellung](#task_modes).

![Die gewählte Lernressource Video zeigt die Zahl der Begriffe und Segmente; unter Modus wählen Sie eine der drei Aufgabenstellungen](assets/course_element_video_task_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Videoaufgabe, Tab Konfiguration · 2026.12.24" }

Steht bei "Segmente" eine 0, fehlen dem Video die Segmente für die Videoaufgabe. Wie Sie sie ergänzen, steht im Tipp unter Schritt 4.

### Schritt 4

Prüfen Sie im Tab "Konfiguration":

* Unter "Verwendete Begriffe" sind die richtigen Begriffe gewählt, mindestens einer.
* Unter "Reihenfolge der Begriffe in der Videoaufgabe" stimmt die Reihenfolge: "Vorgegebene Reihenfolge" übernimmt sie aus dem Videoeditor, "Alphabetisch" sortiert nach dem Alphabet.
* Unter "Videoelemente anzeigen" sind die Elemente gewählt, die Teilnehmende zusätzlich im Video sehen: "Anmerkungen", "Kommentare" und in den beiden Übungen "Quiz". "Segmente" ist fest gewählt.

!!! tip "Tipp"

    Mit dem Button "Lernressource bearbeiten" öffnen Sie die Lernressource "Video". Die Segmente bearbeiten Sie dort unter `Administration > Videoeditor`. Den Button sehen Besitzer:innen des Videos, Lernressourcenverwalter:innen und Administrator:innen.

### Video ersetzen {: #replace_video}

Im Tab "Konfiguration" spielen Sie das gewählte Video mit "Vorschau" ab. Mit "Ersetzen" wählen Sie ein anderes Video aus, über den Pfeil daneben importieren Sie eines mit "Import" oder binden eines mit "Per URL einbinden" ein. Bevor OpenOlat das bisherige Video austauscht, bestätigen Sie den Wechsel im Dialog "Video auswechseln". Haben Teilnehmende das Video in einer Videoaufgabe bereits bearbeitet, zeigt der Tab den Hinweis "Die Lernressource wird bereits für die Auswertung verwendet. Die Bearbeitung ist begrenzt." Beginn, Ende und Begriff der Segmente ändern Sie dann nicht mehr.

### Tab "Bewertung" [:octicons-tag-16:{ title="ab Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647){:target="_blank"} {: #tab_assessment}

Den Tab "Bewertung" können Sie nur im Modus "Test: Situationen erkennen" öffnen, denn bewertet wird nur der Test. Der Tab gliedert sich in zwei Bereiche:

* **Konfiguration Bewertung**: Hier legen Sie fest, wie OpenOlat den Test bewertet. Mit "Punkte vergeben" erscheinen "Minimal erreichbare Punkte", "Maximal erreichbare Punkte", "Stellen nach Komma" und "Gewichtung falsche Antwort". "Minimal erreichbare Punkte" steht immer auf 0 und lässt sich nicht ändern. Dazu kommen "Bewertung mit Einstufung/Noten", "Bestanden/Nicht bestanden ausgeben" mit "Erfolgsstatus ausgeben" und "Punkteschwelle für Bestanden" sowie in Lernpfadkursen "Bei Kurs-Bewertung berücksichtigen".
* **Bewertungsformular**: Mit "Individueller Kommentar" und "Individuelle Bewertungsdokumente" stellen Betreuer:innen den Teilnehmenden bei der Bewertung Kommentare oder Dokumente bereit.

Sind für die Videoaufgabe bereits Bewertungen vorhanden, zeigt OpenOlat alle Einstellungen unter "Konfiguration Bewertung" schreibgeschützt an. Bearbeitbar bleibt der Bereich "Bewertungsformular". Mit "Bearbeitungsmodus aktivieren" machen Sie die Einstellungen wieder bearbeitbar, siehe [Schreibschutz der Bewertungskonfiguration](Course_Elements/index.de.md#assessment_config_read_only).


[Zum Seitenanfang ^](#video_task)

---

## Auswertung

### Prinzipien

* Übungen bewertet OpenOlat automatisch. Betreuer:innen können diese Bewertung nicht ändern.
* Auch Tests bewertet OpenOlat automatisch. Betreuer:innen sehen alle Lösungsversuche im Bewertungswerkzeug und entscheiden über die Freigabe der Bewertung.
* Quizfragen der Lernressource "Video" zählen nicht zur Auswertung. Im Kursbaustein "Videoaufgabe" bezieht sich die Auswertung ausschliesslich auf die Segmente.
* Bei Übungen sollen die Ergebnisse anonym bleiben. Betreuer:innen sehen deshalb nur anonym dargestellte Ergebnisse.
* Falsche Antworten gewichtet OpenOlat nach dieser Formel:<br>
    t = Anzahl der Segmente mit den verwendeten Begriffen<br>
    c = Anzahl der richtig erkannten Segmente<br>
    w = Anzahl der falschen Klicks<br>
    g = "Gewichtung falsche Antwort"<br>
    Resultat in % = (c / t) - (w / t * g)<br>
    Punkte = "Maximal erreichbare Punkte" * Resultat, mindestens 0 Punkte


### Ergebnis für Teilnehmer:innen

In Übungen erhalten Teilnehmer:innen beim Lösen der Aufgabe direkt ein Feedback.

Am Ende der Übung zeigt OpenOlat eine Zusammenfassung, und mit "Lösung anzeigen" sehen Teilnehmer:innen die Lösung.

![Ergebnis nach einem Übungsversuch mit Anzahl korrekt zugeordneter Videoabschnitte je Antwortversuch, Buttons für weiteren Versuch, Lösung anzeigen und Aufgabe beenden](assets/course_element_video_task_practice_result_v1_de.png){ class="shadow lightbox" title="Resultat eines Übungsversuchs · 2026.11.02" }

Während eines Tests erhalten die Teilnehmer:innen dagegen keinerlei Feedback. Am Ende zeigt die Leistungsübersicht die Anzahl der Lösungsversuche, je nach Einstellung im Tab "Bewertung" auch Punkte und Erfolgsstatus. (Falls weitere Versuche erlaubt sind, erscheint auch nochmals die Aufgabenstellung und der Button zum Starten der Videoaufgabe.)

![Leistungsübersicht nach einem Testversuch mit Erfolgsstatus, Punkten und Lösungsversuchen, darunter erneut die Aufgabenstellung mit dem Button Videoaufgabe starten](assets/course_element_video_task_test_result_v2_de.png){ class="shadow lightbox" title="Abschlussansicht der Videoaufgabe im Testmodus · 2026.12.24" }

### Ergebnisse für Betreuer:innen in Übungen

Öffnen Betreuer:innen bei einer Übung den Kursbaustein im Kurs, stehen über der Ansicht zwei Schaltflächen nebeneinander, die Segmente "Teilnehmer:innen" und "Vorschau". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Mit den Segmenten im Video, also den Videoabschnitten, haben diese Schaltflächen nur den Namen gemeinsam.

* **Teilnehmer:innen**: Eine Liste zeigt den Bearbeitungsstand der betreuten Teilnehmer:innen.
* **Vorschau**: Das Video erscheint so, wie es Teilnehmer:innen sehen.

Im Menü mit drei Punkten in der Zeile einer teilnehmenden Person stehen Betreuer:innen je nach Status der Bewertung und je nach Kurseinstellungen diese Einträge zur Verfügung:

* **Details anzeigen / bewerten** öffnet die Bewertung der Person.
* **Bewertung abschliessen** bzw. **Bewertung wieder eröffnen** ändert den Status der Bewertung.
* **Freigeben** bzw. **Freigabe zurückziehen** legt fest, ob die Person ihr Resultat sieht.
* **Anzahl Versuche zurücksetzen** setzt die Versuche der Person zurück.

Die Daten aller Teilnehmer:innen löschen Kursbesitzer:innen mit dem Eintrag "Alle Daten löschen", siehe unten.

![Menü mit drei Punkten in der Zeile einer teilnehmenden Person geöffnet mit den Einträgen Details anzeigen / bewerten, Bewertung wieder eröffnen, Freigeben und Anzahl Versuche zurücksetzen](assets/course_element_video_task_row_menu_v2_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen der Betreuer:innen-Ansicht · 2026.12.24" }


### Button "Alle Versuche abspielen"

Die Antworten aus Übungen sehen Betreuer:innen gesammelt und anonym: Eine gemeinsame Darstellung zeigt die Versuche aller Teilnehmer:innen als Striche. Die Antworten einer einzelnen Person zeigt OpenOlat nur im [Test](#ergebnisse-fur-betreuerinnen-in-tests).

Klicken Sie dazu auf den Button "Alle Versuche abspielen".

![Button Alle Versuche abspielen markiert, daneben das Menü mit drei Punkten](assets/course_element_video_task_play_all_attempts_v2_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen der Betreuer:innen-Ansicht einer Videoaufgabe · 2026.12.24" }

In der Timeline des Videos erscheinen richtige Antworten als grüne Striche, falsche Antworten als rote Striche. So erkennen Betreuer:innen zum Beispiel Wissenslücken, die viele Teilnehmer:innen teilen, oder eine Aufgabenstellung, die angepasst werden sollte.

![Timeline mit grünen Strichen für korrekte und roten Strichen für falsche Antworten aller Teilnehmenden](assets/course_element_video_task_play_all_timeline_v2_de.png){ class="shadow lightbox" title="Ansicht Alle Versuche abspielen einer Videoaufgabe · 2026.12.24" }


### "Alle Daten löschen"

Den Eintrag "Alle Daten löschen" finden Kursbesitzer:innen im Segment "Teilnehmer:innen", im Menü mit drei Punkten neben den Buttons. Betreuer:innen sehen ihn, wenn sie im Kurs das [Recht "Bewertungs-Werkzeug"](Members_management.de.md#right_assessment_tool) haben.

![Menü mit drei Punkten neben dem Button Alle Versuche abspielen geöffnet, Eintrag Alle Daten löschen markiert](assets/course_element_video_task_delete_all_menu_v2_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen einer Videoaufgabe · 2026.12.24" }

Nach Klick auf den Eintrag erscheint der Dialog "Daten von Videoaufgabe löschen". Er nennt die Anzahl Personen, deren Resultate endgültig gelöscht werden. Sie bestätigen das Kontrollkästchen "Ich verstehe, dass die Daten endgültig gelöscht werden." und klicken auf "Alle Daten löschen". Vor dem Löschen legt OpenOlat die bisherigen Daten als ZIP-Datei in Ihren [persönlichen Dateien](../personal_menu/File_Hub.de.md#personal_files) ab.

![Dialog Daten von Videoaufgabe löschen mit der Anzahl betroffener Personen, dem Kontrollkästchen zur Bestätigung und dem Button Alle Daten löschen](assets/course_element_video_task_delete_all_dialog_v2_de.png){ class="shadow lightbox" title="Sicherheitsabfrage vor dem Löschen aller Daten einer Videoaufgabe · 2026.12.24" }

Brauchen Sie die Resultate später noch, öffnen Sie die ZIP-Datei im Ordner Ihres Kurses. Er trägt den Kurstitel, mit Unterstrichen statt Leerzeichen:<br>
`File Hub > Persönliche Dateien > private > archive > "Kurstitel"`

Fehlt der Ordner "archive" oder die ZIP-Datei, öffnen Sie den Ordner "private" und wählen im [Menü mit drei Punkten rechts über der Dateiliste](../basic_concepts/Folder_Concept/Folder_Files.de.md#more_menu) den Eintrag "Metadaten aktualisieren". OpenOlat gleicht die Anzeige dann mit den gespeicherten Dateien ab und zeigt Ordner und ZIP-Datei an.


### Ergebnisse für Betreuer:innen in Tests {: #ergebnisse-fur-betreuerinnen-in-tests}

Ist für die Videoaufgabe der Modus "Test: Situationen erkennen" gewählt, kommen zu den Segmenten "Teilnehmer:innen" und "Vorschau" weitere hinzu:

* **Übersicht**: Betreuer:innen und Kursbesitzer:innen sehen hier Bestehensquote und Punkteverteilung.
* **Erinnerungen**: Kursbesitzer:innen richten hier automatische E-Mails an Kursmitglieder ein, zum Beispiel einen Tag vor einem noch nicht absolvierten Test, siehe [Erinnerungen](Course_Reminders.de.md#create).

![Segmente Übersicht und Erinnerungen markiert, Segment Übersicht geöffnet mit Bestehensquote und Punkteverteilung](assets/course_element_video_task_test_coach_tabs_v2_de.png){ class="shadow lightbox" title="Videoaufgabe im Testmodus aus Sicht der Besitzer:innen · 2026.12.24" }

Im Segment "Teilnehmer:innen" sehen Besitzer:innen und Betreuer:innen des Kurses die Resultate jeder Person im Detail. Statt des Buttons "Alle Versuche abspielen" stehen im Testmodus zwei andere Buttons über der Liste:

* **Resultate exportieren** lädt eine Excel-Datei mit allen Versuchen in dieser Videoaufgabe herunter.
* **Videoaufgabe Statistiken** öffnet die Auswertung des Tests: den Bereich "Kennzahlen" unter anderem mit der Anzahl Teilnehmer:innen, Bestanden und Nicht bestanden, Mittelwert, Median, Standardabweichung und durchschnittlicher Bearbeitungsdauer, darunter den Bereich "Versuche".

[Zum Seitenanfang ^](#video_task)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensüberprüfung >](Course_Elements/Assessment/index.de.md)<br>
[Lernressource: Video >](Learning_resource_Video.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../personal_menu/File_Hub.de.md)<br>
[Dateien in Ordner >](../basic_concepts/Folder_Concept/Folder_Files.de.md)<br>
[Erinnerungen >](Course_Reminders.de.md)

**Weiterführend**<br>
[Kursbaustein "Video" >](Course_Element_Video.de.md)<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)

[Zum Seitenanfang ^](#video_task)
