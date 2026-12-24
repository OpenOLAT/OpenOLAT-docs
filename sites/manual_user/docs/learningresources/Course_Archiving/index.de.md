# Kurs-Administration: Archivierung & Reports {: #course_archiving}

[:octicons-tag-16:{ title="ab Release 19.0 (OO-7504)" }](https://track.frentix.com/issue/OO-7504){:target="_blank"}

## Was ist das Kursarchiv?

**Wozu ein Kursarchiv?**<br>
Müssen z.B. die Ergebnisse von Teilnehmer:innen aus rechtlichen Gründen 10 Jahre aufbewahrt werden, kann der Kurs selbst gelöscht werden, während die Teilnehmerdaten separat in einem Kursarchiv aufbewahrt werden.

**Was enthält eine Archivdatei?**<br>
Sowohl in der Kurs-Administration als auch im Autorenbereich können Sie Kursarchiv-Dateien erstellen. Eine Kursarchiv-Datei ist eine ZIP-Datei und enthält vor allem Excel-Dateien, in denen die Ergebnisse der Kursteilnehmer:innen tabellarisch aufgelistet sind. Gehören zur Archivierung weitere Dateien, etwa Abgaben, liegen sie in Unterordnern der ZIP-Datei.

**Gesamtarchiv - Teilarchiv**<br>
Auf Wunsch können auch Teilarchive erstellt werden, wenn z.B. nur die Ergebnisse eines bestimmten Kursbausteins archiviert werden sollen. (Z.B. der Abschlusstest und Übungstests sollen nicht im Archiv enthalten sein.)

Ein solches Kursarchiv ist zu unterscheiden von der Option ["Inhalt exportieren"](../Export_Content.de.md) in der Kurs-Administration.

| `Kurs > Administration > Inhalt exportieren` | `Kurs > Administration > Archivierung & Reports > Kursarchivierung` | `Kurs > Administration > Archivierung & Reports > Reports` |
| ------------------------------------- | ------------------------------------- | -------------------------------------|
| Kursstruktur und Kursinhalte archivieren | Ergebnisse der Teilnehmer:innen archivieren   | Bericht mit statistischer Analyse zu einem bestimmten Kursbaustein |
| leerer Kurs ohne Teilnehmerdaten      | reine Teilnehmerdaten zur Dokumentation (Nachweis)| Report-Excel enthält mehr als die Teilnehmerdaten in den Excel des Kursarchivs |
| zur Übertragung in ein anderes LMS        | nicht wieder importierbar     | Report für gewisse Bausteine, wie z.B. Forum, sowie die Mitgliedschaften des Kurses |
| v.a. html und xml-Dateien                | v.a. Excel-Dateien                         |kursbausteinspezifische Excel-Dateien |

Den Menüpunkt "Archivierung & Reports" sehen Besitzer:innen des Kurses sowie Administrator:innen und Lernressourcenverwalter:innen der Organisation, der der Kurs angehört. Weiteren Personen geben Sie den Zugang über das Recht "Datenarchivierung" im [Bereich "Rechte" der Mitgliederverwaltung](../Members_management.de.md#right_archiving).

Löschen Sie einen Kurs, speichert OpenOlat automatisch alle Kursdaten (nicht die Kursbausteine) in Ihren [persönlichen Dateien](../../personal_menu/File_Hub.de.md). Dieses Archiv enthält die Datei "Mitgliedschaften" nicht. Wollen Sie festhalten, wer im Kurs welche Rolle hatte, erstellen Sie vor dem Löschen ein Gesamtarchiv oder laden Sie die Datei unter "Reports" herunter, siehe [Mitgliedschaften](#memberships).

## Wo finde ich Kursarchiv-Dateien?

In der obersten Button-Zeile des Autorenbereichs finden Sie ganz rechts ein Icon mit 3 Punkten. Ein Klick darauf öffnet ein Menü mit dem Eintrag "Kursarchiv". Die Seite "Kursarchiv" listet die Archive Ihrer Kurse auf, und Sie laden sie dort herunter. Jedes Archiv steht nur eine bestimmte Zeit lang bereit (Voreinstellung 10 Tage), danach löscht OpenOlat es.

![Geöffnetes 3-Punkte-Menü ganz rechts in der obersten Buttonzeile mit dem Eintrag Kursarchiv](../assets/course_archiving_open_v1_de.png){ class="shadow lightbox" title="Oberste Buttonzeile im Autorenbereich" }

!!! info "Wichtig"

    Welche Archive die Seite "Kursarchiv" zeigt, hängt von Ihrer Rolle ab:

    * **Autor:innen** sehen die Archive der Kurse, in denen sie Besitzer:in sind, auch wenn eine andere Person das Archiv erstellt hat. Archive, die nur für administrative Rollen bestimmt sind, fehlen in ihrer Liste.
    * **Administrator:innen und Lernressourcenverwalter:innen** sehen über der Liste zwei Schaltflächen nebeneinander, die Segmente "Kursarchive" und "Kursarchivmanagement". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. "Kursarchive" zeigt die Archive, die sie selbst erstellt haben, und die Archive der Kurse, in denen sie Besitzer:in sind. ["Kursarchivmanagement"](#kursarchivmanagement) zeigt die Archive aller Kurse.

Die Liste der Kursarchive filtern Sie mit "Alle Archive", "Gesamtarchive" und "Teilarchive". Zu jedem erstellten Archiv stehen die Buttons "Info", "Kopieren nach", "Löschen" und "Herunterladen" bereit. "Info" zeigt die Metadaten des Archivs. Mit "Kopieren nach" legen Sie eine Kopie der ZIP-Datei in einem Ordner im [File Hub](../../personal_menu/File_Hub.de.md) ab.

![Alle eigenen Kursarchive auf einen Blick: markierte Segmente Kursarchive und Kursarchivmanagement über der Liste der ZIP-Dateien mit Info, Kopieren nach, Löschen und Herunterladen](../assets/course_archiving_all_v2_de.png){ class="shadow lightbox" title="Seite Kursarchiv im Autorenbereich · 2026.10.23" }



## Kursarchive erstellen

### Einen einzelnen Kurs archivieren

* Öffnen Sie den Autorenbereich.
* Wählen Sie den gewünschten Kurs.
* Klicken Sie im Menü "Administration" des Kurses auf "Archivierung & Reports": `Kurs > Administration > Archivierung & Reports`.
* Wählen Sie anschliessend im Bereich "Kursarchivierung" einen der Buttons "Archiv erstellen" oder "Archive erstellen".

![Archivierung & Reports finden: im geöffneten Menü Administration eines Kurses ist der Eintrag Archivierung & Reports markiert](../assets/course_archiving_create_single_v2_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses · 2026.10.22" }

![Ein Archiv starten: links der markierte Menüeintrag Kursarchivierung, rechts die markierten Buttons Archiv erstellen über der leeren Archivliste und Archive erstellen in der Liste](../assets/course_archiving_create_single2_v2_de.png){ class="shadow lightbox" title="Kursarchivierung unter Archivierung & Reports · 2026.10.22" }


### Ein Teilarchiv erstellen {: #partial_archive}

Ein Teilarchiv brauchen Sie, wenn nur ein Teil der Kursdaten aufbewahrt werden soll, etwa die Ergebnisse eines einzelnen Kursbausteins. Erstellen Sie ein Archiv in der Kurs-Administration unter `Kurs > Administration > Archivierung & Reports > Kursarchivierung` mit "Archiv erstellen", führt Sie ein Assistent Schritt für Schritt durch die Archivierung. Er fragt als Erstes nach der Archivart: "Gesamtarchiv" oder "Teilarchiv". Die Schritte danach hängen von der Archivart ab:

* **Gesamtarchiv**: "Einstellungen" und "Übersicht". Den Schritt "Einstellungen" zeigt der Assistent nur Administrator:innen und Lernressourcenverwalter:innen der Organisation des Kurses oder wenn der Kurs einen Test enthält. Sonst folgt direkt die "Übersicht".
* **Teilarchiv**: "Kursbausteine auswählen", "Einstellungen", "Weitere Objekte" und "Übersicht". Den Schritt "Einstellungen" zeigt der Assistent hier nur, wenn Sie einen Test als Kursbaustein auswählen.

![Die Archivart wählen: Schritt Archivart im Assistenten mit gewähltem Gesamtarchiv neben Teilarchiv, oben folgen in dieser Ansicht die Schritte Einstellungen und Übersicht](../assets/course_archiving_create_partial_v2_de.png){ class="shadow lightbox" title="Dialog Kurs archivieren · 2026.12.18" }

Beim Teilarchiv wählen Sie zuerst die Kursbausteine. Im Schritt "Weitere Objekte" des Assistenten legen Sie unter "Weitere Archivobjekte" fest, was zusätzlich ins Archiv kommt: "Mitgliedschaften", "Log-Dateien", "Kursresultate" und "Kurs-Chat". Alle vier Kontrollkästchen sind vorausgewählt. Ein Gesamtarchiv enthält die Datei "Mitgliedschaften" immer, in der ZIP-Datei als `course_memberships.xlsx`. Was die Datei zeigt, steht unter [Mitgliedschaften](#memberships).

!!! tip "Tipp"

    Erstellen Administrator:innen oder Lernressourcenverwalter:innen ein Gesamtarchiv, können sie im Schritt "Einstellungen" des Assistenten bei "Log-Dateien Teilnehmer:innen" je nach Anforderungen des Datenschutzes entscheiden, ob die Teilnehmenden in den Log-Dateien "Anonymisiert" oder "Personalisiert" erscheinen. Archive mit personalisierten Log-Dateien sehen anschliessend nur Administrator:innen und Lernressourcenverwalter:innen. Kursbesitzer:innen sehen sie weder im Kurs noch im Autorenbereich unter "Kursarchiv".

### Gesamtarchive mehrerer Kurse im Autorenbereich erstellen

* Öffnen Sie den Autorenbereich.
* Markieren Sie alle für die Archivierung gewünschten Kurse in der 1. Spalte.
* Sobald mindestens ein Kurs selektiert ist, erscheint über der Liste eine Buttonzeile.
* Wählen Sie den Button "Kurs archivieren".

![Zwei markierte Kurse in der ersten Spalte, darüber die eingeblendete Buttonzeile mit Kurs archivieren](../assets/course_archiving_create_multiple_v1_de.png){ class="shadow lightbox" title="Kursliste im Autorenbereich" }

!!! info "Wichtig"

    Werden mehrere Archive mit dieser Bulk Action erstellt, können nur Gesamtarchive erstellt werden, keine Teilarchive.

Jedes dieser Gesamtarchive enthält wie im Kurs auch die Datei "Mitgliedschaften".


## Kursarchivmanagement

Administrator:innen und Lernressourcenverwalter:innen verwalten die Archive aller Kurse auf der Seite "Kursarchiv" im Segment "Kursarchivmanagement".

* Die Liste filtern Sie mit den Tabs "Alle", "Gesamtarchive", "Teilarchive", "Laufende Archivierungen" und "Nur für administrative Rollen".
* Unter dem Icon mit den 3 Punkten am Ende einer Zeile finden Sie "Metadaten anzeigen", "Herunterladen" und "Löschen".

![Archive aller Autor:innen verwalten: markiert sind das Segment Kursarchivmanagement, die Filtertabs und das geöffnete 3-Punkte-Menü einer Zeile mit Metadaten anzeigen, Herunterladen und Löschen](../assets/course_archiving_management_v2_de.png){ class="shadow lightbox" title="Segment Kursarchivmanagement auf der Seite Kursarchiv · 2026.10.23" }


## Was wird von den einzelnen Elementen archiviert?

### Umfragen

[Umfragen](../Course_Element_Survey.de.md) archivieren Sie unter "Kursarchivierung": Ein Gesamtarchiv enthält alle Umfragen des Kurses, für ein [Teilarchiv](#partial_archive) wählen Sie sie im Schritt "Kursbausteine auswählen" aus.

### Tests

Auch [Tests](../Course_Element_Test/index.de.md) archivieren Sie unter "Kursarchivierung": Ein Gesamtarchiv enthält alle Tests des Kurses, für ein [Teilarchiv](#partial_archive) wählen Sie sie im Schritt "Kursbausteine auswählen" aus. Kursbausteine "Selbsttest" sind in der Kursarchivierung nicht enthalten. In der ZIP-Datei liegt jeder Test in einem eigenen Ordner.

Archivierte Tests werden personalisiert gespeichert und enthalten alle Testergebnisse. Jede Excel-Datei mit Testresultaten im Archiv enthält das Sheet "Exportinformationen" mit Kurs, Kursbaustein, Zeitpunkt und der Person, die das Archiv erstellt hat, siehe [Tests exportieren](../Test_export.de.md#export_information). [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9812)" }](https://track.frentix.com/issue/OO-9812)

Testergebnisse als PDF-Dateien enthält das Archiv, wenn Sie beim [Erstellen des Archivs](#partial_archive) im Schritt "Einstellungen" des Assistenten bei "Kursbausteine" die Option "Benutzerspezifisch" und beim Kursbaustein Test die Option "Erweitert – mit PDF" wählen. Die Auswahl erscheint nur, wenn in der System-Administration unter `Administration > Externe Werkzeuge > PDF Generator` der [PDF-Dienst](../../../manual_admin/administration/External_Tools_PDF_Generator.de.md) eingeschaltet ist. Die Option "Alle PDF-Dateien in einem Ordner" bietet nur der Export im Kursbaustein Test über den Button "Resultate exportieren". Mehr dazu unter [Testergebnisse archivieren](../Course_Element_Test/Test_Results.de.md#archive) und [Tests exportieren](../Test_export.de.md#pdf_files). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9600)" }](https://track.frentix.com/issue/OO-9600)

![Den Export der Testresultate finden: Kursbaustein Test im Kursmenü, Segment Teilnehmer:innen und Button Resultate exportieren markiert](../assets/test_export_results1_v2_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen im Kursbaustein Test · 2026.10.22" }

### Kursresultate

Hier werden die *Endresultate* von allen bewertbaren Kursbausteinen wie [Tests](../Course_Element_Test/index.de.md), [Bewertungen](../Course_Element_Assessment.de.md), [Portfolioaufgaben](../Course_Element_Portfolio_Task.de.md), [Checklisten](../Course_Element_Checklist.de.md), [Aufgaben](../Course_Element_Task/index.de.md) usw. von allen Teilnehmenden gebündelt als ZIP-Datei archiviert. Die ZIP-Datei kann direkt heruntergeladen und gespeichert werden. Zusätzlich legt OpenOlat sie in den [persönlichen Dateien](../../personal_menu/File_Hub.de.md#personal_files) der Person ab, die sie erstellt, im Ordner `private > archive > "Kurstitel"`.

In der ZIP-Datei findet man eine xlsx-Datei mit Informationen zu den Teilnehmenden sowie eventuell von den Teilnehmenden abgegebene Dokumente. Diese Dokumente werden pro Kursbaustein gebündelt und enthalten Unterordner mit den Namen der Teilnehmenden, die Dokumente eingereicht haben.

Die xlsx-Datei zeigt je Person und je bewertbarem Kursbaustein das Endresultat: Punkte, Note, "Bestanden", Kommentare und Anzahl Versuche, soweit der Kursbaustein sie erfasst. Die einzelnen Antworten oder Formulareingaben enthält sie nicht.

### Mitgliedschaften [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9787)" }](https://track.frentix.com/issue/OO-9787) {: #memberships}

Wer Resultat-Exporte eines Kurses ausserhalb von OpenOlat auswertet oder den Einsatz der Betreuer:innen abrechnet, braucht die Übersicht, wer in welcher Gruppe welche Rolle hat. Die Excel-Datei "Mitgliedschaften" liefert diese Übersicht für den ganzen Kurs in einer Datei: alle Teilnehmer:innen, Betreuer:innen und Besitzer:innen mit ihrer Rolle im Kurs, in jeder Gruppe des Kurses und in jedem Element des [Course Planner](../../area_modules/Course_Planner/index.de.md), mit dem der Kurs verknüpft ist. Sie lässt sich direkt filtern und mit anderen Exporten zusammenführen.

Sie laden die Datei direkt herunter, mit dem Button "Start" unter:<br>
`Kurs > Administration > Archivierung & Reports > Reports > Mitgliedschaften`

![Die Datei Mitgliedschaften herunterladen: im aufgeklappten Menü Reports der Eintrag Mitgliedschaften markiert, rechts der Hinweistext und der markierte Button Start](../assets/course_archiving_reports_memberships_v1_de.png){ class="shadow lightbox" title="Archivierung & Reports eines Kurses · 2026.10.22" }

Der Dateiname setzt sich aus dem Kurstitel, dem Wort "Mitgliedschaften" sowie Datum und Uhrzeit des Downloads zusammen. Der Button "Start" lädt nur diese Excel-Datei herunter, eine Kursarchiv-Datei entsteht dabei nicht. Unter "Kursarchiv" im Autorenbereich kommt deshalb kein Eintrag dazu. Als Teil einer Kursarchiv-Datei erhalten Sie die Mitgliedschaften, wenn Sie den Kurs archivieren: Jedes Gesamtarchiv enthält sie als `course_memberships.xlsx`, beim Teilarchiv stehen sie als Archivobjekt zur Wahl, siehe [Ein Teilarchiv erstellen](#partial_archive).

**Aufbau der Datei**<br>
Die Datei hat vier Blätter:

* **Teilnehmer\_innen**: alle Personen, die an mindestens einer Stelle Teilnehmer:in sind
* **Betreuer\_innen**: alle Personen, die an mindestens einer Stelle Betreuer:in sind
* **Besitzer\_innen**: alle Personen, die an mindestens einer Stelle Besitzer:in sind
* **Exportinformationen**: URL des Kurses, OpenOlat Version, Kurstitel, Kurskennzeichen, Exportsprache, Zeitpunkt "Exportiert" und die Person unter "Exportiert von"

Die Blätter "Teilnehmer\_innen", "Betreuer\_innen" und "Besitzer\_innen" haben dieselben Spalten, in dieser Reihenfolge:

1. die Angaben zur Person, standardmässig "Anmeldename", "Vorname" und "Nachname"
2. "Kurs" für die Rolle direkt im Kurs
3. je eine Spalte pro Gruppe des Kurses, alphabetisch nach Gruppenname
4. je eine Spalte pro Element des Course Planner, mit dem der Kurs verknüpft ist, alphabetisch nach Name des Elements

Spalten für Gruppen gibt es nur, wenn der Kurs Gruppen hat. Spalten für Elemente des Course Planner gibt es nur, wenn der Kurs mit solchen Elementen verknüpft ist. Die Zeilen sind nach Nachname und Vorname sortiert.

![Blatt Betreuer\_innen, eine Zeile je Person: die markierten Spalten Kurs, zwei Gruppen und ein Element des Course Planner zeigen die Rolle, etwa Gruppenbetreuer:in; unten die vier Blätter markiert](../assets/course_archiving_memberships_excel_v1_de.png){ class="shadow lightbox" title="Excel-Datei Mitgliedschaften · 2026.10.23" }

**So lesen Sie die Datei**<br>
Auf einem Blatt steht jede Person genau einmal, in einer Zeile. In den Zellen steht die Rolle, die die Person an dieser Stelle hat:

* in der Spalte "Kurs": "Teilnehmer:in", "Betreuer:in" oder "Besitzer:in"
* in der Spalte einer Gruppe: "Gruppenteilnehmer:in" oder "Gruppenbetreuer:in"
* in der Spalte eines Elements des Course Planner: "CPL-Teilnehmer:in", "CPL-Betreuer:in" oder "CPL-Besitzer:in"

Eine leere Zelle heisst, dass die Person an dieser Stelle die Rolle des Blatts nicht hat. Hat eine Person mehrere Rollen, steht sie auf mehreren Blättern. Wer zum Beispiel im Kurs Teilnehmer:in ist und zugleich Gruppe A betreut, steht auf dem Blatt "Teilnehmer\_innen" mit "Teilnehmer:in" in der Spalte "Kurs" und auf dem Blatt "Betreuer\_innen" mit "Gruppenbetreuer:in" in der Spalte von Gruppe A.

Nicht in der Datei stehen Personen auf der Warteliste und gelöschte Benutzer:innen.

Welche Angaben zur Person als Spalten erscheinen, legt die System-Administration fest, unter `Administration > Customizing > Benutzer:innen-Attribute`, Tab "Verwendungskontexte". Was ein Verwendungskontext ist, erklärt das Administrationshandbuch unter [Customizing: Benutzer:innen-Attribute](../../../manual_admin/administration/Customizing_User_Properties.de.md#user_properties_context).

Die Mitgliederliste der Mitgliederverwaltung zeigt dieselben Personen mit einer Zeile pro Person. Ihr Excel-Export nennt alle Gruppen und Elemente des Course Planner einer Person kommagetrennt in der Spalte "Herkunft", ohne die Rolle je Gruppe. Mehr dazu unter [Excel-Export der Herkunft](../Members_management.de.md#origin_export).

### Aufgabe und Gruppenaufgaben [:octicons-tag-16:{ title="ab Release 14.0 (OO-3945)" }](https://track.frentix.com/issue/OO-3945)

Es werden alle [Aufgaben](../Course_Element_Task/index.de.md) und [Gruppenaufgaben](../Course_Element_Grouptask.de.md) des Kurses angezeigt. Die gewünschten zu archivierenden Aufgaben bzw. Gruppenaufgaben können ausgewählt und als ZIP-Datei gespeichert werden.

In der ZIP-Datei liegen dann die einzelnen ausgewählten Aufgaben/Gruppenaufgaben in jeweils einem extra Ordner. In diesem befinden sich dann die Ergebnisse der einzelnen Lernenden sowie der Gesamtüberblick als Excel-Datei. Die Excel-Datei entsteht nur, wenn im Kursbaustein der Schritt "Bewertung" aktiviert ist. Sie enthält das Sheet "Exportinformationen". Dort steht unter "Exportiert von" die Person, die das Archiv erstellt hat, siehe [Excel-Report der Resultate](../Assessing_tasks_and_group_tasks.de.md#results_export).

### Themenvergabe

Es werden alle [Themenvergaben](../Course_Element_Topic_Assignment.de.md) des Kurses angezeigt. Die gewünschten zu archivierenden Elemente können ausgewählt und als ZIP-Datei gespeichert werden. In der ZIP-Datei liegen dann die einzelnen ausgewählten Elemente in jeweils einem extra Ordner.

### Logfiles

Hier können die personalisierten Logfiles der Kursbesitzer:innen sowie die pseudonymisierten Logfiles der Teilnehmenden für einen gewählten Zeitraum gesichert werden. Je nach Umfang kann die Erstellung einige Zeit in Anspruch nehmen. Anschliessend finden Sie die Logfiles als ZIP-Datei mit Excel-Tabelle in Ihren persönlichen Dateien, im Ordner `private > archive > "Kurstitel"`. Wer welche Logfiles archivieren darf und wie Sie die Einträge lesen, steht auf der Seite [Logfiles: Aufzeichnung der Kursaktivitäten](../Record_of_Course_Activities.de.md).

### Foren

Es werden alle [Foren](../Course_Element_Forum.de.md) des Kurses angezeigt. Die gewünschten zu archivierenden Foren können ausgewählt und als ZIP-Datei gespeichert werden. In der ZIP-Datei liegen dann die einzelnen ausgewählten Foren in jeweils einem extra Ordner mit einer DOCX-Datei, die sämtliche Forenbeiträge umfasst.

Neben der Archivierung kann auch ein Bericht im xlsx-Format zu den gewünschten Foren generiert werden. Jedes Posting wird im Bericht als ein Zeileneintrag vermerkt und enthält Informationen zum Erstellungsdatum, letzte Änderung, Anzahl der Wörter, Zeichenzahl usw. [:octicons-tag-16:{ title="ab Release 18.0 (OO-6908)" }](https://track.frentix.com/issue/OO-6908){:target="_blank"}

### Dateidiskussion

Es werden alle [Dateidiskussionen](../Course_Element_File_Dialog.de.md) des Kurses angezeigt. Die gewünschten zu archivierenden Elemente können ausgewählt und als ZIP-Datei gespeichert werden.

### Teilnehmer:innen Ordner [:octicons-tag-16:{ title="ab Release 11.3 (OO-2455)" }](https://track.frentix.com/issue/OO-2455)

Es werden alle ["Teilnehmer:innen Ordner"](../Course_Element_Participant_Folder.de.md) Kursbausteine angezeigt. Die gewünschten zu archivierenden Elemente können ausgewählt und als ZIP-Datei gespeichert werden. In der ZIP-Datei befinden sich dann die einzelnen Elemente mit jeweils einem Ordner pro Teilnehmer mit je einem Abgabe- und Rückgabeordner.

### Wikis

Es werden alle [Wikis](../Course_Element_Wiki.de.md) des Kurses aufgelistet. Die gewünschten zu archivierenden Wikis können ausgewählt und als ZIP-Datei gespeichert werden. In der ZIP-Datei liegen je ein Ordner pro Wiki sowie ein Ordner mit Metadaten für jedes gespeicherte Wiki.

Beim Wiki werden alle Seiten und alle hochgeladenen Dateien in eine ZIP-Datei verpackt.

### SCORM-Resultate

Es werden alle [SCORM](../Course_Element_SCORM_Learning_Content.de.md) Kursbausteine des Kurses aufgelistet. Die gewünschten zu archivierenden SCORM Kursbausteine können ausgewählt und die Ergebnisse als ZIP-Datei gespeichert werden.

### Checklisten

Es werden alle [Checklisten](../Course_Element_Checklist.de.md) des Kurses aufgelistet. Die gewünschten zu archivierenden Checklisten können ausgewählt und als ZIP-Datei gespeichert werden. Die ZIP-Datei enthält einen Ordner für jede Checkliste. Darin liegt je eine xlsx-Datei mit den Ergebnissen der Personen, die die Checkliste ausgefüllt haben.

### Formulare

Es werden alle Kursbaustein [Formulare](../Course_Element_Form.de.md) des Kurses aufgelistet. Die gewünschten Formulare können ausgewählt und als ZIP-Datei gespeichert werden. Die ZIP-Datei enthält einen Ordner für jedes Formular. Darin liegt je eine xlsx-Datei mit den Antworten der Personen, die das Formular ausgefüllt haben.

### Videoaufgabe

Es werden alle im Kurs eingebauten Kursbausteine [Videoaufgabe](../Course_Element_Video_Task.de.md) unabhängig vom gewählten Modus aufgelistet. Die gewünschten Bausteine können ausgewählt und die Ergebnisse als ZIP-Datei gespeichert werden. Die ZIP-Datei enthält eine xlsx-Datei mit den Ergebnissen der einzelnen Teilnehmenden.


### Kurs-Chat

Hier kann der Chatverlauf als xlsx-Datei exportiert und auch gelöscht werden.

[Zum Seitenanfang ^](#course_archiving)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Inhalt exportieren >](../Export_Content.de.md)<br>
[Mitgliederverwaltung >](../Members_management.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../../personal_menu/File_Hub.de.md)<br>
[Kursbaustein "Umfrage" >](../Course_Element_Survey.de.md)<br>
[Kursbaustein "Test" >](../Course_Element_Test/index.de.md)<br>
[Tests auswerten und verwalten >](../Course_Element_Test/Test_Results.de.md)<br>
[Externe Werkzeuge: PDF Generator >](../../../manual_admin/administration/External_Tools_PDF_Generator.de.md)<br>
[Tests exportieren >](../Test_export.de.md)<br>
[Kursbaustein "Bewertung" >](../Course_Element_Assessment.de.md)<br>
[Kursbaustein "Portfolioaufgabe" >](../Course_Element_Portfolio_Task.de.md)<br>
[Kursbaustein "Checkliste" >](../Course_Element_Checklist.de.md)<br>
[Kursbaustein "Aufgabe" >](../Course_Element_Task/index.de.md)<br>
[Course Planner: Übersicht >](../../area_modules/Course_Planner/index.de.md)<br>
[Customizing: Benutzer:innen-Attribute >](../../../manual_admin/administration/Customizing_User_Properties.de.md)<br>
[Kursbaustein "Gruppenaufgabe" >](../Course_Element_Grouptask.de.md)<br>
[Aufgaben und Gruppenaufgaben bewerten >](../Assessing_tasks_and_group_tasks.de.md)<br>
[Kursbaustein "Themenvergabe" >](../Course_Element_Topic_Assignment.de.md)<br>
[Kursbaustein "Forum" >](../Course_Element_Forum.de.md)<br>
[Kursbaustein "Dateidiskussion" >](../Course_Element_File_Dialog.de.md)<br>
[Kursbaustein "Teilnehmer:innen Ordner" >](../Course_Element_Participant_Folder.de.md)<br>
[Kursbaustein "Wiki" >](../Course_Element_Wiki.de.md)<br>
[Kursbaustein "SCORM 1.2" >](../Course_Element_SCORM_Learning_Content.de.md)<br>
[Kursbaustein "Formular" >](../Course_Element_Form.de.md)<br>
[Kursbaustein "Videoaufgabe" >](../Course_Element_Video_Task.de.md)

**Weiterführend**<br>
[Logfiles: Aufzeichnung der Kursaktivitäten >](../Record_of_Course_Activities.de.md)<br>
[Löschen (eines Kurses/einer Lernressource) >](../Course_Delete.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../Assessment_tool_overview/index.de.md)<br>
[Kurseditor: Übersicht >](../Course_Editor/index.de.md)

[Zum Seitenanfang ^](#course_archiving)
