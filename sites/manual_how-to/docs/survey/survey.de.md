# Wie kann ich am Ende eines Kurses eine Umfrage durchführen? {: #survey}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Sie haben bereits einen OpenOlat-Kurs erstellt?<br>
    Sie können zur Qualitätskontrolle und -verbesserung nach Kursende ein Feedback zum Kurs von den Teilnehmer:innen einholen, indem Sie sie eine Umfrage ausfüllen lassen.
    Die folgende Anleitung zeigt Ihnen, wie Sie dies mit einem Kursbaustein "Umfrage" einrichten.

??? abstract "Zielgruppe"

    [x] Autor:innen [x] Betreuer:innen  [ ] Teilnehmer:innen [ ] Administrator:innen

    [x] Anfänger:innen [x] Fortgeschrittene  [ ] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * ["Wie erstelle ich meinen ersten OpenOlat-Kurs?"](../my_first_course/my_first_course.de.md)
    * [Wie erstelle ich eine Formular-Lernressource? >](../../manual_how-to/create_a_form/create_a_form.de.md)
    * Kurs mit Durchführungszeitraum versehen
    * Formular in Kurs einbinden


---


## Was versteht man in OpenOlat unter einer Umfrage? {: #survey_description}

Sie sollten 4 Begriffe unterscheiden:

- **Lernressource "Formular"**<br>
Ein Formular mit mehreren Fragen wird in OpenOlat als **Lernressource** erstellt und im Autorenbereich abgelegt. Diese Formular-Lernressource kann mehrfach in verschiedenen Kursbausteinen wiederverwendet werden.

- Die **Fragen** (Einzelauswahl, Mehrfachauswahl, Textblock, Rubrik usw.) stellen Sie zusammen, indem Sie eine Lernressource "Formular" erstellen und editieren.

- **Kursbaustein "Formular"**<br>
In den **Kursbaustein** "Formular" wird eine **Lernressource** "Formular" eingefügt. Bitte verwechseln Sie Lernressource und Kursbaustein nicht. Der Kursbaustein bindet das Formular an einer bestimmten Stelle im Kurs ein, für eine Abschlussbefragung also am Ende des Kurses.

- **Kursbaustein "Umfrage"**<br>
Auch in diesen Kursbaustein wird eine Lernressource "Formular" eingefügt. Im Unterschied zum Kursbaustein "Formular" werden im Kursbaustein "Umfrage" die Fragen standardmässig **anonym beantwortet**. Wenn Betreuer:innen die abgegebenen Formulare begutachten, finden sie dort keine namentliche Zuordnung. (Ausnahme: Wenn Sie in der Formular-Lernressource Eingabefelder für Name, Vorname usw. einfügen, ist die Umfrage natürlich auch nicht mehr anonym. Der Auswertungsmechanismus im Kursbaustein "Umfrage" ist aber prinzipiell auf Anonymität ausgelegt.)

