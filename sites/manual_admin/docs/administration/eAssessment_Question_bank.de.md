# e-Assessment Administration: Fragenpool {: #question_bank}

Mit den Einstellungen des Fragenpools bestimmen Systemadministrator:innen, welche Funktionen Autor:innen im Fragenpool nutzen: Listen, Pools, Gruppen, Fachbereiche, Stufen und auf Wunsch einen Beurteilungsprozess für Fragen. Die Einstellungen gelten für die ganze Plattform und liegen in der System-Administration unter:<br>
`Administration > e-Assessment > Fragenpool`

Über der Ansicht stehen sieben Schaltflächen nebeneinander, die Segmente "Fragenpool", "Infoseite", "Beurteilungsprozess", "Fachbereiche", "Pool-Verwaltung", "Fragetypen" und "Stufen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

Einige der Einstellungen bearbeiten auch Poolverwalter:innen in der [Administration der Poolverwalter:innen](../../manual_user/area_modules/Question_Bank_Administration.de.md).

![Markiertes Segment Fragenpool mit den Funktionsschaltern, darunter der markierte Abschnitt Rechte Poolverwalter:in, in dem Sie Poolverwalter:innen Einstellungen freigeben](assets/eassessment_question_bank_settings_v1_de.png){ class="shadow lightbox" title="Segment Fragenpool in der System-Administration · 2026.10.26" }

## Fragenpool {: #tab-fragenpool}

Im ersten Segment "Fragenpool" legen Sie fest, welche Funktionen der Fragenpool anbietet: ob der Beurteilungsprozess eingeschaltet ist und ob Listen, Pools, Gruppen und Fachbereiche zur Verfügung stehen. Standardmässig ist der Beurteilungsprozess ausgeschaltet, Listen, Pools, Gruppen und Fachbereiche sind eingeschaltet.

Schalten Sie beispielsweise die Listen aus, zeigt der Fragenpool keine Listen mehr an, und Fragen lassen sich nicht mehr zu Listen hinzufügen. Fragen, die in Listen waren, bleiben für ihre Autor:innen unter "Meine Fragen" sichtbar und werden nicht gelöscht. Schalten Sie die Listen wieder ein, sind dieselben Fragen wie zuvor mit den Listen verknüpft. Für Pools und Gruppen gilt dasselbe.

Ein Fachbereich ordnet eine Frage einem Fach zu, zum Beispiel "Englisch". Ist der Schalter "Fachbereiche" eingeschaltet, lässt sich jeder Frage ein Fachbereich zuordnen: Die Metadaten einer Frage zeigen dann das Feld "Fachbereich", die Fragelisten die Spalten "Fachbereich" und "Fachbereich Pfad". Der Pfad nennt die übergeordneten Fachbereiche, denn Fachbereiche lassen sich ineinander verschachteln. Schalten Sie den Beurteilungsprozess ein, schaltet OpenOlat die Fachbereiche mit ein. Solange der Beurteilungsprozess eingeschaltet ist, lässt sich der Schalter "Fachbereiche" nicht ausschalten.

Wie der Beurteilungsprozess abläuft, beschreibt die Seite [Fragenpool: Beurteilungsprozess](../../manual_user/area_modules/Question_Bank_Review_Process.de.md).

