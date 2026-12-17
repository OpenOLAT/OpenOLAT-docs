# Kursbaustein "Themenbörse" {: #topic_broker}

## Steckbrief {: #profile}

Name | Themenbörse
---------|----------
Icon | :o_icon_o_icon_topicbroker:
Verfügbar seit | Release 19
Funktionsgruppe | [Verwaltung und Organisation](Course_Elements/Administration_and_Organisation/index.de.md)
Verwendungszweck | faire Verteilung von Themen auf die Teilnehmer:innen nach ihren Prioritäten
Bewertbar | nein
Spezialität / Hinweis | In der Themenbörse ordnen die Teilnehmer:innen ihre Themenwünsche nach Prioritäten, und OpenOlat bildet daraus nach Ende des Auswahlzeitraums die Zuteilungen. Auch im Kursbaustein ["Themenvergabe"](Course_Element_Topic_Assignment.de.md) wählen Teilnehmer:innen je nach Konfiguration mehrere Themen, im Kursbaustein ["Einschreibung"](Course_Element_Enrolment.de.md) mehrere Gruppen, wenn "Mehrere Eintragungen erlauben" angehakt ist. Dort schreiben sie sich aber mit ihrer Wahl selbst ein, ohne Prioritäten.

Mit dem Kursbaustein "Themenbörse" verteilen Sie Themen fair auf die Teilnehmer:innen eines Kurses. Die Themenbörse arbeitet in zwei Schritten:<br>
1. Schritt: Alle Teilnehmer:innen wählen die Themen, die sie bearbeiten möchten, und legen deren Priorität fest.<br>
2. Schritt: OpenOlat teilt die Themen den Teilnehmer:innen zu.

Weil OpenOlat erst nach Ende des Auswahlzeitraums zuteilt, hängt die Zuteilung nicht davon ab, wer seine Wünsche zuerst abgegeben hat.


## Funktionsweise {: #topic_broker_functionality}

