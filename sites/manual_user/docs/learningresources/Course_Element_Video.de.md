# Kursbaustein "Video" {: #course_element_video}

## Steckbrief

Name | Video
---------|----------
Icon | :o_icon_o_icon_video:
Verfügbar seit | Release 10.5 (OO-725)
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Anzeige eines Videos mit den Ergänzungen aus OpenOlat (Quiz, Kommentare, Segmente, Anmerkungen, Kapitel, Startbild, Untertitel)
Bewertbar | nein
Spezialität / Hinweis |

Mit dem Kursbaustein "Video" binden Sie ein Video in Ihren Kurs ein. Das Video erstellen Sie ausserhalb von OpenOlat. In OpenOlat liegt es als Lernressource "Video" vor: als hochgeladene Datei im Format MPEG-4 (.mp4) oder als Verweis auf ein Video im Internet.

Jeder Kursbaustein zeigt genau ein Video. Je nach Konfiguration kommentieren und bewerten Teilnehmende das Video. Bei einem interaktiven Video beantworten sie zum Beispiel Quizfragen.

Wie Sie das Video in der Lernressource mit einem Startbild (Poster), Kapiteln oder Quizfragen ergänzen, beschreibt die Seite [Lernressource: Video](Learning_resource_Video.de.md).

![Teilnehmende spielen das Video direkt im Kurs ab, bewerten es mit Sternen und schreiben einen Kommentar dazu](assets/course_element_video_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Video aus Sicht der Teilnehmenden · 2026.12.24" }

## Neues Video zuordnen [:octicons-tag-16:{ title="ab Release 10.5 (OO-725)" }](https://track.frentix.com/issue/OO-725){:target="_blank"}

Fügen Sie Ihrem Kurs im Kurseditor den Kursbaustein "Video" hinzu. Den Kurseditor öffnen Sie unter:<br>
`Kurs > Administration > Kurseditor`

Solange Sie kein Video ausgewählt haben, zeigt der Tab "Lerninhalt" den Hinweis "Noch kein Video ausgewählt" und bietet drei Wege an:

* **Auswählen**: Sie verbinden den Kursbaustein mit einem Video, das bereits als Lernressource besteht.
* **Import**: Sie laden eine Videodatei hoch. OpenOlat legt daraus eine neue Lernressource "Video" an.
* **Per URL einbinden**: Sie binden ein Video über seine Adresse im Internet ein, zum Beispiel von YouTube. Auch daraus entsteht eine neue Lernressource "Video".

![Tab "Lerninhalt" ohne Video: Unter "Noch kein Video ausgewählt" stehen die Buttons "Auswählen", "Import" und "Per URL einbinden", mit denen Sie dem Kursbaustein ein Video zuordnen](assets/course_element_video_tab_learning_content_v1_de.png){ class="shadow lightbox" title="Kurseditor, Video, Tab Lerninhalt ohne Video · 2026.12.17" }

Mit "Auswählen" öffnet sich der Dialog "Video auswählen". Er zeigt zuerst die Ansicht "Meine Videos" mit allen Videos, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines Videos und dann auf "Auswählen", um das Video dem Kursbaustein zuzuordnen. Welche Videos die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).

Eine Lernressource "Video" legen Sie auch im [Autorenbereich](../area_modules/Authoring/index.de.md) an und wählen sie danach hier aus.

## Hinzugefügtes Video konfigurieren {: #configure_video}

Ist ein Video ausgewählt, zeigt der Tab "Lerninhalt" seinen Titel und die Zahl der "Begriffe" und "Segmente". Segmente sind markierte Abschnitte im Video, Begriffe die Bezeichnungen, die Sie den Segmenten zuordnen. Beide legen Sie im Videoeditor der Lernressource an. Mit "Vorschau" öffnet sich das Fenster "Vorschau Video", in dem Sie das Video abspielen. Mit dem Button "Lernressource bearbeiten" öffnen Sie die Lernressource "Video". Dort öffnen Sie unter `Administration > Videoeditor` den Videoeditor und ergänzen zum Beispiel Segmente oder Quizfragen. Den Button sehen Besitzer:innen des Videos, Lernressourcenverwalter:innen und Administrator:innen.

