# Modul Katalog {: #modul_catalog}

## Steckbrief

Name | Katalog
---------|----------
Verfügbar seit | Release 17.0 (OO-6145)
Voreinstellung | Katalog V2
Steuert | Welchen Katalog Benutzer:innen sehen: [Katalog 2.0](../../manual_user/area_modules/catalog2.0/index.de.md)

## Wozu dient das Modul "Katalog"? {: #purpose}

Systemadministrator:innen legen hier fest, ob Benutzer:innen einen Katalog sehen und welchen. Sie finden die Einstellung in der System-Administration unter:<br>
`Administration > Module > Katalog > Segment "Einstellungen"`

## Einstellungen {: #tab_settings}

Unter Modul "Katalog" stehen drei Optionen zur Wahl: "Kein Katalog", "Katalog V1" und "Katalog V2". Sobald ein Katalog gewählt ist, stehen über der Ansicht mehrere Schaltflächen nebeneinander, die Segmente. Mit "Katalog V1" sind es "Einstellungen" und "Konfiguration", mit "Katalog V2" sind es "Einstellungen", "Startseite", "Filter" und "Layout". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Bei "Kein Katalog" zeigt die Seite nur die Einstellungen.

Bei einer neuen Installation ist der Katalog V2 voreingestellt, der Katalog V1 samt seiner Katalogverwaltung ist ausgeschaltet. Nach einem Update aus einer älteren Version gilt die bisherige Einstellung weiter. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9562)" }](https://track.frentix.com/issue/OO-9562)

