# Course Planner: Import / Export {: #import_export}

Produkte, Durchführungen und Mitgliedschaften lassen sich im Course Planner über eine Excel-Datei exportieren und importieren. Der Import-Assistent prüft die Daten in jedem Schritt und zeigt vor der Ausführung genau an, was neu erstellt, geändert oder ignoriert wird [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9083)" }](https://track.frentix.com/issue/OO-9083){:target="_blank"}.

## Übersicht {: #overview}

Export und Import ergänzen die manuelle Erfassung im Course Planner: Bestehende Strukturen lassen sich als Excel-Datei exportieren, in dieser Datei bearbeiten und anschliessend wieder importieren, um Produkte, Durchführungen und Mitgliedschaften in grosser Zahl neu anzulegen oder zu aktualisieren.

Gedacht sind Export und Import für Aufgaben, die viele Objekte gleichzeitig betreffen. Ein einzelnes Produkt, eine einzelne Durchführung oder Mitgliedschaft ändern Sie einfacher direkt in der Oberfläche. Typische Einsatzfälle sind:

* das Anlegen vieler neuer Produkte, Durchführungen und Termine auf einmal
* das Abstimmen von Datum, Zeit, Ort und Räumen mehrerer Termine
* die Kontrolle der Planungsdaten: Der Import-Assistent prüft eine Datei vollständig und zeigt Fehler und Warnungen an. Wird er vor dem Abschluss abgebrochen, ändert er nichts.
* die Archivierung eines Planungsstands als Excel-Datei. Kurse und Templates sind darin über ihr Kennzeichen enthalten: Ist ein Kurs oder Template auf der Instanz genau einmal mit diesem Kennzeichen vorhanden, verknüpft ein erneuter Import ihn wieder. Passwörter enthält der Export nicht. Für neue Konten lassen sie sich beim Import setzen, in einer zusätzlichen Spalte nach "Erstellungsdatum" im Sheet "Konten". Bei bestehenden Konten muss diese Spalte leer bleiben.
* das Einrichten einer Demo- oder Testumgebung, sofern dort Organisationen, Elementtypen, Fachbereiche, Räume sowie Kurse und Templates mit denselben Kennzeichen bereits existieren

!!! warning "Achtung"

    Ein Import ändert viele Objekte in einem Durchgang. Es empfiehlt sich, vor jedem Import den aktuellen Stand zu exportieren und die Übersicht jedes Schritts genau zu prüfen. Grössere Importe testen Sie am besten zuerst auf einer Testinstanz.

Folgende Elemente können exportiert bzw. importiert werden:

* Produkte
* Durchführungen (Elemente, Templates, Kurse, Termine)
* Mitgliedschaften: welche Person in welcher Rolle zu einer Durchführung oder einem ihrer Elemente gehört
* Konten: der Zugang der Personen zu OpenOlat, mit Anmeldename und Profilangaben

