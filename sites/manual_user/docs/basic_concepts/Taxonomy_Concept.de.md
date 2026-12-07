# Taxonomie {: #taxonomy_concept}

Viele Organisationen ordnen ihr Angebot nach Fächern, Themen oder Kompetenzen: Kurse im Katalog, Fragen im Fragenpool, Medien im Media Center. Ohne gemeinsame Ordnung führt jeder Bereich eigene Schlagworte, und dieselbe Sache heisst an jeder Stelle anders. Eine Taxonomie legt diese Ordnung einmal zentral fest. Für jeden Bereich bestimmen danach Systemadministrator:innen in der System-Administration, welche Taxonomie dort gilt.

Diese Seite erklärt, wie eine Taxonomie aufgebaut ist und wo OpenOlat sie verwendet: an Kursen, Durchführungen, Fragen und Medien als Fachbereich, im Katalog als Launcher und Filter, im Dokumentenpool als Ordnerstruktur, bei Personen als Kompetenz. Wie Sie eine Taxonomie in einem einzelnen Bereich nutzen, beschreiben die Seiten dieses Bereichs. Taxonomien richten Systemadministrator:innen in der System-Administration ein.


## Was ist eine Taxonomie? {: #what_is_a_taxonomy}

Eine Taxonomie ordnet Begriffe in mehreren Stufen zu einem Baum: Oben stehen allgemeine Begriffe, auf jeder Stufe darunter genauere. Bekannt ist das Prinzip aus der Biologie, die Lebewesen so ordnet. Der Löwe gehört zu den Grosskatzen, die Grosskatzen gehören zu den Raubtieren, die Raubtiere zu den Säugetieren. Unter den Grosskatzen steht neben dem Löwen zum Beispiel auch der Tiger. So hat jeder Begriff höchstens einen übergeordneten Begriff, unter ihm können aber mehrere genauere stehen.

In OpenOlat ordnet eine Taxonomie nach demselben Prinzip die Fächer, Themen oder Kompetenzen Ihrer Organisation. Eine Taxonomie nach Fächern kann zum Beispiel so aussehen:

- Sprachen
    - Deutsch
    - Englisch
- MINT
    - Mathematik
    - Biologie

MINT steht für Mathematik, Informatik, Naturwissenschaften und Technik. Die weiteren Abschnitte dieser Seite verwenden dieses Beispiel.

Mit diesen Begriffen ordnen Sie Lernressourcen, Durchführungen, Fragen und Medien ein und beschreiben, was Personen können oder unterrichten. Mit der Lernzieltaxonomie nach Bloom teilt die Taxonomie in OpenOlat nur den Namen: sie ordnet Begriffe in einem Baum und stuft keine Lernziele ein.

OpenOlat führt beliebig viele Taxonomien nebeneinander, etwa eine nach Fächern für den Katalog und eine nach Kompetenzen für das ePortfolio.

