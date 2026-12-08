# Logfiles: Aufzeichnung der Kursaktivitäten {: #record_of_course_activities}

Wer nachvollziehen will, wie ein Kurs genutzt wird, wertet die Logfiles aus: OpenOlat zeichnet darin die Kursaktivitäten der Teilnehmenden und der Kursautor:innen auf.

## Logfiles archivieren {: #archive_logfiles}

Innerhalb eines Kurses archivieren Sie die Logfiles im Werkzeug [Archivierung & Reports](Course_Archiving/index.de.md) unter:<br>
`Kurs > Administration > Archivierung & Reports > Logfiles`

Zur Auswahl stehen:

* Admin-Logfile mit personalisierten Daten der Kursautor:innen
* Statistik-Logfile mit pseudonymisierten Daten der Teilnehmenden
* Teilnehmer:innen-Logfile mit detaillierten, personalisierten Daten der Teilnehmenden

Mit den Feldern "von" und "bis" begrenzen Sie die Logfiles auf einen Zeitraum, beide Felder sind optional. Der Zeitraum schliesst den Tag im Feld "bis" ein. Mit "Archivieren" erstellt OpenOlat die gewählten Logfiles und benachrichtigt Sie per E-Mail, sobald die ZIP-Datei bereitliegt. Das Bild zeigt die Auswahl, wie Besitzer:innen sie sehen.

![Auswahl aus Admin-Logfile und Statistik-Logfile, Statistik-Logfile angewählt, Zeitraum von und bis gesetzt](assets/course_archive_reports_logfiles_v2_de.png){ class="shadow lightbox" title="Logfiles im Werkzeug Archivierung & Reports · 2026.10.02" }

## Wer welche Logfiles archivieren darf {: #permissions}

Logfiles archivieren können Besitzer:innen des Kurses sowie Lernressourcenverwalter:innen und Administrator:innen der Organisation, zu welcher der Kurs gehört. Besitzer:innen und Lernressourcenverwalter:innen wählen zwischen Admin-Logfile und Statistik-Logfile. Das Kursrecht "Datenarchivierung" öffnet das Werkzeug Archivierung & Reports, nicht aber die Logfiles. Wer nur über dieses Kursrecht verfügt, sieht unter Logfiles die Meldung "Sie sind nicht berechtigt, diese Logfiles zu archivieren."

!!! info "Datenschutz"

    Aus Datenschutzgründen ist das Teilnehmer:innen-Logfile mit den personalisierten Daten der Teilnehmenden nur für Administrator:innen der Organisation verfügbar, zu welcher der Kurs gehört.

## Wo die ZIP-Datei liegt {: #zip_file}

OpenOlat legt die gewählten Logfiles als ZIP-Datei (z.B. _CourseLogFiles_2010-01-28_14-55-55.zip_) in den [persönlichen Dateien](../personal_menu/File_Hub.de.md#personal_files) im Ordner `private/archive/"Kurstitel"` ab. Die ZIP-Datei enthält je gewähltes Logfile eine Datei: _course_admin_log.xlsx_ für das Admin-Logfile, _course_statistic_log.xlsx_ für das Statistik-Logfile und _course_user_log.xlsx_ für das Teilnehmer:innen-Logfile.

## Logfiles auswerten {: #evaluate_logfiles}

Jede Zeile eines Logfiles hält eine Aktion fest: wann sie stattfand, wer sie ausführte und was sie mit welchem Kursobjekt tat. Die Spalten zur Aktion sind in allen drei Logfiles gleich. Das Admin-Logfile und das Teilnehmer:innen-Logfile nennen zusätzlich Angaben zur Person.

In der Datei _course_statistic_log.xlsx_ erhält jede:r Teilnehmer:in statt des Namens eine Kennung aus 32 Zeichen (z.B. `e1c7eafdebc3c103fb8959e186326363`), die innerhalb eines Kurses gleich bleibt. Die Kennung steht in der zweiten Spalte, direkt nach dem Datum. Sie können so die Aktivitäten von Teilnehmer:in X im Kurs Y verfolgen, jedoch keine Vergleiche mit den Aktivitäten im Kurs Z machen, da Teilnehmer:in X im Kurs Z eine andere Kennung erhält. Die Kennung ist ein Pseudonym: Zusammen mit anderen Angaben, etwa dem Zeitpunkt eines Forumsbeitrags, lässt sie sich einer Person zuordnen. Behandeln Sie die Datei deshalb wie personenbezogene Daten.

Die Tabelle fasst die möglichen Einträge der Logfile-Spalten "actionCrudType" (Datenbankoperation), "actionVerb" (Aktion) und "actionObject" (bearbeitetes Kursobjekt) alphabetisch zusammen. Jede Spalte ist eine eigene Liste, die Werte einer Tabellenzeile gehören nicht zusammen:

actionCrudType| actionVerb| actionObject
---|---|---
c | add | calendar, chat, course, cpgetfile
r | copy | editor, efficency
u | denied | feed, feeditem, file, folder, forummessage, forumthread
d | do | glossary, gotonode, groupmanagement, group, grouparea, groupareaempty
e | edit | help
|  | exit | layout
|  | hide | node
|  | launch | owner
|  | lock | participant, publisher
|  | move | quota
|  | open | resource, rights, rightsempty
|  | remove | sharedfolder, spgetfile
|  | view | testattempts, testcomment, testid, testscore, testsuccess, tools, toolsempty
|  |  | waitingperson

Die Spalte "actionCrudType" fasst die Aktionen zu grundlegenden Datenbankoperationen zusammen. Für die Auswertung genügt meist die Spalte "actionVerb", die diese Operationen weiter aufschlüsselt. Die Werte der Spalte "actionCrudType" bedeuten:

* c = create (erstellen)
* r = retrieve (lesen, holen)
* u = update (verändern)
* d = delete (entfernen)
* e = exit (beenden)

Die Spalte "actionVerb" zeigt, welche Aktion die Person aus der Spalte "userName" mit dem Kursobjekt ausgeführt hat. Die Spalte "actionObject" nennt dieses Kursobjekt, also das Objekt, auf das sich die Datenbankoperation bezieht. Die Spalten "parentResName" und "targetResName" nennen das übergeordnete Objekt und das Objekt, auf das die Aktion zielt.

![Beispieleinträge mit den Spalten creationDate, userName, actionCrudType, actionVerb, actionObject, parentResName und targetResName](assets/course_statistic_log.gif){ class="shadow lightbox" title="Statistik-Logfile course_statistic_log.xlsx" }

Ein Beispiel ist die dritte Zeile im Bild. Ihre Werte stehen in der Reihenfolge der Spalten "actionCrudType", "actionVerb", "actionObject", "parentResName" und "targetResName":

`u / add / participant / [Gruppenname] / [Benutzername]`

Sie bedeutet, mit der Datenbankoperation update:

`Füge Benutzer [Benutzername] zu [Gruppenname] hinzu`

## Weiterführende Informationen {: #further_information}

[Kurs-Administration: Archivierung & Reports >](Course_Archiving/index.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../personal_menu/File_Hub.de.md)<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)

[Zum Seitenanfang ^](#record_of_course_activities)