Wie Konten und Mitgliedschaften zusammenhängen und was der Import mit ihnen tut, beschreibt der Abschnitt [Konten und Mitgliedschaften](#accounts_memberships).

Den Import-Assistenten starten Sie auf dem Course-Planner-Dashboard über das Mehr-Menü (⋮) oben rechts:<br>
`Course Planner > Mehr-Menü (⋮) > Importieren`

![Eintrag Importieren im Mehr-Menü oben rechts](../assets/course_planner_import_v2_de.png){ class="shadow lightbox" title="Einstiegsseite des Course Planners · 2026.12.15" }

[zum Seitenanfang ^](#import_export)

---

## Export [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9178)" }](https://track.frentix.com/issue/OO-9178){:target="_blank"} {: #export}

### Einstiegspunkte {: #export_entry_points}

Der Export steht Kursplaner:innen und Administrator:innen für alle Produkte und Durchführungen zur Verfügung, Produktbesitzer:innen für ihre Produkte samt deren Durchführungen und Elementbesitzer:innen für die Durchführungen, die sie besitzen. Sie finden ihn an mehreren Stellen im Course Planner:

* Auf den Seiten "Produkte" und "Durchführungen", die Sie über die Navigation des Course-Planner-Dashboards öffnen: im Mehr-Menü (⋮) am Ende einer Zeile oder als Sammelaktion: Sobald Sie mehrere Einträge ausgewählt haben, erscheint über der Tabelle der Button "Export"
* Auf der Seite eines einzelnen Produkts: im Mehr-Menü (⋮) oben rechts, sowie im Tab "Durchführungen" im Mehr-Menü am Ende einer Zeile oder als Sammelaktion
* Auf der Seite einer einzelnen Durchführung: im Mehr-Menü (⋮) oben rechts, unabhängig davon, welcher Tab offen ist

Elementbesitzer:innen exportieren ihre Durchführungen einzeln, über das Mehr-Menü am Ende der Zeile oder auf der Seite der Durchführung. Die Sammelaktion "Export" steht Kursplaner:innen, Administrator:innen und Produktbesitzer:innen zur Verfügung.

Ein Export auf Ebene der Durchführung enthält die Durchführung mit allen Elementen, Kursen, Templates und Terminen darunter, auch beim Export mehrerer ausgewählter Durchführungen. Ob auch die Mitgliedschaften und Konten dabei sind, hängt von Ihren Rechten ab, siehe [Aufbau der Excel-Datei](#export_file_structure).

##### Seite Produkte, Zeilenmenü
![Aktion Export im Menü der drei Punkte am Zeilenende eines Produkts](../assets/course_planner_export_product_v2_de.png){ class="shadow lightbox" title="Produktliste des Course Planners · 2026.12.15" }

##### Seite Produkte, Sammelaktion
![Zwei markierte Produkte und der Button Export über der Liste](../assets/course_planner_export_product_bulk_v2_de.png){ class="shadow lightbox" title="Produktliste mit zwei ausgewählten Produkten · 2026.12.15" }

##### Seite Durchführungen
![Zwei markierte Durchführungen mit dem Button Export über der Liste, dazu die Aktion Export im Zeilenmenü](../assets/course_planner_export_implementation_v2_de.png){ class="shadow lightbox" title="Liste der Durchführungen im Course Planner · 2026.12.15" }

##### Seite einer Durchführung
![Aktion Export im Menü der drei Punkte oben rechts einer Durchführung](../assets/course_planner_export_members_v2_de.png){ class="shadow lightbox" title="Seite einer Durchführung · 2026.12.15" }

### Aufbau der Excel-Datei {: #export_file_structure}

Der Dateiname der exportierten Excel-Datei folgt dem Muster "CPL_Produkte_\<Datum und Zeit\>".

Die exportierte Excel-Datei enthält bis zu vier Sheets mit Daten:

* **Produkte:** Titel, Kennzeichen, ORG-Kennzeichen, Absenzen, Beschreibung, Erstellungsdatum, zuletzt geändert
* **Durchführungen:** eine Zeile pro Objekt (Durchführung, Element, Template, Kurs oder Termin), mit Objekttyp, Kennzeichen, Titel, Status, Zeitraum sowie typspezifischen Feldern wie Kalender, Absenzen, Fortschritt oder Fachbereich. Der Fachbereich-Pfad beginnt mit dem Taxonomie-Identifier ("\<Identifier\>:/\<Pfad\>") [:octicons-tag-16:{ title="ab Release 21.0 (OO-9440)" }](https://track.frentix.com/issue/OO-9440){:target="_blank"}. Ist das Modul "Räume" eingeschaltet, folgt nach der Spalte "Durchführungsort" die Spalte "Räume" mit den gebuchten Räumen der Termine im Format "Gebäude-Kennzeichen:Raum-Kennzeichen", mehrere Räume durch Semikolon getrennt. Ist das Modul ausgeschaltet, fehlt die Spalte. Was der Import mit dieser Spalte tut, beschreibt der Abschnitt [Räume von Terminen](#import_rooms).
* **Mitgliedschaft:** eine Zeile pro Mitgliedschaft, mit den Kennzeichen von Produkt, Durchführung und Element ("PROD - Kennzeichen", "IMPL - Kennzeichen", "Kennzeichen"), der Rolle und dem Anmeldenamen. Die Rolle steht als fester Wert, zum Beispiel PARTICIPANT für Teilnehmer:in; alle Werte listet die [Referenz](../Course_Planner_Import_Export_Reference.de.md#enum_reference).
* **Konten:** eine Zeile pro Person, die im Sheet "Mitgliedschaft" vorkommt: Anmeldename, Vorname, Nachname, E-Mail, Organisationszugehörigkeit, Kontoablauf [:octicons-tag-16:{ title="ab Release 20.3.2 (OO-9438)" }](https://track.frentix.com/issue/OO-9438){:target="_blank"}, Erstellungsdatum

Die Sheets "Mitgliedschaft" und "Konten" enthält der Export nur, wenn die exportierende Person die administrativen Benutzer:innen-Attribute sehen darf, zu denen der Anmeldename gehört. Welche Rollen das dürfen, legt die System-Administration fest: `Administration > Module > Datenschutz`, Option "Administrative Benutzer:innen-Attribute", siehe [Datenschutz](../../../manual_admin/administration/Modules_Privacy.de.md#data_privacy). Ein Export ohne diese beiden Sheets lässt sich nicht wieder importieren, denn der Import-Assistent verlangt mindestens vier Sheets.

Zusätzlich enthält jede Export-Datei ein Sheet "Exportinformationen" mit URL, OpenOlat-Version, Exportsprache sowie Datum und Name der exportierenden Person [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9217)" }](https://track.frentix.com/issue/OO-9217){:target="_blank"}.

!!! tip "Tipp"

    Für einen Import empfiehlt es sich, zuerst die bestehende Struktur zu exportieren und diese Datei als Grundlage zu verwenden, statt die Datei von Grund auf neu zu erstellen.

[zum Seitenanfang ^](#import_export)

---

## Import-Assistent {: #import_wizard}

Importieren dürfen nur Personen mit der Rolle "Kursplaner:in" oder "Administrator:in". Nur sie sehen den Eintrag "Importieren" im Mehr-Menü des Course-Planner-Dashboards.

Der Import-Assistent öffnet sich als Dialog "Elemente vom Course Planner importieren oder aktualisieren" und führt in fünf Schritten durch die Kontrolle und Ausführung des Imports [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9191)" }](https://track.frentix.com/issue/OO-9191){:target="_blank"}. Mit dem Import passen Sie viele Produkte, Durchführungen und Mitgliedschaften in einem Durchgang an. Der Import übernimmt die Datei vollständig und in sich stimmig: alle Produkte, Durchführungen, Konten und Mitgliedschaften der Datei zusammen. Einzelne Zeilen, an denen keine weiteren Zeilen hängen, lassen Sie mit der Checkbox "Ignoriert" aus. Den Import führt der Button "Import starten" im letzten Schritt aus. Er wird aktiv, sobald alle Zeilen der Schritte 2 bis 5 fehlerfrei sind. Wie Sie Fehler finden und korrigieren, beschreibt der Abschnitt [Umgang mit Fehlern und Warnungen](#errors_warnings).

### Das Kennzeichen verbindet Datei und System {: #identifier_matching}

Der Import erkennt am Kennzeichen, ob eine Zeile ein bestehendes Objekt aktualisiert oder ein neues anlegt. Findet er genau ein Objekt mit demselben Kennzeichen, vergleicht er die Werte und zeigt die Zeile als "Geändert" oder "Keine Änderungen". Findet er keines, zeigt er die Zeile als "Neu", ausser bei Kursen und Templates. Findet er mehrere, meldet er "Kennzeichen: Wert nicht eindeutig".

Gesucht wird je nach Objekt in einem anderen Bereich:

* **Produkt:** unter allen Produkten, die nicht gelöscht sind
* **Durchführung:** innerhalb des angegebenen Produkts
* **Element:** innerhalb der angegebenen Durchführung
* **Termin:** im ganzen System, über das Kennzeichen des Termins
* **Kurs und Template:** im ganzen System, über das Kennzeichen der Lernressource. Kurse und Templates legt der Import nie an. Findet er keine Lernressource, meldet er "Kennzeichen: \<Wert\> existiert nicht". Ist die Lernressource noch nicht mit dem übergeordneten Element verknüpft, zeigt er die Zeile als "Neu" und verknüpft sie beim Import.

!!! warning "Achtung"

    Ein Kennzeichen lässt sich über den Import nicht umbenennen. Wird in der Excel-Datei das Kennzeichen eines bestehenden Produkts, einer Durchführung, eines Elements oder eines Termins geändert, legt der Import ein zusätzliches Objekt an. Das bestehende Objekt bleibt unverändert. Wer bestehende Einträge aktualisieren will, übernimmt die Kennzeichen aus dem Export unverändert.

### Schritte des Import-Assistenten {: #import_steps}

Bevor der Import etwas anlegt oder ändert, prüfen Sie den Inhalt der Datei Sheet für Sheet. Die Schritte 2 bis 5 zeigen je ein Sheet mit dem Importstatus jeder Zeile: Schritt 2 das Sheet "Produkte", Schritt 3 "Durchführungen", Schritt 4 "Konten" und Schritt 5 "Mitgliedschaft". "Weiter" führt auch bei Fehlern zum nächsten Schritt. Den Button "Import starten" zeigt der Assistent in jedem Schritt unten rechts. Aktiv wird er im letzten Schritt "Mitgliedschaften überprüfen".

Jede Tabelle hat eine Spalte "Ignoriert". Mit dieser Checkbox nehmen Sie eine fehlerfreie Zeile aus dem Import, die allein steht: ein Produkt ohne Durchführungen und Mitgliedschaften, eine Durchführung oder ein Element ohne Mitgliedschaften. Alle anderen Zeilen importiert der Import. Eine Zeile mit Fehler markiert der Assistent automatisch als "Ignoriert": Sie zeigt, was Sie in der Excel-Datei korrigieren, bevor Sie den Import starten. Ebenso passen Sie Zeilen mit Mitgliedschaften in der Datei an und laden sie neu, siehe [Umgang mit Fehlern und Warnungen](#errors_warnings).

### Schritt 1: Datei auswählen {: #step1}

Laden Sie im Feld "Datei auswählen" die Excel-Datei mit den zu importierenden Daten hoch.

Eine Beispieldatei als Muster für den Aufbau laden Sie über den Link "Excel Vorlage" herunter. Er steht beim "Importbeispiel", direkt über dem Feld "Datei auswählen". Sie zeigt ein Produkt mit zwei Durchführungen samt Elementen, Kursen, Templates und Terminen, dazu Mitgliedschaften und Konten. Sheets und Spalten tragen in der Beispieldatei englische Namen. Für den Import spielt das keine Rolle, denn er liest Sheets und Spalten nach ihrer Position.

![Bedingungen an die Excel-Datei und der Link Excel Vorlage unter Importbeispiel](../assets/course_planner_import_excel_v3_de.png){ class="shadow lightbox" title="Schritt Datei auswählen des Import-Assistenten · 2026.12.15" }

!!! info "Wichtig"

    Die Excel-Datei muss folgende Bedingungen erfüllen: Alle Pflichtfelder müssen ausgefüllt sein (ihre Spaltenüberschrift trägt ein Sternchen \*), Kennzeichen müssen im gesamten System eindeutig sein, und Organisationen, Elementtypen und Fachbereiche müssen bereits im System vorhanden sein. Nur bestimmte Attribute lassen sich aktualisieren, alle anderen ignoriert der Import. Welche das sind, zeigt die Spalte "Aktualisierbar" in der [Referenz](../Course_Planner_Import_Export_Reference.de.md#attribute_rules).

    Ausserdem braucht die Datei mindestens vier Sheets, in der Reihenfolge des Exports: das erste für Produkte, das zweite für Durchführungen, das dritte für Mitgliedschaften und das vierte für Konten. Der Import liest die Sheets nach dieser Reihenfolge, nicht nach ihrem Namen. Hat die Datei weniger als vier Sheets, meldet der Assistent: "Die Excel-Datei scheint nicht den Anforderungen für den Import eines Produkts zu entsprechen."

    Ob das Sheet "Durchführungen" die Spalte "Räume" enthält, hängt vom Modul "Räume" ab. Ist es eingeschaltet, schreibt der Export die Spalte direkt nach der Spalte "Durchführungsort", und der Import erwartet sie dort. Ist es ausgeschaltet, fehlt die Spalte im Export, und der Import erwartet sie nicht. Ein aktueller Export zeigt Ihnen also, welchen Aufbau Ihre Instanz verlangt. Eine ältere Datei kann dagegen aus der Zeit stammen, bevor das Modul ein- oder ausgeschaltet wurde.

    Die Beispieldatei enthält die Spalte immer, dort heisst sie "Rooms". Fehlt die Spalte "Räume" in Ihrem Export, löschen Sie in der Beispieldatei die ganze Spalte "Rooms", bevor Sie die Datei ausfüllen. Die Zellen nur zu leeren genügt nicht. Stimmt der Aufbau nicht, verschieben sich alle folgenden Spalten um eine Stelle. Der Assistent meldet dann im Schritt "Durchführungen überprüfen" Fehler in Spalten, die Sie nicht geändert haben, zum Beispiel "ELEM Typ - Kennzeichen: Wert erforderlich".

### Schritt 2: Produkte überprüfen {: #step2}

Die Tabelle zeigt alle Produkte aus der Excel-Datei mit ihrem Importstatus: "Keine Änderungen", "Geändert" oder "Neu". Über vordefinierte Filter neben "Alle" lässt sich die Liste einschränken: nach Importstatus ("Geändert", "Neu"), auf ignorierte Zeilen ("Ignoriert") oder nach den Meldungen einer Zeile ("Mit Fehlern", "Mit Warnungen", "Mit Änderungen").

Eine Zeile mit Fehler hebt der Assistent farblich hervor und setzt ihre Checkbox "Ignoriert" automatisch. Sobald Sie die Datei korrigiert haben, lässt sich der Import starten, siehe [Umgang mit Fehlern und Warnungen](#errors_warnings).

![Meldung zu 1 Produkt mit Fehler, darunter die Spalte Ignoriert: Checkbox gesetzt und gesperrt beim Produkt mit Fehler, leer beim fehlerfreien neuen Produkt, keine beim Status Keine Änderungen](../assets/course_planner_import_products_v3_de.png){ class="shadow lightbox" title="Schritt Produkte überprüfen des Import-Assistenten · 2026.12.15" }

In der Spalte "Ignoriert" hat jede Zeile mit dem Importstatus "Neu" oder "Geändert" eine Checkbox. Bei einer Zeile mit Fehler ist sie bereits gesetzt und gesperrt. Bei einer fehlerfreien Zeile ist sie leer, und Sie können sie setzen.

Direkt im Assistenten ignorieren Sie ein Produkt, das allein in der Datei steht, ohne Durchführungen und Mitgliedschaften. Ein Produkt mit Durchführungen oder Mitgliedschaften nehmen Sie in der Excel-Datei aus dem Import: Löschen Sie seine Zeile mit allem, was dazugehört, und laden Sie die Datei neu, siehe [Umgang mit Fehlern und Warnungen](#errors_warnings).

### Schritt 3: Durchführungen überprüfen {: #step3}

Analog zu Schritt 2, hier für die Durchführungsstruktur (Durchführungen, Elemente, Templates, Kurse, Termine).

![Meldung, dass 3 Elemente fehlerhafte Daten enthalten, die Zeilen mit Fehlersymbol automatisch als Ignoriert markiert](../assets/course_planner_import_implementations_v3_de.png){ class="shadow lightbox" title="Schritt Durchführungen überprüfen des Import-Assistenten · 2026.12.15" }

Ein zusätzlicher Filter "Objekttyp" erlaubt das Einschränken nach Art des Objekts [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9210)" }](https://track.frentix.com/issue/OO-9210){:target="_blank"}.

In diesem Schritt hängen die Zeilen voneinander ab: Ein Element gehört zu einer Durchführung oder zu einem anderen Element, ein Kurs, ein Template oder ein Termin zu einem Element. Setzen Sie die Checkbox "Ignoriert" zum Beispiel bei einer Durchführung, setzt der Assistent sie auch bei allen Zeilen darunter und sperrt sie dort. Der Import lässt dann die Durchführung samt ihren Elementen, Kursen, Templates und Terminen aus. Ebenso gelten alle Zeilen unter einer Zeile mit Fehler als ignoriert.

Direkt im Assistenten ignorieren Sie Durchführungen und Elemente ohne Mitgliedschaften in der Datei. Ein Element samt seinen Teilnehmenden nehmen Sie in der Excel-Datei aus dem Import: Löschen Sie seine Zeilen im Sheet "Durchführungen" und die Mitgliedschaften dazu im Sheet "Mitgliedschaft", und laden Sie die Datei neu.

Ist das Modul "Termine und Absenzen" in der System-Administration ausgeschaltet, markiert der Assistent Termine automatisch als "Ignoriert", und der Import lässt sie aus. Das Modul finden Systemadministrator:innen unter: `Administration > Module > Termine und Absenzen`, siehe [Modul Termine und Absenzen](../../../manual_admin/administration/Modules_Events_and_Absences.de.md#module_events_and_absences).

!!! info "Wichtig"

    Ist ein Kurs mit dem Verwendungszweck "Eigenständig" konfiguriert, zeigt der Assistent Administrator:innen ausnahmsweise nur eine Warnung statt eines Fehlers. So lassen sich auch ältere Kurse importieren, die noch nicht auf den Course Planner umgestellt sind. Für alle anderen Personen ist es ein Fehler. Verwenden Sie deshalb am besten Kurse mit dem Verwendungszweck "Verwendung im Course Planner" [:octicons-tag-16:{ title="ab Release 20.3.1 (OO-9424)" }](https://track.frentix.com/issue/OO-9424){:target="_blank"}. Wo der Verwendungszweck eines Kurses steht, beschreibt [Kurs erstellen](../../learningresources/Creating_Course.de.md#purpose).

### Schritt 4: Benutzer:innen überprüfen {: #step4}

Die Tabelle zeigt die Konten aus dem Sheet "Konten" mit Anmeldename, Vor- und Nachname, E-Mail, ORG - Kennzeichen und Kontoablauf. Der Import legt neue Konten an und verwendet bestehende Konten mit ihren Angaben im System. Die Filter beschränken sich deshalb auf "Alle", "Neu", "Ignoriert", "Mit Fehlern" und "Mit Warnungen". Weichen bei einem bestehenden Konto Vor- und Nachname, Organisationszugehörigkeit oder Kontoablauf in der Datei ab, zeigt der Import eine Warnung und behält die Angaben aus dem System.

![Spalten von Anmeldename bis Kontoablauf und ein bestehendes Konto mit Importstatus Keine Änderungen und einer Warnung beim Kontoablauf](../assets/course_planner_import_users_v3_de.png){ class="shadow lightbox" title="Schritt Benutzer:innen überprüfen des Import-Assistenten · 2026.12.15" }

Jedes Konto braucht mindestens eine Mitgliedschaft im Sheet "Mitgliedschaft", sonst zeigt der Anmeldename einen Fehler. Weil jedes Konto Mitgliedschaften hat, nehmen Sie ein Konto in der Excel-Datei aus dem Import, zusammen mit seinen Mitgliedschaften. Wie die beiden Sheets zusammenhängen, beschreibt der Abschnitt [Konten und Mitgliedschaften](#accounts_memberships).

!!! info "Wichtig"

    Ist in der System-Administration unter `Administration > Core-Konfiguration > E-Mail` die Option "Obligatorisch" ausgeschaltet, kann das Feld E-Mail leer bleiben, siehe [E-Mail Einstellungen](../../../manual_admin/administration/E-Mail_Settings.de.md#email_address).

### Schritt 5: Mitgliedschaften überprüfen {: #step5}

Die Tabelle zeigt die Mitgliedschaften aus dem Sheet "Mitgliedschaft" mit den Kennzeichen von Produkt, Durchführung und Element, der Rolle und dem Anmeldenamen. Der Import fügt neue Mitgliedschaften zu den bestehenden hinzu: Wer im System schon Mitglied ist, bleibt es, auch ohne Zeile in der Datei. Die Filter beschränken sich auf "Alle", "Neu", "Ignoriert" und "Mit Fehlern", und eine Spalte mit dem Fehlersymbol zählt je Zeile die Fehler.

Eine Mitgliedschaft zeigt einen Fehler, wenn ihr Produkt, ihre Durchführung, ihr Element oder ihr Konto in der Datei fehlt, einen Fehler enthält oder ignoriert ist, siehe [Umgang mit Fehlern und Warnungen](#errors_warnings).

![Meldung, dass 3 Mitgliedschaften fehlerhafte Daten enthalten, und der inaktive Button Import starten](../assets/course_planner_import_memberships_v3_de.png){ class="shadow lightbox" title="Schritt Mitgliedschaften überprüfen des Import-Assistenten · 2026.12.15" }

Mit "Import starten" legt der Import die neuen Objekte an und übernimmt die Änderungen aller Schritte. Der Button wird aktiv, sobald alle Zeilen der Schritte 2 bis 5 fehlerfrei sind.

### Konten und Mitgliedschaften [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9224)" }](https://track.frentix.com/issue/OO-9224){:target="_blank"} {: #accounts_memberships}

Wer mit dem Import Personen in Durchführungen einschreibt, füllt zwei Sheets, die zusammengehören: Das Sheet "Konten" sagt, wer die Person ist, das Sheet "Mitgliedschaft" sagt, wo sie in welcher Rolle mitmacht. Ein Konto ist der Zugang einer Person zu OpenOlat, mit Anmeldename, Profilangaben und Organisationszugehörigkeit. Eine Mitgliedschaft verbindet ein Konto mit einer Rolle in einer Durchführung oder in einem ihrer Elemente.

Ein Beispiel: Anna Muster soll an zwei Durchführungen teilnehmen. Im Sheet "Konten" steht sie in einer einzigen Zeile, mit ihrem Anmeldenamen "amuster". Im Sheet "Mitgliedschaft" steht sie in zwei Zeilen, eine pro Durchführung, beide mit dem Anmeldenamen "amuster" und der Rolle "PARTICIPANT" (Teilnehmer:in).

| | Sheet "Konten" | Sheet "Mitgliedschaft" |
|---|---|---|
| Eine Zeile beschreibt | ein Konto | eine Person in einer Rolle in einer Durchführung oder einem Element |
| Zeilen pro Person | genau eine | eine pro Durchführung oder Element und Rolle |
| Schritt im Import-Assistenten | Schritt 4 "Benutzer:innen überprüfen" | Schritt 5 "Mitgliedschaften überprüfen" |
| Importstatus "Neu" | Der Anmeldename existiert im System noch nicht. Der Import legt das Konto an. | Die Person hat diese Rolle im Element noch nicht. Der Import fügt sie als Mitglied hinzu. |
| Importstatus "Keine Änderungen" | Das Konto existiert. Der Import verwendet es, ändert es aber nicht. | Die Person hat diese Rolle im Element bereits. |

Die beiden Sheets sind über den Anmeldenamen verbunden. Jeder Anmeldename im Sheet "Mitgliedschaft" muss im Sheet "Konten" stehen, und jedes Konto im Sheet "Konten" braucht mindestens eine Mitgliedschaft. Fehlt die Gegenseite, meldet der Import beim Anmeldenamen einen Fehler. Soll eine Person nicht importiert werden, entfernen Sie ihre Zeilen aus beiden Sheets, siehe [Umgang mit Fehlern und Warnungen](#errors_warnings).

### Räume von Terminen [:octicons-tag-16:{ title="ab Release 21.0.1 (OO-9303)" }](https://track.frentix.com/issue/OO-9303){:target="_blank"} {: #import_rooms}

Planen Sie viele Termine auf einmal, buchen Sie deren Räume im selben Durchgang mit dem Import. Dazu tragen Sie im Sheet "Durchführungen" bei jedem Termin (Objekttyp EVENT) die Kennzeichen der Räume ein, die er belegen soll. Die entsprechende Spalte dafür gibt es nur, wenn das Modul "Räume" eingeschaltet ist, siehe [Schritt 1](#step1). Der Import liest die Kennzeichen nur in den Zeilen der Termine. In den Zeilen von Durchführungen, Elementen, Templates und Kursen ist die Spalte im Export leer.

Einen Raum geben Sie mit dem Kennzeichen seines Gebäudes und seinem eigenen Kennzeichen an, getrennt durch einen Doppelpunkt, zum Beispiel "BG_1:AULA". Mehrere Räume trennt ein Semikolon: "BG_1:AULA;BG_1:H101". Leerzeichen vor und nach einem Kennzeichen entfernt der Import, "BG_1 : AULA" gilt wie "BG_1:AULA". Die Kennzeichen bereits gebuchter Räume stehen im Export. Alle übrigen finden Sie im Course Planner im Bereich [Räume](../Course_Planner_Rooms.de.md#rooms): Die Liste zeigt Kennzeichen und Status jedes Raums, das Symbol "Details" in der Zeile eines Raums zusätzlich das Kennzeichen seines Gebäudes. Beide Kennzeichen vergeben Systemadministrator:innen in der System-Administration im [Modul Räume](../../../manual_admin/administration/Modules_Rooms.de.md#rooms) unter: `Administration > Module > Räume`.

!!! warning "Achtung"

    Der Import ersetzt die Raumbuchungen eines Termins, er ergänzt sie nicht. Er bucht die Räume, die in der Zelle stehen, und entfernt jede bestehende Buchung, deren Raum in der Zelle fehlt. Eine leere Zelle "Räume" bei einem bestehenden Termin entfernt deshalb alle Raumbuchungen dieses Termins. Der Import-Assistent zeigt eine solche Zeile im Schritt "Durchführungen überprüfen" als "Geändert" an.

Ist ein Kennzeichen in OpenOlat unbekannt, meldet der Import bei einem neuen Termin den Fehler "Räume: \<Wert\> existiert nicht". Bei einem bestehenden Termin zeigt er dieselbe Meldung als Warnung mit dem Zusatz "Änderung wird nicht übernommen": Der Termin behält seine bisherigen Raumbuchungen, die übrigen Änderungen der Zeile übernimmt der Import. Weicht ein Eintrag vom Format ab, zum Beispiel "AULA" statt "BG_1:AULA", meldet er den Fehler "Räume: Ungültiges Format".

Der Import bucht nur Räume neu, die Sie auch in der Oberfläche für einen Termin auswählen können. Steht in der Zelle ein inaktiver Raum, meldet der Import den Fehler "Räume: Raum inaktiv". Ein Gebäude lässt sich über seine [Organisationseinschränkung](../../../manual_admin/administration/Modules_Rooms.de.md#building_org_restriction) auf bestimmte Organisationen beschränken. Liegt ein Raum in einem Gebäude, das anderen Organisationen vorbehalten ist, meldet der Import den Fehler "Räume: Unzureichende Berechtigungen". Alle Fehler zu Räumen sperren den Import, bis Sie die Zelle korrigiert haben, siehe [Umgang mit Fehlern und Warnungen](#errors_warnings). Die Warnung bei einem bestehenden Termin lässt den Import zu.

Die Prüfung auf inaktive Räume und Organisationen gilt für neue Buchungen. Räume, die der Termin schon gebucht hat und die weiter in der Zelle stehen, bleiben gebucht, auch wenn sie inzwischen inaktiv sind oder ihr Gebäude anderen Organisationen vorbehalten ist. Der Import bucht einen Raum auch dann, wenn er zur Zeit des Termins schon belegt ist. Doppelbuchungen zeigt der Bereich "Räume" nach dem Import unter "Raumplanung" als [Warnungen](../Course_Planner_Rooms.de.md#warnings) an.

### Umgang mit Fehlern und Warnungen {: #errors_warnings}

Jede fehlerhafte Zelle zeigt der Assistent direkt in der Tabelle mit Spaltenname und Grund an, zum Beispiel "Kennzeichen: Wert erforderlich" oder "ORG - Kennzeichen: \<Wert\> existiert nicht". Eine Zeile mit Fehler hebt er farblich hervor und setzt ihre Checkbox "Ignoriert" automatisch. Der Import übernimmt die Datei als Ganzes: Der Button "Import starten" wird aktiv, sobald die Zeilen aller Schritte fehlerfrei sind. So legt der Import jedes Produkt zusammen mit seinen Durchführungen aus der Datei an und jede Durchführung zusammen mit ihren Mitgliedschaften.

Über der Tabelle nennt eine Meldung, wie viele Zeilen des Schritts betroffen sind, zum Beispiel "Der Import konnte nicht abgeschlossen werden: 3 Produkte enthalten fehlerhafte Daten." Diese Meldung zeigt der Assistent während der Prüfung, bevor der Import etwas anlegt. Die Zeilen selbst zeigt der Filter "Mit Fehlern". Die Spalte mit den Symbolen für Fehler, Warnungen und Änderungen zählt diese je Zeile, zum Beispiel "1/0/0". Ein Klick auf die Zahlen listet die Meldungen der Zeile auf, ein Klick auf eine markierte Zelle zeigt deren Meldung.

Warnungen lassen den Import zu und weisen auf mögliche Probleme hin, zum Beispiel wenn ein Wert zu lang ist und deshalb gekürzt wird, oder wenn sich ein Element seit dem letzten Export bereits geändert hat.

Mit der Checkbox "Ignoriert" nehmen Sie fehlerfreie Zeilen, an denen keine weiteren Zeilen hängen, direkt im Assistenten aus dem Import. Hängen Durchführungen oder Mitgliedschaften an einer Zeile, nehmen Sie die Zeile samt diesen Zeilen in der Excel-Datei heraus und laden die Datei neu. Den Zusammenhang zeigt der Schritt "Mitgliedschaften überprüfen": Er meldet bei jeder Mitgliedschaft eines ignorierten Produkts, einer ignorierten Durchführung, eines ignorierten Elements oder eines ignorierten Kontos einen Fehler, zum Beispiel "Anmeldename: Wurde in "Konten" ignoriert".

So korrigieren Sie die Fehler einer Datei:

1. Gehen Sie mit "Weiter" durch die Schritte 2 bis 5, und notieren Sie in jedem Schritt über den Filter "Mit Fehlern" die Zeilen mit Fehlern.
2. Korrigieren Sie in der Excel-Datei die fehlerhaften Werte, oder entfernen Sie Zeilen, die Sie aus dem Import nehmen wollen, samt ihren Mitgliedschaften.
3. Klicken Sie auf "Zurück", bis der Schritt "Datei auswählen" offen ist, wählen Sie die korrigierte Datei aus und klicken Sie auf "Weiter". Der Assistent prüft die neue Datei von vorn.

Ebenso können Sie den Assistenten mit "Abbrechen" schliessen und den Import mit der korrigierten Datei neu starten. Der Course Planner behält dabei seinen bisherigen Stand.

Die vollständige Liste aller Fehler- und Warnungscodes finden Sie in der [Import/Export: Referenz](../Course_Planner_Import_Export_Reference.de.md#errors_warnings_reference).

[zum Seitenanfang ^](#import_export)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Import/Export: Referenz >](../Course_Planner_Import_Export_Reference.de.md)<br>
[Modul Datenschutz (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Privacy.de.md)<br>
[Modul Räume (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Rooms.de.md)<br>
[Course Planner: Räume >](../Course_Planner_Rooms.de.md)<br>
[Modul Termine und Absenzen (Administrationshandbuch) >](../../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Kurs erstellen >](../../learningresources/Creating_Course.de.md)<br>
[E-Mail Einstellungen (Administrationshandbuch) >](../../../manual_admin/administration/E-Mail_Settings.de.md)

**Weiterführend**<br>
[Module: Übersicht (Administrationshandbuch) >](../../../manual_admin/administration/Modules/index.de.md)<br>
[Course Planner: Übersicht >](../Course_Planner/index.de.md)<br>
[Course Planner: Produkte >](../Course_Planner_Products.de.md)<br>
[Course Planner: Durchführungen >](../Course_Planner_Implementations/index.de.md)<br>
[Importvorlagen >](../../basic_concepts/Import_Templates.de.md)

[zum Seitenanfang ^](#import_export)
