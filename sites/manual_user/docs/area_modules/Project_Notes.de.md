# Projekte - Notizen {: #notes}

In jedem Projekt können im Abschnitt "Schnellzugriff" Notizen hinterlegt werden. Sie sind nur innerhalb des Projektes verfügbar. Im Unterschied zu To-dos können Notizen auch heruntergeladen werden.

![Button Notiz erstellen im Schnellzugriff und Schnellzugriff-Button Notizen im Cockpit eines Projekts, beide markiert](assets/Notizen_erstellen.jpg){ class="shadow lightbox" title="Cockpit eines Projekts" }

## Notizen erstellen

Neben dem Erstellen im Abschnitt "Schnellzugriff" können Notizen auch im Bereich "Notizen" mit Klick auf das Pluszeichen oder direkt im Notizbereich mit Hilfe des Buttons "Notiz erstellen" angelegt werden.

![Button Notiz erstellen rechts oben im Bereich Notizen eines Projekts, darunter zwei Notizen in der Kartenansicht](assets/Projekte_Notizen_erstellen.jpg){ class="shadow lightbox" title="Bereich Notizen eines Projekts" }


## Liste der Notizen anzeigen

Alle Notizen eines Projekts finden Sie im Bereich "Notizen". Sie öffnen ihn auf drei Wegen:

a) `Projekte > Segment "Meine Projekte" > Projekt wählen > Schnellzugriff-Button "Notizen"`<br>
oder<br>
b) `Projekte > Segment "Meine Projekte" > Projekt wählen > Titel des Abschnitts "Notizen"`<br>
oder<br>
c) `Projekte > Segment "Meine Projekte" > Projekt wählen > Abschnitt "Notizen" > "Alle Notizen anzeigen"`

Zuerst sehen Sie die Notizen als Karten. Die Darstellung wechseln Sie mit den beiden Buttons rechts oben. Der Button für die Karten heisst "Listenansicht", der Button für die Tabelle "Tabellenansicht". Die Namen erscheinen, wenn Sie mit der Maus auf die Buttons zeigen.

![Markierte Umschalt-Buttons für Karten und Tabelle, darunter die Notizen als Karten](assets/projekte_notizen_kartenansicht_v1_de.png){ class="shadow lightbox" title="Notizen als Karten im Bereich Notizen" }

Auf der Karte lesen Sie den Anfang des Notiztexts als einfachen Text, ohne Markdown-Zeichen wie `**` für fetten Text. Auch eine [Tabelle](#tables) erscheint auf der Karte als Text: Jede Tabellenzeile steht auf einer eigenen Zeile, die Zellen sind durch einen Mittelpunkt (·) getrennt. Die Tabelle selbst sehen Sie, sobald Sie die Notiz öffnen.

In der Tabellenansicht finden Sie im 3-Punkte-Menü ("Weitere Aktionen") am Ende jeder Zeile weitere Optionen. Auf einer Karte steht dasselbe Menü rechts oben.

![3-Punkte-Menü einer Notiz mit den Einträgen Notiz bearbeiten, In neuem Fenster öffnen, Herunterladen und Löschen](assets/projekte_notizen_liste_v1_de.png){ class="shadow lightbox" title="Tabellenansicht im Bereich Notizen" }

## Schnellzugriff auf Notizen

Im Abschnitt Schnellzugriff werden die zuletzt verwendeten **Dateien** und **Notizen** angezeigt (max. 6, erstellt, geändert, angesehen, heruntergeladen). Sie können direkt durch Anklicken vom Ersteller oder Mitgliedern geöffnet und weiterbearbeitet werden.

![Markierter Abschnitt Schnellzugriff im Cockpit mit einer Notiz und zwei Dateien mit Änderungsdatum](assets/Notizen_Schnellzugriff.jpg){ class="shadow lightbox" title="Schnellzugriff im Cockpit" }

## Notizen bearbeiten

Titel und Text einer Notiz ändern Sie im Bearbeitungsmodus. Sponsor:innen und der Lenkungsausschuss lesen Notizen, alle anderen [Rollen im Projekt](Project_Member_Management.de.md#roles) können sie auch bearbeiten.

Im Bereich "Notizen" haben Sie zwei Wege:

a) Klicken Sie auf den Titel der Notiz. Sie öffnet sich in der Leseansicht. Schalten Sie danach den Bearbeitungsmodus ein.<br>
b) Wählen Sie im 3-Punkte-Menü der Notiz "Notiz bearbeiten". Die Notiz öffnet sich direkt zum Bearbeiten, auch wenn der Schalter "Bearbeitungsmodus" noch "AUS" zeigt.