[Zum Seitenanfang ^](#survey)

---


## Wofür kann eine Umfrage verwendet werden? {: #survey_purpose}

Typische Verwendungen der Umfrage sind

* Evaluation
* Kursauswertungen
* Feedbacks der Kursteilnehmer:innen zur Verbesserung des Kurses
* Umfragen für Verkaufsauswertung und Marketing

!!! note "Alternativen zum Kursbaustein «Umfrage»"

    Nachstehend wird erklärt, wie ein Kursbaustein "Umfrage" für diese Zwecke verwendet wird. Je nach Ihren Bedürfnissen, können Sie auf ähnliche Weise aber auch andere Kursbausteine verwenden. Zum Beispiel

    * Kursbaustein "Formular": Dort werden die Rückmeldungen namentlich zugeordnet.
    * Kursbaustein "Checkliste": Wenn die Teilnehmer:innen vordefinierte Antworten ankreuzen sollen.
    * Kursbaustein "Teilnehmer:innen Ordner": In ihm können Feedbackbögen und weitere Dateien abgelegt werden. Die Teilnehmer:innen können dabei ihre Feedbacks nicht gegenseitig sehen.
    * Kursbaustein "Forum": Legen Sie als Betreuer:in verschiedene Themen an, zu denen die Teilnehmer:innen Stellung nehmen können. Die Antworten sind hier für alle sichtbar und können gegenseitig kommentiert werden.

[Zum Seitenanfang ^](#survey)

---

## Schritt 1: Kursbaustein "Umfrage" in den Kurs einfügen {: #step1}

Wir gehen davon aus, dass Sie bereits einen Kurs erstellt haben. Dort können Sie am Ende des Kurses einen weiteren Kursbaustein einfügen. Wenn es eine anonyme Umfrage werden soll, verwenden Sie den Kursbaustein "Umfrage". (Im Folgenden gehen wir von diesem Kursbaustein aus.) Alternativ können Sie den Kursbaustein "Formular" verwenden, in dem die Antworten den jeweiligen Teilnehmenden zugeordnet werden können.

!!! info "Wichtig"

    Auch bei Verwendung des Kursbausteins "Umfrage" (anonymisierte Umfrage) stellt OpenOlat sicher, dass Teilnehmende die Umfrage nur einmal ausfüllen können.

Öffnen Sie den Kurseditor unter `Kurs > Administration > Kurseditor` und fügen Sie den Kursbaustein "Umfrage" ein. Platzieren Sie ihn an das Ende der Kursstruktur, damit er als Abschlussbefragung erscheint.

Nach dem Einfügen stehen Ihnen im Kurseditor die folgenden Tabs zum Einrichten/Konfigurieren zur Verfügung:

* **Titel und Beschreibung**: allgemeine Angaben zum Kursbaustein
* **Layout**: optische Darstellung
* **Lernpfad, Sichtbarkeit und Zugang**: in Lernpfadkursen der Tab "Lernpfad", in herkömmlichen Kursen die Tabs "Sichtbarkeit" und "Zugang"
* **Umfrage**: die zentrale Konfiguration, in der Sie auch die Lernressource einbinden (siehe Schritt 2)

Legen Sie in diesen Tabs die gewünschten Einstellungen fest.

[Zum Seitenanfang ^](#survey)

---

## Schritt 2: Formular-Lernressource erstellen {: #step2}

!!! tip "Empfehlung"

    Wenn Sie noch nie ein Formular für Befragungen erstellt haben, lesen Sie zuerst die Anleitung ["Wie erstelle ich eine Formular-Lernressource?"](../create_a_form/create_a_form.de.md). Dort wird gezeigt, wie Sie die Fragen zusammenstellen.

Bereiten Sie zunächst das Formular (genauer: die Formular-Lernressource) mit den gewünschten Fragen vor. Dafür haben Sie zwei Möglichkeiten:

#### Vorgehensweise 1: Lernressource -> Kursbaustein
a) Erstellung der Formular-Lernressource im Autorenbereich<br>
b) Einfügen der Lernressource in den Kursbaustein (siehe [Schritt 3](#step3))

#### Vorgehensweise 2: Kursbaustein -> Lernressource
a) Wählen Sie im Kurseditor den Kursbaustein und dort den Tab "Umfrage".<br>
b) Klicken Sie auf den Button "Erstellen" und geben Sie einen Titel ein. Die neue Formular-Lernressource ist danach in den Kursbaustein eingebunden und erscheint auch im Autorenbereich.<br>
c) Klicken Sie auf den Button "Lernressource bearbeiten". In der geöffneten Lernressource erstellen Sie die Fragen im Formulareditor: `Formular > Administration > Formulareditor`<br>
Statt mit "Erstellen" wählen Sie im Tab "Umfrage" mit "Auswählen" eine vorhandene Formular-Lernressource oder bringen mit "Import" eine als ZIP-Datei exportierte Formular-Lernressource ein.

!!! tip "Tipp"

    Für eine Abschlussumfrage zur Kursqualität eignen sich häufig Fragen vom Typ **Einzelauswahl** (nötigen zu einer eindeutigen Stellungnahme) oder **Rubrik** (Ampel-/Skalensystem). So bleibt der Aufwand für die Teilnehmenden gering.