* An der Themenbörse wählen die Teilnehmer:innen des Kurses. Betreuer:innen begleiten die Wahl.
* Zur Wahl stehen ein oder mehrere Themen.
* Die Teilnehmer:innen ordnen ihre gewählten Themen nach Priorität.
* Je Thema legen Sie fest, wie viele Personen es mindestens und höchstens erhalten, und beschränken es auf Wunsch auf Gruppen.
* Sie legen fest, wie viele Themen jede Person wählt und für wie viele sie eingeschrieben wird.
* Die Themenwahl ist auf den Auswahlzeitraum beschränkt.
* Nach dem Auswahlzeitraum berechnet OpenOlat aus den Prioritäten, wer welche Themen erhält. Die Berechnung startet automatisch oder durch die Kursbesitzer:innen, empfohlen ist das manuelle Anstossen.
* Findet ein Thema zu festen Zeiten statt, erfassen Sie einen Zeitraum oder einzelne Termine. Beispiele für verschiedene Anwendungsfälle finden Sie unter [Durchführung eines Themas](#topic_broker_execution).

[Zum Seitenanfang ^](#topic_broker)

## Der Algorithmus für die Themenzuordnung [:octicons-tag-16:{ title="ab Release 19.0 (OO-7555)" }](https://track.frentix.com/issue/OO-7555) {: #topic_broker_algorithm}

Funktioniert ein Auswahl- und Zuordnungsverfahren nach dem Prinzip "first-come - first-serves" (wer zuerst kommt, wird zuerst bedient), dann ist dies unfair. Man kennt dies von der Vergabe von Tickets für Fussballspiele und Konzerte. Benutzer:innen mit besserer Internetverbindung werden bevorzugt, genauso wie Benutzer:innen, die zum Zeitpunkt der Veröffentlichung sofort Zeit für die Anmeldung haben.

Das Problem ist als "Stable Matching" Problem bekannt. Details zur Implementierung in OpenOlat finden Sie hier: [OpenOlat_Project_Broker_Matching_Algorithm.pdf](assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)

Die Zuteilung der Themen im Kursbaustein "Themenbörse" geschieht deshalb in 2 Schritten:

- Wahl der Themen und Angabe der persönlichen Prioritäten (erste Wahl, zweite Wahl, usw.).
- Nach Ende des Auswahlzeitraums ordnet OpenOlat die Themen zu. Wünschen mehr Personen ein Thema mit erster Priorität, als Plätze vorhanden sind, verteilt der faire Algorithmus die Plätze anhand der Angaben zur zweiten Priorität.


![Vier Phasen von Nicht gestartet bis Einschreibung abgeschlossen, in der dritten Phase teilt der Algorithmus die Themen zu](assets/course_element_topic_broker_periods_v2_de.svg){ class="shadow lightbox" title="Phasen der Themenbörse · 2026.12.17" }


!!! info "Wichtig"

    OpenOlat verteilt die Themen unter den Teilnehmer:innen, die bis zum Ende des Auswahlzeitraums Themen gewählt haben. Wer danach in den Kurs kommt, erhält sein Thema nur noch von Hand, siehe [Korrektur der Einschreibung](#topic_broker_adjustment). Für Kurse, in die laufend neue Teilnehmer:innen kommen, eignen sich deshalb die Kursbausteine ["Themenvergabe"](Course_Element_Topic_Assignment.de.md) und ["Einschreibung"](Course_Element_Enrolment.de.md), in denen sich Teilnehmer:innen mit ihrer Wahl selbst einschreiben.

[Zum Seitenanfang ^](#topic_broker)


## Wer kann wählbare Themen erfassen? {: #topic_broker_eligible_topics}

* Per Voreinstellung erfassen die Kursbesitzer:innen die Themen.

* Kursbesitzer:innen erteilen Betreuer:innen das Recht "Thema bearbeiten" im Bereich "Berechtigungen" unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`. Die Betreuer:innen erfassen Themen dann in der Kursansicht unter: `Kurs > Kursbaustein "Themenbörse" > Tab "Themen"`.

* Am selben Ort erteilen Kursbesitzer:innen Betreuer:innen auch das Recht "Teilnehmer:innen bearbeiten" (Thema zuweisen, Priorisierung anpassen, Teilnehmer:innen ein- oder ausschreiben).

* Themen lassen sich auch aus einer Excel-Tabelle importieren, siehe [Themen importieren](#topic_broker_import_topics).


[Zum Seitenanfang ^](#topic_broker)

---

## Themenbörse einrichten (Perspektive Kursbesitzer:in) {: #topic_broker_setup}

Bevor die Teilnehmer:innen wählen, legen Sie im Kurseditor die Regeln der Themenbörse, die Zusatzfelder und die Themen fest. Die Tabs "Konfiguration", "Benutzerdefinierte Felder" und "Themen" finden Sie unter:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse"`


### Tab "Konfiguration" {: #topic_broker_setup_tab_config}

Im Tab "Konfiguration" legen Sie fest, wann und wie viele Themen die Teilnehmer:innen wählen, wie OpenOlat sie danach einschreibt und wer neben den Kursbesitzer:innen Themen und Teilnehmer:innen bearbeiten darf. Das Formular ist in die Bereiche "Themenauswahl", "Einschreibung" und "Berechtigungen" gegliedert.

![Tab Konfiguration der Themenbörse mit den Bereichen Themenauswahl, Einschreibung und Berechtigungen, damit Sie Wahl, Einschreibung und Rechte an einem Ort festlegen](assets/course_element_topic_broker_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Kursbaustein Themenbörse, Tab Konfiguration · 2026.12.16" }


#### Themenauswahl {: #topic_broker_config_topic_selection}

Im Bereich "Themenauswahl" legen Sie fest, wann und wie viele Themen die Teilnehmer:innen wählen.

##### Relatives Datum {: #topic_broker_relative_dates}

Der Schalter erscheint nur, wenn der Kurs einen Durchführungszeitraum mit Beginn hat. Eingeschaltet legen Sie den Beginn des Auswahlzeitraums relativ zu "Kurs Beginn" fest und geben im Feld "Dauer des Auswahlzeitraumes" an, wie viele Tage er dauert.

##### Auswahlzeitraum {: #topic_broker_selection_period}

Der Auswahlzeitraum ist das Zeitfenster, innerhalb dessen die Teilnehmer:innen ihre Themenwünsche abgeben müssen. Nach Ende des Auswahlzeitraums folgt die Einschreibung, automatisch oder manuell, je nach Einstellung im Feld "Einschreibung nach Ablauf der Frist auslösen".

!!! info "Wichtig"

    Kursbesitzer:innen können den Auswahlzeitraum auch dann noch ändern, wenn OpenOlat die Teilnehmer:innen bereits eingeschrieben hat. In diesem Fall ändert sich der Status wieder auf "Auswahl im Gange". Bestehende Einschreibungen bleiben unverändert, die Teilnehmer:innen können sie jedoch wieder anpassen.

##### Auswahl/Prioritäten pro Teilnehmer:in {: #topic_broker_selections_per_participant}

Die Teilnehmer:innen ordnen die gewählten Themen nach ihren Prioritäten. In diesem Feld geben Sie an, wie viele Themen dabei höchstens zählen. Weitere Themen in der Liste einer Person tragen den Status "Überzählig". In die Einschreibung gehen die Themen bis zu dieser Anzahl ein.<br>
"Auswahlzeitraum" und "Auswahl/Prioritäten pro Teilnehmer:in" sind Pflichtfelder.

#### Einschreibung {: #topic_broker_config_enrollment}

Im Bereich "Einschreibung" legen Sie fest, für wie viele Themen OpenOlat jede Person einschreibt und wie die Einschreibung ausgelöst wird.

##### Einschreibungen pro Teilnehmer:in {: #topic_broker_enrollments_per_participant}

Hier legen Sie fest, für wie viele Themen eine Teilnehmerin oder ein Teilnehmer letztendlich eingeschrieben wird, unabhängig von der Anzahl der Prioritäten. Diese Angabe ist verbindlich.

##### Teilnehmer:innen können {: #topic_broker_participants_can}

- **Ihre Anzahl der Einschreibungen reduzieren**: Teilnehmende können die Zahl aus "Einschreibungen pro Teilnehmer:in" während des Auswahlzeitraums für sich selbst verkleinern, z.B. wenn sie gar nicht mehrere Themen bearbeiten möchten.
- **Ihre Einschreibungen zurückziehen**: Teilnehmende können sich nach der Einschreibung wieder aus einem Thema austragen.

##### Rückzugfrist für Einschreibung {: #topic_broker_withdraw_deadline}

Das Feld erscheint, wenn "Ihre Einschreibungen zurückziehen" angehakt ist. Hier tragen Sie das Datum ein, bis zu dem Teilnehmende eine Einschreibung zurückziehen können. Mit eingeschaltetem "Relatives Datum" geben Sie stattdessen an, wie viele Tage nach dem Auswahlzeitraum das Zurückziehen möglich bleibt.

##### Einschreibemethode {: #topic_broker_enrollment_method}

Verfügbar ist die Methode ["Faire Auswahl"](#topic_broker_algorithm).

##### Kriterien {: #topic_broker_criteria}

Finden Themen zu festen Zeiten statt, etwa als Präsenzveranstaltung, soll eine Person nur Themen erhalten, die sie alle besuchen kann. Dafür setzen Sie das Häkchen bei "Die Durchführungszeiträume für die Themen dürfen sich nicht überschneiden.". Bei der Einschreibung vergleicht OpenOlat dann bei Themen "Mit Zeitraum" ganze Tage vom Beginn bis zum Ende und bei Themen "Mit Einzelterminen" jeden Termin mit seiner Uhrzeit. Themen "Mit Zeitraum" mit der Option "Jederzeit" passen zu jedem anderen Thema. Wie Sie Zeitraum und Termine eines Themas festlegen, steht unter [Durchführung eines Themas](#topic_broker_execution).<br>
Überschneiden sich Themen, die eine Person gewählt hat, zeigt OpenOlat ihr in der Liste "Meine Themen" den Hinweis "Die Durchführungszeiträume von n Themen überschneiden sich. Bei der Einschreibung wird maximal eines der Themen berücksichtigt."

##### Einschreibung nach Ablauf der Frist auslösen {: #topic_broker_trigger_enrollment}

Nach Ablauf des Auswahlzeitraums gibt es zwei Möglichkeiten, die Verteilung der Teilnehmenden auszulösen: "Manuell" durch die Kursbesitzer:innen (siehe [Manuelle Einschreibung](#topic_broker_assignment_manually)) oder "Automatisch" durch OpenOlat nach Ende des Auswahlzeitraums.<br>
Wählen Sie "Automatisch", erscheint das Feld "Optimierungsstrategie". Dort legen Sie fest, nach welchem Prinzip OpenOlat die Teilnehmenden automatisch verteilt:<br>
**Maximale Anzahl Einschreibungen**: Hohe Einschreibequote bei minimaler Warteliste<br>
**Maximale Prioritätsberücksichtigung**: Hoher Grad an Erfüllung der Prioritäten der Teilnehmer:innen<br>
**Maximale Themenanzahl**: Hohe Themenquote durch ausreichende Teilnehmerzahl


#### Berechtigungen {: #topic_broker_config_rights}

Bei Bedarf können neben den Kursbesitzer:innen auch Betreuer:innen das Recht erhalten, Themen und/oder Teilnehmende zu bearbeiten.

##### Thema bearbeiten {: #topic_broker_edit_topic}

Standardmässig ist das Recht zum Bearbeiten der Themen den Kursbesitzer:innen vorbehalten. Mit dem Häkchen bei "Betreuer:innen" erhalten auch die Betreuer:innen dieses Recht.<br>
Mit dem Schalter "Erweiterte Konfiguration anzeigen" am rechten Rand vergeben Sie das Recht gezielt an Rollen, einzelne Personen oder Gruppen, auf Wunsch mit Beginn und Ende.

##### Teilnehmer:innen bearbeiten {: #topic_broker_edit_participants}

Standardmässig dürfen nur Kursbesitzer:innen die Themenauswahl der Teilnehmer:innen bearbeiten und damit übersteuern. Mit dem Häkchen bei "Betreuer:innen" erhalten auch die Betreuer:innen dieses Recht. Betreuer:innen ohne dieses Recht können die Wahl und die Prioritäten einer Person nur ansehen: Das Plussymbol vor einem Namen öffnet die Detailansicht dieser Person, unter: `Kurs > Kursbaustein "Themenbörse" > Tab "Teilnehmer:innen"`.<br>
Mit dem Schalter "Erweiterte Konfiguration anzeigen" am rechten Rand vergeben Sie auch dieses Recht gezielt an Rollen, einzelne Personen oder Gruppen, auf Wunsch mit Beginn und Ende.

!!! info "Wichtig"

    Übersteuern Sie eine Themenauswahl nur in Ausnahmefällen. Der [Algorithmus für die Themenzuordnung](#topic_broker_algorithm) verteilt die Themen neutral und fair nach den Prioritäten aller Teilnehmer:innen. Eine Änderung von Hand entscheidet für eine einzelne Person an diesem Verfahren vorbei.

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbesitzer:in) ^](#topic_broker_setup)


### Tab "Benutzerdefinierte Felder" {: #topic_broker_setup_tab_custom_fields}

Brauchen die Teilnehmer:innen für ihre Wahl weitere Angaben zu jedem Thema, etwa ECTS-Punkte oder ein Merkblatt, erstellen Sie dafür im Tab "Benutzerdefinierte Felder" Zusatzfelder. Jedes Zusatzfeld erscheint in jedem Thema. Über die drei Punkte am Ende einer Zeile bearbeiten oder löschen Sie ein Feld jederzeit.

![Liste mit dem benutzerdefinierten Feld ECTS-Punkte, markiert sind der Button Benutzerdefiniertes Feld hinzufügen und das Drei-Punkte-Menü der Zeile](assets/course_element_topic_broker_custom_fields_v1_de.png){ class="shadow lightbox" title="Tab Benutzerdefinierte Felder im Kurseditor" }

Mit "Benutzerdefiniertes Feld hinzufügen" öffnet sich ein Dialog mit diesen Feldern:

![Dialog mit dem Namen Merkblatt, dem Eingabetyp Datei und eingeschaltetem Schalter Anzeige in Tabelle, damit Sie sehen, welche drei Angaben ein Zusatzfeld braucht](assets/course_element_topic_broker_custom_field_add_v2_de.png){ class="shadow lightbox" title="Dialog Benutzerdefiniertes Feld hinzufügen · 2026.12.16" }

#### Name {: #topic_broker_custom_field_name}

Der hier eingegebene Name erscheint als zusätzliches Feld im Dialog "Thema hinzufügen".

#### Eingabetyp {: #topic_broker_custom_field_input_type}

- **Text**: Beim Erfassen kann zu jedem Thema eine Angabe in Textform eingegeben werden. Beim [Import](#topic_broker_import_topics) erhält jedes Textfeld eine eigene Spalte.
- **Datei**: Beim Erfassen kann zu jedem Thema eine Datei hochgeladen werden, z.B. eine PDF-Datei mit Informationen zum Thema. Beim [Import](#topic_broker_import_topics) erhält jedes Dateifeld einen eigenen Ordner in der Vorlage "files_import_template.zip".

#### Anzeige in Tabelle {: #topic_broker_custom_field_display_in_table}

Ist der Schalter eingeschaltet, erscheint dieses Feld standardmässig als Spalte in der Tabelle im Tab "Themen".


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbesitzer:in) ^](#topic_broker_setup)


### Tab "Themen" (Erfassen von Themen) {: #topic_broker_setup_tab_topic}

Die wählbaren Themen fügen Kursbesitzer:innen im Kurseditor im Tab "Themen" hinzu und beschreiben sie dort mit "Thema hinzufügen". Dasselbe ist auch in der Kursansicht möglich, wenn Sie den Kursbaustein wählen, mit dem Recht ["Thema bearbeiten"](#topic_broker_edit_topic) auch durch Betreuer:innen.

Die Liste der Themen zeigt je Thema unter anderem "Kennzeichen", "Titel", "Min." und "Max.". Wann ein Thema stattfindet, zeigen die Spalten "Beginn/Erster Termin", "Ende/Letzter Termin", "Durchführung" mit "Jederzeit", "Zeitraum" oder "Einzeltermine" und "Anzahl Termine". Mit Klick auf das "+" vor einem Thema öffnen Sie seine Detailansicht. Bei einem Thema "Mit Einzelterminen" nennt die Zeile "Durchführung" die Anzahl Einzeltermine mit dem ersten und dem letzten Termin, darunter steht die Tabelle "Termine" mit "Datum", "Zeit" und, falls erfasst, "Ort" und "Beschreibung". Bei einem Thema "Mit Zeitraum" mit [Terminen innerhalb des Datumsbereichs](#topic_broker_execution_type) nennt die Zeile "Durchführungszeitraum" zusätzlich die Anzahl Termine.

Zeitraum und Termine eines Themas trägt OpenOlat in den persönlichen Kalender der Teilnehmer:innen ein, die das Thema priorisiert haben oder dafür eingeschrieben sind. Ändern Sie Titel, Durchführung oder Termine eines Themas oder löschen Sie es, führt OpenOlat diese Einträge nach, siehe [Themen im persönlichen Kalender](#topic_broker_participant_calendar).

![Themenliste mit den Spalten Kennzeichen, Titel, Min., Max., Erstellt von und ECTS-Punkte, markiert ist der Button Thema hinzufügen mit dem Eintrag Themen importieren](assets/course_element_topic_broker_topics_v1_de.png){ class="shadow lightbox" title="Tab Themen im Kurseditor" }

Der Dialog "Thema hinzufügen" führt die Felder in dieser Reihenfolge:

- **Standard-Felder**: "Titel", "Kennzeichen", "Teaser-Bild", der Schalter "Mit Teaser-Video" mit dem Feld "Teaser-Video", "Beschreibung" und "Anzahl Teilnehmer:innen" mit "Min." und "Max.". Hochladen lassen sich ein Teaser-Bild bis 2 MB und ein Teaser-Video bis 100 MB.
- **Durchführung**: wann das Thema stattfindet, mit Zeitraum oder Einzelterminen, siehe [Durchführung eines Themas](#topic_broker_execution).
- **Einschränkungen**: Mit der "Gruppeneinschränkung" sehen nur die Mitglieder der gewählten Gruppen das Thema.
- **Benutzerdefinierte Felder**: die Zusatzfelder aus dem gleichnamigen Tab, je Dateifeld eine Datei bis 10 MB.

Im folgenden Beispiel steht unter "Benutzerdefinierte Felder" das Feld "ECTS-Punkte" aus dem Tab "Benutzerdefinierte Felder".

![Dialog mit Titel, Kennzeichen, Teaser-Bild, Mit Teaser-Video, Beschreibung und Anzahl Teilnehmer:innen, darunter die Bereiche Durchführung, Einschränkungen und Benutzerdefinierte Felder](assets/course_element_topic_broker_add_topic_v3_de.png){ class="shadow lightbox" title="Dialog Thema hinzufügen · 2026.12.16" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbesitzer:in) ^](#topic_broker_setup)


### Durchführung eines Themas [:octicons-tag-16:{ title="ab Release 21.2 (OO-9550)" }](https://track.frentix.com/issue/OO-9550){:target="_blank"} {: #topic_broker_execution}

Findet ein Thema zu festen Zeiten statt, etwa ein Seminar an mehreren Nachmittagen oder eine Blockwoche, erfassen Sie das im Bereich "Durchführung" des Themas. Die Teilnehmer:innen sehen die Angaben bei der Wahl und wissen so, an welchen Tagen sie anwesend sein müssen. Ist im Tab "Konfiguration" das [Kriterium](#topic_broker_criteria) gegen Überschneidungen gesetzt, teilt OpenOlat einer Person nur Themen zu, die zeitlich zueinander passen. Sonst dienen alle Angaben der Information der Teilnehmer:innen.

Den Bereich "Durchführung" finden Sie im Dialog "Thema hinzufügen" und im Dialog "Thema bearbeiten". Diesen öffnen Sie in der Liste der Themen im Menü eines Themas mit "Bearbeiten".<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen" > Button "Thema hinzufügen"`<br>
In der Kursansicht erfassen Kursbesitzer:innen und Betreuer:innen mit dem Recht "Thema bearbeiten" Themen unter: `Kurs > Kursbaustein "Themenbörse" > Tab "Themen"`.

### Typ der Durchführung {: #topic_broker_execution_type}

Unter "Typ" wählen Sie eine von zwei Karten:

- **Mit Zeitraum**: "Die Einschreibung gilt für den Zeitraum vom Beginn bis zum Ende. Wenn kein Zeitraum festgelegt ist, wird dieser nicht berücksichtigt." Unter "Durchführungszeitraum" wählen Sie "Jederzeit", "Beginn- und Enddatum" oder "Eintägig". Bei "Beginn- und Enddatum" erfassen Sie im Feld "Datumsbereich" den ersten und den letzten Tag, bei "Eintägig" im Feld "Datum" den Tag. Für die Prüfung auf Überschneidung zählen ganze Tage, vom Beginn um 00:00 Uhr bis zum Ende um 23:59 Uhr. Ein Thema mit "Jederzeit" ist zeitlich frei und passt zu jedem anderen Thema.
- **Mit Einzelterminen**: "Die Einschreibung gilt für die einzelnen Termine." Das Thema hat einen oder mehrere Termine mit Datum, Beginn und Ende. Die Prüfung auf Überschneidung vergleicht jeden Termin auf die Minute genau. Termine, die direkt aneinander anschliessen, etwa mit Ende um 12:00 Uhr und Beginn um 12:00 Uhr, gelten als getrennt.

![Bereich Durchführung mit dem Typ Mit Einzelterminen, dem Häkchen Ort und drei Terminen jeweils am Dienstag von 14:00 bis 16:00 Uhr, darunter der Button Termin hinzufügen](assets/course_element_topic_broker_execution_dates_v1_de.png){ class="shadow lightbox" title="Dialog Thema bearbeiten · 2026.12.16" }

Bei "Beginn- und Enddatum" und bei "Eintägig" erfassen Sie mit dem Schalter "Termine innerhalb des Datumsbereichs" zusätzlich einzelne Termine, etwa den Auftakt und die Schlusspräsentation einer Projektarbeit oder die Uhrzeiten eines Workshops. Die Termine dienen ausschliesslich zur Information der Teilnehmer:innen. Für die Einschreibung und die Prüfung auf Überschneidung zählt der ganze Zeitraum. Jeder Termin liegt im Datumsbereich des Themas. Ein Termin ausserhalb meldet OpenOlat mit "Der Termin liegt nicht im Datumsbereich.". Bei "Eintägig" erfassen Sie je Termin nur "Beginn" und "Ende", das Datum ist der Tag des Themas.

![Typ Mit Zeitraum mit Beginn- und Enddatum, eingeschaltetem Schalter Termine innerhalb des Datumsbereichs und zwei Terminen mit Beschreibung für Auftakt und Schlusspräsentation](assets/course_element_topic_broker_execution_period_v1_de.png){ class="shadow lightbox" title="Dialog Thema bearbeiten · 2026.12.16" }

Was die Prüfung auf Überschneidung je Einstellung vergleicht, zeigt die folgende Übersicht:

![Typ verzweigt in Mit Zeitraum (Jederzeit, Beginn- und Enddatum, Eintägig) und Mit Einzelterminen; rechts, was die Prüfung auf Überschneidung vergleicht: nichts, ganze Tage oder jeden Termin](assets/course_element_topic_broker_execution_type_v1_de.svg){ class="shadow lightbox" title="Typ der Durchführung · 2026.12.16" }

### Termine eines Themas erfassen {: #topic_broker_execution_dates}

Jeder Termin braucht "Datum", "Beginn" und "Ende". Soll ein Termin auch einen Ort oder eine Beschreibung tragen, setzen Sie unter "Angaben pro Termin" das Häkchen "Ort" oder "Beschreibung". Das Feld erscheint dann bei allen Terminen. Mit "Termin hinzufügen" ergänzen Sie einen Termin. Mit "Duplizieren" kopieren Sie einen Termin, mit "Entfernen" löschen Sie ihn. Bleibt nur ein Termin, ist "Entfernen" ausgegraut.

Das Ende eines Termins liegt nach seinem Beginn, sonst meldet OpenOlat "Das Ende muss nach dem Beginn liegen.". Einen Termin in der Vergangenheit können Sie speichern. OpenOlat zeigt dazu den Hinweis "Der Termin beginnt in der Vergangenheit.". Wechseln Sie im Dialog den Typ, bleiben die erfassten Termine erhalten.

### Anwendungsbeispiele zur Durchführung {: #topic_broker_execution_examples}

| Fall | Einstellung | Wirkung auf die Einschreibung |
|---|---|---|
| Seminar an sechs Dienstagen, 14:00 bis 16:00 Uhr | "Mit Einzelterminen", sechs Termine | Ein zweites Seminar an Donnerstagen im selben Semester passt zeitlich dazu. Eine Person kann beide Seminare erhalten. |
| Zwei Workshops am selben Tag, 10:00 bis 12:00 Uhr und 12:00 bis 14:00 Uhr | "Mit Einzelterminen", je ein Termin | Die Termine schliessen direkt aneinander an und gelten als getrennt. Eine Person kann beide Workshops erhalten. |
| Blockwoche oder Exkursion vom 6. bis 10. April | "Mit Zeitraum", "Beginn- und Enddatum" | Jedes andere Thema mit einem Tag oder Termin in dieser Woche überschneidet sich. |
| Eintägiger Workshop am 15. Mai | "Mit Zeitraum", "Eintägig", auf Wunsch "Termine innerhalb des Datumsbereichs" für die Uhrzeiten | Für die Einschreibung zählt der ganze Tag. |
| Projektarbeit über das Semester mit Auftakt und Schlusspräsentation | "Mit Zeitraum", "Beginn- und Enddatum", "Termine innerhalb des Datumsbereichs" für Auftakt und Präsentation | Für die Einschreibung zählt der ganze Zeitraum. Die Termine dienen nur zur Information. |
| Literaturarbeit ohne feste Anwesenheit | "Mit Zeitraum", "Jederzeit" | Das Thema passt zu jedem anderen Thema. |

Das erste Beispiel im Vergleich: Erfassen Sie zwei Seminare im selben Monat "Mit Zeitraum", überschneiden sie sich. Eine Person erhält dann eines der beiden, für das andere steht sie auf der Warteliste. Erfassen Sie dieselben Seminare "Mit Einzelterminen" am Dienstag und am Donnerstag, erhält sie beide.

![Zwei Seminare im selben Monat: mit Zeitraum überschneiden sie sich und eine Person erhält höchstens eines, mit Einzelterminen am Dienstag und Donnerstag kann sie beide erhalten](assets/course_element_topic_broker_overlap_v1_de.svg){ class="shadow lightbox" title="Überschneidung bei Zeitraum und bei Einzelterminen · 2026.12.16" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbesitzer:in) ^](#topic_broker_setup)

---

### Themen und Daten exportieren/importieren {: #topic_broker_export_import_topics}

Mit dem Export sichern Sie Themen, Wünsche und Einschreibungen als Datei oder übernehmen die Themen in einen anderen Kurs. Mit dem Import erfassen Sie viele Themen auf einmal, samt Teaser-Bildern, Teaser-Videos und Dateien.

### Themen exportieren {: #topic_broker_export_topics}

Den Button "Daten exportieren" finden Sie im Tab "Themen", im Kurseditor wie in der Kursansicht:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen" > Button "Daten exportieren"`<br>
`Kurs > Kursbaustein "Themenbörse" > Tab "Themen" > Button "Daten exportieren"`

OpenOlat erstellt die ZIP-Datei "topicbroker.zip". Sie enthält:

- die Excel-Datei "topicbroker.xlsx" mit diesen Tabellenblättern:
    - "Themen": alle Themen, "Beginn" und "Ende" bei Themen mit Zeitraum,
    - "Termine": je Termin "Kennzeichen" des Themas, "Beginn", "Ende", "Ort" und "Beschreibung", sobald ein Thema Termine hat,
    - "Teilnehmende": je Person und Thema die Priorität und die Einschreibung,
- den Ordner "topic files" mit Teaser-Bild, Teaser-Video und den Dateien der benutzerdefinierten Felder je Thema,
- den Ordner "topic enrollments" mit einer Excel-Datei je Thema.

![Ansicht als Besitzer:in, markiert sind der Tab Themen und der Button Daten exportieren](assets/course_element_topic_broker_topic_export1_v1_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }

### Themen importieren {: #topic_broker_import_topics}

Mit dem Import legen Sie mehrere Themen gleichzeitig an oder übernehmen Themen aus einem anderen Kursbaustein "Themenbörse". Gibt es im Kursbaustein schon ein Thema mit demselben Kennzeichen, aktualisiert OpenOlat dieses Thema mit den importierten Angaben.

Klicken Sie im Tab "Themen" auf den kleinen Pfeil neben dem Button "Thema hinzufügen" und wählen Sie "Themen importieren". Der Eintrag steht im Kurseditor und in der Kursansicht zur Verfügung, solange die Einschreibung nicht abgeschlossen ist. In der Kursansicht sehen ihn Kursbesitzer:innen und Betreuer:innen mit dem Recht "Thema bearbeiten".

![Button Thema hinzufügen mit aufgeklapptem Eintrag Themen importieren](assets/course_element_topic_broker_topics_v1_de.png){ class="shadow lightbox" title="Tab Themen im Kurseditor" }

Es öffnet sich das Fenster "Themen importieren" mit den Schritten "Themen" und "Übersicht". Im Schritt "Themen" füllen Sie den Bereich "Themen", den Bereich "Dateien" oder beide aus. Im Schritt "Übersicht" sehen Sie die erkannten Themen mit allfälligen Meldungen, bevor Sie mit "Fertigstellen" importieren.

![Bereich Themen mit der Spaltenliste, dem Link topic_import_template.xlsx und dem Textfeld Themen, darunter Bereich Dateien mit dem Link files_import_template.zip und dem Upload-Feld](assets/course_element_topic_broker_topic_import1_v1_de.png){ class="shadow lightbox" title="Schritt Themen im Fenster Themen importieren" }

**Bereich "Themen"**<br>
Hier fügen Sie die Themen als Zeilen einer Excel-Tabelle ein. Kopieren Sie in Excel die Zeilen mit den Themen, ohne die Kopfzeile, und fügen Sie sie in das Textfeld "Themen" ein. Die Spalten müssen genau in dieser Reihenfolge stehen, die Spalten mit Stern (*) sind Pflicht:

Kennzeichen *, Titel *, Beschreibung, Min. *, Max. *, Beginn, Ende, Gruppeneinschränkung, danach je eine Spalte für jedes benutzerdefinierte Feld vom Eingabetyp "Text", in der Reihenfolge der Felder im Tab "Benutzerdefinierte Felder".

Jedes Kennzeichen darf im Import nur einmal vorkommen. Es darf keine Zeichen enthalten, die in einem Ordnernamen nicht erlaubt sind, denn OpenOlat verwendet es als Ordnername für die Dateien des Themas. Ein Kennzeichen, das sich von einem bestehenden nur in der Gross- und Kleinschreibung unterscheidet, lehnt OpenOlat ab. "Beginn" und "Ende" tragen Sie als Datum ein, zum Beispiel 15.03.2027. Enthält der Import alle bestehenden Themen, übernimmt OpenOlat die Reihenfolge der Zeilen als Reihenfolge der Themen.

Mit "Beginn" und "Ende" übernimmt der Import den Zeitraum eines Themas. Ein neues Thema aus dem Import hat den Typ "Mit Zeitraum", ohne "Beginn" und "Ende" mit der Option "Jederzeit". Typ und Termine eines Themas erfassen Sie ausschliesslich im Dialog des Themas, siehe [Durchführung eines Themas](#topic_broker_execution). Hat ein bestehendes Thema Einzeltermine, behält es seine Termine, und OpenOlat meldet im Schritt "Übersicht": "Beginn und Ende werden nicht übernommen, weil das Thema Einzeltermine hat."

Neben der Beschriftung "Vorlage" laden Sie mit dem Link "topic_import_template.xlsx" eine Excel-Tabelle herunter, die nur diese Kopfzeile enthält. OpenOlat erstellt die Vorlage beim Herunterladen für diesen Kursbaustein, sie enthält deshalb auch die Spalten Ihrer benutzerdefinierten Textfelder. Tragen Sie die Themen unter der Kopfzeile ein und kopieren Sie die Zeilen in das Textfeld.

Themen aus einem anderen Kurs übernehmen Sie über dessen Export: Entpacken Sie die ZIP-Datei "topicbroker.zip" und kopieren Sie die Zeilen aus dem Tabellenblatt "Themen" der Datei "topicbroker.xlsx". Die Spalten stehen dort in derselben Reihenfolge. Die Werte der benutzerdefinierten Textfelder kommen richtig an, wenn beide Kursbausteine dieselben Textfelder in derselben Reihenfolge haben.

**Bereich "Dateien"**<br>
Hier fügen Sie den Themen Teaser-Bild, Teaser-Video und die Dateien der benutzerdefinierten Felder vom Eingabetyp "Datei" hinzu. Neben der Beschriftung "Vorlage" laden Sie mit dem Link "files_import_template.zip" die passende Ordnerstruktur herunter. OpenOlat erstellt sie beim Herunterladen für diesen Kursbaustein: Für jedes bestehende Thema gibt es einen Ordner mit dem Kennzeichen als Namen, darin die leeren Ordner "teaserimage", "teaservideo" und je einen Ordner für jedes benutzerdefinierte Feld vom Eingabetyp "Datei". Für ein neues Thema, das Sie im selben Import im Bereich "Themen" einfügen, legen Sie einen Ordner mit dessen Kennzeichen in derselben Struktur an.

Legen Sie in jeden Ordner höchstens eine Datei, packen Sie die Ordner wieder als ZIP-Datei und laden Sie diese im Feld "Datei (.zip)" hoch. Statt der Vorlage können Sie auch die ganze ZIP-Datei aus "Daten exportieren" hochladen: OpenOlat übernimmt die Dateien aus deren Ordner "topic files". Dateien ordnet OpenOlat nur Themen zu, die es im Kursbaustein schon gibt oder die Sie im selben Import im Bereich "Themen" einfügen. [:octicons-tag-16:{ title="ab Release 20.1 (OO-7898)" }](https://track.frentix.com/issue/OO-7898)

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbesitzer:in) ^](#topic_broker_setup)

---

## Themenbörse betreuen (Perspektive Kursbetreuer:in) {: #topic_broker_coaching}

Sobald die Themenbörse läuft, begleiten Kursbesitzer:innen und Betreuer:innen die Wahl in der Kursansicht: Sie sehen, wer schon gewählt hat, und korrigieren bei Bedarf Auswahl und Einschreibungen. Die Tabs "Teilnehmer:innen", "Themen" und "Aktivitätslog" finden Sie unter:<br>
`Kurs > Kursbaustein "Themenbörse"`

Was Betreuer:innen dort bearbeiten dürfen, legen die Kursbesitzer:innen im Bereich ["Berechtigungen"](#topic_broker_config_rights) fest, unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`. Den manuellen Einschreibevorgang starten nur Kursbesitzer:innen.

### Erfassen von Themen {: #topic_broker_coaching_capture_topics}

Die wählbaren Themen können schon durch Kursbesitzer:innen hinzugefügt und beschrieben worden sein, im Kurseditor unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen"`. Haben Kursbesitzer:innen Ihnen das Recht "Thema bearbeiten" erteilt, erfassen Sie als Betreuer:in ebenfalls Themen. Dazu wählen Sie in der Kursansicht den Kursbaustein und den Tab "Themen". Mit "Thema hinzufügen" erstellen Sie ein Thema. Über den kleinen Pfeil daneben und "Themen importieren" importieren Sie mehrere Themen und ihre Dateien, die Vorlagen dazu laden Sie im Fenster "Themen importieren" herunter (siehe [Themen importieren](#topic_broker_import_topics)).

![Ansicht als Betreuer:in, markiert sind der Kursbaustein Themenbörse, der Tab Themen und der Eintrag Themen importieren](assets/course_element_topic_broker_topics_coach_v2_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Ansicht der Themenwünsche {: #topic_broker_coaching_view_topic_requests}

Im Tab "Teilnehmer:innen" sehen Sie als Betreuer:in, wer die Themenwünsche schon abgegeben hat, auf der Warteliste steht oder schon eingeschrieben ist. Ein gewähltes Thema trägt bis zur Einschreibung den Status "Priorisiert" und die Marke "Prio 1", "Prio 2" und so weiter: Die Zahl ist die Priorität, die die Person dem Thema gegeben hat. Mit Klick auf das + vor einem der Namen öffnet sich die Detailansicht.

![Statusfilter und Liste mit Boost, Eingeschrieben, Warteliste, Priorisiert und den Marken Prio 1 und Prio 2 je Person](assets/course_element_topic_broker_participant_list1_v3_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht · 2026.12.16" }


!!! tip "Tipp"

    Haben Betreuer:innen das Recht "Teilnehmer:innen bearbeiten" erhalten, können sie jederzeit eingreifen und eine getroffene Auswahl übersteuern oder bei fehlender Auswahl eine Auswahl für die Person treffen.
    Mit "Thema auswählen" in der Detailansicht fügen sie der Person auch ein weiteres Thema hinzu.

    Nutzen Sie diese Möglichkeit nur in Ausnahmefällen.


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Themenzuordnung (Definitive Einschreibung ausstehend) {: #topic_broker_coaching_topic_assignment}

Im Tab "Teilnehmer:innen" zeigt der Status rechts neben dem Titel, in welcher Phase die Themenbörse steht:

* "Nicht gestartet"
* "Auswahl im Gange"
* "Definitive Einschreibung ausstehend"
* "Einschreibung abgeschlossen"

Mit dem Ende des Auswahlzeitraums ist die Phase "Auswahl im Gange" beendet, auch wenn noch nicht alle Teilnehmer:innen gewählt haben. Der Status wechselt zu "Definitive Einschreibung ausstehend".

In dieser Phase ordnet OpenOlat Teilnehmer:innen und Themen einander zu, anhand der Themen- und Priorisierungswünsche und mit einem fairen Algorithmus ([Beschreibung des Algorithmus als PDF](assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)). Sobald die Einschreibungen feststehen, wechselt der Status zu "Einschreibung abgeschlossen".

Einschreibung heisst hier: OpenOlat trägt jede Person in die Themen ein, die der Algorithmus ihr zuteilt. Wer diesen Schritt startet, legen Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](#topic_broker_trigger_enrollment) fest, unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`.

* **"Automatisch"**: OpenOlat startet die Zuordnung kurz nach Ende des Auswahlzeitraums von selbst und schreibt die Teilnehmer:innen ein, siehe [Automatische Einschreibung](#topic_broker_assignment_automatically).
* **"Manuell"**: Kursbesitzer:innen starten die Zuordnung mit "Einschreibevorgang starten" und übernehmen das Ergebnis mit "Einschreibungen akzeptieren". Bis dahin bleibt der Status auf "Definitive Einschreibung ausstehend", siehe [Manuelle Einschreibung](#topic_broker_assignment_manually).

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Automatische Einschreibung/Themenzuordnung {: #topic_broker_assignment_automatically}

Haben Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](#topic_broker_trigger_enrollment) die Option "Automatisch" gewählt, startet der Zuordnungsalgorithmus kurze Zeit nach dem Schliessen des Auswahlzeitraums von selbst. (Wie lange der Prozess läuft, hängt z.B. von der Anzahl der Themen und Teilnehmer:innen ab.)

Der Zuordnungsalgorithmus läuft nur einmal. OpenOlat schreibt die Teilnehmer:innen anhand des gefundenen Zuordnungsergebnisses ein.

Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" können die Einschreibungen danach manuell nachbessern und abändern (siehe [Korrektur der Einschreibung](#topic_broker_adjustment)).

Nach einer automatischen Zuordnung erhalten alle Teilnehmer:innen, die eine Auswahl getroffen haben, eine E-Mail mit ihren Einschreibungen, auch wenn sie nicht in alle gewünschten Themen eingeschrieben sind. Wer keine Auswahl getroffen hat, erhält keine E-Mail.

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Manuelle Einschreibung (Themenzuordnung) {: #topic_broker_assignment_manually}

Haben Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](#topic_broker_trigger_enrollment) die Option "Manuell" gewählt, starten Kursbesitzer:innen den Zuordnungsalgorithmus selbst. Den Button "Einschreibevorgang starten" im Tab "Teilnehmer:innen" sehen nur Kursbesitzer:innen.

Den Zeitpunkt der Einschreibung bestimmen Sie selbst. Der Button öffnet die Seite "Einschreibevorgang". Während der Zuordnung steht der Kursbaustein weiter im Status "Definitive Einschreibung ausstehend".

![Ansicht als Besitzer:in, markiert sind der Status Definitive Einschreibung ausstehend und der Button Einschreibevorgang starten](assets/course_element_topic_broker_enrollment_start_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht" }

Bei manuellem Anstossen des Zuordnungsalgorithmus sind mehrere Durchläufe möglich. Die Ergebnisse weichen voneinander ab, weil im Algorithmus auch ein Zufallsfaktor enthalten ist. Jeder Durchlauf zeigt bereits das beste von vielen berechneten Resultaten. Mit "Erneut ausführen" berechnen Sie einen weiteren Durchlauf. Die Durchläufe stehen in einem Dropdown, daraus wählen Sie den Durchlauf aus, der für die endgültige Einschreibung gelten soll.

![Dropdown mit den Durchläufen 1 und 2 neben dem Button Erneut ausführen, darunter Ergebnisstatistik zu Einschreibungen, Themen und Teilnehmer:innen](assets/course_element_topic_broker_choose_a_run_v2_de.png){ class="shadow lightbox" title="Seite Einschreibevorgang" }

Haben Sie sich für einen Durchlauf (ein Zuordnungsergebnis) entschieden, schreibt OpenOlat die Teilnehmer:innen nach dieser Zuordnung ein:

- "Einschreibungen akzeptieren" informiert die Teilnehmer:innen, die eine Auswahl getroffen haben, anschliessend per E-Mail über ihre Einschreibungen.
- "Einschreibungen akzeptieren ohne Benachrichtigung" schreibt ein, ohne E-Mail zu versenden.

In beiden Fällen bestätigen Sie den Schritt nochmals im Dialog "Einschreibungen akzeptieren" mit dem Häkchen "Einschreibungen akzeptieren" und dem Button "Akzeptieren". Danach stehen im persönlichen Kalender der Teilnehmer:innen statt der vorläufigen Einträge mit "BLOCKER:" vor dem Titel die Termine ihrer zugeteilten Themen, siehe [Themen im persönlichen Kalender](#topic_broker_participant_calendar).

![Warnung mit der Zahl der Einschreibungen und dem Hinweis auf die E-Mail an die Teilnehmenden, darunter das Häkchen zur Bestätigung](assets/course_element_topic_broker_confirm_assignment_v2_de.png){ class="shadow lightbox" title="Dialog Einschreibungen akzeptieren" }

!!! tip "Tipp"

    Stehen nach Klick auf "Akzeptieren" noch Personen auf der Warteliste oder ohne Auswahl, können Sie diese manuell zuordnen (siehe [Korrektur der Einschreibung](#topic_broker_adjustment)).<br>
    Das ist z.B. nötig für eine Person, die bis zum Ende des Auswahlzeitraums ohne gewähltes Thema geblieben ist, denn der Algorithmus ordnet nur Personen mit einer Auswahl zu.


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Optimierung durch Strategieanpassung [:octicons-tag-16:{ title="ab Release 20.1 (OO-8540)" }](https://track.frentix.com/issue/OO-8540) {: #topic_broker_adapt_strategy}

OpenOlat vergibt die Themen nach einer Optimierungsstrategie. Je nach Strategie erhalten möglichst viele Personen einen Platz, möglichst viele ihre erste Priorität oder möglichst viele Themen genug Teilnehmende. Beim manuellen Einschreibevorgang wählen Kursbesitzer:innen die Strategie selbst. Verwenden Sie dazu auf der Seite "Einschreibevorgang" den Link "Strategie anpassen" am rechten Rand bei den Angaben zur Optimierungsstrategie.

![Markierter Link Strategie anpassen bei der Optimierungsstrategie Maximale Anzahl Einschreibungen](assets/course_element_topic_broker_strategy1_v1_de.png){ class="shadow lightbox" title="Seite Einschreibevorgang" }

Es stehen dann folgende Strategien zur Auswahl:

* Maximale Anzahl Einschreibungen (Hohe Einschreibequote bei minimaler Warteliste)
* Maximale Prioritätsberücksichtigung (Hoher Grad an Erfüllung der Prioritäten der Teilnehmer:innen)
* Maximale Themenanzahl (Hohe Themenquote durch ausreichende Teilnehmerzahl)
* Individuell (Definieren Sie Ihre eigene Gewichtung und Feineinstellungen für die Prioritäten)

Mit "Übernehmen und ausführen" berechnet OpenOlat einen neuen Durchlauf mit der gewählten Strategie.

![Optionen Maximale Anzahl Einschreibungen, Maximale Prioritätsberücksichtigung, Maximale Themenanzahl und Individuell mit dem Button Übernehmen und ausführen](assets/course_element_topic_broker_strategy2_v1_de.png){ class="shadow lightbox" title="Dialog Strategie anpassen" }

![Strategie Individuell mit Gewichtungsreglern für Einschreibungen, Prioritäten und Themen sowie Feineinstellungen der Prioritätsfunktion](assets/course_element_topic_broker_strategy3_v1_de.png){ class="shadow lightbox" title="Dialog Strategie anpassen, Strategie Individuell" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)



### Einschreibung (Themenzuordnung) beeinflussen {: #topic_broker_boost}

Mit dem Feld "Boost" können Kursbesitzer:innen und Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" pro Einzelperson eine Gewichtung ergänzen und so korrigierend eingreifen. Den Boost wählen Sie im Tab "Teilnehmer:innen" in der Detailansicht einer Person, die Sie mit dem Plus vor dem Namen öffnen. Das Feld lässt sich ändern, bis der Einschreibevorgang gestartet ist. Der Einschreibealgorithmus behandelt die Teilnehmer:innen mit einem Boost bevorzugt.

![Geöffnete Detailansicht einer Person mit Dropdown Boost: Ohne, 1-facher Bonus, 2-facher Bonus](assets/course_element_topic_broker_boost_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Korrektur der Einschreibung (Themenzuordnung) durch Betreuer:innen {: #topic_broker_adjustment}

Bleibt eine Person ohne Thema oder passt eine Zuordnung nicht, korrigieren Kursbesitzer:innen und Betreuer:innen mit dem Recht ["Teilnehmer:innen bearbeiten"](#topic_broker_edit_participants) die Auswahl dieser Person, zum Beispiel in der Phase "Definitive Einschreibung ausstehend".

Wählen Sie dazu den Kursbaustein und klicken Sie im Tab "Teilnehmer:innen" auf das Plussymbol vor einem Namen in der Liste. Es öffnet sich die Detailansicht mit der Wahl und den Prioritäten dieser Person.

Über die drei Punkte am Ende der Zeile eines Themas schreiben Sie die Person mit "Einschreiben" in dieses Thema ein, ziehen eine Einschreibung mit "Einschreibung zurückziehen" zurück oder entfernen das Thema mit "Auswahl zurücksetzen" aus ihrer Auswahl. Jede dieser Änderungen führt OpenOlat sofort im persönlichen Kalender der Person nach, auch vor Abschluss der Einschreibung (siehe [Themen im persönlichen Kalender](#topic_broker_participant_calendar)).

![Detailansicht einer Person mit geöffnetem Drei-Punkte-Menü eines Themas und den Optionen Einschreiben und Entfernen](assets/course_element_topic_broker_enrollment_manually_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Export der Themenwünsche und Priorisierungen {: #topic_broker_export}

Um die Wünsche und Prioritäten aller Personen auszuwerten, laden Sie im Tab "Themen" mit dem Button "Daten exportieren" die ZIP-Datei "topicbroker.zip" herunter. Sie enthält alle Themen, Wünsche und Prioritäten als Excel-Datei (Inhalt siehe [Themen exportieren](#topic_broker_export_topics)).

Den Button sehen Kursbesitzer:innen im Kurseditor und in der Kursansicht, Betreuer:innen in der Kursansicht.

![Ansicht als Betreuer:in mit markiertem Kursbaustein Themenbörse, Tab Themen und Button Daten exportieren](assets/course_element_topic_broker_topic_export_coach_v2_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)


### Korrektur abgeschlossener Einschreibungen durch Betreuer:innen {: #topic_broker_adjust_enrollment}

Auch in der Phase "Einschreibung abgeschlossen" korrigieren Kursbesitzer:innen und Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" noch Einschreibungen.

Wählen Sie dazu den Tab "Themen" und öffnen Sie durch Klick auf das "+" in der ersten Spalte ein Thema. Klicken Sie dann auf "Einschreibungen bearbeiten".

![Geöffnetes Thema im Status Einschreibung abgeschlossen mit markiertem Button Einschreibungen bearbeiten](assets/course_element_topic_broker_modify_enrollment1_v2_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }

Jede Einschreibung lässt sich wieder aufheben, auch eine automatisch erstellte. Klicken Sie dazu im Dialog "Einschreibungen bearbeiten" auf "Austragen" in der Zeile der betreffenden Person. OpenOlat entfernt dann die Einträge dieses Themas aus dem persönlichen Kalender der Person.

![Liste der eingeschriebenen Personen mit dem Link Austragen je Zeile, darunter die leere Warteliste](assets/course_element_topic_broker_modify_enrollment2_v1_de.png){ class="shadow lightbox" title="Dialog Einschreibungen bearbeiten" }


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)

---

### Aktivitätslog [:octicons-tag-16:{ title="ab Release 20.1 (OO-7901)" }](https://track.frentix.com/issue/OO-7901) {: #topic_broker_activitylog}

Fragt eine Person, warum sie in einem Thema steht oder wer eine Einstellung geändert hat, finden Kursbesitzer:innen und Betreuer:innen die Antwort im Tab "Aktivitätslog". Er zeigt, wann und von wem Konfiguration, Themen, Auswahlen und Einschreibungen geändert wurden, mit dem Original- und dem neuen Wert. Das Aktivitätslog einer einzelnen Person oder eines einzelnen Themas öffnen Sie auch über die drei Punkte am Ende der Zeile im Tab "Teilnehmer:innen" oder "Themen".

![Log-Einträge mit Datum, Kontext, Objekt, Aktivität, Original- und neuem Wert sowie der Person, die geändert hat](assets/course_element_topic_broker_activitylog_v1_de.png){ class="shadow lightbox" title="Tab Aktivitätslog in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursbetreuer:in) ^](#topic_broker_coaching)

---


## Themenwahl (Perspektive Kursteilnehmer:in) {: #topic_broker_participant}

Als Teilnehmer:in wählen Sie in Ihrem Kurs den Kursbaustein "Themenbörse". Oben fasst der Bereich "Themenbörse: Ablauf und Informationen" die Regeln zusammen: wie viele Themen Sie wählen, für wie viele Themen Sie eingeschrieben werden und bis wann der Auswahlzeitraum läuft. Je nach Phase zeigt der Kursbaustein den aktuellen Stand der Themenvergabe.

### 1. Schritt: Themen wählen {: #topic_broker_participant_step1}

Unter "Angebotene Themen" sehen Sie alle Themen, die Sie wählen können. Klicken Sie bei einem Thema, für das Sie sich gern einschreiben würden, auf den Button "Hinzufügen". OpenOlat übernimmt es in die Liste "Meine Themen". Über den Pfeil neben "Hinzufügen" setzen Sie das Thema gleich an die gewünschte Stelle, zum Beispiel mit "Zuoberst hinzufügen" oder "Hinzufügen als Priorität 2". Mit "Details" lesen Sie die ganze Beschreibung eines Themas.

Findet ein Thema zu festen Zeiten statt, zeigt seine Karte die Durchführung. Bei Einzelterminen steht dort die Anzahl Termine mit dem ersten und dem letzten, zum Beispiel "3 Termine: Erster …, letzter …". Unter "Details" sehen Sie die Tabelle "Termine" mit allen Terminen. So prüfen Sie vor der Wahl, ob Sie an allen Terminen teilnehmen können. Je nach Themen bietet die Liste "Angebotene Themen" die Filter-Tabs "Mit Zeitraum" und "Mit Einzelterminen", und die Liste "Meine Themen" zeigt die Spalte "Durchführung". Haben Sie ein Thema gewählt, trägt seine Karte die Marke "Prio 1", "Prio 2" und so weiter, je nach seiner Priorität in "Meine Themen".

![Themenkarte mit der Marke Prio 1, dem Status Priorisiert und der Zeile 3 Termine mit erstem und letztem Termin, daneben die Buttons Details und Austragen](assets/course_element_topic_broker_participant_card_v1_de.png){ class="shadow lightbox" title="Kursbaustein Themenbörse in der Ansicht als Teilnehmer:in · 2026.12.16" }

![Details eines Themas mit der Durchführung 3 Einzeltermine und der Tabelle Termine mit Datum, Zeit und Ort](assets/course_element_topic_broker_participant_details_v1_de.png){ class="shadow lightbox" title="Details eines Themas in der Ansicht als Teilnehmer:in · 2026.12.16" }

Je nach Einstellung der Kursbesitzer:innen passen Sie während des Auswahlzeitraums mit "Anzahl Einschreibungen bearbeiten" die Zahl Ihrer Einschreibungen an oder ziehen nach der Einschreibung eine Einschreibung wieder zurück.

![Themenkarten unter Angebotene Themen mit geöffnetem Pfeil neben Hinzufügen: Zuoberst hinzufügen, Zuunterst hinzufügen und Hinzufügen als Priorität 1 bis 3](assets/course_element_topic_broker_topic_participant_choose_v2_de.png){ class="shadow lightbox" title="Kursbaustein Themenbörse in der Ansicht als Teilnehmer:in · 2026.12.16" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursteilnehmer:in) ^](#topic_broker_participant)


### 2. Schritt: Themen priorisieren {: #topic_broker_participant_step2}

Wenn Sie aus vielen Themen wählen können, empfiehlt es sich, zunächst alle in Frage kommenden Themen in Ihre Auswahl aufzunehmen. In einem zweiten Schritt ordnen Sie diese Vorauswahl dann nach Ihren Prioritäten.

Solange der Status "Auswahl im Gange" lautet, ändern Sie mit den Doppelpfeilen in der Spalte "Position" die Reihenfolge der Themen in der Liste "Meine Themen". Die Reihenfolge bestimmt die Priorität: Das oberste Thema trägt die Marke "Prio 1", das zweite "Prio 2" und so weiter. Bis zur Einschreibung haben die Themen den Status "Priorisiert". Themen über die erlaubte Anzahl hinaus, die oben im Bereich "Themenbörse: Ablauf und Informationen" steht, tragen den Status "Überzählig". In die Einschreibung gehen die Themen mit dem Status "Priorisiert" ein. Ihre Termine trägt OpenOlat vorläufig in Ihren persönlichen Kalender ein, siehe [Themen im persönlichen Kalender](#topic_broker_participant_calendar).

![Liste Meine Themen mit den Marken Prio 1 und Prio 2, dem Status Priorisiert und den Doppelpfeilen in der Spalte Position, darunter der freie Platz Prio 3](assets/course_element_topic_broker_topic_participant_choose_priority_v2_de.png){ class="shadow lightbox" title="Liste Meine Themen · 2026.12.16" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursteilnehmer:in) ^](#topic_broker_participant)


### 3. Schritt: Zuordnung abwarten {: #topic_broker_participant_step3}

Nach Ende des Auswahlzeitraums wechselt der Status zu "Definitive Einschreibung ausstehend". Jetzt teilt OpenOlat die Themen zu, automatisch oder ausgelöst durch die Kursbesitzer:innen. Damit die Zuteilung fair ist, berechnet ein Algorithmus sie aus den Prioritäten aller Teilnehmer:innen.

Sobald die Einschreibung abgeschlossen ist, erhalten Sie eine E-Mail mit Ihren Einschreibungen, ausser die Kursbesitzer:innen haben die Einschreibung ohne Benachrichtigung abgeschlossen.

![Status Definitive Einschreibung ausstehend mit beiden gewählten Themen im Status Warteliste](assets/course_element_topic_broker_participant_v1_de.png){ class="shadow lightbox" title="Kursbaustein Themenbörse in der Ansicht als Teilnehmer:in" }

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursteilnehmer:in) ^](#topic_broker_participant)


### 4. Schritt: Einschreibung(en) abfragen {: #topic_broker_participant_step4}

Sobald der Status "Einschreibung abgeschlossen" lautet, sehen Sie in der Liste "Meine Themen", für welche Themen Sie eingeschrieben sind: Diese Themen tragen den Status "Eingeschrieben". Die Termine dieser Themen stehen in Ihrem persönlichen Kalender, siehe [Themen im persönlichen Kalender](#topic_broker_participant_calendar).

![Status Einschreibung abgeschlossen mit beiden Themen im Status Eingeschrieben](assets/course_element_topic_broker_participant_enrolled_v1_de.png){ class="shadow lightbox" title="Kursbaustein Themenbörse in der Ansicht als Teilnehmer:in" }

Erlauben die Kursbesitzer:innen das Zurückziehen, tragen Sie sich bis zur angezeigten Rückzugsfrist mit "Austragen" wieder aus einem Thema aus. OpenOlat entfernt dann die Einträge dieses Themas aus Ihrem persönlichen Kalender.


[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursteilnehmer:in) ^](#topic_broker_participant)


### Themen im persönlichen Kalender [:octicons-tag-16:{ title="ab Release 21.2 (OO-10086)" }](https://track.frentix.com/issue/OO-10086){:target="_blank"} {: #topic_broker_participant_calendar}

Während Sie wählen, wissen Sie noch nicht, welches Thema Sie erhalten. Damit Sie die Termine aller Themen freihalten, die in Frage kommen, trägt OpenOlat sie vorläufig in Ihren persönlichen Kalender ein. Nach der Einschreibung stehen dort nur noch die Termine der Themen, die Sie erhalten haben. Den Kalender öffnen Sie im persönlichen Menü unter "Persönliche Werkzeuge" oder mit dem Kalender-Symbol in der Hauptnavigation, wenn Sie das Werkzeug dorthin verschoben haben (siehe [Persönliche Werkzeuge](../personal_menu/Personal_Tools/index.de.md)).

![Drei Phasen: Thema A und B stehen als BLOCKER im Kalender, nach der Einschreibung bleibt das zugeteilte Thema A mit dem Hinweis Bestätigt, das überzählige Thema C erhält keinen Eintrag](assets/course_element_topic_broker_calendar_flow_v2_de.svg){ class="shadow lightbox" title="Themen der Themenbörse im persönlichen Kalender · 2026.12.17" }

Solange der Status "Auswahl im Gange" oder "Definitive Einschreibung ausstehend" lautet, steht im Kalender für jedes Thema in Ihrer Liste "Meine Themen" ein Eintrag mit "BLOCKER:" vor dem Titel des Themas, bis zu der Anzahl Themen, die oben im Bereich "Themenbörse: Ablauf und Informationen" steht. Klicken Sie auf einen Eintrag, zeigt OpenOlat Datum, Zeit und Ort, den Hinweis "Provisorische Reservation: Das Thema ist in der eigenen Themenwahl priorisiert. Die Reservation wird entfernt, falls keine Einschreibung erfolgt." und den Titel des Kurses. Mit Klick auf den Titel öffnen Sie die Themenbörse.

![Wochenansicht mit zwei BLOCKER-Einträgen für priorisierte Themen; geöffnet ist ein Eintrag mit Ort, dem Hinweis Provisorische Reservation und dem Link auf den Kurs](assets/course_element_topic_broker_calendar_blocker_v1_de.png){ class="shadow lightbox" title="Persönlicher Kalender, Wochenansicht · 2026.12.16" }

Sobald die Einschreibung abgeschlossen ist, entfernt OpenOlat alle BLOCKER-Einträge. Die Termine der Themen mit dem Status "Eingeschrieben" stehen danach mit dem Titel des Themas und dem Hinweis "Bestätigt: Das Thema wurde zugeteilt, die Einschreibung ist erfolgt." im Kalender. Schreiben Kursbesitzer:innen oder Betreuer:innen Sie schon vorher in ein Thema ein, erhält dieses Thema sofort den bestätigten Eintrag, und Ihre übrigen Themen behalten ihren BLOCKER-Eintrag. Tragen Sie sich mit "Austragen" aus einem Thema aus, verschwinden die Einträge dieses Themas.

![Wochenansicht mit den Einträgen zweier zugeteilter Kompaktseminare; geöffnet ist ein Eintrag mit dem Hinweis Bestätigt und dem Link auf den Kurs](assets/course_element_topic_broker_calendar_confirmed_v1_de.png){ class="shadow lightbox" title="Persönlicher Kalender, Wochenansicht · 2026.12.16" }

Welche Einträge ein Thema erhält, hängt von seiner [Durchführung](#topic_broker_execution) ab:

| Durchführung des Themas | Eintrag im Kalender |
|---|---|
| "Mit Einzelterminen" | ein Eintrag je Termin, mit Beginn und Ende sowie, falls erfasst, "Ort" und "Beschreibung" |
| "Mit Zeitraum", "Beginn- und Enddatum" | ein ganztägiger Eintrag über den ganzen Zeitraum |
| "Mit Zeitraum", "Eintägig" | ein ganztägiger Eintrag an diesem Tag |
| "Mit Zeitraum" mit "Termine innerhalb des Datumsbereichs" | nur die einzelnen Termine |
| "Mit Zeitraum", "Jederzeit" (ohne feste Zeiten) | kein Eintrag |

![Kalenderwoche je Durchführung: Einzeltermine mit Zeit und Ort, Zeitraum und Eintägig ganztägig, bei Terminen innerhalb des Datumsbereichs nur die Termine, bei Jederzeit kein Eintrag](assets/course_element_topic_broker_calendar_execution_v1_de.svg){ class="shadow lightbox" title="Durchführung des Themas und Kalendereintrag · 2026.12.16" }

OpenOlat verwaltet diese Einträge, im Kalender tragen sie ein Schloss-Symbol. Verschieben, ändern oder entfernen lassen sie sich nur über die Themenbörse: Ändert sich Ihre Wahl, Ihre Einschreibung oder das Thema, führt OpenOlat die Einträge selbst nach. Endet Ihre Teilnahme am Kurs, löschen die Kursbesitzer:innen den Kursbaustein oder legen sie den Kurs in den Papierkorb, entfernt OpenOlat die Einträge. Öffnen die Kursbesitzer:innen den [Auswahlzeitraum](#topic_broker_selection_period) nach der Einschreibung erneut, lautet der Status wieder "Auswahl im Gange", und Ihre gewählten Themen ohne Einschreibung stehen wieder als BLOCKER-Einträge im Kalender.

Weil die Einträge in Ihrem persönlichen Kalender stehen, sehen Sie sie auch in einem anderen Kalenderprogramm, etwa im Google-Kalender oder in Outlook, wenn Sie Ihren persönlichen Kalender dort über [iCal](../personal_menu/Calendar.de.md#share) eingebunden haben.

Die Einträge entstehen, sobald Systemadministrator:innen das Kalendermodul und den persönlichen Kalender eingeschaltet haben. Steht der [Kalender](../personal_menu/Calendar.de.md) in Ihren persönlichen Werkzeugen, ist beides eingeschaltet.

[Zum Seitenanfang ^](#topic_broker)<br>
[nach oben (Perspektive Kursteilnehmer:in) ^](#topic_broker_participant)

---

## Weiterführende Informationen {: #further_information}

[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Kursbaustein "Themenvergabe" >](../learningresources/Course_Element_Topic_Assignment.de.md)<br>
[Kursbaustein "Einschreibung" >](../learningresources/Course_Element_Enrolment.de.md)<br>
[Persönliche Werkzeuge >](../personal_menu/Personal_Tools/index.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../personal_menu/Calendar.de.md)<br>
[Kursbaustein "Auswahl" >](../learningresources/Course_Element_Selection.de.md)<br>
[Importvorlagen >](../basic_concepts/Import_Templates.de.md)

[Zum Seitenanfang ^](#topic_broker)

