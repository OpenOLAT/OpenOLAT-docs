# Papierkorb {: #paper_basket}

Haben Sie eine Datei versehentlich gelöscht, holen Sie sie aus dem Papierkorb zurück. Was Sie in einem Ordner löschen, verschiebt OpenOlat zuerst in den Papierkorb dieses Ordners. Beim Löschen bestätigt eine Meldung, dass die Datei oder der Ordner in den Papierkorb kommt und sich von dort wiederherstellen lässt. [:octicons-tag-16:{ title="ab Release 19.0 (OO-7541)" }](https://track.frentix.com/issue/OO-7541){:target="_blank"}


## Papierkorb öffnen {: #open_trash}

Den Papierkorb öffnen Sie mit dem Button "Papierkorb" links über der Dateiliste oder mit dem gleichnamigen Eintrag im [3-Punkte-Menü rechts über der Dateiliste](Folder_Files.de.md#more_menu). Beide Wege stehen allen offen, die im Ordner auf seiner obersten Ebene Dateien löschen dürfen, also dort, wo die Krümelnavigation beginnt. Die Rechte vergibt, wer den Ordner einrichtet, im Kursbaustein "Ordner" zum Beispiel unter ["Berechtigungen"](../../learningresources/Course_Element_Folder.de.md#user_rights).

Der Papierkorb zeigt alle gelöschten Dateien und Ordner dieses Ordners, auch die, die andere Personen gelöscht haben. Wer was wann gelöscht hat, zeigen in der Tabellenansicht die Spalten "Gelöscht von" und "Gelöscht am". Die Kachelansicht nennt zu jedem Eintrag nur, wann und von wem er zuletzt geändert wurde. Fehlen die beiden Spalten in der Tabellenansicht, blenden Sie sie über das Zahnrad im Fenster "Spalten auswählen" ein, oder Sie wählen dort "Zurücksetzen".


## Gelöschtes wiederherstellen {: #restore}

Im Papierkorb wählen Sie im 3-Punkte-Menü eines Eintrags "Wiederherstellen". Mehrere Einträge auf einmal stellen Sie in der Tabellenansicht wieder her, indem Sie die Checkboxen am Zeilenbeginn markieren und über der Liste "Wiederherstellen" wählen.

Im folgenden Fenster wählen Sie den Ordner, in den die Dateien zurückkommen, und bestätigen mit "Wiederherstellen". Stellen Sie eine einzelne Zeile wieder her, ist der ursprüngliche Ordner vorausgewählt, wenn es ihn noch gibt.

Im gewählten Ordner müssen Sie Dateien hochladen dürfen. Ist der Ordner voll, weil der erlaubte Speicherplatz (Quota) erreicht ist, kann OpenOlat nicht alle Dateien wiederherstellen und meldet das.


## Endgültig löschen {: #delete_permanently}

Mit "Endgültig löschen" entfernen Sie Einträge sofort aus dem Papierkorb, im 3-Punkte-Menü einer Zeile oder für markierte Einträge über der Liste. Danach lassen sie sich nicht mehr wiederherstellen. Einträge, die Sie selbst hochgeladen oder erstellt haben, dürfen Sie endgültig löschen. Je nach Ordner dürfen das weitere Personen für alle Einträge, im Kursbaustein "Ordner" zum Beispiel die Besitzer:innen des Kurses.


## Wie lange gelöschte Dateien im Papierkorb bleiben {: #retention}

Im Papierkorb nennt ein Hinweis über der Liste, nach wie vielen Tagen OpenOlat die Dateien und Ordner endgültig löscht. Danach lassen sie sich nicht mehr wiederherstellen. Die Zahl der Tage legen Systemadministrator:innen in der System-Administration fest: `Administration > Core-Konfiguration > Dateien und Ordner`, siehe [Dateien und Ordner](../../../manual_admin/administration/Files_and_Folders.de.md#files_and_folders_configuration_trash). Vorgegeben sind 30 Tage. Fehlt der Hinweis, löscht OpenOlat die Einträge im Papierkorb nicht automatisch.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Dateien in Ordner >](Folder_Files.de.md)<br>
[Kursbaustein "Ordner" >](../../learningresources/Course_Element_Folder.de.md)<br>
[Dateien und Ordner >](../../../manual_admin/administration/Files_and_Folders.de.md)

**Weiterführend**<br>
[Ordnerkonzept >](index.de.md)<br>
[Ordner ansehen >](Folder_View.de.md)

[Zum Seitenanfang ^](#paper_basket)