[Zum Seitenanfang ^](#survey)

---

## Schritt 3: Formular-Lernressource in den Umfrage-Kursbaustein einfügen {: #step3}

Haben Sie zunächst die Formular-Lernressource im Autorenbereich erstellt (Schritt 2, Vorgehensweise 1), dann binden Sie die Lernressource jetzt in den Umfrage-Kursbaustein ein. Nach Vorgehensweise 2 ist sie bereits eingebunden, und Sie fahren mit [Schritt 4](#step4) fort.

- Öffnen Sie den Kurseditor unter `Kurs > Administration > Kurseditor` und wählen Sie den Kursbaustein mit Ihrer Abschlussumfrage.
- Wählen Sie den Tab "Umfrage".
- Klicken Sie auf den Button "Auswählen". Das Fenster "Formular auswählen" zeigt im Tab "Meine Formulare" die Formulare, bei denen Sie Besitzer:in sind. Formulare, die andere für Sie freigegeben haben, finden Sie im Tab "Für mich freigegeben". Wählen Sie das gewünschte Formular aus. Die Tabs des Fensters beschreibt [Lernressource auswählen](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource).

!!! warning "Achtung"

    Ein eingebundenes Formular tauschen Sie im Tab "Umfrage" mit dem Button "Ersetzen" aus. Sobald ein Formular von mindestens einer teilnehmenden Person angesehen wurde, kann es nicht mehr ersetzt werden: Der Button "Ersetzen" entfällt. Muss es dennoch ausgetauscht werden, legen Sie einen neuen Kursbaustein "Umfrage" an und binden Sie dort das gewünschte Formular ein. Oder Sie löschen im Kurs über das 3-Punkte-Menü der Umfrage mit "Zurücksetzen" alle bisherigen Antworten (siehe [Umfrage zurücksetzen](#reset)), danach zeigt der Tab "Umfrage" den Button "Ersetzen" wieder.

[Zum Seitenanfang ^](#survey)

---


## Schritt 4: Zugriff auf die Umfrage einrichten {: #step4}

Soll der Umfrage-Kursbaustein erst ab einem bestimmten Zeitpunkt sichtbar sein?<br>
Soll die Umfrage erst ab einem bestimmten Zeitpunkt ausgefüllt werden können?<br>
Sollen nur bestimmte Personen die Umfrage ausfüllen können?<br>
Soll die Umfrage erst möglich sein, wenn ein bestimmter Bearbeitungsstand im Kurs erreicht ist?<br>
(Z.B. alle Kursbausteine bearbeitet, ein Test bestanden, o.a.)<br>
Soll der Kurs erst als abgeschlossen gelten, wenn auch die Umfrage ausgefüllt wurde?<br>
Wer soll die Umfrageresultate einsehen und auswerten können?

All diese Fragen haben mit Zugriffsrechten zu tun, die Sie steuern

a) über den **Tab "Umfrage"**<br>
b) über den **Tab "Lernpfad"** (in Lernpfadkursen)<br>
c) über die **Tabs "Sichtbarkeit"** und **"Zugang"** (in herkömmlichen Kursen)


### Schritt 4 a): Berechtigungen festlegen im Tab "Umfrage" {: #step4a}

Im Bereich "Berechtigungen" des Tabs "Umfrage" legen Sie fest, wer die Umfrage ausfüllen und wer die Ergebnisse einsehen darf: mit den Feldern "Teilnahme durch" und "Resultate sichtbar für". Zur Auswahl stehen jeweils:

* die **Besitzer:innen** des Kurses
* die **Betreuer:innen** des Kurses
* die **Teilnehmer:innen** des Kurses (alle Personen in der Rolle "Teilnehmer:in")
* **Gäste** (Personen ohne OpenOlat-Account)

Schalten Sie **"Erweiterte Konfiguration anzeigen"** ein, legen Sie zusätzliche Einstellungen fest, z.B. bestimmte **Zeiträume** der Teilnahme für bestimmte Rollen definieren oder die Teilnahme auf bestimmte Gruppen festlegen. Auch die Freigabe der Ergebnisse lässt sich mit einem Beginn- und Enddatum verbinden.

!!! tip "Tipp"

    Voraussetzung für die Teilnahme ist, dass der **gesamte Kurs** für die jeweilige Personengruppe freigegeben ist. Soll die Abschlussumfrage z.B. auch von Gästen ausfüllbar sein, muss der Kurs ein Zugangs-Angebot für Gäste beinhalten. Beachten Sie: Eine Kursfreigabe für Gäste ist nur bei herkömmlichen Kursen möglich, nicht bei Lernpfadkursen.


### Schritt 4 b): Berechtigungen festlegen im Tab "Lernpfad" (in Lernpfadkursen) {: #step4b}

Damit die Umfrage tatsächlich als **Abschluss** wirkt, möchten Sie vielleicht, dass die Umfrage erst erscheint oder ausfüllbar ist, wenn der Rest des Kurses bereits bearbeitet wurde.

- Mit eingeschalteten Ausnahmen im Tab "Lernpfad" kann sehr gezielt bestimmt werden, dass nur bestimmte Personen die Umfrage im Kursmenü vorfinden.

- Wenn vorangehende Kursbausteine im Tab "Lernpfad" so konfiguriert sind, dass dort "Obligatorisch" ein "erledigt" erreicht werden muss, können die Teilnehmenden erst am Ende des Kurses zur Umfrage gelangen. Der Kursbaustein ist aber ständig im Menü sichtbar.

- Im Tab "Lernpfad" können Sie das **Erledigungskriterium "Umfrage teilgenommen"** wählen. Wenn dann gleichzeitig das Kriterium für das Bestehen des gesamten Kurses die Erledigung aller oder bestimmter Kursbausteine erfordert, können Sie damit das Ausfüllen der Umfrage mit zur Bedingung für den Kursabschluss machen. Das Kriterium für das Bestehen legen Sie fest unter:<br>
`Kurs > Administration > Einstellungen > Bewertung`


### Schritt 4 c): Berechtigungen festlegen in den Tabs "Sichtbarkeit" und "Zugang" (in herkömmlichen Kursen) {: #step4c}

In herkömmlichen Kursen legen Sie über die Tabs "Sichtbarkeit" und "Zugang" fest, wer den Kursbaustein "Umfrage" wann sehen bzw. bearbeiten darf. Über datumsabhängige Regeln kann die Umfrage z.B. erst gegen Kursende sichtbar oder zugänglich gemacht werden.

Die Vorgehensweise zur Einstellung der Sichtbarkeit im herkömmlichen Kurs ist folgende:<br>
Auf dem Umfrage-Baustein muss im Tab Sichtbarkeit eine Regel hinterlegt sein, um festzulegen, wann der Baustein sichtbar sein soll. Dies ist im einfachen Konfigurationsmodus nur mit absoluten Daten machbar. Um mit relativen Daten zu arbeiten, muss in den Expertenmodus gewechselt werden. Damit erscheint die Umfrage zum Beispiel erst bei Kursende und nur für eine Woche.

1. Expertenmodus öffnen

- Im Kurseditor zum Baustein "Umfrage" navigieren<br>
- Tab "Sichtbarkeit" öffnen<br>
- Auf Schaltfläche "Expertenmodus anzeigen" klicken

2. Variante a): Expertenregel anlegen: Dauer nach Kursbeginn

- Fügen Sie folgende Expertenregel hinzu: `(getCourseBeginDate(0) <= today) & (getCourseBeginDate(0) + 7d >= today)`<br>
Diese Expertenregel besagt, dass die Umfrage ab dem Kursbeginn 7 Tage lang sichtbar sein soll.
Die Anzahl Tage kann nach Wunsch angepasst werden.

2. Variante b): Expertenregel anlegen: Dauer nach Kursende

