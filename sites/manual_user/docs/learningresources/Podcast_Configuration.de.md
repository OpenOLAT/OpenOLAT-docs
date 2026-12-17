# Podcast im Kursbaustein konfigurieren {: #config}

Die folgenden Ausführungen zur Konfiguration beziehen sich auf Podcasts in Kursen. Was für den Podcast in allen Kursen gilt, etwa ob Episoden bewertet und kommentiert werden können, legen Sie in der Lernressource fest, siehe [Podcast: Administration](Podcast_Administration.de.md).

## Tab "Podcast-Lerninhalt"

Nachdem Sie im Kurseditor einen Kursbaustein "Podcast" eingefügt haben, finden Sie die Konfigurationen zu Lernressource und Berechtigungen im Tab "Podcast-Lerninhalt" des Kursbausteins:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Podcast" > Tab "Podcast-Lerninhalt"`

### Podcast auswählen {: #select_podcast}

Solange Sie keinen Podcast ausgewählt haben, zeigt der Tab "Podcast-Lerninhalt" den Hinweis "Noch kein Podcast ausgewählt" und bietet vier Wege an:

* **Auswählen:** Sie wählen eine vorhandene Podcast-Lernressource aus dem Autorenbereich.
* **Erstellen:** Sie erstellen direkt im Kursbaustein eine neue Podcast-Lernressource.
* **Import:** Sie importieren eine Podcast-Lernressource, die als Exportdatei vorliegt.
* **Per URL einbinden:** Sie binden einen externen Podcast aus dem Internet über die Adresse seines Feeds ein.

![Tab Podcast-Lerninhalt ohne gewählten Podcast: Unter "Noch kein Podcast ausgewählt" stehen die vier Wege Auswählen, Erstellen, Import und Per URL einbinden direkt als Buttons zur Wahl](assets/podcast_configuration_tab_learning_content_empty_v1_de.png){ class="shadow lightbox" title="Tab Podcast-Lerninhalt im Kurseditor · 2026.12.17" }

Mit "Auswählen" öffnet sich der Dialog "Podcast auswählen". Er zeigt zuerst die Ansicht "Meine Podcasts" mit allen Podcasts, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Podcasts und dann auf "Auswählen", um den Podcast dem Kursbaustein zuzuordnen. Welche Podcasts die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).

Mit "Erstellen" und "Import" entsteht ein Podcast, dem Sie eigene Audio- und Video-Episoden hinzufügen. Mit "Per URL einbinden" legt OpenOlat ebenfalls eine Lernressource "Podcast" an. Die Episoden eines externen Podcasts entstehen ausserhalb von OpenOlat, und der Kursbaustein zeigt sie an.

