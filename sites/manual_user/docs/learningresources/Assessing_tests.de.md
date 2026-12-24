# Tests bewerten {: #assessing_tests}

Nach einem Test bewerten Sie im Bewertungswerkzeug die Ergebnisse der Teilnehmenden: Sie korrigieren Antworten von Hand, gleichen fehlerhafte Fragen aus und geben die Resultate frei.

Öffnen Sie das Bewertungswerkzeug über `Kurs > Administration > Bewertungswerkzeug` und wählen Sie in der linken Übersicht, die die Kursstruktur widerspiegelt, den Test aus, den Sie bewerten möchten. Über der Ansicht des Tests stehen zwei Schaltflächen nebeneinander, die Segmente "Übersicht" und "Teilnehmer:innen". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter.

Das Segment "Übersicht" fasst den Stand der Bewertung dieses Kursbausteins zusammen, zum Beispiel wie viele Personen ihn schon bestanden haben. Im Segment "Teilnehmer:innen" sehen Sie die Teilnehmenden und starten die Bewertung.

Haben Systemadministrator:innen die [Prüfungseinsicht](Assessment_inspection.de.md) eingeschaltet und ist im Kurs eine Konfiguration dafür angelegt, steht daneben das Segment "Prüfungseinsicht".

## Teilnehmer:innen {: #tab-teilnehmerinnen}

**Generelle Aktionsmöglichkeiten**