- Fügen Sie folgende Expertenregel hinzu: `(getCourseEndDate(0) <= today) & (getCourseEndDate(0) + 7d >= today)`<br>
Diese Expertenregel besagt, dass die Umfrage ab dem Kursende 7 Tage lang sichtbar sein soll.
Die Anzahl Tage kann nach Wunsch angepasst werden.

3. Speichern

- Speichern Sie Ihre Expertenregeln und publizieren Sie Ihren Kurs erneut.

---

!!! info "Anonym oder personalisiert?"

    Der Kursbaustein "Umfrage" speichert die Resultate standardmässig anonymisiert. Für eine personalisierte Auswertung fügen Sie im Formulareditor das Element "[Angaben zur befragten Person](../../manual_user/learningresources/Form_Elements/index.de.md#form_element_info)" hinzu. Damit ist die Umfrage nicht mehr anonym.

[Zum Seitenanfang ^](#survey)

---


## Schritt 5: Erinnerungen einrichten {: #step5}

Über das Erinnerungswerkzeug können Sie z.B. 3 Tage nach Kursende eine Erinnerung versenden, damit die Teilnehmer:innen die Umfrage ausfüllen. Sie finden es unter:<br>
`Kurs > Administration > Erinnerung`

Erinnerung hinzufügen:

- Im Dropdown-Menü "Administration" des Kurses den Punkt "Erinnerung" wählen
- Den Button "Erinnerung hinzufügen" klicken. Es öffnet sich ein Assistent mit drei Schritten.
- Im ersten Schritt eine Beschreibung eingeben und mit "Bedingung hinzufügen" eine Bedingung wählen, z.B. "Enddatum Durchführungszeitraum des Kurses"
- Im zweiten Schritt die gewählten Bedingungen kontrollieren
- Im dritten und letzten Schritt den E-Mail-Betreff und den Text eingeben
- Mit "Fertigstellen" speichern


[Zum Seitenanfang ^](#survey)

---


## Schritt 6: Ausfüllen der Umfrage durch die Teilnehmenden {: #step6}

Was die Teilnehmenden sehen, hängt von den im Tab "Umfrage" gesetzten Berechtigungen ab:

* Hat eine Person das Recht, das Formular auszufüllen, sieht sie zunächst das **Formular**.
* Die Umfrage kann nur einmal ausgefüllt und nach dem Abschicken nicht mehr geändert werden. Soll das Formular noch nicht abgeschickt werden, steht die Option "Zwischenspeichern" zur Verfügung.
* Ist die Person berechtigt auszufüllen, aber **nicht** die Ergebnisse zu sehen, erscheint nach dem Ausfüllen die Meldung: *"Sie haben das Formular bereits ausgefüllt. Vielen Dank für Ihre Teilnahme."*
* Ist die Person auch berechtigt, die Ergebnisse zu sehen, erscheint nach dem Ausfüllen direkt die **Statistik-Übersicht** beim Umfrage-Baustein.
* Ist eine Person weder zum Ausfüllen noch zum Einsehen der Resultate berechtigt, erscheint die Meldung **"Kein Zugang"**.

!!! warning "Achtung"

    Wenn Teilnehmende die Umfrage gerade ausführen, aber noch nicht abgeschlossen haben, gehen deren Resultate verloren, falls das Formular in dieser Zeit verändert wird.


[Zum Seitenanfang ^](#survey)

---

## Schritt 7: Ergebnisse auswerten {: #step7}

Ein Klick auf den Kursbaustein "Umfrage" öffnet die Auswertung für alle, die im Feld "Resultate sichtbar für" berechtigt sind. Standardmässig sind das die Besitzer:innen und die Betreuer:innen des Kurses. Wer auch selbst an der Umfrage teilnimmt, sieht die Auswertung nach dem Ausfüllen.

Die Auswertung besteht aus vier Segmenten. Das sind Schaltflächen, die nebeneinander über der Auswertung stehen. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

* **Übersicht**: Anzahl der Personen, die den Fragebogen ausgefüllt haben, Abgabezeitraum sowie durchschnittliche Bearbeitungsdauer. Je nach Fragetyp werden weitere Kennzahlen aufgeführt.
* **Tabellen**: Die einzelnen Fragen und Antworten, bei Rubriken zusätzliche statistische Auswertungen. Freitexte lassen sich als Excel-Tabelle herunterladen.
* **Diagramme**: Grafische Darstellung der einzelnen Fragen als Balkendiagramme, bei Rubriken mit statistischen Daten wie Median, Varianz und Standardabweichung.
* **Einzelne Formulare**: Zugriff auf jedes einzelne (anonym) ausgefüllte Formular.

Mit "Drucken", "Export PDF" und "Export Excel" drucken Sie die Inhalte der vier Segmente oder laden sie herunter.

!!! info "Weitere Zugriffswege auf die Auswertung"

    Dieselbe Auswertung finden Sie auch unter: `Kurs > Administration > Fragebogen Statistiken`<br>
    Zusätzlich können die Ergebnisse unter `Kurs > Administration > Archivierung & Reports` archiviert werden. Dabei lassen sich sogar die Ergebnisse mehrerer Kursbausteine in einer ZIP-Datei bündeln.


[Zum Seitenanfang ^](#survey)

---

## Nachträgliche Änderungen an der Formular-Lernressource {: #changes}

Sobald ein im Kurs eingebundenes Formular aufgerufen wurde, kann es nur noch **eingeschränkt** geändert werden. Texte (z.B. Tippfehler) lassen sich korrigieren, aber Elemente lassen sich nicht mehr hinzufügen, verschieben, duplizieren oder löschen. Im Formulareditor erscheint dann die Meldung "Die Ressource wird bereits verwendet. Die Bearbeitung ist beschränkt."

Planen Sie den Inhalt der Abschlussumfrage daher möglichst vollständig, bevor die Teilnehmenden Zugriff erhalten.

[Zum Seitenanfang ^](#survey)

---

## Umfrage zurücksetzen {: #reset}

Kursbesitzer:innen können bereits ausgefüllte Formulare über das 3-Punkte-Menü des Kursbausteins mit "Zurücksetzen" löschen. Dabei werden alle bereits eingereichten Formulare dieser Umfrage gelöscht.

Ein Zurücksetzen **einzelner** Formulare ist im Kursbaustein "Umfrage" **nicht** möglich, da die Abgabe anonym erfolgt.

[Zum Seitenanfang ^](#survey)

---


## Checkliste {: #survey_checklist}

- [x] Ist das Formular mit allen gewünschten Fragen vollständig vorbereitet?
- [x] Ist der Kursbaustein "Umfrage" am Ende der Kursstruktur platziert?
- [x] Ist im Tab "Umfrage" das richtige Formular ausgewählt?
- [x] Ist festgelegt, wer die Umfrage ausfüllen darf?
- [x] Ist geklärt, ob die Umfrage anonym oder personalisiert erfolgen soll?
- [x] Ist der Kurs für die vorgesehenen Personengruppen freigegeben (ggf. inkl. Gäste)?
- [x] Erscheint die Umfrage über Lernpfad- bzw. Sichtbarkeits-/Zugangsregeln erst am Kursende?
- [x] Ist festgelegt, wer die Ergebnisse einsehen darf?

[Zum Seitenanfang ^](#survey)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../my_first_course/my_first_course.de.md)<br>
[Wie erstelle ich eine Formular-Lernressource? >](../../manual_how-to/create_a_form/create_a_form.de.md)<br>
[Kursbausteine im Kurseditor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Formular-Elemente >](../../manual_user/learningresources/Form_Elements/index.de.md)

**Weiterführend**<br>
[Kursbaustein "Umfrage" >](../../manual_user/learningresources/Course_Element_Survey.de.md)<br>
[Kursbaustein "Formular" >](../../manual_user/learningresources/Course_Element_Form.de.md)<br>
[Der Formulareditor >](../../manual_user/learningresources/Form_Editor/index.de.md)<br>
[Fragebogen Statistiken >](../../manual_user/learningresources/Statistics_Survey.de.md)<br>
[Formulare - Übersicht >](../../manual_user/learningresources/Form/index.de.md)<br>
[Zugangskonfiguration / Freigabe >](../../manual_user/learningresources/Access_configuration.de.md)<br>
[Erinnerungen >](../../manual_user/learningresources/Course_Reminders.de.md)<br>
[Formulare in Kursen >](../../manual_user/learningresources/Forms_in_Courses.de.md)<br>
[Lernpfadkurs - Kurseditor >](../../manual_user/learningresources/Learning_path_course_Course_editor.de.md)<br>
[Autorenbereich - Übersicht >](../../manual_user/area_modules/Authoring/index.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](../../manual_user/learningresources/Course_Archiving/index.de.md)


[Zum Seitenanfang ^](#survey)
