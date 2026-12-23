# Qualitätsmanagement: Datenerhebung {: #Quality_Management_Data_Collections}


## Was ist eine Datenerhebung? {: #definition}


!!! info "Zusammenfassung"

    Eine Datenerhebung befragt

    * einen bestimmten Personenkreis
    * in einem bestimmten Zeitfenster
    * zu einem bestimmten Thema
    * mit einem bestimmten Formular.


* Wer Rückmeldung zur Qualität von Unterricht, Kursen, Dozierenden u.a. erhalten will, legt einem bestimmten Personenkreis einen Fragebogen (Formular-Lernressource) zum Ausfüllen vor.
* Zum festgelegten Zeitpunkt verschickt OpenOlat die [eingerichtete Einladung](#tab_reminders) per E-Mail, mit einem Link auf die Formular-Lernressource.
* Das Qualitätsmanagement wertet die Eingaben der Teilnehmer:innen aus, z.B. auch über verschiedene Kurse hinweg.
* Am Ende erzeugt OpenOlat einen Report, auf den ein bestimmbarer Personenkreis Zugriff erhält.
* Datenerhebungen legen Qualitätsverwalter:innen und Administrator:innen im Qualitätsmanagement an.

![Eine Formular-Lernressource wird in zwei Datenerhebungen mit je eigenem Personenkreis und Abgabetermin verwendet](assets/quality_management_scheme_data_collection_v1_de.png){ class="lightbox" title="Schema einer Datenerhebung" }


[Zum Seitenanfang ^](#Quality_Management_Data_Collections)

---


## Neue Datenerhebung erstellen [:octicons-tag-16:{ title="ab Release 13.0 (OO-3685)" }](https://track.frentix.com/issue/OO-3685) {: #create_data_collections}

Wer eine Befragung plant, legt dafür eine Datenerhebung an. Sie brauchen dazu die Rolle Qualitätsverwalter:in oder Administrator:in und ein Formular. Das Qualitätsmanagement öffnen Sie in der Hauptnavigation, bei wenig Platz im Menü "Mehr" am rechten Rand. Im Abschnitt "Datenerhebungen" gelangen Sie zur Liste:<br>
`Qualitätsmanagement > Datenerhebungen > Button "Datenerhebung erstellen"`

![Der Weg zu den Datenerhebungen: im Menü Mehr das Qualitätsmanagement öffnen, dort den Abschnitt Datenerhebungen](assets/quality_management_data_collection_v2_de.png){ class="shadow lightbox" title="Startseite des Qualitätsmanagements · 2026.12.22" }

![Mit dem Button Datenerhebung erstellen über der Liste beginnt eine neue Datenerhebung, die Liste zeigt den Status der bestehenden](assets/quality_management_data_collection_create_v2_de.png){ class="shadow lightbox" title="Liste der Datenerhebungen · 2026.12.22" }

Als Erstes wählen Sie im Dialog "Formular auswählen" das Formular, das die Befragten ausfüllen. Der Dialog öffnet in der Ansicht "Meine Einträge" mit den Formularen, deren Besitzer:in Sie sind. Unter "Alle", "Für mich freigegeben" und "Suchen" finden Sie auch Formulare anderer Besitzer:innen, die für Sie zum Einbinden freigegeben sind. Die Bedingungen dafür stehen unter [Formulare anderer Personen verwenden](Quality_Management_Surveys.de.md#forms_of_other_owners). Klicken Sie auf die Zeile des Formulars und dann auf "Auswählen". [:octicons-tag-16:{ title="ab Release 21.2.1 (OO-10204)" }](https://track.frentix.com/issue/OO-10204)

Im Dialog wählen Sie aus vorhandenen Formularen. Ein neues Formular legen Sie vorher im [Autorenbereich](Authoring/index.de.md) an: `Autorenbereich > Erstellen > Formular`. Qualitätsverwalter:innen brauchen dafür zusätzlich die Rolle Autor:in. Zeigt der Dialog "Noch kein Formular vorhanden", legen Sie zuerst ein Formular an.

Für eine Datenerhebung empfiehlt OpenOlat ein Formular mit dem Status "Veröffentlicht" und dem Verwendungszweck "Einbindung". Weicht das gewählte Formular davon ab, zeigt der Dialog den Tipp "Wir empfehlen, eine Lernressource mit folgenden Einstellungen zu benutzen:" und nennt die fehlenden Einstellungen. Mit "Auswählen" übernehmen Sie das Formular trotzdem, auch mit dem Verwendungszweck "Eigenständig". Was der Verwendungszweck bedeutet und wie Sie die Liste filtern, steht unter [Lernressource auswählen](../learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource).

![Die Ansichten im Dialog führen zu eigenen und freigegebenen Formularen, der Tipp nennt vor dem Auswählen, welche Einstellungen dem Formular fehlen](assets/quality_management_data_collection_select_form_v3_de.png){ class="shadow lightbox" title="Dialog Formular auswählen · 2026.12.22" }

Die Datenerhebung richten Sie anschliessend in fünf Tabs ein. Ist im Tab "Erinnerungen" eine Einladung eingerichtet, erhalten die Teilnehmer:innen zum festgelegten Zeitpunkt eine E-Mail mit dem Link zum Formular. Am Ende erzeugt OpenOlat einen Report, auf den die im Tab "Berechtigungen Report" genannten Personen zugreifen. Qualitätsverwalter:innen und Administrator:innen sehen zusätzlich den Tab "Report" mit dem aktuellen Stand, sobald die Datenerhebung läuft.


### Tab "Konfiguration" {: #tab_config}

Hier legen Sie fest, welches Formular die Teilnehmenden in welchem Zeitraum ausfüllen. Abgeben können sie es bis zum Zeitpunkt im Feld "Bis". Unter "Gegenstandsart" wählen Sie, was die Befragten beurteilen, zum Beispiel einen Kurs.

![Felder für Titel, Zeitraum, Formular, Organisationen, Gegenstandsart und Kurs, der Status steht auf Vorbereitung](assets/quality_management_data_collection_config_v3_de.png){ class="shadow lightbox" title="Tab Konfiguration einer Datenerhebung · 2026.12.23" }

Das Formular tauschen Sie aus, solange die Datenerhebung den Status "Vorbereitung" hat: Klicken Sie beim Feld "Formular" auf "Ersetzen", wählen Sie im Dialog "Formular auswählen" ein anderes Formular und klicken Sie im Tab auf "Speichern". Steht der Status schon auf "Vorbereitet", setzen Sie ihn zuerst über den Status-Button zurück auf "Vorbereitung". Was die Status bedeuten, steht unter [Datenerhebung ausführen](#execute_data_collection).

Nach Ende der Abgabefrist steht der Report allen zur Verfügung, die im Tab "Berechtigungen Report" den Online-Zugriff haben.


### Tab "Teilnehmer:innen" {: #tab_participants}

In diesem Tab legen Sie fest, wen Sie befragen, also wer die Aufforderung zur Teilnahme mit dem Link zum Formular per E-Mail erhält.

Mit dem Button "Teilnehmer:innen hinzufügen" suchen Sie Benutzer:innen oder übernehmen die Mitglieder eines Kurses oder eines Curriculumelements. Mit "E-Mail-Einladung" laden Sie Personen über ihre E-Mail-Adresse ein. [:octicons-tag-16:{ title="ab Release 20.1 (OO-8329)" }](https://track.frentix.com/issue/OO-8329)

![Schalter Zugang über öffentlichen Link und Menü Teilnehmer:innen hinzufügen mit vier Quellen von Benutzer:in suchen bis E-Mail-Einladung markiert](assets/quality_management_data_collection_config_tab_participants_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen einer Datenerhebung · 2026.11.10" }

#### Öffentlicher Zugang [:octicons-tag-16:{ title="ab Release 20.1 (OO-8330)" }](https://track.frentix.com/issue/OO-8330) {: #public_access}

Möchten Sie auch Personen ohne OpenOlat-Konto befragen, etwa die Gäste einer Veranstaltung, schalten Sie im Abschnitt "Öffentlicher Zugang" den Schalter "Zugang über öffentlichen Link" ein. OpenOlat trägt im Feld "Link" einen zufälligen Wert ein, der den Schluss des Links bildet. Sie können ihn ändern. Das Feld "Vorschau" zeigt den vollständigen Link, mit "Speichern" übernehmen Sie die Einstellung. Jede Person, die den Link öffnet, nimmt an der Datenerhebung teil, ohne in OpenOlat registriert zu sein. Den Schalter ändern Sie, solange die Datenerhebung den Status "Vorbereitung" oder "Vorbereitet" hat.<br>
Neben dem Link kopieren Sie ihn mit "In Zwischenablage kopieren" oder zeigen ihn mit "QR-Code anzeigen" als QR-Code. Mit "PNG herunterladen" speichern Sie den QR-Code als Bild. Zeigen Sie ihn zum Beispiel am Ende einer Veranstaltung auf einer Folie, nehmen die Anwesenden direkt am Telefon an der Umfrage teil. Mehr dazu unter [Links kopieren und als QR-Code weitergeben](../basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982)


### Tab "Erinnerungen" {: #tab_reminders}

Damit die Befragten die Datenerhebung nicht verpassen, bereiten Sie hier die Einladung und Erinnerungsmails vor. OpenOlat verschickt sie automatisch, sobald die gewählte Versandbedingung eintritt.

Die Einladung ist eine E-Mail an die Teilnehmer:innen mit dem Link zum Formular. Ist keine Einladung eingerichtet, verschickt OpenOlat keine E-Mail, und Sie informieren die Teilnehmenden auf anderem Weg, z.B. im Unterricht.


### Tab "Massnahmen To-dos" [:octicons-tag-16:{ title="ab Release 18.0 (OO-6781)" }](https://track.frentix.com/issue/OO-6781) {: #tab_action_to_dos}

Zeigen die Ergebnisse einer Datenerhebung oder eines einzelnen Formulars Handlungsbedarf, reagieren Sie direkt mit Massnahmen. Sie legen To-dos im Zusammenhang der Datenerhebung an und weisen sie den zuständigen Personen zu. Diese erhalten eine E-Mail über das neue To-do. Alle To-dos stehen im Bereich ["Massnahmen (To-dos)"](Quality_Management_To-dos.de.md) zur Verfügung.


### Tab "Berechtigungen Report" {: #tab_permission_report}

Hier legen Sie fest, wer nach dem Abschluss einer Datenerhebung auf die Reports zugreift und wer davon erfährt. Im Tab "Berechtigungen Report" bestimmen Sie,<br>
a) wer welche Reports sehen darf<br>
b) und ob und wie OpenOlat darüber informiert.

![Rollentabelle mit den Spalten Online-Zugriff, Massnahmen To-Do, E-Mail nach Abschluss und E-Mail bei qualitativem Feedback, darunter Abschnitt Einzelne Benutzer:innen](assets/quality_management_data_collection_tab_permission_report_v2_de.png){ class="shadow lightbox" title="Tab Berechtigungen Report einer Datenerhebung · 2026.11.09" }


Die Spalte "Rolle" nennt die Empfänger:innen, etwa "Eingeladene Benutzer:innen", "Teilgenommene Benutzer:innen" oder "Einzelne Benutzer:innen". Welche weiteren Rollen dort stehen, hängt vom Beurteilungsgegenstand der Datenerhebung ab.

* Spalte **Online-Zugriff:**<br>Die in der Spalte "Rolle" genannten Empfänger:innen greifen online auf die Reports zu.
* Spalte **Massnahmen To-Do:**<br>Legt fest, was die in der Spalte "Rolle" genannten Empfänger:innen mit den Massnahmen To-dos der Datenerhebung tun dürfen: "Kein Zugriff", "Alle lesen, meine bearbeiten", "Meine bearbeiten und neue erstellen", "Alle bearbeiten und neue erstellen" oder "Vollzugriff".
* Spalte **E-Mail nach Abschluss:**<br>Legt fest, ob die in der Spalte "Rolle" genannten Empfänger:innen eine E-Mail erhalten, sobald OpenOlat den Report erzeugt hat: "Immer", "Nie", "Ungenügend" oder "Ungenügend oder neutral". Wann die beiden letzten Einstellungen eine E-Mail auslösen, steht unter "Bedingungen einer E-Mail-Benachrichtigung".
* Spalte **E-Mail bei qualitativem Feedback:**<br>Die in der Spalte "Rolle" genannten Empfänger:innen erhalten eine E-Mail, sobald OpenOlat den Report erzeugt hat und die Befragten im Formular Textfelder ausgefüllt oder eine Datei hochgeladen haben.
* Abschnitt **Einzelne Benutzer:innen:**<br>Hier geben Sie frei gewählten Benutzer:innen Zugriff, die ihn nicht über eine Rolle haben.


Qualitätsverwalter:innen und Administrator:innen sehen den aktuellen Status der Datenerhebung schon vor dem Abschluss.

**Bedingungen einer E-Mail-Benachrichtigung**<br>
Ob OpenOlat bei den Einstellungen "Ungenügend" und "Ungenügend oder neutral" eine E-Mail auslöst, berechnet es aus den Rubrik-Elementen des Formulars.<br>
Je Rubrik berechnet OpenOlat aus den Antworten aller Befragten auf alle Fragen der Rubrik den Durchschnitt. Diesen ordnet es anhand der Wertebereiche (Skala) in der Konfiguration der Rubrik einer Klassierung zu: "ungenügend", "neutral" oder "genügend". Liegt der Durchschnitt in keinem Wertebereich, etwa weil keine definiert sind, lautet die Klassierung "nicht bewertet".

**Beispiel:**

- Das Formular enthält 6 Rubriken.
- Bei den ersten beiden Rubriken sind keine Wertebereiche definiert, ihre Klassierung lautet also immer "nicht bewertet".
- Für die anderen 4 ermittelt OpenOlat Durchschnitt und Klassierung.
- Bei der Einstellung "Ungenügend" verschickt OpenOlat die E-Mail, wenn mindestens eine Rubrik die Klassierung "ungenügend" erhält.
- Bei der Einstellung "Ungenügend oder neutral" verschickt OpenOlat die E-Mail, wenn mindestens eine Rubrik die Klassierung "ungenügend" oder "neutral" erhält.
- Ist in diesem Beispiel "Ungenügend" eingestellt, genügt also eine der Rubriken 3 bis 6 mit der Klassierung "ungenügend", um die E-Mail auszulösen.


### Tab "Report" {: #tab_report}

Sobald die Datenerhebung läuft, zeigt OpenOlat Qualitätsverwalter:innen und Administrator:innen den Tab "Report". Er fasst die Ergebnisse der Datenerhebung mit ihren Kennzahlen zusammen. Mit "Drucken", "Export PDF" und "Export Excel" geben Sie den Report aus, etwa für eine Besprechung.

![Der Report zeigt die Kennzahlen einer Datenerhebung auf einen Blick, etwa Zeitraum und Rücklaufquote, darüber die Buttons Drucken, Export PDF und Export Excel](assets/quality_management_data_collection_report_v2_de.png){ class="shadow lightbox" title="Tab Report einer abgeschlossenen Datenerhebung · 2026.12.22" }

[Zum Seitenanfang ^](#Quality_Management_Data_Collections)

---

### Empfohlene Formulare {: #recommended_forms}

Für Umfragen im Qualitätsmanagement verwenden Sie Formular-Lernressourcen, die Sie in OpenOlat mit dem Content Editor erstellen. Am besten auswerten lassen sich Rubrik-Elemente. Freitext-Felder sind ebenfalls möglich, OpenOlat wertet sie aber nicht automatisch aus. Bewährt hat sich deshalb ein Formular mit mehreren Rubrik-Elementen und ergänzend ein oder zwei Freitext-Feldern, in denen die Befragten eigene Kommentare formulieren.

Mehr Informationen über die Erstellung geeigneter Formulare für das Qualitätsmanagement finden Sie hier:

[Qualitätsmanagement: Umfragen >](Quality_Management_Surveys.de.md)<br>
[Was sollte ein Qualitätsmanagements-Formular enthalten? >](Quality_Management_Surveys.de.md#was-sollte-ein-qualitatsmanagements-formular-enthalten)<br>
[Formular als Rubrik Bewertung in einem Kurs >](../learningresources/Forms_in_Rubric_Scoring.de.md)

[Zum Seitenanfang ^](#Quality_Management_Data_Collections)

---


## Datenerhebung ausführen {: #execute_data_collection}

OpenOlat startet eine Datenerhebung mit dem Status "Vorbereitet" automatisch, sobald ihr Zeitfenster aus dem Tab "Konfiguration" beginnt. Den Status setzen Sie über den Status-Button der Datenerhebung von "Vorbereitung" auf "Vorbereitet", wenn alles eingerichtet ist. Mit "Durchführung" im selben Menü starten Sie die Datenerhebung sofort. Während der "Durchführung" füllen die befragten Personen das Formular aus und geben es ab. Nach Ablauf der Frist ist keine Abgabe mehr möglich.

[Zum Seitenanfang ^](#Quality_Management_Data_Collections)

---


## Datenerhebung abschliessen {: #complete_data_collection}

OpenOlat schliesst eine Datenerhebung automatisch ab, sobald ihr Zeitfenster abgelaufen ist.

![Am Status Abgeschlossen links oben erkennen Sie, dass die Datenerhebung beendet ist, Titel und Zeitraum sind gesperrt](assets/quality_management_closed_v2_de.png){ class="shadow lightbox" title="Konfiguration einer abgeschlossenen Datenerhebung · 2026.12.22" }

Eine abgeschlossene Datenerhebung bearbeiten Sie nur noch in den Tabs

* Massnahmen To-dos und
* Berechtigungen Report

Eine laufende Datenerhebung schliessen Sie auch von Hand ab. Öffnen Sie dazu das Menü des Status-Buttons "Durchführung" und wählen Sie "Abgeschlossen". Bestätigen Sie den Dialog "Datenerhebung jetzt beenden" mit "Beenden". Der Abschluss ist endgültig, und das Feld "Bis" zeigt danach den Zeitpunkt, zu dem Sie die Datenerhebung beendet haben.

![Das geöffnete Menü des Status-Buttons Durchführung enthält den Eintrag Abgeschlossen](assets/quality_management_data_collection_close_manually_v2_de.png){ class="shadow lightbox" title="Konfiguration einer laufenden Datenerhebung · 2026.12.23" }


[Zum Seitenanfang ^](#Quality_Management_Data_Collections)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Qualitätsmanagement: Umfragen >](Quality_Management_Surveys.de.md)<br>
[Autorenbereich - Übersicht >](Authoring/index.de.md)<br>
[Kursbausteine im Kurseditor >](../learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Qualitätsmanagement: Massnahmen (To-dos) >](Quality_Management_To-dos.de.md)<br>
[Formular als Rubrik-Bewertung >](../learningresources/Forms_in_Rubric_Scoring.de.md)

**Weiterführend**<br>
[Qualitätsmanagement: Übersicht >](Quality_Management/index.de.md)<br>
[Qualitätsmanagement: Datenerhebungsgeneratoren >](Quality_Management_Data_Collection_Generators.de.md)<br>
[Qualitätsmanagement: Analyse >](Quality_Management_Analysis.de.md)

[Zum Seitenanfang ^](#Quality_Management_Data_Collections)