Unter den Schaltern folgen diese Einstellungen:

  * Taxonomie: Zeigt die Taxonomie, aus der die Fachbereiche des Fragenpools stammen. Eine Taxonomie ist eine zentral gepflegte Ordnung von Begriffen, etwa Fächern. OpenOlat legt für den Fragenpool beim ersten Start selbst eine Taxonomie an, standardmässig mit dem Titel "Question pool". Das Feld zeigt sie nur an, die Auswahl lässt sich nicht ändern. Jede Taxonomieebene dieser Taxonomie, also jeder einzelne Begriff darin, ist im Fragenpool ein Fachbereich. Die Fachbereiche selbst bearbeiten Sie im Segment "Fachbereiche". Was eine Taxonomie ist und wie Fachbereiche und Kompetenzen zusammenhängen, erklärt die Seite [Taxonomie](../../manual_user/basic_concepts/Taxonomy_Concept/index.de.md) im Benutzerhandbuch. Wo neue Fachbereiche für den Fragenpool entstehen, zeigt dort die Seite [Taxonomie: Bereiche](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md#question_pool).
  * Auswählbare Fachbereiche: Eine Kompetenz verbindet eine Person mit einem Fachbereich, zum Beispiel weil sie das Fach unterrichtet. Ist "Alle Fachbereiche" ausgewählt, lässt sich einer Frage jeder Fachbereich zuordnen, unabhängig von den eigenen Kompetenzen. Ist "Fachbereiche mit der Kompetenz "Dozieren" oder "Verwalten"" ausgewählt, ordnen Benutzer:innen Fragen nur den Fachbereichen zu, in denen sie selbst eine dieser Kompetenzen haben. Diese Auswahl wirkt bei eingeschaltetem Beurteilungsprozess. "Dozieren" in dieser Auswahl ist der Kompetenztyp, der in der Taxonomie "Unterrichten" heisst. Die Kompetenzen weisen Sie entweder in der System-Administration an der Taxonomieebene zu oder in der Benutzerverwaltung im Reiter "Kompetenzen" der Person, den OpenOlat bei eingeschaltetem Modul "Taxonomie" zeigt, siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md#competences). In der System-Administration vergeben Sie den Kompetenztyp "Verwalten" im Tab "Verwaltung" der Taxonomieebene, "Unterrichten" im Tab "Kompetenzen":<br>
  `Administration > Module > Taxonomie > "Titel der Taxonomie" > Tab "Ebenen" > "Titel der Taxonomieebene"`
  * Fachbereich beim Import erzeugen: Fragen lassen sich per Excel-Import zum Fragenpool hinzufügen. Bei jeder Frage kann der Fachbereich als Metadatum mitkommen. Ist diese Option eingeschaltet, legt der Import Fachbereiche, die noch nicht bestehen, neu an. Auch ein Tippfehler im Fachbereich erzeugt dabei einen neuen Fachbereich. Ist sie ausgeschaltet, legt der Import keine Fachbereiche an. Fragen ohne Fachbereich finden Administrator:innen im Bereich Fragenpool unter `Fragenpool > Fragen > Ohne Fachbereich`.
  * Stufen: Schaltet die Stufen ein, zum Beispiel Schwierigkeitsgrade, die im Segment "Stufen" erstellt und in den Metadaten einer Frage ausgewählt werden.
  * Fragen löschen, wenn Autor:in gelöscht: Beim Löschen eines Kontos wird die Person als Autor:in von allen Fragen ausgetragen. Ist diese Option eingeschaltet und ist die Person die einzige Autor:in einer Frage, wird die Frage ebenfalls gelöscht. Ist die Option ausgeschaltet, bleiben solche Fragen ohne Autor:in im Fragenpool. Administrator:innen finden sie im Bereich Fragenpool unter `Fragenpool > Fragen > Ohne Autor:in` und können ihnen neue Autor:innen zuordnen.

Den Eintrag `Fragenpool > Fragen` sehen Administrator:innen. Poolverwalter:innen sehen ihn mit dem Recht "alle Fragen sehen und die Metadaten bearbeiten", siehe [Rechte Poolverwalter:in](#pool_manager_rights).

!!! tip "Tipp"

    Wenn Sie "Fachbereiche mit der Kompetenz "Dozieren" oder "Verwalten"" nutzen, empfiehlt es sich, die Option "Fachbereich beim Import erzeugen" _nicht_ einzuschalten. Nur so vermeiden Sie einen Wildwuchs der Fachbereiche und behalten die Kontrolle über die Struktur.

### Rechte Poolverwalter:in {: #pool_manager_rights}

Im Abschnitt "Rechte Poolverwalter:in" legen Sie fest, was Poolverwalter:innen im Fragenpool tun dürfen. Die Rolle Poolverwalter:in vergeben Sie in der Benutzerverwaltung unter:<br>
`Benutzerverwaltung > "Name der Person" > Rollen`

Je nach eingeschalteter Option dürfen Poolverwalter:innen:

  * alle Fragen sehen und die Metadaten bearbeiten
  * den Status einer Frage beliebig ändern
  * die Einstellungen "Beurteilungsprozess", "Fachbereiche", "Pool-Verwaltung", "Fragetypen" und "Stufen" bearbeiten, also die gleichnamigen Segmente dieser Seite

Poolverwalter:innen bearbeiten die freigegebenen Einstellungen im Bereich Fragenpool unter `Fragenpool > Administration`.

## Infoseite {: #tab-infoseite}

Im Segment "Infoseite" erstellen Sie mit "Infoseite erstellen" eine Seite, die Benutzer:innen im Bereich Fragenpool auf der obersten Ebene "Mein Fragenpool" sehen. Hinterlegen Sie dort beispielsweise eine Erklärung zum Beurteilungsprozess Ihrer Organisation.

## Beurteilungsprozess [:octicons-tag-16:{ title="ab Release 12.3 (OO-3111)" }](https://track.frentix.com/issue/OO-3111) {: #tab-beurteilungsprozess}

Im Segment "Beurteilungsprozess" legen Sie fest, wann eine Frage als geprüft gilt und wer geprüfte Fragen sieht. Die Einstellungen wirken, wenn der Schalter "Beurteilungsprozess" im Segment "Fragenpool" eingeschaltet ist.

![Beurteilungsmethode Untergrenze, zwei Beurteilungen pro Frage, Untergrenze von vier Sternen und Sichtbarkeit finaler Fragen für Verwalter:in und Dozent:in](assets/eassessment_question_bank_review_process_v1_de.png){ class="shadow lightbox" title="Segment Beurteilungsprozess in der System-Administration · 2026.12.24" }

  * Beurteilungsmethode: Zur Auswahl steht die Beurteilungsmethode "Untergrenze". Sie setzt eine Frage auf den Status "Final", wenn die minimale Anzahl Beurteilungen erreicht ist und alle Beurteilungen höher oder gleich hoch sind wie die Untergrenze. Liegt eine Beurteilung unterhalb der Untergrenze, wechselt die Frage sofort in den Status "Revision", auch wenn die minimale Anzahl Beurteilungen noch nicht erreicht ist.
  * Anzahl Beurteilungen pro Frage: So viele Personen müssen eine Frage positiv beurteilen, also mit mindestens so vielen Sternen wie die Untergrenze, damit die Frage in den Status "Final" wechselt.
  * Untergrenze für positive Beurteilung (die Sterne unter "Anzahl Beurteilungen pro Frage"): So viele Sterne muss jede Beurteilung mindestens haben. Vergibt jemand weniger Sterne, wechselt die Frage direkt in den Status "Revision".
  * Sichtbarkeit von finalen Fragen: Legt fest, wer im Fragenpool den Eintrag "Final" und damit die Fragen im Status "Final" sieht. Mit "Verwalter:in" sind es nur Personen mit der Kompetenz "Verwalten" im entsprechenden Fachbereich. Mit "Verwalter:in, Dozent:in" sind es alle Personen mit der Kompetenz "Unterrichten" ("Dozieren") oder "Verwalten" im entsprechenden Fachbereich.

## Fachbereiche {: #tab-fachbereiche}

Im Segment "Fachbereiche" pflegen Sie die Fachbereiche des Fragenpools, also die Taxonomieebenen seiner Taxonomie. Mit "Neue Taxonomieebene erstellen" fügen Sie einen Fachbereich hinzu. Für einen untergeordneten Fachbereich öffnen Sie den übergeordneten und klicken in dessen Tab "Ebenen" auf "Neue Taxonomieebene erstellen". Wählen Sie Taxonomieebenen in der Liste aus, um sie mit "Zusammenführen", "Ebenentyp zuweisen", "Verschieben" oder "Löschen" zu bearbeiten. Ein Ebenentyp ist die Art einer Taxonomieebene, zum Beispiel "Fach". Es ist dieselbe Taxonomie wie in der System-Administration unter `Administration > Module > Taxonomie`, eine Änderung hier gilt auch dort. Wie Sie Taxonomieebenen bearbeiten, beschreibt die Seite [Modul Taxonomie](Modules_Taxonomy.de.md).

## Pool-Verwaltung {: #tab-pool-verwaltung}

Im Segment "Pool-Verwaltung" erstellen, bearbeiten und löschen Sie Pools. Pools wie auch Gruppen erlauben es, Fragen mit anderen Personen zu teilen. Mit dem Kontrollkästchen "Öffentlich" eines Pools legen Sie fest, wer Zugriff hat:

  * **Öffentlich eingeschaltet**: Alle Autor:innen haben Zugriff auf den Pool.
  * **Öffentlich ausgeschaltet**: Nur die Besitzer:innen des Pools haben Zugriff.

## Fragetypen {: #tab-fragetypen}

Das Segment "Fragetypen" listet die [Fragetypen](../../manual_user/area_modules/Question_Bank_Question_Types/index.de.md) von OpenOlat auf. Den Fragetyp einer Frage legt ihr Aufbau fest, an der einzelnen Frage lässt er sich nicht ändern. Mehr dazu, auch zum Fragetyp beim Import, unter [Fragenpool: Administration](../../manual_user/area_modules/Question_Bank_Administration.de.md#type).

## Stufen {: #tab-stufen}

Im Segment "Stufen" erstellen Sie mit "Stufe erstellen" die Stufen, die in den Metadaten einer Frage zur Auswahl stehen, zum Beispiel Schwierigkeitsgrade oder Kompetenzstufen. Die Stufen erscheinen, wenn der Schalter "Stufen" im Segment "Fragenpool" eingeschaltet ist.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Fragenpool: Administration >](../../manual_user/area_modules/Question_Bank_Administration.de.md)<br>
[Fragenpool: Beurteilungsprozess >](../../manual_user/area_modules/Question_Bank_Review_Process.de.md)<br>
[Taxonomie >](../../manual_user/basic_concepts/Taxonomy_Concept/index.de.md)<br>
[Taxonomie: Bereiche >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[Modul Taxonomie >](Modules_Taxonomy.de.md)<br>
[Fragetypen >](../../manual_user/area_modules/Question_Bank_Question_Types/index.de.md)

**Weiterführend**<br>
[Fragenpool: Übersicht >](../../manual_user/area_modules/Question_Bank/index.de.md)<br>
[Rollen und Rechte: Übersicht >](../../manual_user/basic_concepts/Roles_Rights/index.de.md)<br>
[Rollen zuweisen >](../usermanagement/Assign_roles.de.md)

[Zum Seitenanfang ^](#question_bank)