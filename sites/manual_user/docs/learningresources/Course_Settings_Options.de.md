# Kurseinstellungen - Tab Optionen {: #course_settings_options}

Im Tab "Optionen" binden Sie Material in den Kurs ein, das Sie ausserhalb des Kurses pflegen, und geben den Betreuer:innen eigene Arbeitsmittel. Sie finden den Tab unter `Kurs > Administration > Einstellungen > Optionen`. Hier können Sie

* ein kursspezifisches [Glossar](../learningresources/Glossary_create.de.md#integrate) einbinden,
* einen [Ressourcenordner](../learningresources/Resource_Folder.de.md) einbinden,
* den Ordner "Unterlagen Betreuer:innen" einschalten und Betreuer:innen To-dos bearbeiten lassen,
* festlegen, welchen Zugriff Teilnehmende auf den beendeten Kurs haben.

Den Tab bearbeiten Besitzer:innen des Kurses, Lernressourcenverwalter:innen, Administrator:innen und Personen mit dem Recht "Kurseditor" aus der [Mitgliederverwaltung](Members_management.de.md#section_rights). Lernressourcenverwalter:innen und Administrator:innen finden hier je nach Konfiguration zusätzlich die [Konfigurationsoptionen](#further_configuration_options).

![Tab Optionen der Kurseinstellungen: Hier verbinden Sie Glossar und Ressourcenordner mit dem Kurs, schalten den Betreuer:innen-Ordner ein und regeln den Zugriff im Status "Beendet"](assets/course_settings_options_v2_de.png){ class="shadow lightbox" title="Tab Optionen der Kurseinstellungen · 2026.12.17" }


## Glossar einbinden

Mit "Glossar auswählen" öffnet sich der Dialog "Glossar auswählen". Er zeigt zuerst die Ansicht "Meine Glossare" mit allen Glossaren, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Glossars und dann auf "Auswählen", um das Glossar mit dem Kurs zu verbinden. Welche Glossare die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource). Das gewählte Glossar steht danach unter "Gewähltes Glossar", und mit "Speichern" übernehmen Sie die Wahl. Mit "Auswahl löschen" lösen Sie die Verbindung wieder.

Damit Teilnehmende das Glossar im Kurs nutzen, schalten Sie es anschliessend im Tab [Toolbar](Course_Settings_Toolbar.de.md#glossary) mit "Glossar verwenden" ein. Diese Option steht dort nur zur Wahl, wenn "Toolbar sichtbar für Teilnehmer:innen" eingeschaltet ist.

[Zum Seitenanfang ^](#course_settings_options)


## Ressourcenordner einbinden

Ein Ressourcenordner stellt dieselben Dateien in mehreren Kursen zur Verfügung. Mit "Ressourcenordner auswählen" öffnet sich der Dialog "Ressourcenordner auswählen". Er zeigt zuerst die Ansicht "Meine Ressourcenordner" mit allen Ressourcenordnern, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Ressourcenordners und dann auf "Auswählen", um ihn mit dem Kurs zu verbinden. Die übrigen Ansichten und den Tipp im Dialog beschreibt der Abschnitt [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource). Die Dateien des Ressourcenordners erscheinen danach unter `Kurs > Administration > Dateien` im automatisch erstellten Ordner "_sharedfolder", neben dem [Ablageordner](Storage_folder.de.md) des Kurses.

Sobald Sie einen Ressourcenordner wählen, ist "Schreibgeschützt" eingeschaltet. Die Dateien lassen sich dann nur in der Lernressource selbst bearbeiten, nicht im Ordner "_sharedfolder" des Kurses und nicht beim Einbinden über den Kursbaustein "HTML-Seite" im Kurseditor. Sollen sie auch im Kurs bearbeitbar sein, entfernen Sie das Häkchen bei "Schreibgeschützt". Das Häkchen entfernen können nur Personen, die den Ressourcenordner verwalten: seine Besitzer:innen, Lernressourcenverwalter:innen und Administrator:innen.

Eine Schritt-für-Schritt-Anleitung zum Einbinden eines Ressourcenordners finden Sie im How-to [Wie kann ich dieselben Dateien in mehreren Kursen einsetzen?](../../manual_how-to/multiple_use/multiple_use.de.md)

!!! info "Wichtig"

    Pro Kurs binden Sie _einen_ Ressourcenordner ein. Überlegen Sie deshalb im Voraus, welche Dateien Sie über einen kursübergreifenden Ressourcenordner statt über den Ablageordner des Kurses organisieren.

[Zum Seitenanfang ^](#course_settings_options)


## Einstellungen Betreuer:innen

Im Abschnitt "Einstellungen Betreuer:innen" geben Sie den Betreuer:innen einen gemeinsamen Ordner für ihre Unterlagen und lassen sie To-dos im Kurs bearbeiten.

Mit "Unterlagen Betreuer:innen Ordner" schalten Sie einen kursweiten Ordner für die Betreuer:innen ein. Darin legen alle Betreuer:innen des Kurses Dokumente ab, sehen sie an, bearbeiten oder löschen sie und erstellen Unterordner. Unter "Ablageort" wählen Sie, wo der Ordner liegt:

* **"Automatisch generierter Ordner":** OpenOlat legt im Ablageordner des Kurses den Ordner "_coachdocuments" an. Betreuer:innen sehen nur diesen Ordner, nicht die übrigen Dateien des Ablageordners. Besitzer:innen des Kurses und Personen mit Zugriff auf den Kurseditor sehen die Dateien der Betreuer:innen im Ablageordner und können sie zum Beispiel in einer Einzelseite verknüpfen.
* **"Ordner aus Ablageordner des Kurses verwenden":** Mit "Ordner wählen" bestimmen Sie einen bestehenden Ordner im Ablageordner des Kurses.

In beiden Fällen öffnen Betreuer:innen über den Menüeintrag nur diesen Ordner. Die Dateien in Kursbausteinen verknüpfen, etwa in einer Einzelseite, können nur Personen mit Zugriff auf den Kurseditor.

Ist der Ordner eingeschaltet, erscheint im Menü "Administration" des Kurses für Betreuer:innen und Besitzer:innen der Eintrag "Unterlagen Betreuer:innen". Mehr dazu auf der Seite [Unterlagen Betreuer:innen](Coach_Files.de.md).

![Menü Administration eines Kurses mit dem Eintrag Unterlagen Betreuer:innen, über den Betreuer:innen und Besitzer:innen den Ordner öffnen](assets/course_coach_files_v2_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses · 2026.12.17" }

Schalten Sie "To-dos bearbeiten" ein, bearbeiten Betreuer:innen die [To-dos im Kurs](Course_todos.de.md) unter `Kurs > Administration > To-dos`. Ohne diese Option sehen sie die To-dos nur an.

[Zum Seitenanfang ^](#course_settings_options)


## Zugriff bei Status "Beendet" [:octicons-tag-16:{ title="ab Release 21.0 (OO-9298)" }](https://track.frentix.com/issue/OO-9298)

Im Abschnitt "Zugriff" legen Sie fest, welchen Zugriff Teilnehmende auf diesen Kurs haben, sobald er den Status "Beendet" erreicht. Wie ein Kurs in diesen Status kommt, beschreibt die Seite [Zugangskonfiguration / Freigabe](Access_configuration.de.md).

Mit "Systemstandard übernehmen" gilt die Voreinstellung, die die System-Administration unter `Administration > Module > Lernressource > Zugang` festlegt ([Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md#tab_accesss)); der aktuell gültige Standard wird in Klammern angezeigt. Wählen Sie "Überschreiben", um für diesen Kurs abweichend festzulegen:

* **Nur-Lese-Zugriff:** Der Kursinhalt steht den Teilnehmenden weiterhin im Lesemodus zur Verfügung.
* **Kein Zugriff:** Die Teilnehmenden haben keinen Zugriff mehr auf die Inhalte. Beim Öffnen zeigt die Infoseite den Hinweis "Kurs beendet": "Der Zugriff auf die Inhalte ist abgelaufen. Bei Fragen wenden Sie sich bitte an Ihre Ansprechperson." Eine bestimmte Person nennt der Hinweis nicht.

![Abschnitt Zugriff im Tab Optionen mit gewählter Option Überschreiben und den beiden Auswahlkarten Nur-Lese-Zugriff und Kein Zugriff](assets/course_settings_options_finished_access_v1_de.png){ class="shadow lightbox" title="Tab Optionen der Kurseinstellungen" }

[Zum Seitenanfang ^](#course_settings_options)


## Konfigurationsoptionen {: #further_configuration_options}

Im Abschnitt "Konfigurationsoptionen" erlauben Lernressourcenverwalter:innen und Administrator:innen den Besitzer:innen des Kurses mit Autorenrecht zwei Aufgaben, die sonst administrativen Rollen vorbehalten sind. Autorenrecht hat, wer in OpenOlat zusätzlich die Rolle Autor:in hat. Den Abschnitt sehen Lernressourcenverwalter:innen, Administrator:innen und Principals.

Ob eine Option erscheint, bestimmen Systemadministrator:innen in der System-Administration. Sie wählen für jede der beiden Funktionen, ob sie für alle Kurse gilt oder "Muss pro Kurs aktiviert werden". Nur im zweiten Fall erscheint die Option hier. Die Einstellung für die Einladung steht im Abschnitt [Besitzer:in mit Autorenrecht kann einladen](../../manual_admin/administration/Guest_and_invitation.de.md#course_owner_invite), die für die LTI-Freigabe bei den [LTI 1.3 Integrationen](../../manual_admin/administration/LTI_Integrations/index.de.md). LTI (Learning Tools Interoperability) ist ein Standard, über den andere Lernplattformen Inhalte aus OpenOlat einbinden.

* **"Einladung externer Benutzer:innen für Kursbesitzer:innen mit Autorenrecht aktivieren"**<br>
    Eine Einladung bringt auch Personen in den Kurs, die noch kein OpenOlat-Konto haben, die externen Benutzer:innen. Ihr Konto entsteht mit der Einladung. Ist die Option eingeschaltet, lädt auch eine Kursbesitzer:in mit Autorenrecht sie in der [Mitgliederverwaltung](Members_management.de.md#section_invitations) ein: Neben dem Button "Mitglied hinzufügen" steht dann im Aufklappmenü "Externe Mitglieder einladen".

* **"'LTI 1.3'-Freigabe für Kursbesitzer:innen mit Autorenrecht aktivieren"**<br>
    Mit der [LTI-Freigabe](LTI_Share_courses.de.md) im Tab "Freigabe" der Kurseinstellungen greifen Personen von anderen Lernplattformen aus auf einen OpenOlat-Kurs zu. Ist die Option eingeschaltet, richtet auch eine Kursbesitzer:in mit Autorenrecht die LTI-Freigabe ein.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Glossar erstellen >](../learningresources/Glossary_create.de.md)<br>
[Ressourcenordner >](../learningresources/Resource_Folder.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Ablageordner >](Storage_folder.de.md)<br>
[Wie kann ich dieselben Dateien in mehreren Kursen einsetzen? >](../../manual_how-to/multiple_use/multiple_use.de.md)<br>
[Unterlagen Betreuer:innen >](Coach_Files.de.md)<br>
[To-dos im Kurs >](Course_todos.de.md)<br>
[Zugangskonfiguration / Freigabe >](Access_configuration.de.md)<br>
[Modul Lernressource >](../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Anonyme Gäste und externe Benutzer:innen >](../../manual_admin/administration/Guest_and_invitation.de.md)<br>
[LTI 1.3 Integrationen >](../../manual_admin/administration/LTI_Integrations/index.de.md)<br>
[Kurseinstellungen - Tab Freigabe: LTI-Zugang zu einem Kurs konfigurieren >](LTI_Share_courses.de.md)

**Weiterführend**<br>
[Kurseinstellungen >](Course_Settings/index.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)

[Zum Seitenanfang ^](#course_settings_options)
