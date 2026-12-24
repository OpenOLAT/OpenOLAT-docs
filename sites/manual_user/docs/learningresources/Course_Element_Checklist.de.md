# Kursbaustein "Checkliste"  {: #course_element_checklist}


## Steckbrief

Name | Checkliste
---------|----------
Icon | :o_icon_o_cl_icon:
Verfügbar seit | Release 9.4
Funktionsgruppe | [Wissensüberprüfung](Course_Elements/Assessment/index.de.md)
Verwendungszweck | Checkliste mit Funktionen wie z.B. Sperrung der Bearbeitungsmöglichkeit nach Abgabedatum, ausgegraute Checkboxen, die nur Betreuer:innen abhaken können, usw.
Bewertbar | ja
Spezialität / Hinweis | 



Erreichte Ziele, fehlende Aufgaben, richtige oder falsche Lösungen - Checklisten machen dies sichtbar und dadurch für Betreuer:innen auch bewertbar.

Teilnehmende nutzen die Checkliste als Arbeitshilfe, etwa als To-do-Liste für kleinere Aufgaben oder als Prüfliste. Auch Aufgaben ausserhalb von OpenOlat lassen sich so festhalten, zum Beispiel eine Laborübung, deren Erledigung Betreuer:innen abhaken.

Öffnen Teilnehmende die Checkliste, sehen sie alle Checkboxen untereinander: links die Checkbox mit ihrer Beschriftung, etwa "Erledigt", rechts den Titel, die Beschreibung und, falls vorhanden, eine Datei zum Download.

