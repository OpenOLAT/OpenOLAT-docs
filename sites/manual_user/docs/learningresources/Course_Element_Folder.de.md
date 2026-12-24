# Kursbaustein "Ordner" {: #folder}

## Steckbrief

Name | Ordner
---------|----------
Icon | :o_icon_o_bc_icon:
Verfügbar seit | Neuauflage mit Release 19.0 (OO-7490)
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Bereitstellung von Dateien zum Download (z.B. Material zum Kurs)
Bewertbar | nein
Spezialität / Hinweis | Ein ähnlicher Kursbaustein ist der Kursbaustein "Teilnehmer:innen Ordner". 


Mit dem Kursbaustein "Ordner" stellen Sie den Teilnehmenden Ihres Kurses Dateien zum Herunterladen bereit, zum Beispiel Folien oder Skripte. Geben Sie auch den Teilnehmenden das Recht zum Hochladen, sammeln Sie im selben Ordner Dateien aller Kursmitglieder.

Wollen Sie nur eine einzige Datei direkt im Kurs zeigen, verwenden Sie den [Kursbaustein "Dokument"](Course_Element_Document.de.md). Texte, Bilder und Videos stellen Sie mit dem [Kursbaustein "Seite"](Course_Element_Page.de.md) zusammen. Soll jede teilnehmende Person einen eigenen Ordner erhalten, um Dateien mit den Betreuer:innen auszutauschen, eignet sich der [Kursbaustein "Teilnehmer:innen Ordner"](Course_Element_Participant_Folder.de.md).

Im Kurs sehen die Teilnehmenden die Dateien als Kacheln oder als Tabelle. Sie können die Dateien durchsuchen, sortieren und herunterladen und mit der Glocke Neuigkeiten zum Ordner abonnieren.

