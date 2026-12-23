# Dateien in Ordner {: #work_with_files}

Ob Sie Unterlagen bereitstellen, Dateien ordnen oder erfahren wollen, wann etwas Neues dazukommt: Diese Seite zeigt, was Sie mit Dateien in einem Ordner tun. Welche Buttons und Menüeinträge Sie sehen, hängt von Ihrem Recht im Ordner ab. Einen Überblick über alle Buttons gibt die Seite [Ordnerkonzept](index.de.md).


## Dateien hochladen und erstellen [:octicons-tag-16:{ title="ab Release 19.0 (OO-7490)" }](https://track.frentix.com/issue/OO-7490){:target="_blank"} {: #upload_create}

Neue Dateien bringen Sie über die Buttons rechts über der Dateiliste in den Ordner. Der Button "Dateien hochladen" lädt Dateien von Ihrem Gerät hoch. Der Pfeil daneben öffnet ein Menü mit weiteren Wegen:

- **Ordner erstellen** legt einen Unterordner an.
- **Dateien hinzufügen** übernimmt Dateien aus anderen Ablagen, zum Beispiel aus dem [File Hub](../../personal_menu/File_Hub.de.md).
- **Dokument erstellen** legt ein neues Dokument an. Zur Wahl stehen die Formate, für die in OpenOlat ein Editor eingerichtet ist.
- **Word erstellen, Excel erstellen, PowerPoint erstellen** legen ein leeres Dokument im gewählten Format an und öffnen es im Editor. Die Einträge erscheinen, wenn für das Format ein Editor eingerichtet ist.
- **Video aufzeichnen, Audio aufzeichnen** nehmen mit Kamera oder Mikrofon Ihres Geräts auf. Die Einträge erscheinen, wenn Aufnahmen in OpenOlat eingeschaltet sind.

Button und Menü sehen Sie in Ordnern, in denen Sie Dateien hochladen dürfen (Schreibrecht). Welche Editoren zur Verfügung stehen und ob Aufnahmen eingeschaltet sind, legen Systemadministrator:innen in der System-Administration fest.


## Aktionen via Menü

Um Dateien zu verschieben, zu kopieren, herunterzuladen, zu packen (zippen) oder zu löschen, öffnen Sie das Menü unter den drei Punkten: in der Tabellenansicht am Ende einer Zeile, in der Kachelansicht rechts neben dem Titel unter dem Vorschaubild.


## Drag & Drop [:octicons-tag-16:{ title="ab Release 19.0 (OO-7491)" }](https://track.frentix.com/issue/OO-7491){:target="_blank"}

Dateien ziehen Sie auch per Drag & Drop mit der Maus auf ein markiertes Zielfeld.


## Multi-File-Upload [:octicons-tag-16:{ title="ab Release 19.0 (OO-7578)" }](https://track.frentix.com/issue/OO-7578){:target="_blank"}

Sie können auch mehrere Dateien auswählen und gemeinsam auf das Zielfeld ziehen.


## Massenaktionen {: #bulk_actions}

