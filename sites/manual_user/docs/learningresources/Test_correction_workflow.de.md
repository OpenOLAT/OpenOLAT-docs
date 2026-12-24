# Test: Korrektur-Workflow [:octicons-tag-16:{ title="ab Release 15.0 (OO-4442)" }](https://track.frentix.com/issue/OO-4442) {: #correction-workflow}

Sollen bestimmte Personen einen Test korrigieren, auch über mehrere Kurse hinweg, schalten Sie in der Lernressource "Test" den Korrektur-Workflow ein: `Test > Administration > Korrektur-Workflow`. Danach fügen Sie Korrektor:innen hinzu, und OpenOlat verteilt die abgeschlossenen Tests als Korrekturaufträge an sie.

Über der Ansicht stehen drei Schaltflächen nebeneinander, die Segmente "Konfiguration", "Korrektor:innen" und "Korrekturaufträge". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

Den Eintrag "Korrektur-Workflow" sehen Besitzer:innen der Lernressource, Lernressourcenverwalter:innen und Administrator:innen. Die übrigen Einträge des Menüs beschreibt die Seite [Test: Administration](Test_administration/index.de.md).

Der Korrektur-Workflow regelt die manuelle Korrektur eines Tests: wer korrigiert, ob anonym korrigiert wird und in welchem Zeitraum. Die Korrektor:innen vergeben die Punkte, daraus entsteht die Bewertung. Was Bewertung, Korrektur und Einstufung unterscheidet, steht unter [Bewertung, Korrektur und Einstufung](../area_modules/Coaching_Assessment_Orders.de.md#assessment_terms).

[Zum Seitenanfang ^](#correction-workflow)

---


## Konfiguration {: #tab_configuration}

Hier schalten Sie den Korrektur-Workflow mit dem Kontrollkästchen "Ein" bei "Korrektur-Workflow" ein und legen fest, wie korrigiert wird. Unter "Identität der Prüflinge" wählen Sie, ob die Korrektor:innen die Namen der Prüflinge sehen oder anonym korrigieren. Der "Korrekturzeitraum" gibt an, wie viele Arbeitstage eine Korrektor:in für einen Auftrag hat.

OpenOlat benachrichtigt die Korrektor:innen per E-Mail, wenn sie einen neuen Auftrag erhalten: sofort nach Testabschluss oder einmal pro Tag nachts. Den Text der E-Mail schreiben Sie selbst, oder Sie übernehmen mit "Vorlage Sprache wählen" eine Vorlage. Ist ein Auftrag noch offen, verschickt OpenOlat bis zu zwei Erinnerungen. Nach wie vielen Arbeitstagen sie kommen, bestimmen Sie unter "1. Erinnerung nach" und "2. Erinnerung nach".

[Zum Seitenanfang ^](#correction-workflow)

---


## Korrektor:innen {: #tab_correctors}

Hier fügen Sie mit "Korrektor:in hinzufügen" die Personen hinzu, die den Test korrigieren sollen. Die Rolle "Benutzer:in" in OpenOlat genügt dafür.

![Button "Korrektor:in hinzufügen" markiert, darüber die Segmente "Konfiguration", "Korrektor:innen" und "Korrekturaufträge"](assets/grading_workflow_tab_correctors_v1_de.png){ class="shadow lightbox" title="Segment Korrektor:innen im Menü Korrektur-Workflow" }

Im Zeilenmenü einer Korrektor:in stehen weitere Aktionen bereit: "Zuweisungen anzeigen", "Korrektor:in kontaktieren", "Report herunterladen", "Deaktivieren" beziehungsweise "Aktivieren", "Abwesenheit erfassen" und "Entfernen".

Die eingetragenen Korrektor:innen finden ihre Aufträge unter `Coaching > Bewertungsaufträge` im Segment [Korrekturaufträge](../area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments). Dafür braucht es zwei weitere Schritte: Am Kursbaustein Test steht die Korrektur auf "Manuell durch Korrektor:innen" (siehe [Test einrichten](Course_Element_Test/Test_Setup.de.md#section_correction)), und eine teilnehmende Person schliesst den Test ab. Erst damit ist der Auftrag erstellt.

Sind zu diesem Zeitpunkt alle Korrektor:innen deaktiviert oder abwesend, trägt der Auftrag den Status "Nicht zugeordnet" und wartet in der [Auftragsverwaltung](../area_modules/Coaching_Order_Management.de.md). Dort weisen ihn Lernressourcenverwalter:innen einer Person zu, und er erscheint in deren Liste.

[Zum Seitenanfang ^](#correction-workflow)

---


## Korrekturaufträge {: #tab_assignments}

Hier sehen Sie, wie weit die Korrektur des Tests ist: Die Liste zeigt die Korrekturaufträge aller Korrektor:innen. Zuerst zeigt sie die offenen und die nicht zugewiesenen Aufträge. Mit den Feldern über der Liste, zum Beispiel "Status", "Kurs" oder "Korrekturzeitraum", suchen Sie andere Aufträge, etwa mit dem Status "Erledigt" die abgeschlossenen.

[Zum Seitenanfang ^](#correction-workflow)

---


## Report / Excel-Export [:octicons-tag-16:{ title="ab Release 21.0 (OO-9569)" }](https://track.frentix.com/issue/OO-9569) {: #report_export}

Besitzer:innen der Test-Lernressource, Lernressourcenverwalter:innen und Administrator:innen laden den Report herunter, entweder hier oder kursübergreifend unter `Coaching > Auftragsverwaltung`.

Im Segment "Korrektor:innen" öffnen Sie im Zeilenmenü einer Korrektor:in den Eintrag "Report herunterladen". OpenOlat erzeugt daraus eine Excel-Datei mit dem Stand der Korrekturaufträge dieser Korrektor:in. Vor dem Download legen Sie den Umfang fest:

* Der Schalter "Nur erledigte Aufträge" ist eingeschaltet und beschränkt den Report auf abgeschlossene Korrekturaufträge. Schalten Sie ihn aus, umfasst der Report alle Korrekturaufträge aus der ganzen Zeit.
* Solange der Schalter eingeschaltet ist, grenzen Sie den Zeitraum über die "Vordefinierten Zeiträume" "Letzter Monat" und "Letztes Jahr" oder über das Pflichtfeld "Erledigt am" ein. Beide Datumsfelder müssen gefüllt sein.

Klicken Sie danach auf "Export".

![Schalter "Nur erledigte Aufträge" eingeschaltet, die Buttons "Letzter Monat" und "Letztes Jahr" und das Pflichtfeld "Erledigt am" mit zwei Datumsfeldern](assets/grading_report_export_dialog_v1_de.png){ class="shadow lightbox" title="Dialog zum Herunterladen des Reports" }

Im Segment "Korrekturaufträge" erzeugt der Button "Bericht" denselben Report über die dort angezeigten Korrekturaufträge.

Der Report weist zu jedem Korrekturauftrag den Status ("Nicht zugeordnet", "Zugeteilt", "Erledigt"), das "Fälligkeitsdatum", das Datum "Erledigt am" sowie die Kennzeichnung "Frist abgelaufen" aus.

Die Korrekturzeit steht in zwei Spalten: "Korrektur (Minuten)" ist die Zeit, die in den Metadaten der Fragen vorgesehen ist, "Korrektur (echte Minuten)" die Zeit, die OpenOlat beim Korrigieren erfasst hat.

Die Excel-Datei enthält drei Worksheets:

* "Korrektoren": je Korrektor:in die Zahl der Aufträge und die Korrekturzeit
* "Assignments": je Korrekturauftrag den Stand, die Daten, die Punkte und die Korrekturzeit
* "Archive": Korrekturaufträge, deren Prüfling, Korrektor:in oder Test-Lernressource inzwischen gelöscht ist. Korrekturzeit und "Erledigt am" bleiben so für die Abrechnung erhalten. [:octicons-tag-16:{ title="ab Release 21.0 (OO-6914)" }](https://track.frentix.com/issue/OO-6914)

![Spalten "Kurs", "Kennzeichen", "Korrektur (Minuten)", "Korrektur (echte Minuten)" und "Erledigt am", davor Name und Anmeldename von Korrektor:in und Prüfling](assets/grading_report_archive_v1_de.png){ class="shadow lightbox" title="Worksheet Archive der Excel-Datei" }

!!! note "Coaching"
    Weitere Informationen zur kursübergreifenden Korrektur.<br>
    [Coaching - Übersicht](../area_modules/Coaching/index.de.md)

[Zum Seitenanfang ^](#correction-workflow)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Test: Administration >](Test_administration/index.de.md)<br>
[Coaching - Bewertungsaufträge >](../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Test einrichten >](Course_Element_Test/Test_Setup.de.md)<br>
[Coaching - Auftragsverwaltung >](../area_modules/Coaching_Order_Management.de.md)<br>
[Coaching - Übersicht >](../area_modules/Coaching/index.de.md)

**Weiterführend**<br>
[Wie bewerte ich einen Test? >](../../manual_how-to/assessing_tests/assessing_tests.de.md)<br>
[Wie macht man in OpenOlat eine anonyme Test-Korrektur? >](../../manual_how-to/assessing_tests_anonymously/assessing_tests_anonymously.de.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.de.md)

[Zum Seitenanfang ^](#correction-workflow)
