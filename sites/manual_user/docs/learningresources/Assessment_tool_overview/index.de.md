# Bewertungswerkzeug - Übersicht {: #assessment_tool_overview}

Das Bewertungswerkzeug ist die zentrale Stelle für die Bewertungen eines Kurses. Kursbesitzer:innen, Betreuende und Mitglieder mit dem Recht ["Bewertungs-Werkzeug"](../Members_management.de.md#right_assessment_tool) sehen hier alle bewertbaren Kursbausteine des Kurses und bewerten die Teilnehmenden.

Sie öffnen das Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug`. Zuerst erscheint die Übersicht: Sie zeigt, wie der Kurs steht und welche Bewertungen und Aktionen anstehen. So sehen Sie schnell, was zu tun ist. Von der Übersicht aus gelangen Sie zu den Bewertungen der einzelnen Kursbausteine und Personen.

![Startseite des Bewertungswerkzeugs, die auf einen Blick zeigt, wie der Kurs steht, welche Prüfung ansteht und was noch zu bewerten oder freizugeben ist](../assets/assessment_tool_overview_v1_de.png){ class="shadow lightbox" title="Übersicht des Bewertungswerkzeugs · 2026.11.27" }

Oben rechts stehen hinter "Teilnehmer:innen:" Schalter für die Personen, die die Übersicht zählt. Zu Beginn ist nur der Schalter "Mitglied" eingeschaltet: Die Übersicht zählt die Mitglieder des Kurses. Kursbesitzer:innen, Lernressourcenverwalter:innen und Administrator:innen schalten mit "Nichtmitglied" die Personen dazu, die im Kurs Bewertungsdaten haben, aber nicht oder nicht mehr Mitglied sind, etwa ehemalige Teilnehmende. Gibt es im Kurs Einträge aus der [Teilnehmer:innenansicht](../General_Information/index.de.md#role_change), erscheint zusätzlich der Schalter "Aus Teilnehmer:innenansicht". Betreuer:innen zählen damit nur die Einträge, die sie selbst in der Teilnehmer:innenansicht erzeugt haben.

Hat der Kurs keinen bewertbaren Kursbaustein, steht unter dem Titel der Hinweis "Es können keine Bewertungen vorgenommen werden, da in diesem Kurs keine bewertbaren Kursbausteine verwendet werden." Fügen Sie dann im Kurseditor einen bewertbaren Kursbaustein hinzu, zum Beispiel einen Kursbaustein "Test" oder "Bewertung".

Die folgenden Abschnitte beschreiben zuerst die Bereiche der Übersicht, danach die weiteren Einträge im Menü links und die Buttons oben rechts.

## Steckbrief

Name | Bewertungswerkzeug
---------|----------
Verfügbar seit | Release 7.1 oder früher

## "Übersicht" des Bewertungswerkzeugs

Die Übersicht zeigt links die Zahlen zum Kurs, rechts, was zu tun ist, und unten die Benachrichtigungen. Links stehen die Bereiche "Teilnehmer:innen" und "Prüfungseinsichten", rechts von oben nach unten "Prüfungsmodus", "Zugewiesene Bewertungen", "Offene Bewertungen", "Freizugebende Bewertungen" und "Zu übernehmende Bewertungen". Welche Bereiche erscheinen, hängt vom Kurs und von Ihrer Rolle ab. Die folgenden Abschnitte beschreiben die Bereiche in dieser Reihenfolge und nennen bei jedem, wann er erscheint.

Stehen Bewertungen an, zeigen die vier Bereiche, deren Titel auf "Bewertungen" endet, oben einen Link mit der Anzahl und darunter eine Tabelle mit Baustein und Teilnehmer:innen. Der Link öffnet die passende Liste unter [Aufträge](#orders), die Sie auch direkt über den Menüeintrag "Aufträge" links erreichen. In der Tabelle öffnet ein Kursbaustein die Liste seiner Teilnehmenden, ein Name die Bewertung dieser Person. Bei mehreren Personen steht statt eines Namens ihre Anzahl, dann wählen Sie die Person aus einer Liste.

Mit dem Pfeil unten im Bereich ("Weniger anzeigen") klappen Sie die Tabellen der Bereiche "Teilnehmer:innen" und "Prüfungseinsichten" ein, der obere Teil mit den Zahlen bleibt stehen. Ein weiterer Klick ("Mehr anzeigen") klappt sie wieder auf. OpenOlat merkt sich für jeden Kurs, wie Sie die Bereiche eingestellt haben.

### "Teilnehmer:innen"

Dieser Bereich zeigt, wie viele Teilnehmende, Gruppen und Curriculumelemente der Kurs hat. Ihn gibt es in jedem Kurs.

Ist für den ganzen Kurs ein [Bestehen](../Course_Settings_Assessment/index.de.md#evaluation_passed_failed) konfiguriert, zeigt der Bereich, wie viele Personen den Kurs "Bestanden" und "Nicht bestanden" haben und bei wie vielen "Keine Angabe" vorliegt. Ist kein Bestehen konfiguriert, zeigt der Bereich in einem Lernpfadkurs stattdessen, bei wie vielen Personen die Bewertung abgeschlossen ist ("Bewertet") und bei wie vielen nicht ("Ausstehend"). In einem herkömmlichen Kurs ohne Bestehen entfällt diese Angabe. Sind im Kurs Punkte aktiviert, sehen Sie auch die Verteilung der Punkte.

Die Tabelle darunter zählt die "Mitglieder", und je nach Schalter oben auch die "Nichtmitglieder" und die Personen "aus Teilnehmer:innenansicht". Die Spalte "Besucht" zeigt, wie viele davon den Kurs schon geöffnet haben. Hat der Kurs Gruppen oder Curriculumelemente, folgt je eine Tabelle mit dem Stand jeder Gruppe und jedes Elements. Ein Klick auf eine Zahl oder einen Namen öffnet die Liste der betreffenden Personen.

![Bereich Teilnehmer:innen der Übersicht: wie viele Teilnehmende und Gruppen der Kurs hat, wie viele bestanden haben, wie sich die Punkte verteilen und wie jede Gruppe steht](../assets/assessment_tool_overview_participants_v1_de.png){ class="shadow lightbox" title="Bereich Teilnehmer:innen in der Übersicht des Bewertungswerkzeugs · 2026.12.02" }

### "Prüfungseinsichten" {: #overview_inspections}

In diesem Bereich sehen Sie, wer gerade eine [Prüfungseinsicht](../Assessment_inspection.de.md) hat, wer sie jetzt beginnen kann und wer eine geplante Einsicht hat. So behalten Sie die Einsichten des Kurses direkt in der Übersicht im Blick.

Oben steht für jeden Status mit mindestens einer Einsicht ein Link mit der Anzahl, in der Reihenfolge geplante, bereitstehende und laufende Einsichten. Ein Klick öffnet den Menüeintrag "Prüfungseinsicht" im Menü links mit den Einsichten dieses Status. Darunter folgt für jeden dieser Status eine Tabelle mit Baustein, Teilnehmer:in, Beginn und der vorgesehenen Dauer der Einsicht, in umgekehrter Reihenfolge:

* **Laufend:** Die Person hat ihre Einsicht begonnen. Die Spalte mit der Dauer heisst hier "Einsicht". Mit dem Symbol "Abbrechen" am Ende der Zeile brechen Sie die Einsicht ab.
* **Bereit:** Der Einsichtszeitraum hat begonnen, die Person kann die Einsicht jetzt starten, bis der Einsichtszeitraum endet. Die Spalte mit der Dauer heisst "Einsichtsdauer".
* **Geplant:** Der Einsichtszeitraum beginnt später. Die Spalte mit der Dauer heisst ebenfalls "Einsichtsdauer".

![Bereich Prüfungseinsichten: wer gerade eine Einsicht hat (Laufend), wer sie jetzt starten kann (Bereit) und wer eine geplante Einsicht hat (Geplant)](../assets/assessment_tool_overview_inspections_v2_de.png){ class="shadow lightbox" title="Bereich Prüfungseinsichten in der Übersicht des Bewertungswerkzeugs · 2026.12.18" }

Den Bereich gibt es, wenn Systemadministrator:innen die Prüfungseinsicht in der System-Administration unter `Administration > e-Assessment > Prüfungsverwaltung` eingeschaltet haben und der Kurs mindestens eine Konfiguration für die Prüfungseinsicht hat: `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungseinsicht"`. Steht keine Einsicht an, zeigt der aufgeklappte Bereich den Hinweis "Es sind keine Prüfungseinsichten vorhanden".

### "Prüfungsmodus"

Ist für den Kurs eine Prüfung im [Prüfungsmodus](../Assessment_mode.de.md) geplant oder läuft gerade eine Prüfung, zeigt das Bewertungswerkzeug sie in diesem Bereich an. Den Bereich gibt es, wenn der Kurs eine solche Prüfung hat und Systemadministrator:innen den Prüfungsmodus in der System-Administration eingeschaltet haben: `Administration > e-Assessment > Prüfungsverwaltung > Segment "Prüfungsverwaltung Konfiguration"`, Schalter "Prüfungsmodus einschalten". Eine beendete Prüfung bleibt mit dem Status "Beendet" im Bereich stehen, bis der Tag vorbei ist, auf den ihr geplantes Ende samt Nachlaufzeit fällt, auch wenn Sie das Bewertungswerkzeug schliessen und wieder öffnen. "Inaktiv seit" neben dem Status nennt dieses geplante Ende, nicht den Zeitpunkt, zu dem die Prüfung tatsächlich beendet wurde.

![Banner mit Status Laufend und Button "Prüfung beenden", darunter der Bereich Prüfungsmodus mit der Zeile "1 von maximal 6 Teilnehmer:innen nehmen aktuell an der Prüfung teil." und demselben Button](../assets/assessment_tool_overview_exam_running_v1_de.png){ class="shadow lightbox" title="Bereich Prüfungsmodus mit laufender Prüfung · 2026.12.02" }

Ab dem Prüfungstag oder ab der Vorlaufzeit zeigt bei der Prüfung eine Zeile, wie viele der Personen, für die die Prüfung gilt, schon in OpenOlat waren, zum Beispiel "1 von maximal 2 Teilnehmer:innen warten auf Prüfungsstart." Was die beiden Zahlen zählen und wann die Zeile erscheint, beschreibt der Abschnitt [Wie viele Teilnehmende schon in OpenOlat waren](../Assessment_mode.de.md#participant_count).

Hat die Prüfung einen manuellen Start, zeigt der Bereich ab dem Prüfungstag den Button "Prüfung starten" und nach dem Start den Button "Prüfung beenden". Betreuer:innen sehen diese Buttons nur mit dem Recht ["Bewertungs-Werkzeug"](../Members_management.de.md#right_assessment_tool) oder wenn sie im Termin der Prüfung als Dozent:innen ausgewählt sind. Wer die Buttons sieht, beschreibt der Abschnitt [Wer eine Prüfung manuell starten und beenden kann](../Assessment_mode.de.md#start_stop_rights).

![Bereich Prüfungsmodus mit einer geplanten Prüfung mit manuellem Start, der Zeile "1 von maximal 6 Teilnehmer:innen warten auf Prüfungsstart." und dem Button "Prüfung starten"](../assets/assessment_tool_overview_exam_start_v1_de.png){ class="shadow lightbox" title="Bereich Prüfungsmodus vor dem Start · 2026.12.02" }

### "Zugewiesene Bewertungen" [:octicons-tag-16:{ title="ab Release 17.2.1 (OO-6698)" }](https://track.frentix.com/issue/OO-6698) {: #overview_assigned_reviews}

Sind Ihnen in einer Aufgabe Teilnehmende persönlich zugewiesen, sehen Sie hier, wo bei diesen Personen eine Bewertung von Ihnen ansteht. Der Bereich zählt nur Bewertungen im Status "Korrigieren", also Bewertungen, die noch auf Sie warten, etwa nach einer Abgabe, und nur aus Aufgaben, in denen Ihnen die Person zugewiesen ist. Der Bereich "Offene Bewertungen" darunter zeigt dagegen alle offenen Bewertungen, die Sie im Bewertungswerkzeug sehen, auch die von Personen, die anderen Betreuenden zugewiesen sind. Der Link mit der Anzahl öffnet unter "Aufträge" das Segment "Offene Bewertungen" mit dem Filter "Mir zugewiesen".

Den Bereich gibt es, sobald im Kurs mindestens eine Aufgabe die Zuweisung von Betreuenden zu Teilnehmenden eingeschaltet hat. Die Zuweisung bietet nur der Kursbaustein "Aufgabe" an: `Kurs > Administration > Kurseditor > "Titel der Aufgabe" > Tab "Workflow"`, Abschnitt "Betreuung", Option "Zuweisung aktivieren". Wie Sie die Option einrichten und die Personen zuordnen, beschreibt die Seite [Aufgabe einrichten](../Course_Element_Task/Task_Setup.de.md#workflow_coaching). In der Aufgabe selbst zeigt "Mir zugewiesen" dieselben Personen, siehe [Aufgabe betreuen](../Course_Element_Task/Task_Coaching.de.md#coach_overview). Ist die Zuweisung eingeschaltet, erscheint der Bereich auch dann, wenn Ihnen nichts zugewiesen ist. Er zeigt dann einen Hinweis, dass keine zugewiesenen Bewertungen vorliegen.

![Rechte Spalte der Übersicht: Zugewiesene Bewertungen zeigt, was Ihnen persönlich zugewiesen ist; Zu übernehmende Bewertungen darunter zeigt, wo noch eine Note zu vergeben ist](../assets/assessment_tool_overview_reviews_v2_de.png){ class="shadow lightbox" title="Zugewiesene und zu übernehmende Bewertungen in der Übersicht · 2026.12.18" }

### "Offene Bewertungen"

Hier sehen Sie auf einen Blick, in welchen Kursbausteinen Bewertungen offen sind und für wen. Offen ist eine Bewertung im Status "Korrigieren", zum Beispiel nach der Abgabe einer Aufgabe. Je Kursbaustein steht der Name der Person oder, bei mehreren Personen, ihre Anzahl. Ein Klick auf den Namen öffnet die Bewertung.

![28 offene Bewertungen, je Kursbaustein mit dem Namen der Person oder der Anzahl Teilnehmer:innen](../assets/offene_Bewertungen.jpg){ class="shadow lightbox" title="Bereich Offene Bewertungen" }

Die Übersicht zeigt nur die offenen Bewertungen, erledigte Bewertungen erscheinen hier nicht. Den Bereich gibt es in jedem Kurs. Gibt es nichts zu bewerten, steht dort "Es sind keine offenen Bewertungen vorhanden." Der Link mit der Anzahl öffnet unter "Aufträge" das Segment "Offene Bewertungen".

### "Freizugebende Bewertungen"

Gibt es im Kurs Bewertungen, die für die Teilnehmenden noch nicht sichtbar sind, erscheinen sie hier. Das sind abgeschlossene Bewertungen, die noch nicht freigegeben sind: Erst mit der Freigabe sieht die Person ihre Bewertung. Der Link mit der Anzahl öffnet unter "Aufträge" das Segment "Freizugebende Bewertungen", wo Sie die Bewertungen freigeben.

![Zwei Bewertungen in einem Test und einer Portfolioaufgabe, welche die Teilnehmerin noch nicht sieht](../assets/freizugebende_Bewertungen.png){ class="shadow lightbox" title="Bereich Freizugebende Bewertungen" }

Kursbesitzer:innen, Lernressourcenverwalter:innen und Administrator:innen sehen den Bereich immer, ebenso [Principals, Kursplaner:innen und Klassenlehrer:innen](../../basic_concepts/Roles/index.de.md). Alle anderen sehen ihn, solange Betreuende Bewertungen freigeben dürfen: `Kurs > Administration > Einstellungen > Tab "Bewertung"`, Abschnitt [Berechtigungen](../Course_Settings_Assessment/index.de.md#section_assessment_rights), unter "Betreuende können" die Option "Bewertung freigeben". Die Option ist standardmässig eingeschaltet. Den Abschnitt "Berechtigungen" gibt es nur in Lernpfadkursen, in herkömmlichen Kursen ist die Option immer eingeschaltet. Ist die Option ausgeschaltet, sehen sie an dieser Stelle den Hinweis "Bewertungen können nur von Besitzer:innen freigegeben werden."

### "Zu übernehmende Bewertungen" {: #overview_ratings_to_apply}

Hier sehen Sie, bei wem noch eine Note fehlt: Die Person hat in einem Kursbaustein mit [Bewertungsskala](../Assessment_translate_points_in_grades.de.md) schon Punkte, die Note wird aber von Hand zugewiesen und ist noch nicht vergeben. Übernehmen heisst hier: Sie weisen der Person die Note zu, die OpenOlat aus ihren Punkten berechnet hat. Der Link mit der Anzahl öffnet unter "Aufträge" das Segment "Offene Einstufungen/Noten", wo Sie die Note mit "Zuweisen" vergeben. Das Bild unter [Zugewiesene Bewertungen](#overview_assigned_reviews) zeigt den Bereich unten in der rechten Spalte.

Den Bereich gibt es, wenn drei Bedingungen erfüllt sind:

* **Modul eingeschaltet:** Systemadministrator:innen haben das Modul [Einstufung/Noten](../../../manual_admin/administration/Assessment_translate_points_in_grades_admin.de.md) eingeschaltet, in der System-Administration unter `Administration > e-Assessment > Einstufung/Noten`.
* **Note von Hand:** Der Kurs hat mindestens einen Kursbaustein mit Punkten und Bewertungsskala, dessen Note Betreuende von Hand zuweisen. Das legen Sie im Kurseditor im Tab "Bewertung" des Kursbausteins fest (bei Tests im Tab "Test-Konfiguration"): Feld "Zuweisung", Wert "Manuell durch Betreuer:in". Wie Sie die Bewertungsskala einrichten, beschreibt die Seite [Einstufung/Noten](../Assessment_translate_points_in_grades.de.md).
* **Recht zum Zuweisen:** Kursbesitzer:innen, Lernressourcenverwalter:innen und Administrator:innen haben es immer. Principals, Kursplaner:innen und Klassenlehrer:innen sehen den Bereich ebenfalls immer. Alle anderen sehen den Bereich, solange Betreuende Noten zuweisen dürfen: `Kurs > Administration > Einstellungen > Tab "Bewertung"`, Abschnitt [Berechtigungen](../Course_Settings_Assessment/index.de.md#section_assessment_rights), unter "Betreuende können" die Option "Einstufung/Noten zuweisen". Die Option ist standardmässig eingeschaltet, in herkömmlichen Kursen immer.

Ist jede Note vergeben, zeigt der Bereich den Hinweis "Es sind keine zu übernehmenden Bewertungen vorhanden."

### "Benachrichtigungen"

Hier abonnieren Sie Benachrichtigungen per E-Mail. Die Glocke neben einer Zeile öffnet die Abonnements, dort schalten Sie mit dem Schalter "Abonnieren" die Benachrichtigung ein. "Neue Testresultate" meldet neue Resultate aus allen bewertbaren Kursbausteinen, etwa auch aus Aufgaben. Die Zeile gibt es, wenn der Kurs bewertbare Kursbausteine hat, für Kursbesitzer:innen, Betreuer:innen, Lernressourcenverwalter:innen, Administrator:innen, Principals und Mitglieder mit dem Recht "Bewertungs-Werkzeug". "Neue Zertifikate" sehen alle, die das Bewertungswerkzeug öffnen, in jedem Kurs. Die Zeile meldet neu ausgestellte Zertifikate, sobald der Kurs Zertifikate ausstellt.

![Bereich Benachrichtigungen in der Übersicht des Bewertungswerkzeugs: Die Glocke bei "Neue Testresultate" öffnet die Abonnements, wo Sie mit "Abonnieren" die Benachrichtigung per E-Mail einschalten](../assets/assessment_tool_notifications_v1_de.png){ class="shadow lightbox" title="Benachrichtigungen im Bewertungswerkzeug · 2026.12.02" }

## Aufträge {: #orders}

Unter "Aufträge" sammelt das Bewertungswerkzeug alle Bewertungen, die im Kurs noch zu erledigen sind. So arbeiten Sie die anstehenden Bewertungen ab, ohne jeden Kursbaustein einzeln zu öffnen. Sie finden "Aufträge" im Menü links direkt unter "Übersicht". Drei Segmente teilen sie auf:

* **Offene Bewertungen:** Bewertungen im Status "Korrigieren": Die Person hat zum Beispiel eine Aufgabe abgegeben, und die Bewertung durch Sie steht noch aus. Mit "Bewerten" öffnen Sie die Bewertung der Person.
* **Offene Einstufungen/Noten:** Kursbausteine mit einer [Bewertungsskala](../Assessment_translate_points_in_grades.de.md), bei denen die Note von Hand zugewiesen wird und noch fehlt. Mit "Zuweisen" vergeben Sie die Note.
* **Freizugebende Bewertungen:** abgeschlossene Bewertungen, die noch nicht freigegeben sind. Erst mit der Freigabe sieht die Person ihre Bewertung. Mit "Freigeben" machen Sie ausgewählte Bewertungen für die Teilnehmenden sichtbar.

Im Segment "Offene Bewertungen" zeigt der Filter "Mir zugewiesen" nur die Personen, die Ihnen als Betreuer:in zugewiesen sind, etwa in einer Aufgabe mit eingeschalteter Option "Zuweisung Betreuende/Teilnehmende". In jedem Segment schreiben Sie den ausgewählten Personen mit "E-Mail". Kursübergreifend zeigt der Bereich "Coaching" in der Hauptnavigation dieselben Segmente unter [Bewertungsaufträge](../../area_modules/Coaching_Assessment_Orders.de.md).

![Menüeintrag Aufträge und die Segmente Offene Bewertungen, Offene Einstufungen/Noten und Freizugebende Bewertungen, geöffnet ist die Liste der offenen Bewertungen mit dem Link Bewerten](../assets/assessment_tool_overview_orders_v1_de.png){ class="shadow lightbox" title="Bereich Aufträge des Bewertungswerkzeugs · 2026.11.09" }

## Prüfungseinsicht [:octicons-tag-16:{ title="ab Release 18.2 (OO-7425)" }](https://track.frentix.com/issue/OO-7425)

Diesen Eintrag im Menü links sehen Sie, wenn für den Kurs eine Prüfungseinsicht konfiguriert ist, unter `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungseinsicht"`. Voraussetzung ist, dass die Prüfungseinsicht in der System-Administration unter `Administration > e-Assessment > Prüfungsverwaltung` eingeschaltet ist.

Betreuende fügen hier Teilnehmende hinzu und legen fest, auf welche Prüfung sich die Einsicht bezieht und wann die Einsicht möglich ist. Bei Bedarf vergeben sie einen Zugangscode und verschicken eine Infomail.

![Der Menüeintrag "Prüfungseinsicht" öffnet die Liste der Einsichten im Kurs, mit Einsichtszeitraum, Einsichtsdauer und Status Geplant, dazu der Button "Teilnehmer:in hinzufügen"](../assets/assessment_tool_overview_inspection_v1_de.png){ class="shadow lightbox" title="Prüfungseinsicht im Bewertungswerkzeug · 2026.11.30" }

Nähere Informationen finden Sie auf der Seite [Prüfungsverwaltung: Prüfungseinsicht](../Assessment_inspection.de.md).


## Übersicht der Bewertungsbausteine des Kurses

Im Menü links des Bewertungswerkzeugs stehen alle bewertbaren Kursbausteine. Wählen Sie dort einen Kursbaustein, stehen über seiner Ansicht zwei Schaltflächen nebeneinander, die Segmente "Übersicht" und "Teilnehmer:innen". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter.

![Links das Menü mit Übersicht, Aufträge und den Kursbausteinen, rechts beim gewählten Test das aktive Segment Teilnehmer:innen mit der Liste der Teilnehmenden](../assets/assessing_tests_participants_buttons_v1_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen eines Tests im Bewertungswerkzeug" }

Das Segment "Übersicht" zeigt ähnliche Angaben wie die Übersicht des Bewertungswerkzeugs, aber für den einzelnen Kursbaustein, zum Beispiel die Punkteverteilung, die Anzahl der Bewertungen und das Bestehen.

### Segment Teilnehmer:innen {: #segment_participants}

Im Segment "Teilnehmer:innen" bewerten Sie: Sie wählen eine Person, erfassen Punkte und Feedback und geben die Bewertung frei. Die Tabelle zeigt den Bearbeitungsstand aller Teilnehmenden des Kursbausteins.<br>
Bei Aufgaben laden Sie im Segment "Teilnehmer:innen" auch alle abgegebenen Dokumente herunter.

Der oberste Kursbaustein steht im Menü links mit dem Titel des Kurses über den übrigen Kursbausteinen. Er zählt ebenfalls als bewertbarer Kursbaustein und entspricht einem Kursbaustein ["Struktur"](../Course_Element_Structure.de.md).<br>
Ein Klick auf eine Person beim obersten Kursbaustein zeigt den Bearbeitungsstand aller bewertbaren Kursbausteine dieser Person. Von dort öffnen Sie auch ihren [Leistungsnachweis](../../personal_menu/Evidence_of_Achievements.de.md), die Zusammenstellung ihrer Bewertungen im Kurs.

In dieser Ansicht laden Sie den Bearbeitungsstand der Person als PDF-Datei herunter: Der Button "PDF exportieren" oben rechts erzeugt die Datei jedes Mal neu, ihr Name beginnt mit "Leistungsnachweis". Den Button zeigt OpenOlat nur, wenn Systemadministrator:innen in der System-Administration den [PDF-Dienst](../../../manual_admin/administration/External_Tools_-_Administration/index.de.md#pdf_generator) eingerichtet haben: `Administration > Externe Werkzeuge > PDF Generator`.

Ist im Kurs ein [Zertifikat](../Course_Settings_Assessment_Certificate.de.md#certificate_issuer) eingeschaltet, zeigt dieselbe Ansicht den Abschnitt "Zertifikate" mit den Zertifikaten der Person. Dort stellen Sie mit dem Button "Zertifikat erzeugen" ein neues Zertifikat aus. Den Button gibt es, wenn beim Feld "PDF Zertifikat erzeugen" die Option "Manuell durch Betreuer:in" gewählt ist: `Kurs > Administration > Einstellungen > Tab "Bewertung"`, Abschnitt "Zertifikat". Fehlt bei einem ausgestellten Zertifikat die PDF-Datei, erzeugen nur Systemadministrator:innen sie neu, in der System-Administration unter `Administration > e-Assessment > Zertifikate > Segment "Wartung"`. Wie das geht, steht im [Administrationshandbuch](../../../manual_admin/administration/e-Assessment_Certificates.de.md#tab_maintenance).

Ist auf dem obersten Kursbaustein eine [Punkteberechnung](../Course_Settings_Assessment/index.de.md#section_assessment_settings) eingerichtet, zeigt die oberste Ebene die Gesamtpunkte des Kurses. Mit dem Symbol "Herunterladen" über der Tabelle laden Sie die Tabelle mit den Gesamtpunkten aller Teilnehmenden als Excel-Datei herunter.

!!! tip "Tipp"

    Mit den Filtern zeigen Sie nur bestimmte Teilnehmende in der Tabelle. Über das Zahnrad wählen Sie die Spalten, die Sie brauchen.

Wie Sie bewerten, beschreiben die Seiten ["Bewertung von Kursbausteinen"](../Assessment_of_course_modules.de.md) und ["Lernende bewerten"](../Assessment_of_learners.de.md).

!!! info "Wichtig"

    Ist für Teilnehmende eine Prüfungseinsicht aktiviert, hat der betreffende Kursbaustein zusätzlich das Segment "Prüfungseinsicht".

Das Segment "Teilnehmer:innen" beschreibt die Seite ["Bewertungswerkzeug: Teilnehmer:innen"](../Assessment_tool_tab_Users.de.md) im Detail.

## Daten zurücksetzen [:octicons-tag-16:{ title="ab Release 17.2.4 (OO-6792)" }](https://track.frentix.com/issue/OO-6792) {: #course_reset}

Mit dem Button "Daten zurücksetzen" oben rechts im Bewertungswerkzeug setzen Sie die Daten von Teilnehmer:innen zurück. Ein Assistent (in der Oberfläche "Wizard") führt Sie durch die Auswahl: den ganzen Kurs oder einzelne Kursbausteine, alle oder ausgewählte Teilnehmer:innen.

[Mehr dazu >](../Assessment_tool_reset_data.de.md)


## Massenbewertung [:octicons-tag-16:{ title="ab Release 9.2 (OO-852)" }](https://track.frentix.com/issue/OO-852) {: #mass_assessment}

Müssen Sie viele Teilnehmer:innen auf einmal bewerten, etwa nach einer Prüfung auf Papier, nehmen Sie die Massenbewertung. Sie übermitteln Punkte, Status, Kommentare und Rückgabedateien für mehrere Teilnehmer:innen in einem Schritt, statt jede Person einzeln zu öffnen.

Der Button "Massenbewertung" oben rechts im Bewertungswerkzeug öffnet die Seite "Geplante Massenbewertungen". Sie listet die Massenbewertungen, die geplant sind und noch ausstehen. Mit "Neue Massenbewertung starten" öffnen Sie den Assistenten. Im Assistenten wählen Sie den Kursbaustein, laden die Daten hoch und legen fest, ob OpenOlat die Bewertung "Sofort" oder "Später, nach Datum" ausführt. Zur Auswahl stehen die Kursbausteine "Bewertung", "Aufgabe", "Gruppenaufgabe" und "Videoaufgabe", wenn sie Punkte, Bestanden, einen Kommentar oder Rückgabedateien vorsehen.

Im Schritt "Bewertungsdaten" fügen Sie die Werte zeilenweise ein, getrennt durch Tabulator oder Komma, zum Beispiel aus Excel kopiert. Rückgabedateien sind Dateien, die Teilnehmende bei einer Aufgabe als Korrektur zurückerhalten. Sie laden sie als ZIP-Archiv mit einem Unterordner je Person hoch.

Den Button "Massenbewertung" sehen alle Personen, die das Bewertungswerkzeug öffnen. Ausgenommen sind Personen, die den Kurs nur in der Rolle [Principal](../../basic_concepts/Roles/index.de.md#org) öffnen, also nur lesend, ohne Mitglied zu sein oder den Kurs zu administrieren.

![Erster Schritt "Kursbaustein auswählen" mit den bewertbaren Kursbausteinen des Kurses und dem Link "Wählen"](../assets/Massenbewertung_wizard.png){ class="shadow lightbox" title="Assistent Massenbewertung" }

Schritt für Schritt beschreibt die Anleitung ["Wie und wo kann ich eine Massenbewertung vornehmen?"](../../../manual_how-to/bulk_assessment/bulk_assessment.de.md) die Massenbewertung.

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Prüfungsverwaltung: Übersicht >](../Assessment_Management/index.de.md)<br>
[Mitgliederverwaltung >](../Members_management.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)<br>
[Kurseditor: Übersicht >](../Course_Editor/index.de.md)<br>
[Leistungen bewerten: Übersicht >](../Assess/index.de.md)

[Zum Seitenanfang ^](#assessment_tool_overview)