# Layout [:octicons-tag-16:{ title="ab Release 17.1.0 (OO-6199)" }](https://track.frentix.com/issue/OO-6199){:target="_blank"} {: #content_editor_layout}

Bevor Sie Inhalte auf einer leeren Seite im Content Editor einfügen können, fügen Sie mit "Neues Layout einfügen" ein Layout hinzu. Das Layout dient als Raster: Es teilt die Seite in Bereiche, in die Sie die Inhaltselemente einfügen. Den Button "Neues Layout einfügen" finden Sie im Bearbeitungsmodus am unteren Rand des Content Editors.

Wer den Content Editor nutzt, hängt vom Ort ab: im Kursbaustein "Seite" die Besitzer:innen des Kurses und berechtigte Betreuer:innen, in der Lernressource "Formular" deren Besitzer:innen, im Portfolio 2.0 die Besitzer:innen der Mappe. Was der Content Editor ist, wo Sie ihn öffnen und wie Sie den Bearbeitungsmodus einschalten, beschreibt die Seite [Content Editor](index.de.md#content_editor_use).

Nach einem Klick auf "Neues Layout einfügen" wählen Sie eine Layoutvorlage. Die Vorlagen ordnen die Bereiche unterschiedlich an, etwa "1 Spalte", "2 Spalten" oder "1 Zeile oben, 3 Spalten unten". Für eine Seite mit zwei Spalten wählen Sie "2 Spalten". Sie können auf einer Seite auch mehrere Layouts kombinieren.

Falls nötig, lässt sich das Layout später jederzeit ändern. Klicken Sie dazu auf das Zahnrad-Symbol (Einstellungen bearbeiten) des Layouts. Es öffnet den Inspektor, das Einstellungsfenster des Content Editors. Wählen Sie dort im Tab "Layout" eine andere Vorlage aus.

![Im Tab Layout des Inspektors wählen Sie eine andere Layoutvorlage, die aktuelle Vorlage mit zwei Spalten ist farbig hervorgehoben.](../assets/content_editor_layout_inspector_v1_de.png){ class="shadow lightbox" title="Inspektor eines Layouts im Kursbaustein Seite · 2026.12.07" }

Sind mehrere Layouts vorhanden, können Sie die Reihenfolge der Layouts ändern. Zum Verschieben eines gesamten Layouts verwenden Sie die Pfeile.

![Mit den gerahmten Pfeilen rechts in der Leiste eines Layouts verschieben Sie das ganze Layout samt Inhalt nach oben oder unten.](../assets/content_editor_layout_move_v2_de.png){ class="shadow lightbox" title="Layouts einer Seite im Bearbeitungsmodus · 2026.12.07" }

## Layout löschen [:octicons-tag-16:{ title="ab Release 21.0 (OO-9407)" }](https://track.frentix.com/issue/OO-9407){:target="_blank"} {: #delete_layout}

Über das 3-Punkte-Menü eines Layouts und "Löschen" lässt sich jedes Layout der Seite löschen, auch das erste. Beim Löschen entscheiden Sie, was mit dem Inhalt geschieht: "Alles löschen" entfernt das Layout mitsamt seinem Inhalt, "Nur das Layout löschen und den Inhalt verschieben" verschiebt den Inhalt in das Layout darüber, beim obersten Layout in das Layout darunter. Ist es das einzige Layout der Seite, bietet der Dialog nur "Alles löschen" an und weist darauf hin, dass das Layout und sein gesamter Inhalt gelöscht werden; die Seite erhält anschliessend automatisch wieder ein leeres Standard-Layout. Ist nur noch ein einziges leeres Layout vorhanden, ist die Aktion "Löschen" deaktiviert.

[Zum Seitenanfang ^](#content_editor_layout)

---


## Inhalte im Layout organisieren {: #organize_content}

### Bereiche und Inhaltselemente {: #content_blocks}

Jedes Layout besteht aus Bereichen: Die Vorlage "3 Spalten" hat zum Beispiel drei Bereiche nebeneinander. In jeden Bereich fügen Sie ein oder mehrere Inhaltselemente ein, etwa einen Titel, einen Text und ein Bild. Dieses Handbuch nennt ein Inhaltselement auch Block, zum Beispiel Bild-Block.

### Inhalte in einem Bereich hinzufügen, positionieren und konfigurieren {: #add_content}

Mit "Inhalt hinzufügen" fügen Sie Inhalte und Medien in einen Bereich ein. Der Link erscheint in jedem Bereich eines Layouts, so dass Sie den Inhalt genau dort einfügen, wo er stehen soll.

![Der Link Inhalt hinzufügen in jedem Bereich des Layouts, der Pfeil zeigt auf den rechten Bereich.](../assets/content_editor_add_content_page_v5_de.png){ class="shadow lightbox" title="Bereiche eines Layouts im Content Editor" }

Der Dialog "Inhalt hinzufügen" listet die verfügbaren Inhaltstypen in Gruppen auf, im Kursbaustein "Seite" in den Gruppen "Text", "Medien", "Wissen" sowie "Andere & Design". Im Portfolio 2.0 fehlt die Gruppe "Wissen", der Formulareditor bietet eigene Gruppen ([Lernressource Formular](index.de.md#form)). Im Kursbaustein "Seite" und im Portfolio 2.0 führen am unteren Rand zwei Schaltflächen direkt zum [Media Center](Editor_Add_Content.de.md#media_center) und zum [Import](Editor_Import.de.md#import_position).

Fahren Sie im Bearbeitungsmodus mit der Maus über einen Block, wird dieser hervorgehoben [:octicons-tag-16:{ title="ab Release 20.2.0 (OO-8966)" }](https://track.frentix.com/issue/OO-8966){:target="_blank"}. Das hilft, einzelne Blöcke auseinanderzuhalten, wenn mehrere gleichartige Elemente aufeinander folgen.

Klicken Sie einen Inhalt an, erscheint ein Popup-Fenster, in dem Sie seine Eigenschaften einstellen: der ["Inspektor"](#inspector).

Das Inspektor-Popup lässt sich auch mit dem Zahnrad-Icon des Inhalts ein- und ausblenden.

![Das markierte Zahnrad in der Werkzeugleiste öffnet den markierten Inspektor des Bild-Blocks, in dem Sie über die Tabs Stil, Titel, Anzeige, Media und Layout die Eigenschaften des Bildes einstellen](../assets/content_editor_inspector_v2_de.png){ class="shadow lightbox" title="Inspektor eines Bild-Blocks im Kursbaustein Seite · 2026.11.10" }

**Menüs**

Die Werkzeugleiste eines markierten Blocks umfasst vier Symbole: das Zahnrad für den Inspektor, ein Symbol zum Duplizieren, ein 3-Punkte-Menü und ein Pfeilkreuz ("Inhalt umziehen"). Über das 3-Punkte-Menü fügen Sie weitere Inhaltselemente davor oder danach ein, duplizieren das Element und löschen es. Über das Pfeilkreuz verschieben Sie das markierte Element per Drag & Drop an eine andere Position, in einen anderen Bereich oder in ein anderes Layout.

Ein Block lässt sich mit der Aktion "Duplizieren" kopieren, sowohl als Kurzaktion am Block selbst als auch über das 3-Punkte-Menü [:octicons-tag-16:{ title="ab Release 20.1.0 (OO-7709)" }](https://track.frentix.com/issue/OO-7709){:target="_blank"}.

![Markierte Werkzeugleiste eines Bild-Blocks mit Zahnrad, Duplizieren, 3-Punkte-Menü und Pfeilkreuz, mit denen Sie den Block einstellen, kopieren, ergänzen oder verschieben](../assets/content_editor_content_move_v2_de.png){ class="shadow lightbox" title="Werkzeugleiste eines Inhaltsblocks im Kursbaustein Seite · 2026.11.10" }

[Zum Seitenanfang ^](#content_editor_layout)

---


## Layouts und Inhaltselemente formatieren: der Inspektor [:octicons-tag-16:{ title="ab Release 17.1.0 (OO-6198)" }](https://track.frentix.com/issue/OO-6198){:target="_blank"} {: #inspector}

Der Inspektor ist das Einstellungsfenster des Content Editors. Er öffnet sich, wenn Sie ein Inhaltselement anklicken oder beim Layout auf das Zahnrad-Symbol klicken. Hier legen Sie fest, wie Layouts und Inhaltselemente erscheinen.

### Abstand {: #spacing}

Einheitliche Abstände machen eine Seite übersichtlich. Wie viel Raum ein Inhaltselement um sich lässt, legen Sie in seinem Inspektor im Tab "Layout" unter "Abstand" fest [:octicons-tag-16:{ title="ab Release 18.2.0 (OO-7505)" }](https://track.frentix.com/issue/OO-7505){:target="_blank"}. Zur Wahl stehen:

* Standard (der vorgegebene Abstand)
* Kein Abstand
* S (klein)
* M (mittel)
* L (gross)
* XL (extragross)
* Benutzerdefiniert (Abstand "Oben", "Rechts", "Unten" und "Links" einzeln)

Für ein ganzes Layout im Kursbaustein "Seite" und im Portfolio 2.0 schalten Sie im Inspektor des Layouts im Tab "Stil" die Option "Zeige Abstände zwischen Inhaltsblöcken" ein. Die Inhaltselemente dieses Layouts erhalten damit Abstände zueinander.


=== "S (kleiner Abstand)"

    ![Bild, Text und Formularelemente stehen dicht beieinander. Beispielseite mit dem Abstand S.](../assets/content_editor_layout_spacing_small.jpg){ class="shadow lightbox" title="kleiner Abstand" }

=== "M (mittlerer Abstand)"

    ![Sichtbarer Abstand zwischen Bild, Text und Formularelementen. Dieselbe Beispielseite mit dem Abstand M.](../assets/content_editor_layout_spacing_medium.jpg){ class="shadow lightbox" title="mittlerer Abstand" }


=== "XL (extra-grosser Abstand)"

    ![Bild, Text und Formularelemente sind weit abgesetzt. Dieselbe Beispielseite mit dem Abstand XL.](../assets/content_editor_layout_spacing_extra-large.jpg){ class="shadow lightbox" title="extra-grosser Abstand" }



### Hintergrund {: #background}

Im Kursbaustein "Seite" und im Portfolio 2.0 legen Sie im Inspektor eines Layouts im Tab "Stil" unter "Hintergrund" den Hintergrund des Layouts fest [:octicons-tag-16:{ title="ab Release 18.2.5 (OO-7641)" }](https://track.frentix.com/issue/OO-7641){:target="_blank"}. Neben "Kein Hintergrund" steht eine vordefinierte Farbliste zur Auswahl, mit der sich einzelne Layouts farblich voneinander abheben lassen.


### Hinweis-Box {: #alert_box}

Layouts und verschiedene Inhaltselemente, etwa Text, Bild, Code-Beispiel oder Inhaltsverzeichnis, können als formatierte Hinweis-Box dargestellt werden [:octicons-tag-16:{ title="ab Release 18.2.3 (OO-7138)" }](https://track.frentix.com/issue/OO-7138){:target="_blank"}. Sie schalten sie im Inspektor im Tab "Stil" mit dem Schalter "Hinweis-Box" ein. Bei Auswahl eines vordefinierten Hinweis-Typs hebt die Box Informationen mit der passenden Farbe und dem passenden Icon hervor. Zur Auswahl stehen die Typen "Notiz", "Information", "Tipp", "Wichtig", "Warnung", "Fehler" und "Erfolg". Mit dem Typ "Benutzerdefiniert" gestalten Sie Farbe und Icon der Box selbst. Im Feld "Titel" geben Sie der Box eine Überschrift, "Mit Icon" blendet das Icon ein, und "Einklappbar" macht die Box einklappbar.

![Im Tab Stil schalten Sie die Hinweis-Box ein und legen Typ, Titel, Icon und Einklappbarkeit fest, hier eine Box vom Typ Tipp.](../assets/content_editor_box_inspector_v2_de.png){ class="shadow lightbox" title="Tab Stil im Inspektor eines Layouts · 2026.12.07" }

Beispiel:

![Zwei fertige Hinweis-Boxen mit Icon, Titel und farbigem Rahmen im Text einer Seite.](../assets/content_editor_box_v1_de.png){ class="shadow lightbox" title="Hinweis-Boxen auf einer Seite" }

[Zum Seitenanfang ^](#content_editor_layout)

---

## Anker [:octicons-tag-16:{ title="ab Release 21.0 (OO-9411)" }](https://track.frentix.com/issue/OO-9411){:target="_blank"} {: #anchors}

Um Lesende direkt zu einem Abschnitt springen zu lassen, beginnen Sie den Abschnitt mit einem Element "Titel" aus der Gruppe "Text" im Dialog "Inhalt hinzufügen". OpenOlat versieht jedes Titel-Element automatisch mit einem Anker, also einem Sprungziel. Andere Inhaltstypen erhalten keinen Anker.

Die Anker setzt OpenOlat selbst, sie erscheinen nicht auf der Seite und lassen sich nicht einzeln kopieren. Genutzt werden sie vom Element ["Inhaltsverzeichnis"](Editor_Add_Content.de.md#table_of_contents), das die Titel der Seite auflistet und über diese Anker als Sprungmarken verlinkt. Je mehr Titel-Elemente eine Seite gliedern, desto brauchbarer wird das Inhaltsverzeichnis.<br>
[Zum Inhaltsverzeichnis >](Editor_Add_Content.de.md#table_of_contents)

[Zum Seitenanfang ^](#content_editor_layout)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Content Editor >](index.de.md)<br>
[Inhalt hinzufügen >](Editor_Add_Content.de.md)<br>
[Importieren >](Editor_Import.de.md)

**Weiterführend**<br>
[Quiz und KI-Feedback >](Editor_Quiz.de.md)<br>
[Barrierefreiheit: Grundsätze >](../Accessibility_Principals.de.md)

[Zum Seitenanfang ^](#content_editor_layout)
