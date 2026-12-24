# Angebotskonzepte {: #offer_concepts}

Mit einem Angebot erhalten Benutzer:innen Zugang zu einem Kurs, einer Durchführung oder einer Gruppe. Bei den meisten Angebotsarten buchen sie das Angebot und werden so Mitglied. Diese Seite erklärt, was ein Angebot ist, was die Karte eines Angebots im Katalog zeigt und wo Angebote erscheinen. Die Unterseiten beschreiben die einzelnen Themen:

| Thema | Wozu |
|---|---|
| [Angebote erstellen](Offer_Create.de.md) | Wo Sie Angebote anlegen, welche Angebotsarten es für Kurse, Durchführungen und Gruppen gibt und welche weiteren Bedingungen Sie im Angebot festlegen. |
| [Was kann angeboten werden?](Offer_Objects.de.md) | Was Sie bei Kursen, Durchführungen, Gruppen und sonstigen Lernressourcen jeweils beachten, etwa Voraussetzungen und Bestätigung der Mitgliedschaft, und wo Benutzer:innen das Angebot finden. |
| [Bezahlung und Kreditpunkte](Offer_Payment.de.md) | Wie Sie ein Angebot mit PayPal oder, bei Durchführungen im Course Planner, per Rechnung kostenpflichtig anbieten. Dazu, dass die Angabe "Kreditpunkte" auf der Karte im Katalog kein Preis ist, sondern zeigt, wie viele Kreditpunkte ein Kurs bei erfolgreichem Abschluss vergibt. |
| [Stornierung](Offer_Cancellation.de.md) | Nur bei Durchführungen: ob und bis wann Teilnehmende eine Buchung selbst stornieren und wie Kursplaner:innen, Administrator:innen und Produktbesitzer:innen eine Buchung stornieren. |


## Was ist ein Angebot? {: #offers}

Sind Kurse und andere Lerninhalte in OpenOlat erstellt, bestimmen Sie, welche Benutzer:innen wann darauf zugreifen. Den Zugriff (Freigabe) gewähren Sie auf zwei Arten:

* **Privat:** Tragen Sie registrierte OpenOlat-Benutzer:innen unter `Kurs > Administration > Mitgliederverwaltung` ein, werden sie Mitglieder des Kurses oder der Lernressource und greifen darauf zu.

