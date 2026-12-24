# Mit welchen Ordnern kann ich Dokumente anbieten? {: #folders}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Sie möchten Dokumente in OpenOlat ablegen oder ablegen lassen? Diese Seite zeigt Ihnen, welchen Ordner Sie für welchen Zweck verwenden können.

??? abstract "Zielgruppe"

    [x] Autor:innen [x] Betreuer:innen  [ ] Teilnehmer:innen

    [x] Anfänger:innen [x] Fortgeschrittene  [ ] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * ["Wie erstelle ich meinen ersten OpenOlat-Kurs?"](../my_first_course/my_first_course.de.md)



OpenOlat kennt nicht "den einen" Ordner, sondern rund ein Dutzend Ordnertypen für unterschiedliche Zwecke, vom Kursmaterial über Abgaben bis zur kursübergreifenden Dateipflege. Diese Übersicht ordnet sie **aus Autor:innen-Sicht**:

- wozu jeder Ordnertyp dient,
- wo Sie ihn einrichten,
- wer Zugriff darauf hat
- und wie Sie mit Dateien darin arbeiten.

Am Ende dieses Artikels finden Sie [Entscheidungshilfen](#decision_aid) und mögliche [Stolpersteine](#stumbling_stones).

---


## Ordnertypen nach Kontext

Jeder Ordnertyp gehört zu einem Kontext:

- **Persönlich:** Persönlicher Ordner (darin befinden sich ein privater und ein öffentlicher Unterordner).
- **Kurs:** Ablageordner · Kursbaustein "Ordner" · Teilnehmer:innen Ordner · Ordner im Baustein "Aufgabe" · Betreuer:innen-Ordner · Kursarchiv.
- **Gruppe:** Gruppenordner (Zugriff ist an Gruppenmitgliedschaft gebunden)
- **Kursübergreifend:** Ressourcenordner (Shared Folder): einmal pflegen, überall aktuell.
- **Systemweit:** Dokumentenpool (mit Taxonomie und Kompetenzsteuerung)


---

## Auf einen Blick: Welcher Ordner wofür?

| Ordner | Zweck | Wo einrichten / öffnen | Sichtbar für | Upload durch Teilnehmende | Kursübergreifend |
|--------|-------|------------------------|--------------|-----------------|------------------|
| **Kursbaustein "Ordner"** | Dateien zum Download bereitstellen; optional Sammel-Upload | Kurseditor, Baustein "Ordner" | alle Teilnehmenden | optional | nein |
| **Teilnehmer:innen Ordner** | Abgabe & Rückgabe von Dateien je Teilnehmer:in | Kurseditor, Baustein "Teilnehmer:innen Ordner" | je Teilnehmer:in nur der eigene Ordner, dazu die Betreuer:innen | ja | nein |
| **Ordner im Baustein "Aufgabe"** | Dateien im Aufgaben-Workflow (Abgabe, Rückgabe, Lösung …) | Kurseditor, Baustein "Aufgabe"/"Gruppenaufgabe" | nur innerhalb des Bausteins | ja | nein |
| **Betreuer:innen-Ordner** | Nur für Betreuende/Besitzende zugänglicher Ablagebereich | `Kurs > Administration > Einstellungen > Optionen` | nur Betreuer:innen & Besitzer:innen | nein | nein |
| **Ablageordner** | Hintergrund-Ablage aller im Kurs verwendeten Dateien | `Kurs > Administration > Dateien` | nur Kursbesitzer:innen (Teilnehmende nur indirekt) | nein | nein |
| **Ressourcenordner** | Zentrale Dateien für mehrere Kurse (Shared Folder) | Autorenbereich + `Kurs > Administration > Einstellungen > Optionen` | je nach Kurs-/Freigabeberechtigung | nein | ja |
| **Gruppenordner** | Gemeinsamer Dateiaustausch in einer Gruppe | `Gruppe > Administration > Werkzeuge`, "Ordner" aktivieren | alle Gruppenmitglieder | ja | an Gruppe gebunden |
| **Persönlicher Ordner** | Individuelle Dateiablage (privat / öffentlich) | `Persönliches Menü > File Hub` | nur die Person selbst | nicht zutreffend | personenbezogen |
| **Dokumentenpool** | Dokumentenverwaltung mit Taxonomie & Kompetenzen | System-Administration `Administration > Module > Dokumentenpool` + File Hub | kompetenz-/rechtegesteuert | nicht zutreffend | systemweit |
| **Kursarchiv** | Archivierte Kurs-/Teilnehmerdaten (ZIP) | `File Hub > Kursarchiv` | Kursbesitzer:innen | nicht zutreffend | nein |

[zum Seitenanfang ^](#folders)

---


## Zugriffswege {: #access_path}

Die Ordner erreichen Sie von verschiedenen Stellen aus. Überlegen Sie, welcher Weg für den geplanten Ordnerinhalt und Ihre Teilnehmer:innen sinnvoll ist.

Zugriffsweg kursspezifisch:

- via Aufruf eines Kursbausteins
- via Kurs-Administration (als Autor:in oder Betreuer:in)
- via Icon in der Toolbar

Zugriffsweg kontextübergreifend, je nach Berechtigung:

- via File Hub
- via WebDAV


### Öffnen eines Ordners im Kurs

Wählen Sie im Kurs einen Kursbaustein "Ordner", "Teilnehmer:innen Ordner" oder Aufgabe.

### Öffnen eines Ordners in der Autor:innen oder Betreuer:innen-Rolle

Der Betreuer:innen-Ordner ist in der Kurs-Administration zu finden, die nur den Kursbesitzer:innen und -betreuer:innen angezeigt wird: `Kurs > Administration > Unterlagen Betreuer:innen`. Ebenso befindet sich in der Kurs-Administration unter "Dateien" auch der Ablageordner zum Kurs: `Kurs > Administration > Dateien`

### Öffnen via Icon in der Toolbar

Autor:innen können in der Toolbar des Kurses das Werkzeug "Dokumente" einschalten. Es öffnet über ein Icon einen Ordner mit Dokumenten zum Kurs.

### Öffnen via persönlichem Menü

Der persönliche Ordner (mit den Unterordnern privat und öffentlich) ist im persönlichen Menü zu finden.


### File Hub {: #file_hub}

*Globaler Dateibrowser*

Zentraler Einstiegspunkt im persönlichen Menü, der alle Ordner auflistet, auf die Sie berechtigt sind: Kurs-, Gruppen-, Archiv- und persönliche Ordner, Ressourcenordner und Dokumentenpool.

- **Öffnen:** `Persönliches Menü > File Hub`; ausserdem `Kurs > Administration > Dateien`.
- **Merkmal:** Dateien werden beim Übernehmen **kopiert** (anders als das verlinkende Media Center).
- **Sichtbarkeit:** Nur berechtigte Ordner; die Berechtigung wird jeweils in der Quelle vergeben.
- **Komfort:** Multi-File-Upload per Drag & Drop.

### WebDAV {: #webdav}

*Netzlaufwerk-Zugriff*

Bindet OpenOlat-Ordner als Netzlaufwerk auf dem eigenen Rechner ein. Dies ist ideal, um ganze Ordnerstrukturen oder viele Dateien auf einmal zu übertragen.

- **Ordner:** `coursefolders`, `groupfolders`, `home`, `sharedfolders`.
- **Zugang:** WebDAV-Link + Benutzername/E-Mail + (WebDAV-)Passwort.
- **WebDAV-fähig:** Persönliche Dateien, Gruppen-, Ablage-, Baustein-"Ordner", Ressourcenordner.
- **Grenzen:** die Quota des Ordners, siehe [Speicherplatz (Quota)](#quota); Dateinamen max. 100 Zeichen Länge; Umlaute in Ordnernamen sind zu meiden; > 50 MB sind unter Windows heikel.

[zum Seitenanfang ^](#folders)

---


## Bedienungsweisen, die in allen Ordnern gleich sind

Ordner sehen in OpenOlat überall gleich aus und funktionieren gleich. Diese Funktionen finden Sie im Ablageordner, in Kurs- und Gruppenordnern, im Kursarchiv, in Bibliothek, Projekt und weiteren Bereichen.

- **Zwei Ansichten:** Hierarchisch mit Ordnern oder nur Dateien; zusätzlich Kachel- und Tabellenansicht mit wählbaren Spalten. Die Krümelnavigation zeigt die aktuelle Ebene.
- **Suche:** Nach Dateiname, Beschreibung und Ersteller:in im aktuellen Ordner samt Unterordnern (keine Volltextsuche in Dateien).
- **Dateistatus:** "Wird gerade bearbeitet", "Gesperrt" (in den Metadaten gesetzt) und das Label "Neu" direkt nach dem Upload.
- **Aktionen:** Im 3-Punkte-Menü je Datei, unter anderem herunterladen, umbenennen, zippen, verschieben, kopieren, Metadaten öffnen und löschen.
- **Drag & Drop + Multi-Upload:** Mehrere Dateien gleichzeitig per Maus auf das Zielfeld ziehen.
- **Massen-Aktionen:** Über Checkboxen mehrere Einträge auswählen und gemeinsam bearbeiten.
- **Erstellen im Ordner:** Dokumente (OnlyOffice: Word/Excel/PowerPoint, Diagramme, Whiteboard, HTML …), Unterordner, Video- und Audioaufnahmen.
- **Metadaten & Lizenzen:** Beschreibung, Sperre, Lizenzangaben (z. B. Creative Commons), "Anzahl Ansichten" (zählt Downloads, nicht die Anzeige im Browser) und "Externer Link zu dieser Ressource" je Datei. Bearbeiten kann die Metadaten, wer im Ordner Dateien hochladen und bearbeiten darf. Was "Anzahl Ansichten" genau zählt, steht unter [Metadaten](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.de.md#metadata).
- **Papierkorb:** Gelöschtes wandert in den Papierkorb; die automatische Löschfrist setzen Systemadministrator:innen.
- **Quota / Speicherlimit:** Begrenzung pro Datei und pro Ordner, siehe [Speicherplatz (Quota)](#quota). Gilt auch bei WebDAV-Upload.

[zum Seitenanfang ^](#folders)

---


## Speicherplatz (Quota) {: #quota}

Jeder Ordner, in den Dateien hochgeladen werden, unterliegt einer Quota (pro Datei und pro Ordner). Sie gilt auch bei WebDAV-Upload.

Der **Papierkorbinhalt** zählt ebenfalls zur Quota. Fehlt einmal Speicherplatz, leeren Sie zuerst den Papierkorb.

Genügt das nicht, lassen Sie den **verfügbaren Speicherplatz anpassen**, für eine ganze Rolle oder für eine einzelne Person. Die Standardwerte für Rollen (z.B. alle Autor:innen bekommen mehr Speicherplatz) ändern Systemadministrator:innen in der System-Administration unter `Administration > Core-Konfiguration > Dateien und Ordner > Segment "Quotas"`. Die Quota einer einzelnen Person (z.B. eine bestimmte Person muss viele Videos speichern) setzen Administrator:innen, Benutzerverwalter:innen und Rollenverwalter:innen in der Benutzerverwaltung. Wer die Quota welcher Ordner ändert, steht in der Anleitung [Mit welchen Massnahmen kann ich den Speicherverbrauch reduzieren?](../reduce_storage_consumption/reduce_storage_consumption.de.md)

Nutzen Sie **Ressourcenordner** für mehrfach verwendete Dateien, statt sie in jeden Kurs zu kopieren. Das spart Speicherplatz und hält Inhalte konsistent.

[zum Seitenanfang ^](#folders)

---


## Welche Ordner gibt es?

Siehe auch [Ordnerkonzept >](../../manual_user/basic_concepts/Folder_Concept/index.de.md)

### 1. Kursbaustein "Ordner"

*Kurs · Wissensvermittlung*

Der klassische Weg, um Material zum Download bereitzustellen (Folien, Skripte). Auf Wunsch auch kollaborativ mit Upload-Recht für Teilnehmende.

- **Ablageort:** Tab "Ordnerkonfiguration": automatisch generierter Ordner unter `_courseelementdata` oder ein Ordner aus dem Ablage- bzw. Ressourcenordner.
- **Rechte:** Standard: Besitzer:innen und Betreuer:innen dürfen hochladen; erweiterbar auf Gruppen oder einzelne Personen.
- **Sichtbar:** Inhalte für alle Teilnehmenden.
- **Extras:** Dokumente erstellen, Metadaten/Lizenzen, Abonnement, WebDAV-Link im 3-Punkte-Menü.

Mehr zum [Kursbaustein Ordner >](../../manual_user/learningresources/Course_Element_Folder.de.md)


### 2. Kursbaustein Teilnehmer:innen Ordner

*Kurs · Kommunikation & Kollaboration*

Dateiaustausch 1:1 zwischen Teilnehmenden und Betreuenden über zwei Unterordner: einen Abgabe- und einen Rückgabeordner. Teilnehmende sehen ihren eigenen Ordner, Betreuer:innen die Ordner ihrer Teilnehmenden. Soll die Abgabe mit Punkten bewertet werden, nehmen Sie den [Kursbaustein "Aufgabe"](../../manual_user/learningresources/Course_Element_Task/index.de.md).

- **Einrichten:** Im Kurseditor, Tab "Ordner Einstellungen".
- **Optionen:** Löschen/Überschreiben sperren, Abgabezeitfenster, maximale Dokumentanzahl.
- **Struktur:** Tab "Template Einstellungen": einheitliche Unterordner für alle Teilnehmenden.
- **Achtung:** Legen Sie die Namen der Template-Unterordner beim Anlegen endgültig fest. Für einen anderen Namen löschen Sie den Unterordner und legen ihn neu an.

Mehr zum [Kursbaustein Teilnehmer:innen Ordner >](../../manual_user/learningresources/Course_Element_Participant_Folder.de.md)


### 3. Ordner im Kursbaustein "Aufgabe"

*Kurs · Aufgaben-Workflow*

Innerhalb der Bausteine "Aufgabe" und "Gruppenaufgabe" stehen mehrere Ordner für den Workflow bereit: Aufgabenstellung, abgegebene, zurückgegebene und überarbeitete Dokumente sowie Musterlösung. Sie sind nur im Baustein zugänglich.

- **Einrichten:** Im Kurseditor, Baustein "Aufgabe" / "Gruppenaufgabe".
- **Wann:** Für komplexere Abgabe-Prozesse als beim Teilnehmer:innen Ordner.

Mehr zum [Kursbaustein Aufgabe >](../../manual_user/learningresources/Course_Element_Task/index.de.md)<br>
Mehr zum [Kursbaustein Gruppenaufgabe >](../../manual_user/learningresources/Course_Element_Grouptask.de.md)


### 4. Betreuer:innen-Ordner

*Kurs · nur intern*

Ein Ordner ausschliesslich für Betreuende und Besitzende, z. B. für interne Unterlagen, die Teilnehmenden nicht zugänglich sein sollen.

- **Einrichten:** `Kurs > Administration > Einstellungen > Optionen`, Abschnitt "Einstellungen Betreuer:innen".
- **Quelle:** Bestehender Unterordner aus dem Ablageordner oder neu `_coachdocuments`.
- **Öffnen:** `Kurs > Administration > Unterlagen Betreuer:innen` oder über den File Hub.

Mehr zum [Betreuer:innen Ordner >](../../manual_user/learningresources/Course_Settings_Options.de.md#einstellungen-betreuerinnen)


### 5. Ablageordner

*Kurs · Fundament*

Die zentrale Hintergrund-Ablage eines Kurses: hier liegen physisch alle im Kurs verwendeten Dateien (HTML-Seiten, Grafiken, Materialien der Ordner-Bausteine). Teilnehmende greifen nur indirekt über publizierte Bausteine darauf zu.

- **Öffnen:** `Kurs > Administration > Dateien`
- **Auto-Ordner:** `_courseelementdata`, `_sharedfolder`, `_documents`, `_coachdocuments`
- **Struktur:** Unterordner frei anlegbar; sinnvoll strukturieren.
- **Achtung:** Quota pro Datei und gesamt, gilt auch bei Upload via WebDAV.

Mehr zum [Ablageordner >](../../manual_user/learningresources/Storage_folder.de.md)

### 6. Ressourcenordner

*Kursübergreifend · Lernressource*

Der einzige Ordnertyp, der über mehrere Kurse hinweg dieselben Dateien liefert. Zentral einmal pflegen: Änderungen wirken in allen verknüpften Kursen.

- **Erstellen:** Im Autorenbereich als eigene Lernressource (mit eigenen Besitzer:innen).
- **Einbinden:** `Kurs > Administration > Einstellungen > Optionen`; max. 1 pro Kurs; erscheint als `_sharedfolder`.
- **Modus:** Schreibgeschützt (nur referenziert) oder ohne Schreibschutz. Ohne Schreibschutz schlagen Änderungen in allen Kursen durch.
- **Standalone:** Über den Tab "Freigabe" auch kursunabhängig nutzbar.

Mehr zum [Ressourcenordner >](../../manual_user/learningresources/Resource_Folder.de.md)


### 7. Gruppenordner

*Gruppe · Kollaboration*

Gemeinsamer Ordner der Mitglieder einer Lern- oder Arbeitsgruppe zum Austausch von Dokumenten, inkl. Unterordnern. Zugriff strikt an die Gruppenmitgliedschaft gebunden.

- **Aktivieren:** Gruppenbetreuende schalten das Werkzeug "Ordner" frei.
- **Zugriff:** Alle Gruppenmitglieder; auch via File Hub, sofern Mitglied.
- **Extras:** Abonnierbar; Quota pro Gruppe anpassbar.

Mehr zum [Gruppenordner >](../../manual_user/groups/Using_Group_Tools.de.md)


### 8. Persönlicher Ordner

*Persönlich · pro Person*

Die individuelle Dateiablage jeder Person, unabhängig von Kursen. Unterteilt in einen privaten und einen öffentlichen Unterordner (letzterer über die Visitenkarte einsehbar).

- **Öffnen:** `Persönliches Menü > File Hub`
- **Unterordner:** `private` (nur ich) · `public` (via Visitenkarte lesbar).

Den persönlichen Ordner finden Sie im [persönlichen Menü >](../../manual_user/personal_menu/index.de.md) im [File Hub >](../../manual_user/personal_menu/File_Hub.de.md).

### 9. Dokumentenpool

*Systemweit · verwaltet*

Keine reine Dateiablage, sondern eine Dokumentenverwaltung: Dokumente werden mit Taxonomie/Metadaten versehen, der Zugriff kann an Kompetenzen gebunden werden. Dokumente lassen sich nicht direkt in einen Kurs einbinden.

- **Sichtbar:** Im File Hub als Ordner; optional als [Bereich](../../manual_user/area_modules/index.de.md) in der Hauptnavigation.
- **Zugriff:** Kompetenz-/rechtegesteuert; WebDAV möglich.

Mehr zum [Dokumentenpool >](../../manual_admin/administration/Modules_Document_pool.de.md)


### 10. Kursarchiv

*Kurs · Archiv*

Beim Archivieren eines ganzen Kurses oder einzelner Bausteine landen die Daten als ZIP im Ordner "Kursarchiv". Inhalte lassen sich im File Hub anzeigen.

- **Öffnen:** `File Hub > Kursarchiv`
- **Inhalt:** Teilnehmerdaten separat vom Kurs, als ZIP aufbewahrt.

Mehr zum [Kursarchiv >](../../manual_user/learningresources/Course_Archiving/index.de.md#wo-finde-ich-kursarchiv-dateien)

[zum Seitenanfang ^](#folders)

---


## Entscheidungshilfe {: #decision_aid}

| Ich möchte … | Dazu verwende ich … |
|--------------|-----------|
| Material zum Download bereitstellen | **→ Kursbaustein "Ordner"** |
| Abgaben einsammeln und individuell zurückgeben | **→ Kursbaustein Teilnehmer:innen Ordner** (wenn komplex: Kursbaustein "Aufgabe") |
| in mehreren Kursen verwendete Dateien gemeinsam pflegen | **→ Ressourcenordner** |
| als Autor:in alle in einem Kurs verwendeten Dateien verwalten | **→ Ablageordner** |
| Interne Unterlagen nur für Betreuende ablegen | **→ Betreuer:innen-Ordner** |
| In einer Gruppe gemeinsam Dateien austauschen | **→ Gruppenordner** |
| Eigene Dateien unabhängig vom Kurs ablegen | **→ Persönlicher Ordner** |
| Grosse Mengen / ganze Ordnerbäume hochladen | **→ WebDAV** |
| Alle meine Ordner an einer Stelle überblicken | **→ File Hub** |


[zum Seitenanfang ^](#folders)

---


## Stolpersteine {: #stumbling_stones}

* Unterordner innerhalb eines Ordnerbausteins sind nur dort (innerhalb dieses Kursbausteins) vorhanden. Denken Sie daran, wenn Sie gleichartige Strukturen aufbauen.

* Werden im Kursmenü unterhalb eines Ordner-Kursbausteins weitere Ordner-Kursbausteine eingefügt, werden diese Unterordner nicht innerhalb des übergeordneten Ordners angezeigt. Das liegt daran, dass die separaten Ordner-Kursbausteine untereinander nicht kommunizieren.

* Auf Unterordner innerhalb eines Ordner-Kursbausteins besteht kein WebDAV-Zugriff.

* Auch der Papierkorbinhalt zählt zur Quota.

* Verwechseln Sie den Kursbaustein "Struktur" nicht mit dem Kursbaustein "Ordner".

[zum Seitenanfang ^](#folders)

---

## Dateien einfügen {: #insert_files}

Sind die gewünschten Ordner vorhanden, können Sie dort:

- Dokumente hochladen
- Dokumente direkt im Ordner erstellen
- Dokumente per WebDAV übertragen

Welche Personen (OpenOlat-Rollen) in welchem Ordner Dokumente hochladen oder erstellen dürfen, hängt von den jeweiligen Konfigurationen (vergebenen Berechtigungen) durch Autor:innen oder Administrator:innen ab.

Welche Dokument-Formate direkt erstellt werden können, hängt davon ab, welche Tools installiert sind. Z.B. ob Lizenzen für Microsoft Word und Excel für die Nutzung in OpenOlat vorhanden sind. Wenden Sie sich gegebenenfalls an Ihre Systemadministrator:innen.

Denken Sie auch daran, dass die Grösse der einzelnen Dateien und der Gesamtspeicher eines Ordners durch Quotas festgelegt sind.

[zum Seitenanfang ^](#folders)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../my_first_course/my_first_course.de.md)<br>
[Dateien in Ordner >](../../manual_user/basic_concepts/Folder_Concept/Folder_Files.de.md)<br>
[Mit welchen Massnahmen kann ich den Speicherverbrauch reduzieren? >](../reduce_storage_consumption/reduce_storage_consumption.de.md)<br>
[Ordnerkonzept >](../../manual_user/basic_concepts/Folder_Concept/index.de.md)<br>
[Kursbaustein "Ordner" >](../../manual_user/learningresources/Course_Element_Folder.de.md)<br>
[Kursbaustein "Teilnehmer:innen Ordner" >](../../manual_user/learningresources/Course_Element_Participant_Folder.de.md)<br>
[Kursbaustein "Aufgabe" >](../../manual_user/learningresources/Course_Element_Task/index.de.md)<br>
[Kursbaustein "Gruppenaufgabe" >](../../manual_user/learningresources/Course_Element_Grouptask.de.md)<br>
[Kurseinstellungen - Tab Optionen >](../../manual_user/learningresources/Course_Settings_Options.de.md)<br>
[Ablageordner >](../../manual_user/learningresources/Storage_folder.de.md)<br>
[Ressourcenordner >](../../manual_user/learningresources/Resource_Folder.de.md)<br>
[Gruppenwerkzeuge >](../../manual_user/groups/Using_Group_Tools.de.md)<br>
[Persönliches Menü >](../../manual_user/personal_menu/index.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../../manual_user/personal_menu/File_Hub.de.md)<br>
[Bereiche und Module >](../../manual_user/area_modules/index.de.md)<br>
[Modul Dokumentenpool >](../../manual_admin/administration/Modules_Document_pool.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](../../manual_user/learningresources/Course_Archiving/index.de.md)

**Weiterführend**<br>
[Konzept des File Hub >](../../manual_user/basic_concepts/File_Hub_Concept.de.md)<br>
[Einsatz von WebDAV >](../../manual_user/basic_concepts/Using_WebDAV.de.md)<br>
[Wie kann ich mittels WebDAV Dateien übertragen? >](../webdav/webdav.de.md)

[zum Seitenanfang ^](#folders)