Mit "Ersetzen" wählen Sie ein anderes Video aus. Über den Pfeil daneben importieren Sie eines mit "Import" oder binden eines mit "Per URL einbinden" ein. Bevor OpenOlat das bisherige Video austauscht, bestätigen Sie den Wechsel im Dialog "Video auswechseln".

Unter "Videoelemente anzeigen" wählen Sie, welche Elemente der Lernressource das Video im Kurs zeigt: "Anmerkungen", "Segmente", "Kommentare" und "Quiz". Mit "Kommentare" sind hier die Kommentare gemeint, die Sie im Videoeditor an einer Stelle des Videos einfügen. Bei einem neuen Kursbaustein sind "Anmerkungen" und "Quiz" ausgewählt.

Im Abschnitt "Optionen" legen Sie fest, wie Teilnehmende das Video nutzen:

* "Video Kommentare" und "Video Bewertung": Teilnehmende kommentieren das Video und bewerten es mit Sternen.
* "Video automatisch wiedergeben": Das Video startet, sobald Teilnehmende den Kursbaustein öffnen.
* "Vorspulen bei erster Betrachtung einschränken": Teilnehmende spulen nur bis zu der Stelle vor, die sie schon angeschaut haben.
* "Videotitel anzeigen": Der Titel der Lernressource erscheint unter dem Video.
* "Beschreibung anzeigen": Unter dem Video erscheint "Nichts", die "Beschreibung aus Infoseite" der Lernressource oder eine "Eigene Beschreibung", die Sie hier eingeben.

Zum Schluss übernehmen Sie Ihre Auswahl mit "Speichern".

![Mit diesen Einstellungen dürfen die Teilnehmenden das Video kommentieren, bewerten und frei vorspulen](assets/course_element_video_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Video, Tab Lerninhalt mit gewähltem Video · 2026.12.24" }

Haben Teilnehmende das Video in einer [Videoaufgabe](Course_Element_Video_Task.de.md) bereits bearbeitet, zeigt der Tab den Hinweis "Die Lernressource wird bereits für die Auswertung verwendet. Die Bearbeitung ist begrenzt." Im Videoeditor bearbeiten Sie die Segmente dann nur noch eingeschränkt.

!!! tip "Tipp"

    In [Lernpfadkursen](Learning_path_course/index.de.md) wählen Sie im Tab "Lernpfad" das Erledigungskriterium "Video bis zum Ende geschaut (95%)". Der Kursbaustein gilt dann als erledigt, sobald Teilnehmende 95 % des Videos angeschaut haben.

## Art der Einbindung im Kurs

Ein Video, das Sie mit dem Kursbaustein "Video" einbinden, ermöglicht im Gegensatz zu einem Video im [Kursbaustein "HTML-Seite"](../basic_concepts/Video_in_HTML_Pages.de.md):

  * die Wiedergabe mit Untertiteln
  * die Wiedergabe in unterschiedlichen Auflösungen (vor allem relevant für Mobilgeräte, oder ohne WLAN-Zugang)
  * Kommentare
  * Bewertungen
  * ein Startbild nach Wunsch
  * Kombination mit bestimmten Erledigungskriterien in [Lernpfadkursen](Learning_path_course/index.de.md)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Lernressource: Video >](Learning_resource_Video.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[Kursbaustein "Videoaufgabe" >](Course_Element_Video_Task.de.md)<br>
[Videos im Kursbaustein "HTML-Seite" >](../basic_concepts/Video_in_HTML_Pages.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Video Collection >](../area_modules/Video_Collection.de.md)

[Zum Seitenanfang ^](#course_element_video)