Ist ein Podcast ausgewählt, zeigt der Tab "Podcast-Lerninhalt" seinen Titel und unter "Einträge" die Zahl der Episoden, bei einem externen Podcast die URL, und ob "Beiträge bewerten" und "Beiträge kommentieren" eingeschaltet sind. Diese Optionen legen Sie in der Lernressource fest, siehe [Podcast: Administration](Podcast_Administration.de.md#tab_options). Mit "Vorschau" sehen Sie sich den Podcast an. Mit dem Button "Lernressource bearbeiten" öffnen Sie die Lernressource "Podcast". Den Button sehen Besitzer:innen des Podcasts, Lernressourcenverwalter:innen und Administrator:innen.

Mit "Ersetzen" wählen Sie einen anderen Podcast aus. Über den Pfeil daneben setzen Sie an seine Stelle einen neu erstellten, importierten oder per URL eingebundenen Podcast.

![Tab Podcast-Lerninhalt mit gewähltem Podcast: Mit "Ersetzen" wählen Sie einen anderen Podcast, mit "Lernressource bearbeiten" öffnen Sie den gewählten](assets/podcast_configuration_tab_learning_content_selected_v1_de.png){ class="shadow lightbox" title="Tab Podcast-Lerninhalt mit gewähltem Podcast · 2026.12.17" }


### Externen Podcast einbinden {: #external_podcast}

Für einen externen Podcast aus dem Internet benötigen Sie die Adresse seines RSS-Feeds. Diese Adresse ist eine andere als der Link zu einer einzelnen Audio- oder Videodatei.

Wählen Sie im Tab "Podcast-Lerninhalt" die Option "Per URL einbinden". Im Feld "URL" geben Sie die Adresse des RSS-Feeds ein. Der Feed muss über das öffentliche Internet erreichbar sein, denn OpenOlat ruft ihn vom Server aus ab. Ist in der System-Administration unter `Administration > Login > Sicherheit` der Schutz "SSRF-Mitigation" eingeschaltet, ruft OpenOlat keinen Feed aus dem lokalen Netz ab, etwa von einem Server im Netz Ihrer Organisation, siehe [Sicherheit](../../manual_admin/administration/Login_Security.de.md#ssrf). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310){:target="_blank"}

Die Adresse eines Podcast-Feeds endet häufig auf .xml oder .rss und enthält oft die Begriffe "feed", "rss" oder "podcast". Sobald der Podcast eingebunden ist, zeigt der Kursbaustein seine Episoden an.

![Eingebundener externer Podcast mit Episodenliste, Filtern und Abonnement-Icons für RSS, iTunes und iOS](assets/Podcast_extern.png){ class="shadow lightbox" title="Kursbaustein Podcast im Kurs" }

### Metadaten anzeigen {: #metadata}

Unter "Metadaten-Konfiguration" legen Sie mit "Beschreibung anzeigen", "Titel anzeigen" und "Bild anzeigen" fest, welche Angaben der Podcast-Lernressource der Kursbaustein im Kurs über den Episoden zeigt. Die Angaben selbst pflegen Sie in der Lernressource unter `Podcast > Administration > Einstellungen > Info`, siehe [Podcast: Administration](Podcast_Administration.de.md#tab_info). Bei einem externen Podcast übernimmt OpenOlat sie aus dem Feed.


### Berechtigungen {: #permissions}

Im Bereich "Berechtigungen" legen Sie fest, wer den Podcast moderiert und wer Episoden erstellt. Besitzer:innen des Kurses haben im Podcast immer alle Rechte. Die Oberfläche nennt die Episoden in diesem Bereich "Beiträge".

Mit dem Recht "Moderator" bearbeiten und löschen Personen alle Episoden und Kommentare des Podcasts, erstellen selbst Episoden und ändern seinen Titel und seine Beschreibung. Bei einem neuen Kursbaustein ist dafür die Checkbox "Betreuer:innen" eingeschaltet.

Mit dem Recht "Beiträge erstellen" laden Personen Audio- und Video-Episoden hoch und beschreiben sie. So stellen auch Teilnehmende Episoden ein, ohne den ganzen Podcast zu moderieren. Bei einem neuen Kursbaustein sind dafür die Checkboxen "Betreuer:innen" und "Teilnehmer:innen" eingeschaltet. "Beiträge erstellen" erscheint, sobald dem Kursbaustein ein Podcast mit eigenen Episoden zugewiesen ist.

Mit dem Schalter "Erweiterte Konfiguration anzeigen" vergeben Sie beide Rechte gezielt an Rollen, einzelne Mitglieder oder Gruppen des Kurses und begrenzen sie auf einen Zeitraum. Die Tabelle dazu beschreibt die Seite [Blog im Kursbaustein konfigurieren](Blog_Configuration.de.md#moderator).

!!! warning "Achtung"

    Beachten Sie die Upload- und Speichergrenzen (Quota) des Podcasts, siehe [Podcast: Administration](Podcast_Administration.de.md#tab_quota), und laden Sie möglichst kleine Dateien hoch.


### Rechte für Teilnehmende {: #participants}

Teilnehmende hören die Audio-Episoden, sehen die Video-Episoden und blättern durch die Episodenliste. Sind in der Lernressource "Beiträge kommentieren" und "Beiträge bewerten" eingeschaltet, kommentieren sie jede Episode, bewerten sie mit Sternen und löschen ihre eigenen Kommentare. Mit einem Abonnement erfahren sie von neuen Episoden. Mit dem Recht "Beiträge erstellen" laden Teilnehmende selbst Episoden hoch.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Podcast: Administration >](Podcast_Administration.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Sicherheit >](../../manual_admin/administration/Login_Security.de.md)<br>
[Blog im Kursbaustein konfigurieren >](Blog_Configuration.de.md)

**Weiterführend**<br>
[Wie erstelle ich einen Podcast? >](../../manual_how-to/podcast/podcast.de.md)<br>
[Podcasts anhören und ansehen >](../learningresources/Podcast_listen_and_watch.de.md)

[Zum Seitenanfang ^](#config)