Mehrere Einträge auf einmal bearbeiten Sie in der [Tabellenansicht](Folder_View.de.md#display), denn nur dort steht am Zeilenbeginn eine Checkbox zum Auswählen. Die Kachelansicht zeigt keine Checkboxen. Sobald mindestens eine Checkbox ausgewählt ist, erscheinen über der Liste Buttons mit verfügbaren Optionen (herunterladen, verschieben, usw.).

Markieren Sie die Checkbox in der Kopfzeile, werden alle Listeneinträge ausgewählt und markiert. Dadurch können schnell mehrere Einträge gleichzeitig bearbeitet werden.

Welche Buttons erscheinen, hängt von der Ansicht und von Ihrem Recht im Ordner ab:

- **Verschieben nach..., Kopieren nach...** erscheinen in der [Ordneransicht](Folder_View.de.md#view), wenn Sie im Ordner Dateien hochladen dürfen. In der Dateiansicht wechseln Sie dafür zuerst mit dem Button "Ordner" in die Ordneransicht.
- **Zippen** erscheint, wenn Sie im Ordner Dateien hochladen dürfen.
- **Löschen** erscheint, wenn Sie im Ordner löschen dürfen.
- **Herunterladen** und **E-Mail versenden** erscheinen in jeder Ansicht ausser im Papierkorb, "E-Mail versenden" in Ordnern, die den Versand anbieten.


## HTML-Dateien öffnen [:octicons-tag-16:{ title="ab Release 21.0 (OO-7554)" }](https://track.frentix.com/issue/OO-7554){:target="_blank"} {: #open_html}

!!! info "Kontakt"
    Die Vorschau einer HTML-Datei in einer Lightbox, einem Fenster über der aktuellen Seite, setzt eine Inhaltsdomäne (separate Adresse für Inhalte) voraus. Die Inhaltsdomäne ist Teil der Serverkonfiguration. Für eine Änderung wenden Sie sich an Ihre Organisation.

Wenn Sie in einem Ordner auf eine HTML-Datei klicken, öffnet OpenOlat sie je nach Ihrem Recht im Ordner zum Bearbeiten oder nur zum Ansehen. Schreibrecht haben Sie, wenn der Ordner den Button "Dateien hochladen" zeigt.

- **Mit Schreibrecht** öffnet sich die Datei im HTML-Editor in einem neuen Browserfenster.
- **Mit reinem Leserecht** öffnet sich eine Vorschau der Datei in einer Lightbox über der aktuellen Seite.

Die Vorschau in der Lightbox liefert die Datei über die [Inhaltsdomäne](../Content_Domain.de.md) aus. HTML-Code und Skripte aus der Datei erhalten so keinen Zugriff auf Ihre OpenOlat-Sitzung.

Ohne Inhaltsdomäne öffnet sich eine HTML-Datei auch bei reinem Leserecht in einem neuen Browserfenster.

Editor, Vorschau und neues Browserfenster gibt es, solange in der System-Administration das Häkchen ["Dateidownload in Ordner erzwingen"](../../../manual_admin/administration/Login_Security.de.md#files) nicht gesetzt ist. Ist es gesetzt, lädt ein Klick auf den Dateinamen die HTML-Datei herunter, mit Schreibrecht wie mit Leserecht. Mit Schreibrecht öffnen Sie die Datei dann im 3-Punkte-Menü mit "Bearbeiten" im HTML-Editor.


## Ordner abonnieren {: #subscribe}

Wer wissen will, wann neue Dateien in einen Ordner kommen, abonniert den Ordner, statt immer wieder nachzusehen. Klicken Sie über der Dateiliste rechts neben dem Suchfeld auf das Glockensymbol (beim Darüberfahren "Abonnieren") und schalten Sie im Popup-Fenster "Abonnieren" ein. OpenOlat meldet Ihnen neue Dateien dann unter [Abonnements](../../personal_menu/Subscriptions.de.md) im persönlichen Menü und, je nach Ihren [Einstellungen](../../personal_menu/Settings.de.md) im persönlichen Menü, per E-Mail. Das Popup-Fenster zeigt ausserdem die Änderungen der letzten 7 Tage, 4 Wochen oder 6 Monate.

Das Glockensymbol erscheint in Ordnern, die ein Abonnement anbieten, zum Beispiel im [Kursbaustein "Ordner"](../../learningresources/Course_Element_Folder.de.md).


## Menü oben rechts {: #more_menu}

Befehle für den ganzen Ordner stehen im 3-Punkte-Menü rechts über der Dateiliste. Je nach Ihrem Recht und der Einrichtung des Ordners enthält es:

- **WebDAV-Link** zeigt die Adresse, mit der Sie den Ordner über [WebDAV](../Using_WebDAV.de.md) auf Ihrem Computer einbinden. Der Eintrag erscheint, wenn WebDAV in OpenOlat eingeschaltet ist.
- **Quota bearbeiten** legt fest, wie viel Speicherplatz der Ordner belegen darf. Den Eintrag sieht, wer die Quota dieses Ordners ändern darf, zum Beispiel Administrator:innen.
- **Metadaten aktualisieren** gleicht die [Metadaten](#metadata) mit den Dateien ab, die im Ordner liegen.
- **Papierkorb** öffnet den [Papierkorb](Folder_Trash.de.md), wie der gleichnamige Button links über der Liste.


## Metadaten {: #metadata}

Mit den Metadaten beschreiben Sie eine Datei genauer, sperren sie für andere oder sehen, wie oft sie heruntergeladen wurde. Sie öffnen die Metadaten im 3-Punkte-Menü am Ende der Zeile einer Datei mit "Metadaten". Bearbeiten kann sie, wer im Ordner Dateien hochladen und bearbeiten darf. Wer im Ordner nur lesen darf, sieht sie in einer Nur-Lese-Ansicht. Was Metadaten allgemein sind und wie die Suche sie nutzt, steht unter [Allgemeines zur Suche](../Search_General/index.de.md#metadata).

Einige Felder füllt OpenOlat selbst, und sie lassen sich nicht ändern, zum Beispiel "Erstellt durch", "Grösse" und "Typ". Was das Dokument enthält, beschreiben Sie in den Feldern "Titel" und "Beschreibung". Weitere Angaben zum Dokument tragen Sie in "Verfasser" (die Person, die das Dokument ursprünglich geschrieben hat), "Herausgeber", "Quelle", "Ort", "Erscheinungsdatum", "Seiten" und "Sprache" ein. Sind diese Felder noch leer, blenden Sie sie mit "Erweiterte Metadaten eingeben" ein. Ist die Lizenzverwaltung eingeschaltet, hinterlegen Sie im Feld "Lizenz" die Lizenz des Dokuments.

**Datei sperren:** Wählen Sie in den Metadaten einer Datei beim Feld "Gesperrt" die Option "Gesperrt", damit andere Benutzer:innen die Datei weder überschreiben noch löschen oder verschieben können. Gesperrte Dateien tragen in der Tabellenansicht des Ordners in der Spalte "Dateistatus" die Markierung "Gesperrt" mit einem Schloss, siehe [Dateistatus](Folder_View.de.md#status). Die Sperre hebt die Person wieder auf, die sie gesetzt hat: Sie wählt beim Feld "Gesperrt" die Option "Freigegeben". Für Ordner gibt es diese Option nicht.

![Dateiliste eines Ordners, bei der gesperrten Datei ist in der Spalte Dateistatus die Markierung Gesperrt mit Schloss markiert](../assets/search_general_folder_locked_file_v1_de.png){ class="shadow lightbox" title="Dateiliste eines Ordners · 2026.11.03" }

Das Feld "Externer Link zu dieser Ressource" in den Metadaten zeigt einen Link, mit dem Sie auch ausserhalb von OpenOlat direkt auf die Datei verlinken. Sie kopieren ihn oder geben ihn als QR-Code weiter, siehe [Links kopieren und als QR-Code weitergeben](../Navigation.de.md#url_field).

**Anzahl Ansichten:** Das Feld "Anzahl Ansichten" zeigt, wie oft eine Datei aus einem Ordner heruntergeladen wurde. Trotz des Namens zählt OpenOlat Downloads, nicht die Anzeige im Browser. Die Zahl steigt um 1, wenn jemand die Datei mit "Herunterladen" speichert, sie zusammen mit anderen Dateien oder mit dem ganzen Ordner als ZIP-Datei herunterlädt, sie über [WebDAV](../Using_WebDAV.de.md) auf dem eigenen Computer öffnet oder kopiert, oder auf den Dateinamen klickt und die Datei dabei heruntergeladen wird. Öffnet sich die Datei beim Klick dagegen zur Ansicht im Browser oder in einem Editor, zum Beispiel ein PDF oder ein Word-Dokument, bleibt die Zahl gleich. Andere Aktionen im Ordner, etwa "Zippen" oder "E-Mail versenden", ändern die Zahl ebenfalls nicht.

OpenOlat zählt jeden Abruf, nicht jede Person: Lädt dieselbe Person eine Datei dreimal herunter, steigt die Zahl um drei, und auch Downloads von Besitzer:innen und Betreuer:innen zählen mit. Wann und von wem eine Datei heruntergeladen wurde, zeigt das Feld nicht. Lesen Sie die Zahl deshalb als groben Hinweis, nicht als Nutzungsauswertung. Wie oft ein Kursbaustein aufgerufen wurde, etwa ein Kursbaustein "Ordner", zeigen die [Kursstatistiken](../../learningresources/Statistics_Course.de.md) als Summe ohne Namen.

Das Feld sehen alle, die die Metadaten einer Datei öffnen können, auch Teilnehmer:innen. Wer im Ordner nur lesen darf, sieht die Metadaten in einer Nur-Lese-Ansicht.

![Vier Wege erhöhen die Anzahl Ansichten um 1: Herunterladen, als ZIP herunterladen, Abruf über WebDAV, Klick auf einen Dateinamen, der herunterlädt; Öffnen im Browser oder Editor zählt nicht](../assets/folder_metadata_number_of_views_v1_de.svg){ class="shadow lightbox" title="Was die Anzahl Ansichten erhöht · 2026.11.03" }

!!! info "Wichtig"

    Ob ein Klick auf den Dateinamen die Datei herunterlädt, hängt vom Dateiformat und von der Konfiguration Ihrer OpenOlat-Instanz ab. Ein Klick lädt die Datei herunter, wenn OpenOlat das Format weder im Browser anzeigen noch in einem Editor öffnen kann. Welche Editoren zur Verfügung stehen, legen Systemadministrator:innen in der System-Administration fest: `Administration > Externe Werkzeuge > Dokumenteneditoren`. HTML-, JavaScript- und SVG-Dateien sowie Dateien, deren Typ OpenOlat nicht erkennt, lädt ein Klick ausserdem herunter, wenn in der System-Administration das Häkchen ["Dateidownload in Ordner erzwingen"](../../../manual_admin/administration/Login_Security.de.md#files) gesetzt ist.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Ordnerkonzept >](index.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../../personal_menu/File_Hub.de.md)<br>
[Ordner ansehen >](Folder_View.de.md)<br>
[Inhaltsdomäne >](../Content_Domain.de.md)<br>
[Sicherheit >](../../../manual_admin/administration/Login_Security.de.md)<br>
[Persönliche Werkzeuge: Abonnements >](../../personal_menu/Subscriptions.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../../personal_menu/Settings.de.md)<br>
[Kursbaustein "Ordner" >](../../learningresources/Course_Element_Folder.de.md)<br>
[Einsatz von WebDAV >](../Using_WebDAV.de.md)<br>
[Papierkorb >](Folder_Trash.de.md)<br>
[Allgemeines zur Suche >](../Search_General/index.de.md)<br>
[Navigation >](../Navigation.de.md)<br>
[Kursstatistiken >](../../learningresources/Statistics_Course.de.md)

**Weiterführend**<br>
[Ordnerarten >](Folder_Types.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../../personal_menu/Media_Center.de.md)<br>
[Externe Werkzeuge: Dokumenteneditoren >](../../../manual_admin/administration/External_Tools_Document_Editors.de.md)

[Zum Seitenanfang ^](#work_with_files)
