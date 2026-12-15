# Allgemeine Funktionen: Infoseite {: #general_functions_info}

## Wozu dient die Infoseite? [:octicons-tag-16:{ title="ab Release 10.0 (OO-984)" }](https://track.frentix.com/issue/OO-984){:target="_blank"} {: #purpose}

Wer überlegt, ob ein Kurs der richtige ist, findet auf der Infoseite alles, was vor dem Buchen oder Öffnen zählt: Beschreibung, Termine, Lernziele, Dozent:innen und den Preis. Jede Lernressource hat eine Infoseite, ebenso jede Durchführung im Course Planner. Einen Teil der Angaben erzeugt OpenOlat selbst, den Rest tragen Besitzer:innen der Lernressource in den Einstellungen ein. Nach der Veröffentlichung sehen Interessierte die Infoseite, auch ohne Buchung und bevor sie die Lernressource betreten. Das lohnt sich besonders, wenn Sie die Zielgruppe vorab informieren möchten, etwa bei einem kostenpflichtigen Kurs.

Sie rufen die Infoseite im Kurs über den Link "Infoseite" in der Toolbar auf, in der Kursübersicht und im Katalog über "Mehr erfahren". Die Aufrufwege finden Sie unter [Wo findet man die Infoseite?](#access).

![Infoseite eines Kurses mit Aktionen, Fakten, Abschnitten, Los geht's mit Buchen, Terminen, Lizenz, Bewertung und Kommentar](../assets/general_functions_infopage_course_example_v2_de.png){ class="shadow lightbox" title="Infoseite eines Kurses im Katalog · 2026.12.09" }

[Zum Seitenanfang ^](#general_functions_info)

---


## Informationen der Infoseite [:octicons-tag-16:{ title="ab Release 21.1 (OO-8728)" }](https://track.frentix.com/issue/OO-8728){:target="_blank"} {: #content}

Die Infoseite trennt zwei Fragen in zwei Spalten. Links steht, worum es geht: Kopf, Fakten, Abschnitte, Lizenz und Bewertung. Rechts steht, was Sie betrifft und was Sie als Nächstes tun können: Titelbild, "Los geht's", "Mein Kurs" oder "Mein Bildungsprodukt" und Termine.

Die Tabelle zeigt, woraus die Infoseite besteht, von oben nach unten. Die Spalte "Im Bild" sagt, ob das Element im Bild oben zu sehen ist. Die Pfade beziehen sich auf die Einstellungen der Lernressource: `Kurs > Administration > Einstellungen`. "nur Kurs" heisst, dass andere Lernressourcen diese Einstellung nicht haben. Ein Element erscheint nur, wenn es einen Inhalt hat.

| Element | Im Bild | Als Autor:in einstellen unter | Nur mit Administration |
|---|---|---|---|
| **Kopf** | | | |
| Kennzeichen | ja | Tab "Metadaten" | nein |
| Typ | ja | automatisch | nein |
| Titel | ja | Tab "Metadaten" | nein |
| Bookmark setzen | ja | automatisch | nein |
| [Teilen](../../basic_concepts/Navigation.de.md#share): teilt den Link auf die Infoseite, aus dem Katalog und bei einer Durchführung den Link auf das Angebot [:octicons-tag-16:{ title="ab Release 21.1 (OO-9693)" }](https://track.frentix.com/issue/OO-9693){:target="_blank"} | ja | automatisch | nein |
| [Als PDF herunterladen](Download_PDF.de.md) | ja | automatisch | PDF Generator |
| Teaser | ja | Tab "Info" | nein |
| Durchführungsformat | ja | nur Kurs: Tab "Metadaten" | nein |
| Fachbereiche | ja | Tab "Metadaten" | Taxonomie |
| **Rechte Spalte** | | | |
| Titelbild oder Teaser-Film | ja | Tab "Info" | nein |
| [Los geht's](Get_Started.de.md) mit Buchen oder Öffnen [:octicons-tag-16:{ title="ab Release 20.2 (OO-9042)" }](https://track.frentix.com/issue/OO-9042){:target="_blank"} | ja | automatisch, Angebote unter Tab "Freigabe" | nein |
| [Mein Bildungsprodukt](My_Educational_Product.de.md) mit [Buchung stornieren](My_Educational_Product.de.md#cancel_booking) | nein | nur Durchführung: automatisch für Teilnehmende, wenn das Angebot die Stornierung erlaubt | nein |
| [Mein Kurs](My_Course.de.md): Fortschritt, Status, Punkte, Note, Gruppen und [Kurs verlassen](My_Course.de.md#leave_course), bei einer Durchführung vom Typ Einzelkurs "Buchung stornieren" | nein | automatisch für Mitglieder; Fortschritt, Status, Punkte und Note nur Kurs | nein |
| Termine | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | Termine / Absenzen |
| **Fakten** | | | |
| Durchführungszeitraum | ja | nur Kurs: Tab "Durchführung" | nein |
| Termine | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | Termine / Absenzen |
| Ort | ja | nur Kurs: Tab "Durchführung", Feld "Durchführungsort" | nein |
| Autor:innen / Durchführung mit | ja | Tab "Info" | nein |
| Hauptsprache | ja | Tab "Info" | nein |
| Zeitaufwand | ja | Tab "Info" | nein |
| Kreditpunkte | nein | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | Kreditpunkte |
| Zertifikat | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | nein |
| Teilnehmer:innen | nein | nur Durchführung | nein |
| **Abschnitte** | | | |
| Beschreibung | ja | Tab "Info" | nein |
| Gliederung | nein | nur Durchführung | nein |
| Lernen Sie Ihre Dozent:innen kennen | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | nein |
| Lernziele | ja | nur Kurs: Tab "Info", Abschnitt "Erweiterte Informationen" | nein |
| Voraussetzungen | ja | nur Kurs: Tab "Info", Abschnitt "Erweiterte Informationen" | nein |
| Bescheinigung | ja | nur Kurs: Tab "Info", Abschnitt "Erweiterte Informationen" | nein |
| Kategorien | nein | Tab "Katalog" | Katalog V1 |
| **Unten** | | | |
| Lizenz | ja | Tab "Metadaten" | Lizenzen |
| Bewertung | ja | automatisch | Bewertung |
| Kommentare | ja | automatisch | Kommentar |

Einige Elemente erscheinen erst, wenn Systemadministrator:innen das zugehörige Modul in der System-Administration eingeschaltet haben. Die Schaltfläche "Als PDF herunterladen" braucht den [PDF Generator](../../../manual_admin/administration/External_Tools_-_Administration/index.de.md#pdf_generator). Bewertung und Kommentare schalten Systemadministrator:innen im [Modul Lernressource](../../../manual_admin/administration/Modules_Learning_Resource.de.md) ein, Lizenzen unter [Lizenzen](../../../manual_admin/administration/Licenses.de.md), Fachbereiche im [Modul Taxonomie](../../../manual_admin/administration/Modules_Taxonomy.de.md). Termine setzen das [Modul Termine / Absenzen](../../../manual_admin/administration/Modules_Events_and_Absences.de.md) voraus. Kreditpunkte richten Systemadministrator:innen in der [e-Assessment Administration](../../../manual_admin/administration/e-Assessment_Credit_Points.de.md) ein.

Technische Angaben wie die ID, den externen Link und die Verantwortlichen zeigt die Infoseite nicht. Sie stehen im Fenster "Über diesen Kurs", siehe [Über diesen Kurs: Fenster öffnen](../Technical_Information_on_Resources_and_Usage.de.md#open).

!!! note "Hinweis"

    Finden Sie als Teilnehmer:in kaum Informationen auf der Infoseite, haben die Besitzer:innen der Lernressource die Seite noch nicht weiter eingerichtet. Sprechen Sie Ihre Betreuer:innen darauf an.

Auf dem Smartphone oder in einem Browserfenster, das schmaler als 992 Pixel ist, stehen alle Kästen in einer Spalte untereinander. Die Reihenfolge ist fest: Titelbild, Kopf, "Los geht's", "Mein Kurs" oder "Mein Bildungsprodukt", Fakten, Abschnitte, Termine, Lizenz und Bewertung. Ab 768 Pixel Breite steht das Titelbild neben dem Titel, wie im folgenden Bild.

![Infoseite in schmalem Fenster in einer Spalte: Titel mit Titelbild daneben, darunter untereinander Los geht's und Fakten](../assets/general_functions_infopage_narrow_v2_de.png){ class="shadow lightbox" title="Infoseite in schmalem Fenster · 2026.12.09" }

[Zum Seitenanfang ^](#general_functions_info)

---


## Los geht's, Mein Kurs und Mein Bildungsprodukt {: #get_started_my_course}

In der rechten Spalte der Infoseite sehen Sie, was Sie als Nächstes tun können und wie weit Sie im Kurs sind. Die Kästen füllt OpenOlat selbst, je nach Ihrer Rolle, den Einstellungen des Kurses und dem, was Sie gebucht haben: einen Kurs oder eine Durchführung. Öffnen Sie die Infoseite im Kurs, sind Sie schon dort: Rechts steht dann nur "Mein Kurs".

Eine Durchführung ist der konkrete Durchgang eines Bildungsangebots, mit Zeitraum, Ort, Mitgliedern und einem oder mehreren Kursen. Buchen Sie eine Durchführung, werden Sie Mitglied ihrer Kurse. Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs und wird wie ein einzelner Kurs angeboten. Wie Durchführungen im Course Planner entstehen, beschreibt [Course Planner: Durchführungen](../../area_modules/Course_Planner_Implementations/index.de.md#definition). Unter `Kurse` heisst der Bereich mit Ihren Durchführungen "Bildungsprodukte". Diesen Bereich gibt es nur, wenn Systemadministrator:innen ihn eingeschaltet haben, siehe [Produkte in "Kurse"](../../../manual_admin/administration/Modules_Course_Planner.de.md#product_in_my_courses).

Jeder Kasten hat eine eigene Seite:

| Kasten | Wozu |
|---|---|
| [Los geht's](Get_Started.de.md) | Führt Sie in den Kurs oder zur Buchung, mit der Aktion, die zu Ihrer Lage passt. |
| [Mein Kurs](My_Course.de.md) | Zeigt Mitgliedern ihren eigenen Stand im Kurs, darunter die Schaltfläche "Kurs verlassen". |
| [Mein Bildungsprodukt](My_Educational_Product.de.md) | Zeigt Teilnehmenden einer Durchführung die Schaltfläche "Buchung stornieren". |

Im Kopf der Infoseite steht ausserdem die Schaltfläche [Als PDF herunterladen](Download_PDF.de.md). Damit laden Sie die Infoseite als Flyer im PDF-Format herunter.

Auf der Infoseite treten Sie auch wieder aus. Welcher Weg Ihrer ist, hängt davon ab, was Sie gebucht haben: Einen Kurs verlassen Sie im Kasten "Mein Kurs", die Buchung einer Durchführung stornieren Sie im Kasten "Mein Bildungsprodukt". In der rechten Spalte steht einer der beiden Kästen, unten darin die Schaltfläche zum Austreten:

| Kasten | Schaltfläche unten im Kasten | Fehlt die Schaltfläche |
|---|---|---|
| "Mein Kurs" | "Kurs verlassen", bei anderen Lernressourcen etwa "Wiki verlassen", siehe [Kurs verlassen](My_Course.de.md#leave_course). Haben Sie eine Durchführung gebucht, die wie ein einzelner Kurs angeboten wird, steht hier "Buchung stornieren" oder "Buchung kostenpflichtig stornieren", siehe [Einzelkurs stornieren](My_Educational_Product.de.md#cancel_booking_single_course). | Haben Sie den Kurs als Teil einer Durchführung gebucht, öffnen Sie deren Infoseite: im Katalog oder unter `Kurse > Bildungsprodukte` über "Mehr erfahren". Was Sie gebucht haben, sehen Sie in Ihren [Buchungsaufträgen](../../personal_menu/Bookings.de.md). Die übrigen Gründe nennt [Kurs verlassen](My_Course.de.md#leave_course); fragen Sie im Zweifel Ihre Betreuer:innen. |
| "Mein Bildungsprodukt" | "Buchung stornieren" oder "Buchung kostenpflichtig stornieren", siehe [Buchung stornieren](My_Educational_Product.de.md#cancel_booking). | Den Kasten gibt es nur, wenn Sie stornieren können. Fehlt er, fragen Sie Ihre Betreuer:innen. |

Ob "Kurs verlassen" erscheint, legen die Besitzer:innen des Kurses fest. Ob "Buchung stornieren" erscheint, legen bei einer Durchführung die Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen im Angebot fest; diese Rollen beschreibt [Rollen und Rechte im Course Planner](../../area_modules/Course_Planner/index.de.md#roles_rights).

[Zum Seitenanfang ^](#general_functions_info)

---


## Wo findet man die Infoseite? {: #access}

### Aufruf der Infoseite in der Kursübersicht {: #access_course_overview}

In Ihrer Kursübersicht öffnen Sie die Infoseite eines Kurses mit "Mehr erfahren" neben der Schaltfläche "Öffnen":<br>
`Kurse > Mehr erfahren`

Gehört der Kurs zu einer Durchführung, die wie ein einzelner Kurs angeboten wird, öffnet "Mehr erfahren" die Infoseite der Durchführung.

![Link Mehr erfahren neben dem Button Öffnen eines Kurses markiert](../assets/general_functions_infopage_access_courses_v1_de.png){ class="shadow lightbox" title="Kursübersicht Kurse im Tab Aktiv" }


[Zum Seitenanfang ^](#general_functions_info)

---


### Aufruf der Infoseite im Katalog {: #access_catalog}

In der Kachelansicht des Katalogs öffnen Sie die Infoseite mit "Mehr erfahren" rechts unten oder mit einem Klick auf das Bild.

![Bild und Link Mehr erfahren rechts unten neben dem Button Öffnen markiert](../assets/general_functions_infopage_access_catalog_tile_v1_de.png){ class="shadow lightbox" title="Kachel eines Kurses im Katalog" }

In der Listenansicht klicken Sie den Link "Mehr erfahren" oder den Titel der Lernressource.

![Titel eines Kurses und Link Mehr erfahren in der gleichnamigen Spalte markiert](../assets/general_functions_infopage_access_catalog_list_v1_de.png){ class="shadow lightbox" title="Listenansicht des Katalogs" }

[Zum Seitenanfang ^](#general_functions_info)

---


### Aufruf der Infoseite innerhalb eines Kurses {: #access_within_a_course}

Haben Sie einen Kurs geöffnet, wählen Sie den Link "Infoseite" mit dem Info-Symbol in der Toolbar. Dieselbe Seite erreichen Sie auch in jeder anderen geöffneten Lernressource über die Toolbar. Gehört der Kurs zu einer Durchführung, die wie ein einzelner Kurs angeboten wird, öffnet der Link die Infoseite der Durchführung.

![Link Infoseite mit Info-Symbol als erstes Werkzeug markiert, daneben Lernpfad, Termine und Kurssuche](../assets/general_functions_infopage_access_toolbar_v2_de.png){ class="shadow lightbox" title="Toolbar eines geöffneten Kurses · 2026.09.29" }

[Zum Seitenanfang ^](#general_functions_info)

---


### Aufruf der Infoseite zu sonstigen Lernressourcen {: #access_other_learning_resources}

Die Infoseite zu sonstigen Lernressourcen rufen Sie gleich auf wie die Infoseite der Kurse. Im Autorenbereich führt kein Link direkt zur Infoseite: Öffnen Sie die Lernressource und wählen Sie dort "Infoseite" in der Toolbar.

Die Angaben zur Verwendung, etwa in welchen Kursen die Lernressource eingebunden ist, stehen nicht auf der Infoseite, sondern im Fenster, das nach dem Typ der Lernressource heisst, zum Beispiel "Über diesen Test", siehe [Information zur Verwendung](../Technical_Information_on_Resources_and_Usage.de.md#usage).

[Zum Seitenanfang ^](#general_functions_info)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Navigation >](../../basic_concepts/Navigation.de.md)<br>
[Externe Werkzeuge: Übersicht >](../../../manual_admin/administration/External_Tools_-_Administration/index.de.md)<br>
[Modul Lernressource >](../../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Lizenzen >](../../../manual_admin/administration/Licenses.de.md)<br>
[Modul Taxonomie >](../../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Modul Termine / Absenzen >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](../../../manual_admin/administration/e-Assessment_Credit_Points.de.md)<br>
[Über diesen Kurs: Technische Informationen und Verwendung >](../Technical_Information_on_Resources_and_Usage.de.md)<br>
[Course Planner: Durchführungen >](../../area_modules/Course_Planner_Implementations/index.de.md)<br>
[Modul Course Planner >](../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../../personal_menu/Bookings.de.md)<br>
[Course Planner: Übersicht >](../../area_modules/Course_Planner/index.de.md)

**Weiterführend**<br>
[Infoseite: Los geht's >](Get_Started.de.md)<br>
[Infoseite: Mein Kurs >](My_Course.de.md)<br>
[Infoseite: Mein Bildungsprodukt >](My_Educational_Product.de.md)<br>
[Infoseite: Als PDF herunterladen >](Download_PDF.de.md)<br>
[Kurseinstellungen >](../Course_Settings/index.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../Course_Settings_Share/index.de.md)

[Zum Seitenanfang ^](#general_functions_info)
