# Teststatistiken {: #test_statistics}


Die Teststatistiken erlauben eine kursbezogene, anonymisierte statistische Auswertung der OpenOlat-Tests eines Kurses. Angezeigt werden alle im Kurs enthaltenen Tests.

Sie öffnen die Teststatistiken in der Kurs-Administration unter:<br>`Kurs > Administration > Teststatistiken`

Die Auswertung eines einzelnen Tests öffnen Sie auch mit dem Button "Teststatistiken" im Segment "Teilnehmer:innen" des Kursbausteins "Test", siehe [Tests exportieren](Test_export.de.md#export_results). Bei einer Test-Lernressource mit dem Verwendungszweck "Eigenständig" heisst der Menüpunkt in ihrer Administration "Test Statistik", siehe [Test: Administration](Test_administration/index.de.md).

![Menüpunkt Teststatistiken im geöffneten Menü Administration eines Kurses markiert](assets/statistics_test_v2_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses · 2026.10.07" }


Es werden sowohl die Kennzahlen für einen Test als auch weitere Analysen zur Bearbeitungsdauer, durchschnittlichen Punkten pro Frage und der prozentuale Anteil der richtigen Antworten pro Frage angezeigt. Des Weiteren werden für jede Frage Kennzahlen wie die Anzahl der Teilnehmenden, die die Frage ausgefüllt haben, die durchschnittliche Punktzahl und Bearbeitungsdauer usw. angezeigt und visualisiert. Durch Kennwerte zur Testevaluation und Itemanalyse können Sie so einen Test im Hinblick auf z.B. Schwierigkeit und Eignung evaluieren.

Ein Download der Rohdaten sowie eine Druckversion stehen hier ebenfalls zur Verfügung. Die Excel-Datei aus "Rohdaten herunterladen" enthält das Sheet "Exportinformationen", das festhält, aus welchem Kurs und Kursbaustein die Daten stammen und wann und von wem sie heruntergeladen wurden, siehe [Tests exportieren](Test_export.de.md#export_information). [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9812)" }](https://track.frentix.com/issue/OO-9812)

Zugang zu den Teststatistiken haben neben den Kursbesitzer:innen auch alle Betreuer:innen des Kurses. Weitere Mitglieder sehen den Menüpunkt, wenn ihnen das Recht "Statistiken" erteilt wurde, siehe [Vergabe zusätzlicher Rechte](Members_management.de.md#additional_rights).

## Welche Testversuche zählen {: #counted_runs}

Wer die Resultate eines Tests vergleicht, sieht jede Person einmal: Die Teststatistiken zählen je Person nur den letzten Testversuch, und nur, wenn er abgeschlossen ist. Unter `Kurs > Administration > Teststatistiken` wählen Kursbesitzer:innen über den Kennzahlen in der Zeile "Teilnehmer:innen:" mit Schaltern, wessen Testversuche einfliessen: "Mitglied" für Mitglieder des Kurses, "Nichtmitglied" für alle übrigen Personen mit Testversuch. Betreuer:innen sehen die Statistik ohne diese Schalter. Erlaubt der Test Gäste, steht dort zusätzlich der Schalter "Anonyme Benutzer:innen". Er ist zu Beginn ausgeschaltet. Eingeschaltet zählen auch die Testversuche von Gästen, je Anmeldung als Gast ebenfalls nur der letzte, wenn er abgeschlossen ist. Die Statistik, die Sie mit dem Button "Teststatistiken" im Kursbaustein "Test" öffnen, zeigt diese Schalter nicht. Wie Sie Gäste zum Test zulassen, steht unter [Anonyme Benutzer:innen (Gäste) erlauben](Test_settings.de.md#guest).

## Kennzahlen zu Punkteanpassungen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9599)" }](https://track.frentix.com/issue/OO-9599) {: #adjustment_figures}

Ob eine Frage als Frage taugt, zeigt sich auch daran, wie oft ihre Punkte nachträglich korrigiert werden mussten. Bei einer automatisch korrigierten Frage enthalten die Kennzahlen der Frage deshalb zusätzlich zwei Werte, sobald mindestens eine Antwort angepasst wurde. Sie finden die Kennzahlen einer Frage, wenn Sie in den Teststatistiken links die Sektion aufklappen und die Frage wählen.

* **Anzahl der Anpassungen**: bei wie vielen Antworten der automatisch errechnete Punktwert nachträglich angepasst wurde.
* **Durchschnittliche Anpassung**: um wie viele Punkte im Mittel angepasst wurde, mit Vorzeichen, zum Beispiel "+0.8".

Beide Werte berücksichtigen auch Fragen, welche die Person nicht gelesen oder nicht beantwortet hat, sobald dort Punkte angepasst wurden, etwa mit der Aktion "Punkte für alle Teilnehmenden setzen". Die Anzahl der Anpassungen stimmt damit mit der Spalte "#Angepasst" des Korrekturwerkzeugs überein. [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9825)" }](https://track.frentix.com/issue/OO-9825)

Eine hohe Zahl von Anpassungen deutet darauf hin, dass die Frage oder ihre Lösung überarbeitet werden sollte. Ohne Anpassung fehlen die beiden Werte, ebenso bei Fragen, die von Hand korrigiert werden, weil es dort keine Anpassung gibt. Wie Sie Punkte anpassen, steht auf der Seite [Tests bewerten](Assessing_tests.de.md#adjust_score).

[Zum Seitenanfang ^](#test_statistics)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Tests exportieren >](Test_export.de.md)<br>
[Test: Administration >](Test_administration/index.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Test: Einstellungen >](Test_settings.de.md)<br>
[Tests bewerten >](Assessing_tests.de.md)

**Weiterführend**<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)<br>
[Kursstatistiken >](Statistics_Course.de.md)<br>
[Fragebogen Statistiken >](Statistics_Survey.de.md)

[Zum Seitenanfang ^](#test_statistics)
