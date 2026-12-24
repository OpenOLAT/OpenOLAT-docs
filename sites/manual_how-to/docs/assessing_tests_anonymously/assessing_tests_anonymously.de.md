# Wie macht man in OpenOlat eine anonyme Test-Korrektur? {: #assessing_tests_anonymously}

??? abstract "Ziel und Inhalt dieser Anleitung"

    Diese Anleitung zeigt Besitzer:innen eines Tests, wie sie eine anonyme Korrektur einrichten. Betreuer:innen und Korrektor:innen zeigt sie, wie sie einen Test anonym korrigieren.


??? abstract "Zielgruppe"

    [x] Autor:innen [x] Betreuer:innen  [ ] Teilnehmer:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * [Wie gehe ich vor, wenn ich einen Test erstelle? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.de.md)
    * Sie kennen das Bewertungswerkzeug in OpenOlat.
    * Sie haben als Betreuer:in schon Tests in OpenOlat korrigiert.

---

## Warum anonyme Korrektur? {: #case_study}

Als Autor:in/Kursbesitzer:in haben Sie einen Kursbaustein "Test" in Ihren Kurs eingefügt. Sie möchten, dass Korrektor:innen während der Korrektur die Namen der Prüflinge nicht sehen, um eine möglichst unvoreingenommene Beurteilung zu erhalten.

OpenOlat kennt dafür zwei Wege. Welcher gilt, entscheidet die Einstellung "Korrektur" am Kursbaustein Test:

* "Manuell durch Korrektor:innen": Die Korrektor:innen aus dem Korrektur-Workflow der Test-Lernressource korrigieren ihre Korrekturaufträge im Coaching. Ob sie die Namen sehen, legen Besitzer:innen des Tests mit der Option "Anonym" im Korrektur-Workflow fest.
* "Manuell durch Kursbetreuer:in oder -besitzer:in": Betreuer:innen und Besitzer:innen des Kurses korrigieren im Korrekturwerkzeug des Kursbausteins. Ob das Korrekturwerkzeug Namen zeigt, legen Systemadministrator:innen für die ganze OpenOlat-Instanz fest.


