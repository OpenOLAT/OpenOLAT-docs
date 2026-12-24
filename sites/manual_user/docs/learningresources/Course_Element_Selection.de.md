# Kursbaustein "Auswahl" {: #selection}


## Steckbrief {: #profile}

Name | Auswahl
---------|----------
Icon | :o_icon_o_icon_cns:
Verfügbar seit | Release 19.1
Funktionsgruppe | [Andere](Course_Elements/Other/index.de.md)
Verwendungszweck | Auswahl einer bestimmten Anzahl Kursbausteine innerhalb der Kursstruktur (Kursmenü) durch die Teilnehmer:innen
Bewertbar | nein
Spezialität / Hinweis | Der Kursbaustein ist nur in [Lernpfadkursen](Learning_path_course/index.de.md) einsetzbar.


Mit dem Kursbaustein "Auswahl" stellen sich Teilnehmende einen Teil ihres Kurses selbst zusammen, zum Beispiel zwei von vier Vertiefungsthemen. Als Besitzer:in geben Sie Kursbausteine zur Wahl vor und bestimmen, wie viele davon jede Person auswählt. Teilnehmende öffnen den Kursbaustein "Auswahl" und sehen, was zur Wahl steht und wie viele Kursbausteine sie noch wählen.

![Vor der Wahl zeigt OpenOlat vier Kursbausteine mit "Auswählen" und die Meldung, dass noch zwei auszuwählen sind; im Kursmenü steht noch keiner davon](assets/course_element_selection_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Auswahl aus Sicht der Teilnehmenden · 2026.12.24" }


## Funktionsweise {: #selection_functionality}

Die angebotenen Kursbausteine liegen im Kurs unterhalb des Kursbausteins "Auswahl", wie beim Kursbaustein "Struktur". Im Kursmenü sehen Teilnehmende davon die Kursbausteine, die sie gewählt haben. So ist das Kursmenü an dieser Stelle für jede Person anders.

[Zum Seitenanfang ^](#selection)



## Auswahl treffen (Perspektive Kursteilnehmer:in) {: #selection_participant}

**Schritt 1:**<br>
Öffnen Sie im Kursmenü den Kursbaustein vom Typ "Auswahl". Unter "Ablauf und Informationen" steht, wie viele Kursbausteine Sie wählen. Mit "Details" sehen Sie sich einen Kursbaustein vor der Wahl genauer an. Mit "Auswählen" und der Bestätigung der Rückfrage nehmen Sie ihn verbindlich in Ihr Kursmenü auf. Unter "Meine Auswahl" sehen Sie, wie viele Kursbausteine Sie noch wählen müssen.

![Nach der ersten Wahl zeigt "Meine Auswahl", dass noch ein Kursbaustein fehlt; bei den übrigen stehen weiterhin "Details" und "Auswählen"](assets/course_element_selection_participant_choose_v2_de.png){ class="shadow lightbox" title="Kursbaustein Auswahl während der Wahl · 2026.12.24" }

**Schritt 2:**<br>
Die gewählten Kursbausteine stehen nun in Ihrem Kursmenü, und Sie können sie bearbeiten. Haben Sie die verlangte Anzahl gewählt, verschwinden die Buttons "Auswählen".

![Im Kursmenü stehen unter dem Kursbaustein "Auswahl" nur die zwei gewählten Kursbausteine, die Buttons "Auswählen" sind verschwunden](assets/course_element_selection_participant_selected_v2_de.png){ class="shadow lightbox" title="Kursbaustein Auswahl nach der Wahl · 2026.12.24" }


!!! info "Wichtig"

    Ihre Wahl ist verbindlich. Benötigen Sie einen anderen Kursbaustein, setzen die Besitzer:innen oder Betreuer:innen des Kurses die Wahl für Sie zurück.


### Ansicht im Lernpfad-Werkzeug {: #selection_participant_view_in_learning_path_tool}

In der Toolbar des Kurses öffnen Sie mit "Lernpfad" die Übersicht Ihrer Kursbausteine und sehen, was Sie schon erledigt haben.

Vor der Wahl steht dort nur der Kursbaustein "Auswahl" selbst. Sobald Sie gewählt haben, erscheinen darunter Ihre gewählten Kursbausteine.

![Im Lernpfad stehen unter dem Kursbaustein "Auswahl" die zwei gewählten Kursbausteine mit Status und Durchführung "Obligatorisch"](assets/course_element_selection_participant_learningpath_v2_de.png){ class="shadow lightbox" title="Mein Lernpfad aus Sicht der Teilnehmenden · 2026.12.24" }


[Nach oben (Perspektive Kursteilnehmer:in) ^](#selection_participant)<br>
[Zum Seitenanfang ^](#selection)

---

## Auswahl einrichten (Perspektive Kursbesitzer:in) {: #selection_setup}

### Kursbaustein einfügen {: #selection_setup_add_element}

Klicken Sie im Kurseditor auf "Kursbausteine einfügen" und wählen Sie den Kursbaustein "Auswahl" (siehe [Kurseditorwerkzeuge](Using_additional_Course_Editor_Tools.de.md)).

### Auswählbare Kursbausteine hinzufügen {: #selection_setup_capture_topics}

Ziehen Sie im Kurseditor weitere Kursbausteine auf den Kursbaustein "Auswahl", damit sie ihm untergeordnet werden. Zur Wahl stehen die Kursbausteine, die direkt unter dem Kursbaustein "Auswahl" liegen.


### Tab "Lernpfad" {: #selection_setup_tab_learning_path}

Unter "Durchführung" bestimmen Sie, ob der Kursbaustein "Auswahl" für Teilnehmende obligatorisch oder freiwillig ist oder ausgeblendet bleibt ("Ausgenommen"). Dieselbe Durchführung gilt später für die Kursbausteine, die eine Person wählt. Für einzelne Personen oder Gruppen legen Sie bei Bedarf [Ausnahmen](Learning_path_course_Course_editor.de.md#exceptions) fest.

Erledigt ist der Kursbaustein "Auswahl", sobald eine Person die verlangten Kursbausteine gewählt und erledigt hat. Dieses "Erledigungskriterium" ist vorgegeben.


### Tab "Lernpfad" der untergeordneten Kursbausteine {: #selection_setup_tab_learning_path_assigned_elements}

Die Kursbausteine unterhalb eines Kursbausteins "Auswahl" tragen im Kurseditor immer die Durchführung "Ausgenommen". Deshalb sind sie im Kursmenü der Teilnehmenden zu Beginn ausgeblendet.

![Bei einem untergeordneten Kursbaustein ist die Durchführung "Ausgenommen" vorgegeben und nicht änderbar](assets/course_element_selection_subordinate_path_v2_de.png){ class="shadow lightbox" title="Kurseditor, untergeordneter Kursbaustein, Tab Lernpfad · 2026.12.24" }

Wählt eine Person einen Kursbaustein aus, ändert OpenOlat die Durchführung für diese Person automatisch.


### Tab "Konfiguration" {: #selection_setup_tab_config}

Hier bestimmen Sie, wie viele der untergeordneten Kursbausteine jede Person auswählt.

`Kurs > Administration > Kurseditor > Kursbaustein "Auswahl" > Tab "Konfiguration"`

Geben Sie die Anzahl im Pflichtfeld "Auswahl pro Teilnehmer:in" ein und klicken Sie auf "Speichern". In einem neuen Kursbaustein steht dort der Wert 3. Liegen weniger Kursbausteine unter der Auswahl als verlangt, warnt der Kurseditor. Fügen Sie dann weitere Kursbausteine hinzu oder senken Sie die Anzahl. Teilnehmende sehen die Änderung, sobald Sie den Kurs [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).

![Mit dem Wert 2 im Feld "Auswahl pro Teilnehmer:in" wählt jede Person zwei der untergeordneten Kursbausteine](assets/course_element_selection_config_v2_de.png){ class="shadow lightbox" title="Kurseditor, Auswahl, Tab Konfiguration · 2026.12.24" }


[Nach oben (Perspektive Kursbesitzer:in) ^](#selection_setup)<br>
[Zum Seitenanfang ^](#selection)

---

## Auswahl betreuen (Perspektive Kursbetreuer:in) {: #selection_coaching}

### Stand der Auswahl je Person {: #selection_coaching_view_elements}

Als Betreuer:in sehen Sie auf einen Blick, wer noch wählen muss. Öffnen Sie dazu im Kursmenü den Kursbaustein "Auswahl". Das Segment "Teilnehmer:innen" listet die Teilnehmenden auf. Die Spalte "Ausgewählt" zeigt, wie viele Kursbausteine jede Person gewählt hat. Ein Warndreieck neben der Zahl bedeutet, dass die Person weitere Kursbausteine wählen muss.

Klappen Sie die Zeile einer Person mit dem Plus-Symbol auf, um ihre Kursbausteine zu sehen. Die Spalte "Durchführung" zeigt den Stand:

* **"Obligatorisch" oder "Freiwillig":** Die Person hat den Kursbaustein gewählt. Welcher der beiden Werte erscheint, hängt von der Durchführung des Kursbausteins "Auswahl" ab.
* **"Ausgenommen":** So stehen die übrigen Kursbausteine des Angebots in der Liste.

![Die Spalte "Ausgewählt" zeigt mit einem Warndreieck, wer noch wählen muss, und in der aufgeklappten Zeile zeigt "Durchführung", welche Kursbausteine gewählt sind](assets/course_element_selection_coach1_v2_de.png){ class="shadow lightbox" title="Kursbaustein Auswahl aus Sicht der Betreuung · 2026.12.24" }

Das Segment "Vorschau" zeigt den Kursbaustein so, wie Teilnehmende ihn sehen. In Ihrem eigenen Kursmenü sehen Sie immer alle Kursbausteine, die zur Wahl stehen.


### Ansicht gewählter Kursbausteine im Lernpfad-Werkzeug {: #selection_coaching_view_selected_elements}

In der Toolbar des Kurses öffnen Sie mit "Lernpfad" die Liste der Teilnehmenden und von dort den Lernpfad einer einzelnen Person.

Unter dem Kursbaustein "Auswahl" stehen die Kursbausteine, die diese Person gewählt hat. Mit "Alle Kursbausteine anzeigen" sehen Sie auch die nicht gewählten.

![Im Lernpfad einer Person stehen unter dem Kursbaustein "Auswahl" die zwei gewählten Kursbausteine, darüber schalten Sie auf "Alle Kursbausteine anzeigen" um](assets/course_element_selection_coach3_v2_de.png){ class="shadow lightbox" title="Lernpfad einer Person aus Sicht der Betreuung · 2026.12.24" }



[Nach oben (Perspektive Kursbetreuer:in) ^](#selection_coaching)<br>
[Zum Seitenanfang ^](#selection)


### Auswahl einer Person ändern oder zurücksetzen {: #selection_coaching_reset_selection}

Hat sich eine Person verwählt, können Betreuer:innen und Besitzer:innen die Auswahl ändern:

* Öffnen Sie im Kursmenü den Kursbaustein "Auswahl".
* Klappen Sie die Zeile der Person mit dem Plus-Symbol auf.
* Klicken Sie beim gewünschten Kursbaustein auf den Eintrag in der Spalte "Durchführung".
* Um einen Kursbaustein für die Person zu wählen, wählen Sie "Obligatorisch" oder "Freiwillig" und klicken Sie auf "Überschreiben".
* Um die Wahl zurückzusetzen, klicken Sie auf "Änderung löschen". Der Kursbaustein ist dann wieder "Ausgenommen", und die Person kann neu wählen. Die ganze Auswahl setzen Sie zurück, indem Sie das bei jedem gewählten Kursbaustein wiederholen.

![Ein Klick auf "Obligatorisch" öffnet das Popup, in dem Sie die Durchführung überschreiben oder die Wahl mit "Änderung löschen" zurücksetzen](assets/course_element_selection_coach_modify1_v2_de.png){ class="shadow lightbox" title="Popup aus der Spalte Durchführung · 2026.12.24" }

**Variante:**

* Öffnen Sie in der Toolbar "Lernpfad" und wählen Sie die Person.
* Klicken Sie am Ende der Zeile auf die 3 Punkte und wählen Sie "Durchführung bearbeiten". Es öffnet sich dasselbe Popup.

![Das Menü der 3 Punkte am Ende der Zeile enthält "Durchführung bearbeiten"](assets/course_element_selection_coach_modify2_v2_de.png){ class="shadow lightbox" title="Lernpfad einer Person, Menü der 3 Punkte · 2026.12.24" }


[Nach oben (Perspektive Kursbetreuer:in) ^](#selection_coaching)<br>
[Zum Seitenanfang ^](#selection)


---

## Weiterführende Informationen {: #further_information}

[Andere >](Course_Elements/Other/index.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Lernpfadkurs - Kurseditor >](Learning_path_course_Course_editor.de.md)<br>
[Wie verwende ich den Kursbaustein Auswahl? >](../../manual_how-to/course_element_selection/course_element_selection.de.md)<br>
[Kursbaustein "Struktur" >](../learningresources/Course_Element_Structure.de.md)

[Zum Seitenanfang ^](#selection)