![Teilnehmende haken links jede Checkbox ab, sobald der Punkt erledigt ist; rechts stehen Titel und Beschreibung](assets/course_element_checklist_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Checkliste aus Sicht der Teilnehmenden · 2026.12.24" }

Wird die Checkliste bewertet, steht die Bewertung über der Liste, etwa die Punkte oder der Bestanden-Status. Dort steht auch das Abgabedatum, falls eines gesetzt ist. Ausgegraut ist eine Checkbox, wenn nur Betreuer:innen sie abhaken können (Einstellung ["Freigabe"](#checkbox_release) der Checkbox) oder wenn das Abgabedatum abgelaufen ist.

Brauchen Sie dieselbe Checkliste mehrmals, etwa für verschiedene Termine, legen Sie sie mit dem [Assistenten "Mehrere Checklisten"](Course_Element_Multiple_Checklists.de.md) in einem Durchgang an.

## Checkliste erstellen und einrichten [:octicons-tag-16:{ title="ab Release 9.4 (OO-936)" }](https://track.frentix.com/issue/OO-936){:target="_blank"}

Mit dem Kursbaustein "Checkliste" fügen Sie eine Checkliste in Ihren Kurs ein. Pro Kursbaustein erstellen Sie eine Checkliste mit so vielen Checkboxen wie Sie benötigen. Erstellen Sie die einzelnen Checkboxen der Liste im Kurseditor im Tab "Checkboxen" über die Schaltfläche "Checkbox hinzufügen". Den Checkboxen können auch Punkte zugeordnet und Dateien zum Download hinzugefügt werden. Ob ein Abgabedatum gilt und wie Sie bewerten, legen Sie im [Tab "Konfiguration"](#tab_configuration) fest.

In Lernpfadkursen legt das [Erledigungskriterium](Learning_path_course_Course_editor.de.md#completion_criterion) fest, wann die Checkliste als erledigt gilt. Bei einer neuen Checkliste ist "Bestanden" gewählt. Dieses Kriterium setzt voraus, dass die Checkliste "Bestanden / Nicht bestanden" ausgibt.

Ist ["Bestanden / Nicht bestanden ausgeben"](#display_passed) ausgeschaltet, wählen Sie im Tab "Lernpfad" ein anderes Erledigungskriterium, zum Beispiel "Alle Checkboxen als erledigt markiert". Erst mit einem passenden Kriterium lässt OpenOlat die Checkliste publizieren.

## Tab Konfiguration [:octicons-tag-16:{ title="ab Release 17.0 (OO-6458)" }](https://track.frentix.com/issue/OO-6458){:target="_blank"} {: #tab_configuration}

In diesem Tab bestimmen Sie, ob ein Abgabedatum für die Checkliste wirksam sein soll und ob und wie die Teilnehmenden bewertet werden. Je nach gewählten Einstellungen stehen Ihnen unterschiedliche Bewertungsoptionen zur Verfügung. Später bewerten Sie entweder im Kurs bei geschlossenem Kurseditor oder im [Bewertungswerkzeug](../learningresources/Assessment_of_course_modules.de.md) des Kurses.

Der Tab gliedert sich in die Bereiche "Konfiguration der Checkliste", "Konfiguration Bewertung" und "Bewertungsformular". Sind für die Checkliste bereits Bewertungen vorhanden, zeigt OpenOlat die Einstellungen unter "Konfiguration Bewertung" schreibgeschützt an. Bearbeitbar bleiben das Abgabedatum unter "Konfiguration der Checkliste" und der Bereich "Bewertungsformular". Mit "Bearbeitungsmodus aktivieren" machen Sie die Einstellungen wieder bearbeitbar, siehe [Schreibschutz der Bewertungskonfiguration](Course_Elements/index.de.md#assessment_config_read_only). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9647)" }](https://track.frentix.com/issue/OO-9647)

### Konfiguration der Checkliste {: #checklist_configuration}

#### Checkliste bei Abgabedatum für Benutzer:innen sperren {: #lock_checklist}

Wenn dieser Schalter eingeschaltet ist, können Teilnehmende die Checkliste nach Erreichen des Abgabedatums nicht mehr bearbeiten.

#### Abgabedatum {: #deadline}

Das Feld erscheint, wenn "Checkliste bei Abgabedatum für Benutzer:innen sperren" eingeschaltet ist. Legen Sie hier das Datum fest, bis zu dem die Teilnehmenden die Checkliste ausgefüllt haben müssen.

### Konfiguration Bewertung {: #grading_configuration}

#### Punkte vergeben {: #score_granted}

Wenn Sie im Tab "Checkboxen" den einzelnen Checkboxen Punkte zuweisen, erhalten Teilnehmende für jede markierte Checkbox diese Punkte, manuell oder automatisch vergeben. Ist der Schalter ausgeschaltet, vergibt OpenOlat keine Punkte.

#### Minimal erreichbare Punkte {: #min_score}

Geben Sie hier die Anzahl Punkte ein, die Teilnehmende minimal erreichen können. Das Feld erscheint, wenn "Punkte vergeben" eingeschaltet ist.

#### Maximal erreichbare Punkte {: #max_score}

Geben Sie hier die Anzahl Punkte ein, die Teilnehmende maximal erreichen können. Das Feld erscheint, wenn "Punkte vergeben" eingeschaltet ist.

#### Bewertung mit Einstufung/Noten {: #grading}

Ist "Punkte vergeben" eingeschaltet, können Sie zusätzlich eine Bewertungsskala wählen. OpenOlat rechnet die Punkte dann in eine Note um. Mehr dazu auf der Seite [Einstufung/Noten](Assessment_translate_points_in_grades.de.md).

#### Bestanden / Nicht bestanden ausgeben {: #display_passed}

Wenn Sie den Schalter einschalten, sehen die Teilnehmenden "Bestanden" oder "Nicht bestanden". Ist er ausgeschaltet, zeigt OpenOlat keinen Bestanden-Status an. Ist "Bewertung mit Einstufung/Noten" eingeschaltet, erscheint der Schalter nicht: Den Bestanden-Status bestimmt dann die Bewertungsskala.

#### Art der Ausgabe {: #output_type}

Das Feld erscheint, wenn "Bestanden / Nicht bestanden ausgeben" eingeschaltet ist. Mit "Automatisch durch Punkteschwelle" oder "Automatisch bei Anzahl Checkboxen" vergibt OpenOlat den Bestanden-Status automatisch, aufgrund einer Punkteschwelle oder einer bestimmten Anzahl markierter Checkboxen. Mit "Manuell durch Betreuer:in" vergeben Betreuer:innen den Status selbst.

#### Punkteschwelle für Bestanden {: #cut_value}

Geben Sie hier die Anzahl Punkte ein, die Teilnehmende mindestens brauchen, um "Bestanden" zu erhalten. Unterhalb dieser Schwelle erhalten sie "Nicht bestanden". Das Feld erscheint, wenn unter "Art der Ausgabe" die Option "Automatisch durch Punkteschwelle" gewählt ist.

#### Anzahl Checkboxen für Bestanden {: #checks_to_pass}

Geben Sie hier die Anzahl Checkboxen an, die Teilnehmende mindestens markiert haben müssen, um "Bestanden" zu erhalten. Das Feld erscheint, wenn unter "Art der Ausgabe" die Option "Automatisch bei Anzahl Checkboxen" gewählt ist.

#### Bei Kurs-Bewertung berücksichtigen {: #include_in_course_assessment}

In Lernpfadkursen erscheint die Option, sobald "Punkte vergeben" oder "Bestanden / Nicht bestanden ausgeben" eingeschaltet ist. Ist sie ausgeschaltet, bleibt die Checkliste bei der Kurs-Bewertung unberücksichtigt.

#### Skalierungsfaktor für Kurs-Bewertung {: #score_scaling}

Das Feld erscheint, wenn die Kurs-Bewertung die Punkte mit Gewichtung zusammenzählt und "Punkte vergeben" sowie "Bei Kurs-Bewertung berücksichtigen" eingeschaltet sind. OpenOlat multipliziert die Punkte der Checkliste für die Kurs-Bewertung mit diesem Faktor. Mehr dazu unter [Kursbewertung mit Punkten: Summe mit Gewichtung](Course_Settings_Assessment/index.de.md#evaluation_with_points_weighting).

### Bewertungsformular {: #assessment_form}

#### Individueller Kommentar {: #individual_comment}

Wenn Sie diese Checkbox markieren, haben Sie bei der Bewertung die Möglichkeit, jeder teilnehmenden Person einen individuellen Kommentar zu geben.

#### Individuelle Bewertungsdokumente {: #individual_assessment_documents}

Wenn Sie diese Checkbox markieren, können Sie bei der Bewertung jeder teilnehmenden Person Dokumente bereitstellen, zum Beispiel als Feedback.

## Tab Checkboxen [:octicons-tag-16:{ title="ab Release 15.1 (OO-4758)" }](https://track.frentix.com/issue/OO-4758){:target="_blank"} {: #tab_checkboxes}

In diesem Tab erstellen und bearbeiten Sie die Checkboxen, die Teilnehmende oder Betreuer:innen anschliessend abhaken. Die Tabelle zeigt alle Checkboxen im Überblick. Mit den Pfeilen in den Spalten "Hoch" und "Runter" ändern Sie die Reihenfolge, mit "Bearbeiten" öffnen Sie eine bestehende Checkbox.

![Die Tabelle zeigt alle Checkboxen mit ihrer Freigabe; hier bearbeiten Sie jede Checkbox und ändern mit Hoch und Runter die Reihenfolge](assets/course_element_checklist_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Checkliste, Tab Checkboxen · 2026.12.24" }

Mit "Checkbox hinzufügen" erstellen Sie eine neue Checkbox. Es öffnet sich dasselbe Formular wie beim Bearbeiten, mit den folgenden Feldern.

### Titel {: #checkbox_title}

Geben Sie hier einen aussagekräftigen kurzen Titel für die Checkbox ein.

### Freigabe {: #checkbox_release}

Mit der Freigabeeinstellung bestimmen Sie, wer die Checkbox markieren kann. "Benutzer:innen und Betreuer:innen" erlaubt sowohl Teilnehmenden als auch Betreuer:innen, die Checkbox zu markieren. Wählen Sie "Nur Betreuer:innen", sehen Teilnehmende die Checkbox, können sie aber nicht markieren.

### Beschriftung {: #checkbox_label}

Sie können zwischen 11 verschiedenen Checkbox-Arten auswählen: Erreicht, Erledigt, Bearbeitet, Erfüllt, Bestanden, Vorgeführt, Kontrolliert, Anwesend, Gelesen, Gesehen und Bestätigt. Wählen Sie die passendste aus.

### Punkte {: #checkbox_points}

Legen Sie fest, ob und wie viele Punkte es für die markierte Checkbox gibt. Das Feld erscheint, wenn im Tab "Konfiguration" der Schalter ["Punkte vergeben"](#score_granted) eingeschaltet ist.

### Beschreibung {: #checkbox_description}

Die Beschreibung erscheint in der Checkliste zusammen mit dem Titel, der Anzahl Punkte (falls ausgewählt) sowie der gegebenenfalls hochgeladenen Datei rechts von der Checkbox.

### Datei {: #checkbox_file}

Falls benötigt, fügen Sie hier für die Teilnehmenden eine Datei zum Download hinzu.

## Tab Badges [:octicons-tag-16:{ title="ab Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003){:target="_blank"}
Haben Kursbesitzer:innen unter `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"` die Vergabe von Badges aktiviert, zeigt der Kurseditor zu diesem Kursbaustein den Tab "Badges". Dort erstellen Sie einen Badge eigens für diesen Kursbaustein.

[Zum Seitenanfang ^](#course_element_checklist)


## Checklisten nutzen und bewerten [:octicons-tag-16:{ title="ab Release 16.1 (OO-5946)" }](https://track.frentix.com/issue/OO-5946){:target="_blank"}

Öffnen Sie den Kursbaustein im Kurs als Kursbesitzer:in oder Betreuer:in, stehen über seiner Ansicht mehrere Schaltflächen nebeneinander: die Segmente "Übersicht", "Teilnehmer:innen" und "Vorschau". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Je nach Konfiguration sehen Kursbesitzer:innen zusätzlich das Segment "Erinnerungen". Ist im Kurs die Vergabe von Badges (digitalen Auszeichnungen) aktiviert, kommt das Segment "Badges" dazu, bei Betreuer:innen nur, wenn sie Badges vergeben dürfen.

Teilnehmende sehen direkt ihre Checkliste. Sind den einzelnen Checkboxen Punkte zugeordnet, sind diese für die Lernenden in ihrer Checkliste sichtbar. So sehen die Lernenden direkt, wie sich eine Gesamtpunktzahl zusammensetzt.

Das Segment "Teilnehmer:innen" bietet Ihnen als Kursbesitzer:in oder Betreuer:in eine Übersicht über alle Checklisten der von Ihnen betreuten Teilnehmenden. Falls Sie mehrere Gruppen betreuen, können Sie die Übersichtstabelle nach Gruppen filtern. Im selben Segment bewerten Sie die Checklisten der einzelnen Lernenden, entweder per Person oder über den Button "Per Box Bewertung".

Zusätzlich drucken Sie mit der Schaltfläche "Übersicht als PDF" den aktuellen Stand der Checkliste über alle Teilnehmenden als PDF aus. Im PDF finden Sie die Spalte "Unterschrift", mit der Teilnehmende die Richtigkeit des Dokuments bestätigen.

Die Schaltfläche "Erledigte Checkboxen als PDF" erstellt ein PDF, das pro Checkbox eine Tabelle mit den Teilnehmenden enthält, die diese Checkbox bereits markiert haben.

!!! warning "Achtung"

    Ändern Sie die Checkboxen im Kurseditor möglichst erst nach Ablauf des Abgabedatums. Eine Änderung der Punkte kann die Resultate von Teilnehmenden beeinflussen, die schon Checkboxen markiert haben.

Insgesamt stehen Ihnen vier Wege zur Verfügung, die Checklisten der Teilnehmenden zu bearbeiten.

  1. **Bearbeiten in der Zeile**: Der Link öffnet einen Dialog zur einzelnen Person mit den zwei Segmenten "Checkliste" und "Bewertung". Im Segment "Checkliste" markieren Sie einzelne Checkboxen, im Segment "Bewertung" füllen Sie das [Bewertungsformular](#assessment_form) aus oder ändern die Bewertung.
  2. **Per Box Bewertung**: Die Schaltfläche öffnet eine Liste aller Teilnehmenden, sortiert nach Checkbox. Über eine Dropdown-Liste wählen Sie die gewünschte Checkbox aus. Das senkt die Fehleranfälligkeit gerade bei grossen Checklisten mit vielen Checkboxen.

      Nach Gruppen filtern Sie vorher in der Tabelle des Segments "Teilnehmer:innen". Sie können die Tabelle nach Vornamen oder Nachnamen sortieren, um Teilnehmerliste und Checkliste einfacher abzugleichen.

  3. **Bearbeiten über der Tabelle**: Die Schaltfläche öffnet die Übersichtstabelle im Bearbeitungsmodus, in dem Sie alle Checkboxen aller Teilnehmenden bearbeiten.
  4. **Bewertungswerkzeug**: Zu guter Letzt wählen Sie Checkboxen einzelner Teilnehmender auch im [Bewertungswerkzeug](../learningresources/Assessment_of_course_modules.de.md) aus oder ab.

## Mehrere Checklisten auf einmal anlegen {: #multi}

Brauchen Sie dieselbe Checkliste mehrmals, legt der Assistent "Mehrere Checklisten" bis zu 12 Checklisten nach einer gemeinsamen Vorlage an. Sie finden ihn in den Kursbausteinen:<br>
`Kurs > Administration > Kurseditor > Kursbausteine einfügen > Wissensüberprüfung > Mehrere Checklisten`

Wie Sie ihn nutzen und was er anlegt, steht unter [Assistent "Mehrere Checklisten"](Course_Element_Multiple_Checklists.de.md).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensüberprüfung >](Course_Elements/Assessment/index.de.md)<br>
[Assistent "Mehrere Checklisten" >](Course_Element_Multiple_Checklists.de.md)<br>
[Lernpfadkurs - Kurseditor >](Learning_path_course_Course_editor.de.md)<br>
[Bewertung von Kursbausteinen >](../learningresources/Assessment_of_course_modules.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Einstufung/Noten >](../learningresources/Assessment_translate_points_in_grades.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)

**Weiterführend**<br>
[Badges erstellen und bearbeiten >](../learningresources/OpenBadges/Create_and_Edit_Badges.de.md)<br>
[Kursbaustein "Struktur" >](Course_Element_Structure.de.md)

[Zum Seitenanfang ^](#course_element_checklist)