[zum Seitenanfang ^](#assessing_tests_anonymously)

---


## Anonyme Korrektur in OpenOlat einrichten {: #configuration}

Sollen Korrektor:innen einen Test anonym korrigieren, richten Besitzer:innen des Tests dafür den Korrektur-Workflow in der Test-Lernressource ein. Die Option "Anonym" bei "Identität der Prüflinge" gilt für alle Korrekturaufträge dieses Tests. Alle Einstellungen des Korrektur-Workflows beschreibt die Seite [Test: Korrektur-Workflow](../../manual_user/learningresources/Test_correction_workflow.de.md).

Voraussetzung ist, dass Systemadministrator:innen den Korrektur-Workflow für die Instanz eingeschaltet haben: `Administration > e-Assessment > Test > Segment "Korrektur-Workflow"`. Das ist die Voreinstellung.

### Schritt 1: Test-Lernressource öffnen {: #schritt-1}

Wählen Sie die betroffene Test-Lernressource aus. Es gibt dazu 2 Wege:

- Sie können die Test-Lernressource direkt im Autorenbereich auswählen.<br>
- Oder Sie wählen im Kurseditor den Testkursbaustein und öffnen im Tab "Test-Konfiguration" die Test-Lernressource mit Klick auf "Lernressource bearbeiten".

### Schritt 2: Korrektur-Workflow öffnen {: #schritt-2}

Öffnen Sie in der Test-Lernressource den Korrektur-Workflow:<br>
`Test > Administration > Korrektur-Workflow`


### Schritt 3: Korrektur-Workflow einschalten {: #schritt-3}

Oben stehen drei Schaltflächen nebeneinander, die Segmente "Konfiguration", "Korrektor:innen" und "Korrekturaufträge". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

Im Segment "Konfiguration" schalten Sie das Kontrollkästchen "Korrektur-Workflow" ein.


### Schritt 4: Anonyme Korrektur und Fristen festlegen {: #schritt-4}

Sobald der Korrektur-Workflow eingeschaltet ist, erscheinen die weiteren Felder. Bei "Identität der Prüflinge" wählen Sie "Anonym" oder "Name der Prüflinge während Korrektur anzeigen". Mit "Anonym" bleiben die Namen für die Korrektor:innen verborgen.

![Option Anonym bei Identität der Prüflinge markiert, darunter Benachrichtigung, Korrekturzeitraum und zwei Erinnerungen](assets/assessing_tests_anonymously_workflow_tab_config2_v2_de.png){ class="shadow lightbox" title="Segment Konfiguration im Korrektur-Workflow · 2026.10.02" }

Unter "Benachrichtigung bei neuen Zuweisungen" legen Sie fest, wann die Korrektor:innen von neuen Aufträgen erfahren: "Sofort nach Testabschluss" oder "Einmal pro Tag nachts". Die Felder "Korrekturzeitraum", "1. Erinnerung nach" und "2. Erinnerung nach" zählen in Arbeitstagen von Montag bis Freitag. Der Korrekturzeitraum beginnt, wenn der Auftrag entsteht. Tragen Sie für die 1. Erinnerung die kleinste, für die 2. Erinnerung eine grössere und für den Korrekturzeitraum die grösste Zahl ein, zum Beispiel 5, 8 und 10.

Tragen Sie einen Korrekturzeitraum ein, sind "Benachrichtigung Betreffzeile" und "Benachrichtigung" Pflichtfelder. Tragen Sie eine Erinnerung ein, sind deren Felder "Erinnerung Betreffzeile" und "Erinnerung" ebenfalls Pflichtfelder. Mit "Vorlage Sprache wählen" setzen Sie vorbereitete Texte in einer Sprache Ihrer Wahl ein.


### Schritt 5: Konfiguration speichern {: #schritt-5}

Speichern Sie die Konfiguration mit "Speichern".


### Schritt 6: Korrektor:innen eintragen {: #schritt-6}

Im Segment "Korrektor:innen" fügen Sie mit "Korrektor:in hinzufügen" die Personen hinzu, die diese Test-Lernressource korrigieren sollen. Ein Assistent führt Sie durch Suche, Bestätigung und Benachrichtigung. Sie können Personen mit jeder Rolle in OpenOlat eintragen.

Am Ende jeder Zeile öffnet das Symbol "Weitere Aktionen" ein Menü mit "Zuweisungen anzeigen", "Korrektor:in kontaktieren", "Report herunterladen", "Abwesenheit erfassen", "Deaktivieren" und "Entfernen". Bei einer deaktivierten Person steht dort "Aktivieren" statt "Deaktivieren" und "Abwesenheit erfassen".

![Button Korrektor:in hinzufügen und das geöffnete Menü Weitere Aktionen einer Korrektor:in mit sechs Einträgen](assets/assessing_tests_anonymously_workflow_tab_correctors1_v2_de.png){ class="shadow lightbox" title="Segment Korrektor:innen im Korrektur-Workflow · 2026.10.02" }

### Schritt 7: Korrektur am Kursbaustein einstellen {: #schritt-7}

Prüfen Sie im Kurs die Einstellung "Korrektur" am Kursbaustein Test:<br>
`Kurs > Administration > Kurseditor > Kursbaustein Test wählen > Tab "Test-Konfiguration" > Abschnitt "Korrektur"`

![Unter Korrektur stehen drei Optionen, für die anonyme Korrektur wählen Sie die unterste, Manuell durch Korrektor:innen](../../manual_user/learningresources/assets/course_element_test_correction_v1_de.png){ class="shadow lightbox" title="Abschnitt Korrektur im Tab Test-Konfiguration · 2026.10.01" }

Wählen Sie die unterste Option "Manuell durch Korrektor:innen". Mit dieser Option erstellt OpenOlat nach jedem abgeschlossenen Test einen Korrekturauftrag, und die Korrektur läuft über diese Aufträge. Steht eine andere Option, weist der Kurseditor mit einem Hinweis darauf hin.

### Schritt 8: Stand der Korrekturaufträge verfolgen {: #schritt-8}

Im Segment "Korrekturaufträge" der Test-Lernressource sehen Sie den Bearbeitungsstand der Korrekturaufträge aller Korrektor:innen. Die Filter grenzen die Liste ein, etwa nach "Korrektor:in", "Status" oder "Korrekturzeitraum". Voreingestellt zeigt der Filter "Status" die Aufträge mit "Nicht zugewiesen" und "Offen". Die Spalte "Frist" zeigt die verbleibenden Tage. Ist kein Korrekturzeitraum eingetragen, zeigt sie den Stand des Auftrags, etwa "Zugeteilt". Mit "Bericht" laden Sie den Stand der Korrekturaufträge als Excel-Datei herunter.

Ist für den Test die Option "Anonym" gesetzt, nennt die Liste nur die Korrektor:innen.

![Filter Status mit Nicht zugewiesen und Offen sowie die Spalte Frist markiert, die Zeilen nennen die Korrektor:in](assets/assessing_tests_anonymously_workflow_tab_assignments_v2_de.png){ class="shadow lightbox" title="Segment Korrekturaufträge im Korrektur-Workflow · 2026.10.02" }

[zum Seitenanfang ^](#assessing_tests_anonymously)

---


## Anonyme Korrektur im Korrekturwerkzeug {: #correction}

Steht die Korrektur am Kursbaustein Test auf "Manuell durch Kursbetreuer:in oder -besitzer:in" oder enthält der Test Fragen, die eine Person korrigieren muss, korrigieren Betreuer:innen und Besitzer:innen des Kurses die Tests selbst. Sie arbeiten dazu im Kurs, im Kursbaustein Test, mit dem Korrekturwerkzeug. Bei "Manuell durch Korrektor:innen" zeigt der Kursbaustein keinen Button "Korrekturwerkzeug", die Korrektur läuft dann über die [Korrekturaufträge](#correction_by_correctors).

Ob das Korrekturwerkzeug die Namen der Teilnehmenden zeigt, legen Systemadministrator:innen in der System-Administration für die ganze OpenOlat-Instanz fest: `Administration > e-Assessment > Test > Segment "Korrektur"`, Feld "Korrekturwerkzeug" mit der Option "Anonym". Voreingestellt ist die anonyme Anzeige. Die Option "Anonym" im Korrektur-Workflow der Test-Lernressource wirkt hier nicht. Mehr dazu: [e-Assessment Administration: Test](../../manual_admin/administration/e-Assessment_Test.de.md#tab_correction)

Das Korrekturwerkzeug öffnen Sie im Kursbaustein:<br>
`Kurs > Kursbaustein Test > Segment "Teilnehmer:innen" > Button "Korrekturwerkzeug"`

![Kursbaustein Test in der Navigation des Kurses, Segment Teilnehmer:innen und Button Korrekturwerkzeug markiert](assets/assessing_tests_anonymously_correction_tool1_v2_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen im Kursbaustein Test · 2026.10.02" }

Alternativ gelangen Sie auch über das Bewertungswerkzeug zum Korrekturwerkzeug:<br>
`Kurs > Administration > Bewertungswerkzeug > Kursbaustein Test > Segment "Teilnehmer:innen" > Button "Korrekturwerkzeug"`

![Kursbaustein Test in der Navigation des Bewertungswerkzeugs, Segment Teilnehmer:innen und Button Korrekturwerkzeug markiert](assets/assessing_tests_anonymously_correction_tool2_v2_de.png){ class="shadow lightbox" title="Kursbaustein Test im Bewertungswerkzeug · 2026.10.02" }

Sind bereits Bewertungen abgeschlossen, öffnet der Button zuerst den Dialog "Abgeschlossene Bewertungen wieder öffnen". Mit "Bewertung wiederöffnen" öffnen Sie die abgeschlossenen Bewertungen für eine erneute Korrektur, mit "Korrektur nur sehen" sehen Sie die Korrektur, ohne etwas zu ändern.

Im Korrekturwerkzeug wählen Sie mit dem Umschalter, wie Sie korrigieren:

1. **Fragen**: Sie wählen eine bestimmte Frage und korrigieren diese Frage bei allen Teilnehmenden.
2. **Teilnehmer:innen**: Sie wählen eine Person und korrigieren nacheinander alle Fragen dieser Person, bevor Sie zur nächsten Person wechseln. Nach der Wahl zeigt OpenOlat zuerst die Liste der Fragen dieser Person.

![Umschalter Fragen und Teilnehmer:innen markiert, die Liste der Fragen zeigt bei der Freitextfrage eine offene Korrektur](assets/assessing_tests_anonymously_correction_tool_process1_v2_de.png){ class="shadow lightbox" title="Ansicht Fragen im Korrekturwerkzeug · 2026.10.02" }

In der geöffneten Frage wechseln Sie mit "Zurück" und der Auswahlliste der Fragen zwischen den Fragen. Mit "Zurück zur Übersicht" kehren Sie zur Liste zurück. Darunter vergeben Sie im Bewertungsformular die Punkte.

![Umschalter auf Teilnehmer:innen, darüber Zurück, Auswahlliste der Fragen und Zurück zur Übersicht markiert, darunter das Bewertungsformular der Frage](assets/assessing_tests_anonymously_correction_tool_process2_v2_de.png){ class="shadow lightbox" title="Einzelfrage im Korrekturwerkzeug · 2026.10.02" }

Ist die anonyme Anzeige eingeschaltet, sehen Sie im Korrekturwerkzeug keine Namen. Die Spalte "Teilnehmendenkennung" zeigt stattdessen eine Kennung aus sechs Buchstaben im Format ABC-DEF. OpenOlat vergibt die Kennung je Person und Kursbaustein, sie bleibt gleich. So erkennen Sie dieselbe Person über verschiedene Fragen hinweg wieder, ohne ihren Namen zu kennen.

![Spalte Teilnehmendenkennung mit vier Kennungen im Format ABC-DEF anstelle der Namen](assets/assessing_tests_anonymously_correction_tool_process3_v2_de.png){ class="shadow lightbox" title="Ansicht Teilnehmer:innen im Korrekturwerkzeug · 2026.10.02" }


!!! note "Hinweis"

    Informationen zur **kursübergreifenden** Korrektur finden Sie im [Coaching >](../../manual_user/area_modules/Coaching/index.de.md)


[zum Seitenanfang ^](#assessing_tests_anonymously)

---


## Korrektur durch Korrektor:innen {: #correction_by_correctors}

Sind Sie im Korrektur-Workflow eines Tests als Korrektor:in eingetragen, finden Sie die Tests, die Sie korrigieren sollen, als Korrekturaufträge im Coaching. Ist für den Test die Option "Anonym" gesetzt, korrigieren Sie, ohne die Namen der geprüften Personen zu sehen.

Ihre Aufträge öffnen Sie unter:<br>
`Coaching > Bewertungsaufträge > Segment "Korrekturaufträge"`

Mit "Korrigieren" öffnen Sie einen Auftrag. Bei der Option "Anonym" zeigen die Spalten "Anmeldename", "Vorname" und "Nachname" der geprüften Person einen Strich.

![Segment Korrekturaufträge und Link Korrigieren markiert, die Spalten Anmeldename, Vorname und Nachname zeigen nur einen Strich](assets/assessing_tests_anonymously_corrector_assignments_v1_de.png){ class="shadow lightbox" title="Segment Korrekturaufträge unter Bewertungsaufträge · 2026.10.02" }

Sind Sie ausschliesslich Korrektor:in, steht die Liste "Meine Zuweisungen" direkt unter dem Titel "Bewertungsaufträge".

Nach dem Klick auf "Korrigieren" zeigt OpenOlat die Fragen der geprüften Person. Statt ihres Namens nennt der Titel ihre Kennung im Format ABC-DEF, zum Beispiel `Teilnehmer:in: DCK-URY`. Mit Klick auf eine Frage öffnen Sie die Antwort und das Bewertungsformular. Mit "Als endgültiges Resultat speichern" schliessen Sie am Ende den ganzen Auftrag ab.

![Titel mit der Kennung DCK-URY, die Frage Gewaltenteilung und der Button Als endgültiges Resultat speichern markiert](assets/assessing_tests_anonymously_corrector_overview_v1_de.png){ class="shadow lightbox" title="Fragen eines Korrekturauftrags · 2026.10.02" }

In der Frage tragen Sie die "Punkte" ein und ergänzen bei Bedarf einen "Kommentar" oder ein "Bewertungsdokument". Mit "Speichern" bleiben Sie in der Frage, mit "Speichern und weiter" wechseln Sie zur nächsten Frage, mit "Speichern und zur Übersicht" kehren Sie zur Liste der Fragen zurück. "Speichern und weiter" erscheint nur, wenn eine weitere Frage folgt.

![Feld Punkte sowie die Buttons Speichern und Speichern und zur Übersicht markiert](assets/assessing_tests_anonymously_corrector_grading_v1_de.png){ class="shadow lightbox" title="Bewertungsformular einer Frage im Korrekturauftrag · 2026.10.02" }

Abgeschlossen ist der Auftrag erst in der Liste der Fragen: Mit "Als endgültiges Resultat speichern" und der Bestätigung im folgenden Dialog setzt OpenOlat den Korrekturauftrag auf erledigt.

Mehr zu den Korrekturaufträgen im Coaching: [Coaching - Bewertungsaufträge](../../manual_user/area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments)

[zum Seitenanfang ^](#assessing_tests_anonymously)

---


## Checkliste {: #checklist}

- [x] Wurde der Korrektur-Workflow in der Test-Lernressource aktiviert?
- [x] Wurde entschieden, ob die Teilnehmer:innen den Korrektor:innen namentlich bekannt sein sollen oder nicht?<br>
    `Test > Administration > Korrektur-Workflow > Segment "Konfiguration"`
- [x] Wurde ein Korrekturzeitraum festgelegt?<br>
    `Test > Administration > Korrektur-Workflow > Segment "Konfiguration"`
- [x] Wurden die verschiedenen Benachrichtigungen an die Korrektor:innen konfiguriert?<br>
    `Test > Administration > Korrektur-Workflow > Segment "Konfiguration"`
- [x] Wurden alle Korrektor:innen bestimmt und hinzugefügt?<br>
    `Test > Administration > Korrektur-Workflow > Segment "Korrektor:innen"`
- [x] Steht die Korrektur am Kursbaustein Test auf "Manuell durch Korrektor:innen"?<br>
    `Kurs > Administration > Kurseditor > Kursbaustein Test wählen > Tab "Test-Konfiguration" > Abschnitt "Korrektur"`

[zum Seitenanfang ^](#assessing_tests_anonymously)

---


## Weiterführende Informationen {: #further_information}

[Wie gehe ich vor, wenn ich einen Test erstelle? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.de.md)<br>
[Test: Korrektur-Workflow >](../../manual_user/learningresources/Test_correction_workflow.de.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.de.md)<br>
[Coaching - Übersicht >](../../manual_user/area_modules/Coaching/index.de.md)<br>
[Coaching - Bewertungsaufträge >](../../manual_user/area_modules/Coaching_Assessment_Orders.de.md)<br>
[Wie bewerte ich einen Test? >](../../manual_how-to/assessing_tests/assessing_tests.de.md)<br>
[Bewertungswerkzeug >](../../manual_user/learningresources/Assessment_tool_overview/index.de.md)

[zum Seitenanfang ^](#assessing_tests_anonymously)
