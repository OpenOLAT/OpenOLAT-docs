# Projects - Notes {: #notes}

In each project, notes can be stored in the "Quick start" section. They are only available within the project. Unlike to-dos, notes can also be downloaded.

![Button Create note in the Quick start and Quick start button Notes in the cockpit of a project, both marked](assets/Notizen_erstellen.jpg){ class="shadow lightbox" title="Cockpit of a project" }

## Create notes

In addition to creating notes in the "Quick start" section, notes can also be created in the "Notes" area by clicking on the plus sign or directly in the notes area using the "Create note" button.

![Button Create note at the top right of the Notes area of a project, below it two notes in the card view](assets/Projekte_Notizen_erstellen.jpg){ class="shadow lightbox" title="Notes area of a project" }


## Show list of notes

You find all notes of a project in the "Notes" area. There are three ways to open it:

a) `Projects > Segment "My projects" > Select project > Quick start button "Notes"`<br>
or<br>
b) `Projects > Segment "My projects" > Select project > Title of the section "Notes"`<br>
or<br>
c) `Projects > Segment "My projects" > Select project > Section "Notes" > "Show all notes"`

At first you see the notes as cards. You change the display with the two buttons at the top right. The button for the cards is called "List view", the button for the table "Table view". The names appear when you point to the buttons with the mouse.

![Marked toggle buttons for cards and table, below them the notes as cards](assets/projekte_notizen_kartenansicht_v1_de.png){ class="shadow lightbox" title="Notes as cards in the Notes area" }

On the card you read the beginning of the note as plain text, without Markdown characters such as `**` for bold text. A [table](#tables) also appears on the card as text: each table row is on its own line, and the cells are separated by a middle dot (·). You see the table itself as soon as you open the note.

In the table view, you find more options in the 3-dot menu ("More actions") at the end of each row. On a card, the same menu is at the top right.

![3-dot menu of a note with the entries Edit note, Open in new window, Download and Delete](assets/projekte_notizen_liste_v1_de.png){ class="shadow lightbox" title="Table view in the Notes area" }

## Quick start to notes

The Quick start section displays the most recently used **files** and **notes** (max. 6, created, modified, viewed, downloaded). They can be opened and edited directly by the creator or members by clicking on them.

![Marked section Quick start in the cockpit with one note and two files with modification date](assets/Notizen_Schnellzugriff.jpg){ class="shadow lightbox" title="Quick start in the cockpit" }

## Edit notes

You change the title and text of a note in edit mode. Sponsors and the steering committee read notes, all other [roles in the project](Project_Member_Management.md#roles) can also edit them.

In the "Notes" area you have two ways:

a) Click on the title of the note. It opens in the reading view. Then switch on the edit mode.<br>
b) Select "Edit note" in the 3-dot menu of the note. The note opens directly for editing, even if the "Edit mode" toggle still shows "OFF".

![Way a) via the title of the note, way b) via the entry Edit note in the 3-dot menu](assets/projekte_notizen_bearbeiten_v1_de.png){ class="shadow lightbox" title="Table view in the Notes area, menu open" }

In the cockpit, the note always opens in the reading view: in the Quick start when you click on the title, and in the "Notes" section even if you select "Edit note" in the 3-dot menu. Then switch on the "Edit mode" toggle at the top right.

![Edit mode switched on, next to it the hint that changes are saved automatically](assets/Notizen_Bearbeitungsmodus.jpg){ class="shadow lightbox" title="Header of an opened note" }

!!! info "Important"

    Notes are saved automatically.

