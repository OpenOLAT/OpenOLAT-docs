# Kursbaustein "Übung" {: #course_element_uebung}

## Steckbrief {: #profile}

Name | Übung
---------|----------
Icon | :o_icon_o_practice_icon:
Verfügbar seit | Release 17.0
Funktionsgruppe | [Wissensüberprüfung](Course_Elements/Assessment/index.de.md)
Verwendungszweck | Wissenstransfer und Selbstüberprüfung. Es muss eine definierte Anzahl von Fragen beantwortet werden. Nicht korrekt beantwortete Fragen werden nach dem Lernkarten-Prinzip erneut abgefragt und wiederholt. 
Bewertbar | Nein
Spezialität / Hinweis | Übungsfragen können im Fragenpool verwaltet werden

---

## Funktionsprinzip {: #operating_principle}

:octicons-device-camera-video-24: **Video-Einführung**: [Der Kursbaustein Übung](<https://www.youtube.com/embed/ljbqzYLn0Zs>){:target="_blank"}

Der Kursbaustein "Übung" funktioniert nach dem Prinzip einer Lernkartei. Die Fächer entsprechen Levels.

![Lernkartei mit drei Fächern für die Levels 1 bis 3](assets/course_element_practice_flashcardfile_v1_de.png){ class="shadow lightbox" title="Lernkartei mit Fächern für die Levels" }

!!! info "Wichtig"

    Alle Fragen müssen automatisch korrigierbar sein. Es sind deshalb keine Fragetypen erlaubt, die zwingend eine manuelle Beurteilung erfordern, wie z.B. "Freitext" oder "Zeichnen".

---

### Level {: #level}

Um auch ohne Bewertung (Punkte) die eigene Leistung einschätzen zu können, wird zu jeder Frage ein Lernstand als Level angezeigt.
Ein Level zeigt an, wie erfolgreich eine Frage beantwortet wurde.


**Zurückstufung**<br>
Wurde eine Frage z.B. 3 mal hintereinander richtig beantwortet, ist sie in Level 3. Wird sie dann einmal nicht richtig beantwortet, sinkt sie wieder in Level 2.

**Systemweite Verfügbarkeit**<br>
Die Ergebnisse (persönliches Level bei einer Frage) werden bei dem/der jeweiligen Teilnehmer:in gespeichert. Sie stehen so global im ganzen System zur Verfügung. Auch wenn der/die Teilnehmer:in an einem anderen Kurs teilnimmt.

Das heisst, wenn eine Frage z.B. schon zweimal richtig beantwortet wurde und dadurch in Level 2 eingestuft ist, merkt sich OpenOlat: Lerner:in A hat die Frage y in Level 2.
Kommt in einem anderen Kursbaustein Übung oder in einem ganz anderen Kurs diese Frage wieder vor, fängt Lerner:in A dort nicht bei 0 an, sondern baut auf seinem/ihrem bereits erreichten Stand auf.

Das kann sogar bedeuten, dass jemand einen Kurs zum ersten Mal betritt und dort in der Lernstandanzeige eines Kursbausteins Übung entdeckt, dass schon ein gewisser Prozentsatz erreicht ist.

---

### Übungsserien {: #exercise_series}

Fragen werden immer in Übungsserien von beispielsweise 10 Fragen gestellt. Die Anzahl der Fragen kann pro Übungsserie festgelegt werden.

Für die Übungsserien können Fragen

* aus mehreren Lernressourcen (verschiedene Test-Lernressourcen) 
* oder aus Shares (frei gegebenen Fragen eines Fragenpools) 

zusammengestellt werden. 

Die Lernressourcen und Shares, die für die Erstellung der Übungsserien zur Verfügung stehen sollen, müssen von den Autor:innen in der Konfiguration des Kursbausteins angegeben werden.

Auch die Zusammenstellung eigener Fragenserien durch Teilnehmer:innen ist möglich. Lernende können sich damit ganz individuell auf bestimmte Fachbereiche fokussieren und auf Grundlage der Taxonomie für sie relevante Fragen herausfiltern.

---

### Challenges {: #challenge}

Eine Challenge ist ein Zwischenziel aus mehreren Übungsserien. Wie viele Serien eine Challenge bilden und wie viele Challenges es bis zum Abschluss der Übung braucht, legen Sie in den [Übungssettings](#practice_settings) fest. Dort schalten Sie auch die Rangliste ein.

Unter "Dein Lernstand" sehen Teilnehmende in der Übung, welcher Anteil der Fragen auf welchem Level steht.

[Zum Seitenanfang ^](#course_element_uebung)

---

## Tab Konfiguration {: #configuration}

Die Übung richten Sie im Kurseditor ein. Wählen Sie den Kursbaustein in der Kursstruktur und öffnen Sie den Tab "Konfiguration". Er hat vier Bereiche: "Ressourcen", "Kriterien", "Übungssettings" und "Verwendete Fragen".

![Tab Konfiguration der Übung mit Ressourcen, Kriterien, Übungssettings und Verwendete Fragen, damit Sie vor dem Speichern sehen, wie viele Fragen die Übung verwendet](assets/course_element_practice_config_v3_de.png){ class="shadow lightbox" title="Kurseditor, Kursbaustein Übung, Tab Konfiguration · 2026.12.16" }


### Ressourcen {: #resources}

Die Fragen der Übung stammen aus einem oder mehreren Tests und aus dem Fragenpool. Sie binden sie mit zwei Buttons ein:

* Mit "Lernressource Test hinzufügen" binden Sie die Fragen eines Tests ein.

* Mit "Aus Fragenpool hinzufügen" binden Sie Fragen aus dem Fragenpool ein, aus Ihren Listen, Freigaben und Gruppenfreigaben (siehe [Freigabemöglichkeiten im Fragenpool](../area_modules/Question_Pool_Sharing_Options.de.md)).

Die Tabelle zeigt jede eingebundene Ressource mit der Anzahl ihrer Fragen. Mit dem Papierkorb-Symbol entfernen Sie eine Ressource wieder.


### Kriterien {: #criteria}

Mit Kriterien wählen Sie aus den eingebundenen Ressourcen gezielt die Fragen aus, nach dem Fachbereich und nach den Metadaten der Fragen. Eine Frage wird verwendet, wenn sie alle gesetzten Kriterien erfüllt.

* Unter "Fachbereich" wählen Sie einen oder mehrere Fachbereiche aus der Liste oder über "Durchsuchen". Die Übung verwendet dann die Fragen dieser Fachbereiche und ihrer untergeordneten Fachbereiche. Ohne gewählten Fachbereich verwendet sie die Fragen aller Fachbereiche.
* Mit "Fragen ohne Fachbereich miteinbeziehen" verwendet die Übung zu den gewählten Fachbereichen zusätzlich die Fragen, die keinem Fachbereich zugeordnet sind.
* Unter "Metadaten" wählen Sie mit "Neues Kriterium wählen" eines dieser Kriterien: Testart, Schlagwort, Sprache oder Stufe. Danach wählen Sie "=" oder "!=" und den Wert, den die Fragen haben sollen oder nicht haben sollen.


### Übungssettings {: #practice_settings}

In den Übungssettings legen Sie fest, wie die Übung abläuft:

* Anzahl Levels: wie oft eine Frage richtig beantwortet werden soll (siehe [Level](#level))
* Anzahl Fragen pro Serie: wie viele Fragen eine [Übungsserie](#exercise_series) hat
* Anzahl Übungsserien pro Challenge: wie viele Übungsserien eine [Challenge](#challenge) bilden
* Anzahl Challenges für Abschluss / Erledigungskriterium: wie viele Challenges Teilnehmer:innen abschliessen, bis der Kursbaustein als erledigt gilt
* Rangliste der Teilnehmer:innen: Eingeschaltet zeigt die Übung den Teilnehmer:innen eine Rangliste. Die Teilnehmer:innen sehen sie in ihrer Ansicht der Übung, sobald sie dort mit "Meine Position für alle anzeigen" ihre eigene Position freigeben.

Mit "Speichern" übernehmen Sie die Kriterien und die Übungssettings.


### Verwendete Fragen {: #questions}

Der Bereich zeigt, wie viele Fragen die Übung gemäss Ihren Kriterien verwendet, gruppiert nach Fachbereich. Fragen ohne Fachbereich stehen in der Zeile "Nicht zugewiesene". Die Übung verwendet nur automatisch auswertbare Fragen.


!!! info "Beachten Sie:"

    Die Übung verknüpft die Fragen aus Test und Fragenpool. Ändern oder löschen Sie dort eine Frage, ist sie auch in der Übung geändert oder entfernt.


[Zum Seitenanfang ^](#course_element_uebung)

---


## Praktisch üben {: #practice_practically}

### Übungsserie und Üben nach Fachbereich {: #given_practices}

OpenOlat setzt eine Übungsserie automatisch aus den Fragen der Übung zusammen. Teilnehmende starten sie im Bereich "Übungsserie" mit "Starten".

![Abgeschlossene Challenges und Fortschritt der aktuellen Challenge, damit Teilnehmende sehen, wie viel Übung noch bleibt](assets/course_element_practice_series_v1_de.png){ class="shadow lightbox" title="Kursbaustein Übung in der Kursansicht, Bereich Übungsserie · 2026.12.24" }

Welche Fragen die Übungsserien enthalten, legen Sie im Kurseditor im Tab "Konfiguration" fest, mit den [Ressourcen](#resources) und den [Kriterien](#criteria). Sie finden den Kurseditor unter `Kurs > Administration > Kurseditor`. Öffnen können ihn Besitzer:innen des Kurses, Lernressourcenverwalter:innen und Administrator:innen sowie Personen mit dem Recht "Kurseditor".

Im Bereich "Nach Fachbereich" üben Teilnehmende gezielt die Fragen eines Fachbereichs. Der farbige Balken zeigt, wie sich die Fragen auf die [Level](#level) verteilen. Welche Farbe für welches Level steht, sehen sie unter "Dein Lernstand". Mit dem Pfeil in der Spalte "Starten" beginnt eine Serie zu diesem Fachbereich.

![Stand der Fragen pro Level, damit Teilnehmende sehen, welchen Fachbereich sie noch üben sollten](assets/course_element_practice_by_subject_v1_de.png){ class="shadow lightbox" title="Kursbaustein Übung in der Kursansicht, Bereich Nach Fachbereich · 2026.12.23" }


### Individuelles Üben {: #self_compiled_exercises}

Im Bereich "Individuelles Üben" wählen Teilnehmende selbst, mit welchen Fragen sie üben. Für die Challenge zählen diese Serien nicht, ebenso wenig die Serien nach Fachbereich. Dafür braucht es die Serien aus dem Bereich "Übungsserie". Drei Modi stehen zur Auswahl:

* **Neue Fragen**: Fragen, die sie noch nie beantwortet haben
* **Meine Fehler**: Fragen, die sie schon einmal falsch beantwortet haben
* **Eigene Serie**: Fragen, die sie selbst zu einer Serie zusammenstellen

![Modi Neue Fragen, Meine Fehler und Eigene Serie, damit Teilnehmende gezielt an ihren Lücken arbeiten](assets/course_element_practice_individual_v1_de.png){ class="shadow lightbox" title="Kursbaustein Übung in der Kursansicht, Bereich Individuelles Üben · 2026.12.23" }

Bei "Eigene Serie" öffnen Teilnehmende mit "Starten" die Liste der Fragen und grenzen sie mit dem Tab "Noch nicht geübt" oder den Filtern "Level" und "Richtig beantwortet" ein. Sie wählen die gewünschten Fragen aus und klicken auf "Serie erstellen und starten".

![Ausgewählte Fragen einer eigenen Serie, damit Teilnehmende gezielt die Fragen üben, die sie noch nicht sicher beherrschen](assets/course_element_practice_own_series_v1_de.png){ class="shadow lightbox" title="Kursbaustein Übung in der Kursansicht, Eigene Serie · 2026.12.23" }


### Feedbacks {: #feedbacks}

Die Rückmeldung an den Lernenden, ob er eine Frage richtig oder falsch beantwortet hat, wird unmittelbar im Anschluss an die Bearbeitung einer Frage gegeben. 

Zum gesamten Üben kann der Lernende z.B. Informationen zu seiner Lernzeit abrufen.

Auch Ranglisten sind möglich, falls gewünscht.

Betreuer:innen können beim Anwählen des Kursbausteins einer Liste entnehmen, welche Teilnehmer:innen bereits mit dem Üben begonnen haben oder wie weit sie mit dem Üben sind.

Da von Betreuer:innen keine manuellen Bewertungen vorgenommen werden, sind auch keine Feedbacks durch Betreuer:innen vorhanden.


[Zum Seitenanfang ^](#course_element_uebung)

---

## Vergleich: Test - Selbsttest - Übung {: #comparison}


Kursbaustein Test | Kursbaustein Selbsttest | Kursbaustein Übung
---------|----------|----------
 :o_icon_o_iqtest_icon: | :o_icon_o_iqself_icon: | :o_icon_o_practice_icon:
mit Punkten | mit Punkten  | ohne Punkte 
einsehbar für Betreuer:innen |  nicht einsehbar für Betreuer:innen | einsehbare Level<br>Lernstand pro Level<br> Schwerpunktsetzung durch Teilnehmer:in
1 Test-Lernressource | 1 Test-Lernressource | mehrere Lernressourcen<br>Freigaben/Shares aus dem Fragenpool<br>Filter mit Verwendung der Taxonomie


[Zum Seitenanfang ^](#course_element_uebung)

---

## Weiterführende Informationen {: #further_information}

[Wissensüberprüfung >](Course_Elements/Assessment/index.de.md)

**youtube**<br>
[Der Kursbaustein Übung](<https://www.youtube.com/embed/ljbqzYLn0Zs>)

[Zum Seitenanfang ^](#course_element_uebung)
