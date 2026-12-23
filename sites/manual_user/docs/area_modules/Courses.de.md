# Kurse finden {: #courses}

:octicons-device-camera-video-24: **Video-Einführung**: [Wo finde ich meine Kurse?](<https://www.youtube.com/embed/2sN32vLD9UY>){:target="_blank"}

Der Menüpunkt "Kurse" bietet Ihnen den Zugang zu den für Sie zugänglichen Kursen und eventuell weiteren Lernressourcen. Klicken Sie in der Hauptnavigation oben auf den Punkt "Kurse". Der Bereich steht allen angemeldeten Benutzer:innen offen; Gäste und Konten mit der Rolle Einladung sehen ihn nicht.

## Steckbrief

Name | Kurse
---------|----------
Verfügbar seit | Release 10.0 (OO-964)

## Meine Kurse

Unter "Meine Kurse" können Sie sich standardmässig alle aktiven und beendeten Kurse und Lernressourcen anzeigen lassen, in denen Sie Teilnehmer:in sind. Sie können auch Favoriten markieren und sich nur die Favoriten anzeigen lassen. Oder Sie nutzen die Suche, um einen Kurs bzw. eine Lernressource basierend auf einem Stichwort zu finden.

Die Art Ihrer Mitgliedschaft bestimmt, wo Sie eine Lernressource finden. Unter "Meine Kurse" stehen die Lernressourcen, bei denen Sie selbst als Teilnehmer:in eingetragen sind. Lernressourcen, bei denen Sie Betreuer:in oder Besitzer:in sind, finden Sie unter `Coaching > Kurse`. Nach der Mitgliedschaft filtern Sie deshalb im Coaching: Haben Sie dort mehrere Rollen, grenzt der [Filter "Rollen"](Coaching_Courses.de.md#courses_filters) die Liste ein, zum Beispiel auf die Kurse, die Sie betreuen. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9576)" }](https://track.frentix.com/issue/OO-9576)

!!! info "Wichtig"
    Sind Sie in derselben Lernressource Teilnehmer:in und zugleich Betreuer:in oder Besitzer:in, erscheint sie an beiden Orten: unter "Meine Kurse" und im Bereich "Coaching".

Ihre Kurse können Sie auch filtern. Der kleine Pfeil über der Liste ("Suchfilter einblenden") öffnet die Filter. Im Tab "Aktiv" stehen über der Liste standardmässig die Filter "Favoriten", "Durchführungszeitraum", "Resultat", "Autor:in / Besitzer:in" und "Durchführungsformat". [:octicons-tag-16:{ title="ab Release 21.2.1 (OO-10237)" }](https://track.frentix.com/issue/OO-10237) Unter "Resultat" wählen Sie "Bestanden", "Nicht bestanden" oder "Keine Bewertung". Über "Mehr..." blenden Sie einzelne Filter ein oder aus. Derselbe Pfeil, jetzt unter den Filtern ("Suchfilter ausblenden"), blendet sie wieder aus.

![Markiert: Menü mit Filter speichern, Pfeil Suchfilter ausblenden und Zahnrad Spalten auswählen über der Tabelle](assets/courses_my_courses_filter_v3_de.png){ class="shadow lightbox" title="Tab Aktiv im Bereich Meine Kurse · 2026.12.22" }

Filter lassen sich kombinieren. Eine Kombination, die Sie öfter brauchen, speichern Sie über das Menü mit den drei Punkten rechts neben den Filtern: "Filter speichern". Der gespeicherte Filter erscheint unter seinem Namen als zusätzlicher Tab. Welche Spalten die Liste in der Tabellenansicht zeigt, wählen Sie über das Zahnrad "Spalten auswählen" rechts über der Tabelle.

Auch Ihre Favoriten sind nach der Mitgliedschaft aufgeteilt. Der Tab "Favoriten" in "Meine Kurse" zeigt markierte Kurse, die Sie als Teilnehmer:in besuchen, und markierte Kurse, die für Sie frei zugänglich oder buchbar sind. Mit dem Filter "Favoriten" grenzen Sie auch die anderen Tabs auf markierte Kurse ein. Kurse, die Sie als Betreuer:in oder Besitzer:in als Favorit markiert haben, finden Sie im Tab "Favoriten" des Bereichs [Coaching - Kurse](Coaching_Courses.de.md).

### Nach Durchführungszeitraum filtern und sortieren [:octicons-tag-16:{ title="ab Release 20.3 (OO-9218)" }](https://track.frentix.com/issue/OO-9218) {: #execution_period}

Der Filter "Durchführungszeitraum" zeigt die Kurse, deren Durchführungszeitraum "Aktuell", "Zukünftig" oder "Vergangen" ist.

Rechts oben über der Liste steht der Sortier-Button. Sein rechter Teil öffnet das Menü: Oben im Menü stehen die Kriterien der Liste, nach dem Trennstrich die sortierbaren Spalten. Welche Kriterien das sind und was sie bedeuten, beschreibt der Abschnitt [Kurse sortieren](#sort). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9949)" }](https://track.frentix.com/issue/OO-9949)

Ein eigenes Kriterium "Durchführungszeitraum" hat das Menü nicht. Nach dem Durchführungszeitraum sortieren Sie über die Spalten "Beginn" und "Ende": Wählen Sie die Spalte im Menü unter dem Trennstrich, oder klicken Sie in der Tabellenansicht auf ihren Spaltentitel. Der linke Teil des Sortier-Buttons zeigt danach die Spalte als aktives Kriterium, das Pfeilsymbol zeigt die Richtung. Ein Klick auf den linken Teil kehrt die Richtung um. Wie der Sortier-Button funktioniert, lesen Sie unter [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md#sorting).

![Der linke Teil des Sortier-Buttons zeigt das aktive Kriterium Beginn, der rechte Teil öffnet das Menü: oben Meistgenutzte, Neueste und Relevanz, unter dem Trennstrich die sortierbaren Spalten](assets/courses_sort_order_v2_de.png){ class="shadow lightbox" title="Tab Aktiv im Bereich Meine Kurse · 2026.12.09" }

!!! info "Wichtig"
    Nach "Beginn" sortiert die Liste chronologisch nach dem Beginndatum des Durchführungszeitraums, nach "Ende" nach dem Enddatum. Bei gleichem Datum sortiert sie alphabetisch nach dem Titel. Kurse ohne dieses Datum, also auch Kurse ohne Durchführungszeitraum, erscheinen in beiden Richtungen am Ende der Liste.

Ein Zeitabschnitt ist kein zweiter Begriff für den Durchführungszeitraum, sondern ein Zeitraum wie ein Semester oder Quartal, den Systemadministrator:innen zentral anlegen. Autor:innen können ihn als Durchführungszeitraum eines Kurses wählen, statt "Beginn- und Enddatum" einzutragen. Wie Systemadministrator:innen die Zeitabschnitte verwalten, beschreibt die Seite [Modul Zeitabschnitte](../../manual_admin/administration/Modules_Time_Period.de.md). Wie Sie Ihre Ansicht filtern, lesen Sie unter [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md).

Die Kurse lassen sich in der Tabellen- oder in der Listenansicht anzeigen. In der Tabellenansicht zeigen die Spalten "Beginn" und "Ende", wann ein Kurs stattfindet. Über das Zahnrad "Spalten auswählen" blenden Sie die beiden Spalten ein oder aus, auch wenn Ihre Organisation das Modul "Zeitabschnitte" nicht nutzt. Die Spalten "Zeitabschnitt" und "Zeitabschnitt Beschr." erscheinen dagegen nur, wenn Systemadministrator:innen das Modul eingeschaltet haben. [:octicons-tag-16:{ title="ab Release 20.3.9 / 21.0.3 (OO-9295)" }](https://track.frentix.com/issue/OO-9295){:target="_blank"}

### Kurse sortieren [:octicons-tag-16:{ title="ab Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943){:target="_blank"} {: #sort}

Haben Sie in "Meine Kurse" viele Kurse, holen Sie die gerade wichtigen nach oben: Kurse, mit denen Sie arbeiten, oder Kurse, in die Sie eben aufgenommen wurden. Klicken Sie dazu auf den rechten Teil des Sortier-Buttons rechts oben über der Liste, siehe das Bild im Abschnitt [Nach Durchführungszeitraum filtern und sortieren](#execution_period). Wählen Sie im Menü über dem Trennstrich "Meistgenutzte", "Neueste" oder "Relevanz". Die Kriterien richten sich nach Ihren eigenen Besuchen und Mitgliedschaften und stehen ohne weitere Einstellung zur Verfügung. Als Besuch zählt jedes Öffnen eines Kurses.

* **Meistgenutzte:** Oben stehen die Kurse, die Sie oft und vor kurzem geöffnet haben. Jedes Öffnen zählt, ältere Besuche zählen mit der Zeit immer weniger. Ein Kurs, den Sie vor Monaten oft genutzt haben, rutscht deshalb unter einen Kurs, den Sie diese Woche täglich öffnen. Kurse, die Sie nie geöffnet haben, stehen am Ende.
* **Neueste:** Oben stehen die Kurse, in die Sie zuletzt aufgenommen wurden, auch wenn Sie sie noch nie geöffnet haben. Massgebend ist der Tag, an dem Sie zum ersten Mal als Besitzer:in, Betreuer:in oder Teilnehmer:in in den Kurs eingetragen wurden, auch über eine Gruppe oder eine Durchführung im [Course Planner](Course_Planner/index.de.md). Kurse, in denen Sie nicht Mitglied sind, etwa weitere Treffer im Tab "Suche", stehen am Ende.
* **Relevanz:** verbindet beides. Ein Kurs, in den Sie neu aufgenommen wurden, erhält einen Vorsprung und steht in den ersten Tagen oben, auch bevor Sie ihn zum ersten Mal öffnen. Gegenüber einem Kurs, den Sie täglich nutzen, liegt er nach etwa einer Woche gleichauf. Öffnen Sie ihn nicht, sinkt er danach ab und steht nach etwa zwei Wochen deutlich tiefer. Der Vorsprung endet, sobald Sie den Kurs zum dritten Mal öffnen. Danach zählt nur noch, wie oft und wie kürzlich Sie ihn nutzen.

![Neuer, nie geöffneter Kurs startet über einem täglich genutzten, liegt nach etwa einer Woche gleichauf und sinkt dann ab](assets/courses_sort_relevance_v1_de.svg){ class="shadow lightbox" title="Verlauf der Sortierung Relevanz · 2026.12.10" }

Suchen Sie die Kurse, die Sie zuletzt besucht haben, wählen Sie "Meistgenutzte". Das Kriterium berücksichtigt neben der Häufigkeit, wie kürzlich Sie einen Kurs geöffnet haben: Ein Besuch von gestern zählt mehr als einer vom letzten Monat. Einen Kurs, den Sie gestern nur einmal geöffnet haben, finden Sie deshalb unter Umständen unter einem Kurs, den Sie diese Woche täglich nutzen.

Solange Sie kein anderes Kriterium wählen, ist die Liste nach "Titel" sortiert. OpenOlat merkt sich Ihre Wahl für Ihren nächsten Besuch der Liste.

Dieselben drei Kriterien bietet der [Autorenbereich](Authoring/index.de.md#sort_columns) im Sortier-Button an; auch dort gilt der Titel, solange Sie kein anderes Kriterium wählen. Auch die Kursliste unter `Coaching > Kurse` bietet die drei Kriterien an. Wonach sie dort ordnen und wie Sie die Reihenfolge umkehren, beschreibt [Coaching - Kurse: Kurse sortieren](Coaching_Courses.de.md#courses_sort). Das Widget "Kurse" auf der [Einstiegsseite des Coachings](Coaching/Widgets.de.md#widget_courses) ordnet seine Kurse fest nach Relevanz. Den Bereich "In Vorbereitung" mit den noch nicht veröffentlichten Lernressourcen sortieren Sie in der Tabellenansicht über die Spaltentitel.

![Welche Kursliste welche Sortierung anbietet und wonach sie beim Öffnen sortiert ist](assets/courses_sort_per_list_v1_de.svg){ class="shadow lightbox" title="Sortierung je Kursliste · 2026.12.10" }

### Suchen

Im Tab "Suche" finden Sie die Lernressourcen, in denen Sie Teilnehmer:in sind, und zusätzlich solche, die für Sie frei zugänglich oder buchbar sind. Geben Sie ein Stichwort oder einen Teil des Kurstitels ein: Die Suche findet alle Titel, die den Begriff an beliebiger Stelle enthalten. Kennen Sie die genaue Schreibweise nicht, setzen Sie den Stern `*` als Platzhalter für beliebig viele Zeichen ein: `Blog*` findet Kurse, deren Titel mit "Blog" beginnt, `ab*cd` Kurse, in deren Titel nach "ab" an späterer Stelle "cd" folgt. Setzen Sie den Suchbegriff in Anführungszeichen, zum Beispiel `"Blog"`, findet die Suche nur Kurse, deren Titel genau so lautet. Kurse, die Sie betreuen oder besitzen, suchen Sie unter `Coaching > Kurse`.

![Im Tab Suche grenzen ein Stichwort und die Filter wie Meine Ressourcen und Status die Treffer ein, der Sortier-Button mit dem Kriterium Beginn sortiert die Tabelle](assets/courses_search_v3_de.png){ class="shadow lightbox" title="Tab Suche im Bereich Meine Kurse · 2026.12.22" }

Im Tab "Suche" sind die Filter bereits eingeblendet. Anders als in den Tabs "Aktiv" und "Beendet" stehen hier auch die Filter "Meine Ressourcen" und "Status" zur Verfügung. "Meine Ressourcen" beschränkt die Treffer auf Lernressourcen, in denen Sie Teilnehmer:in sind. Unter "Status" wählen Sie "In Vorbereitung", "Aktiv" oder "Beendet".

Wenn Sie einen Kurs nicht finden, prüfen Sie, ob noch ein unerwünschter Filter aktiv ist, zum Beispiel "Resultat" mit dem Wert "Nicht bestanden". Solange ein Filter gesetzt ist, steht rechts neben den Tabs der Link "Filter entfernen". Er setzt alle Filter auf einmal zurück.

Sobald Sie den Kurs gefunden haben, können Sie ihn auch als Favorit markieren. Klicken Sie dazu auf das Fahnensymbol mit dem Hinweis "Bookmark setzen": in der Listenansicht rechts oben in der Kurszeile, in der Tabellenansicht in der ersten Spalte. Die leere, rot umrandete Fahne füllt sich rot, und der Kurs erscheint im Tab "Favoriten". Ein zweiter Klick entfernt das Bookmark wieder. Auf der Infoseite eines Kurses steht dafür der Button "Bookmark setzen" zur Verfügung. Beim nächsten Login finden Sie den Kurs direkt in Ihren Favoriten.

![Markierte Fahnensymbole rechts in der Zeile: leer zum Setzen des Bookmarks, rot gefüllt bei einem gesetzten Favoriten](assets/courses_bookmark_v2_de.png){ class="shadow lightbox" title="Tab Aktiv im Bereich Meine Kurse · 2026.12.09" }

## Bildungsprodukte

Im Bereich "Bildungsprodukte" finden Sie Angebote mit mehreren Kursen, zum Beispiel einen Lehrgang. Er erscheint, sobald Sie in einer Durchführung eingetragen sind, also in einem konkreten Angebot eines Bildungsprodukts mit eigenen Mitgliedern. Umfasst das Angebot genau einen Kurs (Typ "Einzelkurs"), steht dieser unter "Meine Kurse".

Fehlt der Bereich, obwohl Sie eingetragen sind, fragen Sie die Systemadministrator:innen: Sie schalten dafür den [Course Planner](../area_modules/Course_Planner/index.de.md) und die Einstellung [Produkte in "Kurse"](../../manual_admin/administration/Modules_Course_Planner.de.md#product_in_my_courses) ein.

Die Liste zeigt Ihre Durchführungen. Ein Klick auf den Titel öffnet die Struktur der Durchführung mit den Kursen und Lernressourcen, die zu ihr gehören. Die Spalte "Produkt" nennt zu jeder Durchführung das Bildungsprodukt, zu dem sie gehört, die Spalte "Fortschritt" Ihren Lernfortschritt darin. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9374)" }](https://track.frentix.com/issue/OO-9374){:target="_blank"}

Eine Durchführung, die Sie oft brauchen, markieren Sie mit dem Fahnensymbol in der ersten Spalte als Favorit. Sie erscheint dann zusätzlich als eigener Bereich vor "Bildungsprodukte". Der Bereich trägt den Titel der Durchführung, darunter ihren Zeitraum, sofern ein Beginn- oder Enddatum hinterlegt ist. Ein Klick darauf öffnet ihre Struktur direkt. [:octicons-tag-16:{ title="ab Release 20.0.2 (OO-8519)" }](https://track.frentix.com/issue/OO-8519)

![Zwei Durchführungen stehen als eigene Bereiche vor Bildungsprodukte, darunter die Liste mit Produkt, Beginn und Ende](assets/courses_educational_products_v2_de.png){ class="shadow lightbox" title="Bereich Bildungsprodukte im Menü Kurse · 2026.12.23" }

Die Filter-Tabs "Favoriten", "Alle", "Relevant" und "Beendet" schränken die Liste ein, das Suchfeld darüber durchsucht Titel und Kennzeichen der Durchführung und des Produkts. Was die einzelnen Tabs zeigen und welche Spalten zur Verfügung stehen, beschreibt der Abschnitt [Die Liste filtern](../area_modules/Coaching_Educational_Products.de.md#filter). Er gilt für alle Bereiche, die Bildungsprodukte auflisten.

Lernressourcen, die noch nicht veröffentlicht sind, finden Sie im Bereich "In Vorbereitung".

## In Vorbereitung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8506)" }](https://track.frentix.com/issue/OO-8506)

Hier sehen Sie die Lernressourcen, in denen Sie schon als Teilnehmer:in eingetragen sind, die aber noch nicht für Teilnehmende freigegeben sind. Sie stehen im Status "Vorbereitung", "Review" oder "Freigabe Betreuer:innen". Ein Klick auf "Mehr erfahren" öffnet die Infoseite der Lernressource. Dort zeigt der Kasten "Los geht's" die Meldung "Der Inhalt ist noch nicht verfügbar", und der Button "Kurs öffnen" bleibt für Teilnehmende inaktiv, bis der Kurs veröffentlicht ist.

![Markierte Meldung Der Inhalt ist noch nicht verfügbar mit der Bitte, es später erneut zu versuchen, darunter der inaktive Button Kurs öffnen](assets/courses_in_preparation_v2_de.png){ class="shadow lightbox" title="Infoseite eines Kurses im Bereich In Vorbereitung · 2026.10.02" }

Besitzer:innen öffnen den Kurs bereits im Status "Vorbereitung", Betreuer:innen ab dem Status "Freigabe Betreuer:innen".

Sortieren lässt sich diese Liste in der Tabellenansicht über die Spaltentitel, etwa "Titel der Lernressource" oder "Beginn". In die Tabellenansicht wechseln Sie über den Button "Tabellenansicht" über der Liste. Einen Sortier-Button hat die Liste nicht.

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Kurse >](../area_modules/Coaching_Courses.de.md)<br>
[Mit Tabellen arbeiten >](../basic_concepts/Table_Concept.de.md)<br>
[Modul Zeitabschnitte >](../../manual_admin/administration/Modules_Time_Period.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Coaching - Widgets >](../area_modules/Coaching/Widgets.de.md)<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Coaching - Bildungsprodukte >](../area_modules/Coaching_Educational_Products.de.md)

**Weiterführend**<br>
[Katalog 2.0: Übersicht >](../area_modules/catalog2.0/index.de.md)<br>
[Rollen und ihre Arbeitsbereiche >](../basic_concepts/Roles_Home_Areas.de.md)

**youtube**<br>
[Wo finde ich meine Kurse?](<https://www.youtube.com/embed/2sN32vLD9UY>)

[Zum Seitenanfang ^](#courses)
