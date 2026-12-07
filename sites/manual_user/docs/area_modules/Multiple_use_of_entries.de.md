# Mehrfachverwendung von Einträgen {: #multiple_use_of_entries}

Manche Einträge gehören in mehrere Mappen: der Lebenslauf, die Präsentation der eigenen Hobbys oder eine Mappe für die Betreuenden, in der Lernende ihren Werdegang und die wesentlichen Reflexionen zur Ausbildung zusammentragen und stetig ergänzen. Sie schreiben einen solchen Eintrag einmal und binden ihn in jede Mappe ein, in der er gebraucht wird. Dabei entsteht in jeder Mappe ein eigener Eintrag mit eigenen Metadaten, und alle diese Einträge teilen sich denselben Inhalt.

Um denselben Eintrag in mehrere Mappen einzubinden, gibt es drei Wege:

**a) Neue Mappe aus bestehenden Einträgen erstellen**

Beim Anlegen einer neuen Mappe unter ["Meine Mappen"](../area_modules/My_portfolio_binders.de.md) wählen Sie im Ausklappmenü "Neue Mappe erstellen" die Option "Mappe aus Einträgen erstellen". Ein Assistent fragt zuerst die Metadaten der neuen Mappe ab, etwa den Titel, und zeigt dann die Liste Ihrer Einträge, aus der Sie die gewünschten filtern und auswählen.

![Ausklappmenü Neue Mappe erstellen im Bereich Meine Mappen, die Option Mappe aus Einträgen erstellen gerahmt: Ausgangspunkt für eine Mappe aus bestehenden Einträgen](assets/multiple_use_of_entries_binder_from_entries_v1_de.png){ class="shadow lightbox" title="Bereich Meine Mappen · 2026.12.07" }

**b) Eintrag in eine bestehende Mappe importieren**

Existiert die Mappe schon und sollen dort Einträge aus anderen Mappen oder [Floating Einträge](My_entries.de.md) (Einträge ohne Mappe) hinzukommen, öffnen Sie die Zielmappe und klicken in der Toolbar auf "Eintrag importieren". Im Tab "Einträge" steht der Button "Eintrag importieren" zusätzlich unter jedem Bereich, in dem Sie neue Einträge erstellen dürfen. Der Assistent "Einträge importieren" zeigt alle Ihre Einträge: Sie wählen einen oder mehrere aus und bestimmen den Bereich, in den sie kommen. Der Import legt dort je einen neuen Eintrag an, der seinen Inhalt mit dem ursprünglichen Eintrag teilt und dessen Kategorien und Kompetenzen übernimmt; der ursprüngliche Eintrag bleibt, wo er ist. Wann die Toolbar "Eintrag importieren" zeigt, steht unter [Die Toolbar einer Mappe](My_portfolio_binders.de.md#binder_toolbar).

![Tab Einträge einer Mappe, Eintrag importieren hervorgehoben in der Toolbar und unter dem Bereich: zwei Wege, Einträge aus anderen Mappen in diese Mappe zu holen](assets/multiple_use_of_entries_import_entry_v1_de.png){ class="shadow lightbox" title="Tab Einträge einer Mappe · 2026.12.07" }

**c) Inhalt aus einem anderen Eintrag referenzieren**

Diesen Weg nehmen Sie, wenn Sie schon einen neuen Eintrag angelegt haben, in einer Mappe oder als Floating Eintrag, und sein Inhalt aus einem bestehenden Eintrag kommen soll.

Im Portfolio Editor des neuen Eintrags wählen Sie über den Button "Inhalt referenzieren" einen anderen Eintrag aus. Der neue Eintrag zeigt danach dessen Inhalt, und beide teilen ihn: Was Sie im einen Eintrag ändern, ändert sich auch im anderen. Den Button gibt es nur, solange der Eintrag noch leer ist und sein Inhalt mit keinem anderen Eintrag geteilt ist.

![Leerer Eintrag im Status Entwurf, Button Inhalt referenzieren hervorgehoben: hier übernimmt ein neuer Eintrag den Inhalt eines bestehenden Eintrags](assets/multiple_use_of_entries_link_content_v1_de.png){ class="shadow lightbox" title="Neuer Eintrag im Status Entwurf · 2026.12.07" }

