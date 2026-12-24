# Tests auswerten und verwalten {: #test_results}

Teilnehmende haben einen Test bearbeitet, und nun geht es um Korrektur, Bewertung und Sicherung der Ergebnisse, oder ein Fehler im Test muss behoben werden. Diese Seite richtet sich an Kursbesitzer:innen und Betreuer:innen. Sie beschreibt, was folgt, sobald ein Test im [Kursbaustein "Test"](index.de.md) eingebunden ist: Tests ändern und austauschen, Testläufe einsehen und bewerten, die Test-Historie nachverfolgen und Testergebnisse archivieren. Wie Sie den Kursbaustein im Kurseditor einrichten, beschreibt die Seite [Test einrichten](Test_Setup.de.md).


## Änderungen an Tests und Selbsttests {: #changes}

!!! warning "Achtung"

    Sobald jemand einen Test oder Selbsttest als Teilnehmer:in gestartet hat, lässt er sich unter "Lernressource bearbeiten" nur noch eingeschränkt bearbeiten. Stellen Sie einen Test deshalb vollständig fertig, bevor Teilnehmende ihn starten können.

Titel und Texte der Fragen und Antworten können Sie weiterhin korrigieren. Ausgenommen sind Fragen vom Typ "Hottext" und "Lückentext": Lassen Sie deren Text unverändert. Die Zusammenstellung der Fragen, die Punkte und die richtigen Lösungen stehen ab dann fest. So bearbeiten alle Teilnehmenden denselben Test, und jedes gespeicherte Resultat gehört zu einer eindeutigen Version.

Müssen Sie Fragen, Punkte oder Lösungen trotzdem ändern, tauschen Sie den Test aus:

### Bereits bearbeitete Tests austauschen [:octicons-tag-16:{ title="ab Release 19.1.10 (OO-8400)" }](https://track.frentix.com/issue/OO-8400) {: #tab_replace_tests}

Kopieren Sie zunächst die Lernressource Test im Autorenbereich und bearbeiten Sie die Kopie. Dort fügen Sie zum Beispiel neue Fragen hinzu oder berichtigen eine falsche Lösung.

Öffnen Sie danach im Kurseditor den betreffenden Kursbaustein, wechseln Sie in den Tab "Test-Konfiguration" und klicken Sie auf "Ersetzen". Wählen Sie die vorbereitete Kopie des Tests aus.

Im nächsten Schritt stehen zwei Optionen zur Wahl:

* **Kontrollierter Austausch**: Alle bisherigen Testläufe werden ungültig, auch laufende und pausierte, und OpenOlat löscht die bestehenden Bewertungen. Die bisherigen Ergebnisse erhalten Sie als ZIP-Download.

* **Nur ersetzen**: OpenOlat tauscht den Test aus. Beendete Testläufe bleiben gültig, bestehende Bewertungen bleiben unverändert. Laufende und pausierte Testläufe zieht OpenOlat ein und markiert sie als ungültig.

!!! warning "Achtung"

    Wählen Sie "Nur ersetzen", wenn im neuen Test gleich viele Punkte erreichbar sind wie bisher. Waren zum Beispiel bisher 10 Punkte erreichbar und sind es neu 12, stehen in den bestehenden Bewertungen weiterhin maximal 10 Punkte. Diese Bewertungen korrigieren Sie dann im Bewertungswerkzeug von Hand.

Der Dialog zeigt unter den Optionen die Auswirkungen, die Sie ausdrücklich bestätigen. Mit "Ersetzen und publizieren" tauscht OpenOlat den Test aus und veröffentlicht den Kursbaustein sofort.

**Beispiel für den kontrollierten Austausch:**
![Auswirkungen des kontrollierten Austauschs und Vergleich von aktuellem und neuem Test mit Meldungen zu Fragetypen und Punkten](../assets/course_element_test_replace_resource1_v2_de.png){ class="shadow lightbox" title="Dialog Test ersetzen im Kurseditor, Tab Test-Konfiguration · 2026.11.03" }

