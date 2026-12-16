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

    Alle Fragen müssen automatisch korrigierbar sein. Es sind deshalb keine Fragetypen erlaubt, die zwingend eine manuelle Beurteilung erfordern, wie z.B. "Freitexteingabe" oder "Zeichnen".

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

Mehrere Übungsserien ergeben eine Challenge. Eine Challenge ist ein Zwischenziel, erreichbar durch Abarbeiten einer bestimmten Anzahl Serien.

Die Gesamtanzahl der Challenges kann festgelegt werden.

Nach Abschluss einer Challenge sind neben der Einordnung in Ranglisten detaillierte Statistiken zum Lernstand sowie eine zusammenfassende Übersicht verfügbar.

[Zum Seitenanfang ^](#course_element_uebung)

---

## Tab Konfiguration {: #configuration}

Die Übung richten Sie im Kurseditor ein. Wählen Sie den Kursbaustein in der Kursstruktur und öffnen Sie den Tab "Konfiguration". Er hat vier Bereiche: "Ressourcen", "Kriterien", "Übungssettings" und "Verwendete Fragen".

![Tab Konfiguration der Übung mit Ressourcen, Kriterien, Übungssettings und Verwendete Fragen, damit Sie vor dem Speichern sehen, wie viele Fragen die Übung verwendet](assets/course_element_practice_config_v3_de.png){ class="shadow lightbox" title="Kurseditor, Kursbaustein Übung, Tab Konfiguration · 2026.12.16" }


### Ressourcen {: #resources}

Die Fragen der Übung stammen aus einem oder mehreren Tests und aus dem Fragenpool. Sie binden sie mit zwei Buttons ein:

* Mit "Lernressource Test hinzufügen" binden Sie die Fragen eines Tests ein.

* Mit "Aus Fragenpool hinzufügen" binden Sie Fragen aus dem Fragenpool ein, aus Ihren Listen, Freigaben und Gruppenfreigaben (siehe [Freigabemöglichkeiten im Fragenpool](../area_modules/Question_Pool_Sharing_Options.md)).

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

### Vorgegebene Übungen {: #given_practices}

Betreuer:innen können in der Konfiguration des Kursbausteins steuern, welche Fragen die automatisch zusammengesetzten Übungsserien enthalten.

![Startseite des Kursbausteins Übung mit Übungsserie und Stand der Challenges](assets/course_element_practice_ueben1_v1_de.png){ class="shadow lightbox" title="Kursbaustein Übung in der Kursansicht" }

Die Filterung nimmt der/die Autorin vor im Kurseditor durch die Einstellungen im Abschnitt "Kriterien":

* Auswahl der entsprechenden Lernressourcen
* Eingrenzung auf eine bestimmte Taxonomie 
* Fragen ohne Fachbereich nicht mit einbeziehen
* weitere Eingrenzung auf bestimmte enthaltene Metadaten

Ausserdem können die Teilnehmer:innen auch nach Fachbereich üben, die entsprechend der Vorauswahl der Autor:innen angeboten werden.

![Übungsauswahl nach Fachbereich mit dem Stand der Fragen pro Level](assets/course_element_practice_ueben_fachbereich_v1_de.png){ class="shadow lightbox" title="Übungsauswahl der vorgegebenen Übungen" }


### Selbst zusammengestellte Übungen {: #self_compiled_exercises}

Lernende können sich aus dem enthaltenen Fragenpaket auch eine eigene Fragenserie zusammenstellen oder eine vorgegebene Auswahl, eine individuelle Übungsserie, benutzen.

Ab der zweiten Runde kann der Lernende dann entscheiden, ob er nur vollständig neue oder die falsch beantworteten Fragen bearbeiten möchte. 


Für das individuelle Üben nach eigenen Bedürfnissen können die Teilnehmer:innen deshalb zwischen 3 verschiedenen Modi wählen:

**Neue Fragen**: Üben mit Fragen, die der/die Teilnehmer:in bisher noch nie beantwortet hat  

**Meine Fehler**: Üben mit Fragen, die schon einmal von dem/der Teilnehmer:in falsch beantwortet wurden

**Eigene Serie**: Üben mit einer selbst zusammengestellten Fragenserie

![Individuelles Üben mit den Modi Neue Fragen, Meine Fehler und Eigene Serie](assets/course_element_individual_practice_v1_de.png){ class="shadow lightbox" title="Individuelles Üben im Kursbaustein Übung" }


### Feedbacks {: #feedbacks}

Die Rückmeldung an den Lernenden, ob er eine Frage richtig oder falsch beantwortet hat, wird unmittelbar im Anschluss an die Bearbeitung einer Frage gegeben. 

Zum gesamten Üben kann der Lernende z.B. Informationen zu seiner Lernzeit abrufen.

Auch Ranglisten sind möglich, falls gewünscht.

Betreuer:innen können beim Anwählen des Kursbausteins einer Liste entnehmen, welche Teilnehmer:inen bereits mit dem Üben begonnen haben oder wie weit sie mit dem Üben sind.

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