You format the text with Markdown: you type simple characters, and OpenOlat turns them into headings, lists or bold text. The rules of CommonMark apply, a widely used description of Markdown. The [CommonMark overview](https://commonmark.org/help/){:target="_blank"} shows all characters on one page. Headings in the text appear one level smaller in the reading view than during editing.

In addition, there are three extensions from GitHub Flavored Markdown (GFM), the Markdown variant of the GitHub platform:

- **Strikethrough text**: Put two tildes before and after the text, for example `~~Text~~`.
- **Task lists**: Start the line with `- [ ]`, for example `- [ ] Task`, and with `- [x]` for completed tasks. In the note, all tasks appear as ordinary bullet points, without boxes to tick. You only see what is open and what is completed in the [downloaded file](#download). If you want to tick off tasks in OpenOlat, create [to-dos](Project_Todos.md).
- **Tables**: How to create a table is described under [Tables in notes](#tables).

The reading view shows tables, strikethrough text and task lists in the same way as the edit mode.

### Tables in notes [:octicons-tag-16:{ title="from Release 21.2 (OO-9909)" }](https://track.frentix.com/issue/OO-9909){:target="_blank"} {: #tables}

With a table in a note, you record dates and responsibilities, for example, or compare variants. The table has a border and a gray header row. If it is wider than the note, it gets its own horizontal scroll bar and thus remains readable on a smartphone as well.

![Table with milestones, dates and responsibilities in a note, so the project team sees at a glance who does what by when](assets/project_notes_table_v1_en.png){ class="shadow lightbox" title="Reading view of a note · 2026.12.22" }

First switch on the edit mode. Then you have two options:

- **Create a new table**: On an empty line, type `|3x2|` followed by a space. The first number stands for the columns, the second for the rows including the header row. `|3x2|` therefore results in three columns, one header row and one row for your content.
- **Use an existing table**: Copy the table in a web page or in a spreadsheet such as Excel and paste it into the note.

OpenOlat inserts a table in Markdown notation, that is lines such as `| Date | Responsible |` and `| --- | --- |`, as text. In this case, create a new table with `|3x2|` and transfer the content.

In the table, the <kbd>Tab</kbd> key takes you to the next cell and <kbd>Shift</kbd>+<kbd>Tab</kbd> to the previous one. With <kbd>Enter</kbd> you leave the table and continue writing below it.

You change rows and columns on the computer with keyboard shortcuts. They replace the buttons you know from a word processor. Place the cursor in the table and press:

| Action | Windows and Linux | Mac |
| ------ | ----------------- | --- |
| Insert row below | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Arrow down</kbd> | <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>Arrow down</kbd> |
| Insert row above | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Arrow up</kbd> | <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>Arrow up</kbd> |
| Insert column on the right | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Arrow right</kbd> | <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>Arrow right</kbd> |
| Insert column on the left | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Arrow left</kbd> | <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>Arrow left</kbd> |
| Delete row | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Backspace</kbd> | <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>Backspace</kbd> |
| Delete column | <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Backspace</kbd> | <kbd>Cmd</kbd>+<kbd>Alt</kbd> (Option)+<kbd>Backspace</kbd> |

!!! note "Note"

    A table always consists of the header row and at least one row below it. You can therefore delete all rows except the header row and the last remaining row below it. New rows are always placed below the header row. The keyboard shortcuts work as long as the cursor is in the table.

## Link notes

When you edit a note, you can create links to other objects of this project by linking to an already existing object **(button "Link object")**.

**Difference between "Link object" and "Add link"**<br>
Often, while creating a note, the need arises to create a decision, an appointment or a to-do.
With the **button "Add link"** (in edit mode) you can create these objects and they are then automatically linked to the current note. The long detour (select a different object type, create a new object, return to the note and only then create the link) is thus eliminated.


![Buttons Link object and Add link in the section Links of a note in edit mode, the expanded pulldown Add link offers appointment, to-do, decision, note, document and file](assets/Notizen_Link_hinzufuegen.jpg){ class="shadow lightbox" title="Section Links in edit mode" }

Linked objects can be decisions, appointments, to-dos etc., for example:

![Dialog Link object with the to-dos and decisions of the project to choose from, one to-do is ticked](assets/projekte_notiz_objektlink2_v1_de.png){ class="shadow lightbox" title="Selection of the objects to link" }

Links added to a note can be opened directly via the corresponding icons.

![Section Links of a note with two linked appointments and one decision, the icons for opening them directly are marked](assets/Notizen_Direktlink1.jpg){ class="shadow lightbox" title="Reading view of a note with links" }


!!! info "What happens if a linked object is deleted?"

    If a linked object is deleted, the links pointing to this object from other objects are also deleted.



## Notes for other project members

You create notes for others in OpenOlat by assigning members to the notes in edit mode.

![Expanded section Member of a note in edit mode with the selection list Involved, in which two project members are ticked](assets/Notizen_Mitglieder.jpg){ class="shadow lightbox" title="Assign members in edit mode" }

By assigning members, a note appears for the members concerned, e.g. under "My notes".


## Download notes {: #download}

The notes are created and displayed in a Markdown editor. This also allows them to be downloaded as files (.md) and used outside OpenOlat with a Markdown editor or viewer. In the file, [tables](#tables) are written in the Markdown notation of GitHub Flavored Markdown (GFM).

![Entry Download in the 3-dot menu on the card of a note](assets/projekte_notizen_herunterladen_v1_de.png){ class="shadow lightbox" title="Notes as cards, menu open" }

## Delete notes

Notes can be deleted under the icon with the 3 dots.

![Entry Delete in the 3-dot menu at the end of the row of a note](assets/projekte_notizen_loeschen_v1_de.png){ class="shadow lightbox" title="Table view of the notes" }

![Entry Delete in the 3-dot menu on the card of a note](assets/projekte_notizen_loeschen2_v1_de.png){ class="shadow lightbox" title="Notes as cards" }

!!! info "Final deletion"

    In order to ensure later traceability, the notes are not permanently deleted, but can still be viewed under "Deleted". There is also no option available there for final deletion.

    ![Deleted note whose 3-dot menu only offers Open in new window and Download](assets/projekte_notizen_geloeschte_v1_de.png){ class="shadow lightbox" title="Tab Deleted in the Notes area" }


## Further information {: #further_information}

[Projects: Files >](Project_Files.md)<br>
[Projects: Member Management >](Project_Member_Management.md)<br>
[Projects: Overview >](Project_Overview/index.md)<br>
[CommonMark syntax overview >](https://commonmark.org/help/){:target="_blank"}<br>
[GitHub Flavored Markdown (GFM), specification >](https://github.github.com/gfm/){:target="_blank"}

[To the top of the page ^](#notes)