![Buttons Teststatistiken, Resultate exportieren, Tests einziehen und Korrekturwerkzeug, im Menü mit drei Punkten Alle Daten löschen, darunter die Liste der Teilnehmenden](assets/assessing_tests_participants_buttons_v1_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen im Bewertungswerkzeug eines Tests · 2026.10.07" }

Kursbetreuer:innen und Kursbesitzer:innen haben über die entsprechenden Buttons die Möglichkeit:

* sich die Teststatistiken anzuschauen,
* die Resultate aller angezeigten Teilnehmenden als zip-Datei zu exportieren,
* Tests einzuziehen, die sich aktuell in Bearbeitung befinden,
* alle Daten des Tests zu löschen,
* die Bewertung für alle oder mehrere ausgewählte Teilnehmende auf den Status "abgeschlossen" zu setzen und damit die Bewertung final zu beenden,
* die Bewertungen der Tests für alle oder mehrere ausgewählte Teilnehmende auf einen Schlag sichtbar bzw. unsichtbar zu setzen (freigeben),
* die Zeit für die Bearbeitung des Tests zu verlängern,
* eine E-Mail an einen oder mehrere Teilnehmende zu versenden,
* die Tests fragenweise zu korrigieren (Button "Korrekturwerkzeug"),
* die zuvor eingerichtete Bewertungsskala noch einmal anzupassen.

Die Buttons "Bewertung abschliessen", "Freigeben", "Freigabe zurückziehen", "Verlängern" und "E-Mail" erscheinen, sobald Sie in der Liste Personen auswählen.

!!! note "Hinweis"

    Welche Optionen im Detail angezeigt werden, hängt teilweise von der Konfiguration des Kursbausteins ab.

Die Buttons und Optionen im Detail:

### Teststatistiken
Der Button öffnet die Statistik zum Test und zu jeder seiner Fragen. So erkennen Sie, wie gut einzelne Fragen funktioniert haben. Ausgewertet wird je Person der letzte Testversuch, sobald er beendet ist. Mehr dazu auf der Seite [Teststatistiken](Statistics_Test.de.md).

### Resultate exportieren
Um die Testresultate zu archivieren oder ausserhalb von OpenOlat auszuwerten, exportieren Sie sie als zip-Datei. Der Name der zip-Datei nennt den Test, den Kurs und das Datum des Downloads. Die zip-Datei enthält eine Übersicht der Teilnehmenden als HTML-Seite, Ordner mit den Resultaten der Teilnehmenden und weitere Dateien. Ist die Testquittung eingeschaltet, enthält sie auch die Testquittungen. Welche Spalten die Excel-Datei enthält, steht auf der Seite [Tests exportieren](Test_export.de.md#export_results).

### Tests einziehen [:octicons-tag-16:{ title="ab Release 10.3.2 (OO-1592)" }](https://track.frentix.com/issue/OO-1592)
Haben Teilnehmende einen Test gestartet, aber noch nicht abgegeben, beenden Sie ihn mit "Tests einziehen". Die bis dahin gegebenen Antworten gelten dann als abgegeben, und Sie können sie ansehen und bewerten. Der Button ist nur aktiv, solange mindestens eine Person den Test bearbeitet.

### Korrekturwerkzeug {: #correction_tool}
Im Korrekturwerkzeug korrigieren Sie einen Test Frage für Frage oder Person für Person. Sie vergeben Punkte für Fragen, die OpenOlat nicht selbst auswertet, passen die Punkte automatisch korrigierter Fragen an und hinterlassen Kommentare.

Von Hand korrigiert werden die Fragetypen Freitext, Zeichnen und Datei hochladen. Alle übrigen Fragetypen korrigiert OpenOlat automatisch.

Der Button "Korrekturwerkzeug" erscheint, wenn die Einstellung "Korrektur" des Kursbausteins auf "Manuell durch Kursbetreuer:in oder -besitzer:in" steht oder der Test Fragen enthält, die von Hand korrigiert werden. Steht die Einstellung auf "Manuell durch Korrektor:innen", fehlt der Button. Die Korrektur läuft dann über den [Korrektur-Workflow](../area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments) im Coaching. Die Einstellung selbst ist auf der Seite [Test einrichten](Course_Element_Test/Test_Setup.de.md#section_correction) beschrieben.

Sind Bewertungen bereits abgeschlossen, fragt OpenOlat vor dem Öffnen im Dialog "Abgeschlossene Bewertungen wieder öffnen" nach. Mit "Bewertung wiederöffnen" setzen Sie die abgeschlossenen Bewertungen zurück auf den Status "Korrigieren" und können erneut korrigieren. Mit "Korrektur nur sehen" öffnen Sie das Korrekturwerkzeug, ohne die Bewertungen wieder zu öffnen. Die Antworten dieser Personen sind dann schreibgeschützt, der Button "Punkte anpassen" fehlt.

### Testquittung validieren [:octicons-tag-16:{ title="ab Release 11.3 (OO-2584)" }](https://track.frentix.com/issue/OO-2584)
Legt eine teilnehmende Person ihre Testquittung vor, prüfen Sie mit "Testquittung validieren", ob die Quittung gültig ist und zu einem in OpenOlat gespeicherten Resultat gehört. Laden Sie dazu die XML-Datei der Testquittung im Feld "XML Datei" hoch. OpenOlat zeigt das Ergebnis der Prüfung direkt im Dialog an.

Der Button erscheint nur, wenn in der Konfiguration des Kursbausteins die Option "Testquittung erstellen" eingeschaltet ist. OpenOlat erstellt dann nach dem Beenden des Tests eine Testquittung, welche die teilnehmende Person als XML-Datei herunterladen kann. Ist zusätzlich die Option "Testquittung per Mail schicken" aktiviert, erhält sie die Datei auch per E-Mail.

### Alle Daten löschen
Mit "Alle Daten löschen" löschen Sie die Daten aller Teilnehmenden zu diesem Test unwiderruflich, inklusive Resultate. Den Eintrag finden Sie im Menü mit drei Punkten neben den Buttons. Im Dialog "Daten von Test löschen" bestätigen Sie das Kontrollkästchen "Ich verstehe, dass die Daten endgültig gelöscht werden." und klicken auf "Alle Daten löschen". Haben bereits Teilnehmende den Test gestartet, erstellt OpenOlat beim Löschen eine Archivdatei mit den relevanten Daten, die anschliessend heruntergeladen wird.

Den Eintrag sehen unter anderem Kursbesitzer:innen und Personen mit dem Recht [Bewertungs-Werkzeug](Members_management.de.md#additional_rights), nicht aber Kursbetreuer:innen ohne dieses Recht. Die Daten einzelner Personen setzen Sie dagegen bei der jeweiligen Person zurück, siehe Abschnitt "Tests zurücksetzen oder annullieren".

### Verlängern [:octicons-tag-16:{ title="ab Release 12.3 (OO-2967)" }](https://track.frentix.com/issue/OO-2967)
Brauchen einzelne Teilnehmende mehr Zeit, wählen Sie sie in der Liste aus und verlängern mit "Verlängern" ihre Bearbeitungszeit um eine Anzahl Minuten.

### Bewertungsskala anpassen [:octicons-tag-16:{ title="ab Release 16.2 (OO-6008)" }](https://track.frentix.com/issue/OO-6008)
Mit "Bewertungsskala anpassen" ändern Sie die Bewertungsskala des Kursbausteins oder wechseln zu einem anderen Bewertungssystem.

## Manuelle Bewertung von Testfragen
Für die manuelle Bewertung der Fragen eines Tests sind grundsätzlich folgende Vorgehensweisen möglich:

a) Bewertung aller Teilnehmenden ausgehend von einer einzelnen Frage

b) Bewertung aller Fragen des Tests ausgehend von einer Person

c) Bewertung einer einzelnen Person

!!! tip "Tipp"

    Für die Bewertung von a) und b) nutzen Sie den Button "Korrekturwerkzeug".


### a) Manuelle Bewertung pro Test-Item - Tab Fragen

Wählen Sie den gewünschten Test in der linken Navigation aus und klicken Sie auf "Korrekturwerkzeug". Im Tab "Fragen" erscheinen alle Fragen des Tests mit ihrem Korrekturstand.