![Teilnehmende finden die bereitgestellten Dateien im Kurs an einem Ort, durchsuchen und sortieren sie](assets/course_element_folder_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Ordner aus Sicht der Teilnehmenden · 2026.12.24" }

---

## Konfiguration im Kurseditor {: #config}

### Tab Lernpfad {: #tab_learning_path}

=== "Tab Lernpfad mit fixen Zeitangaben"

    ![Tab Lernpfad des Kursbausteins Ordner im Kurseditor: ohne Relatives Datum geben Sie Freigabedatum und Zu bearbeiten bis als feste Daten mit Uhrzeit an](assets/course_element_folder_tab_learning_path_v2_de.png){ class="shadow lightbox" title="Tab Lernpfad mit fixen Zeitangaben im Kurseditor · 2026.11.27" }


=== "Tab Lernpfad mit relativen Zeitangaben"

    ![Tab Lernpfad des Kursbausteins Ordner: mit Häkchen bei Relatives Datum geben Sie Freigabedatum und Zu bearbeiten bis in Tagen nach einem Bezugspunkt an, etwa Erster Kursbesuch des Teilnehmenden](assets/course_element_folder_tab_learning_path_relativ_v2_de.png){ class="shadow lightbox" title="Tab Lernpfad mit relativen Zeitangaben im Kurseditor · 2026.11.27" }


#### Durchführung {: #execution}

Mit "Durchführung" legen Sie fest, welche Rolle der Ordner im Lernpfad spielt. Ist er "Obligatorisch", müssen die Teilnehmenden ihn mindestens einmal öffnen, damit er als "erledigt" gilt. Ein "Freiwillig" gesetzter Ordner zählt bei der Berechnung des Lernfortschritts nicht mit. Ein "Ausgenommen" gesetzter Ordner erscheint nicht im Kursmenü, ausser Sie schalten die Ausnahmen ein und bestimmen, welche Kursmitglieder ihn trotzdem sehen.

#### Relatives Datum {: #relative_date}

Mit "Relatives Datum" wählen Sie, wie Sie "Freigabedatum" und "Zu bearbeiten bis" angeben. Ohne relatives Datum tragen Sie bei Bedarf feste Zeitpunkte ein. Mit relativem Datum wählen Sie statt fester Zeitpunkte einen Bezugspunkt, zum Beispiel eine Anzahl Tage nach dem ersten Kursbesuch der Teilnehmenden.

#### Freigabedatum {: #release_date}

Vor dem Freigabedatum sehen die Teilnehmenden den Ordner, können ihn aber nicht öffnen. Ab dem angegebenen Zeitpunkt öffnen sie ihn und arbeiten darin. Ohne Angabe ist der Ordner ohne zeitliche Einschränkung zugänglich, sofern man Zutritt zum Kurs hat.

#### Zu bearbeiten bis {: #due_date}

Bis zum angegebenen Zeitpunkt können die Teilnehmenden den Ordner öffnen und bearbeiten. Ohne Angabe bleibt der Ordner ab dem Freigabedatum dauerhaft verfügbar, sofern man Zutritt zum Kurs hat.

#### Bearbeitungszeit {: #learning_time}

Hier tragen Sie ein, wie viele Minuten die Teilnehmenden nach Ihrer Schätzung für den Kursbaustein brauchen. Die Angabe ist unabhängig davon, wie viel Zeit die Teilnehmenden tatsächlich aufwenden. Die geschätzte Zeit kann in die Berechnung des Lernfortschritts einfliessen.

#### Erledigungskriterium {: #completion_criterion}

Hier bestimmen Sie, wodurch der Kursbaustein im Kursmenü als "erledigt" markiert wird. Zur Wahl stehen "Kursbaustein öffnen" und "Bestätigung durch Benutzer:in".

---

### Tab Ordnerkonfiguration {: #tab_folder_config}

Im Tab "Ordnerkonfiguration" wählen Sie den Ablageort, laden Dateien hoch und vergeben Berechtigungen.

![Tab Ordnerkonfiguration mit den Abschnitten Ordner wählen, Dateien hochladen und Berechtigungen; Button Ordner verwalten, Vollzugriff für Betreuer:innen eingeschaltet](assets/course_element_folder_tab_folder_config_v2_de.png){ class="shadow lightbox" title="Tab Ordnerkonfiguration im Kurseditor · 2026.11.03" }

#### Ordner wählen {: #select_folder}

Mit dem Feld "Ablageort" legen Sie fest, *wo* die Dateien des Kursbausteins liegen. OpenOlat erstellt dafür automatisch einen Ordner, oder Sie bestimmen selbst einen Ordner im [Ablageordner](Storage_folder.de.md) des Kurses.<br>
**Automatisch generierter Ordner:** Diese Option ist bei einem neuen Kursbaustein gewählt und passt, wenn Sie die Dateien direkt im Kursbaustein hochladen. OpenOlat erstellt einen Ordner mit dem Namen des Kursbausteins. Sie finden ihn im Ablageordner des Kurses unter "_courseelementdata". Die Ordner sind dort gleich verschachtelt wie die Kursbausteine im Kursmenü: Steht der Kursbaustein "Folien" im Kursmenü unter "Woche 1", liegen seine Dateien unter `_courseelementdata > Woche 1 > Folien`. Den Ablageordner öffnen Sie über `Kurs > Administration > Dateien > Ablageordner`.<br>
**Ordner aus Ablageordner des Kurses verwenden:** Das lohnt sich, wenn Sie die Dateien bereits geordnet in den Ablageordner hochgeladen haben. Mit dem Button "Ordner wählen" übernehmen Sie einen vorhandenen Ordner. Mit dem Button "Ordner in Ablageordner erstellen" legen Sie einen neuen an: Tragen Sie seinen Namen ins Feld "Zu erstellender Pfad" ein und klicken Sie auf "Ordner erstellen".<br>
Über den Button "Ordner wählen" erreichen Sie auch einen [Ressourcenordner](Resource_Folder.de.md). Das ist eine Lernressource, die Dateien für mehrere Kurse an einem Ort ablegt. Sobald er unter `Kurs > Administration > Einstellungen > Optionen` mit dem Kurs verknüpft ist, erscheint er bei den Ordnern des Ablageordners als "_sharedfolder".<br>
Wie viel Platz der Ordner hat, bestimmt eine Quota, also ein Speicherlimit. Mit "Automatisch generierter Ordner" hat der Kursbaustein eine eigene Quota, mit "Ordner aus Ablageordner des Kurses verwenden" zählen die Dateien zum Ablageordner und fallen unter dessen Quota. Ändern können die Quota nur [Administrator:innen, Systemadministrator:innen und Lernressourcenverwalter:innen](../basic_concepts/Roles/index.de.md#org) der Organisation. Sie öffnen dafür die Aktion in der Zeile des Kursbausteins oder des Ablageordners:<br>
`Kurs > Administration > Dateien > Speicherverbrauch anzeigen > Aktion "Quota anpassen"`<br>
Kursbesitzer:innen ohne eine dieser Rollen sehen dort die aktuellen Werte.

#### Dateien hochladen {: #transfer_files}

Sobald der Ablageort gewählt ist, klicken Sie im Abschnitt "Dateien hochladen" auf den Button "Ordner verwalten". OpenOlat öffnet den Ordner des Kursbausteins in einer eigenen Ansicht. Dort laden Sie mit dem Button "Dateien hochladen" oben rechts Ihre Dateien hoch. Der Pfeil neben dem Button öffnet ein Menü: Mit "Ordner erstellen" legen Sie einen Unterordner an, mit "Dokument erstellen" eine neue Datei.<br>
![Markiertes Menü am Pfeil neben Dateien hochladen mit Ordner erstellen, Dateien hinzufügen, Dokument erstellen, Word, Excel und PowerPoint erstellen sowie Video und Audio aufzeichnen](assets/course_element_folder_upload_menu_v1_de.png){ class="shadow lightbox" title="Ansicht nach Klick auf Ordner verwalten im Kurseditor · 2026.11.03" }<br>
Dieselben Dateien bearbeiten Sie auch bei geschlossenem Kurseditor (siehe [Ansicht bei geschlossenem Kurseditor](#view_with_editor_closed)).

#### Berechtigungen {: #user_rights}

Unter "Berechtigungen" bestimmen Sie, wer im Ordner Dateien hochladen und erstellen darf. Besitzer:innen des Kurses haben dieses Recht immer. Für Betreuer:innen ist "Vollzugriff" standardmässig angekreuzt. Teilnehmende öffnen die Dateien und laden sie herunter. Kreuzen Sie "Vollzugriff" auch bei "Teilnehmer:innen" an, laden sie eigene Dateien hoch. Sie können dann aber auch alle anderen Dateien im Ordner bearbeiten und löschen.<br>
Für einzelne Personen oder Gruppen schalten Sie "Erweiterte Konfiguration anzeigen" ein. Mit "Benutzer:innen hinzufügen" suchen Sie Personen und bestätigen die Auswahl. Mit "Gruppen hinzufügen" wählen Sie aus den Gruppen des Kurses; der Button erscheint, sobald der Kurs eine Gruppe hat. Jede Person, Gruppe und Rolle steht danach als Zeile in der Tabelle. Mit "Beginn" und "Ende" begrenzen Sie das Recht dort zeitlich. Schalten Sie die erweiterte Konfiguration wieder aus, löscht OpenOlat nach einer Rückfrage die Personen, Gruppen und Zeitangaben.

---

## Ansicht bei geschlossenem Kurseditor [:octicons-tag-16:{ title="ab Release 19.0 (OO-7490)" }](https://track.frentix.com/issue/OO-7490) {: #view_with_editor_closed}

![Dateiliste mit einer ausgewählten Datei und den Aktionen Herunterladen, Zippen, Kopieren nach, Verschieben nach, E-Mail versenden und Löschen](assets/course_element_folder_view_editor_closed_v1_de.png){ class="shadow lightbox" title="Kursbaustein Ordner bei geschlossenem Kurseditor · 2026.11.03" }

Auch bei geschlossenem Kurseditor arbeiten Sie im Kurs direkt mit den Dateien des Ordners. Folgende Möglichkeiten stehen den Besitzer:innen des Kurses und allen Personen mit "Vollzugriff" zur Verfügung (siehe [Berechtigungen](#user_rights)):

### Dateien hinzufügen

**Dateien hochladen:** Wählen Sie eine Datei von Ihrer Festplatte aus. Klicken Sie auf den kleinen Pfeil neben "Dateien hochladen", um weitere Optionen zu sehen (siehe Bild im Abschnitt [Dateien hochladen](#transfer_files)):

* **Ordner erstellen:** Erstellt einen neuen Unterordner im Kursbaustein.

* **Dateien hinzufügen:** Greifen Sie auf den [File Hub](../personal_menu/File_Hub.de.md) sowie auf Ihre Ordner und Dateien zu. Sie können auch auf Ihr [Media Center](../personal_menu/Media_Center.de.md) zugreifen und Dateien direkt in den File Hub hochladen.

* **Dokument erstellen:** Je nach aktivierten Editoren (z.B. Word, Excel, PowerPoint, Diagramme, Whiteboard, Text, HTML, CSS, XML) können Sie hier neue Dokumente erstellen und diese mit einer Beschreibung, Lizenz und weiteren Metadaten versehen.

* **Word erstellen, Excel erstellen, PowerPoint erstellen:** Legt ein leeres Dokument im gewählten Format im Ordner an und öffnet es in einem neuen Fenster im Editor. Die Einträge erscheinen nur, wenn für das Format ein Editor aktiviert ist.

* **Video aufzeichnen:** Zeichnen Sie ein Video mit der Webcam auf.

* **Audio aufzeichnen:** Nehmen Sie eine Audiodatei auf.

---

## Weitere Optionen und Anpassungen des Kursbausteins {: #further_options}

Wer über neue Dateien im Ordner informiert sein will, abonniert die Änderungen im Ordner. Die Darstellung der Liste passen Sie an, indem Sie zwischen der Kachelansicht und der Tabellenansicht wechseln. In der Tabellenansicht wählen Sie die angezeigten Spalten und sehen so mehr Details als in der Kachelansicht. Mit der Suche finden Sie Dateien schnell. Gelöschte Dateien verschiebt OpenOlat in den ["Papierkorb"](../basic_concepts/Folder_Concept/Folder_Trash.de.md#paper_basket). Mit den Buttons "Ordner" und "Dateien" oben links im Ordner wechseln Sie zwischen der Ordneransicht und der Dateiansicht, siehe [Ordner- oder Dateiansicht wählen](../basic_concepts/Folder_Concept/Folder_View.de.md#view).

Im 3-Punkte-Menü oben rechts im Ordner öffnen Sie mit "WebDAV-Link" den Link für die [WebDAV-Verbindung](../basic_concepts/Using_WebDAV.de.md). Mit "Metadaten aktualisieren" gleicht OpenOlat die Metadaten mit den Dateien ab, die im Ordner liegen.


### Metadaten {: #metadata}

Mit den [Metadaten](../basic_concepts/Folder_Concept/Folder_Files.de.md#metadata) beschreiben Sie eine Datei genauer. Sie öffnen sie im 3-Punkte-Menü der Datei mit "Metadaten". Wer im Ordner Dateien hochladen und bearbeiten darf, also die Besitzer:innen des Kurses und alle Personen mit "Vollzugriff", bearbeitet die Metadaten dort. Wer im Ordner nur lesen darf, etwa Teilnehmer:innen ohne "Vollzugriff", sieht sie in einer Nur-Lese-Ansicht.

Neben der Beschreibung und der Sperre sind besonders die Lizenzangaben wichtig. Dort hinterlegen Sie eine Lizenz für das Dokument, zum Beispiel eine der Creative-Commons-Lizenzen, tragen den Lizenzgeber ein und ergänzen Angaben zum Herausgeber, zur Quelle oder zum Erscheinungsdatum. In der Tabellenansicht zeigt der Ordner die Lizenz in einer eigenen Spalte. Ein Klick auf die Lizenz zeigt die hinterlegten Angaben.

Das Feld "Anzahl Ansichten" in den Metadaten zeigt, wie oft eine Datei heruntergeladen wurde. Was genau zählt, steht unter [Metadaten](../basic_concepts/Folder_Concept/Folder_Files.de.md#metadata). Das Feld "Externer Link zu dieser Ressource" zeigt den Link, der direkt auf die Datei führt. Sie kopieren ihn oder geben ihn als QR-Code weiter, siehe [Links kopieren und als QR-Code weitergeben](../basic_concepts/Navigation.de.md#url_field). Ob auch Personen, die nicht Mitglied des Kurses sind, die Datei über den Link öffnen, hängt von den Zugangseinstellungen des Kurses ab.


### Dateien bearbeiten [:octicons-tag-16:{ title="ab Release 14.0 (OO-3939)" }](https://track.frentix.com/issue/OO-3939) {: #edit_files}

Haben Sie im Ordner Bearbeitungsrechte, öffnet ein Klick auf den Dateinamen die Datei direkt zum Bearbeiten. Dateien der Formate txt, html, css und xml bearbeiten Sie in jedem OpenOlat. Für Office-Dokumente (docx, xlsx, pptx) und für draw.io Diagramme und Whiteboards (drawio, dwb) schaltet eine Person mit Zugang zur System-Administration den passenden Editor ein, siehe [Dokumenteneditoren](../../manual_admin/administration/External_Tools_Document_Editors.de.md) und [draw.io](../../manual_admin/administration/External_Tools_draw_io.de.md).

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Kursbaustein "Dokument" >](Course_Element_Document.de.md)<br>
[Kursbaustein "Seite" >](Course_Element_Page.de.md)<br>
[Kursbaustein "Teilnehmer:innen Ordner" >](Course_Element_Participant_Folder.de.md)<br>
[Ablageordner >](Storage_folder.de.md)<br>
[Ressourcenordner >](Resource_Folder.de.md)<br>
[Rollen und Rechte >](../basic_concepts/Roles/index.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../personal_menu/File_Hub.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../personal_menu/Media_Center.de.md)<br>
[Papierkorb >](../basic_concepts/Folder_Concept/Folder_Trash.de.md)<br>
[Ordner ansehen >](../basic_concepts/Folder_Concept/Folder_View.de.md)<br>
[Einsatz von WebDAV >](../basic_concepts/Using_WebDAV.de.md)<br>
[Dateien in Ordner >](../basic_concepts/Folder_Concept/Folder_Files.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Externe Werkzeuge: Dokumenteneditoren >](../../manual_admin/administration/External_Tools_Document_Editors.de.md)<br>
[Externe Werkzeuge: draw.io >](../../manual_admin/administration/External_Tools_draw_io.de.md)

**Weiterführend**<br>
[Ordnerkonzept >](../basic_concepts/Folder_Concept/index.de.md)<br>
[Lernpfadkurs - Kurseditor >](../learningresources/Learning_path_course_Course_editor.de.md)

**youtube**<br>
[Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>)

[Zum Seitenanfang ^](#folder)

