# Kursbaustein "Struktur" {: #course_element_structure}

## Steckbrief

Name | Struktur
---------|----------
Icon | :o_icon_o_st_icon:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Gliederung des Menüs in Kapitel, Zusammenfassung der Bewertungen frei gewählter bewertbarer Kursbausteine des Kurses
Bewertbar | ja
Spezialität / Hinweis | Generierung von automatischen Übersichten


Verwenden Sie diesen Kursbaustein, um Ihre Kursbausteine zu gliedern, zu strukturieren und/oder Bereiche klar zu trennen. Legen Sie zum Beispiel je einen Bereich für die Kommunikation, für Kursaktivitäten und für Inhalte an.

Der Kursbaustein "Struktur", im Folgenden kurz Strukturbaustein, bietet unter anderem eine automatische Übersicht über alle ihm untergeordneten Kursbausteine mit deren "Titel im Kursmenü", Titel und Beschreibungen. Zur automatischen Übersicht gehört auch eine Leistungsübersicht mit Punkten, Erfolgsstatus und Link zum [Leistungsnachweis](../personal_menu/Evidence_of_Achievements.de.md), sofern diese für den Kursbaustein oder den Kurs aktiviert sind.

Die Einstellungen des Kursbausteins legen Besitzer:innen des Kurses im Kurseditor fest: `Kurs > Administration > Kurseditor`. Betreuer:innen erreichen den Kurseditor nur, wenn ihnen im Kurs das Recht "Kurseditor" erteilt ist, siehe [Vergabe zusätzlicher Rechte](Members_management.de.md#additional_rights).

![Leistungsübersicht mit erreichten Punkten und Link zum Leistungsnachweis, darunter die Inhaltsübersicht mit dem Status je Kursbaustein](assets/course_element_structure_overview_learning_path_v1_de.png){ class="shadow lightbox" title="Automatische Übersicht des Strukturbausteins im Lernpfadkurs · 2026.11.06" }

### Das gewählte Kursformat

!!! tip "Lernpfad oder nicht?"

    Die konkreten Einstellungsmöglichkeiten sind davon abhängig, ob der Kursbaustein in herkömmlichen oder in Lernpfadkursen verwendet wird. An der Tab-Leiste des Kursbausteins erkennen Sie, welchen Kurstyp Sie vor sich haben: Ein Tab "Lernpfad" weist den Kurs als Lernpfadkurs aus, die Tabs "Sichtbarkeit", "Zugang" und "Punkte" weisen ihn als herkömmlichen Kurs aus. Hier die Tabs im Vergleich:

**Tabs in Lernpfadkursen**

![Am Tab "Lernpfad" erkennen Sie den Lernpfadkurs, daneben stehen "Titel und Beschreibung", "Layout", "Übersicht" und "HighScore"](assets/course_element_structure_tabs_learning_path_v1_de.png){ class="shadow lightbox" title="Kurseditor, Struktur, Tabs im Lernpfadkurs · 2026.12.24" }

**Tabs in herkömmlichen Kursen**

![An den Tabs "Sichtbarkeit", "Zugang" und "Punkte" erkennen Sie den herkömmlichen Kurs, daneben stehen "Titel und Beschreibung", "Layout", "Übersicht" und "HighScore"](assets/course_element_structure_tabs_conventional_v1_de.png){ class="shadow lightbox" title="Kurseditor, Struktur, Tabs im herkömmlichen Kurs · 2026.12.24" }

Einen weiteren Sonderfall stellt der oberste Eintrag im Kurseditor dar: der Kurshauptknoten. Auch er ist ein Strukturbaustein, obwohl man es ihm nicht ansieht: Er trägt das Symbol des Kurses :o_icon_o_CourseModule_icon: und nicht das Symbol des Strukturbausteins :o_icon_o_st_icon:. Er hat deshalb dieselben Tabs wie jeder andere Strukturbaustein, aber er trägt als einziger den Tab "[Erinnerungen](../learningresources/Course_Reminders.de.md)". Zudem lässt sich der Kurshauptknoten nicht löschen und nicht verschieben.

![Den Tab "Erinnerungen" finden Sie, wenn Sie links im Kursmenü zuoberst den Kurshauptknoten mit dem Kurstitel wählen](assets/course_element_structure_root_node_v1_de.png){ class="shadow lightbox" title="Kurseditor, Kurshauptknoten, Tab Erinnerungen · 2026.12.24" }

Im Kurseditor erscheinen die Tabs des Strukturbausteins in dieser Reihenfolge:

  1. "Titel und Beschreibung" und "Layout": in beiden Kurstypen gleich, beschrieben unter [Kursbausteine im Kurseditor](../learningresources/General_Configuration_of_Course_Elements.de.md).
  2. "Lernpfad" im Lernpfadkurs, oder "Sichtbarkeit" und "Zugang" im herkömmlichen Kurs. Zum Tab "Lernpfad" siehe [Einstellungen im Lernpfadkurs](#learning_path_course_settings). "Sichtbarkeit" und "Zugang" erklärt die [allgemeine Beschreibung](../learningresources/General_Configuration_of_Course_Elements.de.md#access). Den Passwortschutz des Strukturbausteins finden Sie unter [Tab Zugang](#access).
  3. "Übersicht", "Punkte" nur im herkömmlichen Kurs, und "HighScore": die Tabs des Strukturbausteins selbst, auf dieser Seite beschrieben.
  4. "Erinnerungen" nur am Kurshauptknoten, "Badges" nur bei aktivierter Badge-Vergabe.

### Tab Übersicht {: #overview}

Im Tab "Übersicht" legen Sie fest, was Teilnehmende sehen, wenn sie den Strukturbaustein öffnen. Bei "Als" stehen vier Darstellungen zur Wahl:

  * **Automatische Übersicht** listet die untergeordneten Kursbausteine auf. Unter "Übersicht" wählen Sie "Alle Kursbausteine", oder Sie bestimmen mit "Kursbausteine auswählen", welche erscheinen.
  * **Automatische Übersicht mit Vorschau** listet die untergeordneten Kursbausteine ebenfalls auf und zeigt bei einigen zusätzlich eine Vorschau. Welche Kursbausteine erscheinen, wählen Sie auch hier unter "Übersicht". Wie die Vorschau aussieht, hängt vom Kursbaustein ab. Unter "Vorschau" legen Sie fest, ob sie für alle Kursbausteine oder nur für Strukturbausteine erscheint. Teilnehmende sehen die Vorschau nur bei Kursbausteinen, zu denen sie Zugang haben.
  * **Eigene HTML-Seite** zeigt eine Informationsseite, die Sie selbst gestalten.
      * **Seite festlegen:** Sie wählen eine HTML-Seite aus dem Ablageordner, erstellen eine neue HTML-Datei oder importieren eine passende Datei. Erst wenn eine Seite gewählt ist, lässt sich der Strukturbaustein publizieren.
      * **Seite gestalten:** Im HTML-Editor von OpenOlat fügen Sie ähnlich wie beim Kursbaustein "HTML-Seite" Text und Bilder hinzu.
      * **Anzeige einstellen:** Zusätzlich erscheint der Tab "Anzeige Inhalt", in dem Sie weitere Einstellungen für HTML-Seiten festlegen.
      * **Skripte und Links:** Ist eine [Inhaltsdomäne](../basic_concepts/Content_Domain.de.md) (separate Adresse für Inhalte) eingerichtet, liefert OpenOlat die Seite darüber aus. Skripte darin erhalten so keinen Zugriff auf die OpenOlat-Sitzung. Kursinterne Links auf andere Kursbausteine funktionieren weiterhin. [:octicons-tag-16:{ title="ab Release 21.0 (OO-7612)" }](https://track.frentix.com/issue/OO-7612){:target="_blank"}
  * **Keine Übersicht, erster sichtbarer Kursbaustein aktivieren** öffnet direkt den ersten sichtbaren untergeordneten Kursbaustein.

![Vier Kursansichten zeigen, was Teilnehmende je nach Darstellung beim Klick auf den Strukturbaustein sehen](assets/course_element_structure_presentation_layout_v2_de.svg){ class="shadow lightbox" title="Die vier Darstellungen aus Sicht der Teilnehmenden · 2026.12.23" }

!!! info "Wichtig"

    Enthält Ihre eigene HTML-Seite Links zu Grafiken oder anderen Dateien im Ablageordner, setzen Sie weiter unten im Tab "Übersicht" im Abschnitt "Sicherheitseinstellungen" den Haken bei "Link in gesamten Ablageordner erlauben". Mit dem Haken bei "Betreuer:innen erlauben Seite zu editieren" bearbeiten auch Betreuer:innen die Seite, ohne Zugriff auf den Kurseditor.

Haben Sie eine der beiden automatischen Übersichten gewählt, erscheint zusätzlich die Auswahl "Layout" (früher "Anzeige in zwei Spalten"). Wählen Sie dort, ob die Kursbausteine in einer oder in zwei Spalten stehen: "Zweispaltig" zeigt mehr Kursbausteine auf einen Blick, "Einspaltig" gibt längeren Beschreibungen und Vorschauen mehr Breite. Auf schmalen Bildschirmen stehen die Kursbausteine auch bei "Zweispaltig" untereinander.

![Bei "Als" ist "Automatische Übersicht" gewählt, darunter "Alle Kursbausteine" und das Layout "Zweispaltig"](assets/course_element_structure_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Struktur, Tab Übersicht · 2026.12.24" }

Im Tab "Übersicht" ändern Sie die Darstellung jederzeit für jeden Strukturbaustein einzeln. Ein neuer Strukturbaustein startet standardmässig mit "Keine Übersicht, erster sichtbarer Kursbaustein aktivieren". Wechseln Sie zu einer automatischen Übersicht, steht "Layout" zuerst auf "Zweispaltig".

Systemadministrator:innen können für neue Strukturbausteine und für den Kurshauptknoten neuer Kurse eine andere Darstellung vorgeben, siehe [Modul Kursbausteine](../../manual_admin/administration/Modules_Course_Elements.de.md#course_element_structure). Ihre bestehenden Strukturbausteine behalten ihre Darstellung, wenn sich die Vorgabe ändert. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9874)" }](https://track.frentix.com/issue/OO-9874){:target="_blank"}

### Tab HighScore [:octicons-tag-16:{ title="ab Release 11.3 (OO-2133)" }](https://track.frentix.com/issue/OO-2133) {: #highscore}

Hier können Sie die Anzeige der Highscore-Darstellung aktivieren und konfigurieren. Sie können einen Gratulationstitel, ein Siegertreppchen, ein Histogramm sowie eine Bestenliste anzeigen lassen. Auch eine anonymisierte Darstellung ist hier möglich.

### Tab Badges {: #badges}

Hat die Besitzer:in des Kurses unter `Kurs > Administration > Einstellungen > Bewertung` im Abschnitt "Badges" die Vergabe von Badges aktiviert, zeigt der Kurseditor zu diesem Kursbaustein den Tab "Badges". Dort erstellen Sie einen Badge eigens für diesen Kursbaustein.

[Zum Seitenanfang ^](#course_element_structure)

---

## Einstellungen nach Kurstyp

Alle bisher beschriebenen Tabs verhalten sich in beiden Kurstypen gleich. Die Unterschiede betreffen nur wenige Tabs: Im Lernpfadkurs, dem Standardfall, kommt der Tab "Lernpfad" hinzu. Im herkömmlichen Kurs kommen stattdessen die Tabs "Sichtbarkeit", "Zugang" und "Punkte" hinzu.

### Einstellungen im Lernpfadkurs [:octicons-tag-16:{ title="ab Release 15.0 (OO-4206)" }](https://track.frentix.com/issue/OO-4206) {: #learning_path_course_settings}

Die Einstellungen im Tab "Lernpfad" unterscheiden sich grundsätzlich von den Einstellungen der anderen Kursbausteine in Lernpfadkursen. Unter "Abfolge der Lernschritte" legen Sie im Kursbaustein Struktur fest, ob die Teilnehmenden die untergeordneten Kursbausteine nacheinander bearbeiten ("Sequenziell") oder in beliebiger Reihenfolge ("Ohne Reihenfolge"). Unter "Durchführung" legen Sie zudem fest, ob der Strukturbaustein "Teil des Lernpfades" ist oder "Ausgenommen" wird. Bei Strukturbausteinen gibt es kein spezifisches Erledigungskriterium.

![Markiert sind Abfolge der Lernschritte mit "Ohne Reihenfolge" und Durchführung mit "Teil des Lernpfades", rechts daneben der Schalter "Ausnahmen einschalten"](assets/course_element_structure_tab_learning_path_v1_de.png){ class="shadow lightbox" title="Tab Lernpfad des Kurshauptknotens im Kurseditor · 2026.11.03" }

Die übrigen Einstellungen des Tabs beschreibt die Seite [Lernpfadkurs - Kurseditor](../learningresources/Learning_path_course_Course_editor.de.md).

### Abweichungen im herkömmlichen Kurs {: #conventional_course_settings}

Der herkömmliche Kurs kennt am Strukturbaustein drei Tabs, die es im Lernpfadkurs nicht gibt: "Sichtbarkeit", "Zugang" und "Punkte". Den Tab "Sichtbarkeit" erklärt die Seite [Kursbausteine im Kurseditor](../learningresources/General_Configuration_of_Course_Elements.de.md#access), die Tabs "Punkte" und "Zugang" erklärt dieser Abschnitt.

### Tab Punkte {: #score}

!!! note "Sie finden den Tab «Punkte» nicht?"

    Dann arbeiten Sie in einem Lernpfadkurs. Die Bewertung des Kurses stellen Sie dort an einem anderen Ort ein: `Kurs > Administration > Einstellungen > Bewertung`, Abschnitt "Einstellungen Bewertung". Die Beschreibung dazu finden Sie unter [Kurseinstellungen - Tab Bewertung](Course_Settings_Assessment/index.de.md#section_assessment_settings).

Herkömmliche Kurse verfügen über den Tab "Punkte". Hier zählt der Strukturbaustein die Punkte anderer bewertbarer Kursbausteine zusammen, zum Beispiel aus Bewertung, Aufgabe, Gruppenaufgabe, SCORM 1.2, Checkliste, LTI-Seite, Portfolioaufgabe und Test, und zeigt "Bestanden" oder "Nicht bestanden" an. Die zusammengefassten Resultate erscheinen beim Klick auf den Kursbaustein Struktur im laufenden Kurs.

Unter "Konfiguration" legen Sie fest, was der Strukturbaustein ausgibt: "Punkte", "Bestanden" und, nur am Kurshauptknoten, "Bewertung mit Einstufung/Noten". Zu jeder gewählten Ausgabe erscheinen darunter die folgenden Einstellungen.

### Berechnung Punkte {: #score_calculation}

Mit "Summe" addiert OpenOlat die Punkte der gewählten Kursbausteine, mit "Durchschnitt" bildet es den Durchschnittswert. Der Durchschnitt ist zum Beispiel sinnvoll, wenn alle Kursbausteine dieselbe maximale Punktzahl haben. Unter "Punkte von" erscheint eine Übersicht aller bewertbaren Kursbausteine Ihres Kurses. Wählen Sie alle oder gezielt einzelne Kursbausteine aus. Kursbausteine, die (noch) keine Bewertung enthalten, bleiben bei der Berechnung unberücksichtigt. OpenOlat zeigt den Teilnehmenden den berechneten Wert nach der Bewertung unter "Punkte" an.

### Berechnung "Bestanden" {: #passed_calculation}

Bestanden bzw. nicht bestanden kann sich auf eine Mindestpunktzahl beziehen, die Sie definieren, oder auf das Bestehen ausgewählter Kursbausteine. Wenn Sie "Aus Punkteminimum" wählen, geben Sie unter "Punkteminimum" den Wert ein. Er bezieht sich auf die unter "Punkte von" gewählten Kursbausteine: Der Kursbaustein Struktur zeigt "Bestanden" an, wenn deren Punktesumme grösser oder gleich dem Punkteminimum ist. Hat der [Assistent "Mehrere Checklisten"](Course_Element_Multiple_Checklists.de.md#step_structure) den Strukturbaustein angelegt, steht hier die "Punkteschwelle für Bestanden" aus dem Assistenten als Punkteminimum.

Wenn Sie "Von Bausteinen übernehmen" wählen, zeigt OpenOlat unter "Relevante Kursbausteine" die bewertbaren Kursbausteine Ihres Kurses an. Wählen Sie diejenigen aus, deren Erfolgsstatus zählen soll. Unter "Bestanden, wenn" legen Sie fest, wie viele davon bestanden sein müssen: [:octicons-tag-16:{ title="ab Release 19.0.3 (OO-7484)" }](https://track.frentix.com/issue/OO-7484)

  * **Alle relevanten Kursbausteine bestanden**: Der Kursbaustein Struktur zeigt erst "Bestanden" an, wenn jeder gewählte Kursbaustein bestanden ist.
  * **Eine bestimmte Anzahl der relevanten Kursbausteine bestanden**: Geben Sie unter "Anzahl Kursbausteine" ein, wie viele der gewählten Kursbausteine bestanden sein müssen. Die Zahl muss kleiner sein als die Anzahl der gewählten Kursbausteine. So bilden Sie zum Beispiel eine Wahlpflicht ab: Drei von fünf Tests müssen bestanden sein.

!!! tip "Die Auswahl umfasst die ganze Lernressource"

    Unter "Punkte von" und "Relevante Kursbausteine" bietet OpenOlat alle bewertbaren Kursbausteine des Kurses an, unabhängig davon, wo sie im Menü stehen. Ein Strukturbaustein kann darum "Nicht bestanden" anzeigen, obwohl alle Kursbausteine unterhalb bestanden sind: zum Beispiel, wenn ein Test aus einem anderen Kapitel ebenfalls als relevant gewählt ist. Prüfen Sie bei unerwarteten Ergebnissen zuerst die gewählten Kursbausteine im Tab "Punkte". Die Auswahl führt jeden Kursbaustein unter seinem "Titel im Kursmenü" auf, den Sie im [Tab "Titel und Beschreibung"](General_Configuration_of_Course_Elements.de.md#desc) des Kursbausteins festlegen. Ein eindeutiger Titel je bewertbarem Kursbaustein hilft darum, die Kursbausteine rasch zu unterscheiden.

### Berechnung "Nicht bestanden" {: #failed_calculation}

Es ist auch möglich, gezielt ein "Nicht bestanden" zu berechnen. Die Auswahlliste bietet zwei Varianten:

![Auswahlliste Berechnung "Nicht bestanden" unter "Bestanden", gewählt ist die Variante nach Enddatum des Kurses](assets/course_element_structure_failed_calculation_v1_de.png){ class="shadow lightbox" title="Tab Punkte des Strukturbausteins, Bereich Bestanden · 2026.11.02" }

  * OpenOlat zeigt "Nicht bestanden" so lange an, bis die Anforderungen für das Bestehen erfüllt sind.
  * OpenOlat zeigt "Nicht bestanden" erst dann an, wenn die Anforderungen an das Bestehen nicht erfüllt sind _und_ das Enddatum des Kurses erreicht ist. Sind die Bedingungen für "Bestanden" schon vor Kursende erfüllt, zeigt OpenOlat "Bestanden" schon während der Kurslaufzeit an.

Soll der ganze Kurs einen Erfolgsstatus ("Bestanden" oder "Nicht bestanden") erhalten, etwa für den [Leistungsnachweis](../personal_menu/Evidence_of_Achievements.de.md) oder zur Kontrolle in der [Kursliste des Coachings](../area_modules/Coaching_Courses.de.md), wählen Sie im Tab "Punkte" des Kurshauptknotens unter "Konfiguration" die Option "Bestanden". Darunter legen Sie die [Berechnung "Bestanden"](#passed_calculation) fest, wie oben beschrieben.

Für Teilnehmende zeigt sich die Leistungsübersicht wie folgt:

![Leistungsübersicht mit Erfolgsstatus "Bestanden", Punkten und Link zum Leistungsnachweis, links das Kursmenü](assets/course_element_structure_overview_conventional_v1_de.png){ class="shadow lightbox" title="Strukturbaustein im laufenden herkömmlichen Kurs · 2026.11.06" }

### Wenn die Konfiguration schreibgeschützt ist {: #score_read_only}

Die Konfiguration im Tab "Punkte" lässt sich nicht immer sofort ändern. Sobald für den Strukturbaustein Bewertungen vorhanden sind, zeigt OpenOlat den ganzen Bereich "Zusammengefasste Bewertung" im Tab "Punkte" schreibgeschützt an, also die Berechnung der Punkte und des Erfolgsstatus. [:octicons-tag-16:{ title="ab Release 20.3.7 / 21.0.1 (OO-9646)" }](https://track.frentix.com/issue/OO-9646) [:octicons-tag-16:{ title="ab Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

Mit der Schaltfläche "Bearbeitungsmodus aktivieren" im Hinweis über diesem Bereich machen Sie die Einstellungen wieder bearbeitbar. Der Schreibschutz gilt so in allen bewertbaren Kursbausteinen. Wann er greift, welche Meldungen OpenOlat zeigt und wie lange der Bearbeitungsmodus gilt, beschreibt der Abschnitt [Schreibschutz der Bewertungskonfiguration](Course_Elements/index.de.md#assessment_config_read_only).

!!! info "Wichtig"

    Im Lernpfadkurs schützt OpenOlat vorhandene Bewertungen anders. Die Aufgabe des Tabs "Punkte" übernimmt dort die Kursbewertung unter `Kurs > Administration > Einstellungen > Bewertung`. Sind Teilnehmende bereits bewertet, ist dieses Formular nicht schreibgeschützt: Stattdessen öffnet OpenOlat beim Speichern den Dialog "Einstellungen speichern". Mit "Übernehmen & neu berechnen" speichert OpenOlat Ihre Änderungen und berechnet die Bewertungen neu, mit "Verwerfen" verwirft es Ihre Änderungen.

### Neuberechnung beim Publizieren {: #recalculation_on_publish}

Publizieren Sie eine Änderung, die einen Strukturbaustein oder den Kurshauptknoten einschliesst, berechnet OpenOlat die Bewertungen aller betroffenen Teilnehmenden sofort neu: Punkte, Erfolgsstatus und, wenn eine Einstufung konfiguriert ist, die Note. Auch die Leistungsnachweise werden aktualisiert.

Betreuer:innen sehen damit direkt nach dem Publizieren einen einheitlichen Stand. Die Teilnehmenden müssen den Kurs dafür nicht öffnen. Die Neuberechnung läuft im Hintergrund, eine manuelle Aktion ist dafür nicht nötig.


### Tab Zugang {: #access}

In herkömmlichen Kursen schützen Sie den Kursbaustein "Struktur" und damit seine untergeordneten Kursbausteine mit einem Passwort. Setzen Sie dafür den Haken bei "Passwort" und hinterlegen Sie den gewünschten Code.

!!! info "Wichtig"

    Auf dem Kurshauptknoten lässt sich im Tab "Zugang" kein Passwort hinterlegen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Leistungsnachweise >](../personal_menu/Evidence_of_Achievements.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Erinnerungen >](../learningresources/Course_Reminders.de.md)<br>
[Kursbausteine im Kurseditor >](../learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Inhaltsdomäne >](../basic_concepts/Content_Domain.de.md)<br>
[Modul Kursbausteine >](../../manual_admin/administration/Modules_Course_Elements.de.md)<br>
[Lernpfadkurs - Kurseditor >](../learningresources/Learning_path_course_Course_editor.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)<br>
[Assistent "Mehrere Checklisten" >](Course_Element_Multiple_Checklists.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)

**Weiterführend**<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)

[Zum Seitenanfang ^](#course_element_structure)
