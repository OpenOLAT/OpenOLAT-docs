# Modul Dokumentenpool {: #module_document_pool}

## Steckbrief

Name | Dokumentenpool
---------|----------
Verfügbar seit | Release 12.2 (OO-3055)
Voreinstellung | eingeschaltet
Steuert | Den [Bereich](../../manual_user/area_modules/index.de.md) "Dokumentenpool" in der Hauptnavigation, mit seinen Ordnern aus einer Taxonomie
Spezialität / Hinweis | Damit Benutzer:innen den Dokumentenpool sehen, wählen Sie nach der Installation im [Tab "Dokumentenpool"](#tab_document_pool) eine Taxonomie und schalten unter `Administration > Customizing > Bereiche` den Bereich "Dokumentenpool" ein. Auf Instanzen, die frentix betreibt, kann die Voreinstellung abweichen.

## Wozu dient das Modul "Dokumentenpool"? {: #purpose}

Mit dem Modul "Dokumentenpool" stellen Sie Dokumente zentral bereit, nach Taxonomieebenen geordnet, und legen fest, wer sie liest und wer Dokumente hochlädt. Systemadministrator:innen konfigurieren den Dokumentenpool in der System-Administration unter:<br>
`Administration > Module > Dokumentenpool`

!!! info "Was ist der Dokumentenpool?"

    Der Dokumentenpool ist eine Dokumentenbibliothek, deren Ordnerstruktur eine
    Taxonomie vorgibt: Die Taxonomieebenen bilden die Ordner. Wer welche Ordner sieht
    und wer Dokumente hochlädt, legen Kompetenzen fest. Eine Kompetenz verbindet eine
    Person mit einer Taxonomieebene: Die Person hat sie (Haben), strebt sie an (Ziel),
    unterrichtet sie (Unterrichten) oder verwaltet sie (Verwalten). So bilden Sie zum
    Beispiel die Ablage von Lehrmaterialien über die Kompetenz Unterrichten
    ab. Der Tab "Zugangsberechtigungen" nennt sie "Dozier-Kompetenz".

    Den Bereich Dokumentenpool sehen:

    * Administrator:innen und Principals (Rolle mit lesendem Zugriff auf die Objekte
      ihrer Organisation)
    * Personen, deren Kompetenz den Zugriff erlaubt, auch Lernende. Welche Kompetenzen
      das sind, legen Sie im [Tab "Zugangsberechtigungen"](#tab_permissions) fest.

    Die Dokumente stehen im Bereich Dokumentenpool zur Verfügung und, wenn
    [WebDAV](WebDAV.de.md) eingeschaltet ist, auch über WebDAV. In einen Kurs lassen
    sie sich nicht einbinden.

    Weitere Informationen finden Sie auf der Seite
    [Modul Taxonomie](Modules_Taxonomy.de.md). Wie der Dokumentenpool und die anderen
    Bereiche mit Taxonomie ihre Taxonomie verwenden, erklärt die Seite
    [Taxonomie](../../manual_user/basic_concepts/Taxonomy_Concept.de.md) im Benutzerhandbuch.

Der Dokumentenpool erscheint als eigener [Bereich](../../manual_user/area_modules/index.de.md) in der Hauptnavigation, je nach Platz im Menü "Mehr", sobald er eingeschaltet und der Bereich unter `Administration > Customizing > Bereiche` aktiviert ist (siehe [Tab Dokumentenpool](#tab_document_pool)).

![Bereich Dokumentenpool mit der Taxonomie links und den Ordnern der ausgewählten Taxonomieebene rechts, hier die Ordner Grammar und Texts: so finden Personen die Dokumente nach Fächern geordnet](assets/modules_document_pool_site_v1_de.png){ class="shadow lightbox" title="Bereich Dokumentenpool in der Hauptnavigation · 2026.12.07" }

## Tab Dokumentenpool {: #tab_document_pool}

Im Tab "Dokumentenpool" schalten Sie den Dokumentenpool mit der Checkbox "Dokumentenpool einschalten" ein. Danach erscheinen die übrigen Felder des Tabs sowie die Tabs "Zugangsberechtigungen" und "Infoseite". In der Hauptnavigation wird der Dokumentenpool erst sichtbar, wenn zusätzlich der Bereich "Dokumentenpool" aktiviert ist. Das geschieht in der System-Administration unter:<br>
`Administration > Customizing > Bereiche`

Im Feld "WebDAV Mountpunkt" legen Sie den Namen fest, unter dem der Dokumentenpool über WebDAV erreichbar ist. Im Feld "Taxonomie" wählen Sie die Taxonomie, deren Taxonomieebenen die Ordnerstruktur bilden. Beide Felder sind Pflichtfelder. Den Inhalt der Taxonomie definieren Sie in der System-Administration unter `Administration > Module > Taxonomie`. Die Dokumente gehören zu den Taxonomieebenen: Wählen Sie später eine andere Taxonomie, zeigt der Dokumentenpool deren Taxonomieebenen mit deren Dokumenten.

Mit "Vorlagen aktivieren" erscheint im Dokumentenpool der Ordner "Vorlagen" als oberster Eintrag der Navigation links. Dort laden Administrator:innen und Systemadministrator:innen Dokumente hoch, die alle lesen, die den Dokumentenpool öffnen, unabhängig von ihren Kompetenzen.

![Checkbox Dokumentenpool einschalten, Felder WebDAV Mountpunkt und Taxonomie sowie Checkbox Vorlagen aktivieren](assets/modules_document_pool_tab_document_pool_v1_de.png){ class="shadow lightbox" title="Tab Dokumentenpool in der System-Administration · 2026.10.09" }

## Tab Zugangsberechtigungen {: #tab_permissions}

Wer welche Dokumente lesen und hochladen darf, legen Sie im Tab "Zugangsberechtigungen" je Ebenentyp fest. Jede Taxonomieebene kann einen Ebenentyp tragen, etwa "Fach"; die Einstellungen eines Ebenentyps gelten für alle Taxonomieebenen dieses Typs. Für jeden Ebenentyp der gewählten Taxonomie zeigt der Tab einen eigenen Block. Die Oberfläche nennt den Ebenentyp hier Kompetenztyp: Der Titel des Blocks lautet Kompetenztyp, gefolgt vom Titel des Ebenentyps, zum Beispiel Kompetenztyp "Fach". Ebenentypen wie "Handlungsfeld" und "Fach" legen Sie in der System-Administration unter `Administration > Module > Taxonomie` im Tab "Ebenentypen" an.

Jeder Block bietet diese Einstellungen:

  * **In Dokumentenpool verwenden:** Legt fest, ob Taxonomieebenen dieses Typs im Dokumentenpool erscheinen. Ohne Häkchen blendet der Dokumentenpool die Ebene aus und zeigt ihre Unterebenen eine Stufe höher an, und OpenOlat setzt beim Speichern alle übrigen Einstellungen des Blocks zurück. Die Einstellung ist dieselbe wie "Sichtbar" beim Ebenentyp im Modul Taxonomie: Ein Häkchen hier setzt auch dort das Häkchen.
  * **Dokumente einschalten:** Nur mit Häkchen erhält eine Taxonomieebene dieses Typs einen Ordner, in den sich Dokumente hochladen lassen. Ohne Häkchen gliedert die Ebene nur die Struktur.
  * **Verwalter:innen-Kompetenz:** Mit "Verwaltung zulassen" lesen Personen mit der Kompetenz Verwalten die Dokumente der Taxonomieebene und laden Dokumente hoch.
  * **Dozier-Kompetenz:** Mit "Lesender Zugriff gestatten" lesen Personen mit der Kompetenz Unterrichten die Dokumente der Taxonomieebene. In das Feld zwischen "Lesender Zugriff zusätzlich auch auf" und "übergeordnete Ebene/n gestatten" tragen Sie eine Zahl ein: So viele übergeordnete Taxonomieebenen dürfen diese Personen zusätzlich lesen; die Zahl gilt nur für den lesenden Zugriff. Mit "Schreibender Zugriff gestatten" laden sie auch Dokumente hoch. Setzen Sie dafür beide Häkchen: Den Ordner zeigt der Dokumentenpool nur mit lesendem Zugriff.
  * **Haben-Kompetenz:** Mit "Lesender Zugriff gestatten" lesen Personen mit der Kompetenz Haben die Dokumente der Taxonomieebene.
  * **Ziel-Kompetenz:** Mit "Lesender Zugriff gestatten" lesen Personen mit der Kompetenz Ziel die Dokumente der Taxonomieebene.

Rechte, die eine Person auf einer Taxonomieebene hat, gelten auch auf allen Unterebenen, unabhängig von deren Ebenentyp. Die Einstellungen aller Blöcke übernehmen Sie mit "Speichern".

Verwaltet ein externes System einen Ebenentyp, lassen sich diese Einstellungen hier nicht ändern: "In Dokumentenpool verwenden" sperrt das managed Flag "visibility", die übrigen Einstellungen sperrt "librarySettings". Mehr dazu: [REST-API: Extern verwaltete (managed) Objekte](REST_API.de.md#managed)

Den Zugang zu den Ordnern einer Taxonomieebene erhält eine Person mit einer Kompetenz auf dieser Taxonomieebene. Kompetenzen weisen Sie in der System-Administration unter `Administration > Module > Taxonomie` bei der Taxonomieebene zu: die Kompetenzen Unterrichten, Haben und Ziel im Tab "Kompetenzen", die Kompetenz Verwalten im Tab "Verwaltung". In der Benutzerverwaltung weisen Sie alle vier Kompetenzen im Tab "Kompetenzen" eines Kontos zu. Ein externes System trägt Kompetenzen über die [REST-API](REST_API.de.md) ein.

![Alle Einstellungen im Block Kompetenztyp Top Level, bei der Dozier-Kompetenz zusätzlich übergeordnete Ebenen und schreibender Zugriff](assets/modules_document_pool_tab_permissions_v1_de.png){ class="shadow lightbox" title="Tab Zugangsberechtigungen in der System-Administration · 2026.10.09" }

## Tab Infoseite [:octicons-tag-16:{ title="ab Release 12.3 (OO-3227)" }](https://track.frentix.com/issue/OO-3227) {: #tab_info_page}

Wer den Dokumentenpool öffnet, sieht auf der obersten Ebene die Infoseite. Hinterlegen Sie dort zum Beispiel eine Anleitung zum Gebrauch des Dokumentenpools. Im Tab "Infoseite" legen Sie die Seite mit "Infoseite erstellen" an und ändern sie später mit "Infoseite bearbeiten". Fehlt die Infoseite, zeigt der Dokumentenpool an ihrer Stelle den Hinweis, die Systemadministration um eine Infoseite zu bitten.

![Infoseite mit einem Willkommenstext rechts neben der obersten Ebene Taxonomie im Bereich Dokumentenpool: was Personen beim Öffnen des Dokumentenpools zuerst sehen](assets/modules_document_pool_info_page_v1_de.png){ class="shadow lightbox" title="Infoseite des Bereichs Dokumentenpool · 2026.12.07" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[WebDAV >](WebDAV.de.md)<br>
[Modul Taxonomie >](Modules_Taxonomy.de.md)<br>
[Taxonomie >](../../manual_user/basic_concepts/Taxonomy_Concept.de.md)<br>
[Bereiche und Module >](../../manual_user/area_modules/index.de.md)<br>
[REST-API >](REST_API.de.md)

**Weiterführend**<br>
[Customizing: Bereiche >](Customizing_Sites.de.md)

[Zum Seitenanfang ^](#module_document_pool)
