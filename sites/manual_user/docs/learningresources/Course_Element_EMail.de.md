# Kursbaustein "E-Mail" {: #mail}


## Steckbrief

Name | E-Mail
---------|----------
Icon | :o_icon_o_co_icon:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | [Verwaltung und Organisation](Course_Elements/Administration_and_Organisation/index.de.md)
Verwendungszweck | Kontaktformular mit E-Mail-Versand
Bewertbar | nein
Spezialität / Hinweis |



Der Kursbaustein "E-Mail" dient als Kontaktformular: Teilnehmende schreiben darüber eine E-Mail an Empfänger:innen, die Sie im Kurseditor festlegen. Auch Betreff und Nachricht geben Sie bei Bedarf vor.

Bei Bedarf hängen die Teilnehmenden im Formular Dateien an, standardmässig bis insgesamt 5 MB. Mit "Kopie an Absender" erhalten sie selbst eine Kopie der E-Mail.

![Teilnehmende ergänzen im Formular nur die Nachricht: Empfänger:innen und Betreff sind vorgegeben und nicht änderbar, die Adressen bleiben verborgen](assets/course_element_email_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein E-Mail aus Sicht der Teilnehmenden · 2026.12.24" }

Nennen Sie den Empfängerkreis im Titel des Kursbausteins (Tab "Titel und Beschreibung", Feld "Titel im Kursmenü"), etwa "Frage an die Betreuer:innen". So wissen die Teilnehmenden schon im Kursmenü, an wen sie schreiben. Die E-Mail-Adressen der Empfänger:innen bleiben aus Gründen des Datenschutzes verborgen.

Als Absender der E-Mail gilt die Person, die im Formular auf "Senden" klickt. Je nach Mail-Einstellungen von OpenOlat zeigt die E-Mail stattdessen die Adresse des Systems. Eine Antwort der Empfänger:innen geht in beiden Fällen an die Person, die das Formular abgeschickt hat.

Die Empfänger:innen legen Sie im Kurseditor im Tab "Empfänger" fest:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "E-Mail" > Tab "Empfänger"`

Dafür gibt es zwei Wege, die Sie auch kombinieren können:

* **Mitglieder des Kurses:** Mit "Versand an Kursbesitzer:innen", "Versand an Betreuer:innen" und "Versand an Teilnehmer:innen" geht die E-Mail an Mitglieder des Kurses und seiner [Gruppen](../groups/index.de.md). Die Auswahl beschreibt der nächste Abschnitt.
* **Beliebige Adressen:** Markieren Sie "Versand an E-Mail-Adressen", erscheint im selben Tab das Feld "E-Mail-Adressen". Dort tragen Sie die Adressen ein, an die die E-Mail gehen soll, auch Adressen von Personen ausserhalb von OpenOlat. Jede Adresse steht auf einer eigenen Zeile.

## Versand an Kursbesitzer:innen, Betreuer:innen und Teilnehmer:innen [:octicons-tag-16:{ title="ab Release 15.4 (OO-5147)" }](https://track.frentix.com/issue/OO-5147){:target="_blank"}

Markieren Sie die Checkboxen der Mitglieder, an die die E-Mail gehen soll. Bei "Versand an Betreuer:innen" und "Versand an Teilnehmer:innen" erscheint darunter eine Auswahl, mit der Sie bestimmen, welche gemeint sind:

* **Alle Betreuer:innen** und **Alle Teilnehmer:innen:** die Mitglieder des Kurses und aller Gruppen, die zum Kurs gehören. Ist der Kurs im [Course Planner](../area_modules/Course_Planner/index.de.md) einer Durchführung zugeordnet, kommen deren Mitglieder dazu.
* **Zuständige Betreuer:innen** (nur bei Betreuer:innen): die Betreuer:innen, die mit der schreibenden Person in derselben Gruppe oder Durchführung sind. Ist die Person als Teilnehmer:in direkt im Kurs eingetragen, sind es auch die Betreuer:innen, die dort eingetragen sind. Fehlen zuständige Betreuer:innen, geht die E-Mail an die Betreuer:innen, die direkt im Kurs eingetragen sind. Fehlen auch diese, geht sie an die Kursbesitzer:innen.
* **Alle Kursbetreuer:innen** und **Alle Kursteilnehmer:innen:** nur die Mitglieder des Kurses selbst und der Durchführung.
* **Alle Betreuer:innen der selektierten Gruppen** und **Alle Teilnehmer:innen der selektierten Gruppen:** nur die Mitglieder der Gruppen, die Sie darunter mit "Gruppe auswählen" oder "Lernbereich auswählen" bestimmen. Ein [Lernbereich](Learning_Areas.de.md) fasst mehrere Gruppen des Kurses zusammen.

![Das Häkchen bei "Versand an Betreuer:innen" öffnet die Auswahl, welche Betreuer:innen die E-Mail erhalten](assets/course_element_email_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, E-Mail, Tab Empfänger · 2026.12.24" }

## Betreff und Nachricht vorgeben {: #subject_message}

Im selben Tab geben Sie in den Feldern "Betreff (Vorlage)" und "Nachricht (Vorlage)" bei Bedarf einen Text vor:

* **Betreff:** Ein vorgegebener Betreff steht fest und gilt für jede E-Mail. Lassen Sie das Feld leer, geben die Teilnehmenden selbst einen Betreff ein (Pflichtfeld).
* **Nachricht:** Eine vorgegebene Nachricht passen die Teilnehmenden vor dem Senden beliebig an.

In beiden Feldern setzen Sie auch Variablen ein, etwa für den Namen der schreibenden Person oder den Namen des Kurses. Welche es gibt, zeigt der nächste Abschnitt.

Sichern Sie die Einstellungen mit "Speichern". Dafür muss mindestens eine der Checkboxen "Versand an …" markiert sein. Teilnehmende sehen die Änderungen, sobald Sie den Kurs [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).

## Einsatz von Variablen [:octicons-tag-16:{ title="ab Release 15.4 (OO-5070)" }](https://track.frentix.com/issue/OO-5070){:target="_blank"}

Folgende Variablen können im Betreff und im Text der E-Mail verwendet werden:

| Variable | Beschreibung |
| -----|----|
|  `$firstname` | Der Vorname der Teilnehmenden  |
| `$lastname` | Der Nachname der Teilnehmenden  |
| `$fullName` | Der volle Name der Teilnehmenden  |
| `$username` | Der Benutzername  |
| `$email` | Die E-Mailadresse der Teilnehmenden  |
| `$courseurl` | Die Internetadresse des Kurses  |
| `$coursename` | Der Name des Kurses wie auf der Infoseite  |
| `$coursedescription` | Die Beschreibung des Kurses wie auf der Infoseite  |

!!! note "Hinweis"

    Die Benutzervariablen beziehen sich auf die Person, die die E-Mail über den Button "Senden" auslöst und verschickt.

!!! tip "Tipp"

    Ein Element "E-Mail" mit ähnlichen Funktionen, jedoch ohne spezifische Konfiguration, findet man auch in der [Toolbar](Course_Settings_Toolbar.de.md).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Gruppen >](../groups/index.de.md)<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Lernbereiche >](Learning_Areas.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)

**Weiterführend**<br>
[Kursbaustein "Mitteilungen" >](Course_Element_Notifications.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)

[Zum Seitenanfang ^](#mail)
