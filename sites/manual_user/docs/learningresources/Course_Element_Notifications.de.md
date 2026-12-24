# Kursbaustein "Mitteilungen" [:octicons-tag-16:{ title="ab Release 21.1 (OO-9761)" }](https://track.frentix.com/issue/OO-9761){:target="_blank"} {: #notification}


## Steckbrief

Name | Mitteilungen
---------|----------
Icon | :o_icon_o_infomsg_icon:
Verfügbar seit | Neuauflage mit Release 18
Funktionsgruppe | [Verwaltung und Organisation](Course_Elements/Administration_and_Organisation/index.de.md)
Verwendungszweck | Mitteilungen innerhalb der Kursstruktur (Kursmenü)
Bewertbar | nein
Spezialität / Hinweis | Heisst in der englischen Oberfläche "Info messages"



:octicons-device-camera-video-24: **Video-Einführung**: [Mitteilungen](<https://www.youtube.com/embed/3tAj19Avfkk>){:target="_blank"}

Mit dem Kursbaustein "Mitteilungen" informieren Sie die Mitglieder eines Kurses an einer festen Stelle im Kursmenü, etwa über eine Terminänderung oder neue Unterlagen. Die Mitteilungen erscheinen im Kurs. Wer sie abonniert hat, erhält zusätzlich unter `Persönliches Menü > Abonnements` eine Benachrichtigung: Sie meldet eine neue oder geänderte Mitteilung und führt per Klick zur Mitteilung im Kurs. Das Abonnement verwalten die Teilnehmenden über die Glocke oben rechts im Kursbaustein. Das Megafon-Symbol neben dem Titel trägt auch das gleichnamige Werkzeug in der Toolbar, der Werkzeugleiste oben im Kurs (siehe Tipp unten). Eine Mitteilung kann ein kurzer Text sein oder umfangreichere Informationen als Datei-Anhang mitbringen (standardmässig höchstens 5 MB).

![Teilnehmende lesen die Mitteilung mit Titel, Datum und Verfasser:in direkt im Kurs und verwalten über die Glocke ihr Abonnement](assets/course_element_notifications_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Mitteilungen aus Sicht der Teilnehmenden · 2026.12.24" }

Eine Mitteilung lässt sich sofort oder zu einem späteren Zeitpunkt veröffentlichen und zusätzlich per E-Mail versenden. Wie Sie die Empfänger:innen wählen, beschreibt der Abschnitt [Mitteilung verfassen und versenden](#create_notification).

## Konfiguration im Kurseditor Tab "Mitteilungs-Konfiguration" {: #configuration_notification}

Im Tab "Mitteilungs-Konfiguration" bestimmen Sie, wie lange und wie viele Mitteilungen der Kursbaustein zeigt, ob die Mitglieder des Kurses sie automatisch abonnieren und wer sie verfasst:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Mitteilungen" > Tab "Mitteilungs-Konfiguration"`

![Mit den Standardwerten zeigt der Kursbaustein höchstens 10 Mitteilungen, jede bis zu 90 Tage lang, und wer ihn öffnet, abonniert sie automatisch](assets/course_element_notifications_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Mitteilungen, Tab Mitteilungs-Konfiguration · 2026.12.24" }

### Anzeige {: #display}

Die maximale Anzahl Tage legt fest, wie lange eine Mitteilung im Kurs sichtbar bleibt. Die maximale Anzahl Mitteilungen legt fest, wie viele Mitteilungen der Kursbaustein gleichzeitig zeigt. Standardmässig sind es 90 Tage und 10 Mitteilungen.

### Automatisch abonnieren {: #auto_subscribe}

Ist "Diese Mitteilungen bei Ansicht automatisch abonnieren" eingeschaltet (Standard), abonnieren die Mitglieder des Kurses die Mitteilungen, sobald sie den Kursbaustein öffnen. Schalten Sie die Option aus, abonnieren Teilnehmende die Mitteilungen bei Bedarf selbst.<br>
Wie die Mitglieder des Kurses ihre Benachrichtigungen lesen und ihre Abonnements verwalten, zeigt die Seite [Abonnements](../personal_menu/Subscriptions.de.md).<br>
:octicons-device-camera-video-24: **Video-Einführung**: [Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}

### Berechtigungen {: #user_rights}

Mit Häkchen vergeben Sie zwei Rechte. "Mitteilungen verwalten" steht für Betreuer:innen zur Wahl: Damit bearbeiten sie auch die Mitteilungen anderer und löschen Mitteilungen. "Mitteilung verfassen" steht für Betreuer:innen und Teilnehmende zur Wahl: Damit schreiben sie neue Mitteilungen und bearbeiten die eigenen. Standardmässig haben die Betreuer:innen beide Rechte, Teilnehmende lesen die Mitteilungen. Besitzer:innen haben immer beide Rechte. Änderungen in diesem Tab speichert OpenOlat sofort. Teilnehmende sehen sie, sobald Sie den Kurs [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).<br>
Mit dem Schalter "Erweiterte Konfiguration anzeigen" neben einem Recht geben Sie es auch einzelnen Personen oder Gruppen und begrenzen es bei Bedarf zeitlich. So verfasst zum Beispiel eine Projektgruppe Mitteilungen, solange ihr Projekt läuft. Anstelle der Häkchen erscheint dann eine Tabelle mit einer Zeile je Rolle, Person oder Gruppe und den Spalten "Beginn" und "Ende". Weitere Zeilen fügen Sie mit "Benutzer:innen hinzufügen" und "Gruppen hinzufügen" ein. Schalten Sie die erweiterte Konfiguration wieder aus, löscht OpenOlat nach einer Rückfrage die Einstellungen dieser Tabelle.

!!! info "Wichtig"

    Eine Mitteilung ist auf 32.000 Zeichen begrenzt. Rechts unten im Textfeld der Mitteilung zeigt OpenOlat, wie viele Zeichen bereits verbraucht sind, und meldet beim Speichern, wenn die Grenze überschritten ist. Gezählt wird der HTML-Code der Mitteilung, deshalb liegt die Zahl über der Anzahl sichtbarer Zeichen.

!!! tip "Tipp"

    Für eine Ankündigung an den ganzen Kurs eignet sich auch das gleichnamige Werkzeug "[Mitteilungen](Course_Settings_Toolbar.de.md#notifications)" in der Toolbar. Dort verfassen immer Besitzer:innen und Betreuer:innen die Mitteilungen, Teilnehmende abonnieren sie bei Bedarf selbst. Sie schalten das Werkzeug unter `Kurs > Administration > Einstellungen > Tab "Toolbar"` ein: Aktivieren Sie bei "Toolbar sichtbar für Teilnehmer:innen" und bei "Mitteilungen" je die Checkbox "Ein". Den Kursbaustein nehmen Sie, wenn die Mitteilungen an einer bestimmten Stelle im Kursmenü stehen sollen oder wenn Sie Anzeige, Berechtigungen und automatisches Abonnieren selbst festlegen wollen. In einem herkömmlichen Kurs bestimmen Sie zusätzlich im Tab "Zugang" des Kursbausteins, wer ihn öffnen kann.

## Mitteilung verfassen und versenden [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9594)" }](https://track.frentix.com/issue/OO-9594) {: #create_notification}

Wer eine Mitteilung verfasst, bestimmt im selben Ablauf, wer davon erfährt: nur die Abonnent:innen oder zusätzlich ausgewählte Mitglieder per E-Mail, bis hinunter auf eine einzelne Gruppe.

Die Schaltfläche "Mitteilung erstellen" öffnet einen Assistenten mit zwei Schritten. Im ersten Schritt schreiben Sie die Mitteilung und legen unter "Veröffentlichung" fest, ob sie sofort erscheint ("Sofort") oder erst zu einem gewählten Zeitpunkt ("Individuelles Datum"). [:octicons-tag-16:{ title="ab Release 18.0 (OO-6920)" }](https://track.frentix.com/issue/OO-6920)

Im zweiten und letzten Schritt wählen Sie unter "Benachrichtigung" zwischen zwei Möglichkeiten:

- **Abonnement**: OpenOlat benachrichtigt nur die Abonnent:innen der Mitteilungen.
- **Abonnement & E-Mail**: OpenOlat benachrichtigt ebenfalls die Abonnent:innen und versendet mit der Veröffentlichung zusätzlich eine E-Mail.

Nur bei "Abonnement & E-Mail" erscheint die Auswahl "E-Mail-Empfänger:innen":

- **Alle Mitglieder**: Die E-Mail geht an alle Besitzer:innen, Betreuer:innen und Teilnehmenden des Kurses, einschliesslich der Mitglieder zugeordneter Gruppen und Elemente des Course Planner (CPL). Die Zahl in Klammern nennt, wie viele Personen das sind.
- **Individuelle Mitglieder**: Sie wählen die Empfänger:innen selbst aus. Die Auswahl "Abonnent:innen" steht dabei für sich: Mit "Alle Abonnent:innen" erhalten alle, die die Mitteilungen abonniert haben, die E-Mail, unabhängig von ihrer Rolle im Kurs.

Welche Auswahl unter "Individuelle Mitglieder" erscheint, hängt davon ab, ob dem Kurs Gruppen oder Elemente des Course Planner zugeordnet sind. Hat der Kurs weder eine aktive Gruppe noch ein Element des Course Planner, erscheint eine einzige Auswahl "Mitglieder" mit den Optionen "Alle Besitzer:innen", "Alle Betreuer:innen" und "Alle Teilnehmer:innen".

Ist dem Kurs mindestens eine aktive Gruppe oder ein Element des Course Planner zugeordnet, gliedert sich die Auswahl nach Rollen:

- **Besitzer:innen**: "Alle Besitzer:innen".
- **Betreuer:innen**: "Alle Betreuer:innen" erreicht die Betreuer:innen des Kurses und aller zugeordneten Gruppen und Elemente. "Alle Kursbetreuer:innen" erreicht nur die Betreuer:innen, die direkt im Kurs eingetragen sind. Dazu kommt je Gruppe eine Option "Alle Gruppenbetreuer:innen" und je Element eine Option "Alle CPL Betreuer:innen", jeweils mit dem Namen der Gruppe oder des Elements.
- **Teilnehmer:innen**: dieselbe Gliederung mit "Alle Teilnehmer:innen", "Alle Kursteilnehmer:innen", "Alle Gruppenteilnehmer:innen" und "Alle CPL Teilnehmer:innen".

So geht eine Ankündigung, die nur den Kurs betrifft, mit "Alle Kursteilnehmer:innen" an die direkt im Kurs eingetragenen Teilnehmenden, ohne die E-Mail auch an die Teilnehmenden der zugeordneten Gruppen zu schicken. Dieselbe Auswahl steht beim Werkzeug "Mitteilungen" in der Toolbar zur Verfügung.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Verwaltung und Organisation >](Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Abonnements >](../personal_menu/Subscriptions.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)

**Weiterführend**<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)<br>
[Gruppenwerkzeuge >](../groups/Using_Group_Tools.de.md)<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)

**youtube**<br>
[Mitteilungen](<https://www.youtube.com/embed/3tAj19Avfkk>)<br>
[Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>)

[Zum Seitenanfang ^](#notification)
