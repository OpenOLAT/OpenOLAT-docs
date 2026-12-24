# Kursbaustein "SCORM 1.2" {: #course_element_scorm}

## Steckbrief {: #profile}

Name | SCORM 1.2
---------|----------
Icon | :o_icon_o_scorm_icon:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Integration von SCORM-Paketen, die mit anderen Autorenwerkzeugen erstellt wurden
Bewertbar | ja
Spezialität / Hinweis |

Mit dem Kursbaustein "SCORM 1.2" binden Sie interaktive Lerninhalte in einen Kurs ein, die mit einem anderen Autorenwerkzeug erstellt sind. SCORM steht für "Sharable Content Object Reference Model" und ist ein standardisiertes Format für interaktive E-Learning-Module. OpenOlat unterstützt die Version SCORM 1.2. Das SCORM-Paket erstellen Sie ausserhalb von OpenOlat. Die Lernressource mit dem Lerninhalt heisst ebenfalls "SCORM 1.2". [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9345)" }](https://track.frentix.com/issue/OO-9345){:target="_blank"}

Im Kurs öffnen Teilnehmende den Lerninhalt mit "Lernmodul starten". Soll er ohne diesen Klick starten, schalten Sie im Kurseditor die Option [Inhalt automatisch starten](#skip_launch_page) ein.

![Vor dem ersten Versuch sehen Teilnehmende, dass sie noch keine Punkte haben, und öffnen das SCORM-Paket mit "Lernmodul starten"](assets/course_element_scorm_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein SCORM 1.2 aus Sicht der Teilnehmenden · 2026.12.24" }

!!! warning "SCORM für das Lernen, der Kursbaustein Test für Prüfungen"
    SCORM eignet sich für die Wissensvermittlung und für Übungen, die Teilnehmende allein bearbeiten. Das Resultat aus SCORM, also Punkte oder "Bestanden", bildet den Lernstand ab. Das SCORM-Paket läuft vollständig im Browser der Teilnehmenden: Wer technisch versiert ist, kann dort Antworten einsehen und das übertragene Resultat verändern. Wir empfehlen deshalb, Prüfungen und Zertifizierungen ausschliesslich mit dem [Kursbaustein "Test"](Course_Element_Test/index.de.md) durchzuführen.

## Ansicht als Betreuer:in {: #coach_view}

Als Betreuer:in sehen Sie im Kurs, wie weit die Teilnehmenden sind. Rufen Sie den Kursbaustein auf, stehen über seiner Ansicht mehrere Schaltflächen nebeneinander: die Segmente "Übersicht", "Teilnehmer:innen" und "Vorschau". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Den Stand der Teilnehmenden zeigen "Übersicht" und "Teilnehmer:innen", "Vorschau" öffnet den Lerninhalt.

![Rolle Betreuer:in gewählt, Segmente Übersicht, Teilnehmer:innen und Vorschau, die Übersicht zeigt Bestanden, Nicht bestanden und die Verteilung der Punkte](assets/course_element_scorm_coach_v3_de.png){ class="shadow lightbox" title="Kursansicht des Kursbausteins SCORM 1.2 · 2026.10.09" }

Im Segment "Teilnehmer:innen" öffnet ein Klick auf eine Person ihre Bewertung. Über der Bewertung zeigt eine Liste, welche Daten das SCORM-Paket für diese Person übermittelt hat, mit dem aktuellen Stand jedes Kapitels (SCO, Sharable Content Object). Was die Liste zeigt, beschreibt der Abschnitt [Details eines SCORM-Kursbausteins](Assessment_of_course_modules.de.md#scorm_details). [:octicons-tag-16:{ title="ab Release 20.3.11 / 21.0.6 / 21.1.1 (OO-9935)" }](https://track.frentix.com/issue/OO-9935)

Ist im Kurseditor unter "Resultat aus SCORM übertragen" die Option "Nicht übertragen" gewählt, öffnet der Kursbaustein direkt den Lerninhalt.

[Zum Seitenanfang ^](#course_element_scorm)

---

## Ansicht als Besitzer:in {: #owner_view}

Als Besitzer:in richten Sie direkt in der Kursansicht Erinnerungen ein. Rufen Sie den Kursbaustein im Kurs auf, steht dafür neben den Segmenten der Betreuer:innen zusätzlich das Segment "Erinnerungen".

![Rolle Besitzer:in gewählt, zusätzliches Segment Erinnerungen neben Übersicht, Teilnehmer:innen und Vorschau](assets/course_element_scorm_owner_v3_de.png){ class="shadow lightbox" title="Kursansicht des Kursbausteins SCORM 1.2 · 2026.10.09" }

[Zum Seitenanfang ^](#course_element_scorm)

---

## Bearbeitung im Editor {: #editor}

Als Besitzer:in des Kurses erstellen und bearbeiten Sie den Kursbaustein "SCORM 1.2" wie alle anderen Kursbausteine im Kurseditor: `Kurs > Administration > Kurseditor`. Anschliessend konfigurieren Sie ihn in den Tabs.

### Tab "Lerninhalt" {: #editor_tab_learning_content}

Im Tab "Lerninhalt" wählen Sie das SCORM-Paket aus und bestimmen, wie es den Teilnehmenden angezeigt wird und ob seine Resultate in die Bewertung einfliessen. Der Tab gliedert sich in die Bereiche "SCORM", "Einstellungen" und "Konfiguration Bewertung".

![Eingebundenes SCORM-Paket mit den Buttons "Vorschau" und "Ersetzen", "Erreichbare Punkte" zeigt den Wert 20 aus dem Bereich "Konfiguration Bewertung", dazwischen der Bereich "Einstellungen"](assets/course_element_scorm_tab_learning_content_v5_de.png){ class="shadow lightbox" title="Kurseditor, SCORM 1.2, Tab Lerninhalt · 2026.12.24" }

#### SCORM {: #scorm }

Solange Sie kein SCORM-Paket ausgewählt haben, zeigt der Bereich "SCORM" den Hinweis "Noch kein SCORM-Paket ausgewählt" und bietet zwei Wege an:<br>
**Auswählen:** Sie verbinden den Kursbaustein mit einem SCORM-Paket, das bereits als Lernressource besteht.<br>
**Import:** Sie laden ein neues SCORM-Paket als ZIP-Datei direkt im Kursbaustein hoch. OpenOlat legt daraus eine neue Lernressource "SCORM 1.2" an.<br>
Mit "Auswählen" öffnet sich der Dialog "SCORM-Paket auswählen". Er zeigt zuerst die Ansicht "Meine SCORM-Pakete" mit allen SCORM-Paketen, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines SCORM-Pakets und dann auf "Auswählen", um das Paket dem Kursbaustein zuzuordnen. Welche SCORM-Pakete die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).<br>
Ist ein SCORM-Paket ausgewählt, zeigt der Bereich seinen Titel. Haben Sie unter "Konfiguration Bewertung" [Maximal erreichbare Punkte](#maximum_score) eingetragen, steht dieser Wert unter "Erreichbare Punkte". "Vorschau" öffnet das Paket so, wie Teilnehmende es sehen. Mit "Ersetzen" wählen Sie ein anderes SCORM-Paket aus, über den Pfeil daneben laden Sie eines mit "Import" hoch.

!!! note "Importieren"
    SCORM-Pakete importieren Sie auch im Autorenbereich, siehe [Aktionen im Autorenbereich > Importieren](../area_modules/authoring_new_course.de.md#lernressourcen-importieren).

#### Modul anzeigen {: #display_module }

Sie haben 4 Varianten zur Auswahl:<br>
**Modul innerhalb OpenOlat anzeigen:**<br>
OpenOlat zeigt zusätzlich zum SCORM-Modul oben die Hauptnavigation an.<br>
**Nur Modul anzeigen:**<br>
OpenOlat blendet beim Öffnen des Kursbausteins die Hauptnavigation aus und zeigt das SCORM-Modul im ganzen Browserfenster.<br>
**Modul im Vollbildmodus anzeigen:**<br>
\- Das Modul nimmt den gesamten Platz ein<br>
\- Alle Navigationselemente, ausser "Zurück"-Link zum Kurs, werden ausgeblendet<br>
\- Geeignet für Module mit einem einzigen "Sharable Content Object"<br>
**Modul im Vollbildmodus anzeigen, ohne "Zurück"-Link:** <br>
\- Das Modul nimmt den gesamten Platz ein<br>
\- Alle Navigationselemente werden ausgeblendet<br>
\- "Zurück"-Link zum Kurs steht nicht zur Verfügung<br>
\- Geeignet für Module mit einem einzigen "Sharable Content Object" und eigener Navigation<br>
Ein "Sharable Content Object" (SCO) ist ein Kapitel des Pakets. Wie viele SCO ein Paket enthält, zeigt sein Modul-Menü. Die Felder "Modul-Menü anzeigen" und "Modul-Navigationsbuttons anzeigen" erscheinen bei den ersten beiden Varianten.

#### Modul-Menü anzeigen {: #show_module_menu }

Ist diese Checkbox markiert, zeigt OpenOlat links das Menü des SCORM-Pakets an. Dieses Menü listet die SCO des Pakets und ersetzt das Kursmenü, solange der SCORM-Inhalt geöffnet ist. Viele SCORM-Inhalte bringen eine eigene Navigation mit. In diesem Fall können Sie das Modul-Menü ausblenden, damit der SCORM-Inhalt mehr Platz erhält. Verlassen die Teilnehmenden den SCORM-Inhalt mit "Zurück", erscheint wieder das Kursmenü.

#### Modul-Navigationsbuttons anzeigen {: #show_module_navigation_buttons }

Besteht ein SCORM-Lerninhalt aus mehreren SCO, wechseln die Teilnehmenden mit zwei Buttons zwischen den SCO. OpenOlat zeigt die Buttons mit dieser Option rechts über und unter dem Inhalt als Pfeilsymbole mit den Tooltips "Zurück" und "Weiter".

#### Inhalt automatisch starten {: #skip_launch_page }

Mit dieser Option startet der SCORM-Inhalt sofort, sobald Teilnehmende den Kursbaustein im Kursmenü wählen. Ohne diese Option zeigt OpenOlat zuerst eine Startseite, auf der Teilnehmende den Inhalt mit "Lernmodul starten" öffnen.

#### Modul automatisch schliessen, wenn beendet {: #close_module_on_finish }

OpenOlat schliesst den SCORM-Lerninhalt automatisch, sobald das SCORM-Paket das Ende der Bearbeitung meldet, und die Teilnehmenden kehren in die Kursansicht zurück.

#### Konfiguration Bewertung {: #assessment_configuration }

Hier bestimmen Sie, ob das Resultat aus dem SCORM-Paket in die Bewertung zählt und wie viele Versuche Teilnehmende haben.<br>
Sind für den Kursbaustein bereits Bewertungen vorhanden, zeigt OpenOlat die Einstellungen unter "Konfiguration Bewertung" schreibgeschützt an, die das Bewertungsergebnis verändern. Bearbeitbar bleiben "Reduzieren von Punkten bei erneutem Versuch verhindern", "Lösungsversuche nur zählen, wenn Punkte übertragen werden" und "Maximale Anzahl Lösungsversuche" sowie die Bereiche "SCORM" und "Einstellungen". Mit "Bearbeitungsmodus aktivieren" machen Sie die übrigen Einstellungen wieder bearbeitbar, siehe [Schreibschutz der Bewertungskonfiguration](Course_Elements/index.de.md#assessment_config_read_only). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

#### Resultat aus SCORM übertragen {: #transfer_score }

SCORM-Pakete können ein Resultat an OpenOlat übertragen, zum Beispiel Punkte oder den Status "passed". Hier bestimmen Sie, welches Resultat OpenOlat in die Bewertung übernimmt. Welche Daten Ihr Paket nach einem Durchgang übermittelt hat, zeigt mit "Score übertragen" oder "Passed übertragen" die Liste [Details eines SCORM-Kursbausteins](Assessment_of_course_modules.de.md#scorm_details).<br>
**Nicht übertragen:** Der Kursbaustein läuft als reiner Lerninhalt. Auf der Startseite wählen Teilnehmende zwischen "Lernstand in Modul speichern" und "Vorschau Modus, ohne Lernstandsspeicherung" und öffnen den Inhalt mit "Lernmodul starten". Unter "Konfiguration Bewertung" folgt nur noch das Feld "Maximale Anzahl Lösungsversuche".<br>
**Score übertragen:** OpenOlat zählt die Punkte aller SCO des Pakets zusammen und übernimmt die Summe in die Bewertung.<br>
**Passed übertragen:** Der Kursbaustein zeigt nur den Status. "Bestanden" gilt, sobald jedes SCO des Pakets den Status "passed" gemeldet hat. Überträgt das Paket einen anderen Status, zum Beispiel "completed", gilt "Nicht bestanden". Es folgen nur noch die Felder "Bei Kurs-Bewertung berücksichtigen" (in Lernpfadkursen) und "Maximale Anzahl Lösungsversuche". Die Felder "Maximal erreichbare Punkte", "Notwendige Punktzahl für 'bestanden'", "Reduzieren von Punkten bei erneutem Versuch verhindern" und "Lösungsversuche nur zählen, wenn Punkte übertragen werden" gehören zur Option "Score übertragen".

#### Maximal erreichbare Punkte {: #maximum_score }

Damit Teilnehmende ihr Resultat einordnen können, zeigt OpenOlat neben den erreichten Punkten das Maximum. Geben Sie hier als Ganzzahl zwischen 0 und 100 ein, wie viele Punkte das SCORM-Paket höchstens vergibt. Ohne Eintrag gilt 100. Überträgt das Paket mehr Punkte als dieses Maximum, übernimmt OpenOlat sie unverändert, auch in die Kurs-Bewertung. Vergibt das Paket sehr viel mehr Punkte als die übrigen Kursbausteine, gleichen Sie sein Gewicht mit dem [Skalierungsfaktor für Kurs-Bewertung](#score_scaling) aus.

#### Notwendige Punktzahl für 'bestanden' {: #score_needed_to_pass }

Überträgt das SCORM-Paket einen Score (eine Punktzahl) an OpenOlat, legen Sie hier mit einem ganzzahligen Wert fest, wie viele Punkte für das Bestehen des Kursbausteins nötig sind.

#### Reduzieren von Punkten bei erneutem Versuch verhindern {: #prevent_decreasing_score }

Mit dieser Option zählt das beste Resultat: OpenOlat übernimmt die Punkte eines neuen Versuchs, wenn sie höher sind als die gespeicherten. Sonst gilt das bisherige Resultat weiter. Ist die Checkbox nicht markiert, zählt der letzte Versuch: Seine Punkte ersetzen das bisherige Resultat, auch wenn sie tiefer sind. Standardmässig ist die Checkbox markiert. Das Feld erscheint, wenn unter "Resultat aus SCORM übertragen" die Option "Score übertragen" gewählt ist.

#### Bei Kurs-Bewertung berücksichtigen {: #include_in_course_assessment }

Dieser Schalter bestimmt, ob das Bestehen des Kursbausteins und die eventuell hier erreichten Punkte in die Gesamtbewertung des Kurses einfliessen. In Lernpfadkursen erscheint der Schalter, sobald unter "Resultat aus SCORM übertragen" die Option "Score übertragen" oder "Passed übertragen" gewählt ist. In herkömmlichen Kursen legen Sie im [Kursbaustein "Struktur"](Course_Element_Structure.de.md) fest, welche Kursbausteine in die Gesamtbewertung zählen.

#### Skalierungsfaktor für Kurs-Bewertung [:octicons-tag-16:{ title="ab Release 18.2.0 (OO-7378)" }](https://track.frentix.com/issue/OO-7378) {: #score_scaling }

Mit dem Skalierungsfaktor bestimmen Sie, wie stark die Punkte aus dem SCORM-Paket im Vergleich zu den übrigen Kursbausteinen zählen. OpenOlat multipliziert die Punkte für die Kurs-Bewertung mit diesem Faktor: Mit dem Faktor 0.5 zählen 80 Punkte als 40 Punkte. Geben Sie den Faktor als Bruch oder Zahl ein, zum Beispiel 1/2, 1/3, 2 oder 0.5. Das Feld erscheint in Lernpfadkursen, wenn in den Kurseinstellungen die Punkteberechnung "Summe mit Gewichtung" gewählt ist. Im Kursbaustein muss dazu "Score übertragen" gewählt und "Bei Kurs-Bewertung berücksichtigen" eingeschaltet sein. Mehr dazu unter [Kursbewertung mit Punkten: Summe mit Gewichtung](Course_Settings_Assessment/index.de.md#evaluation_with_points_weighting).

#### Lösungsversuche nur zählen, wenn Punkte übertragen werden {: #count_attempts_if_score_transferred }

Standardmässig zählt OpenOlat jeden Start des SCORM-Lerninhalts als Lösungsversuch. Diese Option wirkt zusammen mit "Reduzieren von Punkten bei erneutem Versuch verhindern": Sind beide Checkboxen markiert, zählt ein Versuch erst, wenn das SCORM-Paket höhere Punkte überträgt als die gespeicherten. So behalten Teilnehmende ihre erlaubten Versuche, wenn sie den Lerninhalt nur kurz öffnen. Ist nur diese Checkbox markiert, zählt jeder Start. Ob die Punkte schon während der Bearbeitung oder erst am Ende eintreffen, bestimmt das SCORM-Paket. Das Feld erscheint, wenn unter "Resultat aus SCORM übertragen" die Option "Score übertragen" gewählt ist.

#### Maximale Anzahl Lösungsversuche {: #max_attempts }

Im Drop-down-Menü legen Sie fest, wie viele Lösungsversuche für diesen SCORM-Kursbaustein zugelassen sind (unbegrenzt oder Werte zwischen 1 und 20). Haben Teilnehmende alle Versuche aufgebraucht, zeigt die Startseite statt des Buttons "Lernmodul starten" den Hinweis "Die maximale Anzahl an Versuchen wurde erreicht.". Ist "Inhalt automatisch starten" markiert, öffnet sich in diesem Fall ebenfalls die Startseite mit dem Hinweis.

[Zum Seitenanfang ^](#course_element_scorm)

---


<a id="layout"></a>

### Tab "Anzeige Inhalt" [:octicons-tag-16:{ title="ab Release 9.0.0 (OO-619)" }](https://track.frentix.com/issue/OO-619) {: #editor_tab_display_content}

Im Tab "Anzeige Inhalt" bestimmen Sie, wie OpenOlat den SCORM-Inhalt im Kurs darstellt. Im Anzeigemodus "Standard" sind die Felder "JavaScript hinzufügen", "Glossarbegriffe einbinden" und "Layout anpassen" nicht wählbar, sie greifen erst im Modus "Optimiert für OpenOlat".

Ist in der Serverkonfiguration eine [Inhaltsdomäne](../basic_concepts/Content_Domain.de.md) (separate Adresse für Inhalte) eingerichtet, liefert OpenOlat den Inhalt darüber aus, in beiden Anzeigemodi. In diesem Tab stellen Sie dafür nichts ein. Skripte im Inhalt erhalten so keinen Zugriff auf die OpenOlat-Sitzung, also auf die Anmeldung der Person, die den Inhalt öffnet. Das SCORM-Paket funktioniert dabei mit allen seinen Skripten. [:octicons-tag-16:{ title="ab Release 21.0 (OO-7612)" }](https://track.frentix.com/issue/OO-7612){:target="_blank"}

![Anzeigemodus Standard gewählt, JavaScript, Glossar und Layout dadurch nicht wählbar, Höhe und Zeichensatz Inhalt auf Automatisch](assets/course_element_scorm_tab_display_content_v3_de.png){ class="shadow lightbox" title="Tab Anzeige Inhalt im Kurseditor · 2026.10.08" }

#### Standardwerte übernehmen {: #use_standard_configuration }

Die Anzeige eines SCORM-Pakets legen Sie an zwei Orten fest: in den Einstellungen der Lernressource im [Tab "Layout"](SCORM_Administration.de.md#tab_layout) und hier im Kursbaustein. Mit "Standardwerte übernehmen" wählen Sie, welche Einstellungen im Kurs gelten:<br>
**Aus Layouteinstellungen der Lernressource übernehmen:** Der Kursbaustein zeigt das SCORM-Paket so, wie es in den Einstellungen der Lernressource festgelegt ist. Die Felder darunter zeigen diese Werte und lassen sich hier nicht ändern.<br>
**Anpassen:** Sie legen die Felder darunter für diesen Kursbaustein selbst fest. Die Einstellungen gelten nur hier, die Lernressource und andere Kurse, die sie verwenden, bleiben unverändert.<br>
Sieht ein SCORM-Inhalt im Kurs anders aus als beim direkten Öffnen der Lernressource, prüfen Sie diese Auswahl: Mit "Anpassen" gelten im Kurs eigene Werte. Das Feld "Standardwerte übernehmen" erscheint, wenn für das eingebundene SCORM-Paket Layouteinstellungen der Lernressource gespeichert sind, zum Beispiel nach dem Speichern im Tab "Layout" der Lernressource. Fehlt das Feld, gelten die Felder des Kursbausteins.

#### Anzeigemodus {: #display_mode }

Wählen Sie den Modus "Standard", um die Ressource unverändert anzuzeigen. Dieser Modus ist geeignet für Ressourcen, bei denen es im Modus "Optimiert für OpenOlat" zu Anzeigeproblemen kommt. Bei SCORM-Lerninhalten ist der Modus "Standard" empfohlen, denn auf die Gestaltung des SCORM-Inhalts (Seitenverhältnis usw.) hat OpenOlat keinen Einfluss.<br>
Wählen Sie den Modus "Optimiert für OpenOlat", wenn Sie<br>
\- das Kurslayout in der Seite einbinden und auf den SCORM-Inhalt anwenden wollen,<br>
\- eine JavaScript-Bibliothek verwenden möchten,<br>
\- das OpenOlat-Glossar auf dieser Seite anwenden wollen<br>
\- oder die Höhe der Seite automatisch berechnet werden soll.

#### JavaScript hinzufügen {: #embed_javascript }

Um die Funktionen des Anzeigemodus "Optimiert für OpenOlat" nutzen zu können, muss die JavaScript-Bibliothek "jQuery" aktiviert sein. Wenn es zu Anzeigeproblemen mit Ihren Inhalten kommt, wählen Sie keine Bibliothek.

#### Glossarbegriffe einbinden {: #embed_glossary_terms }

Wählen Sie diese Option, damit OpenOlat Glossarbegriffe im Inhalt hervorheben kann, falls Sie in Ihrem Kurs ein Glossar konfiguriert haben. Diese Option setzt die Verwendung der JavaScript Bibliothek "jQuery" voraus.

#### Höhe Anzeigefläche {: #display_height }

In diesem Drop-down-Menü bestimmen Sie die Höhe der Fläche zur Inhaltsanzeige: "Automatisch" passt sie an die jeweilige Fensterhöhe an, oder Sie wählen einen festen Wert. Die Einstellung "Automatisch" funktioniert besser, wenn JavaScript eingebunden ist.

#### Layout anpassen {: #adapt_layout }

Wählen Sie die Option "OpenOlat Stylesheets", um das in OpenOlat und im Kurs definierte Layout in Ihre Seite zu übernehmen (Schriftart, Farben, Grösse etc.). Wenn Sie diese Anpassung nicht wünschen, wählen Sie die Option "Keine".

#### Zeichensatz Inhalt {: #content_character_set }

OpenOlat versucht, den Zeichensatz automatisch zu erkennen. Führt die Option "Automatisch" nicht zur gewünschten Anzeige, wählen Sie für den Inhalt einen vordefinierten Zeichensatz. Ist keine Kodierung angegeben, verwendet OpenOlat standardmässig den Zeichensatz ISO-8859-1.

#### Zeichensatz JavaScript {: #javascript_character_set }

Hier wählen Sie einen vordefinierten Zeichensatz für den JavaScript-Code. Standardmässig gilt derselbe Zeichensatz wie für den Inhalt.

!!! note "Hinweis"

    OpenOlat zeigt SCORM-Lerninhalte normalerweise mit einer Startseite an. Wenn ein SCORM-Lerninhalt Aufgaben und Tests beinhaltet, zeigt diese Startseite die erreichte Punktzahl und die verbleibenden Versuche, den Lerninhalt erfolgreich zu absolvieren.

[Zum Seitenanfang ^](#course_element_scorm)

---

### Tab "HighScore" [:octicons-tag-16:{ title="ab Release 11.3 (OO-2133)" }](https://track.frentix.com/issue/OO-2133) {: #editor_tab_highscore}

Im Tab "HighScore" aktivieren und konfigurieren Sie die Rangliste für diesen Kursbaustein. Die Rangliste vergleicht die Ergebnisse der Teilnehmenden und ordnet das individuelle Ergebnis im Vergleich ein. Der Tab ist nur aktiv, wenn im Tab "Lerninhalt" unter "Resultat aus SCORM übertragen" die Option "Score übertragen" oder "Passed übertragen" gewählt ist. Mit "Passed übertragen" übernimmt OpenOlat keine Punkte aus dem SCORM-Paket, deshalb sehen die Teilnehmenden in diesem Fall keine Rangliste.

!!! note "Rangliste"
    Die Einstellungen der Rangliste beschreibt der Abschnitt [Kursbausteine > Rangliste](Course_Elements/index.de.md#highscore).

[Zum Seitenanfang ^](#course_element_scorm)

---

### Tab "Erinnerungen" [:octicons-tag-16:{ title="ab Release 16.0.0 (OO-5447)" }](https://track.frentix.com/issue/OO-5447) {: #editor_tab_reminders}

Besitzer:innen des Kurses erstellen Erinnerungen im Kurseditor im Tab "Erinnerungen" oder direkt im Kurs: Rufen sie den Kursbaustein ausserhalb des Editors auf, steht ihnen dort das Segment "Erinnerungen" zur Verfügung.

Auf beiden Wegen erfassen Sie mit "Erinnerung hinzufügen" eine neue Erinnerung. Im Menü mit den drei Punkten daneben zeigt "Vorschau anzeigen", auf welche Personen die Bedingungen derzeit zutreffen, und "Versendete Erinnerungen zeigen" listet die bereits verschickten auf. Erfasste Erinnerungen erscheinen in einer Liste. Ein Klick auf das Plus-Zeichen am Anfang einer Zeile zeigt die Bedingungen der Erinnerung. In der aufgeklappten Zeile zeigt "E-Mail-Benachrichtigung anzeigen" die E-Mail, die versendet wird. Mit "Erinnerung jetzt senden" lösen Sie den Versand sofort aus.

![Button Erinnerung hinzufügen und Menü mit Vorschau und versendeten Erinnerungen, darunter eine Erinnerung mit ihren Bedingungen](assets/course_element_scorm_tab_reminders_v4_de.png){ class="shadow lightbox" title="Tab Erinnerungen im Kurseditor · 2026.10.09" }


[Zum Seitenanfang ^](#course_element_scorm)

---


### Tab "Badges" [:octicons-tag-16:{ title="ab Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #badges}

Ist in den Kurseinstellungen die Vergabe von Badges aktiviert, zeigt der Kurseditor für diesen Kursbaustein den Tab "Badges". Dort erstellen Sie einen Badge eigens für diesen Kursbaustein. Die Vergabe aktivieren Besitzer:innen des Kurses unter:<br>
`Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"`

[Zum Seitenanfang ^](#course_element_scorm)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Kursbaustein "Test" >](Course_Element_Test/index.de.md)<br>
[Bewertung von Kursbausteinen >](Assessment_of_course_modules.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Autorenbereich - Kurse und Lernressourcen erstellen >](../area_modules/authoring_new_course.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "Struktur" >](Course_Element_Structure.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)<br>
[Inhaltsdomäne >](../basic_concepts/Content_Domain.de.md)<br>
[SCORM 1.2 >](SCORM_Administration.de.md)

**Weiterführend**<br>
[Erinnerungen >](Course_Reminders.de.md)<br>
[Badges erstellen und bearbeiten >](OpenBadges/Create_and_Edit_Badges.de.md)

[Zum Seitenanfang ^](#course_element_scorm)

