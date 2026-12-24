# Dateien und Ordner {: #files_and_folders}

![Ausgewählter Eintrag Dateien und Ordner im Menü Core-Konfiguration der System-Administration, zwischen E-Mail und WebDAV](assets/core_config_files_and_folders_v3_de.png){ width="196" class="aside-right lightbox" }

Die allgemeinen Einstellungen zu Dateien und Ordnern finden Sie in der System-Administration unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner`

Über der Ansicht stehen fünf Schaltflächen nebeneinander, die Segmente. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter:

* [Überblick](#files_and_folders_overview)<br>mit Kennzahlen zu Dateien, Versionen, gelöschten Dateien und Miniaturansichten
* [Konfiguration](#files_and_folders_configuration) für Einstellungen zu
    * [Versionierung](#files_and_folders_configuration_versions)
    * [Lizenz](#files_and_folders_configuration_license)
    * der [Frist, nach der Dateien im Papierkorb endgültig gelöscht werden](#files_and_folders_configuration_trash)
* [Quotas](#files_and_folders_quotas)<br>zur Festlegung des Speicherplatzes für alle Ordner
* [Grosse Dateien](#files_and_folders_large_files)<br>zum Auffinden besonders grosser Dateien, die die Quota belasten
* [Papierkorb](#files_and_folders_trash)<br>zur Ansicht des Papierkorb-Inhalts

---

## Überblick [:octicons-tag-16:{ title="ab Release 14.2 (OO-4375)" }](https://track.frentix.com/issue/OO-4375) {: #files_and_folders_overview}

Im Segment "Überblick" erhalten Systemadministrator:innen einen schnellen Gesamtüberblick über die Anzahl und die Grösse von OpenOlat Dateien, Versionen, gelöschten Dateien und Miniaturansichten.

Aus dem Überblick führen Links direkt in die zugehörigen Ansichten: "Zeige grosse Dateien", "Zeige gelöschte Dateien" und "Zeige Versionseinstellungen". Mit "Miniaturansichten zurücksetzen" löscht OpenOlat nach einer Rückfrage alle bestehenden Miniaturansichten. OpenOlat erzeugt sie neu, sobald ein Ordner sie wieder anzeigt. Der Button "Neu berechnen" ermittelt die Kennzahlen neu.

[zum Seitenanfang ^](#files_and_folders)


## Konfiguration {: #files_and_folders_configuration}


### Versionierung {: #files_and_folders_configuration_versions}


Bei eingeschalteter Versionierung legt OpenOlat beim Überschreiben einer Datei eine neue Version an (auch Revision genannt). Ältere Versionen eines Dokumentes können heruntergeladen und bei Bedarf wiederhergestellt werden. Ist die Versionierungsfunktion eingeschaltet, so können Dateien auch gesperrt werden, z.B. wenn eine Person an einem Dokument arbeitet und verhindern möchte, dass eine andere Person zwischenzeitlich eine neue Version erstellt.

Die Versionierung ist in allen Ordnern des Systems vorhanden: "Persönliche Dateien", Gruppenordner, Kursordner, Ressourcenordner und Kursbausteine "Ordner".

Im Abschnitt "Versionierung" schalten Sie die Funktion mit dem Schalter "Versionierung aktiviert" ein oder aus. Erst bei eingeschalteter Versionierung erscheinen die Auswahlliste "Anzahl Versionen", die Angabe "Versionen Grösse" mit dem Speicherplatz aller Versionen und der Button "Versionen aufräumen". In der Auswahlliste "Anzahl Versionen" legen Sie die maximale Anzahl von Versionen für eine Datei fest; der Wert "Unlimitiert" hebt die Begrenzung auf.

**Button "Versionen aufräumen"**<br>
Senken Sie die Anzahl Versionen, etwa von 5 auf 2, hat eine Datei mit 5 Versionen 3 überzählige Versionen. OpenOlat löscht die überzähligen Versionen einer Datei, sobald von dieser Datei eine neue Version entsteht. Um die überzähligen Versionen aller Dateien sofort zu löschen, klicken Sie auf "Versionen aufräumen" und bestätigen die Rückfrage. Danach lassen sich diese Versionen nicht mehr wiederherstellen.

### Lizenz {: #files_and_folders_configuration_license}

Sind Lizenzen für Ordner eingeschaltet (siehe [Lizenzen](Licenses.de.md#licences_activation)), legt im Abschnitt "Lizenz" die Checkbox "Lizenzprüfung bei neuen Dateien erzwingen" fest, ob neue Dateien in einem Ordner eine Lizenzangabe brauchen. Fehlt die Angabe beim Hochladen oder Kopieren, fragt OpenOlat in einem Dialog nach der "Lizenz", zum Beispiel CC BY-NC-ND, und nach dem "Lizenzgeber".


### Papierkorb {: #files_and_folders_configuration_trash}

Im Abschnitt "Papierkorb" legt das Feld "Nach x Tagen aus dem Papierkorb löschen" fest, nach welcher Zeit die im Papierkorb liegenden Dateien endgültig gelöscht werden.

Den aktuellen Inhalt des Papierkorbs sehen Sie im Segment "Papierkorb".

[zum Seitenanfang ^](#files_and_folders)



## Quotas {: #files_and_folders_quotas}

Damit der Platz der Instanz planbar bleibt, legen Sie als Systemadministrator:in im Segment "Quotas" fest, wie viel Speicher die Ordner und das Media Center höchstens belegen dürfen. Jede Quota trägt zwei Werte: "Quota (KB)" begrenzt den ganzen Ordner, "Upload-Limite (KB)" eine einzelne hochgeladene Datei.

Wie viel Platz ein Ordner erhält, bestimmen Sie selbst. Sie legen die Werte systemweit für eine Art von Ordnern fest, je nach Rolle der Person für die persönlichen Dateien und das Media Center, oder einzeln für eine Person, eine Gruppe oder einen bestimmten Ordner.

Mit dem Button "Quota hinzufügen" legen Sie eine Quota an, mit den Aktionen "Bearbeiten" und "Löschen" in der Tabelle passen Sie sie an oder entfernen sie. Hier ändern Sie auch die Standardwerte, deren Pfad mit "::DEFAULT::" beginnt.

Folgende Standardwerte gelten systemweit:

Systemweite Quotas | Anwendungsbereich
---------|----------
::DEFAULT::BLOGSPODCASTS | Lernressourcen Blog und Podcast
::DEFAULT::COACHFOLDER | Betreuer:innen Ordner im Kurs
::DEFAULT::COMMENTS | An Kommentare angehängte Dateien (Button "Datei anhängen") [:octicons-tag-16:{ title="ab Release 19.0.4 (OO-7759)" }](https://track.frentix.com/issue/OO-7759)
::DEFAULT::COURSEDOCUMENTS | Kurstool "Dokumente" (Kursmenü)
::DEFAULT::COURSEFOLDERS | Ablageordner des Kurses und Ressourcenordner (Shared Folder)
::DEFAULT::GROUPS | Ordner in Gruppen
::DEFAULT::NODEFOLDERS | Kursbaustein "Ordner"
::DEFAULT::NODEPARTFOLDERS | Kursbaustein "Teilnehmer:innen Ordner"
::DEFAULT::POWERUSERS | "Persönliche Dateien" und Media Center von Autor:innen, Lernressourcenverwalter:innen und Administrator:innen
::DEFAULT::REPOSITORY | Lernressourcen wie Content Package oder Tests
::DEFAULT::USERS | "Persönliche Dateien" und Media Center aller übrigen Benutzer:innen

In den Dialogen "Quota hinzufügen" und "Quota editieren" führt die Liste "Default Quotas" die Werte "::DEFAULT::USERS" und "::DEFAULT::POWERUSERS" als "Normale Benutzer:innen" und "Poweruser (Autor:innen)".

Individuelle Quotas übersteuern den Standardwert und gelten beispielsweise nur für einen ganz bestimmten Kursordner oder für die persönlichen Dateien einer ganz bestimmten Person. Sie legen eine individuelle Quota mit dem Button "Quota hinzufügen" an und tragen im Feld "Pfad" den Pfad des Ordners ein.

Spezifische Quotas | Anwendungsbereich
---------|----------
/course/101032323838456/coursefolder | Ablageordner eines bestimmten Kurses
/cts/folders/BusinessGroup/414156565 | Ordner in einer bestimmten Gruppe
/homes/mmusterfrau | "Persönliche Dateien" der Person mit dem Anmeldenamen mmusterfrau
/HomeSite/"Identität"/MediaCenter/0/My/0 | Media Center einer bestimmten Person

"::DEFAULT::USERS" und "::DEFAULT::POWERUSERS" gelten zugleich für die persönlichen Dateien und für das Media Center einer Person. Wer einen dieser Werte erhöht, gibt damit allen Personen, für die er gilt, mehr Platz in beiden. Soll nur eine einzelne Person mehr Platz im Media Center erhalten, setzen Sie für sie eine individuelle Quota. Sie gilt allein für das Media Center dieser Person. [:octicons-tag-16:{ title="ab Release 18.1 (OO-7024)" }](https://track.frentix.com/issue/OO-7024)

![Zwei Wege zu mehr Platz im Media Center, für eine Person oder für alle einer Rolle, mit Ort und Auswirkung](assets/media_center_quota_ways_v1_de.svg){ class="shadow lightbox" title="Mehr Speicherplatz im Media Center" }

Die Quotas für die persönlichen Dateien und das Media Center einer Person legen Sie am einfachsten in der Benutzerverwaltung an, im Tab "Quota" ihres Kontos. Dort setzt OpenOlat den Pfad selbst ein, siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md#quota).

Tragen Sie den Pfad des Media Centers im Segment "Quotas" selbst ein, brauchen Sie die Identität der Person: die Nummer, die OpenOlat jedem Konto fest zuteilt. Der Pfad der persönlichen Dateien enthält den Anmeldenamen (`/homes/mmusterfrau`), der Pfad des Media Centers die Identität, etwa `/HomeSite/1212022784/MediaCenter/0/My/0`. Sie finden die Nummer in der Benutzerverwaltung:<br>
`Benutzerverwaltung > "Name der Person"`<br>
Auf der Seite "Kontoeinstellungen verwalten" steht sie in der Tabelle oben in der ersten Zeile "Identität".

![Feld Pfad mit dem Media-Center-Pfad einer Person markiert, darunter Quota (KB), Upload-Limite (KB) und die Liste Default Quotas](assets/core_config_files_and_folders_quota_add_v1_de.png){ class="shadow lightbox" title="Dialog Quota hinzufügen im Segment Quotas" }

[zum Seitenanfang ^](#files_and_folders)



## Grosse Dateien {: #files_and_folders_large_files}

Im Segment "Grosse Dateien" suchen Systemadministrator:innen gezielt nach grossen Dateien und sehen, wo sie liegen und wer sie abgelegt hat.

Die Suchmaske kombiniert Zeit-, Mengen- und Statusfilter:

* "Datei neuer als" und "Datei älter als" für das Erstellungsdatum
* "Bearbeitet neuer als" und "Bearbeitet älter als" für die letzte Änderung
* "Gesperrt neuer als" und "Gesperrt älter als" für den Zeitpunkt der Sperrung
* "Min. Anzahl Versionen", "Mindestanzahl Downloads" und "Min. Grösse (MB)" als Untergrenzen
* "Max. Anzahl Ergebnisse" für die Länge der Trefferliste
* "Gelöscht", "Version" und "Gesperrt" mit je einer Auswahl, die nur Dateien mit oder ohne diesen Zustand zeigt oder mit "Beide" alle

Der Button "Suche" erstellt die Trefferliste, "Reset" leert die Filter.

![Suchmaske mit Filtern nach Datum, Versionen, Mindestanzahl Downloads und Mindestgrösse, darunter die Trefferliste mit Name, Grösse und Kontext](assets/core_config_files_and_folders_tab_large_files_screen_v2_de.png){ class="shadow lightbox" title="Segment Grosse Dateien unter Dateien und Ordner · 2026.10.07" }

Die Trefferliste zeigt Name, Grösse und Kontext jeder Datei. Ein Klick auf den Kontext nennt den Pfad, auch wenn dort "Unknown" steht, weil OpenOlat den Ort nicht zuordnen kann. Wer die Datei abgelegt hat, zeigt die Spalte "Autor:in", die Sie über das Zahnrad-Symbol der Tabelle einblenden. In der letzten Spalte öffnet die Aktion "E-Mail absenden" einen Dialog mit einer vorformulierten Nachricht an die Person, welche die Datei abgelegt hat. Die Nachricht bittet darum, die Datei zu prüfen und bei Bedarf zu entfernen.

Mit dem Button "Metadaten aufräumen" gleicht OpenOlat die Dateien im Dateisystem mit den Metadaten in der OpenOlat-Datenbank ab. Metadaten sind die Angaben, die OpenOlat zu jeder Datei speichert, etwa Titel, Lizenz und Anzahl Downloads. Fehlt eine Datei im Dateisystem und hat sie keine Versionen, löscht OpenOlat ihre Metadaten samt ihren Miniaturansichten. Der Abgleich startet nach einer Rückfrage und kann mehrere Minuten dauern.

[zum Seitenanfang ^](#files_and_folders)


## Papierkorb [:octicons-tag-16:{ title="ab Release 19.0 (OO-7541)" }](https://track.frentix.com/issue/OO-7541) {: #files_and_folders_trash}

Alle gelöschten Dateien der Instanz gelangen zunächst in den Papierkorb. Dort werden sie nach einer bestimmten Zeit automatisch gelöscht oder können von Systemadministrator:innen gezielt ausgewählt und sofort endgültig gelöscht werden.

Dateien aus dem Papierkorb eines Ordners holt zurück, wer in diesem Ordner löschen darf. Diese Personen sehen im Papierkorb des Ordners alle gelöschten Einträge, nicht nur die eigenen. Wie das geht, steht unter [Papierkorb](../../manual_user/basic_concepts/Folder_Concept/Folder_Trash.de.md).

Wie lange gelöschte Dateien im Papierkorb bleiben, legen Sie im Segment "Konfiguration" fest.

![Feld Nach x Tagen aus dem Papierkorb löschen mit dem Wert 180](assets/core_config_files_and_folders_tab_configuration_trash_v1_de.png){ class="shadow lightbox" title="Segment Konfiguration unter Dateien und Ordner" }

[zum Seitenanfang ^](#files_and_folders)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Lizenzen >](Licenses.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[Papierkorb >](../../manual_user/basic_concepts/Folder_Concept/Folder_Trash.de.md)

**Weiterführend**<br>
[Media Center: Konzept >](../../manual_user/basic_concepts/Media_Center_Concept/index.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../../manual_user/personal_menu/File_Hub.de.md)<br>
[Mit welchen Massnahmen kann ich den Speicherverbrauch reduzieren? >](../../manual_how-to/reduce_storage_consumption/reduce_storage_consumption.de.md)

[zum Seitenanfang ^](#files_and_folders)