Ist der [Katalog V2](#config_catalog_v2) aktiviert, erscheinen zusätzliche Einstellungen:

- **Taxonomie:** die [Taxonomien](Modules_Taxonomy.de.md) des Katalogs als Links. Sie wählen sie im [Modul Lernressource](Modules_Learning_Resource.de.md#taxonomy).
- **Taxonomie bearbeitbar von:** die Option mit der Rolle Lernressourcenverwalter:in, siehe [Verwalten des Kataloges](#v2_admin).
- **Sortierung nach Priorität:** der Schalter für den Sortier-Button in den Auflistungen.
- **Web-Katalog:** der Schalter für den [Web-Katalog](#config_web-catalog).

Der Schalter "Sortierung nach Priorität" blendet in den Auflistungen des Katalogs den Sortier-Button ein, wie ihn [Mit Tabellen arbeiten](../../manual_user/basic_concepts/Table_Concept.de.md#sorting) beschreibt. Sein Standardkriterium "Relevanz" ordnet die Angebote zuerst nach ihrer Priorität, dann nach Beginndatum, Enddatum und Titel. Die Wirkung beschreibt die Seite [Katalog 2.0 - Sortierung/Reihenfolge](../../manual_user/area_modules/catalog2.0_sort_offers.de.md#sorting_microsites_by_priority). [:octicons-tag-16:{ title="ab Release 20.2 (OO-9039)" }](https://track.frentix.com/issue/OO-9039)

![Markierter Schalter Sortierung nach Priorität bei aktivem Katalog V2, Web-Katalog eingeschaltet](assets/modules_catalog_tab_settings_v2_de.png){ class="shadow lightbox" title="Segment Einstellungen im Modul Katalog" }

### Migration von Katalog V1 zu V2 [:octicons-tag-16:{ title="ab Release 17.0 (OO-6148)" }](https://track.frentix.com/issue/OO-6148) {: #migration_v1_v2}

Wer vom Katalog V1 auf den Katalog V2 umstellt, übernimmt die bestehende Katalogstruktur mit der Migration. Solange die Migration noch nicht gelaufen ist, zeigt das Segment "Einstellungen" bei aktivem Katalog V2 unterhalb der Einstellungen einen zweiten Abschnitt mit dem Titel "Migration". Er besteht aus einem Erklärtext, der die zu überführenden Objekte aufzählt, und dem Button "Migration starten".

Der Button öffnet den Bestätigungsdialog "Katalog 2.0 Migration" mit der Frage "Wollen Sie die Migration wirklich starten?" und den Buttons "Ja" und "Nein". Nach "Ja" überführt OpenOlat im Hintergrund:

- Die Katalogstruktur wird zu einer neuen Taxonomie: Titel, Kurztitel und Beschreibung des Katalogs werden zur Taxonomie, jede Kategorie zu einer Taxonomieebene. Die Taxonomie erscheint danach im Segment "Einstellungen" unter "Taxonomie" und in der System-Administration unter `Administration > Module > Taxonomie`.
- Titel, Kurztitel und Beschreibungen der Unterkategorien stehen auf den Microsites, den eigenen Seiten der Taxonomieebenen im Katalog.
- Katalogbilder werden als rechteckige Kacheln dargestellt; die Form lässt sich im Segment "Layout" ändern.
- Das Bild der obersten Katalogebene wird zum Hintergrundbild des Headers der Startseite.
- Auf der Startseite entstehen [Launcher](#tab_start_page), die Abschnitte der Startseite: ein Launcher "Taxonomieebene" für die neue Taxonomie, ein Launcher "Statischer Text" mit der Beschreibung der obersten Katalogebene und, falls Lernressourcen direkt auf der obersten Ebene lagen, ein Launcher "Ausgewählte Lernressourcen" mit diesen Lernressourcen.
- Im Segment "Filter" wird der Filter für die Taxonomieebenen angelegt, falls er noch fehlt.

Während die Migration läuft, ersetzt der Hinweis "Die Migration wurde gestartet." den Button. Nach Abschluss verschwindet der Abschnitt "Migration" dauerhaft; die Migration lässt sich nur einmal ausführen.

[Zum Seitenanfang ^](#modul_catalog)

---


## Konfiguration des Katalogs V1 {: #config_catalog_v1}

Wer mit dem Katalog V1 arbeitet, legt im Segment "Konfiguration" fest, wo der Katalog erscheint und wie neue Kategorien und Einträge eingereiht werden. Es erscheint, sobald im Segment "Einstellungen" der Katalog V1 gewählt ist:

- **Katalog in eigenem Bereich:** Der Katalog erscheint als eigener [Bereich](../../manual_user/area_modules/index.de.md) in der Hauptnavigation.
- **Mehrere Einträge zusammen hinzufügen:** Beim Hinzufügen von Lernressourcen zu einer Kategorie lassen sich mehrere Lernressourcen auf einmal auswählen.
- **Neue Kategorien hinzufügen** und **Neue Einträge hinzufügen:** Diese Auswahllisten legen fest, wo neue Kategorien und neue Einträge eingereiht werden. "Automatische Sortierung - Alphabetisch" sortiert sie alphabetisch, "Manuelle Sortierung - Am Anfang" und "Manuelle Sortierung - Am Ende" setzen sie an den Anfang oder ans Ende. Bei manueller Sortierung lässt sich die Reihenfolge danach von Hand ändern. Eine einzelne Kategorie kann in ihren eigenen Einstellungen von diesem Standard abweichen.

[Zum Seitenanfang ^](#modul_catalog)

---


## Konfiguration des Katalogs V2 {: #config_catalog_v2}

### Startseite {: #tab_start_page}

Was Personen auf der Startseite des Katalogs zuerst sehen, stellen Sie im Segment "Startseite" aus Launchern zusammen. Launcher sind die konfigurierbaren Abschnitte der Startseite, zum Beispiel eine Reihe mit den zuletzt veröffentlichten Kursen. Mit "Launcher hinzufügen" wählen Sie den Launchertyp.

Welche Inhalte ein Launcher zeigt, wählt OpenOlat automatisch nach dem Launchertyp aus. Die verfügbaren Launchertypen sind nachstehend beschrieben. Standardmässig ist ein Launcher vom Typ "Zuletzt veröffentlicht" aktiviert. Die Launchertypen "Beliebte Kurse", "Zuletzt veröffentlicht" und "Zufallsgenerator" gibt es nur einmal. Ist einer davon schon angelegt, fehlt er im Menü "Launcher hinzufügen".

Allen Launchern kann ein Name in verschiedenen Sprachen gegeben werden. Der Name erscheint dann als Kopfzeile über den Kacheln. Launcher können auch nur für spezifische Organisationen freigegeben werden. Wählen Sie dazu "Einschränkung auf Organisationen". Ausserdem kann separat bestimmt werden, ob ein Launcher im internen und/oder externen Katalog angezeigt wird.

![Dropdown-Menü Launcher hinzufügen mit allen verfügbaren Launchertypen, darunter eine Liste mit drei bereits konfigurierten Launchern](assets/modules_catalog_tab_settings_add_launcher_v1_de.png){ class="shadow lightbox" title="Segment Startseite im Modul Katalog" }


#### Launchertyp "Statischer Text"

In diesem Launcher kann manuell statischer Text hinzugefügt werden.


#### Launchertyp "Beliebte Kurse"

Die Reihenfolge der Angebote in diesem Launcher wird durch die Anzahl der Klicks auf Kursbausteine während der letzten 28 Tage bestimmt. Dabei werden nur Kurse mit Status "Veröffentlicht" berücksichtigt.


#### Launchertyp "Zuletzt veröffentlicht"

Die Angebote sind nach Veröffentlichungsdatum geordnet.


#### Launchertyp "Zufallsgenerator"

Die Angebote dieses Launchers erscheinen in zufälliger Reihenfolge.


#### Launchertyp "Taxonomieebene"

Taxonomie-Launcher nutzen die Fachbereiche des Katalogs. Ein Fachbereich ist eine Taxonomieebene, die einer Lernressource in ihren Metadaten zugewiesen ist ([Metadaten, Fachbereich](../../manual_user/area_modules/catalog2.0_angebote.de.md#offer_metadata)). Ein Klick auf eine Taxonomieebene im Launcher öffnet ihre Microsite, eine eigene Seite des Katalogs für diese Ebene. Die Microsite zeigt die Unterebenen und alle Kurse, die dieser Taxonomieebene zugeordnet sind. OpenOlat wählt die Angebote nach der Taxonomieebene automatisch aus und ordnet sie alphabetisch.<br>
Beim Konfigurieren dieses Launchers wählen Sie über das Feld "Typ", worauf sich der Launcher bezieht: [:octicons-tag-16:{ title="ab Release 21.0 (OO-9431)" }](https://track.frentix.com/issue/OO-9431){:target="_blank"}<br>
**Taxonomieebene:** Auswahl einer bestimmten Taxonomieebene. Der Launcher zeigt die Ebenen direkt unter der gewählten Ebene.<br>
**Taxonomie:** Auswahl einer Taxonomie aus den für den Katalog verfügbaren Taxonomien. Der Launcher zeigt die obersten Ebenen der gewählten Taxonomie.


#### Launchertyp "Ausgewählte Lernressourcen"

Die manuell hinzugefügten Lernressourcen können durch Klick auf Doppelpfeile vor den Einträgen geordnet werden.


#### Launchertyp "Ausgewählte Durchführungen"

Die manuell hinzugefügten Durchführungen können durch Klick auf Doppelpfeile vor den Einträgen geordnet werden.

[Zum Seitenanfang ^](#modul_catalog)

---


### Filter [:octicons-tag-16:{ title="ab Release 17.2 (OO-6326)" }](https://track.frentix.com/issue/OO-6326) {: #tab_filter}

Damit Personen in einer langen Angebotsliste schnell das Passende finden, verfeinern sie die Liste mit Filtern oder der Suche. Im Segment "Filter" legen Sie fest, welche Filter auf den Microsites (den Seiten der Taxonomieebenen) und der Suchergebnisseite zur Wahl stehen. Je nach Konfiguration von OpenOlat stehen diese Filter zur Verfügung: "Fachbereiche", "Taxonomieebene", "Angebotsart", "Durchführungsformat", "Zeitabschnitt", "Durchführungszeitraum", "Durchführungsort", "Lizenz", "Hauptsprache", "Lernressourcen Typ", "Autor:in" und "Zeitaufwand".

### Layout {: #tab_layout}

Im Segment "Layout" bestimmen Sie das Erscheinungsbild des Katalogs V2. Im Abschnitt "Header" passen Sie den "Titel Katalog" an und laden das "Hintergrundbild" für den Header der Startseite hoch.

Unter "Kacheln Taxonomieebenen Launcher" wählen Sie die Form der Kacheln der Microsites.

Unter "Angezeigte Informationen in Karte" wählen Sie, welche Angaben aus den Metadaten auf den Karten der Startseite erscheinen. Die Metadaten füllen Sie in der jeweiligen Lernressource aus:<br>
`Lernressource > Administration > Einstellungen > Tab "Metadaten"`


![Header mit Titel Katalog und Hintergrundbild-Upload (1324 x 240 px, maximal 2.0 MB), Formwahl der Taxonomiekacheln und Checkliste der Karteninformationen](assets/modules_catalog_tab_layout_v1_de.png){ class="shadow lightbox" title="Segment Layout im Modul Katalog" }

[Zum Seitenanfang ^](#modul_catalog)

---


### Verwalten des Kataloges [:octicons-tag-16:{ title="ab Release 17.1 (OO-6201)" }](https://track.frentix.com/issue/OO-6201) {: #v2_admin}

Der Katalog V2 ist nach den Fachbereichen einer Taxonomie gegliedert. Wer diese Gliederung pflegt, öffnet sie auf der Startseite des Katalogs mit dem Link "Katalog-Verwaltung". Voraussetzung ist das eingeschaltete [Modul Taxonomie](Modules_Taxonomy.de.md). Den Link sehen:

- Administrator:innen
- Personen mit dem Verwaltungsrecht für einen Fachbereich
- Personen mit der Rolle [Lernressourcenverwalter:in](../../manual_user/basic_concepts/Roles/index.de.md#org), wenn diese Rolle im Segment "Einstellungen" unter "Taxonomie bearbeitbar von" gewählt ist

In der Katalog-Verwaltung wählen Sie die aktuelle Taxonomie, erstellen und importieren neue Taxonomieebenen und löschen Ebenen. Die Aktionen "Taxonomie importieren" und "Taxonomie exportieren" haben Administrator:innen und die Rollen, die unter "Taxonomie bearbeitbar von" gewählt sind.

Löschen Sie eine Taxonomieebene, entfernt OpenOlat ihre Zuordnung bei den Lernressourcen. Die Lernressourcen bleiben erhalten; damit sie wieder auf einer Microsite stehen, weisen Sie ihnen eine andere Taxonomieebene zu.

!!! warning "Achtung"

    Änderungen an Fachbereichen, Verschlagwortung und Taxonomie können auch andere Bereiche betreffen, in denen die Taxonomie benutzt wird, zum Beispiel ePortfolio-Einträge, Produkte und Durchführungen im Course Planner und den Dokumentenpool.

![Liste der Fachbereiche mit Kennzeichen, Erstelldatum und Anzahl Unterebenen](assets/modules_catalog_management2_v1_de.png){ class="shadow lightbox" title="Seite Katalog-Verwaltung" }

Das Recht zur Verwaltung eines Katalog- bzw. Fachbereichteils kann verschiedenen Personen gegeben werden. Initial vergeben Administrator:innen dieses Recht. Wählen Sie in der Katalog-Verwaltung den gewünschten (Teil-)Fachbereich und dann den Tab "Verwaltung". [:octicons-tag-16:{ title="ab Release 20.1 (OO-8544)" }](https://track.frentix.com/issue/OO-8544)

![Tab Verwaltung und Button Verwalter:in hinzufügen hervorgehoben, keine Verwalter:innen eingetragen](assets/modules_catalog_management4_v1_de.png){ class="shadow lightbox" title="Taxonomieebene Ski Jumping in der Katalog-Verwaltung" }


Für Benutzer:innen mit diesem Recht gilt:

- **Bearbeiten:** Sie können Elemente innerhalb der Taxonomieebenen bearbeiten, verschieben, löschen oder neue Unterebenen erstellen.
- **Vererbung:** Wer auf einer höheren Ebene Rechte hat (z. B. auf Institutsebene), darf automatisch auch die darunter liegenden Ebenen (z.B. Studiengänge) bearbeiten.
- **Weitergabe:** Diese Rechte können von oben nach unten weitergegeben werden.<br>
Beispiel: Eine Administrator:in gibt einer Person die Rechte für eine Taxonomieebene darunter (z.B. Fakultät). Diese Person kann dann selbst anderen innerhalb dieser Fakultät ähnliche Rechte geben: auch für untergeordnete Bereiche.

Taxonomien, Ebenentypen (Arten von Taxonomieebenen, etwa "Fach") und Kompetenzen (Verbindungen von Personen mit Taxonomieebenen) werden in der System-Administration verwaltet, siehe [Modul Taxonomie](Modules_Taxonomy.de.md):<br>
`Administration > Module > Taxonomie`

[Zum Seitenanfang ^](#modul_catalog)

---


## Erstellung von passendem Bildmaterial für den Katalog {: #pictures_for_the_catalog}

Damit Bilder im Katalog nicht an der falschen Stelle beschnitten werden, wählen Sie Grösse und Ausschnitt passend zu ihrem Platz. Die folgenden Abschnitte nennen die Bildgrössen und zeigen, was OpenOlat bei anderen Dimensionen tut. Die Schemata legen Sie im Grafikprogramm als Richtlinie über Ihr Bild, um den passenden Ausschnitt zu wählen.

### Hintergrundbilder {: #background_images}

Für die Hintergründe der Taxonomieunterseiten sowie der Startseite werden Bilddimensionen von 1324 x 240 px empfohlen. Die maximale Dateigrösse für den Upload beträgt 2.0 MB für die Startseite und 5.0 MB für eine Taxonomieebene. Ist das Bild höher als 240 px, nimmt OpenOlat einen passenden Ausschnitt aus der Mitte. Das Hintergrundbild einer Taxonomieebene laden Sie in der Katalog-Verwaltung bei der Ebene im Tab "Metadaten" im Feld "Hintergrundbild" hoch. Das Hintergrundbild für die Startseite finden Sie im Segment "Layout".

Die Schnittmasken zeigen, welchen Ausschnitt des Bildes OpenOlat auf dem Handy und auf dem Laptop anzeigt:

**Hintergrund für den Start**

![Schnittmaske für das Hintergrundbild: Vollbild 1324x240 px, Mobile-Ausschnitt 340x240 px, Laptop-Ausschnitt 1024x240 px, Textzone Suche und Titel ca. 500x60 px](assets/catalog_background_start.png){ class="shadow lightbox" title="Hintergrundbild der Startseite" }

**Hintergrund für die Taxonomieebenen**

![Schnittmaske für das Taxonomie-Hintergrundbild: Vollbild 1324x240 px, Mobile-Ausschnitt 340x240 px, Laptop-Ausschnitt 1024x240 px, halbtransparenter Textbalken oben links](assets/catalog_background_taxonomy.png){ class="shadow lightbox" title="Hintergrundbild einer Taxonomieebene" }

### Taxonomie-Launcher-Bilder {: #taxonomy_launcher_images}

Ob die Kacheln eines Taxonomie-Launchers rechteckig oder quadratisch sind, legen Sie im Segment "Layout" unter "Kacheln Taxonomieebenen Launcher" fest. Rechteckige Kacheln haben ein Seitenverhältnis von 2,4 zu 1, die besten Resultate ergibt ein Bild mit 240 x 100 px. Quadratische Kacheln haben ein Seitenverhältnis von 1 zu 1. Das Bild einer Taxonomieebene laden Sie in der Katalog-Verwaltung bei der Ebene im Tab "Metadaten" im Feld "Teaserbild" hoch. Über dem unteren Rand des Bildes liegt ein halbtransparenter Balken mit dem Titel der Ebene.

**Rechteckig**

![Schema der rechteckigen Kachel: Teaserbild 240 x 100 px, am unteren Rand ein halbtransparenter Titelbalken von ca. 36 px](assets/catalog_taxteaser_de.png){ class="shadow lightbox" title="Rechteckige Kachel einer Taxonomieebene · 2026.11.03" }

**Quadratisch**

![Schema der quadratischen Kachel mit halbtransparentem Titelbalken am unteren Rand](assets/catalog_taxteaser_square.png){ class="shadow lightbox" title="Quadratische Kachel einer Taxonomieebene" }

### Kursbilder {: #course_images}

Kursbilder legen Sie direkt im Kurs fest. Sie sollten die Dimensionen 570 x 380 px nicht überschreiten, sonst nimmt OpenOlat auch hier einen passenden Ausschnitt aus der Mitte.

![Schema des Kursbilds mit den empfohlenen Massen 570x380 px](assets/catalog_course.png){ class="shadow lightbox" title="Kursbild im Katalog" }

[Zum Seitenanfang ^](#modul_catalog)

---

## Konfiguration des Web-Katalogs [:octicons-tag-16:{ title="ab Release 20.0 (OO-8002)" }](https://track.frentix.com/issue/OO-8002) {: #config_web-catalog}

Der Web-Katalog ist ein nach aussen gespiegelter Katalog, auf den auch Personen zugreifen können, die noch nicht in OpenOlat registriert sind. Erst bei der Buchung eines Kurses führt OpenOlat die Besucher:innen durch den Registrierungsprozess.

Sie schalten den Web-Katalog im Segment "Einstellungen" mit dem Schalter "Web-Katalog" ein. Der Schalter erscheint, wenn dort der Katalog V2 gewählt ist. Mit dem Schalter "Link auf Login-Seite" erscheint auf der Login-Seite ein Link, über den der Web-Katalog ohne Login erreichbar ist.

Mit dem Schalter "Web-Katalog vorübergehend deaktiviert" schalten Sie den Web-Katalog vorübergehend ab. Besucher:innen sehen dann statt der Angebote die Meldung "Katalog temporär nicht verfügbar".

Den Namen Ihrer Organisation in den Seitentiteln des Web-Katalogs tragen Sie im Modul "SEO / OAI-PMH-Metadaten" ein. Welche Seitentitel, Beschreibungen und Vorschaubilder der Web-Katalog an Suchmaschinen weitergibt und beim Teilen eines Links zeigt, steht unter [Modul SEO / OAI-PMH-Metadaten: Seitentitel und Link-Vorschau im Web-Katalog](Modules_OAI.de.md#web_catalog_preview). [:octicons-tag-16:{ title="ab Release 21.1.3 (OO-10078)" }](https://track.frentix.com/issue/OO-10078)

![Bei gewähltem Katalog V2 markiert: die Schalter Web-Katalog, Web-Katalog vorübergehend deaktiviert und Link auf Login-Seite](assets/modules_catalog_web-catalog_v2_de.png){ class="shadow lightbox" title="Web-Katalog im Segment Einstellungen · 2026.11.03" }

[Zum Seitenanfang ^](#modul_catalog)


---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Katalog 2.0: Übersicht >](../../manual_user/area_modules/catalog2.0/index.de.md)<br>
[Modul Taxonomie >](Modules_Taxonomy.de.md)<br>
[Katalog 2.0 - Sortierung/Reihenfolge >](../../manual_user/area_modules/catalog2.0_sort_offers.de.md)<br>
[Bereiche und Module >](../../manual_user/area_modules/index.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../manual_user/basic_concepts/Roles/index.de.md)<br>
[Modul SEO / OAI-PMH-Metadaten >](Modules_OAI.de.md)<br>
[Modul Lernressource >](Modules_Learning_Resource.de.md)<br>
[Katalog 2.0 - Angebote >](../../manual_user/area_modules/catalog2.0_angebote.de.md)<br>
[Mit Tabellen arbeiten >](../../manual_user/basic_concepts/Table_Concept.de.md)

**Weiterführend**<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#modul_catalog)


