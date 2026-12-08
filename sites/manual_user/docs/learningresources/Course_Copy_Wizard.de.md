# Kopieren eines Kurses mit Wizard {: #course_copy_wizard}

Bereiten Sie einen Lernpfadkurs für einen neuen Durchlauf vor, kopieren Sie ihn mit dem Assistenten (in OpenOlat "Wizard"). Er führt Sie Schritt für Schritt durch die Kopie, und Sie wählen dabei aus, welche Kursobjekte die Kopie übernimmt.

![Menüpunkt Kopieren mit Wizard markiert, direkt darüber der Menüpunkt Kopieren](assets/course_copy_with_wizard_v1_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses" }

Sie finden diese Option im Kurs unter `Kurs > Administration > Kopieren mit Wizard`. Sie steht Besitzer:innen des Kurses mit der Rolle Autor:in, Lernressourcenverwalter:innen und Administrator:innen zur Verfügung. Weitere Autor:innen erhalten sie, wenn unter `Kurs > Administration > Einstellungen > Tab "Freigabe"` bei "Autor:innen können" die Auswahl "kopieren" angekreuzt ist.

Im ersten Schritt "Allgemeine Einstellungen" wählen Sie den Kopiermodus "Automatisch" oder "Benutzerdefiniert". Im Kopiermodus "Benutzerdefiniert" wählen Sie die Kursobjekte, die die Kopie übernimmt, und legen weitere Einstellungen fest, zum Beispiel zur Mitgliederverwaltung und zu einzelnen Kursbausteinen.

Diese Funktion ist nur für [Lernpfadkurse](Learning_path_course/index.de.md) verfügbar. Einen herkömmlichen Kurs kopieren Sie für den nächsten Durchlauf unter `Kurs > Administration > Kopieren`, siehe [Kopieren (eines Kurses)](Course_Copy.de.md).


!!! tip "Tipp"

    Erstellen Sie auf jeden Fall eine Kurskopie, wenn Sie einen Kurs wiederholt durchführen möchten, anstatt nur die Personen aus der Mitgliederliste zu entfernen. Auf diese Weise entfallen auch alle Einträge im Bewertungswerkzeug und Sie erhalten einen komplett bereinigten Kurs.

!!! tip "Tipp"

    Eine Kurskopie eignet sich auch als Backup: Erstellen Sie sie, wenn der Kurs fertig ist und bevor die Durchführung beginnt.

!!! tip "Tipp"

    Den Assistenten starten Sie auch in der Liste des Autorenbereichs: Klicken Sie am Ende der Zeile des Kurses auf die 3 Punkte und wählen Sie "Kopieren mit Wizard".


## Termine und Raumbuchungen [:octicons-tag-16:{ title="ab Release 16.0 (OO-4416)" }](https://track.frentix.com/issue/OO-4416){:target="_blank"} {: #events_rooms}

!!! info "Kontakt"

    Die Voreinstellung für Termine im Kopiermodus "Automatisch" ist Teil der Serverkonfiguration. Für eine Änderung wenden Sie sich an Ihre Organisation.

Wer einen Kurs für den nächsten Durchlauf kopiert, kann die Termine mitkopieren, statt sie neu zu erfassen. Die Auswahl "Termine" erscheint, wenn der Kurs Termine hat und Sie im Schritt "Allgemeine Einstellungen" den Kopiermodus "Benutzerdefiniert" wählen. Der Schritt "Kopieroptionen" zeigt sie dann unter "Weitere Optionen" mit "Kopieren", "Anpassen" und "Nicht kopieren". Mit "Anpassen" folgt der Schritt "Termine", in dem Sie je Termin Datum und Ort ändern und die Dozent:innen neu zuweisen.

Im Kopiermodus "Automatisch" gilt die Voreinstellung Ihrer OpenOlat-Instanz, standardmässig werden dabei keine Termine kopiert. Welche Einstellung gilt, zeigt die Hilfe beim Feld "Kopiermodus".

Ist das [Modul "Räume"](../../manual_admin/administration/Modules_Rooms.de.md) aktiviert, übernimmt jeder kopierte Termin auch die Raumbuchungen des ursprünglichen Termins, soweit Sie die Räume selbst buchen können. Das sind aktive Räume in Gebäuden ohne [Organisationseinschränkung](../../manual_admin/administration/Modules_Rooms.de.md#building_org_restriction) und in Gebäuden, deren Organisationseinschränkung eine Organisation enthält, der Sie angehören. Kopieren Systemadministrator:innen, übernimmt die Kopie die aktiven Räume aller Gebäude. [:octicons-tag-16:{ title="ab Release 21.1.4 (OO-10070)" }](https://track.frentix.com/issue/OO-10070){:target="_blank"} Der Zeitraum der Raumbuchung folgt dem kopierten Termin. Den Raum übernimmt die Raumbuchung immer vom ursprünglichen Termin, auch wenn Sie im Schritt "Termine" das Feld "Ort" ändern. OpenOlat prüft beim Kopieren nicht, ob der Raum im neuen Zeitraum noch frei ist. Eine Überschneidung zeigt die [Raumplanung im Course Planner](../area_modules/Course_Planner_Rooms.de.md#warnings) als Warnung an. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9459)" }](https://track.frentix.com/issue/OO-9459){:target="_blank"}


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Kopieren (eines Kurses) >](Course_Copy.de.md)<br>
[Modul Räume (Administrationshandbuch) >](../../manual_admin/administration/Modules_Rooms.de.md)<br>
[Course Planner: Raumverwaltung >](../area_modules/Course_Planner_Rooms.de.md)

**Weiterführend**<br>
[Speichern (eines Kurses) als Template >](Course_Copy_Template.de.md)<br>
[Termine und Absenzen >](Events_and_absences.de.md)

[Zum Seitenanfang ^](#course_copy_wizard)
