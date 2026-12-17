---
title: Darstellung
---

<a id="representation-layout"></a>
# Customizing: Darstellung {: #layout}

Soll OpenOlat im Erscheinungsbild Ihrer Organisation auftreten, legen Sie auf der Seite "Darstellung" das Theme (Liste "Systemlayout"), das eigene Logo und die Fusszeile fest. Die Einstellungen gelten für alle Personen der Instanz. Sie finden die Seite in der System-Administration unter:<br>
`Administration > Customizing > Darstellung`

![Auswahlliste Systemlayout, Logo-Upload bis 1 MB mit Ziel-URL und Alternativ-Text, Fusszeile mit Ziel-URL und Text](assets/admin_customizing_layout_v1_de.png){ class="shadow lightbox" title="Seite Darstellung im Menü Customizing" }

## Abschnitt Layout

Hier legen Sie fest, wie die ganze Instanz aussieht: Sie wählen in der Liste "Systemlayout" eines der installierten Themes. Die Auswahl gilt für alle Personen der Instanz.

Die Liste "Systemlayout" zeigt die Themes, die auf dem Server Ihrer Instanz installiert sind. Zum Theme gehört auch das Hintergrundbild der Anmeldeseite. Für ein neues oder individuelles Theme wenden Sie sich bei gehosteten Instanzen an den Betreiber. Betreiben Sie OpenOlat selbst, legen Sie das Theme als Ordner im Verzeichnis für eigene Themes auf dem Server ab.

!!! info "frentix-Kund:innen"
    Ein neues oder individuelles Theme ist Teil der Installation auf dem Server Ihrer Instanz. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Zum Theme gehören auch die Themefarben. Jede [Farbauswahl](../../manual_user/basic_concepts/Accessibility_Colors.de.md#color_chooser) (Feld "Farbe") zeigt sie nach den 14 Farben, die alle Themes gemeinsam haben. Das Theme "light" bringt eine Themefarbe mit, das Theme "openolat" vier. Wählen Sie in der Liste "Systemlayout" ein anderes Theme, zeigen alle Farbauswahlen dessen Themefarben. Eigene Farben für die Farbauswahl legt ein eigenes Theme als Themefarben fest. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9993)" }](https://track.frentix.com/issue/OO-9993)

Zum Theme gehört auch das Vorschaubild des Web-Katalogs. Es erscheint, wenn jemand einen Link zur Startseite, zur Suche oder zu einer Microsite ohne eigenes Bild teilt, etwa auf LinkedIn oder in Teams. Eine [Microsite](../../manual_user/area_modules/catalog2.0/index.de.md#catalog_views) ist die eigene Seite eines Fachbereichs im Katalog: Ein Klick auf eine Kachel in einem Launcher vom Typ "Taxonomieebene" öffnet sie, und sie listet die Kurse und Lernressourcen dieses Fachbereichs. Ein Vorschaubild setzt ein eigenes Theme voraus, denn die Standard-Themes gehören zu den Programmdateien von OpenOlat. Bei gehosteten Instanzen legt der Betreiber das Bild ins Theme. Betreiben Sie OpenOlat selbst, legen Sie es als `meta/socialpreview.jpg` oder `meta/socialpreview.png` in den Ordner des Themes, empfohlen sind 1200 x 630 Pixel. Liegen beide Dateien vor, verwendet OpenOlat das JPG. OpenOlat liest das Bild beim Start und beim Wechsel des Systemlayouts; ein später abgelegtes Bild erscheint deshalb nach dem nächsten Neustart von OpenOlat. Was die Vorschau sonst zeigt, steht unter [Seitentitel und Link-Vorschau im Web-Katalog](Modules_OAI.de.md#web_catalog_preview). [:octicons-tag-16:{ title="ab Release 21.1.3 (OO-10078)" }](https://track.frentix.com/issue/OO-10078)

Wurde ein bereits geladenes Theme auf dem Server geändert, zeigen Browser oft noch die alte Fassung aus ihrem Zwischenspeicher. Mit dem Button "Neuladen aller statischen Ressourcen erzwingen" laden alle Browser die Dateien des Themes neu. [:octicons-tag-16:{ title="ab Release 12.3 (OO-3235)" }](https://track.frentix.com/issue/OO-3235)

## Abschnitt Firmen- oder Institutionslogo [:octicons-tag-16:{ title="ab Release 10.0 (OO-1167)" }](https://track.frentix.com/issue/OO-1167){:target="_blank"}

Damit Personen Ihre Organisation auf jeder Seite erkennen, laden Sie ein eigenes Logo als PNG-Datei bis 1 MB hoch. OpenOlat zeigt es links oben in der Hauptnavigation, eingebettet in das gewählte Theme. Ohne eigenes Logo erscheint das OpenOlat-Logo.

Zusätzlich legen Sie fest, wohin ein Klick auf das Logo führt: auf die Startseite oder auf eine selbst gewählte Ziel-URL. Im Feld für den Alternativ-Text hinterlegen Sie den Text, der anstelle des Logos erscheint.

## Abschnitt Fusszeile Eigenschaften

In diesem Abschnitt legen Sie den Text der Fusszeile rechts unten fest sowie die Ziel-URL, auf die ein Klick auf die Fusszeile führt. E-Mail- und Link-Adressen im Text wandelt OpenOlat automatisch in anklickbare Links um. Enthält der Text eine solche Adresse, kann sie mit der Ziel-URL der Fusszeile in Konflikt geraten.

[Zum Seitenanfang ^](#layout)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Barrierefreiheit: Farben >](../../manual_user/basic_concepts/Accessibility_Colors.de.md)<br>
[Katalog 2.0: Übersicht >](../../manual_user/area_modules/catalog2.0/index.de.md)<br>
[Modul SEO / OAI-PMH Metadaten >](Modules_OAI.de.md)

**Weiterführend**<br>
[Customizing: Übersicht >](Customizing/index.de.md)<br>
[Gestalterische Möglichkeiten von Kursen und Kursbausteinen >](../../manual_user/learningresources/Design_possibilities_of_courses_and_course_elements.de.md)<br>
[Modul Kurs >](Modules_Course.de.md)

[Zum Seitenanfang ^](#layout)
