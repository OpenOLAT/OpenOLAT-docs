# Taxonomie: Kompetenzen {: #competences}

Sie möchten festhalten, wer Englisch unterrichtet, oder einer Person die Fragen und Dokumente eines Fachs öffnen? Beides regeln Kompetenzen. Eine Kompetenz verbindet eine Person mit einer Taxonomieebene, also zum Beispiel mit dem Fach "Englisch".


## Kompetenztypen {: #competence_types}

Der Kompetenztyp sagt, in welcher Beziehung die Person zur Taxonomieebene steht:

| Kompetenztyp | Bedeutung | Wo OpenOlat ihn auswertet |
|---|---|---|
| Ziel | Die Person strebt die Kompetenz an. | bei der Person unter "Kompetenzen", je nach Einstellung Zugang zu Dokumenten im Dokumentenpool |
| Haben | Die Person hat die Kompetenz. Sobald eine Person in ihrem [ePortfolio](../../area_modules/Portfolio_General_Information.de.md) einem Eintrag im Feld "Kompetenzen" eine Kompetenz zuordnet, trägt OpenOlat ihr diese Kompetenz automatisch ein. | im ePortfolio bei den Einträgen, bei der Person unter "Kompetenzen", je nach Einstellung Zugang zu Dokumenten im Dokumentenpool |
| Unterrichten (in einigen Einstellungen "Dozieren") | Die Person unterrichtet das Fach und gibt ihr Wissen weiter. | Zugang zu Fachbereichen im Fragenpool, je nach Einstellung zu Dokumenten im Dokumentenpool |
| Verwalten | Die Person verwaltet diesen Teil der Taxonomie. | Zugang zu Fachbereichen im Fragenpool, je nach Einstellung zu Dokumenten im Dokumentenpool, Bearbeiten der Taxonomieebene in der Katalog-Verwaltung |

Eine Kompetenz kann ein Verfalldatum tragen. Sie öffnet Zugänge bis zu diesem Datum.

Eine Kompetenz auf einer Taxonomieebene gilt beim Zugang auch für ihre Unterebenen: Wer «Sprachen» unterrichtet, unterrichtet auch «Deutsch» und «Englisch».

