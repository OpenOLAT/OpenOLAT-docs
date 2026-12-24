# e-Assessment Administration: Test {: #test}

Hier legen Systemadministrator:innen die Vorgaben fest, die für alle Tests gelten: die signierte Testquittung, die anonyme Korrektur, die Freigabe der Bewertung, den Korrektur-Workflow und die zusätzliche Seite beim Prüfungsexport. Die Einstellungen liegen in der System-Administration unter `Administration > e-Assessment > Test`.

Über der Ansicht stehen vier Schaltflächen nebeneinander, die Segmente "QTI", "Korrektur", "Korrektur-Workflow" und "Prüfungsexport". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## QTI [:octicons-tag-16:{ title="ab Release 11.3 (OO-2535)" }](https://track.frentix.com/issue/OO-2535) {: #tab_QTI}

Die Testquittung bestätigt Teilnehmer:innen, dass sie den Test zum angegebenen Zeitpunkt absolviert haben. In diesem Segment schalten Sie mit "Testquittung der Testergebnisse" die digital signierte Testquittung ein. Für die Signatur laden Sie unter "Zertifikat" ein Zertifikat im Format .pfx mit privatem Schlüssel hoch und geben im Feld "Zertifikatspasswort" das zugehörige Passwort ein. QTI (Question and Test Interoperability) ist der Standard, in dem OpenOlat Tests speichert.

Die Testquittung ist eine XML-Datei. Teilnehmer:innen laden sie nach dem Test im Kursbaustein herunter oder erhalten sie per Mail, wenn der Test das vorsieht. Mit "Testquittung validieren" laden Sie eine solche Datei hoch, und OpenOlat prüft, ob die Testquittung gültig ist.

![Testquittung der Testergebnisse angehakt, darunter die Felder Zertifikat und Zertifikatspasswort markiert: Hier schalten Sie die signierte Testquittung ein und hinterlegen das Zertifikat](assets/e-assessment_test_tab_QTI_v3_de.png){ class="shadow lightbox" title="Segment QTI auf der Seite Test · 2026.11.27" }

[Zum Seitenanfang ^](#test)

---

## Korrektur {: #tab_correction}

Mit "Anonym" unter "Korrekturwerkzeug" legen Systemadministrator:innen fest, dass das Korrekturwerkzeug die Namen der Teilnehmer:innen ausblendet.

Unter "Freigabe Bewertung" legen sie ausserdem fest, ob eine Bewertung nach der manuellen Korrektur freigegeben ist und Teilnehmer:innen sie einsehen können: "Nicht freigegeben" oder "Freigegeben". Diese Einstellung ist die Vorgabe für den Kursbaustein Test; im Kursbaustein lässt sie sich unter "Freigabe Bewertung" für den einzelnen Test ändern.

![Korrekturwerkzeug mit Anonym und Freigabe Bewertung mit Nicht freigegeben und Freigegeben markiert: Hier legen Sie die anonyme Korrektur und die Freigabe der Bewertung fest](assets/e-assessment_test_tab_correction_v2_de.png){ class="shadow lightbox" title="Segment Korrektur auf der Seite Test · 2026.11.18" }


[Zum Seitenanfang ^](#test)

---

## Korrektur-Workflow {: #tab_correction-workflow}

Mit dem Korrektur-Workflow erhalten festgelegte Korrektor:innen persönliche Korrekturaufträge für Tests. Das können auch Personen mit einem OpenOlat-Konto sein, die nicht Mitglied des Kurses sind. Sie schalten ihn mit dem Häkchen bei "Korrektur-Workflow einschalten" ein.

Steht die Korrektur eines Tests auf "Manuell durch Korrektor:innen", korrigieren Betreuer:innen ihn nicht mehr über das Bewertungswerkzeug im Kurs. Wie Sie den Korrektur-Workflow für einen Test einrichten, beschreibt [Test: Korrektur-Workflow](../../manual_user/learningresources/Test_correction_workflow.de.md).

Der Korrektur-Workflow informiert die Beteiligten per E-Mail. Korrektor:innen erhalten eine Nachricht bei ihrer Ernennung und bei jeder neuen Zuweisung, dazu zwei Erinnerungen. Teilnehmer:innen erhalten eine Nachricht, sobald ihre Resultate sichtbar sind. Unter "E-Mail-Vorlagen" formulieren Sie diese Mails vor, mit "Übersetzen" auch in weiteren Sprachen.

Unter "Sichtbarkeit Korrektur echte Minuten" legen Sie fest, welche Rollen die tatsächlich aufgewendete Korrekturzeit sehen. Zur Wahl stehen Administrator:in, Lernressourcenverwalter:in, Autor:in und Korrektor:in.


![Korrektur-Workflow einschalten, Sichtbarkeit Korrektur echte Minuten und die E-Mail-Vorlagen markiert: Hier schalten Sie den Workflow ein und passen die Mails an](assets/e-assessment_test_tab_correction_workflow_v2_de.png){ class="shadow lightbox" title="Segment Korrektur-Workflow auf der Seite Test · 2026.11.18" }


[Zum Seitenanfang ^](#test)

---

## Prüfungsexport [:octicons-tag-16:{ title="ab Release 16.1 (OO-5648)" }](https://track.frentix.com/issue/OO-5648) {: #tab_tests_export}

Exportieren Autor:innen einen Test als handschriftliche Prüfung, lässt sich eine zusätzliche Seite anhängen. Den Text dieser Seite legen Sie hier unter "Zusätzliche Seite" mit "Bearbeiten" fest. Wie Autor:innen einen Test als handschriftliche Prüfung exportieren, beschreibt [Test: Handschriftliche Prüfungen generieren](../../manual_user/learningresources/Test_handwritten_exams.de.md).

![Zusätzliche Seite mit dem Button Bearbeiten markiert: Hier legen Sie den Text der angehängten Seite fest](assets/e-assessment_test_tab_tests_export_v2_de.png){ class="shadow lightbox" title="Segment Prüfungsexport auf der Seite Test · 2026.11.18" }


[Zum Seitenanfang ^](#test)

---

## Weiterführende Informationen {: #further_information}

[Test: Korrektur-Workflow >](../../manual_user/learningresources/Test_correction_workflow.de.md)<br>
[Test: Handschriftliche Prüfungen generieren >](../../manual_user/learningresources/Test_handwritten_exams.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../../manual_user/learningresources/Assessment_tool_overview/index.de.md)<br>
[Coaching - Übersicht >](../../manual_user/area_modules/Coaching/index.de.md)<br>
[Test: Einstellungen >](../../manual_user/learningresources/Test_settings.de.md)

[Zum Seitenanfang ^](#test)
