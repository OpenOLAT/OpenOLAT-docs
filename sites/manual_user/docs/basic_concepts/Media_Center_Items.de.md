# Media Center: Informationen und Einstellungen zu Einzelmedien {: #media_center_items}

Damit Sie ein Medium im Media Center wiederfinden, beschreiben und mit anderen teilen können, erfassen Sie zu jedem Medium Informationen und Einstellungen. Öffnen Sie dazu das Media Center und klicken Sie das gewünschte Medium an:<br>
`Persönliches Menü > Media Center > "Medium"`

Es öffnet sich eine Ansicht mit den nachfolgend beschriebenen Tabs:

* Übersicht
* Metadaten
* Verwendungen
* Freigaben


## Tab Übersicht {: #media_center_overview}

Der Tab "Übersicht" zeigt die Details Typ, Erstellt von, Datum und Grösse. Je nach Medium kommen weitere Angaben dazu, etwa Lizenz, Tags und "Themen/Fachbereiche". Ist das Medium in Seiten oder Portfolios eingebunden, nennt die Zeile "Verwendet in" diese Orte. Ist es freigegeben, zeigt die Zeile "Share" Personen, Gruppen, Kurse oder Organisationen, mit denen Sie es teilen. Ausserdem zeigen Sie hier den Aktivitätslog an, erstellen eine neue Version oder ersetzen das Bild.

![Tab Übersicht eines Bildes mit Typ, Erstellt von, Datum, Grösse, Lizenz, Tags, Themen/Fachbereiche, Verwendet in und Share, darunter der eingeklappte Aktivitätslog: die Angaben auf einen Blick](assets/media_center_items_tab_overview_v3_de.png){ class="shadow lightbox" title="Tab Übersicht eines Mediums · 2026.12.07" }


### Aktivitätslog {: #media_center_activitylog}

Im Aktivitätslog sehen Sie, wer das Medium wann bearbeitet hat.

![Markierter, aufgeklappter Aktivitätslog mit den Zeitraum-Tabs, gewählt ist Alle, und einem Eintrag Hochgeladen mit Datum, Version und Person. So sehen Sie, wer das Medium wann bearbeitet hat](assets/media_center_items_tab_overview_activity_v3_de.png){ class="shadow lightbox" title="Aktivitätslog im Tab Übersicht · 2026.12.07" }


### "Neue Version erstellen" und "Bild ersetzen" [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-6986)" }](https://track.frentix.com/issue/OO-6986){:target="_blank"} {: #media_center_versioning}

Möchten Sie Arbeitsschritte oder Zwischenstufen eines Mediums sichern, erstellen Sie mit "Neue Version erstellen" eine neue Version. Zu einer älteren Version wechseln Sie jederzeit zurück.

Mit "Bild ersetzen" tauschen Sie dagegen das Bild in der aktuellen Version aus. Alle sonstigen eingegebenen Metadaten und Einstellungen (z.B. Freigaben) bleiben dabei erhalten.


![Markierte Buttons Neue Version erstellen und Bild ersetzen oben rechts im Tab Übersicht eines Bildes: beide Wege, das Bild zu ändern](assets/media_center_items_tab_overview_new_version_v2_de.png){ class="shadow lightbox" title="Tab Übersicht eines Bildes · 2026.12.07" }



### Herunterladen oder Löschen {: #media_center_download}

Über das 3-Punkte-Menü rechts oben laden Sie das Medium aus dem Media Center herunter. Sind Sie Besitzer:in, können Sie Ihr Medium auch löschen.

![Markiertes, geöffnetes 3-Punkte-Menü mit Herunterladen und Löschen oben rechts über den Tabs eines Mediums: wo Sie beide Aktionen finden](assets/media_center_items_tab_overview_download_v2_de.png){ class="shadow lightbox" title="3-Punkte-Menü eines Mediums · 2026.12.07" }