[Zum Seitenanfang ^](#competences)


## Zugang zu Fragenpool und Dokumentenpool {: #competence_access}

Im **Fragenpool** wirken Kompetenzen, sobald der Beurteilungsprozess eingeschaltet ist, bei dem Autor:innen Fragen gegenseitig beurteilen. Personen mit der Kompetenz Unterrichten oder Verwalten sehen ihre Fachbereiche dann im Menü unter "Mein Fragenpool" und "Beurteilung". Unter "Final" stehen die fertig beurteilten Fragen. Zwei Einstellungen in der System-Administration regeln die Einzelheiten, siehe [e-Assessment Administration: Fragenpool](../../../manual_admin/administration/eAssessment_Question_bank.de.md):

- **"Auswählbare Fachbereiche"**: ob Personen ihre Fragen allen Fachbereichen zuordnen oder nur jenen, die sie unterrichten oder verwalten
- **"Sichtbarkeit von finalen Fragen"**: ob "Final" nur bei der Kompetenz Verwalten erscheint oder auch bei Unterrichten

![Eine Person mit der Kompetenz Unterrichten auf dem Fachbereich Englisch sieht ihn bei eingeschaltetem Beurteilungsprozess im Menü des Fragenpools, die Liste zeigt die Fragen dieses Fachbereichs](../assets/taxonomy_concept_question_bank_v1_de.png){ class="shadow lightbox" title="Fragenpool, Mein Fragenpool · 2026.10.09" }

Ist der Beurteilungsprozess ausgeschaltet, ordnen alle Personen ihre Fragen jedem Fachbereich zu.

Im **Dokumentenpool** öffnen Kompetenzen den Zugang zu den Dokumenten einer Taxonomieebene. Welcher Kompetenztyp Dokumente lesen und welcher sie auch hochladen darf, legen Systemadministrator:innen je Ebenentyp fest, in der System-Administration unter `Administration > Module > Dokumentenpool` im Tab "Zugangsberechtigungen". Jeder Block dieses Tabs gehört zu einem Ebenentyp. Mehr dazu: [Modul Dokumentenpool](../../../manual_admin/administration/Modules_Document_pool.de.md#tab_permissions).

[Zum Seitenanfang ^](#competences)


## Kompetenzen zuweisen {: #assign_competences}

Wer Kompetenzen zuweist, hängt davon ab, wo Sie arbeiten. Drei der vier Wege gehen ohne Systemadministrator:innen:

- **In der Benutzerverwaltung, an der Person:** Benutzerverwalter:innen, Rollenverwalter:innen und Administrator:innen öffnen `Benutzerverwaltung > "Person" > Tab "Kompetenzen"` und klicken auf den Button des Kompetenztyps, zum Beispiel "Unterrichten" hinzufügen.
- **In der System-Administration, an der Taxonomieebene:** Systemadministrator:innen öffnen `Administration > Module > Taxonomie > "Taxonomietitel" > "Taxonomieebene"`. Die Kompetenz Verwalten weisen sie im Tab "Verwaltung" zu, die übrigen im Tab "Kompetenzen".
- **In der [Katalog-Verwaltung](../../area_modules/catalog2.0_mgmt.de.md), an der Taxonomieebene:** Administrator:innen und dazu berechtigte Lernressourcenverwalter:innen nutzen dieselben Tabs, für die Taxonomien, die bei Lernressourcen / Katalog ausgewählt sind.
- **Im ePortfolio, durch die Person selbst:** Die Kompetenz Haben entsteht, sobald eine Person einem ihrer Einträge eine Kompetenz zuordnet, siehe [Kompetenzen im ePortfolio](#eportfolio).

[Zum Seitenanfang ^](#competences)


## Eigene Kompetenzen ansehen {: #own_competences}

Jede Person sieht ihre eigenen Kompetenzen in den persönlichen Werkzeugen unter [Kompetenzen](../../personal_menu/Competences.de.md).

![Unter Meine Kompetenzen zeigt die Spalte Typ für jede Kompetenz, ob die Person sie anstrebt, hat, unterrichtet oder verwaltet](../assets/taxonomy_concept_competences_v1_de.png){ class="shadow lightbox" title="Persönliche Werkzeuge, Kompetenzen · 2026.10.09" }

[Zum Seitenanfang ^](#competences)


## Kompetenzen im ePortfolio [:octicons-tag-16:{ title="ab Release 15.5.0 (OO-5178)" }](https://track.frentix.com/issue/OO-5178){:target="_blank"} {: #eportfolio}

Voraussetzung: Systemadministrator:innen haben in der System-Administration unter `Administration > e-Assessment > ePortfolio` den Schalter "Taxonomieverknüpfung einschalten" aktiviert und mindestens eine Taxonomie ausgewählt.

Wer im ePortfolio festhalten will, zu welchen Kompetenzen ein Eintrag gehört, ordnet ihm Kompetenzen zu:

- im Kopf des Eintrags neben "Kompetenzen" über "Hinzufügen" oder "Bearbeiten"
- unter "Metadaten bearbeiten" im Feld "Kompetenzen", wie im Bild

Die Auswahlliste zeigt zu jeder Taxonomieebene ihre Taxonomie und ihren Pfad. Zur Auswahl stehen Taxonomieebenen, deren Ebenentyp die Einstellung "Kompetenzen" trägt, und Taxonomieebenen ohne Ebenentyp.

![Im Dialog Metadaten bearbeiten eines Portfolioeintrags ist im Feld Kompetenzen Englisch gewählt, die Auswahlliste zeigt die Taxonomieebene unter der Taxonomie Fächer mit dem Pfad SPRACHEN / ENGLISCH](../assets/taxonomy_concept_eportfolio_v1_de.png){ class="shadow lightbox" title="ePortfolio, Metadaten eines Eintrags · 2026.10.09" }

!!! warning "Achtung"

    Schalten Administrator:innen an einem Ebenentyp die Einstellung "Kompetenzen" aus, entfernt OpenOlat alle Taxonomieebenen dieses Typs aus den bestehenden Portfolioeinträgen.

[Zum Seitenanfang ^](#competences)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Allgemeines zum Portfolio >](../../area_modules/Portfolio_General_Information.de.md)<br>
[e-Assessment Administration: Fragenpool >](../../../manual_admin/administration/eAssessment_Question_bank.de.md)<br>
[Modul Dokumentenpool >](../../../manual_admin/administration/Modules_Document_pool.de.md)<br>
[Katalog 2.0 - Verwaltung >](../../area_modules/catalog2.0_mgmt.de.md)<br>
[Persönliche Erfolge/Leistungen: Kompetenzen >](../../personal_menu/Competences.de.md)

**Weiterführend**<br>
[Taxonomie >](index.de.md)<br>
[Taxonomie: Bereiche >](Taxonomy_Areas.de.md)<br>
[Taxonomie: Fachbereiche >](Taxonomy_Subjects.de.md)<br>
[Taxonomie: Katalog >](Taxonomy_Catalog.de.md)<br>
[Modul Taxonomie >](../../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Fragenpool: Übersicht >](../../area_modules/Question_Bank/index.de.md)<br>
[Kompetenzen verschlagworten >](../../area_modules/Competences_tags.de.md)

[Zum Seitenanfang ^](#competences)
