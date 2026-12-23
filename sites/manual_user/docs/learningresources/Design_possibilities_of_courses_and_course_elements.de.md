# Gestalterische Möglichkeiten von Kursen und Kursbausteinen

:octicons-device-camera-video-24: **Video-Einführung**: [Kursbausteine konfigurieren](<https://www.youtube.com/embed/SAkzzoOQEoQ>){:target="_blank"}

Die Darstellung eines Kurses und der eingebauten Kursbausteine kann von den Kursbesitzer:innen konfiguriert werden. Die Basis-Einstellungen hierfür werden in der Kurs-Administration im Tab "Layout" definiert. Weitere Details und Anpassungen können im Kurseditor bei den jeweiligen Kursbausteinen vor allem in den Tabs "Titel und Beschreibung" sowie "Layout" vorgenommen werden.

## Layout Einstellungen in der Kurs-Administration

### Tab "Layout" 

Im Tab "Layout" der Kurseinstellungen bestimmen Sie, wie der Kurs aussieht und wie sich Teilnehmende darin bewegen: `Kurs > Administration > Einstellungen > Tab "Layout"`. Sie wählen eine Layoutvorlage, legen die Kursnavigation fest und bestimmen den Standardstil der Kursbausteine.

Welche Layoutvorlagen zur Auswahl stehen, bestimmt das Systemlayout (Theme), das für Ihre ganze OpenOlat-Instanz gilt. Die Vorlage "Standard" ist immer vorhanden. Ein einheitliches Erscheinungsbild für alle Kurse (Farben, Schriften, Logo) wird deshalb zentral über ein individuelles Systemlayout umgesetzt, siehe [Darstellung](../../manual_admin/administration/Customizing_Layout.de.md#layout). Für einen einzelnen Kurs wählen Sie die Option "Eigene Konfiguration festlegen": Dort legen Sie Schriftart und Farben für Text, Überschriften, Links, Menü und Toolbox fest und laden ein Logo hoch. Darüber hinaus können Sie im [Ablageordner](Storage_folder.de.md) des Kurses im Ordner "courseCSS" eigene CSS-Dateien hinterlegen, die dann in der Auswahl als "Aus Kursablageordner" erscheinen. Den Ablageordner öffnen Sie unter:<br>
`Kurs > Administration > Dateien > Ablageordner`

Im Bereich "Navigation" kann die Sichtbarkeit des Menüs und der Krümelnavigation eingestellt werden. In Lernpfadkursen legen Sie zusätzlich fest, ob im Menü die Icons und der Pfad angezeigt werden ("Icons im Menu anzeigen", "Pfad im Menu anzeigen"). Je nach linearem oder flexiblem Szenario bietet sich die eine oder andere Variante an.

![Statussymbole an einer Linie links, vor jedem Titel das Symbol des Kursbausteins](assets/lp_icons_DE.png){ class="shadow lightbox" title="Kursmenü mit Pfad und Icons" }
![Nur die Titel der Kursbausteine, Statussymbole rechts](assets/no_lp_no_icons_DE.png){ class="shadow lightbox" title="Kursmenü ohne Pfad und Icons" }

Im Bereich "Standardstil für Kursbausteine" legen Sie die Basisdarstellung der Kursbausteine fest: die Auswahl eines Hintergrundbildes, die Definition des Stils sowie die Zuordnung einer Farbkategorie. In der Vorschau sehen Sie die Auswirkungen.

Kursbesitzer:innen können für die Darstellung der Kursbausteine ein eigenes Bild hochladen (maximal 4 MB), ein Bild aus der Bibliothek wählen oder auf ein Bild ganz verzichten. Das Bild kann rechts oder links positioniert, als Verlauf rechts oder vollflächig dargestellt werden.


![Hintergrundbild-Auswahl, Bildposition, Farbkategorie und Vorschau der Kursbaustein-Kachel](assets/Dokumentation_de.png){ class="shadow lightbox" title="Tab Layout der Kurseinstellungen" }


## Layout Einstellungen im Kurseditor

Im Kurseditor können die Tabs "Titel und Beschreibung" sowie "Layout" für die weitere Konfiguration des Kurslayouts genutzt werden.


### Tab "Titel und Beschreibung" 

Im Tab "Titel und Beschreibung" eines Kursbausteins können, neben dem Titel und der generellen kurzen Beschreibung des Kursbausteins, ergänzend erweiterte Informationen bereitgestellt werden, die im oberen Bereich des Kursbausteins als Information angezeigt werden. Zu den erweiterten Informationen zählen: Lernziele, Anweisungen sowie spezifische Hinweise für Betreuer:innen.

**Lernziele**: Beschreiben Sie hier, was Sie genau mit dem Kursbaustein erreichen wollen. Beispielsweise können bei Strukturbausteinen die Lernziele für den gesamten untergeordneten Bereich erläutert werden. Generell sollten Sie prüfen, bei welchen Kursbausteinen eine Beschreibung der Lernziele relevant ist.

**Anweisungen**: Instruktionen oder Lernanweisungen für die Teilnehmenden des Kurses.
Erläutern Sie hier genauer, was die Lernenden mit diesem Kursbaustein machen sollen.

**Hinweise für Betreuer:innen**
Hier können den Betreuer:innen weitere Informationen zu diesem Kursbaustein hinterlassen werden. Diese Informationen sind nur für Betreuer:innen und Besitzer:innen des Kurses sichtbar.

### Tab "Layout" 

Im Tab "Layout" eines Kursbausteins überschreiben Sie für diesen Kursbaustein die Standardeinstellungen aus dem Tab "Layout" unter `Kurs > Administration > Einstellungen`.

Für das Hintergrundbild, den Stil und die Farbkategorie kann zwischen "Kurs Standard", "Vererbt" und "Kursbaustein spezifisch" gewählt werden. Der Kurs Standard bezieht sich auf die Einstellungen im Tab "Layout" der Kurseinstellungen. Vererbt bezieht sich auf die Einstellung des übergeordneten Kursbausteins. Und mit "Kursbaustein spezifisch" können Sie eine spezielle Konfiguration für den gewählten Kursbaustein vornehmen. 

**Anzeige**: Wählen Sie ob die im Tab "Titel und Beschreibung" definierten Infos angezeigt werden sollen oder nicht.


![Anzeige-Optionen, Hintergrundbild-Auswahl inklusive Bild-Upload, Farbkategorie und Vorschau](assets/image2021-8-19_11-6-52.png){ class="shadow lightbox" title="Tab Layout eines Kursbausteins im Kurseditor" }


### Automatische Übersicht 

Mit der automatischen Übersicht sehen Teilnehmende auf einen Blick, welche Kursbausteine sie erwarten. Sie richten sie am Kurshauptknoten und an jedem Kursbaustein "Struktur" ein:<br>
`Kurs > Administration > Kurseditor > Kursbaustein wählen > Tab "Übersicht"`

Wählen Sie bei "Als" die Option "Automatische Übersicht". Unter "Übersicht" legen Sie fest, ob alle oder nur ausgewählte Kursbausteine erscheinen, unter "Layout", ob sie in einer oder in zwei Spalten stehen.

![Automatische Übersicht mit zwei ausgewählten Kursbausteinen, bei "Layout" ist "Zweispaltig" gewählt](assets/design_possibilities_of_courses_and_course_elements_overview_tab_v1_de.png){ class="shadow lightbox" title="Tab Übersicht am Kurshauptknoten im Kurseditor · 2026.12.22" }

Im Kurs stehen die gewählten Kursbausteine unter "Inhaltsübersicht", im Lernpfadkurs mit dem Status, zum Beispiel "Erledigt".

![Zwei Kursbausteine stehen als Kacheln nebeneinander, je mit Bild, Status Erledigt und Beschreibung](assets/design_possibilities_of_courses_and_course_elements_overview_course_v1_de.png){ class="shadow lightbox" title="Automatische Übersicht im Kurs, Ansicht als Teilnehmer:in · 2026.12.23" }

!!! tip "Tipp"

    Probieren Sie die Darstellungen unter "Als" aus und prüfen Sie, welche für Ihre Zwecke am besten passt. Alle vier beschreibt [Kursbaustein "Struktur": Tab Übersicht](Course_Element_Structure.de.md#overview). Halten Sie Texte und Bilder knapp, damit die Übersicht lesbar bleibt.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Customizing: Darstellung >](../../manual_admin/administration/Customizing_Layout.de.md)<br>
[Ablageordner >](Storage_folder.de.md)<br>
[Kursbaustein "Struktur" >](Course_Element_Structure.de.md)

**Weiterführend**<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kurseinstellungen >](Course_Settings/index.de.md)

**youtube**<br>
[Kursbausteine konfigurieren](<https://www.youtube.com/embed/SAkzzoOQEoQ>)

[Zum Seitenanfang ^](#gestalterische-moglichkeiten-von-kursen-und-kursbausteinen)