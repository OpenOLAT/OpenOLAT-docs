# Kursbaustein "CP-Lerninhalt" {: #CP_learning_content}


## Steckbrief

Name | CP-Lerninhalt
---------|----------
Icon | :o_icon_o_cp_icon:
Verfügbar seit | Neuauflage mit Release 16.2
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Anzeige von Lerninhalt im IMS-CP-Format
Bewertbar | nein
Spezialität / Hinweis |

Nutzen Sie den Kursbaustein "CP-Lerninhalt", um ein Content Package (CP) in Ihren Kurs einzubinden: ein Paket aus Lernseiten mit eigener Struktur im Format IMS Content Packaging (IMS CP 1.1). Das lohnt sich, wenn Sie vorhandene Lernseiten übernehmen oder dieselben Seiten in mehreren Kursen verwenden. Das CP erstellen Sie entweder direkt in OpenOlat, wie es die Anleitung "[Wie erstelle ich ein Content Package?](../../manual_how-to/content_package/content_package.de.md)" erklärt, oder mit einem anderen Werkzeug ausserhalb von OpenOlat. Ein extern erstelltes CP laden Sie im Tab "Lerninhalt" als ZIP-Datei hoch, die die Datei "imsmanifest.xml" enthält.

Im Kurs lesen die Teilnehmenden das CP Seite für Seite. Mit den Symbolen oben rechts im Inhalt drucken sie ausgewählte Seiten, laden das CP als PDF herunter oder öffnen die Suche. Das PDF-Symbol erscheint nur, wenn die PDF-Erzeugung auf Ihrer OpenOlat-Instanz eingeschaltet ist.

