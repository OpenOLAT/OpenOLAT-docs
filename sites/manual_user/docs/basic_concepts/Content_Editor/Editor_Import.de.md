# Importieren [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9290)" }](https://track.frentix.com/issue/OO-9290){:target="_blank"} {: #markdown}

Markdown-Dateien und Word-Dokumente importieren Sie direkt in den Content Editor. So übernehmen Sie Inhalte aus externen Werkzeugen, Textdateien oder KI-Anwendungen, ohne sie von Hand nachzuformatieren. OpenOlat überführt den Inhalt automatisch in Inhaltselemente der Seite, etwa Titel, Text und Tabelle. Den Import bieten der Kursbaustein ["Seite"](../../learningresources/Course_Element_Page.de.md) und die Einträge einer [Mappe](../../area_modules/My_portfolio_binders.de.md) im Portfolio 2.0 an, die Lernressource "Formular" nicht. Ohne Import bauen Sie eine Seite Stück für Stück mit ["Inhalt hinzufügen"](Editor_Add_Content.de.md) auf. Wo Sie den Content Editor öffnen und wer ihn nutzt, beschreibt die Seite [Content Editor](index.de.md).

Markdown ist ein verbreitetes Textformat, das viele Werkzeuge und KI-Anwendungen ausgeben. Überschriften, Listen und Tabellen sind darin als einfache Zeichen festgehalten, deshalb bleibt die Struktur eines Textes beim Import erhalten. Lassen Sie den Inhalt von einer KI-Anwendung schreiben, geben Sie ihr den [Prompt für KI-Anwendungen](#import_ai_prompt) mit.

Klicken Sie zum Import auf den Button "Importieren" am unteren Rand des Content Editors.

![Der türkis markierte Button Importieren am unteren Rand des Content Editors.](../assets/content_editor_import_button_v1_de.png){ class="shadow lightbox" title="Button Importieren im Content Editor" }

Im Dialog "Importieren" wählen Sie zwischen zwei Modi:

![Die Modi Datei hochladen und Text einfügen, eine gewählte Markdown-Datei, markiert die Schalter KI-generiertes Quiz hinzufügen und Bild-Metadaten mit KI generieren](../assets/content_editor_import_dialog_v2_de.png){ class="shadow lightbox" title="Dialog Importieren im Content Editor · 2026.10.20" }

**A) Datei hochladen:** Unterstützt werden:

* Markdown-Dateien (.md, .markdown, .txt)
* ZIP-Archive (Ein ZIP-Archiv muss genau eine Markdown-Datei enthalten und kann zusätzlich die Bilddateien mitliefern, auf die die Markdown-Datei mit einem Pfad innerhalb des Archivs verweist.)
* Word-Dokumente (.docx) [:octicons-tag-16:{ title="Word-Import ab Release 21.0 (OO-9415)" }](https://track.frentix.com/issue/OO-9415){:target="_blank"}.

Wie gross die Datei sein darf, sehen Sie im Dialog unter dem Feld "Datei": Dort steht die "Maximale Dateigrösse für Upload".

**B) Text einfügen:** Sie fügen Markdown-formatierten Text direkt in das Eingabefeld ein, etwa aus der Zwischenablage. Lokale Bildpfade unterstützt dieser Modus nicht: Der Import setzt an ihre Stelle den Alternativtext und meldet sie als Warnung.