Bei allen drei Wegen zeigt OpenOlat die Liste der Einträge, die Sie referenzieren oder importieren können. Tragen Einträge Kompetenzen oder Kategorien, filtern Sie die Liste danach. Mit der Suche grenzen Sie die Ergebnisse weiter ein. Einträge, deren Inhalt bereits mit anderen Einträgen geteilt ist, tragen in der Spalte "Typ" einen gekrümmten Pfeil.

![Dialog Inhalt referenzieren, die Einträge mit gekrümmtem Pfeil in der Spalte Typ gerahmt: so erkennen Sie Einträge, deren Inhalt schon geteilt ist](assets/multiple_use_of_entries_link_content_dialog_v1_de.png){ class="shadow lightbox" title="Dialog Inhalt referenzieren · 2026.12.07" }

## Merkmale referenzierter Einträge [:octicons-tag-16:{ title="ab Release 15.5 (OO-5184)" }](https://track.frentix.com/issue/OO-5184)

Ob ein Eintrag seinen Inhalt mit anderen teilt, zeigt der Eintrag selbst. Sobald Sie ihn im Portfolio Editor öffnen, meldet OpenOlat "Der Inhalt dieser Seite ist in anderen Seiten referenziert.", und über dem Editor steht "Diese Seite wird an anderen Orten referenziert. Änderungen wirken sich überall aus." Mit "Seite" meinen beide Meldungen den Eintrag. Unter dem Titel sehen Sie als Besitzer:in den Hinweis "Inhalt geteilt mit" und die Zahl der anderen Einträge. Ein Klick auf die Zahl öffnet die Liste dieser Einträge, je mit Mappe und Bereich; von dort wechseln Sie direkt zu einem davon.

![Referenzierter Eintrag, Inhalt geteilt mit unter dem Titel und die Hinweisbox über dem Editor gerahmt: daran erkennen Sie, dass Änderungen auch andere Einträge treffen](assets/multiple_use_of_entries_referenced_entry_v1_de.png){ class="shadow lightbox" title="Referenzierter Eintrag · 2026.12.07" }

!!! warning "Achtung"

    Referenzierte Einträge teilen sich stets *denselben* Inhalt. Ist ein Eintrag in Mappe A und Mappe B eingebunden, erscheint jede Änderung am Inhalt in Mappe A automatisch auch in Mappe B.

Ist einer der referenzierten Einträge abgeschlossen, lässt sich der Inhalt auch in keinem der anderen Einträge mehr bearbeiten. Bei unterschiedlichen Status der Einträge gilt also der restriktivste, in dieser Reihenfolge: "abgeschlossen" vor "In Überarbeitung", "publiziert" und "Entwurf". Der Hinweis unter dem Titel meldet das mit "Mindestens ein Eintrag wurde schon geschlossen."

Die Metadaten eines eigenen Eintrags bearbeiten Sie auch dann noch, wenn sein Inhalt abgeschlossen ist; ausgenommen sind Einträge zu einer Aufgabe in einer Mappe aus einer Vorlage. Den Dialog "Metadaten bearbeiten" öffnen Sie mit dem gleichnamigen Button im Eintrag neben dem Status; er gilt nur für diesen Eintrag, nicht für die ganze Mappe. Dort wählen Sie im Feld "Bearbeitungsmodus", wo die Änderung gilt: mit "Lokal" nur in diesem Eintrag, etwa für einen bestimmten Kontext, mit "Global" in den Einträgen, die Sie im Feld "Zu aktualisierende Einträge" ankreuzen.

![Dialog Metadaten bearbeiten, Bearbeitungsmodus Global und Zu aktualisierende Einträge gerahmt: hier legen Sie fest, welche Einträge die Änderung übernehmen](assets/multiple_use_of_entries_edit_metadata_v1_de.png){ class="shadow lightbox" title="Dialog Metadaten bearbeiten · 2026.12.07" }

## Weiterführende Informationen {: #further_information}

[Meine Mappen >](My_portfolio_binders.de.md)<br>
[Meine Einträge >](My_entries.de.md)<br>
[Der Portfolio Editor >](The_portfolio_editor_17_1.de.md)<br>
[Kompetenzen verschlagworten >](Competences_tags.de.md)

[Zum Seitenanfang ^](#multiple_use_of_entries)
