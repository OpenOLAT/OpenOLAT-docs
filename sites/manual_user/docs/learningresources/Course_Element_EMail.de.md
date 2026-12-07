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



Der Kursbaustein "E-Mail" dient als Kontaktformular: Teilnehmende schreiben darüber eine E-Mail an Empfänger:innen, die Sie im Kurseditor festlegen. Abgeschickt wird die E-Mail von der Person, die das Formular ausfüllt und auf "Senden" klickt. Je nach Mail-Einstellungen der Instanz steht als Absender trotzdem die Adresse der OpenOlat-Instanz, damit die E-Mail nicht abgewiesen oder als Spam aussortiert wird. Eine Antwort der Empfänger:innen geht auch dann an die Person, die das Formular abgeschickt hat.

Die Empfänger:innen legen Sie im Kurseditor im Tab "Empfänger" fest. Dafür gibt es zwei Wege, die Sie auch kombinieren können:

* **Mitglieder des Kurses:** Mit "Versand an Kursbesitzer:innen", "Versand an Betreuer:innen" und "Versand an Teilnehmer:innen" geht die E-Mail an Mitglieder des Kurses und seiner [Gruppen](../groups/index.de.md). Die Auswahl beschreibt der nächste Abschnitt.
* **Beliebige Adressen:** Markieren Sie "Versand an E-Mail-Adressen", erscheint im selben Tab das Feld "E-Mail-Adressen". Dort tragen Sie die Adressen ein, an die die E-Mail gehen soll, auch Adressen von Personen ausserhalb von OpenOlat. Jede Adresse steht auf einer eigenen Zeile.

## Versand an Kursbesitzer:innen, Betreuer:innen und Teilnehmer:innen [:octicons-tag-16:{ title="ab Release 15.4 (OO-5147)" }](https://track.frentix.com/issue/OO-5147){:target="_blank"}

Markieren Sie die Checkboxen der Mitglieder, die Sie anschreiben möchten. Markieren Sie "Versand an Betreuer:innen" oder "Versand an Teilnehmer:innen", erscheint darunter eine Auswahl, mit der Sie bestimmen, welche gemeint sind:

* **Alle Betreuer:innen** und **Alle Teilnehmer:innen:** die Mitglieder des Kurses und aller Gruppen, die zum Kurs gehören.
* **Alle Kursbetreuer:innen** und **Alle Kursteilnehmer:innen:** nur die Mitglieder, die direkt im Kurs eingetragen sind, ohne die Gruppen.
* **Alle Betreuer:innen der selektierten Gruppen** und **Alle Teilnehmer:innen der selektierten Gruppen:** nur die Mitglieder der Gruppen, die Sie darunter mit "Gruppe auswählen" oder "Lernbereich auswählen" bestimmen. Ein [Lernbereich](Learning_Areas.de.md) fasst mehrere Gruppen des Kurses zusammen. Zur Wahl stehen die Gruppen des Kurses.
* **Zuständige Betreuer:innen** (nur bei Betreuer:innen): die Betreuer:innen dort, wo die schreibende Person Teilnehmer:in ist: im Kurs selbst, in einer Gruppe des Kurses oder in einer Durchführung, zu der der Kurs gehört. Gibt es keine, geht die E-Mail an die Betreuer:innen, die direkt im Kurs eingetragen sind, und fehlen auch diese, an die Kursbesitzer:innen.

Ohne gewählte Empfänger:innen lässt sich der Tab nicht speichern.

Im selben Tab "Empfänger" können Sie in den Feldern "Betreff (Vorlage)" und "Nachricht (Vorlage)" optional Standardwerte vorgeben.

 * **Betreff:** Wird der Betreff vorgegeben so kann dieser von den Teilnehmenden nicht angepasst werden. Wird der Betreff in der Vorlage leer gelassen, so müssen die Teilnehmenden einen eigenen Betreff festlegen (Pflichtfeld).
 * **Nachricht:** Die vordefinierte Nachricht kann beim Versand einer E-Mail durch die Teilnehmenden beliebig editiert werden.

Zudem kann die Nachricht / der Betreff mit dem Einsatz von Variablen persönlicher und kursbezogen gestaltet werden.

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

Geben Sie durch einen geeigneten Kurztitel des Kursbausteins "E-Mail" Ihren Kursteilnehmer:innen einen Hinweis darauf, an welchen Empfängerkreis diese Nachricht versendet wird. Im E-Mail-Formular selbst werden die Empfängeradressen aus Gründen des Datenschutzes nicht angezeigt.

!!! tip "Tipp"

    Ein Element "E-Mail" mit ähnlichen Funktionen, jedoch ohne spezifische Konfiguration, findet man auch in der [Toolbar](Course_Settings_Toolbar.de.md).

## Weiterführende Informationen {: #further_information}

[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Gruppen >](../groups/index.de.md)<br>
[Lernbereiche >](Learning_Areas.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)

[Zum Seitenanfang ^](#mail)