Darunter stehen, je nach Konfiguration des KI-Moduls in der System-Administration, die Schalter "KI-generiertes Quiz hinzufügen" und "Bild-Metadaten mit KI generieren". Was sie bewirken, beschreiben die Abschnitte [KI-Fragen beim Import erzeugen](#import_ai_quiz) und [Bilder beim Import](#import_images).

!!! info "Word-Dokumente importieren"
    OpenOlat wandelt Word-Dokumente beim Import automatisch in Markdown um. Danach durchlaufen sie dieselbe Verarbeitung wie Markdown-Dateien. Formatierungen wie hochgestellter, tiefgestellter, unterstrichener und hervorgehobener Text bleiben dabei ebenso erhalten wie Tabellen und eingebettete Bilder. Beim Hochladen einer .docx-Datei weist OpenOlat darauf hin, dass nicht alle Word-Funktionen übernommen werden und die Umwandlung von Bildern möglicherweise nicht vollständig gelingt. Prüfen Sie die importierten Inhalte deshalb sorgfältig.

## Umwandlung der Elemente {: #import_conversion}

Beim Import wandelt OpenOlat die Markdown-Elemente so in Inhaltselemente des Content Editors um:

| Markdown-Element | Inhaltselement im Content Editor |
|------------------|-------------------------|
| Überschrift (Ebene 1 bis 6, `#` bis `######`) | [Titel](Editor_Add_Content.de.md#title) in der entsprechenden Grösse (H1 bis H6), als reiner Text ohne Formatierungen und Links |
| Absatz | [Text](Editor_Add_Content.de.md#text) |
| Trennlinie (`---`) | [Separator](Editor_Add_Content.de.md#separator) |
| Codeblock | [Code-Beispiel](Editor_Add_Content.de.md#code) (mit erkannter Programmiersprache) |
| Blockzitat `>` | Text mit [Hinweis-Box](Editor_Layout.de.md#alert_box) ohne Icon |
| Admonition (Kasten für Hinweise), z.B. `> [!WARNING]` von GitHub oder `!!! info "Titel"` von MkDocs | Text mit Hinweis-Box des passenden Typs |
| Liste (Aufzählung oder nummeriert) | Text mit Liste |
| Tabelle | [Tabelle](Editor_Add_Content.de.md#table) mit reinem Text in den Zellen: Fett, Kursiv und Links gehen verloren, von einem Bild bleibt der Alternativtext |
| Tabelle, deren erste Zeile oder erste Spalte ganz fett ist | Tabelle mit "Kopfzeile" oder "Kopfspalte" |
| Bild, das allein in einem eigenen Absatz steht | [Bild](Editor_Add_Content.de.md#image) (Ablage im [Media Center](Editor_Add_Content.de.md#media_center)) |
| Bildbreite in Pixeln direkt nach dem Bild, z.B. `{width=300}` | Bild in einer Grössenstufe statt in exakten Pixeln, siehe [Bilder beim Import](#import_images) |
| Formel zwischen zwei Zeilen, auf denen nur `$$` steht | [Mathematische Formel](Editor_Add_Content.de.md#formula) |
| Formel mit einfachem `$` im Fliesstext | Text, die Formel erscheint als Rohtext |
| Inline-Formatierung `<sup>`, `<sub>`, `<u>`, `<mark>` oder `==Text==` | Text mit erhaltener Formatierung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9400)" }](https://track.frentix.com/issue/OO-9400){:target="_blank"} |
| Block mit Angaben zur Datei (YAML-Metadaten) ganz am Anfang, zwischen zwei Zeilen `---` | Wird erkannt und entfernt, die Seite beginnt direkt mit dem Inhalt [:octicons-tag-16:{ title="ab Release 21.0 (OO-9402)" }](https://track.frentix.com/issue/OO-9402){:target="_blank"} |

Die Titelgrösse steuert zugleich, welche importierten Titel das Element ["Inhaltsverzeichnis"](Editor_Add_Content.de.md#table_of_contents) als Sprungmarken verlinkt: standardmässig H1 bis H4.

!!! note "Markdown-Erweiterungen"
    Der Import übernimmt auch durchgestrichenen Text (`~~Text~~`) und Listen zum Abhaken (`- [ ]`). Bei Fussnoten (`[^1]`) geht der Fussnotentext beim Import ohne Warnung verloren, nur die Markierung `[^1]` bleibt stehen. Schreiben Sie den Inhalt vor dem Import in den Text und löschen Sie die Markierung.

    **Admonitions** erhalten in OpenOlat eine Hinweis-Box mit passendem Icon. Die gebräuchlichen Typen sind NOTE, TIP, IMPORTANT, WARNING, CAUTION, INFO, SUCCESS und ERROR. Weitere Typen wie ABSTRACT, HINT, QUESTION oder DANGER erkennt der Import ebenfalls, in der Schreibweise von GitHub und von MkDocs. Den Titel der Box bestimmen Sie so:

    * Ohne Titelangabe erscheint die Standardbezeichnung des Typs.
    * Eigener Titel: `> [!TIP|Titel]` (GitHub) oder `!!! tip "Titel"` (MkDocs)
    * Box ohne Titelzeile: `> [!TIP|]` (GitHub) oder `!!! tip ""` (MkDocs)

    **HTML** im Fliesstext wirkt nur mit den Tags `<u>`, `<sup>`, `<sub>` und `<mark>`, andere Tags erscheinen als Text. Ganze HTML-Blöcke, die etwa mit `<div>` oder `<table>` beginnen, lässt der Import aus Sicherheitsgründen weg und meldet sie als Warnung.

## Prompt für KI-Anwendungen {: #import_ai_prompt}

Mit diesem Prompt schreibt eine KI-Anwendung ihr Ergebnis in dem Markdown, das der Import kennt. So kommen Titel, Tabellen, Formeln, Hinweis-Boxen und Bilder als Inhaltselemente auf Ihrer Seite an. Kopieren Sie den Prompt mit dem Symbol oben rechts im Block und fügen Sie ihn am Ende Ihrer eigenen Anfrage an die KI ein.

``` { .text .oo-wrap }
Format your result as one Markdown file that I will import into the content editor of OpenOlat. The importer reads CommonMark with a few extensions and turns each Markdown block into its own content element, so use only the syntax described here and nothing else. Headings from # to ###### become title elements of the same level; write them as plain text, because bold, italics or links inside a heading are dropped. Normal paragraphs become text elements, and consecutive paragraphs are combined into one text element. Inside text you can use **bold**, *italic*, ~~strikethrough~~, ==highlight==, `inline code`, links written as [text](https://...) (only http, https and mailto links are kept), bare URLs (they become links automatically), and hard line breaks. Do not use footnotes ([^1]), because their text is lost during the import; put the note into the running text instead. The only HTML allowed is the inline tags <u>, <sup>, <sub> and <mark>; HTML blocks are removed completely and any other inline tag appears as literal text, so do not use HTML for anything else. Bullet lists, numbered lists, nested lists and task lists (- [ ] and - [x]) are supported and each list becomes a text element. A line containing only --- becomes a spacer element, but do not start the file with ---, because a block at the very top between two --- lines is read as YAML front matter and ignored. Tables use GitHub syntax with a header row and a |---| separator row. Table cells hold plain text only, and any formatting, links or images inside a cell are lost. To mark the first row as a header row, make every non-empty cell of that row bold; to mark the first column as a header column, make every non-empty cell of that column bold. Code goes into fenced code blocks with three backticks and a language name, which become code elements with syntax highlighting; recognised names are bash, sh, shell, c, cpp, csharp, css, go, java, javascript, json, kotlin, lua, markdown, objectivec, perl, php, python, r, ruby, rust, scss, sql, swift, typescript, vbnet, wasm, xml, html, yaml and text, and any other name falls back to automatic detection. Use code blocks only for real code, such as program code, commands or configuration files, and never as a frame for normal text; for notes, hints, summaries or other highlighted text use a callout box as described below. Mermaid or other diagram code is shown as code, not drawn, so deliver diagrams as images instead. Mathematical formulas are written in LaTeX as display blocks, with $$ alone on the line before and $$ alone on the line after; each block becomes a formula element. Inline math with single $ signs is not supported and stays visible as raw text, so put every formula in its own $$ block. Callout boxes are blockquotes whose first line is a type marker, for example "> [!WARNING]" followed by "> " lines of content. The available types are NOTE, TIP, IMPORTANT, WARNING, CAUTION, ERROR, INFO and SUCCESS. Each box gets an icon and a default title in the user's language. You can set your own title with "> [!TIP|Your title]" or remove the title with "> [!TIP|]". The MkDocs form also works: a line like !!! warning "Your title" followed by content lines indented by four spaces. A blockquote without a type marker becomes a neutral note box without an icon. Inside a box, use text formatting and lists, but no images. Each image must stand alone in its own paragraph, with an empty line before and after it, written as ![alternative text](source "optional title"). Only then is the image imported into the media center as an image element. An image inside a sentence, a list, a table or a callout box is not imported. Always write a meaningful alternative text, because it becomes the alternative text of the image in OpenOlat; the optional title becomes the media title. Supported formats are PNG, JPEG, GIF and SVG, up to 50 MB per image. SVG is a good choice for diagrams, charts and schematic drawings that you create yourself. You can set the display size by adding a width in pixels directly after the image, for example ![Diagram](images/flow.svg){width=300}. A width up to about 210 px becomes small, up to about 330 px medium, up to about 485 px large, and anything wider fills the full column; without a width the image keeps the default size. There are three ways to give the image source. First, an absolute https URL; OpenOlat downloads the image, but the administrator can restrict which domains are allowed. Second, a base64 data URI such as data:image/png;base64,... or data:image/svg+xml;base64,..., which keeps everything inside the one Markdown file. Third, a relative path such as images/flow.svg. Relative paths only work when the Markdown file and the image files are uploaded together as one ZIP archive that contains exactly one .md file, with the paths relative to that .md file and never pointing outside the archive with ../. Relative paths do not work when the Markdown is pasted as text or uploaded as a single .md file. All imported elements are placed in a single-column layout, so do not try to build columns, tabs, collapsible sections, embedded videos, iframes or other layouts; those can be added later in the editor. Return the complete Markdown as raw text in one code block. If you use relative image paths, also deliver each image file with its exact path, so that I can pack the .md file and the images into one ZIP archive.
```

Die Antwortsprache der KI folgt Ihrer Anfrage, nicht dem englischen Prompt. Nennen Sie die gewünschte Sprache am besten in der Anfrage.

Kopieren Sie den Inhalt des Codeblocks aus der Antwort der KI und fügen Sie ihn im Dialog "Importieren" im Modus "Text einfügen" ein.

Liefert die KI Bilder als eigene Dateien mit relativen Pfaden wie `images/ablauf.svg`, speichern Sie den Inhalt des Codeblocks als Datei mit der Endung `.md`. Packen Sie diese Datei und die Bilder mit denselben Ordnern in ein ZIP-Archiv und laden Sie es im Modus "Datei hochladen" hoch.

## Bilder beim Import {: #import_images}

Setzen Sie jedes Bild in einen eigenen Absatz, mit einer Leerzeile davor und danach. Nur dann wird es zum Inhaltselement "Bild" und liegt nach dem Import im [Media Center](Editor_Add_Content.de.md#media_center). Ein Bild im Fliesstext, in einer Liste, einer Tabelle oder einer Hinweis-Box landet nicht im Media Center. Importieren Sie dasselbe Bild mehrmals, liegt es trotzdem nur einmal im Media Center.

Unterstützt werden die Bildformate PNG, JPEG, GIF und SVG, je Bild bis 50 MB. Der Import übernimmt Bilder aus drei Quellen:

* **Absolute URL**, z.B. `https://www.example.com/ablauf.png`: OpenOlat lädt das Bild beim Import herunter. Die Administration kann dafür einzelne Domänen freigeben, siehe [Segment "Medien-Server"](../../../manual_admin/administration/Login_Security.de.md#tab_mediaserver). Ein Bild einer anderen Domäne meldet der Import dann als Warnung. Nehmen Sie es stattdessen als Datei in ein ZIP-Archiv.
* **Relativer Pfad**, z.B. `images/ablauf.svg`: Laden Sie die Markdown-Datei und die Bilder zusammen als ZIP-Archiv hoch. Die Bilder liegen darin im selben Ordner wie die Markdown-Datei oder in einem Unterordner. Laden Sie die Markdown-Datei allein hoch, meldet der Import "Bild nicht gefunden" und setzt den Alternativtext an die Stelle des Bildes.
* **Data-URI**, z.B. `data:image/svg+xml;base64,…`: Das Bild steht als Zeichenfolge direkt im Markdown und kommt so auch im Modus "Text einfügen" mit. Die Zeichenfolge muss Base64-kodiert sein, auch bei SVG. Sie zählt zur Höchstlänge des eingefügten Textes (Standard: 60000 Zeichen). Das reicht für ein Bild von knapp 45 KB. Grössere Bilder nehmen Sie als Datei in ein ZIP-Archiv.

Den Alternativtext eines neu abgelegten Bildes übernimmt OpenOlat als Alternativtext ins Media Center, den optionalen Titel in Anführungszeichen als Titel des Mediums: `![Alternativtext](https://www.example.com/ablauf.png "Titel")`.

Mit einer Breite in Pixeln direkt nach dem Bild, z.B. `![Alternativtext](https://www.example.com/ablauf.png){width=300}`, wählen Sie die "Bildgrösse" auf der Seite:

| Breite im Markdown | Bildgrösse |
|------------------|-------------------------|
| bis ca. 210 px | "Klein" |
| bis ca. 330 px | "Mittel" |
| bis ca. 485 px | "Gross" |
| darüber | "Ganze Breite ausfüllen" |

Massgebend ist allein die Breite, eine Höhe (`height`) ignoriert der Import.

Mit dem Schalter "Bild-Metadaten mit KI generieren" im Dialog "Importieren" erzeugt OpenOlat für die importierten Bilder Titel, Beschreibung, Alternativtext und Tags im Hintergrund mit KI [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9356)" }](https://track.frentix.com/issue/OO-9356){:target="_blank"}. Diese Angaben ersetzen den Alternativtext und den Titel aus dem Markdown. OpenOlat überträgt dafür eine verkleinerte Version jedes Bildes an den KI-Dienst. Möchten Sie das nicht, schalten Sie den Schalter vor dem Import aus. Der Schalter erscheint, wenn in der System-Administration im [KI-Modul](../../../manual_admin/administration/External_Tools_AI.de.md) die KI-Funktion "Bildbeschreibungs-Generator" eingeschaltet ist: `Administration > Externe Werkzeuge > KI-Modul > Segment "KI-Funktionen"`.

Beim Öffnen des Dialogs entspricht der Schalter Ihrer Wahl im [Segment "KI-Einstellungen"](../../personal_menu/Settings.de.md#tab_ai_settings). Haben Sie dort nichts gewählt, gilt die Vorgabe der Administration. Eine Umstellung im Dialog gilt nur für diesen Import.<br>
[Details zu Metadaten mit KI >](../Media_Center_Items.de.md#metadata_ai)


## Import an einer bestimmten Position {: #import_position}

Der Button "Importieren" steht zusätzlich im Dialog "Inhalt hinzufügen" zur Verfügung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9423)" }](https://track.frentix.com/issue/OO-9423){:target="_blank"}. Über diesen Dialog fügt der Import den Inhalt genau dort ein, wo Sie gerade arbeiten: im jeweiligen Bereich des Layouts oder vor oder nach dem Inhaltselement, über das Sie den Dialog geöffnet haben. Über den Button am unteren Rand des Content Editors landen die Inhalte am Seitenende.

![Der markierte Button Importieren im Dialog Inhalt hinzufügen.](../assets/content_editor_import_add_content_v1_de.png){ class="shadow lightbox" title="Dialog Inhalt hinzufügen" }


## KI-Fragen beim Import erzeugen [:octicons-tag-16:{ title="ab Release 21.0 (OO-9497)" }](https://track.frentix.com/issue/OO-9497){:target="_blank"} {: #import_ai_quiz}

Ist in der System-Administration im [KI-Modul](../../../manual_admin/administration/External_Tools_AI.de.md) die KI-Funktion "Essay-Fragen-Generator" konfiguriert, steht im Dialog "Importieren" zusätzlich der Schalter "KI-generiertes Quiz hinzufügen". Beim Öffnen des Dialogs ist er eingeschaltet. Die KI erzeugt die Fragen dann aus dem importierten Text, dem Lerntext: dem Text, den Ihre Lernenden durcharbeiten. OpenOlat fügt die Fragen als [Quiz-Element](Editor_Quiz.de.md#quiz) direkt nach dem importierten Inhalt ein. Möchten Sie keine Fragen erzeugen lassen, schalten Sie den Schalter vor dem Import aus. Über die Felder "MC-Fragen" (Multiple-Choice-Fragen) und "Essay-Frage mit KI-Korrektur" (Freitextfragen) legen Sie fest, wie viele Fragen je Typ erzeugt werden: vorgegeben sind je zwei, möglich sind bis zu fünf pro Typ. Eines der beiden Felder darf auf 0 stehen, beide auf 0 nimmt der Dialog nicht an. Die Multiple-Choice-Fragen entstehen nur, wenn zusätzlich die KI-Funktion "MC-Fragen-Generator" konfiguriert ist. Für den Schalter genügt der "Essay-Fragen-Generator". Damit Lernende zu den Freitextfragen ein KI-Feedback erhalten, braucht es zusätzlich die KI-Funktion "Essay-Bewertung". Alle drei KI-Funktionen liegen unter: `Administration > Externe Werkzeuge > KI-Modul > Segment "KI-Funktionen"`.

Drei weitere Felder steuern, welche Fragen entstehen. Unter "Bloom-Stufen" wählen Sie, welche kognitiven Stufen die Fragen abdecken sollen: "Erinnern", "Verstehen", "Anwenden", "Analysieren", "Bewerten" und "Erschaffen"; vorausgewählt sind "Verstehen" und "Anwenden". Die "Zielschwierigkeit" reicht von "1 - Sehr leicht (Quiz-Modus)", bei der eine kurze Antwort genügt, bis "5 - Sehr schwer", vorausgewählt ist "1 - Sehr leicht (Quiz-Modus)"; mit "Keine Präferenz" wählt OpenOlat die Schwierigkeit je Frage zufällig. Im Feld "Lernziele (optional)" erfassen Sie ein Lernziel pro Zeile, um die Fragen inhaltlich zu fokussieren.

![Schalter KI-generiertes Quiz hinzufügen eingeschaltet, markiert die Felder von MC-Fragen bis Lernziele mit ihren Vorgaben](../assets/content_editor_import_ai_quiz_v2_de.png){ class="shadow lightbox" title="Dialog Importieren mit KI-generiertem Quiz · 2026.10.20" }

Wie lang der importierte Lerntext für die Fragengenerierung sein darf, gibt die System-Administration im [KI-Modul](../../../manual_admin/administration/External_Tools_AI.de.md#ai_function_limits) vor, standardmässig 60000 Zeichen. Jede der beiden KI-Funktionen hat dort ihre eigene Höchstlänge; sind "MC-Fragen-Generator" und "Essay-Fragen-Generator" beide aktiv, gilt die kleinere. Ist der Text länger, nennt der Dialog die erlaubte Zeichenzahl und importiert nichts, bis Sie den Text gekürzt haben. Diese Höchstlänge gilt auch, wenn Sie "KI-generiertes Quiz hinzufügen" ausschalten.

Die Generierung läuft im Hintergrund und kann eine Minute dauern. Bis dahin steht an der Stelle ein Quiz-Element mit dem Titel "Bitte warten, Quiz Fragen werden per KI erzeugt.", danach erscheinen darin die Fragen. Prüfen Sie die erzeugten Fragen anschliessend auf inhaltliche Korrektheit. KI-Fragen erzeugt der Import nur im Kursbaustein "Seite", nicht in den Einträgen einer Mappe im Portfolio 2.0.

[Zum Seitenanfang ^](#markdown)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Seite" >](../../learningresources/Course_Element_Page.de.md)<br>
[Meine Mappen >](../../area_modules/My_portfolio_binders.de.md)<br>
[Inhalt hinzufügen >](Editor_Add_Content.de.md)<br>
[Content Editor >](index.de.md)<br>
[Layout >](Editor_Layout.de.md)<br>
[Sicherheit >](../../../manual_admin/administration/Login_Security.de.md)<br>
[Externe Werkzeuge: KI-Modul >](../../../manual_admin/administration/External_Tools_AI.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../../personal_menu/Settings.de.md)<br>
[Media Center: Informationen und Einstellungen zu Einzelmedien >](../Media_Center_Items.de.md)<br>
[Quiz und KI-Feedback >](Editor_Quiz.de.md)

**Weiterführend**<br>
[Media Center: Konzept >](../Media_Center_Concept/index.de.md)

[Zum Seitenanfang ^](#markdown)
