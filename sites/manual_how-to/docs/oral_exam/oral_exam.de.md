# Wie protokolliere ich eine mündliche Prüfung in OpenOlat? {: #oral_exam}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Mit Hilfe dieser Anleitung sollten Sie in der Lage sein, mündliche Prüfungen mit OpenOlat durchzuführen. Sie erfahren, wie Sie einen Kurs aufsetzen, mit dem sich mündliche Prüfungen effizient protokollieren lassen.


??? abstract "Zielgruppe"

    [x] Autor:innen [x] Betreuer:innen  [ ] Teilnehmer:innen

    [x] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * ["Wie erstelle ich meinen ersten OpenOlat-Kurs?"](../my_first_course/my_first_course.de.md)<br>
    * Vertrautheit mit dem [Formular-Element Rubrik >](../../manual_user/learningresources/Form_Element_Rubric.de.md)



---

## Warum mündliche Prüfungen in OpenOlat? {: #why}

Haben Lernende bereits OpenOlat-Kurse besucht und schriftliche Prüfungen in OpenOlat absolviert, sind diese Daten und alle Angaben zu den Lernenden bereits in OpenOlat erfasst. Damit es für die mündliche Prüfung keine separate erneute Erfassung der Teilnehmerdaten braucht, macht es Sinn, dass auch mündliche Prüfungen mit OpenOlat durchgeführt werden. Dann können alle Teilnehmerdaten und Ergebnisse gemeinsam in OpenOlat gepflegt werden. Auch Gesamtergebnisse aus schriftlichen und mündlichen Prüfungen können sofort in OpenOlat errechnet werden.

