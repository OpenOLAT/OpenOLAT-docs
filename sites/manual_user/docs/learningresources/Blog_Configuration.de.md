# Blog im Kursbaustein konfigurieren {: #blog_configuration}

Einen Blog konfigurieren Sie an zwei Orten: im Kursbaustein und in der Lernressource. Im Kursbaustein legen Sie fest, welcher Blog im Kurs erscheint und wer darin moderiert und Einträge (Blogbeiträge) erstellt. Diese Seite beschreibt den Kursbaustein. Was für den Blog in allen Kursen gilt, legen Sie in der Lernressource fest, siehe [Blog: Administration](Blog_Administration.de.md).

Soll ein Blog überall im Kurs über ein Symbol in der Toolbar erreichbar sein statt als Punkt im Kursmenü, binden Sie ihn über die Toolbar des Kurses ein. Als [Besitzer:in](../basic_concepts/Roles/index.de.md#owner) des Kurses schalten Sie dazu unter `Kurs > Administration > Einstellungen > Tab "Toolbar"` die Checkbox "Blog" ein und wählen mit "Auswählen" eine Blog-Lernressource. Gibt es noch keine, erstellen Sie im selben Dialog eine neue, siehe [Toolbar](Course_Settings_Toolbar.de.md#blog). In diesem Blog erstellen und moderieren Besitzer:innen und [Betreuer:innen](../basic_concepts/Roles/index.de.md#coach) des Kurses die Einträge. Teilnehmende lesen die Einträge, kommentieren sie, wenn in der Lernressource die Option "Beiträge kommentieren" eingeschaltet ist, und bewerten sie, wenn die Option "Beiträge bewerten" eingeschaltet ist. Sollen Teilnehmende selbst Einträge schreiben, binden Sie den Blog als Kursbaustein ein. Ein Kurs kann beides haben: einen Blog in der Toolbar und zusätzlich Kursbausteine "Blog".

## Konfiguration im Kursbaustein "Blog" {: #blog_configuration_course_element}

Nachdem Sie im Kurseditor einen Kursbaustein "Blog" eingefügt haben, finden Sie die Konfigurationen zu Lernressource und Berechtigungen im Tab "Blog-Lerninhalt" des Kursbausteins:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Blog" > Tab "Blog-Lerninhalt"`

Die Darstellung des Kursbausteins legen Sie im Tab "Layout" fest. Wer den Kursbaustein wann sieht und öffnen kann, steuern Sie je nach Kurstyp in den Tabs "Sichtbarkeit" und "Zugang" (herkömmliche Kurse) oder im Tab "Lernpfad" (Lernpfadkurse).

![Standardwerte eines neuen Kursbausteins: keine Angaben der Lernressource eingeblendet, Betreuer:innen moderieren, Betreuer:innen und Teilnehmer:innen erstellen Einträge](assets/blog_configuration_tab_content_v2_de.png){ class="shadow lightbox" title="Tab Blog-Lerninhalt im Kurseditor · 2026.11.06" }



### Blog auswählen

Ist dem Kursbaustein noch kein Blog zugewiesen, wählen Sie einen der vier Wege:

* **Auswählen:** Sie wählen eine vorhandene Blog-Lernressource aus dem Autorenbereich.
* **Erstellen:** Sie erstellen eine neue Blog-Lernressource.
* **Import:** Sie importieren einen Blog, der als Exportdatei aus OpenOlat vorliegt.
* **Per URL einbinden:** Sie binden einen externen Blog ein.

Mit "Auswählen" öffnet sich der Dialog "Blog auswählen". Er zeigt zuerst die Ansicht "Meine Blogs" mit allen Blogs, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Blogs und dann auf "Auswählen", um den Blog dem Kursbaustein zuzuordnen. Welche Blogs die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).