Nach dem Austausch erscheint beim Button "Ersetzen" auch der Link "Verlauf anzeigen". Was er zeigt, beschreibt der Abschnitt [Test-Historie](#history).

[Zum Seitenanfang ^](#test_results)

---


## Tests einsehen und bewerten {: #assess}

Wer bearbeitete Tests korrigieren und bewerten will, findet alle Testläufe des Kurses im [Bewertungswerkzeug](../Assessment_tool_overview/index.de.md). Zugriff darauf haben Betreuer:innen und Besitzer:innen des Kurses sowie Mitglieder mit dem Recht ["Bewertungs-Werkzeug"](../Members_management.de.md#right_assessment_tool): `Kurs > Administration > Bewertungswerkzeug`.

Wählen Sie im Menü links den gewünschten Kursbaustein "Test". Über seiner Ansicht stehen Schaltflächen nebeneinander, die Segmente, darunter "Übersicht" und "Teilnehmer:innen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Das Segment "Teilnehmer:innen" zeigt alle Teilnehmenden mit ihrem Bearbeitungsstand zu diesem Kursbaustein, und in der Spalte "Status" erkennen Sie, ob eine Bewertung erforderlich ist. Offene Bewertungen zeigt bereits die Übersicht des Bewertungswerkzeugs im Bereich "Offene Bewertungen".

Alternativ sehen und verwalten Sie die Ergebnisse eines bestimmten Tests auch im Kurs selbst, ausserhalb des Kurseditors, direkt beim jeweiligen Kursbaustein "Test". Wechseln Sie dafür in das Segment "Teilnehmer:innen". Daneben stehen Ihnen als Besitzer:in oder Betreuer:in die Segmente "Übersicht", "Vorschau" und "Kommunikation" zur Verfügung, als Besitzer:in auch "Erinnerungen". Das Segment "Badges" gibt es, wenn im Kurs Badges vergeben werden; Betreuer:innen sehen es, wenn der Kurs ihnen die Vergabe von Badges erlaubt.

![Teilnehmende mit Versuchen, Punkten und Status sowie geöffnetem Zeilenmenü mit den Aktionen zur Bewertung](../assets/course_element_test_run_participants_v1_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen des Kursbausteins Test · 2026.11.02" }

Im Bewertungswerkzeug und im Kurs kommt das Segment "Prüfungseinsicht" dazu, wenn der Kurs mindestens eine Konfiguration für die [Prüfungseinsicht](../Assessment_inspection.de.md) hat: `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungseinsicht"`. Voraussetzung ist, dass Systemadministrator:innen die Prüfungseinsicht in der System-Administration eingeschaltet haben: `Administration > e-Assessment > Prüfungsverwaltung > Segment "Prüfungsverwaltung Konfiguration"`.

Hat der Kurs eine Prüfung im [Prüfungsmodus](../Assessment_mode.de.md), sehen Besitzer:innen und Betreuer:innen zusätzlich das Segment "Prüfungsmodus". Es steht bei jedem Kursbaustein "Test" des Kurses, auch bei Tests ausserhalb der Prüfung. Es bleibt, bis die Prüfung beendet und der Tag ihres geplanten Endes samt Nachlaufzeit vorbei ist. Das Segment zeigt alle Prüfungen des Kurses wie im Bereich "Prüfungsmodus" des Bewertungswerkzeugs, mit der Zeile, wie viele Teilnehmende schon in OpenOlat waren: [Wie viele Teilnehmende schon in OpenOlat waren](../Assessment_mode.de.md#participant_count)<br>
Wer die Prüfung in diesem Segment starten und beenden kann, beschreibt der Abschnitt [Wer eine Prüfung manuell starten und beenden kann](../Assessment_mode.de.md#start_stop_rights).

Ist im Kursbaustein bei "Korrektur" die Option "Manuell durch Korrektor:innen" gewählt, bewerten die Korrektor:innen, die in der Lernressource Test eingetragen sind, die Testläufe: [Korrektur](Test_Setup.de.md#correction_mode). Sie finden ihre Aufträge kursübergreifend im [Coaching](../../area_modules/Coaching/index.de.md) unter ["Bewertungsaufträge"](../../area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments). Betreuen sie selbst Kurse, stehen die Aufträge dort im Segment "Korrekturaufträge". Verwalten sie den Korrektur-Workflow, zum Beispiel als Besitzer:in des Tests, finden sie ihre Aufträge unter `Coaching > Auftragsverwaltung`.


[Zum Seitenanfang ^](#test_results)

---


## Test-Historie {: #history}

Wer die Test-Lernressource eines Kursbausteins ausgetauscht hat, behält die früheren Ergebnisse, sieht den Verlauf der Zuweisungen und kann die Statistik jeder verwendeten Test-Lernressource weiterhin aufrufen.

**A)** Tauschen Sie die Test-Lernressource mit der Option ["Kontrollierter Austausch"](#tab_replace_tests) aus, speichert OpenOlat die bisher mit diesem Kursbaustein erzielten Testergebnisse automatisch und exportiert sie als ZIP-Datei. Der Export enthält auch eine Excel-Datei mit den Testergebnissen der einzelnen Teilnehmer:innen.

**B)** Wann welche Test-Lernressource im Kursbaustein ausgetauscht wurde, zeigt eine Übersicht beim Button "Ersetzen" im Kurseditor im Tab "Test-Konfiguration". Klicken Sie auf den kleinen Pfeil neben dem Button und dann auf "Verlauf anzeigen".

![Link "Verlauf anzeigen" im Dropdown-Menü des Buttons "Ersetzen"](../assets/course_element_test_replace_resource2_v1_de.png){ class="shadow lightbox" title="Tab Test-Konfiguration im Kurseditor" }


Der Dialog "Verlauf der Test-Ressourcen" zeigt je Test-Lernressource:

* **Zugewiesen am**: wann die Test-Lernressource dem Kursbaustein zugewiesen wurde.
* **Zugewiesen von**: wer sie zugewiesen hat.
* **Durchläufe in diesem Kurs**: wie oft die Test-Lernressource in diesem Kurs bearbeitet wurde. Die Durchläufe können von verschiedenen Personen stammen, die den Test je einmal bearbeitet haben, oder von einer Person, die ihn mehrfach bearbeitet hat. Jede Bearbeitung zählt als Durchlauf.

![Spalten Zugewiesen am, Zugewiesen von und Durchläufe in diesem Kurs markiert, eine Zeile je Zuweisung einer Test-Lernressource](../assets/course_element_test_replace_resource3_v2_de.png){ class="shadow lightbox" title="Dialog Verlauf der Test-Ressourcen · 2026.10.01" }


**C)** Tauschen Sie die Test-Lernressource aus, legt OpenOlat auch eine neue Teststatistik mit der neuen Test-Lernressource an. Als Besitzer:in oder Betreuer:in wählen Sie bei geschlossenem Kurseditor den Kursbaustein "Test" und das Segment "Teilnehmer:innen". Dort steht der Button "Teststatistiken".

![Kursbaustein Test im Kursmenü, Segment Teilnehmer:innen und Button "Teststatistiken" über der Liste der Teilnehmenden markiert](../assets/course_element_test_replace_statistic1_v3_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen des Kursbausteins Test · 2026.11.03" }

Haben Teilnehmende in diesem Kurs mehr als eine der verwendeten Test-Lernressourcen bearbeitet, erscheint in den Teststatistiken rechts oben eine Auswahl, mit der Sie zwischen den Statistiken der verschiedenen Testversionen (verwendeten Test-Lernressourcen) wechseln.

![Geöffnete Auswahl der Testversion rechts oben in den Teststatistiken, mit der aktuellen und der früher verwendeten Test-Lernressource](../assets/course_element_test_replace_statistic2_v3_de.png){ class="shadow lightbox" title="Teststatistiken im Kursbaustein Test · 2026.11.03" }


[Zum Seitenanfang ^](#test_results)

---


## Testergebnisse archivieren [:octicons-tag-16:{ title="ab Release 17.1.0 (OO-6466)" }](https://track.frentix.com/issue/OO-6466) {: #archive}

Wer die Testergebnisse eines Kurses gesammelt sichern will, etwa zusammen mit den Resultaten anderer bewertbarer Kursbausteine, archiviert sie in der [Kursarchivierung](../Course_Archiving/index.de.md): `Kurs > Administration > Archivierung & Reports`.

Dort laden Sie die Kursresultate aller bewertbaren Kursbausteine (unter anderem Tests) herunter. Alternativ wählen Sie nur die Ergebnisse bestimmter Tests aus und speichern nur diese. Wählen Sie dafür `Kurs > Administration > Archivierung & Reports > Kursarchivierung > Archiv erstellen`. Wählen Sie im Assistenten die Archivart "Teilarchiv" und markieren Sie im Schritt "Kursbausteine auswählen" den oder die gewünschten Test-Bausteine. Im Schritt "Einstellungen" wählen Sie bei "Kursbausteine" entweder "Standard-Einstellungen" oder "Benutzerspezifisch", um die Archivierungsoptionen anzupassen.

Mit "Benutzerspezifisch" wählen Sie beim Kursbaustein "Test" unter "Export" zwischen zwei Varianten:

* **Standard**: Der Export enthält detaillierte Testresultate für jede:n Teilnehmer:in in Form eines HTML-Dokuments und einer Excel-Datei mit den Rohdaten.
* **"Erweitert – mit PDF"**: Die Option erzeugt die gleiche ZIP-Datei und ergänzt zusätzlich PDF-Dateien mit den detaillierten Ergebnissen für jede:n Teilnehmer:in.<br>Achtung: Je nach Anzahl der PDF-Dateien kann die Erstellung dieser ZIP-Datei einige Zeit dauern.

Enthält der Test Freitextfragen und ist die Option "Erweitert – mit PDF" gewählt, können Sie darunter unter "Zusätzliche Option" die Einstellung "Separate PDF-Datei für jede Freitextfrage" aktivieren. OpenOlat legt dann die Antwort jeder Freitextfrage als eigene PDF-Datei im Archiv ab. [:octicons-tag-16:{ title="ab Release 19.1.27 (OO-8964)" }](https://track.frentix.com/issue/OO-8964)

![Export als Standard oder erweitert mit PDF, dazu separate PDF-Datei je Freitextfrage](../assets/course_element_test_archive_export_v1_de.png){ class="shadow lightbox" title="Schritt Einstellungen im Assistenten Kurs archivieren" }

Nach dem Assistenten erstellt OpenOlat eine ZIP-Datei. Sie liegt im Bereich Kursarchivierung für eine begrenzte Zeit bereit, in der Voreinstellung 10 Tage. Dort laden Sie die Datei herunter, kopieren oder löschen sie.

Im Archiv liegt jede PDF-Datei im Ordner der Teilnehmer:in, benannt nach Person, Kursbaustein und Test. Gesammelt in einem Ordner erhalten Sie die PDF-Dateien über den Button "Resultate exportieren" im Segment "Teilnehmer:innen" des Kursbausteins mit der Option "Alle PDF-Dateien in einem Ordner". Wie die Dateien dort heissen und abgelegt werden, steht auf der Seite [Tests exportieren](../Test_export.de.md#pdf_files). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9600)" }](https://track.frentix.com/issue/OO-9600)

Die Rohdaten von Tests können Sie zudem über die [Teststatistiken](../Statistics_Test.de.md) herunterladen: `Kurs > Administration > Teststatistiken`. Dort finden Sie auch die grafische Auswertung.

[Zum Seitenanfang ^](#test_results)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Test" >](index.de.md)<br>
[Test einrichten >](Test_Setup.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../Assessment_tool_overview/index.de.md)<br>
[Prüfungsverwaltung: Prüfungseinsicht >](../Assessment_inspection.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](../Assessment_mode.de.md)<br>
[Coaching - Übersicht >](../../area_modules/Coaching/index.de.md)<br>
[Coaching - Bewertungsaufträge >](../../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](../Course_Archiving/index.de.md)<br>
[Tests exportieren >](../Test_export.de.md)<br>
[Teststatistiken >](../Statistics_Test.de.md)

**Weiterführend**<br>
[Tests bewerten >](../Assessing_tests.de.md)

[Zum Seitenanfang ^](#test_results)
