# Excel-Import und -Export {: #import_export}

!!! warning "Konzeptstudie: mögliche neue Darstellung"
    Diese Seite ist Teil eines Versuchs, wie der visuelle Einstieg in den Course Planner künftig aussehen könnte. Die Inhalte sind bewusst verkürzt. Verbindlich ist die reguläre Handbuchseite [Course Planner](../../Course_Planner/).

Ganze Semester in einem Durchgang: Mit einer Excel-Datei legen Sie viele Produkte, Durchführungen und Mitgliedschaften auf einmal an oder passen sie an. Typisch ist der Semesterwechsel: Sie exportieren den aktuellen Stand, führen Termine und Teilnehmende in Excel nach und importieren die Datei wieder. Der Import übernimmt die Datei vollständig und in sich stimmig, jedes Produkt mit seinen Durchführungen und jede Durchführung mit ihren Mitgliedschaften. Vorher zeigt der Import-Assistent jede Änderung zur Kontrolle.

## Wie setze ich das um?

Über das Mehr-Menü (⋮) auf dem Course-Planner-Dashboard den Import-Assistenten starten und die Excel-Datei hochladen. Danach prüft der Assistent in je einem Schritt Produkte, Durchführungen, Konten und Mitgliedschaften und zeigt vor der Ausführung, was neu, geändert oder ignoriert wird. Der Export läuft analog über das Mehr-Menü oder als Sammelaktion.

## Vorbedingungen

Rolle Kursplaner:in oder Administrator:in. Die Excel-Datei hat die vier Sheets des Exports in derselben Reihenfolge (Produkte, Durchführungen, Mitgliedschaft, Konten), die Pflichtfelder sind ausgefüllt und die Kennzeichen systemweit eindeutig. Organisationen, Elementtypen und Fachbereiche bestehen bereits im System.

## Wo finde ich die Einstellung

Import: `Course Planner > Mehr-Menü (⋮) > Importieren`<br>
Export: auf den Seiten "Produkte" und "Durchführungen" im Mehr-Menü (⋮) am Ende einer Zeile oder als Sammelaktion

## Zusammenhänge

Produkte und Durchführungen legt der Import neu an oder aktualisiert sie. Konten und Mitgliedschaften legt er neu an, bestehende verwendet er mit ihren Angaben im System und meldet abweichende Angaben der Datei als Warnung. Zeilen, an denen keine weiteren Zeilen hängen, zum Beispiel ein neues Produkt ohne Durchführungen, lassen Sie im Assistenten mit «Ignoriert» aus, alles andere ändern Sie in der Excel-Datei. Der Button «Import starten» wird aktiv, sobald alle Zeilen fehlerfrei sind.

## Weiterführende Informationen {: #further_information}

[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Course Planner: Anwendungsmap >](../course_planner_map/index.de.md)<br>
[Course Planner: Import / Export >](../Course_Planner_Import_Export/index.de.md)<br>
[Course Planner: Import/Export - Referenz >](../Course_Planner_Import_Export_Reference.de.md)<br>
[Course Planner: Produkte >](../Course_Planner_Products.de.md)

[Zum Seitenanfang ^](#import_export)