[Zum Seitenanfang ^](#media_center_items)

---


## Tab Metadaten [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-7060)" }](https://track.frentix.com/issue/OO-7060){:target="_blank"} {: #media_center_metadata}

Mit Metadaten beschreiben Sie ein Medium, damit Sie und andere es wiederfinden und richtig verwenden. Folgende Angaben stehen zur Verfügung:

* ein vom Dateinamen abweichender Titel
* Tags zur Verschlagwortung und für eine bessere Übersicht
* Fachbereiche im Feld "Themen/Fachbereiche", siehe [Taxonomie: Fachbereiche](Taxonomy_Concept/Taxonomy_Subjects.de.md)
* eine Beschreibung
* ein "Alt-Text" bei draw.io Dateien oder Bildern/Grafiken. Er ist besonders relevant für Screenreader.
* eine Lizenzangabe, wie z.B. "CC BY-NC-SA"
* die Person oder Organisation, die die Lizenz vergibt, im Feld "Lizenzgeber". Das Feld erscheint, sobald eine Lizenz gewählt ist.
* eine Quellenangabe

Den Dateinamen zeigt das Formular nur zur Information, ändern lässt er sich hier nicht.

Welche Metadaten zur Verfügung stehen, hängt vom Medientyp ab. Alle Angaben lassen sich später ändern.

![Markiertes Formular im Tab Metadaten mit Titel, Dateiname, Tags, Themen/Fachbereiche, Beschreibung, Alt-Text, Lizenz, Lizenzgeber und Quelle: alles, was das Medium beschreibt](assets/media_center_items_tab_metadata_v2_de.png){ class="shadow lightbox" title="Tab Metadaten eines Bildes · 2026.12.07" }


### Metadaten mit KI generieren [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9355)" }](https://track.frentix.com/issue/OO-9355){:target="_blank"} {: #metadata_ai}

Die KI schlägt Ihnen Metadaten für ein Bild vor, auf zwei Wegen: Sie lösen die Vorschläge selbst mit einem Button aus, oder OpenOlat ergänzt sie beim Hochladen eines neuen Bildes im Hintergrund. Beide Wege setzen voraus, dass im [KI-Modul](../../manual_admin/administration/External_Tools_AI.de.md) die KI-Funktion "Bildbeschreibungs-Generator" eingeschaltet ist. Das KI-Modul richten Systemadministrator:innen in der System-Administration ein.

Beim Hochladen von Bildern und im Metadaten-Dialog steht der Button "Metadaten mit KI generieren" zur Verfügung, unabhängig von Ihren persönlichen KI-Einstellungen. Ein Klick darauf befüllt Titel, Beschreibung, Alt-Text und Tags mit KI-generierten Vorschlägen. Ein Hinweis im Formular zeigt an, dass die Metadaten mit KI generiert wurden. Prüfen Sie die Vorschläge vor dem Speichern und passen Sie sie bei Bedarf an. Für SVG-Bilder steht die KI-Bildanalyse nicht zur Verfügung.

Erkennt die KI, wovon das Bild handelt, ordnet sie dem Medium auch einen Fachbereich zu. Ist die [automatische Zuordnung per KI](../../manual_admin/administration/Modules_Taxonomy.de.md#ai_matching) eingerichtet, findet sie den inhaltlich passenden Fachbereich auch ohne Wortgleichheit. Ohne diese Einrichtung findet die Zuordnung nur einen wortgleichen Fachbereich. Wenn das Feld "Themen/Fachbereiche" nach "Metadaten mit KI generieren" leer bleibt, hat das Media Center keine Taxonomie zur Auswahl, oder keine Taxonomieebene passt zum Bild. Die KI wählt den Fachbereich nur aus den Taxonomien, die das Media Center verwendet. Das sind die Taxonomien, die Systemadministrator:innen in der System-Administration unter `Administration > Module > Media Center` im Feld "Verknüpfte Taxonomien" auswählen. Ist dort keine ausgewählt, verwendet das Media Center die Taxonomien der Lernressourcen.

Bereits ausgefüllte Felder bleiben bei der Generierung erhalten; der Titel wird nur ersetzt, wenn er leer ist oder einem Dateinamen entspricht.

![Fachbereich Astronomy von der KI gesetzt, dazu Hinweis und auslösender Button](assets/media_center_items_ai_v2_de.png){ class="shadow lightbox" title="Dialog Mediendatei hinzufügen" }

Beim Hochladen eines neuen Bildes, im Media Center mit "Mediendatei hinzufügen" wie im Element [Bild](Content_Editor/Editor_Add_Content.de.md#image) des Content Editors, ergänzt OpenOlat fehlende Metadaten zusätzlich im Hintergrund mit KI. Nach dem Speichern meldet OpenOlat: "Die Bild-Metadaten werden im Hintergrund mit KI generiert und in wenigen Augenblicken automatisch ergänzt." Dieser Weg läuft nur, wenn die KI-Bildbeschreibungen für Sie eingeschaltet sind, siehe [Segment "KI-Einstellungen"](../personal_menu/Settings.de.md#tab_ai_settings). Er entfällt, wenn Sie im selben Formular schon den Button "Metadaten mit KI generieren" benutzt haben [:octicons-tag-16:{ title="ab Release 21.1 (OO-9784)" }](https://track.frentix.com/issue/OO-9784){:target="_blank"}.

Beim [Markdown-Import in den Content Editor](Content_Editor/Editor_Import.de.md#import_images) entscheiden Sie mit dem Schalter "Bild-Metadaten mit KI generieren" im Import-Dialog, ob OpenOlat die Metadaten der importierten Bilder im Hintergrund mit KI erzeugt [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9356)" }](https://track.frentix.com/issue/OO-9356){:target="_blank"}.

[Zum Seitenanfang ^](#media_center_items)

---


## Tab Verwendungen {: #media_center_uses}

Bevor Sie ein Medium ändern oder löschen, sehen Sie im Tab "Verwendungen", wo es eingebunden ist. Ein Klick auf den Eintrag in der Spalte "Verwendung" öffnet die Stelle, an der das Medium eingebunden ist, ein Klick auf den Eintrag in der Spalte "Ressource" die Lernressource.

![Markierte Tabelle im Tab Verwendungen mit einer Seite in einem Kurs, Version Letzte, Status Gültig: so sehen Sie, wo das Medium eingebunden ist, bevor Sie es ändern](assets/media_center_items_tab_uses_v2_de.png){ class="shadow lightbox" title="Tab Verwendungen eines Mediums · 2026.12.07" }

[Zum Seitenanfang ^](#media_center_items)

---


## Tab Freigaben [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-7061)" }](https://track.frentix.com/issue/OO-7061){:target="_blank"} {: #media_center_share}

Im Tab "Freigaben" legen Sie fest, wer ein Medium verwenden darf. Mit "Freigabe hinzufügen" wählen Sie das Ziel: Benutzer:in, Gruppe, Kurs oder Organisation. Welche Ziele Ihnen zur Wahl stehen, hängt von Ihrer Rolle ab und legen Systemadministrator:innen im [Modul Media Center](../../manual_admin/administration/Modules_Media_Center.de.md#shares) fest. In der Grundeinstellung geben Personen, die nur die Rolle "Benutzer:in" haben, ein Medium nur für Gruppen frei. Autor:innen und Lernressourcenverwalter:innen geben es zusätzlich für einzelne Benutzer:innen und für Kurse frei, Administrator:innen auch für Organisationen. Schalten Sie bei einer Freigabe in der Spalte "Bearbeitbar freigeben" die Bearbeitung ein, arbeiten mehrere Personen gemeinsam am Medium.


![Tab Freigaben mit den Zielen Benutzer:in, Gruppe und Kurs und einer Freigabe mit eingeschaltetem Bearbeitbar freigeben: wer das Medium verwenden und bearbeiten darf](assets/media_center_items_tab_share_v2_de.png){ class="shadow lightbox" title="Tab Freigaben eines Mediums · 2026.12.07" }


[Zum Seitenanfang ^](#media_center_items)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Taxonomie: Fachbereiche >](Taxonomy_Concept/Taxonomy_Subjects.de.md)<br>
[Externe Werkzeuge: KI-Modul >](../../manual_admin/administration/External_Tools_AI.de.md)<br>
[Modul Taxonomie >](../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Content Editor: Inhalt hinzufügen >](Content_Editor/Editor_Add_Content.de.md)<br>
[Content Editor: Importieren >](Content_Editor/Editor_Import.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../personal_menu/Settings.de.md)<br>
[Modul Media Center >](../../manual_admin/administration/Modules_Media_Center.de.md)

**Weiterführend**<br>
[Media Center: Konzept >](Media_Center_Concept/index.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../personal_menu/Media_Center.de.md)<br>
[Arbeiten mit Mediendateien >](Working_with_Media_Files.de.md)

[Zum Seitenanfang ^](#media_center_items)