* **Buchbare und offene Angebote:** Besitzer:innen fügen dem Kurs ein Angebot hinzu. Benutzer:innen finden das Angebot im Katalog und werden Mitglied, indem sie es buchen.<br>
Für denselben Kurs erstellen Sie auch mehrere Angebote für verschiedene Zielgruppen.<br>
So bieten Sie einen Kurs zum Beispiel internen Benutzer:innen kostenlos an und mit einem zweiten Angebot Externen kostenpflichtig.<br>
Ob ein Angebot im Katalog für alle oder nur für bestimmte Organisationseinheiten erscheint, legen Sie im Angebot fest, siehe [Wo können Angebote gezeigt werden?](#show_offers). Mit der Angebotsart "Ohne Buchung" braucht es nicht einmal eine Mitgliedschaft, siehe [Die Angebotsarten](Offer_Create.de.md#offer_types).

Auch Gruppen haben Angebote. Eine buchbare Gruppe finden Benutzer:innen nicht im Katalog, sondern unter `Gruppen > Veröffentlichte Gruppen`, siehe [Gruppen anbieten](Offer_Objects.de.md#what_is_offered_groups).

**Beispiel für Kursangebote im Katalog:**
![Vier Kurskarten im Launcher "Ausgewählte Lernressourcen" mit Typ, Titel und Fachbereich, darüber das Suchfeld](../assets/offer_concepts_example_v1_de.png){ class="shadow lightbox" title="Startseite des Katalogs" }

[Mehr zu Angeboten >](../../area_modules/catalog2.0/index.de.md)

[zum Seitenanfang ^](#offer_concepts)

---


## Was kann in Angeboten gezeigt werden? {: #offers_card}

Im Katalog erscheint ein Angebot als Karte oder als Zeile der Listenansicht. Dazu kommen Regeln, die im Katalog nicht sichtbar sind: wann und wo das Angebot erscheint.

Welche Angaben eine Karte zeigt, legen Systemadministrator:innen für alle Karten einheitlich in der System-Administration fest:<br>
`Administration > Module > Katalog > Segment "Layout" > Abschnitt "Launchers"`

Der Titel erscheint immer, die übrigen Angaben stehen zur Auswahl:

* Durchführungsformat
* Zertifikat
* Kreditpunkte
* Kennzeichen
* Typ
* Titel
* Teaser
* Autor:innen
* Zeitaufwand
* Hauptsprache
* Durchführungszeitraum
* Durchführungsort
* Fachbereiche / Katalog

[zum Seitenanfang ^](#offer_concepts)

---


## Wo können Angebote gezeigt werden? {: #show_offers}

OpenOlat hat einen internen und einen externen Katalog. Sie bestimmen, ob ein Angebot in einem oder in beiden Katalogen erscheint.

Im Katalog erscheinen Angebote von Kursen und von Durchführungen. Eine Durchführung ist der konkrete Durchgang eines Bildungsangebots mit Zeitraum, Ort und Mitgliedern, etwa ein Kurs, der im Frühling und noch einmal im Herbst stattfindet. Durchführungen planen Sie im [Course Planner](../../area_modules/Course_Planner/index.de.md), dem Modul, mit dem eine Organisation ihr Bildungsangebot plant.

Der Katalog ist in Abschnitte gegliedert, die Launcher. Welche Launcher es gibt und nach welchen Regeln sie Angebote zeigen, legen Systemadministrator:innen fest, siehe [Segment "Startseite" (Administrationshandbuch)](../../../manual_admin/administration/Modules_Catalog_2.0.de.md#tab_start_page). Der Katalog stellt die Angebote danach dynamisch zusammen und ordnet sie den Launchern zu. Im Angebot selbst wählen Sie keinen Launcher. Als Besitzer:in eines Kurses beeinflussen Sie die Zuordnung über die Fachbereiche in den Metadaten des Kurses: Taxonomie-Launcher zeigen Ordner, die bestimmten Taxonomieebenen entsprechen, und darin die Kurse und Lernressourcen, die dieser Ebene zugeordnet sind.

Ein Angebot erscheint auch in mehreren Launchern des Katalogs, zum Beispiel in einem Launcher "Beliebte Kurse" und in einem Launcher, der Kurse anhand einer bestimmten Taxonomie thematisch zusammenstellt.

Angebote erscheinen auch in Launchern, die nur Mitglieder bestimmter Organisationseinheiten sehen. Voraussetzung ist, dass Systemadministrator:innen das Modul "Organisationen" in der System-Administration unter `Administration > Module > Organisationen` eingeschaltet haben.

Die Freigabe stellen Sie direkt im Angebot ein:<br>
Kurs: `Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Angebot" > Link "Angebot editieren"`<br>
Durchführung: `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Katalog > Button Angebote > Link "Angebot editieren"`

![Mit "Veröffentlicht in" wählen Sie den internen oder externen Katalog, mit "Freigegeben für" die Organisationseinheiten, deren Mitglieder das Angebot sehen, hier zwei Einheiten](../assets/offer_concepts_share_org_v2_de.png){ class="shadow lightbox" title="Abschnitt Katalog im Dialog Frei verfügbar einer Durchführung · 2026.11.09" }

!!! info "Wichtig"

    Ein Angebot ist im Katalog buchbar, sobald der Kurs den Status "Veröffentlicht" hat. Bei einer Durchführung genügt standardmässig der Status "Provisorisch" oder "Bestätigt". Andere Bedingungen legen Sie im Angebot fest, siehe [Weitere Randbedingungen für Angebote](Offer_Create.de.md#further_boundary_conditions).

!!! tip "Tipp"

    Innerhalb eines Launchers legen Sie auch die Reihenfolge der Angebote fest.
    [Mehr dazu >](../../area_modules/catalog2.0_sort_offers.de.md)

[zum Seitenanfang ^](#offer_concepts)

---


## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Wie zeige ich meine Kurse im OpenOlat-Katalog? >](../../../manual_how-to/catalog/catalog.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../../personal_menu/Bookings.de.md)<br>
[Reports: Buchungsaufträge >](../../area_modules/Reports_BookingOrders.de.md)

[Zum Seitenanfang ^](#offer_concepts)
