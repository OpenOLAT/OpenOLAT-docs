# Coaching - Bewertungsaufträge {: #assessment_orders}

Hier sehen Sie, welche Arbeiten Sie noch bewerten, mit einer Note versehen oder freigeben müssen. Sie öffnen die Liste unter `Coaching > Bewertungsaufträge`.

![Der Button Bewertungsaufträge in der Gruppe Steuerung der Einstiegsseite Coaching führt zu den offenen Bewertungen, Einstufungen und Korrekturaufträgen](assets/coaching_assessment_orders1_v2_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

Den Weg dorthin zeigt das Video [Coaching: Navigation und Weg zu den Bewertungen](../../manual_how-to/video_guides/video_guides.de.md#coaching_navigation).

Als Kursbesitzer:in sehen Sie die Bewertungen aller Teilnehmenden des Kurses, als Betreuer:in jene der Personen, die Sie betreuen.

Den Button "Bewertungsaufträge" sehen Besitzer:innen und Betreuer:innen eines Kurses oder einer anderen Lernressource sowie Korrektor:innen eines Tests. Die genauen Bedingungen aller Buttons zeigt der Abschnitt [Wer sieht welchen Button?](Coaching/Who_Sees_What.de.md#visibility).

Im Tab "Offene Bewertungen" steht je Zeile eine Arbeit, die auf eine Bewertung wartet. Mit "Bewerten" öffnen Sie das Bewertungsformular.

![Je offene Bewertung Nachname, Vorname, Betreuer:in, Kursname, Baustein, Letzte Benutzer:in Aktualisierung und der Link Bewerten](assets/coaching_assessment_orders_open_assessments_v2_de.png){ class="shadow lightbox" title="Tab Offene Bewertungen unter Bewertungsaufträge · 2026.12.09" }

---

### Bewertung, Korrektur und Einstufung {: #assessment_terms}

Auf dieser Seite kommen drei Begriffe vor. Sie bezeichnen verschiedene Dinge:

* **Bewertung**: das Resultat einer Person an einem bewertbaren Kursbaustein, also Status, Punkte, "Bestanden" und gegebenenfalls die Note. Auch ein Test hat eine Bewertung. Sie bearbeiten sie im [Bewertungsformular](../learningresources/The_assessment_form.de.md) oder im [Bewertungswerkzeug](../learningresources/Assessment_tool_overview/index.de.md) des Kurses.
* **Korrektur**: das Durchsehen einer Abgabe von Hand, wo OpenOlat nicht selbst auswertet, etwa bei Freitextfragen in einem Test. Die Korrektur ist ein Schritt auf dem Weg zur Bewertung: In einem Test vergibt die korrigierende Person die Punkte, daraus entsteht die Bewertung. Betreuende korrigieren einen Test im [Korrekturwerkzeug](../learningresources/Assessing_tests.de.md), Korrektor:innen über "Korrigieren" in ihrem Korrekturauftrag.
* **Einstufung/Noten**: die Umrechnung der Punkte in eine Note nach einer Bewertungsskala. Ohne Einstufung besteht die Bewertung aus Punkten und gegebenenfalls "Bestanden". Mit [Einstufung/Noten](../learningresources/Assessment_translate_points_in_grades.de.md) kommt die Note dazu, und das Bewertungssystem bestimmt, ob die Punktzahl als bestanden gilt.

[Zum Seitenanfang ^](#assessment_orders)

---

### Bewertungsaufträge erstellen {: #create_assessment_orders}

Bewertungsaufträge erstellen Kursbesitzer:innen am Kursbaustein: Sie stellen ihn auf manuelle Bewertung. Sobald danach eine teilnehmende Person ihre Arbeit abschliesst, legt OpenOlat den Bewertungsauftrag an und zeigt ihn im passenden Tab. Betreuende und Korrektor:innen bearbeiten die offenen Aufträge aus allen ihren Kursen unter `Coaching > Bewertungsaufträge`.

Wer einen Auftrag bearbeitet, richtet diesen in der Regel nicht ein. Betreuende ohne Besitzrecht erreichen den Kurseditor nur, wenn ihnen im [Bereich "Rechte" der Mitgliederverwaltung](../learningresources/Members_management.de.md#section_rights) das Recht "Kurseditor" erteilt wurde. Den Korrektur-Workflow richten die Besitzer:innen des Tests ein, Korrektor:innen bearbeiten nur die Aufträge, die ihnen zugewiesen sind.

Die vier Tabs sind keine vier Arten von Aufträgen. Die ersten drei zeigen die Bewertung einer Person an verschiedenen Stellen ihres Ablaufs: zu bewerten, Note zuzuweisen, freizugeben. Der vierte Tab zeigt die Korrekturaufträge: Testabgaben, die eine im Korrektur-Workflow eingetragene Korrektor:in korrigiert. Den Korrektur-Workflow gibt es nur für Tests. Andere Kursbausteine, etwa eine Aufgabe, erzeugen deshalb keine Korrekturaufträge.

Die Tabs "Offene Bewertungen", "Offene Einstufungen/Noten" und "Freizugebende Bewertungen" sehen Kursbesitzer:innen für alle Teilnehmenden des Kurses, Betreuende für die Personen, die sie betreuen. Den Tab "Korrekturaufträge" sehen die Personen, die im Korrektur-Workflow als Korrektor:in eingetragen sind.

![Vier Einstellungen führen zu den vier Tabs, dazu zwei weitere Wege zu einem Auftrag](assets/coaching_assessment_orders_create_v1_de.svg){ class="shadow lightbox" title="Woher die Bewertungsaufträge kommen" }

Die Seiten, auf denen Besitzer:innen die jeweilige Einstellung setzen:

* **Offene Bewertungen**: [Test einrichten](../learningresources/Course_Element_Test/Test_Setup.de.md#section_correction), [Kursbaustein Aufgabe](../learningresources/Course_Element_Task/index.de.md), [Kursbaustein Bewertung](../learningresources/Course_Element_Assessment.de.md)
* **Offene Einstufungen/Noten**: [Einstufung/Noten](../learningresources/Assessment_translate_points_in_grades.de.md)
* **Freizugebende Bewertungen**: [Test einrichten](../learningresources/Course_Element_Test/Test_Setup.de.md#section_correction), [Kurseinstellungen, Abschnitt Berechtigungen](../learningresources/Course_Settings_Assessment/index.de.md#section_assessment_rights)
* **Korrekturaufträge**: [Test: Korrektur-Workflow](../learningresources/Test_correction_workflow.de.md)

Der Kursbaustein muss dafür bewertbar und auf manuelle Bewertung gestellt sein, Punkte oder "Bestanden" werden also am Kursbaustein gesetzt. Steht die Korrektur eines Tests auf "Automatisch", wertet OpenOlat den Test selbst aus und gibt das Resultat sofort frei; das Gleiche gilt für die Zuweisung "Automatisch bei Punktänderungen" bei Einstufung und Noten.

Zwei weitere Wege führen zu einem Bewertungsauftrag:

* **Bewertung wieder eröffnen**: Mit der Schaltfläche "Bewertung wieder eröffnen" im [Bewertungsformular](../learningresources/The_assessment_form.de.md) geht der Status zurück auf "Korrigieren". Die Zeile steht danach erneut im Tab "Offene Bewertungen".
* **Zuweisung Betreuende/Teilnehmende**: Beim [Kursbaustein Aufgabe](../learningresources/Course_Element_Task/Task_Setup.de.md#coach_assignment_table) ordnen Kursbesitzer:innen jeder teilnehmenden Person eine betreuende Person zu. Diese wird benachrichtigt und findet ihre Aufträge über den Filter "Mir zugewiesen".

[Zum Seitenanfang ^](#assessment_orders)

---

### Tab Offene Bewertungen [:octicons-tag-16:{ title="ab Release 16.1 (OO-5851)" }](https://track.frentix.com/issue/OO-5851) {: #tab_open_assessments}

Hier haben Sie Zugriff auf alle Kursbausteine, die noch zu bewerten sind. Diese können entsprechend der Spalten sortiert und dann einzeln ausgewählt und bewertet werden. Mit Klick auf den Link "Bewerten" gelangt man in das entsprechende Bewertungsformular.

Je Zeile sehen Sie "Nachname", "Vorname", "Betreuer:in", "Kursname", "Baustein" und "Letzte Benutzer:in Aktualisierung", also den Zeitpunkt, zu dem die teilnehmende Person zuletzt selbst am Kursbaustein gearbeitet hat. Personen, die administrative Benutzerattribute sehen dürfen, sehen zusätzlich die Spalte "Anmeldename".

Eine Zeile erscheint, sobald der Bewertungseintrag der teilnehmenden Person auf dem Status "Korrigieren" steht. Diesen Status erzeugen die manuelle Korrektur eines [Tests](../learningresources/Course_Element_Test/Test_Setup.de.md#section_correction), die Schritte "Feedback", "Korrektur", "Peer-Review" und "Bewertung" beim Kursbaustein [Aufgabe](../learningresources/Course_Element_Task/index.de.md) sowie der Schalter "Status Korrigieren setzen, wenn Zugriff gewährt" beim Kursbaustein [Bewertung](../learningresources/Course_Element_Assessment.de.md). Betreuende sehen diese Schritte in der Spalte "Schritt", wenn sie die Aufgabe im Kurs öffnen.

Über den Filter "Mir zugewiesen" schränken Sie die Liste auf die Aufträge ein, die Ihnen persönlich zugewiesen sind.

[Zum Seitenanfang ^](#assessment_orders)

---

### Tab Offene Einstufungen/Noten [:octicons-tag-16:{ title="ab Release 16.2 (OO-6009)" }](https://track.frentix.com/issue/OO-6009) {: #tab_open_classifications_scores}

Hier finden Sie alle Kursbausteine, die zwar schon bewertet wurden, bei denen aber die manuelle Zuordnung zu einer Notenskala bzw. einem Bewertungssystem noch nicht abgeschlossen wurde.

Eine Zeile erscheint, wenn am Kursbaustein "Bewertung mit Einstufung/Noten" eingeschaltet und die "Zuweisung" auf "Manuell" gestellt ist, die Punkte gesetzt sind und die Note noch aussteht. Kursbesitzer:innen setzen beides im Kurseditor am Kursbaustein, beim Test im Tab "Test-Konfiguration", sonst im Tab "Bewertung". Zusätzlich braucht es das Modul [Einstufung/Noten](../learningresources/Assessment_translate_points_in_grades.de.md) und eine hinterlegte Bewertungsskala.

Betreuende ohne Besitzrecht sehen die Zeile und weisen die Note zu, solange die Option "Einstufung/Noten zuweisen" eingeschaltet ist. Die Option ist standardmässig eingeschaltet. In Lernpfadkursen schalten Kursbesitzer:innen sie unter `Kurs > Administration > Einstellungen > Tab "Bewertung"` im [Abschnitt Berechtigungen](../learningresources/Course_Settings_Assessment/index.de.md#section_assessment_rights) aus oder ein. Herkömmliche Kurse haben diesen Abschnitt nicht, dort dürfen Betreuende immer zuweisen.

[Zum Seitenanfang ^](#assessment_orders)

---

### Tab Freizugebende Bewertungen {: #tab_assessments_to_be_released}

Hier finden Sie alle Bewertungen, die noch nicht für die Teilnehmer:innen sichtbar sind und noch freigegeben werden müssen.

In diesem Tab ist es auch möglich, alle Kursbausteine auszuwählen und alle auf einmal freizugeben.

Beim Test steuert das Feld "Freigabe Bewertung" im [Abschnitt Korrektur](../learningresources/Course_Element_Test/Test_Setup.de.md#section_correction), ob OpenOlat die Bewertung nach abgeschlossener Korrektur selbst freigibt. Bei den übrigen manuell bewerteten Kursbausteinen entscheidet die Kursoption "Bewertung freigeben". Dieselbe Option gibt Betreuenden ohne Besitzrecht den Zugriff auf diesen Tab. Sie ist standardmässig eingeschaltet. In Lernpfadkursen schalten Kursbesitzer:innen sie im [Abschnitt Berechtigungen](../learningresources/Course_Settings_Assessment/index.de.md#section_assessment_rights) aus oder ein, herkömmliche Kurse haben diesen Abschnitt nicht.

[Zum Seitenanfang ^](#assessment_orders)

---


### Tab Korrekturaufträge [:octicons-tag-16:{ title="ab Release 15.0 (OO-4442)" }](https://track.frentix.com/issue/OO-4442) {: #tab_grading_assignments}

Dieser Tab erscheint nur, wenn Sie als Korrektor:in für einen Test eingetragen wurden. Sie sehen eine Übersicht der Tests in den verschiedenen Kursen, die Sie noch manuell prüfen und korrigieren müssen. Je nach Einstellung in der Lernressource "Test" erfolgt die Bewertung anonym oder nicht.

Sind Sie weder Betreuer:in noch Besitzer:in einer Lernressource, fehlen die übrigen Tabs; die Überschrift "Meine Zuweisungen" mit Ihrer Liste steht dann direkt unter dem Titel "Bewertungsaufträge". Verwalten Sie den Korrektur-Workflow dagegen selbst, also als Besitzer:in einer Test-Lernressource mit Korrektur-Workflow, als Lernressourcenverwalter:in oder als Administrator:in, fehlt dieser Tab; Ihre Aufträge finden Sie dann unter `Coaching > Auftragsverwaltung` im Tab [Korrekturaufträge](Coaching_Order_Management.de.md#tab_grading_assignments).

![Filter für Taxonomie, Kurs, Test, Korrektor:in, Status, Korrekturzeitraum, Punkte und Bestanden, darunter die Liste mit Frist, Kurs, Kursbaustein und dem Link Korrigieren](assets/coaching_assessment_orders_grading_assignments_v1_de.png){ class="shadow lightbox" title="Tab Korrekturaufträge unter Bewertungsaufträge" }

Im Beispiel ist die Korrektur anonym eingestellt. Deshalb zeigen die Spalten "Vorname" und "Nachname" nur einen Strich. Die Einstellung dazu treffen die Besitzer:innen des Tests in der Lernressource unter `Test > Administration > Korrektur-Workflow > Tab "Konfiguration"`.

Über den Link "Korrigieren" gelangen Sie direkt zum zu korrigierenden Test und nehmen dort manuelle Bewertungen vor. Die Punkte automatisch korrigierter Fragen können Sie anpassen. Hinterlassen Sie dazu einen Kommentar.

Sie arbeiten dabei in derselben Oberfläche wie das Korrekturwerkzeug des Kurses. Status einer Frage, Registerkarten, Spalten und die Aktion "Punkte anpassen" funktionieren gleich und sind auf der Seite [Tests bewerten](../learningresources/Assessing_tests.de.md#adjust_score) beschrieben. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9599)" }](https://track.frentix.com/issue/OO-9599)

### Wer einen Korrekturauftrag einrichtet {: #create_grading_assignment}

Ein Korrekturauftrag entsteht in fünf Schritten. Drei Rollen richten ihn ein, die Abgabe einer teilnehmenden Person löst ihn aus. Er erreicht die Korrektor:in, sobald alle fünf Schritte erfolgt sind.

![Fünf Schritte vom Modul bis zum Korrekturauftrag, dazu die Zuweisung in der Auftragsverwaltung](assets/coaching_assessment_orders_grading_chain_v2_de.svg){ class="shadow lightbox" title="Wer einen Korrekturauftrag einrichtet · 2026.11.05" }

1. Systemadministrator:innen schalten in der System-Administration den Korrektur-Workflow ein: `Administration > e-Assessment > Test`.
2. Besitzer:innen des Tests schalten in der Lernressource Test den Korrektur-Workflow ein: `Test > Administration > Korrektur-Workflow > Tab "Konfiguration"`.
3. Besitzer:innen des Tests tragen im Tab "Korrektor:innen" die korrigierenden Personen ein. Deren Rolle in OpenOlat spielt dabei keine Rolle.
4. Kursbesitzer:innen stellen am Kursbaustein Test die Korrektur auf "Manuell durch Korrektor:innen". Diese Option steht zur Auswahl, sobald Schritt 2 gesetzt ist. Mehr dazu auf der Seite [Test einrichten](../learningresources/Course_Element_Test/Test_Setup.de.md#section_correction).
5. Eine teilnehmende Person schliesst den Test ab.

Ist beim Abschluss keine Korrektor:in verfügbar, trägt der Auftrag den Status "Nicht zugeordnet" und wartet in der [Auftragsverwaltung](Coaching_Order_Management.de.md). Dort weisen ihn Besitzer:innen des Tests, Lernressourcenverwalter:innen oder Administrator:innen einer Person zu. Der Auftrag erscheint danach in der Liste dieser Person.

Bei Freitextfragen laden Sie die Antwort einer Person über den Button "Als PDF herunterladen" oben rechts als PDF herunter. Das PDF enthält im Kopfbereich Angaben zu Kurs, Kursbaustein und Test. Bei anonymer Korrektur erscheint anstelle der persönlichen Angaben die "Teilnehmendenkennung". Alle Antworten einer Frage auf einmal laden Sie im [Korrekturwerkzeug des Kurses](../learningresources/Assessing_tests.de.md) herunter.

!!! tip "Voraussetzung"

    Der Download setzt voraus, dass in der System-Administration der [PDF-Dienst](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#pdf_generator) eingeschaltet ist.

Die Verwaltung aller Korrektor:innen und ihrer Aufträge liegt dagegen in der [Auftragsverwaltung](Coaching_Order_Management.de.md).

[Zum Seitenanfang ^](#assessment_orders)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Wer sieht was? >](Coaching/Who_Sees_What.de.md)<br>
[Kurzanleitungen im Videoformat >](../../manual_how-to/video_guides/video_guides.de.md)<br>
[Das Bewertungsformular >](../../manual_user/learningresources/The_assessment_form.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../learningresources/Assessment_tool_overview/index.de.md)<br>
[Tests bewerten >](../../manual_user/learningresources/Assessing_tests.de.md)<br>
[Einstufung/Noten >](../../manual_user/learningresources/Assessment_translate_points_in_grades.de.md)<br>
[Test einrichten >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.de.md)<br>
[Kursbaustein "Aufgabe" >](../../manual_user/learningresources/Course_Element_Task/index.de.md)<br>
[Kursbaustein "Bewertung" >](../../manual_user/learningresources/Course_Element_Assessment.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../learningresources/Course_Settings_Assessment/index.de.md)<br>
[Test: Korrektur-Workflow >](../../manual_user/learningresources/Test_correction_workflow.de.md)<br>
[Coaching: Auftragsverwaltung >](../../manual_user/area_modules/Coaching_Order_Management.de.md)<br>
[Externe Werkzeuge: Übersicht >](../../manual_admin/administration/External_Tools_-_Administration/index.de.md)

**Weiterführend**<br>
[Coaching: Personen >](Coaching_People/index.de.md)<br>
[Coaching: Kurse >](../../manual_user/area_modules/Coaching_Courses.de.md)<br>
[Coaching: Bildungsprodukte >](../../manual_user/area_modules/Coaching_Educational_Products.de.md)<br>
[Coaching: Termine / Absenzen >](../../manual_user/area_modules/Coaching_Events_Absences.de.md)<br>
[Coaching: Reports >](../../manual_user/area_modules/Coaching_Reports/index.de.md)<br>
[Coaching: Gruppen >](../../manual_user/area_modules/Coaching_Groups.de.md)<br>
[Rollen >](../basic_concepts/Roles/index.de.md)

[Zum Seitenanfang ^](#assessment_orders)