Einen externen Blog binden Sie mit "Per URL einbinden" über die Adresse seines Feeds ein, also die Adresse, unter der der externe Blog seine Einträge bereitstellt, etwa als RSS-Feed. Der Feed muss über das öffentliche Internet erreichbar sein, denn OpenOlat ruft ihn vom Server aus ab. Ist in der System-Administration unter `Administration > Login > Sicherheit` der Schutz "SSRF-Mitigation" eingeschaltet, ruft OpenOlat keinen Feed aus dem lokalen Netz ab, etwa von einem Server im Netz Ihrer Organisation, siehe [Sicherheit](../../manual_admin/administration/Login_Security.de.md#ssrf). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310){:target="_blank"}

Ist ein Blog zugewiesen, tauschen Sie ihn mit "Ersetzen" gegen eine andere Blog-Lernressource aus. Mit "Vorschau" sehen Sie sich den Blog an, mit "Lernressource bearbeiten" öffnen Sie die Blog-Lernressource direkt. Den Button "Lernressource bearbeiten" sehen Besitzer:innen des Blogs, Lernressourcenverwalter:innen und Administrator:innen. Über den Pfeil neben "Ersetzen" setzen Sie an die Stelle des Blogs einen neu erstellten, importierten oder per URL eingebundenen Blog.

Der Kasten des zugewiesenen Blogs zeigt die Anzahl Einträge, bei einem externen Blog die URL, und ob "Beiträge bewerten" und "Beiträge kommentieren" eingeschaltet sind. Diese Optionen legen Sie in der Lernressource fest, die Sie mit "Lernressource bearbeiten" öffnen: `Blog > Administration > Einstellungen > Optionen`, siehe [Blog: Administration](Blog_Administration.de.md#tab_options).

![Zugewiesener Blog mit Einträgen und Optionen, Buttons Vorschau und Ersetzen, Menü mit Erstellen, Import und Per URL einbinden, Link Lernressource bearbeiten](assets/blog_configuration_replace_v2_de.png){ class="shadow lightbox" title="Bereich Blog auswählen im Tab Blog-Lerninhalt · 2026.11.30" }


!!! info "Wichtig"

    Einen externen Blog binden Sie ein, wenn Sie bereits unabhängig von OpenOlat einen Blog führen oder einen bekannten Blog als Inhalt oder Diskussionsgrundlage in Ihren Kurs holen wollen. Die Einträge entstehen dann im externen Blog. In OpenOlat bewerten Lesende sie mit Sternen und kommentieren sie, wenn in der Lernressource "Beiträge bewerten" und "Beiträge kommentieren" eingeschaltet sind.

    Eine Blog-Lernressource enthält entweder eigene Einträge oder einen externen Blog. Die Art ergibt sich beim Erstellen der Lernressource: Mit "Erstellen" entsteht ein Blog für eigene Einträge, mit "Per URL einbinden" ein externer Blog. Die Art bleibt danach bestehen. Für einen Wechsel ersetzen Sie im Kursbaustein die Lernressource mit "Ersetzen".


### Metadaten-Konfiguration

Mit "Beschreibung anzeigen", "Titel anzeigen" und "Bild anzeigen" legen Sie fest, welche Angaben der Blog-Lernressource der Kursbaustein zeigt. Die Angaben selbst pflegen Sie in der Lernressource unter `Blog > Administration > Einstellungen > Info`, siehe [Blog: Administration](Blog_Administration.de.md#tab_info).


### Berechtigungen [:octicons-tag-16:{ title="ab Release 15.0 (OO-4417)" }](https://track.frentix.com/issue/OO-4417) {: #blog_configuration_permissions}

Im Bereich "Berechtigungen" legen Sie fest, wer den Blog moderiert und wer Einträge erstellt. So nutzen Sie den Blog, um die Teilnehmenden zu informieren, oder Sie öffnen ihn als gemeinsamen Blog, in dem die Teilnehmenden selbst schreiben. Besitzer:innen des Kurses haben im Blog immer alle Rechte. [Gäste](../basic_concepts/guest_access.de.md) lesen den Blog nur. Die Oberfläche nennt die Einträge in diesem Bereich "Beiträge".

Weil dieselbe Blog-Lernressource in mehreren Kursen und Kursbausteinen eingebunden sein kann, gelten die Berechtigungen je Kursbaustein. Im einen Kurs moderieren so zum Beispiel die Betreuer:innen, im anderen nicht.

!!! info "Wichtig"

    In älteren Kursbausteinen eines herkömmlichen Kurses steuern noch Zugangsregeln die Rechte. Dann fehlt der Bereich "Berechtigungen", und der Tab "Zugang" zeigt die Zugangsregeln "Moderieren", "Lesen und Schreiben" und "Nur Lesen". Mit "Löschen" im Tab "Zugang" entfernen Sie die Zugangsregeln, nach einer Bestätigung im Dialog "Zugangsregeln löschen". Danach zeigt der Tab "Zugang" wieder die üblichen Zugangseinstellungen, und der Tab "Blog-Lerninhalt" zeigt den Bereich "Berechtigungen". Legen Sie danach in diesem Bereich neu fest, wer moderiert und wer Einträge erstellt.

### Moderator {: #moderator}

Moderator:innen bearbeiten und löschen alle Einträge des Blogs und erstellen selbst Einträge, siehe [Bloggen](../learningresources/Blog_Blogging.de.md#blog_blogging_moderate). Wer einen Eintrag erstellt hat, bearbeitet und löscht ihn auch ohne dieses Recht selbst.

Mit der Checkbox "Betreuer:innen" übertragen Sie das Recht den Betreuer:innen des Kurses. Bei einem neuen Kursbaustein ist die Checkbox eingeschaltet. Besitzer:innen des Kurses moderieren immer, unabhängig von der Checkbox.

Mit dem Schalter "Erweiterte Konfiguration anzeigen" vergeben Sie das Recht gezielt. An die Stelle der Checkbox tritt dann eine Tabelle, in der jede Zeile eine Rolle, eine Person oder eine Gruppe nennt. Mit "Rollen hinzufügen", "Benutzer:innen hinzufügen" und "Gruppen hinzufügen" nehmen Sie eine Rolle, einzelne Mitglieder des Kurses unabhängig von ihrer Rolle oder Gruppen des Kurses auf. "Rollen hinzufügen" bietet dieselben Rollen an wie die Checkboxen. Mit "Beginn" und "Ende" begrenzen Sie das Recht je Zeile auf einen Zeitraum; bleibt ein Feld leer, gilt das Recht ohne Anfang beziehungsweise ohne Ende. Mit "Löschen" entfernen Sie eine Zeile. "Gruppen hinzufügen" erscheint, sobald der Kurs Gruppen hat.

Schalten Sie den Schalter wieder aus, bestätigen Sie das im Dialog "Erweiterte Konfiguration deaktivieren". Danach bleiben nur die Rollen ohne Zeitraum erhalten, die Zeilen für Personen und Gruppen entfernt OpenOlat.

![Erweiterte Konfiguration des Moderators mit den Buttons Rollen hinzufügen und Benutzer:innen hinzufügen, darunter die Rolle Betreuer:innen mit leeren Feldern Beginn und Ende](assets/blog_configuration_tab_content_moderator_v1_de.png){ class="shadow lightbox" title="Bereich Berechtigungen im Tab Blog-Lerninhalt" }

### Beiträge erstellen {: #create_entries}

Wer im Blog Einträge erstellt, legen Sie mit den Checkboxen "Betreuer:innen" und "Teilnehmer:innen" fest. Bei einem neuen Kursbaustein sind beide eingeschaltet. Besitzer:innen des Kurses und Moderator:innen erstellen immer Einträge.

"Beiträge erstellen" erscheint, sobald dem Kursbaustein ein Blog mit eigenen Einträgen zugewiesen ist. Die Einträge eines externen Blogs entstehen ausserhalb von OpenOlat. "Moderator" steht von Anfang an zur Wahl.

Mit dem Schalter "Erweiterte Konfiguration anzeigen" nehmen Sie auch hier Rollen, einzelne Mitglieder oder Gruppen des Kurses auf und begrenzen das Recht je Zeile mit "Beginn" und "Ende" auf einen Zeitraum.

![Erweiterte Konfiguration für Beiträge erstellen mit den Rollen Betreuer:innen und Teilnehmer:innen, je mit Feldern für Beginn und Ende](assets/blog_configuration_tab_content_rights_v1_de.png){ class="shadow lightbox" title="Bereich Berechtigungen im Tab Blog-Lerninhalt" }


## Einstellungen der Blog-Lernressource {: #learningresource_settings}

Ob Einträge bewertet und kommentiert werden können und ob die Besitzer:innen des Blogs und der Kurse, die ihn einbinden, zu jedem neuen Kommentar eine E-Mail erhalten, legen Sie in der Lernressource unter `Blog > Administration > Einstellungen` fest. Diese Einstellungen gelten in allen Kursen, die den Blog einbinden. Die Tabs beschreibt die Seite [Blog: Administration](Blog_Administration.de.md).


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Blog: Administration >](Blog_Administration.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Sicherheit >](../../manual_admin/administration/Login_Security.de.md)<br>
[Rollen und Rechte: Gastzugang >](../basic_concepts/guest_access.de.md)<br>
[Bloggen >](../learningresources/Blog_Blogging.de.md)

**Weiterführend**<br>
[Blog erstellen >](../learningresources/Blog_Create.de.md)<br>
[Wie erstelle ich einen Blog? >](../../manual_how-to/blog/blog.de.md)<br>
[Kursbaustein "Blog" >](../learningresources/Course_Element_Blog.de.md)<br>
[Blog: Übersicht >](Blog/index.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)

[Zum Seitenanfang ^](#blog_configuration)

