# Themenbörse einrichten {: #topic_broker_setup}

Bevor die Teilnehmer:innen wählen, legen Sie als Kursbesitzer:in im Kurseditor fest, wann und wie viele Themen die Teilnehmer:innen wählen, welche eigenen Felder ein Thema beschreiben und welche Themen zur Wahl stehen. Die Tabs "Konfiguration", "Benutzerdefinierte Felder" und "Themen" finden Sie unter:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse"`


## Tab "Konfiguration" {: #topic_broker_setup_tab_config}

Im Tab "Konfiguration" legen Sie fest, wann und wie viele Themen die Teilnehmer:innen wählen, wie OpenOlat sie danach einschreibt und wer neben den Kursbesitzer:innen Themen und Teilnehmer:innen bearbeiten darf. Das Formular ist in die Bereiche "Themenauswahl", "Einschreibung" und "Berechtigungen" gegliedert.

![Tab Konfiguration der Themenbörse mit den Bereichen Themenauswahl, Einschreibung und Berechtigungen, damit Sie Wahl, Einschreibung und Rechte an einem Ort festlegen](../assets/course_element_topic_broker_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Kursbaustein Themenbörse, Tab Konfiguration · 2026.12.16" }


### Themenauswahl {: #topic_broker_config_topic_selection}

Im Bereich "Themenauswahl" legen Sie fest, wann und wie viele Themen die Teilnehmer:innen wählen.

#### Relatives Datum {: #topic_broker_relative_dates}

Der Schalter erscheint nur, wenn der Kurs einen Durchführungszeitraum mit Beginn hat. Eingeschaltet legen Sie den Beginn des Auswahlzeitraums relativ zu "Kurs Beginn" fest und geben im Feld "Dauer des Auswahlzeitraumes" an, wie viele Tage er dauert.

#### Auswahlzeitraum {: #topic_broker_selection_period}

Der Auswahlzeitraum ist das Zeitfenster, innerhalb dessen die Teilnehmer:innen ihre Themenwünsche abgeben müssen. Nach Ende des Auswahlzeitraums folgt die Einschreibung, automatisch oder manuell, je nach Einstellung im Feld "Einschreibung nach Ablauf der Frist auslösen".

!!! info "Wichtig"

    Kursbesitzer:innen können den Auswahlzeitraum auch dann noch ändern, wenn OpenOlat die Teilnehmer:innen bereits eingeschrieben hat. In diesem Fall ändert sich der Status wieder auf "Auswahl im Gange". Bestehende Einschreibungen bleiben unverändert, die Teilnehmer:innen können sie jedoch wieder anpassen.

#### Auswahl/Prioritäten pro Teilnehmer:in {: #topic_broker_selections_per_participant}

Die Teilnehmer:innen ordnen die gewählten Themen nach ihren Prioritäten. In diesem Feld geben Sie an, wie viele Themen dabei höchstens zählen. Weitere Themen in der Liste einer Person tragen den Status "Überzählig". In die Einschreibung gehen die Themen bis zu dieser Anzahl ein.<br>
"Auswahlzeitraum" und "Auswahl/Prioritäten pro Teilnehmer:in" sind Pflichtfelder.

### Einschreibung {: #topic_broker_config_enrollment}

Im Bereich "Einschreibung" legen Sie fest, für wie viele Themen OpenOlat jede Person einschreibt und wie die Einschreibung ausgelöst wird.

#### Einschreibungen pro Teilnehmer:in {: #topic_broker_enrollments_per_participant}

Hier legen Sie fest, für wie viele Themen eine Teilnehmerin oder ein Teilnehmer letztendlich eingeschrieben wird, unabhängig von der Anzahl der Prioritäten. Diese Angabe ist verbindlich.

#### Teilnehmer:innen können {: #topic_broker_participants_can}

- **Ihre Anzahl der Einschreibungen reduzieren**: Teilnehmende können die Zahl aus "Einschreibungen pro Teilnehmer:in" während des Auswahlzeitraums für sich selbst verkleinern, z.B. wenn sie gar nicht mehrere Themen bearbeiten möchten.
- **Ihre Einschreibungen zurückziehen**: Teilnehmende können sich nach der Einschreibung wieder aus einem Thema austragen.

#### Rückzugfrist für Einschreibung {: #topic_broker_withdraw_deadline}

Das Feld erscheint, wenn "Ihre Einschreibungen zurückziehen" angehakt ist. Hier tragen Sie das Datum ein, bis zu dem Teilnehmende eine Einschreibung zurückziehen können. Mit eingeschaltetem "Relatives Datum" geben Sie stattdessen an, wie viele Tage nach dem Auswahlzeitraum das Zurückziehen möglich bleibt.

#### Einschreibemethode {: #topic_broker_enrollment_method}

Verfügbar ist die Methode ["Faire Auswahl"](index.de.md#topic_broker_algorithm).

#### Kriterien {: #topic_broker_criteria}

Finden Themen zu festen Zeiten statt, etwa als Präsenzveranstaltung, soll eine Person nur Themen erhalten, die sie alle besuchen kann. Dafür setzen Sie das Häkchen bei "Die Durchführungszeiträume für die Themen dürfen sich nicht überschneiden.". Bei der Einschreibung vergleicht OpenOlat dann bei Themen "Mit Zeitraum" ganze Tage vom Beginn bis zum Ende und bei Themen "Mit Einzelterminen" jeden Termin mit seiner Uhrzeit. Themen "Mit Zeitraum" mit der Option "Jederzeit" passen zu jedem anderen Thema. Wie Sie Zeitraum und Termine eines Themas festlegen, steht unter [Durchführung eines Themas](#topic_broker_execution).<br>
Überschneiden sich Themen, die eine Person gewählt hat, zeigt OpenOlat ihr in der Liste "Meine Themen" den Hinweis "Die Durchführungszeiträume von n Themen überschneiden sich. Bei der Einschreibung wird maximal eines der Themen berücksichtigt."

#### Einschreibung nach Ablauf der Frist auslösen {: #topic_broker_trigger_enrollment}

Nach Ablauf des Auswahlzeitraums gibt es zwei Möglichkeiten, die Verteilung der Teilnehmenden auszulösen: "Manuell" durch die Kursbesitzer:innen (siehe [Manuelle Einschreibung](Topic_Broker_Coaching.de.md#topic_broker_assignment_manually)) oder "Automatisch" durch OpenOlat nach Ende des Auswahlzeitraums.<br>
Wählen Sie "Automatisch", erscheint das Feld "Optimierungsstrategie". Dort legen Sie fest, nach welchem Prinzip OpenOlat die Teilnehmenden automatisch verteilt:<br>
**Maximale Anzahl Einschreibungen**: Hohe Einschreibequote bei minimaler Warteliste<br>
**Maximale Prioritätsberücksichtigung**: Hoher Grad an Erfüllung der Prioritäten der Teilnehmer:innen<br>
**Maximale Themenanzahl**: Hohe Themenquote durch ausreichende Teilnehmerzahl


### Berechtigungen {: #topic_broker_config_rights}

Bei Bedarf können neben den Kursbesitzer:innen auch Betreuer:innen das Recht erhalten, Themen und/oder Teilnehmende zu bearbeiten.

#### Thema bearbeiten {: #topic_broker_edit_topic}

Standardmässig ist das Recht zum Bearbeiten der Themen den Kursbesitzer:innen vorbehalten. Mit dem Häkchen bei "Betreuer:innen" erhalten auch die Betreuer:innen dieses Recht.<br>
Mit dem Schalter "Erweiterte Konfiguration anzeigen" am rechten Rand vergeben Sie das Recht gezielt an Rollen, einzelne Personen oder Gruppen, auf Wunsch mit Beginn und Ende.

#### Teilnehmer:innen bearbeiten {: #topic_broker_edit_participants}

Standardmässig dürfen nur Kursbesitzer:innen die Themenauswahl der Teilnehmer:innen bearbeiten und damit übersteuern. Mit dem Häkchen bei "Betreuer:innen" erhalten auch die Betreuer:innen dieses Recht. Betreuer:innen ohne dieses Recht können die Wahl und die Prioritäten einer Person nur ansehen: Das Plussymbol vor einem Namen öffnet die Detailansicht dieser Person, unter: `Kurs > Kursbaustein "Themenbörse" > Segment "Teilnehmer:innen"`.<br>
Mit dem Schalter "Erweiterte Konfiguration anzeigen" am rechten Rand vergeben Sie auch dieses Recht gezielt an Rollen, einzelne Personen oder Gruppen, auf Wunsch mit Beginn und Ende.

!!! info "Wichtig"

    Übersteuern Sie eine Themenauswahl nur in Ausnahmefällen. Der [Algorithmus für die Themenzuordnung](index.de.md#topic_broker_algorithm) verteilt die Themen neutral und fair nach den Prioritäten aller Teilnehmer:innen. Eine Änderung von Hand entscheidet für eine einzelne Person an diesem Verfahren vorbei.

[Zum Seitenanfang ^](#topic_broker_setup)


## Tab "Benutzerdefinierte Felder" {: #topic_broker_setup_tab_custom_fields}

Brauchen die Teilnehmer:innen für ihre Wahl weitere Angaben zu jedem Thema, etwa ECTS-Punkte oder ein Merkblatt, erstellen Sie dafür im Tab "Benutzerdefinierte Felder" Zusatzfelder. Jedes Zusatzfeld erscheint in jedem Thema. Über die drei Punkte am Ende einer Zeile bearbeiten oder löschen Sie ein Feld jederzeit.

![Zusatzfelder im Überblick: Eingabetyp und Anzeige in Tabelle je Feld, über die drei Punkte bearbeiten oder löschen](../assets/course_element_topic_broker_custom_fields_v2_de.png){ class="shadow lightbox" title="Tab Benutzerdefinierte Felder im Kurseditor · 2026.12.23" }

Mit "Benutzerdefiniertes Feld hinzufügen" öffnet sich ein Dialog mit diesen Feldern:

![Dialog mit dem Namen Merkblatt, dem Eingabetyp Datei und eingeschaltetem Schalter Anzeige in Tabelle, damit Sie sehen, welche drei Angaben ein Zusatzfeld braucht](../assets/course_element_topic_broker_custom_field_add_v2_de.png){ class="shadow lightbox" title="Dialog Benutzerdefiniertes Feld hinzufügen · 2026.12.16" }

### Name {: #topic_broker_custom_field_name}

Der hier eingegebene Name erscheint als zusätzliches Feld im Dialog "Thema hinzufügen".

### Eingabetyp {: #topic_broker_custom_field_input_type}

- **Text**: Beim Erfassen kann zu jedem Thema eine Angabe in Textform eingegeben werden. Beim [Import](#topic_broker_import_topics) erhält jedes Textfeld eine eigene Spalte.
- **Datei**: Beim Erfassen kann zu jedem Thema eine Datei hochgeladen werden, z.B. eine PDF-Datei mit Informationen zum Thema. Beim [Import](#topic_broker_import_topics) erhält jedes Dateifeld einen eigenen Ordner in der Vorlage "files_import_template.zip".

### Anzeige in Tabelle {: #topic_broker_custom_field_display_in_table}

Ist der Schalter eingeschaltet, erscheint dieses Feld standardmässig als Spalte in der Tabelle im Tab "Themen".


[Zum Seitenanfang ^](#topic_broker_setup)


## Tab "Themen" (Erfassen von Themen) {: #topic_broker_setup_tab_topic}

Die wählbaren Themen fügen Kursbesitzer:innen im Kurseditor im Tab "Themen" hinzu und beschreiben sie dort mit "Thema hinzufügen". In der Kursansicht erfassen Sie Themen im Segment "Themen" des Kursbausteins. Dort fügen auch Betreuer:innen mit dem Recht ["Thema bearbeiten"](#topic_broker_edit_topic) Themen hinzu.

Die Liste der Themen zeigt je Thema unter anderem "Kennzeichen", "Titel", "Min." und "Max.". Wann ein Thema stattfindet, zeigen die Spalten "Beginn/Erster Termin", "Ende/Letzter Termin", "Durchführung" mit "Jederzeit", "Zeitraum" oder "Einzeltermine" und "Anzahl Termine" (Kalender-Symbol im Spaltenkopf).

![Auf einen Blick sehen, wann jedes Thema stattfindet und wie viele Plätze es hat; Thema hinzufügen legt weitere an](../assets/course_element_topic_broker_topics_v2_de.png){ class="shadow lightbox" title="Tab Themen im Kurseditor · 2026.12.23" }

Mit Klick auf das "+" vor einem Thema öffnen Sie seine Detailansicht. Wann es stattfindet, steht dort je nach [Typ der Durchführung](#topic_broker_execution_type):

- **Mit Einzelterminen**: in der Zeile "Durchführung" die Anzahl Einzeltermine mit dem ersten und dem letzten Termin, darunter in der Tabelle "Termine" jeder Termin mit "Datum", "Zeit" und, falls erfasst, "Ort" und "Beschreibung".
- **Mit Zeitraum**: in der Zeile "Durchführungszeitraum", bei "Termine innerhalb des Datumsbereichs" zusätzlich mit der Anzahl Termine.

![Auf einen Blick prüfen, an welchen Tagen, zu welcher Zeit und wo ein Thema mit Einzelterminen stattfindet](../assets/course_element_topic_broker_topic_details_v1_de.png){ class="shadow lightbox" title="Detailansicht eines Themas im Tab Themen, Kurseditor · 2026.12.24" }

Zeitraum und Termine eines Themas trägt OpenOlat in den persönlichen Kalender der Teilnehmer:innen ein, die das Thema priorisiert haben oder dafür eingeschrieben sind. Ändern Sie Titel, Durchführung oder Termine eines Themas oder löschen Sie es, führt OpenOlat diese Einträge nach, siehe [Themen im persönlichen Kalender](Topic_Broker_Participants.de.md#topic_broker_participant_calendar).

Der Dialog "Thema hinzufügen" führt die Felder in dieser Reihenfolge:

- **Standard-Felder**: "Titel", "Kennzeichen" (eindeutige Kurzbezeichnung, etwa "SEM01"), "Teaser-Bild", der Schalter "Mit Teaser-Video" mit dem Feld "Teaser-Video", "Beschreibung" und "Anzahl Teilnehmer:innen" mit "Min." und "Max.". Hochladen lassen sich ein Teaser-Bild bis 2 MB und ein Teaser-Video bis 100 MB.
- **Durchführung**: wann das Thema stattfindet, mit Zeitraum oder Einzelterminen, siehe [Durchführung eines Themas](#topic_broker_execution).
- **Einschränkungen**: Mit der "Gruppeneinschränkung" sehen nur die Mitglieder der gewählten Gruppen das Thema.
- **Benutzerdefinierte Felder**: die Zusatzfelder aus dem gleichnamigen Tab, je Dateifeld eine Datei bis 10 MB.

Im folgenden Beispiel erhält die Liste ein viertes Thema: eine Literaturarbeit ohne feste Termine, mit dem Durchführungszeitraum "Jederzeit". Unter "Benutzerdefinierte Felder" steht das Feld "ECTS-Punkte" aus dem gleichnamigen Tab.

![Ein neues Thema in einem einzigen Dialog beschreiben, vom Titel über die Durchführung bis zum Zusatzfeld ECTS-Punkte](../assets/course_element_topic_broker_add_topic_v4_de.png){ class="shadow lightbox" title="Dialog Thema hinzufügen · 2026.12.24" }

[Zum Seitenanfang ^](#topic_broker_setup)


## Durchführung eines Themas [:octicons-tag-16:{ title="ab Release 21.2 (OO-9550)" }](https://track.frentix.com/issue/OO-9550){:target="_blank"} {: #topic_broker_execution}

Findet ein Thema zu festen Zeiten statt, etwa ein Seminar an mehreren Nachmittagen oder eine Blockwoche, erfassen Sie das im Bereich "Durchführung" des Themas. Die Teilnehmer:innen sehen die Angaben bei der Wahl und wissen so, an welchen Tagen sie anwesend sein müssen. Ist im Tab "Konfiguration" das [Kriterium](#topic_broker_criteria) gegen Überschneidungen gesetzt, teilt OpenOlat einer Person nur Themen zu, die zeitlich zueinander passen. Sonst dienen alle Angaben der Information der Teilnehmer:innen.

Den Bereich "Durchführung" finden Sie im Dialog "Thema hinzufügen" und im Dialog "Thema bearbeiten". Den Dialog "Thema bearbeiten" öffnen Sie in der Liste der Themen: Klicken Sie am Ende der Zeile auf das Menü mit drei Punkten und dann auf "Bearbeiten".<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen" > Button "Thema hinzufügen"`<br>
In der Kursansicht erfassen Kursbesitzer:innen und Betreuer:innen mit dem Recht "Thema bearbeiten" Themen unter: `Kurs > Kursbaustein "Themenbörse" > Segment "Themen"`.

## Typ der Durchführung {: #topic_broker_execution_type}

Unter "Typ" wählen Sie eine von zwei Karten:

- **Mit Zeitraum**: "Die Einschreibung gilt für den Zeitraum vom Beginn bis zum Ende. Wenn kein Zeitraum festgelegt ist, wird dieser nicht berücksichtigt." Unter "Durchführungszeitraum" wählen Sie "Jederzeit", "Beginn- und Enddatum" oder "Eintägig". Bei "Beginn- und Enddatum" erfassen Sie im Feld "Datumsbereich" den ersten und den letzten Tag, bei "Eintägig" im Feld "Datum" den Tag. Für die Prüfung auf Überschneidung zählen ganze Tage, vom Beginn um 00:00 Uhr bis zum Ende um 23:59 Uhr. Ein Thema mit "Jederzeit" ist zeitlich frei und passt zu jedem anderen Thema.
- **Mit Einzelterminen**: "Die Einschreibung gilt für die einzelnen Termine." Das Thema hat einen oder mehrere Termine mit Datum, Beginn und Ende. Die Prüfung auf Überschneidung vergleicht jeden Termin auf die Minute genau. Termine, die direkt aneinander anschliessen, etwa mit Ende um 12:00 Uhr und Beginn um 12:00 Uhr, gelten als getrennt.

![Bereich Durchführung mit dem Typ Mit Einzelterminen, dem Häkchen Ort und drei Terminen jeweils am Dienstag von 14:00 bis 16:00 Uhr, darunter der Button Termin hinzufügen](../assets/course_element_topic_broker_execution_dates_v1_de.png){ class="shadow lightbox" title="Dialog Thema bearbeiten · 2026.12.16" }

Bei "Beginn- und Enddatum" und bei "Eintägig" erfassen Sie mit dem Schalter "Termine innerhalb des Datumsbereichs" zusätzlich einzelne Termine, etwa den Auftakt und die Schlusspräsentation einer Projektarbeit oder die Uhrzeiten eines Workshops. Die Termine dienen ausschliesslich zur Information der Teilnehmer:innen. Für die Einschreibung und die Prüfung auf Überschneidung zählt der ganze Zeitraum. Jeder Termin liegt im Datumsbereich des Themas. Ein Termin ausserhalb meldet OpenOlat mit "Der Termin liegt nicht im Datumsbereich.". Bei "Eintägig" erfassen Sie je Termin nur "Beginn" und "Ende", das Datum ist der Tag des Themas.

![Typ Mit Zeitraum mit Beginn- und Enddatum, eingeschaltetem Schalter Termine innerhalb des Datumsbereichs und zwei Terminen mit Beschreibung für Auftakt und Schlusspräsentation](../assets/course_element_topic_broker_execution_period_v1_de.png){ class="shadow lightbox" title="Dialog Thema bearbeiten · 2026.12.16" }

Was die Prüfung auf Überschneidung je Einstellung vergleicht, zeigt die folgende Übersicht:

![Typ verzweigt in Mit Zeitraum (Jederzeit, Beginn- und Enddatum, Eintägig) und Mit Einzelterminen; rechts, was die Prüfung auf Überschneidung vergleicht: nichts, ganze Tage oder jeden Termin](../assets/course_element_topic_broker_execution_type_v1_de.svg){ class="shadow lightbox" title="Typ der Durchführung · 2026.12.16" }

## Termine eines Themas erfassen {: #topic_broker_execution_dates}

Jeder Termin braucht "Datum", "Beginn" und "Ende". Soll ein Termin auch einen Ort oder eine Beschreibung tragen, setzen Sie unter "Angaben pro Termin" das Häkchen "Ort" oder "Beschreibung". Das Feld erscheint dann bei allen Terminen. Mit "Termin hinzufügen" ergänzen Sie einen Termin. Mit "Duplizieren" kopieren Sie einen Termin, mit "Entfernen" löschen Sie ihn. Bleibt nur ein Termin, ist "Entfernen" ausgegraut.

Das Ende eines Termins liegt nach seinem Beginn, sonst meldet OpenOlat "Das Ende muss nach dem Beginn liegen.". Einen Termin in der Vergangenheit können Sie speichern. OpenOlat zeigt dazu den Hinweis "Der Termin beginnt in der Vergangenheit.". Wechseln Sie im Dialog den Typ, bleiben die erfassten Termine erhalten.

## Anwendungsbeispiele zur Durchführung {: #topic_broker_execution_examples}

| Fall | Einstellung | Wirkung auf die Einschreibung |
|---|---|---|
| Seminar an sechs Dienstagen, 14:00 bis 16:00 Uhr | "Mit Einzelterminen", sechs Termine | Ein zweites Seminar an Donnerstagen im selben Semester passt zeitlich dazu. Eine Person kann beide Seminare erhalten. |
| Zwei Workshops am selben Tag, 10:00 bis 12:00 Uhr und 12:00 bis 14:00 Uhr | "Mit Einzelterminen", je ein Termin | Die Termine schliessen direkt aneinander an und gelten als getrennt. Eine Person kann beide Workshops erhalten. |
| Blockwoche oder Exkursion vom 6. bis 10. April | "Mit Zeitraum", "Beginn- und Enddatum" | Jedes andere Thema mit einem Tag oder Termin in dieser Woche überschneidet sich. |
| Eintägiger Workshop am 15. Mai | "Mit Zeitraum", "Eintägig", auf Wunsch "Termine innerhalb des Datumsbereichs" für die Uhrzeiten | Für die Einschreibung zählt der ganze Tag. |
| Projektarbeit über das Semester mit Auftakt und Schlusspräsentation | "Mit Zeitraum", "Beginn- und Enddatum", "Termine innerhalb des Datumsbereichs" für Auftakt und Präsentation | Für die Einschreibung zählt der ganze Zeitraum. Die Termine dienen nur zur Information. |
| Literaturarbeit ohne feste Anwesenheit | "Mit Zeitraum", "Jederzeit" | Das Thema passt zu jedem anderen Thema. |

Das erste Beispiel im Vergleich: Erfassen Sie zwei Seminare im selben Monat "Mit Zeitraum", überschneiden sie sich. Eine Person erhält dann eines der beiden, für das andere steht sie auf der Warteliste. Erfassen Sie dieselben Seminare "Mit Einzelterminen" am Dienstag und am Donnerstag, erhält sie beide.

![Zwei Seminare im selben Monat: mit Zeitraum überschneiden sie sich und eine Person erhält höchstens eines, mit Einzelterminen am Dienstag und Donnerstag kann sie beide erhalten](../assets/course_element_topic_broker_overlap_v1_de.svg){ class="shadow lightbox" title="Überschneidung bei Zeitraum und bei Einzelterminen · 2026.12.16" }

[Zum Seitenanfang ^](#topic_broker_setup)

---

## Themen und Daten exportieren/importieren {: #topic_broker_export_import_topics}

Mit dem Export sichern Sie Themen, Wünsche und Einschreibungen als Datei oder übernehmen die Themen in einen anderen Kurs. Mit dem Import erfassen Sie viele Themen auf einmal, samt Teaser-Bildern, Teaser-Videos und Dateien.

## Themen exportieren {: #topic_broker_export_topics}

Den Button "Daten exportieren" finden Sie im Kurseditor im Tab "Themen" und in der Kursansicht im Segment "Themen":<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen" > Button "Daten exportieren"`<br>
`Kurs > Kursbaustein "Themenbörse" > Segment "Themen" > Button "Daten exportieren"`

OpenOlat erstellt die ZIP-Datei "topicbroker.zip". Sie enthält:

- die Excel-Datei "topicbroker.xlsx" mit diesen Tabellenblättern:
    - "Themen": alle Themen, "Beginn" und "Ende" bei Themen mit Zeitraum,
    - "Termine": je Termin "Kennzeichen" des Themas, "Beginn", "Ende", "Ort" und "Beschreibung", sobald ein Thema Termine hat,
    - "Teilnehmende": je Person und Thema die Priorität und die Einschreibung,
- den Ordner "topic files" mit Teaser-Bild, Teaser-Video und den Dateien der benutzerdefinierten Felder je Thema,
- den Ordner "topic enrollments" mit einer Excel-Datei je Thema.

![Themen, Wünsche und Einschreibungen mit dem Button Daten exportieren als Datei sichern](../assets/course_element_topic_broker_topic_export1_v2_de.png){ class="shadow lightbox" title="Segment Themen in der Kursansicht · 2026.12.23" }

## Themen importieren {: #topic_broker_import_topics}

Mit dem Import legen Sie mehrere Themen gleichzeitig an oder übernehmen Themen aus einem anderen Kursbaustein "Themenbörse".

Öffnen Sie im Kurseditor den Tab "Themen" oder in der Kursansicht das Segment "Themen". Klicken Sie auf den kleinen Pfeil neben dem Button "Thema hinzufügen" und wählen Sie "Themen importieren". Der Eintrag steht an beiden Orten bis zum Abschluss der Einschreibung zur Verfügung. In der Kursansicht sehen ihn Kursbesitzer:innen und Betreuer:innen mit dem Recht "Thema bearbeiten".

![Der Eintrag Themen importieren öffnet sich über den kleinen Pfeil neben dem Button Thema hinzufügen](../assets/course_element_topic_broker_topics_import_entry_v1_de.png){ class="shadow lightbox" title="Tab Themen im Kurseditor · 2026.12.23" }

Es öffnet sich das Fenster "Themen importieren" mit den Schritten "Themen" und "Übersicht". Im Schritt "Themen" füllen Sie den Bereich "Themen", den Bereich "Dateien" oder beide aus. Mit "Weiter" gelangen Sie zum Schritt "Übersicht". Dort sehen Sie die erkannten Themen und in der Spalte "Meldung zu Import" allfällige Meldungen, bevor Sie mit "Fertigstellen" importieren.

![Reihenfolge der Spalten für den Import ablesen, Vorlagen herunterladen, Themen einfügen und Dateien hochladen](../assets/course_element_topic_broker_topic_import1_v2_de.png){ class="shadow lightbox" title="Schritt Themen im Fenster Themen importieren · 2026.12.23" }

![Vor dem Import erkennen, was OpenOlat nicht übernimmt: Meldung zu Import beim Thema SEM01 mit Einzelterminen](../assets/course_element_topic_broker_topic_import2_v1_de.png){ class="shadow lightbox" title="Schritt Übersicht im Fenster Themen importieren · 2026.12.24" }

**Bereich "Themen"**<br>
Hier fügen Sie die Themen als Zeilen einer Excel-Tabelle ein. Kopieren Sie in Excel die Zeilen unterhalb der Kopfzeile und fügen Sie sie in das Textfeld "Themen" ein. Die Spalten müssen genau in dieser Reihenfolge stehen, die Spalten mit Stern (*) sind Pflicht:

Kennzeichen *, Titel *, Beschreibung, Min. *, Max. *, Beginn, Ende, Gruppeneinschränkung, danach je eine Spalte für jedes benutzerdefinierte Feld vom Eingabetyp "Text", in der Reihenfolge der Felder im Tab "Benutzerdefinierte Felder". In den Bildern oben ist das die Spalte "ECTS-Punkte".

Diese Spalten füllen Sie so aus:

* **Kennzeichen:** Verwenden Sie Buchstaben und Ziffern, etwa "SEM01", denn das Kennzeichen dient auch als Ordnername für die Dateien des Themas. Jedes Kennzeichen darf im Import nur einmal vorkommen.
* **Beginn, Ende:** Tragen Sie ein Datum ein, zum Beispiel 15.03.2027.
* **Gruppeneinschränkung:** Tragen Sie die Nummern von Gruppen dieses Kurses ein. Mehrere Nummern trennen Sie mit einem Komma, ohne Leerzeichen danach: `123456,123457`. Die Nummer einer Gruppe steht in deren Administration im Tab "Beschreibung" unter "Details" im Feld "Id".

Gibt es im Kursbaustein schon ein Thema mit demselben Kennzeichen, aktualisiert OpenOlat dieses Thema mit den importierten Angaben. Übernehmen Sie dafür die Gross- und Kleinschreibung des bestehenden Kennzeichens genau. Enthält der Import alle bestehenden Themen, übernimmt OpenOlat die Reihenfolge der Zeilen als Reihenfolge der Themen.

Mit "Beginn" und "Ende" übernimmt der Import den Zeitraum eines Themas. Ein neues Thema aus dem Import hat den Typ "Mit Zeitraum". Bleiben "Beginn" und "Ende" leer, gilt die Option "Jederzeit". Typ und Termine eines Themas erfassen Sie ausschliesslich im Dialog des Themas, siehe [Durchführung eines Themas](#topic_broker_execution). Ein bestehendes Thema mit Einzelterminen behält seine Termine. Der Schritt "Übersicht" weist darauf hin: "Beginn und Ende werden nicht übernommen, weil das Thema Einzeltermine hat."

Neben der Beschriftung "Vorlage" laden Sie mit dem Link "topic_import_template.xlsx" eine Excel-Tabelle herunter, die nur diese Kopfzeile enthält. OpenOlat erstellt die Vorlage beim Herunterladen für diesen Kursbaustein, sie enthält deshalb auch die Spalten Ihrer benutzerdefinierten Textfelder. Tragen Sie die Themen unter der Kopfzeile ein und kopieren Sie die Zeilen in das Textfeld.

Themen aus einem anderen Kurs übernehmen Sie über dessen [Export](#topic_broker_export_topics): Laden Sie dort mit "Daten exportieren" die ZIP-Datei "topicbroker.zip" herunter, entpacken Sie sie und kopieren Sie die Zeilen aus dem Tabellenblatt "Themen" der Datei "topicbroker.xlsx". Die Spalten stehen dort in derselben Reihenfolge. Die Werte der benutzerdefinierten Textfelder kommen richtig an, wenn beide Kursbausteine dieselben Textfelder in derselben Reihenfolge haben.

**Bereich "Dateien"**<br>
Hier fügen Sie den Themen Teaser-Bild, Teaser-Video und die Dateien der benutzerdefinierten Felder vom Eingabetyp "Datei" hinzu. Neben der Beschriftung "Vorlage" laden Sie mit dem Link "files_import_template.zip" die passende Ordnerstruktur herunter. Sie enthält für jedes bestehende Thema einen Ordner mit dem Kennzeichen als Namen. Darin liegen diese leeren Ordner:

- "teaserimage" für das Teaser-Bild,
- "teaservideo" für das Teaser-Video,
- je ein Ordner für jedes benutzerdefinierte Feld vom Eingabetyp "Datei".

Für ein neues Thema, das Sie im selben Import im Bereich "Themen" einfügen, legen Sie einen Ordner mit dessen Kennzeichen in derselben Struktur an.

Legen Sie in jeden Ordner höchstens eine Datei, packen Sie die Ordner mit den Kennzeichen wieder zusammen als ZIP-Datei und laden Sie diese im Feld "Datei (.zip)" hoch. Statt der Vorlage können Sie auch die ganze ZIP-Datei aus "Daten exportieren" hochladen: OpenOlat übernimmt die Dateien aus deren Ordner "topic files". Dateien ordnet OpenOlat nur Themen zu, die es im Kursbaustein schon gibt oder die Sie im selben Import im Bereich "Themen" einfügen. [:octicons-tag-16:{ title="ab Release 20.1 (OO-7898)" }](https://track.frentix.com/issue/OO-7898)

[Zum Seitenanfang ^](#topic_broker_setup)


## Weiterführende Informationen {: #further_information}

[Kursbaustein "Themenbörse" >](index.de.md)<br>
[Themen wählen (Teilnehmer:innen) >](Topic_Broker_Participants.de.md)<br>
[Themenbörse betreuen >](Topic_Broker_Coaching.de.md)<br>
[Importvorlagen >](../../basic_concepts/Import_Templates.de.md)

[Zum Seitenanfang ^](#topic_broker_setup)