[Zum Seitenanfang ^](#taxonomy_concept)


## Aufbau einer Taxonomie [:octicons-tag-16:{ title="ab Release 12.2 (OO-3047)" }](https://track.frentix.com/issue/OO-3047){:target="_blank"} {: #structure}

Wer eine Taxonomie einrichtet oder in einem Bereich nutzt, trifft auf vier Begriffe, die aufeinander aufbauen:

| Begriff | Was es ist | Beispiel |
|---|---|---|
| Taxonomie | der ganze Baum, mit Titel und Kennzeichen | «Fächer» |
| Taxonomieebene | ein einzelner Begriff im Baum, mit Titel, Beschreibung und optional Bildern | «Sprachen», darunter «Englisch» |
| Ebenentyp | die Art einer Taxonomieebene. Er legt fest, ob Ebenen dieses Typs im Dokumentenpool erscheinen, im ePortfolio als Kompetenz wählbar sind und Leistungsnachweise gruppieren | «Handlungsfeld» (eine Gruppe verwandter Fächer), «Fach» |
| Kompetenz | die Verbindung einer Person mit einer Taxonomieebene, mit einem von vier Kompetenztypen, siehe [Kompetenzen](#competences) | eine Person unterrichtet «Englisch» |

Trotz ihres Namens ist eine Taxonomieebene keine Stufe des Baums, sondern ein einzelner Begriff darin. «Sprachen» und «MINT» sind zwei Taxonomieebenen auf derselben Stufe. «Deutsch» und «Englisch» stehen unter «Sprachen» und heissen deshalb Unterebenen von «Sprachen».

!!! info "Wichtig"

    Hängt eine Taxonomieebene an einer Lernressource, einer Durchführung, einer Frage oder einem Medium, heisst sie dort Fachbereich. Ein Fachbereich ist also keine eigene Struktur, sondern eine Taxonomieebene an einem Objekt.

![Systemadministrator:innen erstellen Taxonomieebenen, Autor:innen wählen sie am Objekt als Fachbereich](assets/taxonomy_concept_subject_flow_v2_de.svg){ class="shadow lightbox" title="Vom Erstellen der Taxonomieebene zum Fachbereich · 2026.11.05" }

[Zum Seitenanfang ^](#taxonomy_concept)


## Fachbereich und Kompetenz {: #how_it_works}

Wer eine Taxonomie einmal pflegt, nutzt jede ihrer Taxonomieebenen an zwei Stellen: an Objekten und an Personen.

- **An Objekten** heisst sie Fachbereich. Autor:innen ordnen Kurse, Fragen und Medien Fachbereichen zu, Kursplaner:innen die Durchführungen. Über die Fachbereiche finden Personen Angebote im Katalog, grenzen Listen mit Filtern ein und werten Ergebnisse aus.
- **An Personen** heisst sie Kompetenz. Eine Kompetenz zeigt, ob eine Person ein Fach anstrebt, beherrscht, unterrichtet oder verwaltet. Die Kompetenzen Unterrichten und Verwalten öffnen im Fragenpool den Zugang zu den Fachbereichen. Im Dokumentenpool öffnen Kompetenzen den Zugang zu den Dokumenten einer Taxonomieebene, je nach Einstellung des Ebenentyps.

In welchen Bereichen eine Taxonomie zur Auswahl steht, legen Systemadministrator:innen je Bereich fest, siehe [Bereiche mit Taxonomie](#areas). Ihre Kompetenzen sieht eine Person unabhängig davon in den persönlichen Werkzeugen unter "Kompetenzen", aus allen Taxonomien.

![Eine Taxonomieebene dient an Objekten als Fachbereich und an Personen als Kompetenz](assets/taxonomy_concept_how_it_works_v2_de.svg){ class="shadow lightbox" title="Fachbereich und Kompetenz · 2026.11.05" }

[Zum Seitenanfang ^](#taxonomy_concept)


## Bereiche mit Taxonomie {: #areas}

Damit in einem Bereich Fachbereiche zur Auswahl stehen, sind in der System-Administration zwei Schritte nötig:

1. Eine Taxonomie anlegen und darin Taxonomieebenen erstellen, unter `Administration > Module > Taxonomie`. Der Fragenpool ist die Ausnahme: Für ihn hat OpenOlat die Taxonomie "Question pool" schon angelegt, zunächst ohne Taxonomieebenen, siehe [Fragenpool](#question_pool).
2. Die Taxonomie in jedem Bereich auswählen, in dem sie gelten soll. Jeder Bereich hat dafür eine eigene Einstellung, siehe Tabelle.

Wenn Sie in einem Bereich keine Fachbereiche zur Auswahl sehen, haben Systemadministrator:innen dort noch keine Taxonomie ausgewählt, oder die ausgewählte Taxonomie hat noch keine Taxonomieebenen. Für Kurse ist das der Bereich "Lernressourcen / Katalog". Wenden Sie sich in diesem Fall an Ihre Organisation. Welche Taxonomie in welchen Bereichen ausgewählt ist, zeigt die Übersicht in der System-Administration unter `Administration > Module > Taxonomie` für alle sechs Bereiche der Tabelle. [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9185)" }](https://track.frentix.com/issue/OO-9185){:target="_blank"}

| Bereich | Wozu die Taxonomie dient | Wo Systemadministrator:innen sie in der System-Administration auswählen |
|---|---|---|
| Lernressourcen / Katalog | Fachbereiche von Lernressourcen; Launcher (Abschnitte der Katalog-Startseite) und Filter im Katalog | `Administration > Module > Lernressource`, Feld "Taxonomie", mehrere Taxonomien möglich |
| Course Planner | Fachbereiche von Durchführungen und Elementen | `Administration > Module > Course Planner`, Feld "Verknüpfte Taxonomien", mehrere Taxonomien möglich |
| Fragenpool | Fachbereiche von Fragen | `Administration > e-Assessment > Fragenpool`, Schalter "Fachbereiche". Das Feld "Taxonomie" zeigt die Taxonomie "Question pool", sie ist fest zugeordnet. |
| ePortfolio | Kompetenzen in Portfolioeinträgen | `Administration > e-Assessment > ePortfolio`, Schalter "Taxonomieverknüpfung einschalten" und Feld "Verknüpfte Taxonomien" |
| Media Center | Feld "Themen/Fachbereiche" eines Mediums | `Administration > Module > Media Center`, Feld "Verknüpfte Taxonomien"; ohne Auswahl gelten die Taxonomien von Lernressourcen / Katalog |
| Dokumentenpool | Ordnerstruktur des Dokumentenpools, ein Ordner je Taxonomieebene; den Zugang regeln die Kompetenzen | `Administration > Module > Dokumentenpool`, Feld "Taxonomie", eine Taxonomie |

Drei weitere Funktionen haben keine eigene Einstellung. Sie verwenden die Taxonomie eines Bereichs aus der Tabelle. Fachbereiche gibt es dort deshalb nur, wenn dieser Bereich eine Taxonomie ausgewählt hat:

- **Termine**: Gehört ein Termin zu einem Kurs, gelten die Taxonomien von Lernressourcen / Katalog. Gehört er zu einer Durchführung, gelten die Taxonomien des Course Planners.
- **Kursbaustein "Übung"**: Er verwendet die Taxonomie des Fragenpools.
- **Qualitätsmanagement**: Eine Datenerhebung übernimmt die Fachbereiche des Kurses oder des Elements im Course Planner, zu dem sie gehört.

![Sechs Bereiche mit eigener Taxonomie-Einstellung und drei Funktionen, die deren Taxonomien übernehmen: wo eine Taxonomie wirkt, sobald sie ausgewählt ist](assets/taxonomy_concept_areas_v3_de.svg){ class="shadow lightbox" title="Bereiche, die eine Taxonomie verwenden · 2026.12.07" }

Die Bereiche teilen ihre Auswahl nicht. Was für Lernressourcen / Katalog ausgewählt ist, steht im Course Planner nicht automatisch zur Verfügung. Wer Kurse, Durchführungen und Medien nach denselben Fächern ordnen will, wählt dieselbe Taxonomie in jedem dieser Bereiche aus.

Zwei Bereiche verhalten sich anders:

- <a id="question_pool"></a>**Fragenpool**: OpenOlat legt für den Fragenpool die Taxonomie "Question pool" an. Sie ist zunächst leer und lässt sich nicht gegen eine andere austauschen. Ihre Taxonomieebenen heissen im Fragenpool Fachbereiche. Mit "Neue Taxonomieebene erstellen" entstehen sie an drei Orten: Systemadministrator:innen erstellen sie in der System-Administration unter `Administration > Module > Taxonomie` in der Taxonomie "Question pool" und unter `Administration > e-Assessment > Fragenpool` im Tab "Fachbereiche", Administrator:innen im Fragenpool unter `Fragenpool > Administration > Fachbereich`. Im Fragenpool dürfen das auch [Poolverwalter:innen](../../manual_admin/administration/eAssessment_Question_bank.de.md#pool_manager_rights), wenn Systemadministrator:innen ihnen erlauben, die Einstellungen "Fachbereiche" zu bearbeiten. Neue Fachbereiche lassen sich jederzeit hinzufügen. In den anderen Bereichen steht die Taxonomie "Question pool" wie jede andere Taxonomie zur Auswahl.
- **Media Center**: Wenn die Übersicht in der System-Administration unter `Administration > Module > Taxonomie` beim Media Center "nicht aktiviert" zeigt, Medien aber trotzdem Fachbereiche erhalten, ist für das Media Center keine Taxonomie verknüpft. Es nutzt dann die Taxonomien von Lernressourcen / Katalog.

[Zum Seitenanfang ^](#taxonomy_concept)


## Fachbereiche an Kursen, Fragen und Medien {: #subjects}

Wer einen Kurs, eine Frage oder ein Medium nach Fächern auffindbar machen will, ordnet ihm Fachbereiche zu. Wo das geschieht, hängt vom Bereich ab. Bei einem Kurs wählen Autor:innen sie in den Kurseinstellungen im Tab "Metadaten". Das Feld heisst dort "Fachbereiche", bei eingeschaltetem Katalog "Fachbereiche / Katalog". Im Media Center heisst es "Themen/Fachbereiche". Das Feld bietet nur Taxonomieebenen aus den Taxonomien an, die für den Bereich ausgewählt sind. Bei einer Frage wählen Sie den Fachbereich in den Metadaten der Frage, Abschnitt "Allgemein", Feld "Fachbereich". Zur Auswahl stehen dort die Fachbereiche des Fragenpools.

![Im Feld Fachbereiche / Katalog ist dem Kurs der Fachbereich Englisch zugeordnet](assets/taxonomy_concept_subject_field_v1_de.png){ class="shadow lightbox" title="Tab Metadaten der Kurseinstellungen · 2026.10.09" }

Ein Kurs kann mehreren Fachbereichen angehören. Im Katalog erscheint er auf der Microsite jedes dieser Fachbereiche, siehe [Launcher und Microsite](#launcher).

Bei einem Bild im Media Center kann die KI den Fachbereich vorschlagen, siehe [automatische Zuordnung per KI](../../manual_admin/administration/Modules_Taxonomy.de.md#ai_matching). Sie sucht in denselben Taxonomien wie das Feld "Themen/Fachbereiche".

[Zum Seitenanfang ^](#taxonomy_concept)


## Launcher und Microsite im Katalog [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-6146)" }](https://track.frentix.com/issue/OO-6146){:target="_blank"} {: #launcher}

Im Katalog wird aus der Taxonomie eine Navigation, über die Personen Angebote nach Fächern finden. Die Startseite des Katalogs besteht aus Abschnitten, den Launchern. Ein Launcher vom Typ "Taxonomieebene" zeigt Taxonomieebenen als Kacheln. Im Feld "Typ" wählen Systemadministrator:innen, ob sich der Launcher auf eine ganze Taxonomie oder auf eine einzelne Taxonomieebene bezieht. Der Launcher zeigt deren direkte Unterebenen, siehe [Modul Katalog: Tab Startseite](../../manual_admin/administration/Modules_Catalog_2.0.de.md#tab_start_page).

Ein Klick auf eine Kachel öffnet die Microsite dieser Taxonomieebene. Ihr Kopf zeigt das Hintergrundbild, den Titel der Ebene und, wenn die Ebene einen hat, ihren Ebenentyp. Darunter folgen die Beschreibung der Ebene, die Kacheln ihrer Unterebenen und die Angebote mit diesem Fachbereich.

![Die Microsite MINT zeigt im Kopf das Hintergrundbild, darunter die Beschreibung und die Kachel der Unterebene Mathematik](assets/taxonomy_concept_microsite_v1_de.png){ class="shadow lightbox" title="Microsite der Taxonomieebene MINT im Katalog · 2026.10.09" }

![Eine Taxonomie mit Fachbereichen an Kursen wird zu Kacheln auf der Katalog-Startseite und zu Microsites](assets/taxonomy_concept_catalog_v1_de.svg){ class="shadow lightbox" title="Vom Taxonomiebaum zur Katalogseite · 2026.10.08" }

Drei Regeln bestimmen, was der Launcher zeigt:

- **Nur Ebenen mit Angeboten**: Wenn Sie eine Taxonomieebene im Launcher oder auf einer Microsite nicht als Kachel sehen, hat weder sie noch eine ihrer Unterebenen ein Angebot im Katalog. Die Kachel erscheint, sobald ein Angebot diesen Fachbereich trägt.
- **Reihenfolge**: Die Kacheln stehen in der Reihenfolge des Felds "Sortierung" der Taxonomieebenen. Ebenen ohne Sortierung folgen alphabetisch nach Titel.
- **Bilder**: Die Kachel zeigt das Teaserbild der Taxonomieebene, der Kopf der Microsite ihr Hintergrundbild. Beide Bilder gehören zur Taxonomieebene, siehe [Modul Taxonomie](../../manual_admin/administration/Modules_Taxonomy.de.md).

![Der Launcher Fächer zeigt die Taxonomieebenen Sprachen und MINT als Kacheln mit ihrem Teaserbild](assets/taxonomy_concept_launcher_v1_de.png){ class="shadow lightbox" title="Startseite des Katalogs · 2026.10.09" }

### Durchführungen im Katalog [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-8301)" }](https://track.frentix.com/issue/OO-8301){:target="_blank"} {: #catalog_course_planner}

Wer Kurse und Durchführungen im Katalog nach denselben Fachbereichen auffindbar machen will, wählt dieselbe Taxonomie in beiden Bereichen aus. Durchführungen erscheinen als Angebote im Katalog, ihre Fachbereiche stammen aus den Taxonomien des Course Planners. Launcher und Filter des Katalogs bieten nur Taxonomieebenen aus den Taxonomien an, die für Lernressourcen / Katalog ausgewählt sind. Wenn Sie im Katalog für die Fachbereiche von Durchführungen keinen Launcher und keinen Filter einrichten können, ist die Taxonomie nur im Course Planner ausgewählt. Wählen Sie sie zusätzlich für Lernressourcen / Katalog aus.

![Auf der Microsite Englisch steht die Durchführung Englisch Intensivwoche Herbst 2026 mit ihrem Fachbereich Englisch neben einem Kurs mit demselben Fachbereich](assets/taxonomy_concept_catalog_course_planner_v1_de.png){ class="shadow lightbox" title="Microsite der Taxonomieebene Englisch im Katalog · 2026.10.09" }

### Taxonomie abwählen [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9214)" }](https://track.frentix.com/issue/OO-9214){:target="_blank"} {: #deselect}

Wenn Sie in der System-Administration die Meldung "Die Taxonomie wird noch in einem Launcher des Katalogs verwendet und kann daher nicht abgewählt werden." sehen, ist diese Taxonomie in einem Launcher vom Typ "Taxonomieebene" der Katalog-Startseite eingestellt. Löschen Sie diesen Launcher oder stellen Sie darin eine andere Taxonomie ein, siehe [Modul Katalog: Tab Startseite](../../manual_admin/administration/Modules_Catalog_2.0.de.md#tab_start_page). Danach lässt sich die Taxonomie in der System-Administration unter `Administration > Module > Lernressource` abwählen. Einen Launcher auszuschalten oder ohne Kacheln zu lassen, genügt nicht.

[Zum Seitenanfang ^](#taxonomy_concept)


## Filter {: #filters}

Mit Fachbereichen grenzen Sie lange Listen auf ein Fach ein: im Katalog, im Media Center, in den Listen der Termine und in der Analyse des Qualitätsmanagements. Im Media Center heisst der Filter "Fachbereich Pfade" und bietet die Taxonomieebenen der Taxonomien an, die für das Media Center gelten.

![Im Media Center ist der Filter Fachbereich Pfade auf Sprachen / Englisch gesetzt, die Liste zeigt nur noch das Medium mit dem Fachbereich Englisch](assets/taxonomy_concept_media_center_filter_v1_de.png){ class="shadow lightbox" title="Persönliche Werkzeuge, Media Center · 2026.10.09" }

### Katalog [:octicons-tag-16:{ title="ab Release 17.2.0 (OO-6326)" }](https://track.frentix.com/issue/OO-6326){:target="_blank"} {: #filters_catalog}

Im Katalog grenzen Personen die Angebote mit Filtern auf einen Fachbereich ein. Welche Filter der Katalog zeigt, legen Systemadministrator:innen in der System-Administration unter `Administration > Module > Katalog` im Tab "Filter" fest. Für Taxonomien gibt es zwei Filtertypen:

- **Taxonomieebene**: Der Filter trägt den Titel einer gewählten Taxonomieebene und bietet alle ihre Unterebenen zur Auswahl an, auch Unterebenen ohne Angebot.
- **Fachbereiche**: Der Filter erscheint auf einer Microsite als "Taxonomieunterebenen", sobald eine Unterebene der geöffneten Taxonomieebene ein Angebot hat. Er bietet die geöffnete Taxonomieebene an und die Unterebenen, denen mindestens ein Angebot zugeordnet ist. Mit der Option "Lernressourcen der Taxonomieunterebenen anzeigen" im Feld "Default" legen Systemadministrator:innen fest, ob die Microsite die Angebote der Unterebenen von Anfang an zeigt.

![Auf der Microsite Sprachen ist der Filter Taxonomieunterebenen geöffnet und bietet Sprachen, Deutsch und Englisch an, daneben steht der Filter Sprachen vom Typ Taxonomieebene](assets/taxonomy_concept_filter_catalog_v1_de.png){ class="shadow lightbox" title="Microsite der Taxonomieebene Sprachen im Katalog · 2026.10.09" }

### Termine [:octicons-tag-16:{ title="ab Release 20.1.2 (OO-8436)" }](https://track.frentix.com/issue/OO-8436){:target="_blank"} {: #events}

Wer Termine Fachbereichen zuordnet, wählt aus den Taxonomien des Bereichs, zu dem der Termin gehört. Beim Termin eines Kurses sind es die Taxonomien von Lernressourcen / Katalog, beim Termin einer Durchführung die Taxonomien des Course Planners. Gehört ein Termin zu beidem, stehen beide zur Wahl.

In den Listen der Termine sind die Spalte "Fachbereiche" und der Filter "Fachbereich Pfade" zunächst ausgeblendet. Die Spalte blenden Sie über "Spalten auswählen" ein, den Filter über "Mehr...". Der Filter bietet immer die Taxonomieebenen der Taxonomien des Course Planners an, auch in den Terminen von Kursen. Fehlen Spalte und Filter auch unter "Spalten auswählen" und "Mehr...", ist für den Course Planner keine Taxonomie verknüpft.

![In der Terminliste einer Durchführung ist die Spalte Fachbereiche eingeblendet und der Filter Fachbereich Pfade mit dem Fachbereich Englisch geöffnet](assets/taxonomy_concept_events_v1_de.png){ class="shadow lightbox" title="Course Planner, Tab Termine einer Durchführung · 2026.10.09" }

### Qualitätsmanagement {: #quality_management}

Wer die Ergebnisse von Datenerhebungen für ein einzelnes Fach auswerten will, grenzt die Analyse des Qualitätsmanagements auf dessen Fachbereich ein. Dafür gibt es dort den Filter "Fachbereich". Er wertet die Fachbereiche aus, die eine Datenerhebung von ihrem Kurs oder ihrem Element im Course Planner übernommen hat, siehe [Qualitätsmanagement: Analyse](../area_modules/Quality_Management_Analysis.de.md).

![In der Analyse eines Formulars ist im Filter Fachbereich Englisch gewählt, die Kennzahlen zeigen nur noch die Datenerhebungen dieses Fachbereichs](assets/taxonomy_concept_quality_analysis_v1_de.png){ class="shadow lightbox" title="Qualitätsmanagement, Analyse eines Formulars · 2026.10.09" }

[Zum Seitenanfang ^](#taxonomy_concept)


## Kompetenzen {: #competences}

Wer wissen will, wer ein Fach unterrichtet, verwaltet oder beherrscht, findet das an den Kompetenzen. Eine Kompetenz verbindet eine Person mit einer Taxonomieebene. Der Kompetenztyp sagt, in welcher Beziehung die Person zu dieser Ebene steht. Eine Kompetenz kann ein Verfalldatum tragen. Nach diesem Datum zählt OpenOlat die Kompetenz bei der Prüfung von Zugriffsrechten nicht mehr.

| Kompetenztyp | Bedeutung | Wo OpenOlat ihn auswertet |
|---|---|---|
| Ziel | Die Person strebt die Kompetenz an. | bei der Person unter "Kompetenzen" |
| Haben | Die Person hat die Kompetenz. Sobald eine Person in ihrem [ePortfolio](../area_modules/Portfolio_General_Information.de.md) einem Eintrag im Feld "Kompetenzen" eine Kompetenz zuordnet, trägt OpenOlat ihr diese Kompetenz automatisch ein. | im ePortfolio bei den Einträgen, bei der Person unter "Kompetenzen" |
| Unterrichten ("Dozieren") | Die Person unterrichtet das Fach und gibt ihr Wissen weiter. | Fragenpool: Zugang zu den Fachbereichen |
| Verwalten | Die Person verwaltet diesen Teil der Taxonomie. | Fragenpool: Zugang zu den Fachbereichen und zu finalen Fragen; Katalog: Bearbeiten der Taxonomieebene in der Katalog-Verwaltung |

Welche Fachbereiche eine Person im Fragenpool sieht, bestimmen ihre Kompetenzen Unterrichten und Verwalten. Ob sie Fragen nur diesen Fachbereichen zuordnen kann, regelt die Einstellung "Auswählbare Fachbereiche". Wer finale Fragen sieht, regelt die Einstellung "Sichtbarkeit von finalen Fragen". Beide Einstellungen beschreibt die Seite [e-Assessment Administration: Fragenpool](../../manual_admin/administration/eAssessment_Question_bank.de.md). Ist der Beurteilungsprozess eingeschaltet, erscheinen diese Fachbereiche zusätzlich im Menü des Fragenpools unter "Mein Fragenpool", "Beurteilung" und "Final".

Für den Dokumentenpool legen Systemadministrator:innen je Ebenentyp fest, welche Kompetenztypen die Dokumente der Taxonomieebenen dieses Typs lesen, bearbeiten oder verwalten dürfen. Das geschieht in der System-Administration unter `Administration > Module > Dokumentenpool` im Tab "Zugangsberechtigungen". Die Blöcke dieses Tabs heissen dort Kompetenztyp, gemeint ist jeweils ein Ebenentyp. Mehr dazu: [Modul Dokumentenpool](../../manual_admin/administration/Modules_Document_pool.de.md#tab_permissions).

![Eine Person mit der Kompetenz Unterrichten auf dem Fachbereich Englisch sieht ihn im Menü des Fragenpools, die Liste zeigt die Fragen dieses Fachbereichs](assets/taxonomy_concept_question_bank_v1_de.png){ class="shadow lightbox" title="Fragenpool, Mein Fragenpool · 2026.10.09" }

Kompetenzen entstehen auf drei Wegen:

- Systemadministrator:innen weisen sie in der System-Administration an einer Taxonomieebene zu, die Kompetenz Verwalten im Tab "Verwaltung", die übrigen im Tab "Kompetenzen": `Administration > Module > Taxonomie > "Taxonomietitel" > "Taxonomieebene"`. Für die Taxonomien des Katalogs tun das Administrator:innen auch in der [Katalog-Verwaltung](../area_modules/catalog2.0_mgmt.de.md), in denselben Tabs.
- Benutzerverwalter:innen, Rollenverwalter:innen und Administrator:innen weisen sie in der Benutzerverwaltung einer Person zu: `Benutzerverwaltung > "Person" > Tab "Kompetenzen"`.
- Die Kompetenz Haben entsteht im ePortfolio, sobald eine Person einem ihrer Einträge eine Kompetenz zuordnet.

Jede Person sieht ihre eigenen Kompetenzen in den persönlichen Werkzeugen unter [Kompetenzen](../personal_menu/Competences.de.md).

![Unter Meine Kompetenzen zeigt die Spalte Typ für jede Kompetenz, ob die Person sie anstrebt, hat, unterrichtet oder verwaltet](assets/taxonomy_concept_competences_v1_de.png){ class="shadow lightbox" title="Persönliche Werkzeuge, Kompetenzen · 2026.10.09" }

### Kompetenzen im ePortfolio [:octicons-tag-16:{ title="ab Release 15.5.0 (OO-5178)" }](https://track.frentix.com/issue/OO-5178){:target="_blank"} {: #eportfolio}

Wer im ePortfolio festhalten will, zu welchen Kompetenzen ein Eintrag gehört, ordnet ihm Kompetenzen zu: im Kopf des Eintrags neben "Kompetenzen" über "Hinzufügen" oder "Bearbeiten", oder unter "Metadaten bearbeiten" im Feld "Kompetenzen". Die Auswahlliste zeigt zu jeder Taxonomieebene ihre Taxonomie und ihren Pfad. Zur Auswahl stehen aus den verknüpften Taxonomien die Taxonomieebenen, deren Ebenentyp die Einstellung "Kompetenzen" trägt, sowie Ebenen ohne Ebenentyp. Die Verknüpfung wirkt erst, wenn Systemadministrator:innen in der System-Administration unter `Administration > e-Assessment > ePortfolio` den Schalter "Taxonomieverknüpfung einschalten" aktivieren und mindestens eine Taxonomie auswählen. Wenn Kompetenzen aus Portfolioeinträgen verschwinden, haben Administrator:innen an ihrem Ebenentyp die Einstellung "Kompetenzen" ausgeschaltet. OpenOlat entfernt dann alle Ebenen dieses Typs aus den Einträgen.

![Im Dialog Metadaten bearbeiten eines Portfolioeintrags ist im Feld Kompetenzen Englisch gewählt, die Auswahlliste zeigt die Taxonomieebene unter der Taxonomie Fächer mit dem Pfad SPRACHEN / ENGLISCH](assets/taxonomy_concept_eportfolio_v1_de.png){ class="shadow lightbox" title="ePortfolio, Metadaten eines Eintrags · 2026.10.09" }

### Fachbereiche in den Leistungsnachweisen [:octicons-tag-16:{ title="ab Release 16.1.0 (OO-5788)" }](https://track.frentix.com/issue/OO-5788){:target="_blank"} {: #evidence_of_achievements}

Damit sich Leistungsnachweise aus dem Course Planner nach Fächern geordnet finden lassen, gruppiert OpenOlat in der Liste der [Leistungsnachweise](../personal_menu/Evidence_of_Achievements.de.md) die Elemente eines Produkts nach ihren Fachbereichen. Die Gruppierung sehen Sie, wenn Sie oben die Kachel des Produkts wählen. Die Ansichten "Alle Leistungsnachweise" und "Einzelkurse" zeigen die Leistungsnachweise ohne Gruppierung. Für die Gruppierung zählen nur Fachbereiche, deren Ebenentyp die Einstellung "Leistungsnachweise" trägt.

![In den Leistungsnachweisen ist die Kachel des Produkts Sprachkurse 2026 gewählt, die Durchführung Englisch Intensivwoche Herbst 2026 steht unter ihrem Fachbereich Englisch](assets/taxonomy_concept_evidence_v1_de.png){ class="shadow lightbox" title="Persönliche Werkzeuge, Leistungsnachweise · 2026.10.09" }

[Zum Seitenanfang ^](#taxonomy_concept)


## Einrichtung {: #setup}

Wie Systemadministrator:innen eine Taxonomie anlegen, Ebenentypen und Taxonomieebenen erstellen, Kompetenzen zuweisen und Taxonomien importieren, beschreibt die Seite [Modul Taxonomie](../../manual_admin/administration/Modules_Taxonomy.de.md) im Administrationshandbuch. Die Auswahl der Taxonomie je Bereich steht auf den Seiten der einzelnen Module:

- [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md)
- [Modul Course Planner](../../manual_admin/administration/Modules_Course_Planner.de.md#linked_taxonomies)
- [e-Assessment Administration: Fragenpool](../../manual_admin/administration/eAssessment_Question_bank.de.md)
- [e-Assessment Administration: ePortfolio](../../manual_admin/administration/eAssessment_ePortfolio.de.md#taxonomy_linking)
- [Modul Media Center](../../manual_admin/administration/Modules_Media_Center.de.md#taxonomy)
- [Modul Dokumentenpool](../../manual_admin/administration/Modules_Document_pool.de.md#tab_document_pool)

Launcher und Filter des Katalogs richten Systemadministrator:innen in der System-Administration unter `Administration > Module > Katalog` ein, siehe [Modul Katalog](../../manual_admin/administration/Modules_Catalog_2.0.de.md).

[Zum Seitenanfang ^](#taxonomy_concept)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Modul Taxonomie >](../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Modul Katalog >](../../manual_admin/administration/Modules_Catalog_2.0.de.md)<br>
[Qualitätsmanagement: Analyse >](../area_modules/Quality_Management_Analysis.de.md)<br>
[Allgemeines zum Portfolio >](../area_modules/Portfolio_General_Information.de.md)<br>
[e-Assessment Administration: Fragenpool >](../../manual_admin/administration/eAssessment_Question_bank.de.md)<br>
[Modul Dokumentenpool >](../../manual_admin/administration/Modules_Document_pool.de.md)<br>
[Persönliche Erfolge/Leistungen: Kompetenzen >](../personal_menu/Competences.de.md)<br>
[Persönliche Erfolge/Leistungen: Leistungsnachweise >](../personal_menu/Evidence_of_Achievements.de.md)<br>
[Modul Lernressource >](../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[e-Assessment Administration: ePortfolio >](../../manual_admin/administration/eAssessment_ePortfolio.de.md)<br>
[Modul Media Center >](../../manual_admin/administration/Modules_Media_Center.de.md)

**Weiterführend**<br>
[Katalog 2.0: Übersicht >](../area_modules/catalog2.0/index.de.md)<br>
[Katalog 2.0 - Angebote >](../area_modules/catalog2.0_angebote.de.md)<br>
[Katalog 2.0 - Verwaltung >](../area_modules/catalog2.0_mgmt.de.md)<br>
[Fragenpool: Übersicht >](../area_modules/Question_Bank/index.de.md)<br>
[Fragenpool: Administration >](../area_modules/Question_Bank_Administration.de.md)<br>
[Kompetenzen verschlagworten >](../area_modules/Competences_tags.de.md)<br>
[Media Center: Informationen und Einstellungen zu Einzelmedien >](Media_Center_Items.de.md)<br>
[Kursbaustein "Übung" >](../learningresources/Course_Element_Practice.de.md)

[Zum Seitenanfang ^](#taxonomy_concept)