![Weg a) über den Titel der Notiz, Weg b) über den Eintrag Notiz bearbeiten im 3-Punkte-Menü](assets/projekte_notizen_bearbeiten_v1_de.png){ class="shadow lightbox" title="Tabellenansicht im Bereich Notizen, Menü geöffnet" }

Im Cockpit öffnet sich die Notiz immer in der Leseansicht: im Schnellzugriff mit Klick auf den Titel und im Abschnitt "Notizen" auch dann, wenn Sie im 3-Punkte-Menü "Notiz bearbeiten" wählen. Schalten Sie danach rechts oben den Schalter "Bearbeitungsmodus" ein.

![Eingeschalteter Bearbeitungsmodus, daneben der Hinweis, dass Änderungen automatisch gespeichert werden](assets/Notizen_Bearbeitungsmodus.jpg){ class="shadow lightbox" title="Kopfzeile einer geöffneten Notiz" }

!!! info "Wichtig"

    Notizen werden automatisch gespeichert.

Den Text gestalten Sie mit Markdown: Sie tippen einfache Zeichen, und OpenOlat macht daraus Überschriften, Listen oder fetten Text. Es gelten die Regeln von CommonMark, einer verbreiteten Beschreibung von Markdown. Die [Übersicht von CommonMark](https://commonmark.org/help/){:target="_blank"} (englisch) zeigt alle Zeichen auf einer Seite. Überschriften im Text erscheinen in der Leseansicht eine Stufe kleiner als beim Bearbeiten.

Dazu kommen drei Erweiterungen aus GitHub Flavored Markdown (GFM), der Markdown-Variante der Plattform GitHub:

- **Durchgestrichener Text**: Setzen Sie je zwei Tilden vor und nach den Text, zum Beispiel `~~Text~~`.
- **Aufgabenlisten**: Beginnen Sie die Zeile mit `- [ ]`, zum Beispiel `- [ ] Aufgabe`, für Erledigtes mit `- [x]`. In der Notiz erscheinen alle Aufgaben als gewöhnliche Aufzählungspunkte, ohne Kästchen zum Abhaken. Was offen und was erledigt ist, sehen Sie erst in der [heruntergeladenen Datei](#download). Möchten Sie Aufgaben in OpenOlat abhaken, erstellen Sie [To-dos](Project_Todos.de.md).
- **Tabellen**: Wie Sie eine Tabelle anlegen, steht unter [Tabellen in Notizen](#tables).

Die Leseansicht zeigt Tabellen, durchgestrichenen Text und Aufgabenlisten gleich wie der Bearbeitungsmodus.

### Tabellen in Notizen [:octicons-tag-16:{ title="ab Release 21.2 (OO-9909)" }](https://track.frentix.com/issue/OO-9909){:target="_blank"} {: #tables}

Mit einer Tabelle halten Sie in einer Notiz zum Beispiel Termine und Zuständigkeiten fest oder stellen Varianten einander gegenüber. Die Tabelle hat einen Rahmen und eine graue Kopfzeile. Ist sie breiter als die Notiz, erhält sie eine eigene horizontale Bildlaufleiste und bleibt so auch auf dem Smartphone lesbar.

![Tabelle mit Terminen, Daten und Zuständigkeiten in einer Notiz, so sieht das Projektteam auf einen Blick, wer was bis wann erledigt](assets/project_notes_table_v1_de.png){ class="shadow lightbox" title="Leseansicht einer Notiz · 2026.12.22" }

Schalten Sie zuerst den Bearbeitungsmodus ein. Danach haben Sie zwei Möglichkeiten:

- **Neue Tabelle erstellen**: Tippen Sie auf einer leeren Zeile `|3x2|` und danach ein Leerzeichen. Die erste Zahl steht für die Spalten, die zweite für die Zeilen samt Kopfzeile. `|3x2|` ergibt also drei Spalten, eine Kopfzeile und eine Zeile für Ihre Inhalte.
- **Vorhandene Tabelle übernehmen**: Kopieren Sie die Tabelle in einer Webseite oder in einer Tabellenkalkulation wie Excel und fügen Sie sie in die Notiz ein.

Eine Tabelle in Markdown-Schreibweise, also Zeilen wie `| Termin | Zuständig |` und `| --- | --- |`, fügt OpenOlat als Text ein. Erstellen Sie in diesem Fall mit `|3x2|` eine neue Tabelle und übertragen Sie die Inhalte.

In der Tabelle bringt Sie die <kbd>Tab</kbd>-Taste zur nächsten Zelle und <kbd>Umschalt</kbd>+<kbd>Tab</kbd> zur vorherigen. Mit <kbd>Enter</kbd> verlassen Sie die Tabelle und schreiben darunter weiter.

Zeilen und Spalten ändern Sie am Computer mit Tastenkürzeln. Sie ersetzen die Schaltflächen, die Sie aus einer Textverarbeitung kennen. Setzen Sie den Cursor in die Tabelle und drücken Sie:

| Aktion | Windows und Linux | Mac |
| ------ | ----------------- | --- |
| Zeile unterhalb einfügen | <kbd>Ctrl</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil unten</kbd> | <kbd>Cmd</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil unten</kbd> |
| Zeile oberhalb einfügen | <kbd>Ctrl</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil oben</kbd> | <kbd>Cmd</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil oben</kbd> |
| Spalte rechts einfügen | <kbd>Ctrl</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil rechts</kbd> | <kbd>Cmd</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil rechts</kbd> |
| Spalte links einfügen | <kbd>Ctrl</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil links</kbd> | <kbd>Cmd</kbd>+<kbd>Umschalt</kbd>+<kbd>Pfeil links</kbd> |
| Zeile löschen | <kbd>Ctrl</kbd>+<kbd>Umschalt</kbd>+<kbd>Rücktaste</kbd> | <kbd>Cmd</kbd>+<kbd>Umschalt</kbd>+<kbd>Rücktaste</kbd> |
| Spalte löschen | <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Rücktaste</kbd> | <kbd>Cmd</kbd>+<kbd>Alt</kbd> (Option)+<kbd>Rücktaste</kbd> |

!!! note "Hinweis"

    Eine Tabelle besteht immer aus der Kopfzeile und mindestens einer Zeile darunter. Löschen können Sie deshalb alle Zeilen ausser der Kopfzeile und der letzten verbliebenen Zeile darunter. Neue Zeilen stehen immer unter der Kopfzeile. Die Tastenkürzel wirken, solange der Cursor in der Tabelle steht.

## Notizen verlinken

Wenn Sie eine Notiz bearbeiten, können Sie Links zu anderen Objekten dieses Projekts erstellen, indem Sie zu einem bereits bestehenden Objekt verlinken **(Button "Objekt verlinken")**.

**Unterschied "Objekt verlinken" und "Link hinzufügen"**<br>
Oft taucht während dem Erstellen einer Notiz das Bedürfnis auf, noch einen Entscheid, einen Termin oder ein To-do zu erstellen.
Mit dem **Button "Link hinzufügen"** (im Bearbeitungsmodus) können Sie diese Objekte neu erstellen und sie sind dann automatisch schon mit der aktuellen Notiz verlinkt. Der lange Umweg (anderen Objekttyp wählen, Objekt neu erstellen, Rückkehr zur Notiz und erst dann die Verlinkung vornehmen) entfällt dadurch.


![Buttons Objekt verlinken und Link hinzufügen im Abschnitt Links einer Notiz im Bearbeitungsmodus, das aufgeklappte Pulldown Link hinzufügen bietet Termin, To-do, Entscheid, Notiz, Dokument und Datei](assets/Notizen_Link_hinzufuegen.jpg){ class="shadow lightbox" title="Abschnitt Links im Bearbeitungsmodus" }

Verlinkte Objekte können z.B. Entscheide, Termine, To-dos usw. sein:

![Dialog Objekt verlinken mit den To-dos und Entscheiden des Projekts zur Auswahl, ein To-do ist angehakt](assets/projekte_notiz_objektlink2_v1_de.png){ class="shadow lightbox" title="Auswahl der Objekte zum Verlinken" }

Einer Notiz hinzugefügte Links können direkt über die entsprechenden Icons aufgerufen werden.

![Abschnitt Links einer Notiz mit zwei verlinkten Terminen und einem Entscheid, die Symbole zum direkten Öffnen sind markiert](assets/Notizen_Direktlink1.jpg){ class="shadow lightbox" title="Leseansicht einer Notiz mit Links" }


!!! info "Was passiert, wenn ein verlinktes Objekt gelöscht wird?"

    Wird ein verlinktes Objekt gelöscht, werden auch die Links gelöscht, die aus anderen Objekten auf dieses Objekt zeigen.



## Notizen für andere Projektmitglieder

Notizen für andere erstellen Sie in OpenOlat, indem Sie den Notizen im Bearbeitungsmodus Mitglieder zuweisen.

![Aufgeklappter Abschnitt Mitglied einer Notiz im Bearbeitungsmodus mit der Auswahlliste Beteiligte, in der zwei Projektmitglieder angehakt sind](assets/Notizen_Mitglieder.jpg){ class="shadow lightbox" title="Beteiligte im Bearbeitungsmodus zuweisen" }

Durch das Zuordnen von Mitgliedern erscheint eine Notiz bei den betreffenden Mitgliedern z.B. unter "Meine Notizen".


## Notizen herunterladen {: #download}

Die Notizen werden in einem Markdown-Editor erstellt und angezeigt. Sie können dadurch auch als Dateien (.md) heruntergeladen werden und ausserhalb von OpenOlat mit einem Markdown-Editor oder -Viewer genutzt werden. [Tabellen](#tables) stehen in der Datei in der Markdown-Schreibweise von GitHub Flavored Markdown (GFM).

![Eintrag Herunterladen im 3-Punkte-Menü auf der Karte einer Notiz](assets/projekte_notizen_herunterladen_v1_de.png){ class="shadow lightbox" title="Notizen als Karten, Menü geöffnet" }

## Notizen löschen

Gelöscht werden können Notizen jeweils unter dem Icon mit den 3 Punkten.

![Eintrag Löschen im 3-Punkte-Menü am Zeilenende einer Notiz](assets/projekte_notizen_loeschen_v1_de.png){ class="shadow lightbox" title="Tabellenansicht der Notizen" }

![Eintrag Löschen im 3-Punkte-Menü auf der Karte einer Notiz](assets/projekte_notizen_loeschen2_v1_de.png){ class="shadow lightbox" title="Notizen als Karten" }

!!! info "Endgültiges Löschen"

    Um eine spätere Nachvollziehbarkeit zu gewährleisten, werden die Notizen nicht endgültig gelöscht, sondern sind unter "Gelöschte" weiterhin einsehbar. Es steht dort auch keine Option zum endgültigen Löschen zur Verfügung.

    ![Gelöschte Notiz, deren 3-Punkte-Menü nur In neuem Fenster öffnen und Herunterladen anbietet](assets/projekte_notizen_geloeschte_v1_de.png){ class="shadow lightbox" title="Tab Gelöschte im Bereich Notizen" }


## Weiterführende Informationen {: #further_information}

[Projekte: Dateien >](Project_Files.de.md)<br>
[Projekte: Mitgliederverwaltung >](Project_Member_Management.de.md)<br>
[Projekte: Überblick >](Project_Overview/index.de.md)<br>
[CommonMark Syntax-Übersicht >](https://commonmark.org/help/){:target="_blank"}<br>
[GitHub Flavored Markdown (GFM), Spezifikation >](https://github.github.com/gfm/){:target="_blank"}

[Zum Seitenanfang ^](#notes)