In OpenOlat können Sie Formulare erstellen, insbesondere mit dem [Formular-Element Rubrik](../../manual_user/learningresources/Form_Element_Rubric.de.md). Damit bereiten Sie den Ablauf und die Fragen einer mündlichen Prüfung vor.

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 1: Sind alle Teilnehmer:innen der mündlichen Prüfung in OpenOlat erfasst? {: #step_1}

Meistens sind alle Prüfungsteilnehmer:innen bereits in OpenOlat registriert. Kontrollieren Sie jedoch zu Beginn der Vorbereitung, ob alle Teilnehmer:innen der mündlichen Prüfung bereits in OpenOlat registriert sind. Falls nicht, müssten sie in der Benutzerverwaltung noch ergänzt werden.
Gehen Sie dazu in die Benutzerverwaltung:<br>
`Benutzerverwaltung > Konto erstellen`

Falls Sie mit der Benutzerverwaltung noch nicht vertraut sind, können Sie sich hier informieren:<br>
[Administrationshandbuch: Benutzerverwaltung >](../../manual_admin/usermanagement/index.de.md)

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 2: Erstellen eines Kurses für die mündliche Prüfung {: #step_2}

Erstellen Sie im Autorenbereich einen eigenständigen Kurs. Das Erstellen eines Kurses wird Ihnen hier erklärt:<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../manual_how-to/my_first_course/my_first_course.de.md)


### Welcher Kursbaustein? {: #step_2a}

In der Regel enthält das Protokoll einer mündlichen Prüfung eine manuell ausgefüllte Bewertung. Es kann ein Online-Formular oder eine ausgedruckte Version verwendet werden. Für beide Situationen ist besonders der [Kursbaustein "Bewertung"](../../manual_user/learningresources/Course_Element_Assessment.de.md) geeignet.


(Im Prinzip kann auch ein Kursbaustein "Formular" verwendet werden, dieser gibt aber kein "Bestanden" aus. Deshalb ist in diesem Fall dann ein zusätzlicher Kursbaustein "Bewertung" erforderlich.)


### Aufteilung der mündlichen Prüfungsthemen {: #step_2b}

Je nach Prüfungsgegenstand prüfen Sie meistens verschiedene Themenbereiche. Die Themenbereiche bestimmen mit, wie Sie die Formulare sinnvoll aufteilen.

**Beispiel 1:**<br>
Es kann ein Kurs mit 1 Kursbaustein "Bewertung" erstellt werden, der 1 Formular enthält, das dann 10 Rubrik-Elemente zu 10 Themenbereichen enthält.

**Beispiel 2:**<br>
Es können 10 Kursbausteine vom Typ "Bewertung" mit je 1 Formular erstellt werden.


### Einstellungen im Tab "Bewertung"

![Alle Einstellungen des Tabs Bewertung auf einen Blick: Rubrik-Bewertung, Punkte aus dem Rubrik-Formular, Einstufung mit Bewertungsskala und die Optionen im Abschnitt Bewertungsformular](assets/oral_exam_step2b_v2_de.png){ class="shadow lightbox" title="Tab Bewertung des Kursbausteins Bewertung · 2026.11.27" } 

#### Status "Korrigieren" setzen, wenn Zugriff gewährt {: #initial_status}

Während einer mündlichen Prüfung bewerten die Prüfer:innen direkt, eine spätere Korrektur wie bei schriftlichen Prüfungen ist nicht nötig. Die Option gibt es in Lernpfadkursen, und bei einem neu eingefügten Kursbaustein ist sie eingeschaltet. Schalten Sie sie für die mündliche Prüfung deshalb aus.

#### Rubrik-Bewertung {: #rubric_assessment}

Das Rubrik-Element ist zentraler Bestandteil für die Bewertung einer mündlichen Prüfung. Schalten Sie diesen Schalter ein und wählen, importieren oder erstellen Sie im Anschluss ein Rubrik-Formular.<br>
![Dialog Rubrik-Formular auswählen mit den Buttons Erstellen und Datei importieren über der Liste der Einträge](assets/oral_exam_step2_form_v1_de.png){ class="shadow lightbox" title="Dialog Rubrik-Formular auswählen" }<br>
Wenn Sie zunächst noch kein Formular erstellen wollen, können Sie dies auch erst im Autorenbereich tun ([Schritt 3](#step_3)) und anschliessend einbinden ([Schritt 4](#step_4)).

#### Punkte vergeben {: #score_granted}

Da wir für die mündlichen Prüfungen ein Rubrik-Formular verwenden, übernimmt OpenOlat die Punkte aus der Rubrik: Wählen Sie unter "Punkte" die Option "Summe aus Rubrik-Formular übernehmen" oder "Durchschnitt aus Rubrik-Formular übernehmen".<br>
Verwenden Sie mehrere Kursbausteine "Bewertung" innerhalb einer mündlichen Prüfung (eines Kurses), passen Sie mit dem "Skalierungsfaktor" separat bewertete Teile der mündlichen Prüfung für die Gesamtbewertung an.<br>
**Beispiel:**<br>
Die mündliche Prüfung besteht aus 3 Teilen, die je zu einem Drittel zur Gesamtbewertung zählen. Wenn es im Formular zu einem Prüfungsteil max. 50 Punkte gibt, im Formular der anderen Prüfungsteile dagegen je max. 100 Punkte, müssen die Punkte des ersten Prüfungsteils verdoppelt werden (Skalierungsfaktor 2), damit er in der Gesamtbewertung das gleiche Gewicht erhält.

#### Bewertung mit Einstufung/Noten {: #grading}

Sobald "Punkte vergeben" eingeschaltet wurde, kann auch die Option "Bewertung mit Einstufung/Noten" eingeschaltet und weiter konfiguriert werden.<br>
Standardmässig werden Ergebnisse in OpenOlat mit Punkten bewertet. Durch Aktivierung dieser Option werden die Punkte mit einer Bewertungsskala in eine Note oder eine Stufe eines anderen Bewertungssystems umgerechnet.<br>
[Mehr zu Bewertungssystemen >](../../manual_admin/administration/Assessment_translate_points_in_grades_admin.de.md)

#### Bewertungsskala {: #rating_scale}

Klicken Sie auf "Bewertungsskala bearbeiten", um eine Skala auszuwählen und bei Bedarf weitere Einstellungen festzulegen. In der Skala ist auch definiert, ob bzw. ab wann eine Bewertungsskala mit einem bestanden/nicht bestanden verbunden ist.<br>
Unter "Zuweisung" legen Sie fest, wer die Stufe der Bewertungsskala zuweist: mit "Manuell durch Betreuer:in" die Betreuenden, mit "Automatisch bei Punktänderungen" OpenOlat aus der erreichten Punktzahl.

#### Bestanden/Nicht bestanden ausgeben oder Erfolgskriterium {: #display_passed}

Welche Einstellung an dieser Stelle erscheint, hängt von der Option "Bewertung mit Einstufung/Noten" ab:<br>
**Mit Einstufung/Noten:** Das Feld "Erfolgskriterium" zeigt, ab welcher Note oder Stufe die Prüfung bestanden ist, z.B. "Bestanden mit 4 (Note)". Den Wert legt die gewählte [Bewertungsskala](#rating_scale) fest, an dieser Stelle können Sie ihn nicht ändern. Sieht die Skala kein Bestehen vor, fehlt das Feld, und der Kursbaustein vergibt kein Bestanden oder Nicht bestanden.<br>
**Ohne Einstufung/Noten:** Mit dem Schalter "Bestanden/Nicht bestanden ausgeben" legen Sie fest, ob der Kursbaustein ein Bestanden oder Nicht bestanden vergibt und den Teilnehmer:innen anzeigt. Unter "Art der Ausgabe" wählen Sie "Manuell durch Betreuer:in" oder "Automatisch durch Punkteschwelle". Die automatische Ausgabe setzt voraus, dass "Punkte vergeben" eingeschaltet ist. Sie tragen dann die "Punkteschwelle für Bestanden" ein.

#### Bei Kurs-Bewertung berücksichtigen {: #course_assessment}

Die Option erscheint in Lernpfadkursen. Ist sie aktiviert, zählen die Punkte dieses Kursbausteins für die Punkteschwelle, die unter `Kurs > Administration > Einstellungen > Bewertung` für das Bestehen des Kurses festgelegt ist. Ebenso zählt der Kursbaustein zu den Kursbausteinen, die für das Bestehen des Kurses nötig sind.<br>
Werden für die mündliche Prüfung mehrere Kursbausteine "Bewertung" verwendet, denken Sie bitte daran, dass in allen Kursbausteinen diese Option gewählt ist.

#### Individueller Kommentar {: #individual_comment}

Wenn diese Checkbox aktiviert ist, erhalten die Prüfer:innen (Rolle "Betreuer:in") ein Feld angezeigt, in dem sie individuelle Kommentare für die Prüfungsteilnehmer:innen eintragen können.

#### Individuelle Bewertungsdokumente {: #individual_assessment_documents}

Aktivieren Sie diese Checkbox, damit die Prüfer:innen individuelle Dokumente z.B. als Feedback bereitstellen können.

#### Hinweise für die Betreuer:innen {: #instructions_for_coaches}

Generelle Informationen für die Prüfer:innen (Rolle Betreuer:innen) hinterlegen Sie im Tab "Titel und Beschreibung" des Kursbausteins unter dem Link "Erweiterte Informationen eingeben (Lernziele, Anweisungen, Hinweise für die Betreuer:innen)". Sie können so z.B. alle Prüfer:innen an allgemeine Grundsätze der mündlichen Prüfung erinnern.

#### Ansicht der Prüfer:innen {: #coach_view}

So sehen die Prüfer:innen später die Bewertung einer Person:<br>
![Bewertung einer Person mit dem Abschnitt Rubrik-Bewertung und Feldern für Punkte, Bestanden, Kommentare und Bewertungsdokumente](assets/oral_exam_step2_result_v1_de.png){ class="shadow lightbox" title="Bewertung einer Teilnehmer:in aus Sicht der Betreuenden" } 

---

### Einstellung von Zeitangaben

Ein Durchführungszeitraum, der in den Einstellungen im Tab "Durchführung" angegeben wurde, gilt nur für Teilnehmer:innen. Da während der mündlichen Prüfung nur die Prüfer:innen (Rolle Betreuer:in oder Besitzer:in) auf den Kurs zugreifen, ist diese Angabe in diesem Fall irrelevant.

[Zum Seitenanfang ^](#oral_exam)

---

## Schritt 3: Erstellung eines Formulars für die mündliche Prüfung {: #step_3}

Wenn Sie noch kein Rubrik-Formular beim Einrichten des Kursbausteins im vorhergehenden Schritt 2 erstellt haben, können Sie ein neues (oder anderes Formular zum Auswechseln) im Autorenbereich erstellen:<br>
`Autorenbereich > Erstellen > Formular`

![Menü Erstellen im Autorenbereich mit markiertem Eintrag Formular](assets/oral_exam_step3a_v1_de.png){ class="shadow lightbox" title="Autorenbereich" } 

Ein neu erstelltes Formular enthält noch kein Rubrik-Element. Sie fügen es im Kurseditor hinzu: Wählen Sie den Kursbaustein, öffnen Sie den Tab "Bewertung" und klicken Sie unter "Rubrik-Formular" auf "Bearbeiten". Alternativ bearbeiten Sie die Lernressource direkt im Formulareditor. Ein anderes Formular wählen Sie an derselben Stelle mit "Ersetzen". Dieser Button verschwindet, sobald der Kursbaustein das Formular für die Bewertung einer Person verwendet hat.


### Layout und Inhalte des Formulars {: #step_3_layout_content}

Mündliche Prüfungen bestehen oft aus einer Kombination verschiedener Formate, etwa Präsentationen, erklärenden Fachfragen, kurzen Abfragen von Inhalten, sowie Reflexions- und Transferfragen. Ein gutes Bewertungsraster bildet diese Vielfalt ab und macht sichtbar, was in welchem Teil geprüft wird und wie die Bewertung erfolgt.

In OpenOlat erstellen Sie ein frei definierbares Bewertungsraster am besten mit dem Rubrik-Element. Eine Rubrik ist ein Raster aus Zeilen und Spalten: Die Zeilen tragen die Kriterien oder Aussagen, die Spalten die Stufen einer gemeinsamen Bewertungsskala.

![Bewertungsraster als Rubrik-Element mit vier Kriterien in den Zeilen und fünf Stufen von sehr schlecht bis sehr gut, rechts das Fenster Rubrik mit seinen Tabs](assets/oral_exam_step3b_v2_de.png){ class="shadow lightbox" title="Rubrik-Element im Formulareditor · 2026.11.27" } 

Öffnen Sie in der neu erstellten Formular-Lernressource den Editor unter `Formular > Administration > Formulareditor` und erstellen Sie ein Rubrik-Formular, das zu Ihrer mündlichen Prüfung passt.

![Menü Administration einer Formular-Lernressource aufgeklappt, der Eintrag Formulareditor markiert](assets/oral_exam_step3c_v2_de.png){ class="shadow lightbox" title="Menü Administration der Formular-Lernressource · 2026.09.28" } 

!!! tip "Tipp"

    Prüfen Sie **vor** der ersten mündlichen Prüfung, ob die Prüfer:innen im Formular alle erforderlichen Angaben machen können. Sobald das Formular verwendet wurde, lässt es sich nur noch eingeschränkt ändern. So werden alle Prüfungsteilnehmer:innen nach den gleichen Kriterien bewertet.

Zur Erstellung eines Rubrik-Formulars finden Sie hier ausführliche Informationen:

[Das Formular-Element Rubrik >](../../manual_user/learningresources/Form_Element_Rubric.de.md)<br>
[Formular als Rubrik Bewertung >](../../manual_user/learningresources/Forms_in_Rubric_Scoring.de.md)<br>
[Layout hinzufügen >](../../manual_user/learningresources/Form_Editor/index.de.md#insert_layout)<br>
[Inhaltselemente hinzufügen >](../../manual_user/learningresources/Form_Editor/index.de.md#insert_content_element)


### Informationen im Kopfbereich {: #step_3_header}

!!! info "Kontakt"

    Die allgemeine Anzeige der Benutzer:in im Kopfbereich gilt für die ganze OpenOlat-Instanz. Für eine Änderung wenden Sie sich an Ihre Organisation.

!!! note "Hinweis"

    Teilnehmerdaten werden im Kopfbereich des Formulars angegeben und brauchen nicht als Feld im Formular enthalten zu sein (sie wären sonst doppelt enthalten).


Im Kopfbereich des Formulars wird die allgemeine Anzeige der Benutzer:in verwendet.
Diese wird an ganz vielen anderen Stellen im OpenOlat verwendet (Termine, Coaching, Tests, Aufgabe, Lernpfadübersicht, Portfolio, Projekt, ...). Es ist nicht möglich, das nur im Formular zu ändern.

Fügen Sie im Formulareditor für

- Prüfungsstart
- Prüfungsende
- und für beteiligte Prüfer:innen

jeweils Angaben in einem Inhaltselement oberhalb des Rubrik-Elements hinzu. Diese werden dann im Kopfbereich angezeigt.

![Fenster Inhalt hinzufügen mit den markierten Elementen Datum / Zeit und Angaben zum:r Betreuer:in, die Prüfungszeit und Prüfer:innen im Kopfbereich festhalten](assets/oral_exam_step3_header_v2_de.png){ class="shadow lightbox" title="Fenster Inhalt hinzufügen im Formulareditor · 2026.11.27" } 

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 4: Einbindung des Formulars in den Kurs {: #step_4}

Wurde das Formular nicht sofort beim Einrichten des Kursbausteins erstellt (Schritt 2), sondern separat im Autorenbereich (Schritt 3), muss nochmals der Kurseditor geöffnet werden und im Kursbaustein "Bewertung" im Tab "Bewertung" das Formular eingebunden werden.

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 5: Prüfungsteilnehmer:innen und Prüfer:innen hinzufügen {: #step_5}

Sind Formular und Kurs inhaltlich fertiggestellt, fügen Sie die Prüfungsteilnehmer:innen dem Kurs hinzu:

`Kurs > Administration > Mitgliederverwaltung > Mitglied hinzufügen`

Prüfer:innen weisen Sie die Kursrolle "Betreuer:in" zu.

Falls Sie mit der Mitgliederverwaltung noch nicht vertraut sind, können Sie sich hier informieren:<br>
[Mitgliederverwaltung >](../../manual_user/learningresources/Members_management.de.md)


!!! tip "Tipp"

    Oft sind an mündlichen Prüfungen externe Personen als Prüfer:innen beteiligt. Denken Sie daran, dass auch diese idealerweise in OpenOlat als Benutzer:in angelegt sein sollten (siehe Schritt 1).<br>
    Ein Tipp, wenn Sie neu in OpenOlat sind:<br>
    Unterscheiden Sie: [Benutzerverwaltung](../../manual_admin/usermanagement/index.de.md) und [Mitgliederverwaltung](../../manual_user/learningresources/Members_management.de.md)

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 6, Variante a): Durchführung der mündlichen Prüfung mit Online-Formular {: #step_6a}

Voraussetzung ist, dass Kursbesitzer:innen den Kurs auf "Veröffentlicht" gestellt haben.

Bestimmen Sie, wer von den Prüfer:innen das Protokoll in OpenOlat führt.<br>
Als Protokollant:in (OpenOlat-Rolle "Betreuer:in") gehen Sie folgendermassen vor:

- Öffnen Sie den Kurs.
- Wählen Sie den betreffenden Kursbaustein "Bewertung".
- Wählen Sie das Segment "Teilnehmer:innen". Die Segmente sind die Schaltflächen, die über der Ansicht des Kursbausteins nebeneinander stehen, darunter "Übersicht" und "Teilnehmer:innen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.
- Klicken Sie in der Liste auf den Namen der Prüfungsteilnehmer:in.

![Segment Teilnehmer:innen im Kursbaustein Bewertung mit markierter Liste der Prüfungsteilnehmenden](assets/oral_exam_step6a_v1_de.png){ class="shadow lightbox" title="Kursbaustein Bewertung aus Sicht der Betreuenden" } 

Während der mündlichen Prüfung tragen Sie Ihre Bewertung dieser Person ein:

- **Rubrik-Bewertung**: Mit dem Button "Editieren" öffnen Sie das Rubrik-Formular, das Sie in [Schritt 3](#step_3) erstellt haben.
- **Punkte und Bestanden**: Tragen Sie die Punkte ein und wählen Sie, ob die Person bestanden hat.
- **Kommentar für Teilnehmende**: Der Kommentar ist für Personen gedacht, die nach der Prüfung selbst auf den Kurs zugreifen.
- **Bewertungsdokumente**: Hängen Sie bei Bedarf Dateien an.
- **Kommentar für andere Betreuende**: Notieren Sie zum Beispiel Stichworte aus der Besprechung unter den Prüfer:innen.

![Button Editieren im Abschnitt Rubrik-Bewertung, darunter die Felder der Leistungsübersicht](assets/oral_exam_step6b_v1_de.png){ class="shadow lightbox" title="Bewertung einer Prüfungsteilnehmer:in" } 

Im Rubrik-Formular wählen Sie je Frage eine Stufe und ergänzen bei Bedarf einen Kommentar. Mit "Speichern und abschliessen" beenden Sie das Formular.

![Rubrik-Formular mit drei Fragen, Stufen von sehr gut bis ungenügend und je einem Kommentarfeld](assets/oral_exam_step6c_v1_de.png){ class="shadow lightbox" title="Dialog Rubrik-Bewertung" } 

Die mündliche Prüfung schliessen Sie in der Bewertung der Person mit dem Button "Bewertung abschliessen und freigeben" am unteren Rand ab.

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 6, Variante b): Durchführung der mündlichen Prüfung mit Ausdruck (PDF) {: #step_6b}

Soll das Protokoll zur mündlichen Prüfung auf Papier vorliegen, erstellt OpenOlat ein PDF. So erhalten zum Beispiel Prüfer:innen, die nicht online protokollieren, ein ausgedrucktes Formular.

- Wählen Sie die gewünschte Prüfungsteilnehmer:in, dann stehen im Kopf der PDF-Datei bereits alle Angaben zur Person.
- Unter dem Icon mit den 3 Punkten finden Sie die Option "Rubrik-Formular als PDF".
- Laden Sie diese PDF-Datei herunter und drucken Sie sie aus.

![Menü mit den 3 Punkten einer Zeile der Teilnehmerliste mit markiertem Eintrag Rubrik-Formular als PDF](assets/oral_exam_step6print1_v1_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen im Kursbaustein Bewertung" }  

[Zum Seitenanfang ^](#oral_exam)

---


## Schritt 7: Auswertung der mündlichen Prüfung {: #step_7}

Wenn Sie das Rubrik-Formular online ausgefüllt haben (Schritt 6a), sind bereits alle Eintragungen in OpenOlat vorhanden und Sie können sofort mit der Auswertung beginnen.<br>
Wurde das Rubrik-Formular ausgedruckt, müssen relevante Daten zuerst von den handschriftlichen Notizen in OpenOlat übertragen werden.

Die durch das Rubrik-Formular generierte Punktzahl wird automatisch als Summe oder Durchschnitt übernommen. Bei Wahl der "Summe" werden die Punkte, die pro Zeile vergeben werden, aufaddiert. Bei Wahl "Durchschnitt" wird der Durchschnitt aller Rubrik-Zeilen ermittelt. Alternativ kann auch eine manuelle Punktevergabe gewählt oder ganz auf Punkte verzichtet werden.

Oberhalb der Teilnehmerliste finden Sie Buttons für die nachfolgend beschriebenen Optionen.

![Buttons Bewertungsskala anpassen, Neue Massenbewertung starten, Daten exportieren und Statistik über der Teilnehmerliste](assets/oral_exam_step7a_v1_de.png){ class="shadow lightbox" title="Aktionen im Segment Teilnehmer:innen" }  

### Bewertungsskala anpassen {: #step_7_scale}

Solange noch keine Bewertung abgeschlossen wurde, kann die Bewertungsskala noch angepasst werden.

### Massenbewertung {: #step_7_bulk_action}

Sollen mehrere Personen gemeinsam bewertet werden, z.B. wenn die Präsentation einer Gruppenarbeit bewertet wird, können Sie dies mit dem Button "Neue Massenbewertung starten" tun.

### Daten exportieren (Export der Prüfungsergebnisse) {: #step_7_export}

Den Button "Daten exportieren" finden Sie über der Liste der Teilnehmer:innen. Er exportiert die Ergebnisse aller Teilnehmer:innen.<br>
Wenn Sie Ergebnisse einzelner Teilnehmer:innen exportieren möchten, selektieren Sie die betreffenden Personen in der ersten Spalte. Dann erscheint ein weiterer Button "Daten exportieren" über der Auswahl.

![Button Daten exportieren über der Liste und nach Auswahl von Personen ein zweiter Button über der Auswahl](assets/oral_exam_step7c_v1_de.png){ class="shadow lightbox" title="Export der Prüfungsergebnisse" }

Sie erhalten eine ZIP-Datei mit einer Excel-Datei: je Person eine Zeile mit dem Ergebnis jedes Rubrik-Elements und dem Total des Rubrik-Formulars. Mit der Option "Erweitert – mit PDF" kommt je Person ein PDF des ausgefüllten Rubrik-Formulars dazu, sobald es abgeschlossen ist. Das PDF zeigt im Kopfbereich den Kurs, den Kursbaustein und die Angaben zur Person, darunter den Status des Rubrik-Formulars und das Formular mit allen Eingaben der Prüfer:innen: die gewählte Stufe jeder Frage der Rubrik und die Kommentare, die die Prüfer:innen eingetragen haben. Was die ZIP-Datei enthält, beschreibt die Seite [Bewertung von Kursbausteinen](../../manual_user/learningresources/Assessment_of_course_modules.de.md#export_data).

Mehr Details zur Prüfung, wie Punkte, Note, "Bestanden", die Kommentare für Teilnehmende und Betreuende und die Anzahl Versuche, liefert der zusätzliche Report "Kursresultate":<br>
`Kurs > Administration > Archivierung & Reports > Reports > Kursresultate`<br>
Der Report ist eine Excel-Datei (`Course_results.xlsx`) in einer ZIP-Datei, mit einer Zeile je Person und Spalten je bewertbarem Kursbaustein. Mehr dazu auf der Seite [Kurs-Administration: Archivierung & Reports](../../manual_user/learningresources/Course_Archiving/index.de.md#kursresultate).


### Statistik {: #step_7_statistics}

Der Button "Statistik" zeigt eine Tabelle mit den Ergebnissen der Rubrik-Elemente, sowohl die Punkte einzelner Fragen als auch die Gesamtpunktzahl der Teilnehmer:innen und die Durchschnitte.

![Markierter Button Statistik rechts über der Teilnehmerliste](assets/oral_exam_step7d_v1_de.png){ class="shadow lightbox" title="Button Statistik im Segment Teilnehmer:innen" } 

Mit Klick auf den Button "Statistik" öffnet sich die Tabelle mit Detailangaben.

Wenn Sie die Checkbox "Fragen anzeigen" selektieren, werden Ihnen auch Details der Rubrik-Fragen tabellarisch angezeigt. Unterhalb der Teilnehmer:innen finden Sie die Durchschnitte in der Tabelle.

Mit dem Download-Button erhalten Sie eine Excel-Datei der Ergebnisse.

![Tabelle mit Punkten je Frage, Rubrik-Summe, Total und Durchschnitt, dazu Checkbox Fragen anzeigen und Download-Button](assets/oral_exam_step7e_v1_de.png){ class="shadow lightbox" title="Statistik des Kursbausteins Bewertung" } 

### Bewertungswerkzeug {: #step_7_assessment_tool}

Alternativ sind die gleichen Buttons auch im Bewertungswerkzeug zu finden:<br>
`Kurs > Administration > Bewertungswerkzeug > "Kursbaustein Bewertung" > Segment "Teilnehmer:innen"`

![Dieselben Buttons im Bewertungswerkzeug, erreichbar über den Kursbaustein Bewertung in der Navigation links](assets/oral_exam_step7f_v1_de.png){ class="shadow lightbox" title="Bewertungswerkzeug des Kurses" }  

[Zum Seitenanfang ^](#oral_exam)

---


## Checkliste {: #checklist}

- [x] Sind alle Teilnehmer:innen der mündlichen Prüfung in OpenOlat erfasst?
- [x] Ist ein separater Kurs für die mündliche Prüfung erstellt?
- [x] Wurde ein Kursbaustein vom Typ "Bewertung" in den Kurs eingefügt?
- [x] Ist ein Rubrik-Formular erstellt und in den Kursbaustein "Bewertung" eingebunden?
- [x] Ist der Bewertungsbaustein passend konfiguriert (Punkte, Bestehensgrenze, Kommentare aktiv)?
- [x] Sollen mehrere Kursbausteine "Bewertung" und mehrere Rubrik-Formulare in Kurs eingebunden werden?
- [x] Ist die Ablaufstruktur der mündlichen Prüfung in den Rubrik-Formularen passend abgebildet?
- [x] Sind die Sichtbarkeitsregeln abgestimmt (sofortige Anzeige oder Freigabe nach Abschluss)?
- [x] Sind alle Prüfungsteilnehmer:innen als Mitglieder im Prüfungskurs erfasst?
- [x] Sind alle Prüfer:innen (auch externe) als Mitglieder im Prüfungskurs erfasst?
- [x] Haben alle Prüfer:innen die Rolle "Betreuer:in" und können sie das Bewertungswerkzeug öffnen?
- [x] Ist der Kurs publiziert und für Prüfer:innen zugänglich?
- [x] Sind die Prüfungstermine vergeben und allen Beteiligten bekannt?
- [x] Wurde eine Testprüfung mit einer Dummy-Teilnehmer:in erfolgreich durchgeführt?

[Zum Seitenanfang ^](#oral_exam)

---


## Häufige Fragen {: #faq}

**Kann ich nachträglich die Punkte korrigieren?**<br>
Ja. Als Betreuer:in oder Besitzer:in öffnen Sie den/die Teilnehmer:in erneut im Bewertungswerkzeug und überschreiben die Werte. Alle Änderungen werden in einem Audit-Log erfasst.

**Wie exportiere ich die Ergebnisse?**<br>
Über der Liste der Teilnehmer:innen im Kursbaustein "Bewertung" und im Bewertungswerkzeug finden Sie den Button "Daten exportieren". Sie erhalten eine Excel-Datei mit den Ergebnissen des Rubrik-Formulars und auf Wunsch je Teilnehmer:in ein PDF des ausgefüllten Rubrik-Formulars. Punkte, Note und "Bestanden" für die Archivierung liefert der Report "Kursresultate" (siehe [Daten exportieren](#step_7_export)).

**Was tun, wenn eine Teilnehmer:in nicht erschienen ist?**<br>
Tragen Sie im Kursbaustein "Bewertung" "0 Punkte" und "Nicht bestanden" ein und halten Sie im Feld "Kommentar für andere Betreuende" fest, dass die Person nicht erschienen ist.

**Können Teilnehmende ihre Bewertung herunterladen?**<br>
Teilnehmende sehen ihre Ergebnisse im Kurs unter `Mein Kurs > Leistungsnachweis`, sofern der [Leistungsnachweis](../../manual_user/learningresources/Course_Settings_Assessment/index.de.md#section_evidence_of_achievements) in den Kurseinstellungen eingeschaltet ist. Eine Datei zum Herunterladen erhalten sie, wenn der Kurs ein [PDF-Zertifikat](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.de.md#certificate) ausstellt oder wenn die Prüfer:innen individuelle Bewertungsdokumente bereitstellen.

**Ist eine Online-Prüfung über Video möglich?**<br>
Ja. Kombinieren Sie den Kurs mit einem Videokonferenz-System (z. B. dem integrierten BigBlueButton-Baustein), um die Prüfung remote durchzuführen. Die Bewertung bleibt im Bewertungsbaustein.


[Zum Seitenanfang ^](#oral_exam)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Das Formular-Element Rubrik >](../../manual_user/learningresources/Form_Element_Rubric.de.md)<br>
[Benutzerverwaltung >](../../manual_admin/usermanagement/index.de.md)<br>
[Kursbaustein "Bewertung" >](../../manual_user/learningresources/Course_Element_Assessment.de.md)<br>
[e-Assessment Administration: Einstufung/Noten >](../../manual_admin/administration/Assessment_translate_points_in_grades_admin.de.md)<br>
[Formular als Rubrik-Bewertung >](../../manual_user/learningresources/Forms_in_Rubric_Scoring.de.md)<br>
[Der Formulareditor >](../../manual_user/learningresources/Form_Editor/index.de.md)<br>
[Mitgliederverwaltung >](../../manual_user/learningresources/Members_management.de.md)<br>
[Bewertung von Kursbausteinen >](../../manual_user/learningresources/Assessment_of_course_modules.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](../../manual_user/learningresources/Course_Archiving/index.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../../manual_user/learningresources/Course_Settings_Assessment/index.de.md)<br>
[Kurseinstellungen - Tab Bewertung: Zertifikate und Rezertifizierung >](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.de.md)

**Weiterführend**<br>
[Formulare - Übersicht >](../../manual_user/learningresources/Form/index.de.md)<br>
[Wie erstelle ich eine Formular-Lernressource? >](../create_a_form/create_a_form.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../../manual_user/learningresources/Assessment_tool_overview/index.de.md)

[Zum Seitenanfang ^](#oral_exam)
