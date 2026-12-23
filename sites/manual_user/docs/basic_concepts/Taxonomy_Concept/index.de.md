# Taxonomie {: #taxonomy_concept}

Viele Organisationen ordnen ihr Angebot nach Fächern, Themen oder Kompetenzen: Kurse im Katalog, Fragen im Fragenpool, Medien im Media Center. Ohne gemeinsame Ordnung heisst dieselbe Sache an jeder Stelle anders. Eine Taxonomie legt diese Ordnung einmal zentral fest, und Sie finden Kurse, Fragen und Medien überall unter denselben Begriffen.

Diese Seite erklärt, was eine Taxonomie ist und wie sie aufgebaut ist. Was Sie damit tun, zeigen vier Themenseiten:

| Thema | Wozu |
|---|---|
| [Bereiche](Taxonomy_Areas.de.md) | Festlegen, wo in OpenOlat welche Taxonomie gilt, und herausfinden, warum die gewünschten Begriffe nicht zur Auswahl stehen. |
| [Fachbereiche](Taxonomy_Subjects.de.md) | Kurse, Fragen, Medien und Termine einem Fach zuordnen und Listen nach diesem Fach filtern. |
| [Katalog](Taxonomy_Catalog.de.md) | Den Katalog nach Fächern gliedern, sodass Personen Angebote über ihr Fach finden. |
| [Kompetenzen](Taxonomy_Competences.de.md) | Festhalten, wer ein Fach unterrichtet, verwaltet oder beherrscht, und damit den Zugang zu Fragen und Dokumenten regeln. |


## Was ist eine Taxonomie? {: #what_is_a_taxonomy}

Eine Taxonomie ordnet Begriffe in mehreren Stufen zu einem Baum: Oben stehen allgemeine Begriffe, auf jeder Stufe darunter genauere. Bekannt ist das Prinzip aus der Biologie, die Lebewesen so ordnet. Der Löwe gehört zu den Grosskatzen, die Grosskatzen gehören zu den Raubtieren, die Raubtiere zu den Säugetieren. Unter den Grosskatzen steht neben dem Löwen zum Beispiel auch der Tiger. So hat jeder Begriff höchstens einen übergeordneten Begriff, unter ihm können aber mehrere genauere stehen.

In OpenOlat ordnet eine Taxonomie nach demselben Prinzip die Fächer, Themen oder Kompetenzen Ihrer Organisation. Eine Taxonomie nach Fächern kann zum Beispiel so aussehen:

- Sprachen
    - Deutsch
    - Englisch
- MINT
    - Mathematik
    - Biologie

MINT steht für Mathematik, Informatik, Naturwissenschaften und Technik.

Diese Begriffe weisen Sie Kursen und anderen Lernressourcen, Durchführungen aus dem Course Planner, Fragen und Medien zu. Mit ihnen beschreiben Sie auch, was Personen können oder unterrichten.

Die Lernzieltaxonomie nach Bloom ist etwas anderes: Sie stuft Lernziele nach Denkschritten ein, vom Erinnern bis zum Erschaffen. Die Taxonomie in OpenOlat ordnet Begriffe in einem Baum.

OpenOlat führt beliebig viele Taxonomien nebeneinander, etwa eine nach Fächern für den Katalog und eine nach Kompetenzen für das ePortfolio.

[Zum Seitenanfang ^](#taxonomy_concept)


## Aufbau einer Taxonomie [:octicons-tag-16:{ title="ab Release 12.2 (OO-3047)" }](https://track.frentix.com/issue/OO-3047){:target="_blank"} {: #structure}

Wer eine Taxonomie einrichtet oder in einem Bereich nutzt, trifft auf vier Begriffe, die aufeinander aufbauen:

| Begriff | Was es ist | Beispiel |
|---|---|---|
| Taxonomie | der ganze Baum, mit einem eigenen Titel | «Fächer» |
| Taxonomieebene | ein einzelner Begriff im Baum, mit Titel, Beschreibung und optional Bildern | «Sprachen», darunter «Englisch» |
| Ebenentyp | die Art einer Taxonomieebene. Er steuert, wofür OpenOlat Ebenen dieses Typs verwendet, zum Beispiel im ePortfolio als Kompetenz | «Handlungsfeld» (eine Gruppe verwandter Fächer), «Fach» |
| Kompetenz | die Verbindung einer Person mit einer Taxonomieebene, mit einem von vier Kompetenztypen (Ziel, Haben, Unterrichten, Verwalten), siehe [Taxonomie: Kompetenzen](Taxonomy_Competences.de.md) | eine Person unterrichtet «Englisch» |

Jeder einzelne Begriff im Baum ist eine eigene Taxonomieebene. «Sprachen» und «MINT» sind also zwei Taxonomieebenen, die auf derselben Stufe stehen. «Deutsch» und «Englisch» stehen unter «Sprachen» und heissen deshalb Unterebenen von «Sprachen».

!!! info "Wichtig"

    Hängt eine Taxonomieebene an einer Lernressource, einer Durchführung, einer Frage oder einem Medium, heisst sie dort Fachbereich.

![Systemadministrator:innen erstellen Taxonomieebenen, Autor:innen wählen sie am Objekt als Fachbereich](../assets/taxonomy_concept_subject_flow_v2_de.svg){ class="shadow lightbox" title="Vom Erstellen der Taxonomieebene zum Fachbereich · 2026.11.05" }

[Zum Seitenanfang ^](#taxonomy_concept)


## Fachbereich und Kompetenz {: #how_it_works}

Wer eine Taxonomie einmal pflegt, nutzt jede ihrer Taxonomieebenen an zwei Stellen: an Objekten und an Personen.

- **An Objekten** heisst sie Fachbereich. Autor:innen ordnen Kurse, Fragen und Medien Fachbereichen zu, Kursplaner:innen im Course Planner die Durchführungen. Über die Fachbereiche finden Personen Angebote im Katalog, grenzen Listen mit Filtern ein und werten Ergebnisse aus.
- **An Personen** heisst sie Kompetenz. Eine Kompetenz zeigt, ob eine Person ein Fach anstrebt, beherrscht, unterrichtet oder verwaltet. Im Fragenpool öffnen die Kompetenzen Unterrichten und Verwalten bei eingeschaltetem Beurteilungsprozess den Zugang zu den Fachbereichen. Im Dokumentenpool öffnen Kompetenzen den Zugang zu den Dokumenten einer Taxonomieebene, je nach Einstellung des Ebenentyps.

In welchen Bereichen eine Taxonomie zur Auswahl steht, legen Systemadministrator:innen je Bereich fest, siehe [Taxonomie: Bereiche](Taxonomy_Areas.de.md). Jede Person sieht ihre eigenen Kompetenzen aus allen Taxonomien in den persönlichen Werkzeugen unter "Kompetenzen".

![Eine Taxonomieebene dient an Objekten als Fachbereich und an Personen als Kompetenz](../assets/taxonomy_concept_how_it_works_v3_de.svg){ class="shadow lightbox" title="Fachbereich und Kompetenz · 2026.12.23" }

[Zum Seitenanfang ^](#taxonomy_concept)


## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Taxonomie: Bereiche >](Taxonomy_Areas.de.md)<br>
[Taxonomie: Fachbereiche >](Taxonomy_Subjects.de.md)<br>
[Taxonomie: Katalog >](Taxonomy_Catalog.de.md)<br>
[Taxonomie: Kompetenzen >](Taxonomy_Competences.de.md)<br>
[Modul Taxonomie >](../../../manual_admin/administration/Modules_Taxonomy.de.md)

[Zum Seitenanfang ^](#taxonomy_concept)
