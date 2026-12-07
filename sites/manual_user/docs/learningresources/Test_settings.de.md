# Test: Einstellungen {: #test_settings}

Wie viele Versuche Teilnehmende haben, was ihnen während des Tests angezeigt wird und was sie nach der Abgabe sehen, legen Sie in den Einstellungen des Tests fest. Sie öffnen sie unter `Test > Administration > Einstellungen`. Den Eintrag "Einstellungen" sehen Besitzer:innen der Lernressource, Lernressourcenverwalter:innen und Administrator:innen. Die übrigen Einträge des Menüs beschreibt die Seite [Test: Administration](Test_administration/index.de.md).

[Zum Seitenanfang ^](#test_settings)

---


## Tabs der Einstellungen {: #settings}

Wichtig für Tests ist vor allem der Tab "Optionen". Hier konfigurieren Sie den gesamten Test.

![Tabs "Metadaten", "Info", "Freigabe" und "Optionen", davon "Optionen" aktiv, links das geöffnete Menü Administration mit dem Eintrag "Einstellungen"](assets/test_settings_menu_settings_v1_de.png){ class="shadow lightbox" title="Einstellungen einer Test-Lernressource · 2026.09.28" }

In den Tabs "Metadaten", "Info" und "Freigabe" legen Sie weitere Einstellungen der Lernressource fest. Ist das Modul "Katalog" auf "Katalog V1" eingestellt, erscheint zusätzlich der Tab "Katalog". Prüfen Sie im Tab "Metadaten" besonders, ob die Lizenzangabe Ihren Vorstellungen entspricht.

### Tab Optionen [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-8321)" }](https://track.frentix.com/issue/OO-8321)

Im Tab "Optionen" legen Sie fest, wie Teilnehmende den Test durchlaufen: wie viele Versuche sie haben, was ihnen während des Tests angezeigt wird und was sie nach dem Abschluss zu sehen bekommen.

!!! info "Wichtig"
    Binden Sie den Test in einen [Kurs](Tests_at_course_level.de.md) ein, übernimmt der Kursbaustein Test die Einstellungen aus dem Tab "Optionen". Bei Bedarf passen Sie sie im Kurseditor im Kursbaustein in den Tabs "Test-Konfiguration" und "Optionen" an. Ist dort "Konfiguration von Lernressource übernehmen" gewählt, gelten die Einstellungen des Tests, mit "Konfiguration anpassen" gelten die Einstellungen des Kursbausteins.

    Ob die Ergebnisse auf der Startseite des Tests im Kurs erscheinen, legen Sie ebenfalls im Kurs fest, siehe [Resultate auf Test-Startseite anzeigen](Course_Element_Test/Test_Setup.de.md#show_results_on_homepage).

#### Standardeinstellungen {: #default_settings}

Mit den Standardeinstellungen setzen Sie alle Optionen dieses Tabs in einem Schritt auf typische Werte für einen summativen oder einen formativen Test. Wählen Sie in der Auswahlliste "Profil wählen..." den Eintrag "Summativ (scharfe Prüfung)" oder "Formativ (Übungstest)" und klicken Sie auf "Konfiguration übernehmen". Danach passen Sie einzelne Optionen weiterhin selbst an. Gespeichert sind die Werte erst mit "Speichern".<br>
![Auswahlliste "Profil wählen..." und Button "Konfiguration übernehmen": Damit übernehmen Sie die Standardeinstellung für summative oder formative Tests](assets/test_settings_default_settings_v1_de.png){ class="shadow lightbox" title="Standardeinstellungen im Tab Optionen · 2026.12.04" }

#### Anzahl der Testversuche einschränken {: #limit_attempts}

Aktivieren Sie diese Option, um festzulegen, wie oft Teilnehmende den Test durchlaufen dürfen. Tragen Sie im Feld "Max. Anzahl Versuche" die gewünschte Anzahl ein. Das gleichnamige Feld im Testeditor zählt etwas anderes: wie oft Teilnehmende ihre Antwort auf eine einzelne Frage speichern dürfen, siehe [Test konfigurieren](Configure_tests.de.md#expert).

#### Erster bestandener Lösungsversuch zählt {: #block_after_success}

Haben Teilnehmende den Test bestanden, können sie ihn nicht noch einmal durchführen.

#### Anonyme Benutzer:innen (Gäste) erlauben {: #guest}

Personen ohne OpenOlat-Konto können den Test ebenfalls absolvieren, wenn der Kurs ein Angebot der Art "Gastzugang" hat, siehe [Gastzugang](../basic_concepts/guest_access.de.md#course_level). Ist "Unterbrechen erlauben" angekreuzt, können auch Gäste den Test unterbrechen. Fortsetzen können sie ihn nur, solange sie als Gast angemeldet bleiben. Nach dem Abmelden beginnt ein neuer Testversuch. Gäste erhalten keine Bewertung im Kurs und erscheinen nicht im Bewertungswerkzeug. Nach dem Abschluss sehen sie keine Resultate und erhalten keine Testquittung. Ihre abgeschlossenen Testversuche zeigen die Teststatistiken des Kurses unter `Kurs > Administration > Teststatistiken`, wenn Sie dort den Schalter "Anonyme Benutzer:innen" einschalten, siehe [Teststatistiken](Statistics_Test.de.md#counted_runs). Je Anmeldung als Gast zählt nur der letzte Testversuch, und nur, wenn er abgeschlossen ist.

#### Nur Modul anzeigen, LMS ausblenden {: #hide_lms}

Mit dieser Option verhindern Sie, dass Teilnehmende während des Tests andere Funktionen von OpenOlat aufrufen. OpenOlat blendet die übrige Oberfläche aus und zeigt sie erst nach dem Beenden des Tests wieder an.

#### Fragetitel anzeigen {: #show_question_titles}

Markieren Sie die Checkbox, um den Teilnehmenden die Titel der Fragen anzuzeigen. Sind die Titel ausgeblendet, aber die Menu-Navigation angezeigt, erscheint dort ein anonymisierter Titel.

#### Menu-Navigation anzeigen {: #show_menu}

Ist die Checkbox markiert, sehen die Teilnehmenden neben den Fragen die Menu-Navigation mit allen Fragen des Tests. Wie die Teilnehmenden zu einer anderen Frage gelangen, hängt zudem von der Einstellung "Navigation" im [Testeditor](Configure_tests.de.md#expert) ab:<br>
Bei "Nicht linear" erscheint nach "Antwort speichern" automatisch die nächste Frage. Zeigt die Frage ein Feedback, bleibt sie stehen, und die Teilnehmenden gehen mit dem Button "Nächste Frage" weiter. Eine andere Frage wählen sie in der Menu-Navigation. Ist die Menu-Navigation ausgeschaltet, führt der Button "Menu-Navigation Test" unterhalb der Frage auf eine Übersicht der Fragen, aus der sie eine andere Frage wählen.<br>
Bei "Linear" bleibt die Frage nach "Antwort speichern" stehen. Solange die Einstellung "Anzahl Versuche einschränken" im Testeditor weitere Abgaben zulässt, ändern die Teilnehmenden ihre Antwort dort noch. Mit dem Button "Nächste Frage" gehen sie weiter und können nicht zu früheren Fragen zurück. Die Menu-Navigation zeigt die Fragen dann nur an, ein Klick darauf öffnet keine Frage. Ob "Nächste Frage" schon vor dem Speichern erscheint, hängt von der Option "Fragen überspringen erlauben" im Testeditor ab.

#### Persönliche Notizen {: #notes}

Sie können den Teilnehmenden erlauben, während des Tests persönliche Notizen zu erstellen, die nach Abschluss des Tests nicht mehr zur Verfügung stehen.

#### Anzahl Fragen und Fortschritt im Test anzeigen {: #question_progress}

Markieren Sie die Checkbox, um den Teilnehmenden die Anzahl Fragen anzuzeigen.

#### Anzahl Punkte und Punktestand im Test anzeigen {: #score_progress}

Markieren Sie die Checkbox, um den Teilnehmenden ihre momentane Punktezahl im Testverlauf anzuzeigen.

#### Max. Punkte der Frage anzeigen {: #max_score_question}

Ist die Checkbox markiert, werden die maximal erreichbaren Punkte pro Frage im Test angezeigt.

#### Unterbrechen erlauben {: #allow_suspend}

Ist die Checkbox angekreuzt, können Teilnehmende den Test unterbrechen. OpenOlat speichert dabei die bisherigen Antworten, und die Teilnehmenden beantworten die übrigen Fragen später.

#### Abbrechen erlauben {: #allow_cancel}

Ist die Checkbox angekreuzt, sehen die Teilnehmenden den Button "Test abbrechen". Damit beenden sie den Test und verwerfen alle Antworten dieses Testversuchs, auch die bereits mit "Antwort speichern" gesicherten. Ein abgebrochener Test zählt nicht als Versuch (siehe [Anzahl der Testversuche einschränken](#limit_attempts)), die Teilnehmenden können ihn neu starten.

#### Testquittung erstellen {: #digital_signature}

Ist die Option angekreuzt, erstellt OpenOlat nach dem Beenden des Tests eine Testquittung als XML-Datei. Mit ihr lässt sich das Testresultat verifizieren. Die Teilnehmenden laden sie in der Zeile "Testquittung" herunter. Die Option erscheint nur, wenn Systemadministrator:innen die [Testquittung eingeschaltet](../../manual_admin/administration/e-Assessment_Test.de.md#tab_QTI) haben. Erstellt wird die Testquittung nur, wenn dort auch ein Zertifikat für die Signatur hinterlegt ist.<br>
Ist "Testquittung erstellen" angekreuzt, erscheint zusätzlich die Option "Testquittung per Mail schicken". Ist auch sie angekreuzt, erhalten die Teilnehmenden die Testquittung zusätzlich als Anhang einer E-Mail.<br>
![Markierte Zeile "Testquittung" mit dem Link "Herunterladen" und dem Erstellungsdatum, darüber Anzahl Versuche, Punktzahl und Status](assets/Testquittung_DE.png){ class="shadow lightbox" title="Leistungsübersicht eines abgeschlossenen Tests" }

#### Feedbacks anzeigen {: #show_feedbacks}

Ist die Checkbox angekreuzt, sehen die Teilnehmenden während des Tests die Feedbacks. Das gilt für die Feedbacks aller Fragen und für das Feedback, das Sie auf der Ebene des Tests hinzufügen. Ohne Häkchen zeigt OpenOlat keine Feedbacks an. Die einzelnen Feedbacks legen Sie im Testeditor fest.

#### Resultate nach Abgabe des Tests anzeigen {: #results}

Ist die Checkbox angekreuzt, sehen die Teilnehmenden nach dem Beenden des Tests ihr Resultat. Was sie sehen, wählen Sie darunter unter "Übersicht Resultate":<br>
**Testzusammenfassung**: eine Zusammenfassung des gesamten Tests, mit Punkten und Bestanden/Nicht bestanden.<br>
**Sektionszusammenfassung**: eine Zusammenfassung je Sektion.<br>
**Fragezusammenfassung**: eine Zusammenfassung je Frage.<br>
**Antwort, von Teilnehmer:in abgegeben**: jede Frage zusammen mit der Antwort der teilnehmenden Person.<br>
**Lösung**: jede Frage zusammen mit der korrekten Lösung. Ist im Tab "Feedback" einer Frage eine korrekte Lösung hinterlegt, erscheint auch sie.

[Zum Seitenanfang ^](#test_settings)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Test: Administration >](Test_administration/index.de.md)<br>
[Tests auf Kursebene >](Tests_at_course_level.de.md)<br>
[Test einrichten >](Course_Element_Test/Test_Setup.de.md)<br>
[Test konfigurieren >](Configure_tests.de.md)<br>
[Rollen und Rechte: Gastzugang >](../basic_concepts/guest_access.de.md)<br>
[Teststatistiken >](Statistics_Test.de.md)<br>
[e-Assessment Administration: Test >](../../manual_admin/administration/e-Assessment_Test.de.md)

**Weiterführend**<br>
[Wie gehe ich vor, wenn ich einen Test erstelle? >](../../manual_how-to/test_creation_procedure/test_creation_procedure.de.md)<br>
[Testeditor >](Test_editor_QTI_2.1/index.de.md)

[Zum Seitenanfang ^](#test_settings)