![Teilnehmende öffnen die Seiten des CP einzeln über das Kursmenü und lesen den Inhalt rechts daneben](assets/course_element_cp_learning_content_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein CP-Lerninhalt aus Sicht der Teilnehmenden · 2026.12.24" }

Den Kursbaustein konfigurieren Sie im Kurseditor in den Tabs "Lerninhalt" und "Anzeige Inhalt":<br>
`Kurs > Administration > Kurseditor > Kursbaustein "CP-Lerninhalt"`

## Tab Lerninhalt :octicons-tag-16:{ title="Neuauflage ab Release 16.2" } {: #tab_learning_content}

Im Tab "Lerninhalt" legen Sie fest, welches CP der Kursbaustein zeigt. Ein CP ist in OpenOlat eine eigene Lernressource, die Sie in mehreren Kursen verwenden können. Solange kein CP eingebunden ist, zeigt der Tab den Hinweis "Noch kein CP-Lerninhalt ausgewählt" und bietet drei Wege an:

* **Auswählen**: Sie verbinden den Kursbaustein mit einem CP, das bereits als Lernressource besteht.
* **Erstellen**: Sie legen eine neue Lernressource "CP-Lerninhalt" an, die OpenOlat gleich mit dem Kursbaustein verbindet. Ihre Seiten erfassen Sie danach mit "Lernressource bearbeiten", siehe [CP-Lerninhalt erstellen](CP_Editor.de.md).
* **Import**: Sie laden ein CP hoch, das als ZIP-Datei mit der Datei "imsmanifest.xml" vorliegt.

Mit "Auswählen" öffnet sich der Dialog "CP-Lerninhalt auswählen". Er zeigt zuerst die Ansicht "Meine CP-Lerninhalte" mit allen CP, deren Besitzer:in Sie sind. Klicken Sie auf die Zeile eines CP und dann auf "Auswählen", um das CP dem Kursbaustein zuzuordnen. Welche CP die übrigen Ansichten zeigen und was der Tipp im Dialog bedeutet, steht unter [Lernressource auswählen](General_Configuration_of_Course_Elements.de.md#select_learning_resource).

Ist ein CP eingebunden, zeigt der Tab seinen Titel. Mit "Vorschau" sehen Sie das CP mit den Einstellungen dieses Kursbausteins schon vor dem Publizieren des Kurses.

Mit dem Button "Lernressource bearbeiten" öffnen Sie die Lernressource "CP-Lerninhalt" und ändern dort den Inhalt des CP. Die Änderung gilt für die Lernressource und damit in allen Kursen, die sie einbinden. Den Button sehen Besitzer:innen des CP, Lernressourcenverwalter:innen und Administrator:innen.

Mit "Ersetzen" wählen Sie ein anderes CP aus. Über den Pfeil daneben legen Sie mit "Erstellen" ein neues an oder laden eines mit "Import" hoch.

![Eingebundener CP-Lerninhalt mit den Buttons "Vorschau" und "Ersetzen" und dem Button "Lernressource bearbeiten", darunter die eingeschaltete Checkbox "CP-Navigation im Kursmenü integrieren"](assets/course_element_cp_learning_content_tab_content1_v3_de.png){ class="shadow lightbox" title="Kurseditor, CP-Lerninhalt, Tab Lerninhalt · 2026.12.17" }

Ein Content Package besteht meist aus mehreren Seiten. Ist die Option "CP-Navigation im Kursmenü integrieren" eingeschaltet, zeigt OpenOlat die Struktur dieser Seiten direkt im Kursmenü. Bei einem neuen Kursbaustein ist sie eingeschaltet.

![CP-Seiten als eigene Einträge im Kursmenü, weil CP-Navigation integriert ist](assets/course_element_cp_learning_content_tab_content2_v1_de.png){ class="shadow lightbox" title="Kursmenü mit integrierter CP-Navigation" }

Ist die Option ausgeschaltet, blättern Teilnehmer:innen nach dem Öffnen des Kursbausteins mit den Pfeilen rechts oben im Inhalt durch die Seiten des CP.

![Pfeile rechts oben im Inhalt zum Blättern durch die CP-Seiten, die Option CP-Navigation im Kursmenü ist ausgeschaltet](assets/course_element_cp_learning_content_tab_content3_v1_de.png){ class="shadow lightbox" title="Kursbaustein CP-Lerninhalt mit ausgeschalteter CP-Navigation" }

[Zum Seitenanfang ^](#CP_learning_content)


## Tab Anzeige Inhalt [:octicons-tag-16:{ title="ab Release 9.0.0 (OO-619)" }](https://track.frentix.com/issue/OO-619){:target="_blank"} {: #tab_display_content}

Im Tab "Anzeige Inhalt" legen Sie fest, wie OpenOlat die Seiten des Content Packages im Kurs anzeigt, zum Beispiel ob das Layout des Kurses auf die Seiten angewendet wird und wie hoch die Anzeigefläche ist. So passt der CP-Lerninhalt optisch zum Kurs, oder er erscheint unverändert so, wie er erstellt wurde.

Ist eine [Inhaltsdomäne](../basic_concepts/Content_Domain.de.md) (separate Adresse für Inhalte) eingerichtet, liefert OpenOlat den Inhalt darüber aus. Skripte im Inhalt erhalten so keinen Zugriff auf die OpenOlat-Sitzung. [:octicons-tag-16:{ title="ab Release 21.0 (OO-7612)" }](https://track.frentix.com/issue/OO-7612){:target="_blank"}

### Standardwerte übernehmen {: #use_standard_configuration}

Die Anzeige eines CP-Lerninhalts legen Sie an zwei Orten fest: in den Einstellungen der Lernressource im [Tab "Layout"](CP_Administration/index.de.md#tab_layout) und hier im Kursbaustein. Mit "Standardwerte übernehmen" wählen Sie, welche Einstellungen im Kurs gelten:

* **Aus Layouteinstellungen der Lernressource übernehmen:** Der Kursbaustein zeigt den CP-Lerninhalt so, wie es in den Einstellungen der Lernressource festgelegt ist. Die Felder darunter zeigen diese Werte und lassen sich hier nicht ändern.
* **Anpassen:** Sie legen die Felder darunter für diesen Kursbaustein selbst fest. Die Einstellungen gelten nur hier, die Lernressource und andere Kurse, die sie verwenden, bleiben unverändert.

Sieht ein CP-Lerninhalt im Kurs anders aus als beim direkten Öffnen der Lernressource, prüfen Sie diese Auswahl: Mit "Anpassen" gelten im Kurs eigene Werte. Das Feld "Standardwerte übernehmen" erscheint, sobald der Kursbaustein einen CP-Lerninhalt eingebunden hat.

### Weitere Felder {: #display_fields}

Darunter folgen dieselben Felder wie im Tab "Anzeige Inhalt" des Kursbausteins "HTML-Seite": "Anzeigemodus", "JavaScript hinzufügen", "Glossarbegriffe einbinden", "Höhe Anzeigefläche", "Layout anpassen", "Zeichensatz Inhalt" und "Zeichensatz JavaScript". Die Felder beschreibt der Abschnitt [Tab Anzeige Inhalt](Course_Element_HTML_Page.de.md#layout).

[Zum Seitenanfang ^](#CP_learning_content)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Wie erstelle ich ein Content Package? (Schritt-für-Schritt-Anleitung) >](../../manual_how-to/content_package/content_package.de.md)<br>
[Inhaltsdomäne >](../basic_concepts/Content_Domain.de.md)<br>
[Kursbausteine im Kurseditor >](General_Configuration_of_Course_Elements.de.md)<br>
[CP-Lerninhalt >](CP_Administration/index.de.md)<br>
[Kursbaustein "HTML-Seite" >](Course_Element_HTML_Page.de.md)

**Weiterführend**<br>
[CP-Lerninhalt erstellen >](CP_Editor.de.md)

[Zum Seitenanfang ^](#CP_learning_content)