![Registerkarten Alle, Zu korrigieren, Zu überprüfen, Manuell und Angepasst über der Fragenliste mit den Spalten #Beantwortet, #Auto, #Manuell, #Angepasst, #Zu korrigieren und #Zu überprüfen](assets/assessing_tests_questions_tab_v1_de.png){ class="shadow lightbox" title="Tab Fragen im Korrekturwerkzeug · 2026.09.28" }

### Registerkarten {: #questions_tabs}

Die Registerkarten über der Tabelle führen Sie direkt zu den Fragen, bei denen noch Arbeit ansteht oder nachträglich eingegriffen wurde, ohne dass Sie die Liste sortieren müssen:

* **Alle**: alle Fragen des Tests.
* **Zu korrigieren**: Fragen, die von Hand korrigiert werden und mindestens eine Antwort ohne Punkte haben.
* **Zu überprüfen**: Fragen mit mindestens einer Antwort, die zur Überprüfung markiert ist.
* **Manuell**: alle Fragen, die von Hand korrigiert werden.
* **Angepasst**: automatisch korrigierte Fragen mit mindestens einer Punkteanpassung.

### Spalten {: #questions_columns}

Die Spalten zeigen, an welchen Stellen noch etwas zu tun ist:

* **Sektion**: die Sektion des Tests, in der die Frage steht.
* **Frage**: der Titel der Frage. Ein Klick darauf öffnet die Antworten aller Personen auf diese Frage.
* **Schlagworte**: die Schlagworte der Frage. Die Spalte ist standardmässig ausgeblendet.
* **Fragetyp**: die Art der Frage, etwa Single Choice oder Freitext.
* **#Beantwortet**: wie viele Testversuche die Frage beantwortet haben, im Verhältnis zu allen Testversuchen.
* **#Auto**: wie viele Antworten OpenOlat automatisch korrigiert hat, ohne Anpassung. Nur bei automatisch korrigierten Fragen gefüllt.
* **#Manuell**: wie viele Antworten die Frage hat, wenn sie von Hand korrigiert wird. Die Zahl umfasst korrigierte und noch nicht korrigierte Antworten.
* **#Angepasst**: wie viele Antworten eine Punkteanpassung tragen. Nur bei automatisch korrigierten Fragen gefüllt.
* **#Zu korrigieren**: wie viele Antworten noch keine Punkte haben. Ein Klick auf die Zahl öffnet genau diese Antworten. Sind alle Antworten korrigiert, steht dort ein Häkchen.
* **#Zu überprüfen**: wie viele Antworten zur Überprüfung markiert sind.

Die Spalten "#Manuell" und "#Zu korrigieren" erscheinen nur, wenn der Test Fragen enthält, die von Hand korrigiert werden. Die Spalte "Frage" und das Menü mit drei Punkten lassen sich nicht ausblenden. Ein Klick auf die Zahl in "#Auto", "#Manuell", "#Angepasst" oder "#Zu überprüfen" öffnet die Antworten, die diese Zahl bilden.

### Antworten korrigieren {: #correct_answers}

Klicken Sie auf den Titel der Frage, die Sie korrigieren möchten. Es öffnet sich die erste Antwort auf diese Frage. Hier vergeben Sie Punkte und hinterlassen einen Kommentar. Mit "Zur Überprüfung markieren" kennzeichnen Sie eine Antwort, markierte Antworten zeigt die Registerkarte ["Zu überprüfen"](#questions_tabs). Je nach Frage blendet "Lösung ansehen" die Frage mit den richtigen Antworten und den Punkten je Antwort ein, "Korrekte Lösung ansehen" den Text, den die Autor:in der Frage als "Korrekte Lösung" hinterlegt hat. Bei automatisch korrigierten Fragen, also allen Fragetypen ausser Freitext, Zeichnen und Datei hochladen, können Sie zudem die [Punkte anpassen](#adjust_score). Im Feld "Bewertungsdokument" laden Sie bei Bedarf eine Datei zur Antwort hoch, etwa eine korrigierte Fassung.

Korrigierende sehen Kommentare und Bewertungsdokumente immer. Teilnehmende sehen einen Kommentar in ihren Testresultaten bei der Frage, wenn die Testresultate für sie sichtbar sind und im [Report](Course_Element_Test/Test_Setup.de.md#section_report) mindestens eine der Optionen "Fragezusammenfassung", "Antwort, von Teilnehmer:in abgegeben" oder "Lösung" gewählt ist. Das gilt für jeden Kommentar zu einer Frage, auch für den Kommentar aus "Punkte anpassen" und aus den [Aktionen für alle Teilnehmenden](#score_all_participants). Das Bewertungsdokument steht bei der Frage, wenn im Report "Fragezusammenfassung" gewählt ist.

Ob die Teilnehmenden im Korrekturwerkzeug mit Namen oder anonym aufgeführt werden, legen Systemadministrator:innen in der System-Administration fest: `Administration > e-Assessment > Test`, Abschnitt "Konfiguration Korrektur". Bei anonymer Korrektur erscheint statt des Namens die "Teilnehmendenkennung".

Mehrere Korrigierende können denselben Test gleichzeitig korrigieren. Damit immer nur eine Person eine Antwort bearbeitet, sperrt OpenOlat jede Antwort, solange sie jemand geöffnet hat. Gesperrt ist genau eine Antwort: die Antwort einer teilnehmenden Person auf eine Frage in einem Testversuch. Andere Fragen desselben Testversuchs und dieselbe Frage in anderen Testversuchen stehen gleichzeitig für weitere Korrigierende offen. Die Sperre gilt auf allen Wegen in die Korrektur: im Tab "Fragen", im Tab "Teilnehmer:innen", über "Korrigieren" bei einem [Testversuch](#test_runs) und in den [Korrekturaufträgen](../area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments). Ist derselbe Test in mehreren Kursen oder Kursbausteinen eingebunden, hat jede Einbindung eigene Testversuche und damit eigene Sperren.

Öffnen Sie eine gesperrte Antwort, zeigt OpenOlat statt der Antwort die Warnung "Antwort ist bereits von einem anderen Konto gesperrt" mit dem Namen der Person, welche die Antwort geöffnet hat. Bitten Sie diese Person, die Antwort zu verlassen, oder öffnen Sie die Antwort später erneut. Die Sperre endet, sobald die Person die Antwort verlässt, etwa mit "Speichern und weiter" oder "Speichern und zur Übersicht". Auch "Abbrechen" und "Zurück zur Übersicht" geben die Antwort frei, verwerfen aber ungespeicherte Eingaben. "Speichern" allein speichert die Eingaben und hält die Antwort geöffnet und gesperrt. Schliesst die Person nur das Browserfenster, endet die Sperre mit ihrer Abmeldung oder dem Ablauf ihrer Sitzung. Steht in der Warnung Ihr eigener Name, haben Sie die Antwort noch in einem anderen Fenster geöffnet, und die Warnung ergänzt "Vielleicht haben Sie ein zweites Fenster geöffnet." [:octicons-tag-16:{ title="ab Release 21.2 (OO-9512)" }](https://track.frentix.com/issue/OO-9512)

### Punkte für alle Teilnehmenden einer Frage [:octicons-tag-16:{ title="ab Release 15.5 (OO-5215)" }](https://track.frentix.com/issue/OO-5215) {: #score_all_participants}

War eine Frage fehlerhaft gestellt, behandeln Sie alle Teilnehmenden gleich, ohne jede Antwort einzeln zu öffnen. Im Menü mit drei Punkten am Ende der Zeile einer Frage stehen dafür zwei Aktionen für alle Teilnehmenden:

* **Punkte zur Punktzahl der Teilnehmenden addieren**: OpenOlat zählt die eingegebene Punktzahl zu den Punkten jeder Person dazu. Die maximale Punktzahl der Frage wird dabei nicht überschritten.
* **Punkte für alle Teilnehmenden setzen**: Alle Personen erhalten für diese Frage dieselbe Punktzahl, unabhängig von ihrer Antwort.

Beide Aktionen öffnen einen Dialog mit demselben Ablauf:

1. Tragen Sie im Pflichtfeld "Zu addierende Punktzahl" bzw. "Neue Punktzahl" den Wert ein. Er muss zwischen der minimalen und der maximalen Punktzahl der Frage liegen. Beim Addieren muss er grösser als 0 sein.
2. Erklären Sie im Feld "Kommentar", warum sich die Punkte ändern. OpenOlat hängt den Text bei jeder Person am Ende ihres bestehenden Kommentars an, ein vorhandener Kommentar bleibt erhalten. Das Feld ist freiwillig. [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9825)" }](https://track.frentix.com/issue/OO-9825)
3. Bestätigen Sie mit "Punkte addieren" bzw. "Punktzahl setzen". OpenOlat speichert die Punkte und den Kommentar sofort bei allen Teilnehmenden, ein zusätzliches Speichern ist nicht nötig.

Ist die Frage automatisch korrigiert, weist der Dialog darauf hin, dass die Frage automatisch bewertet wurde, und bittet um einen Kommentar, der den Teilnehmenden die Anpassung erklärt. Halten Sie diese Erklärung bereit, bevor Sie den Dialog öffnen: Ohne sie sehen die Teilnehmenden eine Punktzahl, die nicht zu ihrer Antwort passt.

![Hinweis auf die automatische Bewertung der Frage, Pflichtfeld Neue Punktzahl und Feld Kommentar, der bei allen Teilnehmenden am bestehenden Kommentar angehängt wird](assets/assessing_tests_set_score_all_v1_de.png){ class="shadow lightbox" title="Dialog Punkte für alle Teilnehmenden setzen · 2026.10.22" }

Bei einer automatisch korrigierten Frage gelten diese Punkte als Anpassung, genau wie eine [einzelne Punkteanpassung](#adjust_score). Die Frage trägt danach den Status "Manuell angepasst", auch bei Personen, die keine Antwort abgegeben oder die Frage nicht gelesen haben. Bei einer Frage, die von Hand korrigiert wird, gelten die Punkte als manuelle Korrektur, die Frage trägt den Status "Manuell korrigiert".

### Punkte einer Frage anpassen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9599)" }](https://track.frentix.com/issue/OO-9599) {: #adjust_score}

Stellt sich nach der Durchführung eines Tests heraus, dass eine automatisch korrigierte Frage fehlerhaft gestellt war oder eine falsche Lösung hinterlegt hat, gleichen Sie das mit einer Anpassung aus. Die Frage lässt sich nach der Durchführung nicht mehr aus dem Test entfernen. Mit der Anpassung geben Sie den betroffenen Personen Punkte dazu oder ziehen welche ab, ohne die Frage selbst zu ändern. Die Anpassung bleibt dabei sichtbar: Statistik und Export weisen sie getrennt aus, das Ergebnis bleibt auch bei einer späteren Prüfung nachvollziehbar.

Öffnen Sie im Korrekturwerkzeug die Antwort einer Person auf eine automatisch korrigierte Frage. Das Feld "Punkte" ist schreibgeschützt. Daneben steht der Button "Punkte anpassen".

![Geöffnetes Eingabefenster Punkte anpassen mit dem Pflichtfeld Neue Punktzahl und dem Feld Kommentar für die Erklärung an die Person](assets/assessing_tests_adjust_score_v2_de.png){ class="shadow lightbox" title="Antwort auf eine automatisch korrigierte Frage im Korrekturwerkzeug · 2026.10.22" }

1. Klicken Sie auf "Punkte anpassen". Es öffnet sich ein kleines Eingabefenster.
2. Tragen Sie im Pflichtfeld "Neue Punktzahl" den neuen Punktwert der Frage ein, nicht die Differenz. Der Wert muss zwischen der minimalen und der maximalen Punktzahl der Frage liegen.
3. Erklären Sie bei Bedarf im Feld "Kommentar", warum Sie die Punkte anpassen. OpenOlat hängt den Text am Ende des Feldes "Kommentar" der Antwort an.
4. Bestätigen Sie mit "Punkte anpassen".
5. Speichern Sie die Korrektur mit "Speichern", "Speichern und weiter" oder "Speichern und zur Übersicht". Erst damit sind Punkte und Kommentar gespeichert.

Die Frage trägt danach den Status "Manuell angepasst". Das Feld "Punkte" zeigt das Ergebnis. Darunter zeigt "Punkte (Auto)" den automatisch errechneten Wert und dahinter die Anpassung in Klammern, zum Beispiel "0 (+1)".

![Status Manuell angepasst, Feld Punkte mit dem neuen Wert und darunter Punkte (Auto) mit dem automatisch errechneten Wert und der Anpassung in Klammern](assets/assessing_tests_score_adjusted_v2_de.png){ class="shadow lightbox" title="Angepasste Frage im Korrekturwerkzeug · 2026.10.22" }

Mit "Anpassung zurücksetzen" stellen Sie den automatisch errechneten Wert wieder her. Der Status wechselt zurück auf "Automatisch korrigiert". Speichern Sie auch diese Änderung.

Bei Fragen, die von Hand korrigiert werden, gibt es keine Anpassung. Dort tragen Sie den Punktwert direkt im Feld "Punkte" ein, die Frage erhält den Status "Manuell korrigiert".

Die Anpassung erscheint überall dort, wo Punkte stehen:

![Eine Anpassung an einer Frage erscheint im Korrekturwerkzeug, in der Liste der Testversuche, in den Teststatistiken und im Export der Testresultate](assets/assessing_tests_adjustment_effect_v1_de.svg){ class="shadow lightbox" title="Wo eine Punkteanpassung sichtbar wird" }

* **Korrekturwerkzeug**: in der Spalte "#Angepasst" und in der Registerkarte "Angepasst".
* **Testversuche einer Person**: in der Spalte "Punkte (Auto)", siehe [c) Manuelle Bewertung ausgehend von einer einzelnen Person](#test_runs).
* **Teststatistiken**: in den Kennzahlen "Anzahl der Anpassungen" und "Durchschnittliche Anpassung" der Frage, siehe [Teststatistiken](Statistics_Test.de.md#adjustment_figures).
* **Export der Testresultate**: in eigenen Spalten der Excel-Datei, siehe [Tests exportieren](Test_export.de.md#score_columns).

Die Teilnehmenden sehen in ihren Resultaten nur den Endwert der Frage, nicht die Anpassung.

### Status einer Frage {: #question_status}

Wenn Sie die Antwort einer Person öffnen, zeigt der Status auf einen Blick, wie die Frage bewertet ist und ob noch etwas zu tun bleibt:

* **Nicht beantwortet**: Die Person hat keine Antwort abgegeben oder die Frage nicht gelesen, und es sind keine Punkte von Hand vergeben.
* **Automatisch korrigiert**: OpenOlat hat die Antwort automatisch bewertet.
* **Manuell angepasst**: Die Punkte einer automatisch korrigierten Frage wurden von Hand geändert, mit "Punkte anpassen" oder mit einer Aktion für alle Teilnehmenden. Das gilt auch, wenn die Person keine Antwort abgegeben hat.
* **Zu korrigieren**: Die Frage wird von Hand korrigiert und hat noch keine Punkte.
* **Manuell korrigiert**: Die Frage wird von Hand korrigiert und hat Punkte. Das gilt auch, wenn die Person keine Antwort abgegeben hat.

Hat die Person keine Antwort abgegeben, steht über der Antwort der Hinweis "Diese Frage wurde von der teilnehmenden Person nicht beantwortet." Hat sie die Frage gar nicht geöffnet, lautet er "Diese Frage wurde von der teilnehmenden Person nicht gelesen." Eine nicht gelesene oder nicht beantwortete Frage trägt den Status "Nicht beantwortet", solange niemand Punkte von Hand vergeben hat. Danach zeigt der Status den Eingriff: "Manuell angepasst" oder "Manuell korrigiert". Den eigenen Wert "Nicht gelesen" zeigt die Markierung rechts neben dem Namen der Person über der Antwort, dort stehen auch "Beantwortet" und "Nicht beantwortet". Denselben Wert zeigt die Fragenliste eines einzelnen Testversuchs, siehe [c) Manuelle Bewertung ausgehend von einer einzelnen Person](#test_runs).

Spalten und Registerkarten des Korrekturwerkzeugs verwenden kürzere Bezeichnungen als der Status über der Antwort: die Spalten "#Auto", "#Manuell" und "#Angepasst" sowie die Registerkarten "Manuell" und "Angepasst".

### b) Manuelle Bewertung pro Person - Tab Teilnehmer:innen

Wählen Sie den gewünschten Test in der linken Navigation aus, klicken Sie auf "Korrekturwerkzeug" und wählen Sie den Tab "Teilnehmer:innen". Hier sehen Sie eine Übersicht der zu bewertenden Personen sowie deren aktuellen Bewertungsstand für den gewählten Test.

![Registerkarten über der Personenliste mit den Spalten Punkte, #Beantwortet, #Auto, #Manuell, #Angepasst, #Zu korrigieren und #Zu überprüfen](assets/assessing_tests_participants_tab_v1_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen im Korrekturwerkzeug · 2026.09.28" }

Über der Tabelle stehen dieselben Registerkarten wie im Tab "Fragen": "Alle", "Zu korrigieren", "Zu überprüfen", "Manuell" und "Angepasst". Sie zeigen die Personen, bei denen Antworten zu korrigieren, zur Überprüfung markiert, von Hand korrigiert oder angepasst sind.

Die Tabelle zeigt je Person:

* **Name** oder **Teilnehmendenkennung**: Bei anonymer Korrektur steht statt der Namensspalten die "Teilnehmendenkennung".
* **Testlauf ID**: die Nummer des Testversuchs. Die Spalte ist standardmässig ausgeblendet.
* **Nicht beantwortet**: wie viele Fragen die Person nicht beantwortet hat. Die Spalte ist standardmässig ausgeblendet.
* **#Beantwortet**: wie viele Fragen die Person beantwortet hat, im Verhältnis zu allen Fragen.
* **Punkte**: das Ergebnis der Person im Test.
* **#Auto**: wie viele Fragen OpenOlat automatisch korrigiert hat, ohne Anpassung.
* **#Manuell**: wie viele Fragen von Hand korrigiert sind.
* **#Angepasst**: wie viele Fragen eine Punkteanpassung tragen.
* **#Zu korrigieren**: wie viele Fragen noch keine Punkte haben.
* **#Zu überprüfen**: wie viele Antworten zur Überprüfung markiert sind.

Die Spalten "#Manuell" und "#Zu korrigieren" erscheinen nur, wenn der Test Fragen enthält, die von Hand korrigiert werden. Die Spalte mit der Teilnehmendenkennung und die Spalte "Punkte" lassen sich nicht ausblenden, damit immer erkennbar bleibt, wessen Ergebnis in der Zeile steht.

Ein Klick auf eine Person öffnet ihre Fragenliste. Dort wählen Sie eine Frage und bewerten sie wie unter a) beschrieben. Danach wählen Sie die nächste Person, bis alle bewertet sind.


### c) Manuelle Bewertung ausgehend von einer einzelnen Person {: #test_runs}

Wollen Sie nur eine einzelne Person bewerten, gehen Sie so vor:

Wählen Sie den gewünschten Test in der linken Navigation aus und wählen Sie das Segment "Teilnehmer:innen". Klicken Sie dann auf den Namen der zu bewertenden Person. Es erscheint eine Liste mit allen Testversuchen dieser Person. Beim jüngsten Versuch klicken Sie in der Spalte "Korrektur", die im Spaltenkopf ein Stift-Symbol trägt, auf das Stift-Symbol "Korrigieren".

![Liste der Testversuche einer Person mit den Spalten Punkte, Punkte (Auto) mit Anpassung in Klammern, Punkte (Manuell), #Zu korrigieren, #Zu überprüfen und Korrektur](assets/assessing_tests_test_runs_v1_de.png){ class="shadow lightbox" title="Testversuche einer Person im Bewertungswerkzeug · 2026.09.28" }

### Liste der Testversuche {: #test_runs_columns}

Die Liste zeigt je Testversuch:

* **Lauf**: die Nummer des Testversuchs.
* **Beendet am**, "Dauer" und "Status" des Testversuchs.
* **#Beantwortet**: wie viele Fragen die Person in diesem Testversuch beantwortet hat.
* **Punkte**: das Ergebnis des Testversuchs. Der Wert ist schreibgeschützt.
* **Punkte (Auto)**: der automatisch errechnete Anteil. Gibt es Anpassungen, stehen sie in Klammern dahinter, zum Beispiel "3 (+1 | -0.5)".
* **Punkte (Manuell)**: der von Hand vergebene Anteil.
* **#Zu korrigieren**: wie viele Fragen noch keine Punkte haben.
* **#Zu überprüfen**: wie viele Antworten zur Überprüfung markiert sind.
* **Korrektur**: Das Stift-Symbol "Korrigieren" öffnet die Fragenliste des Testversuchs zum Korrigieren. Die Spalte trägt statt einer Überschrift ebenfalls ein Stift-Symbol.
* **Resultate**: Das Lupen-Symbol "Resultate anzeigen" öffnet die Resultate des Testversuchs.

Nur beim jüngsten Testversuch sind die Werte in "#Zu korrigieren" und "#Zu überprüfen" farbig hervorgehoben und anklickbar, und nur dort steht das Symbol "Korrigieren". Ältere Testversuche zeigen die blosse Zahl, weil nur der jüngste korrigiert wird. Die Spalten "Punkte (Manuell)" und "#Zu korrigieren" erscheinen nur, wenn der Test Fragen enthält, die von Hand korrigiert werden. Die Spalten "Lauf", "Punkte", "Korrektur" und das Menü mit drei Punkten lassen sich nicht ausblenden. Weitere Spalten wie "ID", "Gestartet am", "Letzte Änderung", "Test-Ressource" und "#Fragen" blenden Sie bei Bedarf ein.

### Fragenliste eines Testversuchs {: #test_run_questions}

Über das Symbol "Korrigieren" gelangen Sie in die Fragenliste des Testversuchs. Sie zeigt je Frage die Spalten "Sektion", "Frage", "Fragetyp", "Beantwortet", "Punkte", "Punkte (Auto)", "Punkte (Manuell)", "#Zu korrigieren" und "#Zu überprüfen". Die Spalte "Beantwortet" zeigt für jede Frage "Beantwortet", "Nicht beantwortet" oder "Nicht gelesen".

Die Registerkarten "Alle", "Zu korrigieren", "Zu überprüfen", "Beantwortet", "Manuell" und "Angepasst" führen direkt zu den Fragen, die Sie suchen. Zusätzlich schränkt der Filter "Status" die Liste auf die Werte "Beantwortet", "Nicht beantwortet" oder "Nicht gelesen" ein. Von hier aus öffnen Sie jede Frage und bewerten sie wie unter a) beschrieben.


### Freitextantworten als PDF herunterladen [:octicons-tag-16:{ title="ab Release 19.1 (OO-8963)" }](https://track.frentix.com/issue/OO-8963)

Antworten auf Freitextfragen können Sie als PDF herunterladen, einzeln oder gesammelt. Für eine einzelne Antwort öffnen Sie im Korrekturwerkzeug die Antwort einer Person auf eine Freitextfrage. Über den Button "Als PDF herunterladen" oben rechts laden Sie diese Antwort als PDF herunter.

![Button Als PDF herunterladen oben rechts über der Antwort, bei anonymer Korrektur mit der Teilnehmendenkennung statt des Namens](assets/assessing_tests_essay_pdf_button_v1_de.png){ class="shadow lightbox" title="Antwort auf eine Freitextfrage im Korrekturwerkzeug" }

Für alle Antworten einer Frage öffnen Sie im Tab "Fragen" das Menü mit drei Punkten am Ende der Zeile. Über "Als PDF-Dateien für alle Teilnehmer:innen herunterladen" erhalten Sie eine zip-Datei mit je einem PDF pro Teilnehmer:in.

![Menü mit drei Punkten am Ende der Zeile einer Freitextfrage mit der Aktion Als PDF-Dateien für alle Teilnehmer:innen herunterladen](assets/assessing_tests_essay_pdf_menu_v1_de.png){ class="shadow lightbox" title="Tab Fragen im Korrekturwerkzeug" }

Das PDF nennt im Kopfbereich Kurs, Kursbaustein und Test, damit sich jedes PDF eindeutig zuordnen lässt. Wird der Test anonym korrigiert, steht statt der persönlichen Angaben der Teilnehmenden die "Teilnehmendenkennung".

Den Download finden Sie im Korrekturwerkzeug eines Kurses und im [Korrektur-Workflow](../area_modules/Coaching_Assessment_Orders.de.md#tab_grading_assignments) für externe Korrektor:innen.

!!! tip "Voraussetzung"

    Der Download setzt voraus, dass in der System-Administration unter `Administration > Externe Werkzeuge > PDF Generator` der Schalter "PDF Dienst" eingeschaltet ist, siehe [PDF Generator](../../manual_admin/administration/External_Tools_PDF_Generator.de.md).


## Tests zurücksetzen oder annullieren [:octicons-tag-16:{ title="ab Release 14.2 (OO-4825)" }](https://track.frentix.com/issue/OO-4825)

Soll ein Testversuch nicht zählen oder eine Person den Test von vorn beginnen, annullieren Sie den Versuch oder setzen die Testdaten der Person zurück. Dafür öffnen Sie im Bewertungswerkzeug den Test einer Person. Unter "Testversuche" finden Sie "Annullieren" im Menü mit drei Punkten am Ende der Zeile eines Versuchs. Der Button "Testdaten zurücksetzen" steht unter der Liste der Versuche.

![Menü mit drei Punkten eines Testversuchs geöffnet mit der Aktion Annullieren, darunter der Button Testdaten zurücksetzen, beide hervorgehoben](assets/assessing_tests_invalidate_reset_v1_de.png){ class="shadow lightbox" title="Testversuche einer Person im Bewertungswerkzeug · 2026.09.29" }

Mit "Annullieren" markieren Sie einen einzelnen Versuch als ungültig. Der Versuch erscheint weiter in der Liste, Sie können ihn ansehen und wieder aktivieren, er zählt aber nicht mehr als Ergebnis der Person. Hat die Person mehrere Versuche durchgeführt, zählt der zeitlich nächste Versuch als Ergebnis. Die Anzahl der angezeigten Versuche ändert sich dadurch aber nicht. Ist also ein Test z.B. auf drei Versuche eingeschränkt und hat die Person drei Versuche unternommen, stehen ihr keine weiteren Versuche zur Verfügung, auch wenn einer oder mehrere der Versuche annulliert wurden.

Liegt nur ein Versuch vor und wird dieser annulliert, ändert sich die Tabellenanzeige im Bewertungswerkzeug nicht. Der annullierte Versuch mit den zugehörigen Punkten wird weiterhin angezeigt.

Mit "Testdaten zurücksetzen" löschen Sie dagegen alle Versuche der Person. Die Anzahl der Versuche steht danach wieder auf 0.

## Bewertung in der Kursansicht [:octicons-tag-16:{ title="ab Release 15.5 (OO-5211)" }](https://track.frentix.com/issue/OO-5211) {: #assessment-in-the-course-run}

Einen einzelnen Test bewerten Sie auch direkt im Kurs, ohne das Bewertungswerkzeug zu öffnen: Wählen Sie bei geschlossenem Kurseditor den Kursbaustein "Test". Die Segmente "Übersicht" und "Teilnehmer:innen" bieten dort weitgehend dieselben Möglichkeiten wie im Bewertungswerkzeug. Zusätzlich gibt es die Segmente "Vorschau" und "Kommunikation", für Kursbesitzer:innen auch "Erinnerungen". Je nach Kurs kommen "Prüfungsmodus", "Prüfungseinsicht" und "Badges" dazu.

Das Segment "Vorschau" zeigt den Test aus Sicht der Teilnehmenden. Das Segment "Kommunikation" dient dem Austausch mit den Teilnehmenden während eines laufenden Tests, zum Beispiel bei Online-Klausuren. Im Segment "Erinnerungen" richten Kursbesitzer:innen Erinnerungsmails ein. OpenOlat verschickt sie, wenn bestimmte Bedingungen der Testbearbeitung erfüllt sind, zum Beispiel eine bestimmte Punktzahl, eine bestimmte Anzahl Versuche oder Bestehen und Nichtbestehen, siehe [Erinnerung](Course_Reminders.de.md).

![Segmente Vorschau, Kommunikation und Erinnerungen neben Übersicht und Teilnehmer:innen markiert, dazu der Button Korrekturwerkzeug und im Menü mit drei Punkten Alle Daten löschen](assets/assessing_tests_course_run_v1_de.png){ class="shadow lightbox" title="Test-Kursbaustein in der Kursansicht · 2026.10.07" }

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Prüfungsverwaltung: Prüfungseinsicht >](Assessment_inspection.de.md)<br>
[Teststatistiken >](Statistics_Test.de.md)<br>
[Tests exportieren >](Test_export.de.md)<br>
[Coaching - Bewertungsaufträge >](../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Test einrichten >](Course_Element_Test/Test_Setup.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Externe Werkzeuge: PDF Generator >](../../manual_admin/administration/External_Tools_PDF_Generator.de.md)<br>
[Erinnerungen >](Course_Reminders.de.md)

**Weiterführend**<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)<br>
[Tests auf Kursebene >](Tests_at_course_level.de.md)<br>
[Kursbaustein "Test" >](Course_Element_Test/index.de.md)<br>
[Bewertungswerkzeug: Teilnehmer:innen >](Assessment_tool_tab_Users.de.md)

[Zum Seitenanfang ^](#assessing_tests)
