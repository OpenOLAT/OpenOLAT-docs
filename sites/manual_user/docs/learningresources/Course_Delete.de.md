# Löschen (eines Kurses/einer Lernressource) {: #course_delete}

Brauchen Sie einen Kurs oder eine andere Lernressource nicht mehr, löschen Sie sie im Menü "Administration", einen Kurs zum Beispiel unter `Kurs > Administration > Löschen`. Im Autorenbereich steht "Löschen" auch im 3-Punkte-Menü der Tabellenzeile.

![Markierter Menüpunkt "Löschen" am Ende des Menüs Administration eines Kurses](assets/course_delete_v1_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses" }

Bei einem Kurs erscheint aus dem Menü "Administration" zuerst die Seite "Löschen" mit den Folgen, klicken Sie dort auf den Button "Löschen". Danach öffnet sich ein Dialog, bei den anderen Lernressourcen und im Autorenbereich öffnet er sich direkt. Wählen Sie im Dialog das Kontrollkästchen unter "Bestätigung" und klicken Sie auf "Löschen". Sollen die Besitzer:innen per E-Mail davon erfahren, wählen Sie vorher auch das Kontrollkästchen unter "E-Mail-Benachrichtigung". Systemadministrator:innen können diese Benachrichtigung vorgeben. Dann ist sie bereits gewählt, und nur Systemadministrator:innen können sie abwählen.

Die gelöschte Lernressource erhält den Status "Gelöscht" (früher "Papierkorb") und steht im Tab "Gelöscht":<br>
`Autorenbereich > Tab "Gelöscht"`<br>
Der Tab ist der Papierkorb für Lernressourcen: Bis zum endgültigen Löschen lässt sich die Lernressource [von hier wiederherstellen](#restore). Zugriff haben in dieser Zeit nur noch die Besitzer:innen sowie Lernressourcenverwalter:innen und Administrator:innen.

![Löschen, wiederherstellen, dauerhaft löschen: welchen Status eine Lernressource jeweils erhält](assets/course_delete_restore_v1_de.svg){ class="shadow lightbox" title="Löschen und Wiederherstellen einer Lernressource · 2026.12.23" }

Den Tab "Gelöscht" sehen Sie im Autorenbereich, wenn Sie die Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in haben. Fehlt er Ihnen, wenden Sie sich zum Wiederherstellen an Ihre Administrator:innen.

Systemadministrator:innen richten bei Bedarf ein, dass OpenOlat Kurse nach dem Kursende automatisch beendet und löscht, siehe [Automatischer Kurs-Lebenszyklus](../../manual_admin/administration/Automatic_Course_Lifecycle.de.md).


## Was beim Löschen entfernt wird {: #removed_on_delete}

Im Status "Gelöscht" bleibt die Lernressource mit ihrem Inhalt und ihren Daten erhalten. Die Verbindungen zu Personen und zu anderen Bereichen löst OpenOlat dagegen schon beim Löschen:

* Betreuer:innen, Teilnehmer:innen und Personen auf der Warteliste werden ausgetragen. Die Besitzer:innen bleiben eingetragen.
* Die Verknüpfungen mit Gruppen und mit Elementen im [Course Planner](../area_modules/Course_Planner/index.de.md) werden aufgehoben.
* Die Einträge im Katalog, die auf die Lernressource verweisen, werden gelöscht.
* Das "Angebot für Gäste" und die [Angebote](Access_configuration.de.md#offer) "Ohne Buchung" werden gelöscht. Die übrigen Angebote bleiben bestehen.
* Ausstehende Mitgliedschaften, also Aufnahmen, die noch auf eine Bestätigung warten, werden gelöscht.
* Die Abonnements von Betreuer:innen, Teilnehmer:innen und Personen auf der Warteliste für diese Lernressource werden gelöscht. Die Abonnements der Besitzer:innen bleiben bestehen.

!!! warning "Achtung"

    "Wiederherstellen" holt die Lernressource mit ihrem Inhalt zurück, die oben aufgeführten Mitglieder, Verknüpfungen, Katalogeinträge und Angebote aber nicht.


## Wiederherstellen {: #restore}

Haben Sie eine Lernressource versehentlich gelöscht oder brauchen Sie sie wieder, holen Sie sie als Besitzer:in, Lernressourcenverwalter:in oder Administrator:in zurück. Dafür gibt es zwei Wege:

* **Im Tab "Gelöscht"**: Wählen Sie im 3-Punkte-Menü der Tabellenzeile "Wiederherstellen". Für mehrere Lernressourcen markieren Sie die Zeilen und klicken über der Tabelle auf den Button "Wiederherstellen". Sie bleiben dabei im Autorenbereich.
* **In der Lernressource**: Wählen Sie im Menü "Administration" den Menüpunkt "Wiederherstellen", er steht dort an der Stelle von "Löschen". OpenOlat schliesst danach die Lernressource und bringt Sie dorthin zurück, wo Sie sie geöffnet haben, in der Regel in den Autorenbereich. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9941)" }](https://track.frentix.com/issue/OO-9941)

![Gelöschte Kurse am Status erkennen und über die Buttons oder das 3-Punkte-Menü wiederherstellen oder dauerhaft löschen](assets/course_delete_restore_tab_v1_de.png){ class="shadow lightbox" title="Tab Gelöscht im Autorenbereich, Ansicht für Administrator:innen · 2026.12.23" }

Auf beiden Wegen bestätigen Sie mit "Wiederherstellen", und OpenOlat meldet "Der Eintrag wurde wiederhergestellt."

Ein Kurs hat danach den Status "Beendet", jede andere Lernressource den Status "Vorbereitung". Sie finden den Kurs im Tab "Meine Kurse" und jede andere Lernressource im Tab "Meine Einträge", wenn Sie dort Besitzer:in sind. Soll der Kurs wieder laufen, setzen Sie seinen Status zum Beispiel auf "Veröffentlicht" und nehmen die Mitglieder neu auf.

!!! warning "Achtung"

    Hat der automatische Kurs-Lebenszyklus den Kurs gelöscht, passen Sie nach dem Wiederherstellen das Enddatum unter [Kurseinstellungen - Tab Durchführung](Course_Settings_Execution.de.md#execution_period) an. Sonst löscht der nächste Lauf den Kurs erneut.


## Endgültig löschen {: #delete_permanently}

Administrator:innen und Lernressourcenverwalter:innen löschen eine Lernressource im Tab "Gelöscht" endgültig, mit dem Button "Dauerhaft löschen". Danach lässt sie sich nicht mehr wiederherstellen.

Bei einem Kurs archiviert OpenOlat vorher die Benutzerdaten, z.B. Testresultate, als Excel-Datei. Das Archiv liegt in den [persönlichen Dateien](../personal_menu/File_Hub.de.md#personal_files) der Person, die den Kurs dauerhaft löscht. Löscht der automatische Kurs-Lebenszyklus den Kurs, liegt es in den persönlichen Dateien einer Administrator:in.


## Weiterführende Informationen {: #further_information}

[Persönliche Werkzeuge: File Hub >](../personal_menu/File_Hub.de.md)<br>
[Automatischer Kurs-Lebenszyklus >](../../manual_admin/administration/Automatic_Course_Lifecycle.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../../manual_how-to/lifecycle/lifecycle.de.md)

[Zum Seitenanfang ^](#course_delete)
