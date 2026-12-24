# Customizing: Bereiche {: #sites}

Auf der Seite "Bereiche" legen Systemadministrator:innen fest, welche Bereiche die Hauptnavigation in der obersten Zeile anbietet, in welcher Reihenfolge und für welche Rollen. Sie finden die Seite in der System-Administration unter:<br>
`Administration > Customizing > Bereiche`

Auf der Seite stehen sieben Schaltflächen nebeneinander, die Segmente: "Reihenfolge", "Infoseite n°1" bis "Infoseite n°4", "Externe Seite n°1" und "Externe Seite n°2". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

Was ein Bereich ist und wovon abhängt, ob eine Person ihn sieht, erklärt das Benutzerhandbuch auf der Seite [Bereiche und Module](../../manual_user/area_modules/index.de.md#conditions).

## Reihenfolge {: #tab-reihenfolge}

Im Segment "Reihenfolge" schalten Sie die Bereiche für die ganze Instanz frei und ordnen sie. Die Checkbox "Aktiviert" gibt einen Bereich frei, die Pfeile "Hoch" und "Runter" legen die Reihenfolge fest. Einzelne Einträge heissen in der Liste anders als der Bereich in der Hauptnavigation: Der Eintrag "Meine Kurse" erscheint dort als "Kurse".

Der Eintrag "Coaching" ("Coaching-Werkzeug") lässt sich nicht deaktivieren, weil Betreuer:innen und Besitzer:innen ihre Lernressourcen über das Coaching erreichen: Die Checkbox "Aktiviert" ist ausgegraut. Reihenfolge und Zugang bleiben einstellbar. [:octicons-tag-16:{ title="ab Release 21.0.1 (OO-9661)" }](https://track.frentix.com/issue/OO-9661)

![Checkbox Aktiviert beim Eintrag Coaching (Coaching-Werkzeug) ausgegraut, Zugang und die Pfeile Hoch und Runter bleiben einstellbar](assets/admin_customizing_sites_v3_de.png){ class="shadow lightbox" title="Segment Reihenfolge auf der Seite Bereiche · 2026.10.09" }

Die Liste gilt für die ganze Instanz. Drei weitere Punkte entscheiden mit darüber, ob eine Person einen Bereich sieht.

**Das Modul muss aktiv sein.** Ein Eintrag erscheint nur, wenn zusätzlich das zugehörige Modul eingeschaltet ist. Ein aktivierter Eintrag "Katalog" bleibt ohne Wirkung, solange das [Modul Katalog](Modules_Catalog_2.0.de.md) ausgeschaltet ist. Bei ausgeschaltetem Modul ist die Checkbox "Aktiviert" des Eintrags ausgegraut.

**Die Spalte "Zugang" entscheidet je Rolle.** Sie bestimmt, welche Rollen den Bereich sehen, zum Beispiel "Registrierte Konten ohne Gäste/externe Benutzer:innen" oder "Autor:innen und Lernressourcenverwalter:innen". Zwei Personen mit verschiedenen Rollen sehen deshalb eine verschiedene Hauptnavigation.

**Der Platz in der Zeile entscheidet über die Darstellung.** Bereiche, die nicht mehr in die oberste Zeile passen, sammelt OpenOlat im Menü "Mehr" am rechten Rand. Das hängt von der Bildschirmbreite der Betrachterin ab und lässt sich nicht einstellen.


## Infoseiten und externe Seiten [:octicons-tag-16:{ title="ab Release 9.1 (OO-715)" }](https://track.frentix.com/issue/OO-715){:target="_blank"} {: #ubrige-tabs}

In den Segmenten "Infoseite n°1" bis "Infoseite n°4" binden Sie je einen Kurs als eigenen Bereich in die Hauptnavigation ein, zum Beispiel für Informationen an alle Personen der Instanz. Ein solcher Bereich "Infoseite" ist ein ganzer Kurs mit eigenem Eintrag in der Hauptnavigation. Er ist nicht dasselbe wie die [Infoseite einer Lernressource](../../manual_user/learningresources/General_Functions_Infopage/index.de.md), die einen Kurs beschreibt, bevor eine Person ihn betritt.

![Je Sprache ein eigener Titel und eine eigene Lernressource, hervorgehoben die Zeile für Deutsch, darüber Kurs-Toolbar für alle anzeigen und Icon CSS Class](assets/admin_customizing_infopage_v2_de.png){ class="shadow lightbox" title="Segment Infoseite n°1 auf der Seite Bereiche · 2026.10.09" }

Je Sprache hinterlegen Sie einen eigenen Titel und eine eigene Lernressource. Mit "Auswählen" öffnen Sie die Suche nach der referenzierbaren Lernressource. Erst dort verbinden Sie den Bereich mit einem Kurs. Die Checkbox "Standard" bestimmt den Eintrag, der gilt, wenn für die Sprache einer Person keiner hinterlegt ist.

Das Feld "Icon CSS Class" gibt dem Eintrag in der Hauptnavigation eine CSS-Klasse. Ein Symbol erscheint nur, wenn das Theme Ihrer Instanz für diese Klasse eines vorsieht. Mit der Checkbox "Kurs-Toolbar für alle anzeigen" sehen alle Personen die Toolbar des Kurses. Ohne Häkchen sehen sie nur Personen, die den Kurs verwalten dürfen, zum Beispiel Besitzer:innen.

![Kurs aus der Liste wählen, oder über Erstellen und Datei importieren eine neue Lernressource anlegen](assets/admin_customizing_infopage_select_v1_de.png){ class="shadow lightbox" title="Dialog Referenzierbare Lernressource suchen" }

In den Segmenten "Externe Seite n°1" und "Externe Seite n°2" binden Sie je Sprache eine externe URL mit eigenem Titel als Bereich ein. [:octicons-tag-16:{ title="ab Release 18.2 (OO-7398)" }](https://track.frentix.com/issue/OO-7398)

Mit der Checkbox "iFrame" zeigt OpenOlat die Seite eingebettet im Bereich an. Ohne Häkchen führt der Eintrag als Link direkt auf die externe Seite.

Mit Häkchen gilt: Beim Speichern ruft OpenOlat die Adresse auf und prüft, ob die Seite eine Einbettung erlaubt. Liegt die Adresse im lokalen Netz und ist in der System-Administration unter `Administration > Login > Sicherheit` die Checkbox "SSRF-Mitigation" gewählt, weist OpenOlat die Adresse ab. Eine abgewiesene Adresse meldet OpenOlat gleich wie eine Seite, die keine Einbettung erlaubt: "Diese URL unterstützt keine iFrame Einbettung." Eine Adresse aus dem lokalen Netz lässt sich nur über eine Ausnahme in der Serverkonfiguration freigeben, siehe [Sicherheit](Login_Security.de.md#ssrf). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)

[Zum Seitenanfang ^](#sites)


## Portal [:octicons-tag-16:{ title="ab Release 10.0 (OO-982)" }](https://track.frentix.com/issue/OO-982) {: #portal}

Das Portal ist ein Bereich der Hauptnavigation, auf dem Personen Schnellzugänge, etwa zu ihren Gruppen, Kursen oder zum Kalender, selbst anordnen. Sie schalten es auf der Seite "Bereiche" im Segment "Reihenfolge" mit dem Eintrag "Portal" frei. Welche Schnellzugänge eine Person auf ihrem Portal zeigt, legt sie selbst mit "Seite konfigurieren" fest, siehe [Portal konfigurieren](../../manual_user/basic_concepts/Portal_configuration.de.md).

!!! tip "Tipp"
    Lassen Sie den Eintrag "Portal" ausgeschaltet. Andere Module von OpenOlat haben das Portal abgelöst.

[Zum Seitenanfang ^](#sites)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Bereiche und Module >](../../manual_user/area_modules/index.de.md)<br>
[Modul Katalog >](Modules_Catalog_2.0.de.md)<br>
[Allgemeine Funktionen: Infoseite >](../../manual_user/learningresources/General_Functions_Infopage/index.de.md)<br>
[Sicherheit >](Login_Security.de.md)<br>
[Portal konfigurieren >](../../manual_user/basic_concepts/Portal_configuration.de.md)

**Weiterführend**<br>
[Customizing: Übersicht >](Customizing/index.de.md)<br>
[Navigation >](../../manual_user/basic_concepts/Navigation.de.md)<br>
[Startseite >](Landing_pages.de.md)<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#sites)
