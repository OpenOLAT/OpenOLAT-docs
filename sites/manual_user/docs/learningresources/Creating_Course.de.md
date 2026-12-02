# Kurs erstellen {: #creating_course}

:octicons-device-camera-video-24: **Video-Einführung**: [Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>){:target="_blank"} <br>
:octicons-device-camera-video-24: **Video-Einführung**: [Login](<https://www.youtube.com/embed/tI7ag7i6zXc>){:target="_blank"} <br>

![Einstieg zum Erstellen eines Kurses: Button Erstellen, aufgeklappt mit den Einträgen Kurs und Kurs aus Template](assets/creating_course_v1_de.png){ class="shadow lightbox" title="Autorenbereich" }

Dieses Kapitel ist für Kursautor:innen geschrieben und zeigt Ihnen, wie Sie einen Kurs erstellen, einrichten und konfigurieren.

Es gibt zwei Varianten von OpenOlat-Kursen: herkömmliche Kurse und [Lernpfadkurse](Learning_path_course/index.de.md), die sich teilweise in den Konfigurationsmöglichkeiten unterscheiden. Lernpfadkurse verfügen u.a. über eine [Fortschrittsanzeige](Learning_path_course_Participant_view.de.md). Im Autorenbereich können sich Kursbesitzer:innen durch Einblenden der Spalte "Technischer Typ" direkt anzeigen lassen, ob es sich bei einem Kurs um einen Lernpfadkurs oder einen herkömmlichen Kurs handelt.

## Wie können Sie starten? {: #how_to_start}

Verschaffen Sie sich am besten zunächst einen Überblick über den gesamten [Kurszyklus](General_Information/index.de.md) und schauen Sie sich dann die einzelnen Bereiche an. Die konkreten [Kursbausteine](Course_Elements/index.de.md), die Sie für den Aufbau von Kursen verwenden können, werden in einem separaten Kapitel ausführlich erläutert. Die Kursstruktur bauen Sie bei Lernpfadkursen wie bei herkömmlichen Kursen im Kurseditor auf.

Das Kursdesign wählen Sie im Dialog "Kurs erstellen": "Mit Lernpfad" und "Mit Lernfortschritt" ergeben einen Lernpfadkurs, "Klassisch" einen herkömmlichen Kurs.

!!! tip "Herkömmlichen Kurs erstellen"

    Im Dialog "Kurs erstellen" ist im Feld "Kursdesign" bereits ein Kursdesign markiert. Diese Vorauswahl legen Administrator:innen fest. Haben sie nichts eingestellt, ist "Mit Lernpfad" vorausgewählt. Für einen herkömmlichen Kurs klicken Sie vor dem Erstellen auf "Klassisch".

    Einen herkömmlichen Kurs können Sie später [als Lernpfad duplizieren](Creating_learning_path_courses.de.md#convert_course). Haben Sie bereits einen Lernpfadkurs aufgebaut, übernehmen Sie dessen Inhalte mit [Kursbausteine importieren](Deleting_Moving_and_Copying_Course_Elements.de.md#import_course_elements) in einen neuen herkömmlichen Kurs.

Zusätzlich lässt sich ein Kurs über "Mit Kursassistent:in erstellen" als "Einfacher Kurs" oder als "Prüfungskurs" anlegen. Für die meisten Lehrszenarien ist allerdings der Button "Erstellen" ohne Kursassistent:in die passende Wahl.

![Aufgeklappter Button Mit Kursassistent:in erstellen mit den Optionen Einfacher Kurs und Prüfungskurs, darüber die drei Kursdesigns, Mit Lernpfad vorausgewählt](assets/creating_course_wizard_v1_de.png){ class="shadow lightbox" title="Dialog Kurs erstellen" }

:octicons-device-camera-video-24: **Video-Einführung**: [Kursbausteine einfügen](<https://www.youtube.com/embed/AJ76e3urdKA>){:target="_blank"}

[Zum Seitenanfang ^](#creating_course)

---


## Verwendungszweck {: #purpose}

Wenn Sie einen neuen Kurs erstellen, werden Sie gebeten, einen Verwendungszweck anzugeben:

* **Eigenständig:** Ein solcher Kurs hat eine eigene Mitgliederverwaltung.
* **Verwendung im Course Planner:** Wird ein Kurs im Course Planner verwendet, werden die Mitgliedschaften durch den Course Planner eingetragen, sobald der Kurs im Course Planner einem Element zugeordnet wird.
* **Template:** Ein Template kann sowohl für die Erstellung eigenständiger Kurse als auch im Course Planner verwendet werden. Ein Template ist ohne eigene Mitgliederverwaltung.

!!! tip "Empfehlung"

    Wenn Sie mit dem Konzept des Course Planners noch nicht vertraut sind, wählen Sie den Verwendungszweck "Eigenständig".

Die beim Erstellen des Kurses getroffene Entscheidung für einen Verwendungszweck lässt sich später ändern unter `Kurs > Administration > Einstellungen > Tab "Freigabe"` über "Verwendungszweck ändern". Welcher Wechsel möglich ist, hängt vom aktuellen und vom gewünschten Verwendungszweck ab und setzt die jeweiligen Vorbedingungen voraus:

| von \ zu | Eigenständig | Verwendung im Course Planner | Template |
| --- | --- | --- | --- |
| **Eigenständig** |  | (a) | (a) und (b) |
| **Verwendung im Course Planner** | (b) |  | (a) und (b) |
| **Template** | (b) | (a) |  |

(a) keine Mitglieder ausser Besitzer:innen, keine Gruppen, die auch in anderen Kursen eingebunden sind, und Zugang für Teilnehmer:innen auf "Privat"<br>
(b) keine Verwendung durch den Course Planner

Sind einem eigenständigen Kurs also bereits Teilnehmer:innen zugeordnet, die vielleicht sogar schon Ergebnisse erzielt haben, kann der Verwendungszweck nicht mehr geändert werden. Vorhandene Angebote (Buchungen) werden beim Wechsel des Verwendungszwecks gelöscht.

Unabhängig vom Wechsel des Verwendungszwecks lässt sich über das Werkzeuge-Menü des Kurses aus einem bestehenden Kurs mit **"Als Template speichern"** eine Template-Kopie und aus einem Template mit **"Als Kurs instanziieren"** ein neuer Kurs erstellen. Dabei entsteht jeweils eine neue Lernressource; der ursprüngliche Eintrag bleibt unverändert.

![Auswahlliste Verwendungszweck, aufgeklappt mit den Werten Eigenständig, Verwendung im Course Planner und Template](assets/creating_course_purpose_v1_de.png){ class="shadow lightbox" title="Dialog Kurs erstellen" }

[Zum Seitenanfang ^](#creating_course)

---

## Kurs aus Template [:octicons-tag-16:{ title="ab Release 20.2 (OO-8897)" }](https://track.frentix.com/issue/OO-8897) {: #course_from_template}

Haben Sie oder Ihre Organisation Templates vorbereitet, erstellen Sie daraus direkt einen neuen Kurs und sparen den Aufbau von Grund auf. Sie starten im Autorenbereich mit dem Eintrag "Kurs aus Template" im Menü "Erstellen":<br>
`Autorenbereich > Erstellen > Kurs aus Template`

Ein Template ist ein Kurs mit dem [Verwendungszweck](#purpose) "Template". Ein Assistent führt Sie in zwei Schritten: Im Schritt "Template" wählen Sie das Template, im Schritt "Einstellungen" geben Sie dem neuen Kurs unter anderem Titel, Kennzeichen und Durchführungszeitraum. OpenOlat legt den Kurs als Kopie an, das Template selbst bleibt unverändert. Zur Auswahl stehen die Templates, die Sie besitzen oder verwalten, und Templates, die für Autor:innen zum Kopieren freigegeben sind (Option "kopieren" in der [Zugangskonfiguration](Access_configuration.de.md)). Ein eigenes Template legen Sie aus einem bestehenden Kurs an, siehe [Speichern (eines Kurses) als Template](Course_Copy_Template.de.md).

[Zum Seitenanfang ^](#creating_course)


---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Lernpfadkurs - Teilnehmeransicht >](Learning_path_course_Participant_view.de.md)<br>
[Allgemeines >](General_Information/index.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Lernpfadkurse erstellen >](Creating_learning_path_courses.de.md)<br>
[Löschen, Verschieben und Kopieren von Kursbausteinen >](Deleting_Moving_and_Copying_Course_Elements.de.md)<br>
[Zugangskonfiguration / Freigabe >](Access_configuration.de.md)<br>
[Speichern (eines Kurses) als Template >](Course_Copy_Template.de.md)

**Weiterführend**<br>
[Lernressourcen >](index.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)

**youtube**<br>
[Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>)<br>
[Login](<https://www.youtube.com/embed/tI7ag7i6zXc>)<br>
[Kursbausteine einfügen](<https://www.youtube.com/embed/AJ76e3urdKA>)

[Zum Seitenanfang ^](#creating_course)
