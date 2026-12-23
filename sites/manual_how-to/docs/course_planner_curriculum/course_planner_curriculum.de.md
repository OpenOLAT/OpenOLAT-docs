# Wie kann ich mit dem Course Planner ein Produkt aus mehreren Kursen planen und durchführen? {: #plan_and_run_curriculum_with_course_planner}

??? abstract "Ziel und Inhalt dieser Anleitung"

    Diese Anleitung führt Sie vom Elementtyp bis zur zweiten Durchführung eines Produkts, das aus mehreren Kursen besteht, zum Beispiel eines Lehrgangs mit Semestern und Modulen.

??? abstract "Zielgruppe"

    [ ] Autor:innen [ ] Betreuer:innen  [ ] Teilnehmer:innen  [x] Kursplaner:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * ["Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen?"](../course_planner_courses/course_planner_courses.de.md)<br>
    * [Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>


Sie planen einen Lehrgang mit zwei Semestern. Jedes Semester hat drei Module, und zu jedem Modul gehört ein Kurs. Der Lehrgang startet jeden Herbst neu, mit neuen Teilnehmer:innen. Ein solches Angebot aus mehreren Kursen heisst im Course Planner Produkt, ob Sie es Lehrgang, Bildungsgang, Studiengang oder Ausbildung nennen. Jeder Jahrgang ist eine Durchführung des Produkts. Die Durchführung ist das oberste Element, Semester und Module sind Elemente darunter. Auch ein einzelner Kurs, der mehrmals stattfindet, gehört im Course Planner zu einem Produkt; diese Anleitung behandelt das Produkt aus mehreren Kursen.

So bildet der Course Planner den Lehrgang aus dem Beispiel ab:

| Im Lehrgang | Im Course Planner |
|---|---|
| der Lehrgang als Angebot | Produkt |
| der Jahrgang, der im Herbst startet | Durchführung des Produkts |
| ein Semester | Element ohne Kurs, es gliedert nur (Elementtyp mit "Inhalt" = "Kein Inhalt") |
| ein Modul | Element mit genau einem Kurs (Elementtyp mit "Inhalt" = "Einzelkurs") |
| der Kurs eines Moduls | Kurs oder Kurstemplate am Modul |

Ein Kurstemplate ist ein Kurs, aus dem der Course Planner für das Element einen eigenen Kurs erstellt (Schritt 5). Gehören zu einem Modul mehrere Kurse, zum Beispiel ein Kurs je Thema, hat der Elementtyp des Moduls den Inhalt "Kurs-Bundle" statt "Einzelkurs". Was ein Element tragen kann, legt sein Elementtyp fest. Die Elementtypen legen Systemadministrator:innen an, im Beispiel "Lehrgang" für die Durchführung, "Semester" und "Modul" für die Elemente darunter (Schritt 1).

Diese Anleitung zeigt, in welcher Reihenfolge Sie das im Course Planner aufbauen. Die Reihenfolge zählt, denn der Elementtyp entscheidet, was Sie später bauen können: Ohne die Einstellung "Unterelemente" = "Ja" zeigt die Durchführung kein Tab "Struktur", und ohne den Inhalt "Einzelkurs" nimmt ein Element kein Kurstemplate an. Die Struktur bauen Sie einmal und kopieren sie danach für jeden neuen Jahrgang.

---


## Welche Planung passt? {: #which_planning}

Nicht jedes Angebot braucht eine Struktur. Wählen Sie die einfachste Planung, die zu Ihrem Angebot passt, dann bleibt die Durchführung übersichtlich. Den Unterschied macht der Elementtyp der Durchführung: Er legt fest, ob die Durchführung Unterelemente hat und wie viele Kurse ein Element trägt.

| Ihr Angebot | Elementtyp der Durchführung | Kurstemplate | Anleitung |
|---|---|---|---|
| Ein Kurs, der mehrmals stattfindet, zum Beispiel jedes Quartal | "Unterelemente" = "Nein", "Inhalt" = "Einzelkurs" | an der Durchführung möglich | [Einen Kurs in mehreren Durchführungen planen](../course_planner_courses/course_planner_courses.de.md) |
| Mehrere Kurse, die zusammen gebucht werden, ohne Gliederung | "Unterelemente" = "Nein", "Inhalt" = "Kurs-Bundle" | nicht möglich | diese Anleitung, ohne Schritt 4 |
| Mehrere Kurse, gegliedert wie Semester und Module | "Unterelemente" = "Ja", im Beispiel "Inhalt" = "Kein Inhalt"; die Kurse hängen an den Elementen darunter | an jedem Element mit "Inhalt" = "Einzelkurs" | diese Anleitung, alle Schritte |

Ein Kurs-Bundle gibt es auch innerhalb einer Struktur, etwa an einem Modul mit mehreren Kursen. Für die Wahl zählt auch, ob Ihre Kurse aus einem Kurstemplate entstehen sollen. Ein Kurstemplate ist ein Kurs mit dem Verwendungszweck "Template". Aus ihm erstellt der Course Planner für das Element, an dem es hängt, einen eigenen Kurs. Weil jede Durchführung ihre eigenen Elemente hat, erhält jeder Jahrgang seinen eigenen Kurs. Ein Element nimmt ein Kurstemplate nur an, wenn es genau einen Kurs trägt, also mit "Inhalt" = "Einzelkurs". Soll in einem Angebot aus mehreren Kursen jeder Kurs aus einem Kurstemplate entstehen, braucht jeder Kurs ein eigenes Element. Sie wählen dann die Struktur, nicht das Kurs-Bundle. Ein Kurs-Bundle eignet sich für bestehende Kurse, die Sie direkt einbinden.

Die Einstellungen der Elementtypen erklärt das Administrationshandbuch:<br>
[Tab Elementtypen >](../../manual_admin/administration/Modules_Course_Planner.de.md#tab_element_types)<br>
[Inhalt >](../../manual_admin/administration/Modules_Course_Planner.de.md#content)

Die drei Planungen mit Grafiken erklärt das Benutzerhandbuch:<br>
[Planung für Einzelkurse >](../../manual_user/area_modules/Course_Planner/index.de.md#planning_single_courses)<br>
[Planung für Course Bundles >](../../manual_user/area_modules/Course_Planner/index.de.md#planning_course_bundles)<br>
[Planung für strukturierte Bildungsgänge >](../../manual_user/area_modules/Course_Planner/index.de.md#planning_structured_product)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Was muss eingerichtet sein? {: #requirements}

!!! info "frentix-Kund:innen"

    Der Course Planner ist ein Zusatzmodul. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Aktivierung.

Damit Sie die Schritte ausführen können, müssen vier Voraussetzungen erfüllt sein:

- **Course Planner eingeschaltet**: Systemadministrator:innen schalten den Course Planner in der System-Administration ein, mit dem Schalter Modul "Course Planner" unter `Administration > Module > Course Planner > Tab "Einstellungen"`.
- **Rolle**: Sie haben die Rolle Kursplaner:in oder sind Produktbesitzer:in des Produkts. Autor:innen haben keinen Zugang zum Course Planner, siehe [Wer kann den Course Planner nutzen? >](../../manual_user/area_modules/Course_Planner/index.de.md#users)
- **Elementtypen**: Es gibt passende Elementtypen für die Durchführung und ihre Elemente (Schritt 1).
- **Kurse**: Die Kurse tragen den Verwendungszweck "Verwendung im Course Planner", Kurstemplates den Verwendungszweck "Template". Wie Sie den Verwendungszweck festlegen, zeigt [Schritt 6 der Anleitung für einen Kurs in mehreren Durchführungen](../course_planner_courses/course_planner_courses.de.md#embedding).

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 1: Elementtypen klären {: #element_types}

Die Elementtypen legen fest, was Sie in einer Durchführung bauen können: ob sie Semester und Module enthält, welches Element einen Kurs trägt und wo ein Kurstemplate möglich ist. Elementtypen legen Systemadministrator:innen in der System-Administration an. Klären Sie deshalb vor dem ersten Klick mit Ihrer Systemadministrator:in, welche Typen es gibt und welche Sie brauchen. Die Typen stehen unter:<br>
`Administration > Module > Course Planner > Tab "Elementtypen"`

Für einen Lehrgang mit Semestern und Modulen genügen drei Typen, zum Beispiel:

| Elementtyp | Verwendung als | Unterelemente | Inhalt | Kindelemente |
|---|---|---|---|---|
| Lehrgang | Durchführung | Ja | Kein Inhalt | Semester |
| Semester | Element | Ja | Kein Inhalt | Modul |
| Modul | Element | Nein | Einzelkurs | (Feld erscheint nicht) |

Jede Einstellung wirkt später in der Durchführung:

- **Verwendung als**: Ein Typ für die Durchführung selbst braucht "Durchführung", ein Typ für Semester und Module "Element". Der Wert ergibt sich aus dem Button, mit dem die Systemadministrator:in den Typ anlegt: "Typ für Durchführung erstellen" oder "Typ für Element erstellen". Ändern lässt er sich danach nicht.
- **Unterelemente**: Nur mit "Ja" zeigt eine Durchführung oder ein Element das Tab "Struktur" und nimmt Unterelemente auf.
- **Inhalt**: Mit "Kein Inhalt" trägt das Element keinen Kurs und dient nur der Gliederung, sein Tab "Kursinhalt" erscheint nicht. Diesen Wert gibt es nur bei "Unterelemente" = "Ja". Ein Element mit "Einzelkurs" trägt genau einen Kurs, und nur dort gibt es den Button "Kurstemplate hinzufügen". Ein Element mit "Kurs-Bundle" trägt mehrere Kurse, aber kein Kurstemplate.
- **Elternelemente und Kindelemente**: Hier legt die Systemadministrator:in fest, welche Typen unter welchem Typ stehen dürfen. Das Feld "Kindelemente" erscheint nur bei "Unterelemente" = "Ja", das Feld "Elternelemente" nur bei Typen mit "Verwendung als" = "Element". Nur die erlaubten Typen bietet die Durchführung später zum Erstellen an (Schritt 4).

Alle Felder eines Elementtyps erklärt das Administrationshandbuch:<br>
[Elementtyp erstellen und bearbeiten >](../../manual_admin/administration/Modules_Course_Planner.de.md#create_element_types)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 2: Produkt erstellen und Besitzer:innen bestimmen {: #create_product}

Das Produkt ist der Rahmen für alle Jahrgänge des Lehrgangs. Wie Sie ein Produkt erstellen und Produktbesitzer:innen bestimmen, zeigen die Schritte 1 und 2 der Anleitung [Einen Kurs in mehreren Durchführungen planen](../course_planner_courses/course_planner_courses.de.md#create_product).

Im Produkt nehmen Sie nur Besitzer:innen auf, im Tab "Besitzer:innen" mit dem Button "Produktbesitzer:in hinzufügen". Teilnehmer:innen werden nie Mitglieder des Produkts, sondern Mitglieder einer Durchführung (Schritt 9). Eine Produktbesitzer:in sieht das Produkt auch dann, wenn es zu einer anderen Organisation gehört als ihre Rolle Kursplaner:in.

Das Produkt selbst hat kein Tab "Struktur". Seine Tabs sind "Übersicht", "Durchführungen", "Termine", "To-dos", "Besitzer:innen", "Metadaten" und "Reports". Die Struktur bauen Sie in der Durchführung.

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 3: Erste Durchführung erstellen {: #create_implementation}

Struktur, Kurse und Mitglieder gehören zur Durchführung, nicht zum Produkt. Legen Sie deshalb zuerst die Durchführung an:<br>
`Course Planner > Produkte > "Titel des Produkts" > Tab "Durchführungen" > Erstellen`

Das Menü "Erstellen" enthält einen Eintrag für jeden Elementtyp, den Sie als Durchführung verwenden können. Wählen Sie den Eintrag für Ihren Elementtyp, im Beispiel: "Lehrgang" erstellen. Im Dialog "Neues Element erstellen" geben Sie "Titel" und "Kennzeichen" ein, der "Typ" ist vorbelegt. Dasselbe Menü finden Sie unter `Course Planner > Durchführungen > Erstellen`.

Der Dialog fragt kein Datum ab. Den Durchführungszeitraum legen Sie danach in der Durchführung fest:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Einstellungen" > Durchführung`<br>
Zeitgesteuerte Regeln der Automatisierung richten sich nach seinem Beginn oder Ende (Schritt 7).

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 4: Struktur aufbauen {: #build_structure}

Mit der Struktur bilden Sie Semester und Module so ab, wie die Teilnehmer:innen den Lehrgang erleben. Bei einem Kurs-Bundle ohne Unterelemente entfällt dieser Schritt. Die Struktur bauen Sie im Tab "Struktur" der Durchführung, die Sie in Schritt 3 erstellt haben:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Struktur"`

Dort legen Sie Elemente auf zwei Wegen an:

- **Erstellen**: Der Button oben rechts im Tab "Struktur" legt ein Element direkt unter der Durchführung an, im Beispiel ein Semester:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Struktur" > Erstellen > "Semester" erstellen`<br>
Als eigene Einträge zeigt das Menü nur die Typen, die der Elementtyp der Durchführung unter "Kindelemente" zulässt. Jeder Eintrag öffnet den Dialog "Neues Element erstellen" wie in Schritt 3, der letzte Eintrag "Neues Element erstellen" ohne vorbelegten Typ.
- **Menü der 3 Punkte**: Am Ende einer Zeile legen Sie ein Element unter diesem Element an, im Beispiel ein Modul unter einem Semester:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Struktur" > 3 Punkte in der Zeile "Titel des Semesters" > Neues Unterelement "Modul" erstellen`<br>
Der Eintrag nennt den Typ, den der Elementtyp des Semesters zulässt.

![Menü einer Semester-Zeile mit Neues Unterelement "Modul" erstellen, darüber Semester und Module eingerückt unter der Durchführung](assets/course_planner_curriculum_structure_v1_de.png){ class="shadow lightbox" title="Tab Struktur einer Durchführung · 2026.10.27" }

Fehlt ein Typ in diesen Menüs, ist er unter diesem Element nicht erlaubt. Ändern lässt sich das nur im Elementtyp, unter "Kindelemente" oder "Elternelemente", und das übernehmen Systemadministrator:innen (Schritt 1). Ein Element mit "Unterelemente" = "Ja", im Beispiel ein Semester, hat selbst ebenfalls ein Tab "Struktur".

Steht ein Element an der falschen Stelle, wählen Sie im Menü der 3 Punkte "Element verschieben". Im Dialog wählen Sie die Zielposition und dort "Oben", "Unten" oder "Unterelement", dann klicken Sie auf "Element verschieben".

Mehr zum Tab "Struktur" finden Sie im Benutzerhandbuch unter:<br>
[Tab Struktur >](../../manual_user/area_modules/Course_Planner_Implementations/Structure.de.md#tab_structure)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 5: Kurse zuordnen {: #assign_courses}

Die Kurse hängen an den Elementen, die sie inhaltlich tragen, im Beispiel an den Modulen. Öffnen Sie das Element über seinen Titel im Tab "Struktur" und wählen Sie das Tab "Kursinhalt":<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Struktur" > "Titel des Elements" > Tab "Kursinhalt"`<br>
Bei einem Kurs-Bundle ohne Unterelemente hängen die Kurse an der Durchführung selbst: `Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Kursinhalt"`

Hier wählen Sie zwischen einem festen Kurs und einem Kurstemplate:

- **Kurs hinzufügen**: Sie binden einen bestehenden Kurs ein. Der Dialog zeigt nur Kurse mit dem Verwendungszweck "Verwendung im Course Planner". Welche Kurse er sonst noch ausblendet, erklärt [Welche Kurse der Dialog "Kurs auswählen" zeigt >](../course_planner_courses/course_planner_courses.de.md#add_course_dialog)
- **Kurstemplate hinzufügen**: Sie binden einen Kurs mit dem Verwendungszweck "Template" ein. Aus ihm erstellt der Course Planner für dieses Element einen eigenen Kurs, von Hand oder durch die Automatisierung (Schritt 7). Den Button gibt es nur bei Elementtypen mit "Inhalt" = "Einzelkurs".

Ein Element mit "Kurs-Bundle" trägt mehrere Kurse, aber kein Kurstemplate. Ein Element mit "Kein Inhalt" zeigt das Tab "Kursinhalt" nicht, solange es keinen Kurs hat.

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 6: Termine planen {: #plan_events}

Präsenztage und Prüfungen planen Sie am Element, zu dem sie gehören, damit sie im richtigen Modul erscheinen. Jede Durchführung und jedes Element hat ein Tab "Termine", sofern in der System-Administration das Modul "Termine und Absenzen" eingeschaltet ist. Mit dem Button "Termin hinzufügen" legen Sie einen Termin an. Hat das Element einen Kurs, wählen Sie im Dialog unter "Durchführen in" den Kurs, in dem der Termin stattfindet.

Mit "Alle Ebenen" zeigt die Durchführung auch die Termine ihrer Elemente, mit "Diese Ebene" nur ihre eigenen. Der Filter "Relevant" ist vorgewählt und blendet vergangene Termine aus. Wirkt die Tabelle leer, wählen Sie den Filter "Alle".

Wie Sie einen Termin einrichten, zeigt Schritt 4 der Anleitung [Einen Kurs in mehreren Durchführungen planen](../course_planner_courses/course_planner_courses.de.md#events). Mehr zum Tab "Termine" finden Sie im Benutzerhandbuch unter:<br>
[Tab Termine >](../../manual_user/area_modules/Course_Planner_Implementations/Events.de.md#tab_events)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 7: Automatisierung festlegen {: #automation}

Bei vielen Modulen sollen die Kurse zum geplanten Zeitpunkt von selbst aus ihren Kurstemplates entstehen. Diese Instanziierung übernimmt die Automatisierung.

Regeln gibt es an der Durchführung und an jedem Element darunter, und jede Regel wirkt auf das Element, in dem sie steht. Hängen die Kurstemplates wie im Beispiel an den Modulen, bestimmen deshalb die Regeln der Module, wann die Kurse entstehen.

Die Regeln der Durchführung finden Sie unter:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Einstellungen" > Automatisierung`

Die Regeln eines Moduls finden Sie unter:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Struktur" > "Titel des Moduls" > Tab "Einstellungen" > Automatisierung`

Unter "Konfiguration" wählen Sie, ob die Durchführung oder das Modul die Regeln des Elementtyps übernimmt oder ob Sie mit "Überschreiben" eigene Regeln festlegen. Die erste Option zeigt in Klammern, ob der Elementtyp Regeln hat. Aktivierte Automatisierungen laufen einmal täglich, die Uhrzeit nennt der Hinweis über der Auswahl.

!!! warning "Achtung"

    Die Wahl "Überschreiben" wird sofort gespeichert. Hat der Elementtyp keine Regeln, schalten Sie damit die vorgegebenen Regeln einer Durchführung ein, auch wenn Sie nur nachsehen wollen. Einzelne Regeln schalten Sie in der Spalte "Regel" aus.

    Hat der Elementtyp Regeln, beginnen Sie mit einer Kopie davon.

### Regeln der Durchführung {: #automation_implementation}

Eine Durchführung, die selbst Kurse trägt, erhält die folgenden sechs vorgegebenen Regeln. Eine Durchführung mit "Kein Inhalt" im Elementtyp, im Beispiel der Lehrgang, erhält nur die zwei Regeln im Kontext "Durchführung". Der Kontext "Inhalt" steht für die Kurse.

| Kontext | Automatisierung | Zielstatus | Bedingung |
|---|---|---|---|
| Durchführung | Statusänderung | Bestätigt | 7 Tage vor dem Beginn des Durchführungszeitraums |
| Durchführung | Statusänderung | Beendet | Ende des Durchführungszeitraums |
| Inhalt | Instanziierung | | Wenn der Status auf "Bestätigt" gesetzt ist |
| Inhalt | Statusänderung | Freigabe Betreuer:innen | Wenn der Status auf "Bestätigt" gesetzt ist |
| Inhalt | Statusänderung | Veröffentlicht | Beginn des Durchführungszeitraums |
| Inhalt | Statusänderung | Beendet | Wenn der Status auf "Abgebrochen" oder "Beendet" gesetzt ist |

Hängt das Kurstemplate an der Durchführung selbst, entsteht der Kurs mit diesen Regeln eine Woche vor dem Beginn: Die erste Regel setzt den Status "Bestätigt" 7 Tage vorher, und dieser Status löst die Instanziierung aus.

Für einen anderen Zeitpunkt wählen Sie "Überschreiben" und öffnen im Menü der 3 Punkte der Regel "Instanziierung" den Eintrag "Automationsregel bearbeiten". Dort stellen Sie den "Auslöser" auf "Zeitgesteuert" und wählen den Abstand zum Beginn des Durchführungszeitraums.

### Regeln der Module {: #automation_modules}

Damit die Kurse der Module automatisch entstehen, braucht der Elementtyp der Module Regeln. Systemadministrator:innen schalten sie im Elementtyp ein, siehe [Automatisierungsregeln je Elementtyp](../../manual_admin/administration/Modules_Course_Planner.de.md#automation_rules). Mit den vorgegebenen Regeln für ein Element erhält ein Modul den Status "Aktiv", sobald sein Durchführungszeitraum beginnt. Dieser Status löst die Instanziierung aus, der Kurs entsteht also am ersten Tag des Moduls. Hat das Modul keinen eigenen Durchführungszeitraum, zählt der des übergeordneten Elements.

Sollen die Kurse früher entstehen, etwa eine Woche vor dem Beginn, haben Sie zwei Wege:

- **Für alle Module**: Systemadministrator:innen passen die Regel "Instanziierung" im Elementtyp an. Das wirkt auf jedes Modul, das die Regeln des Elementtyps übernimmt.
- **Für ein einzelnes Modul**: Wählen Sie im Modul "Überschreiben" und stellen Sie die Regel "Instanziierung" auf "Zeitgesteuert" um, wie oben für die Durchführung beschrieben.

Wählen Sie "Überschreiben" im Modul erst, wenn der Elementtyp Regeln hat. Sonst erhält das Modul die vorgegebenen Regeln einer Durchführung: Es wechselt 7 Tage vor dem Beginn auf "Bestätigt" statt am ersten Tag auf "Aktiv", und der Kurs entsteht mit diesem Wechsel.

Mehr zur Automatisierung finden Sie im Benutzerhandbuch unter:<br>
[Automatisierung konfigurieren >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 8: Angebot im Katalog {: #offer}

Interessierte sollen den ganzen Lehrgang in einem Schritt buchen, nicht jeden Kurs einzeln. Angebote gibt es deshalb nur für die ganze Durchführung: Semester und Module haben kein Tab "Katalog". Ein Angebot legen Sie an unter:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Katalog" > Angebote > Angebot hinzufügen`

Mit der Angebotsart "Rechnung" gilt die Abrechnung für die ganze Durchführung. Unter "Einstellungen" legen Sie mit "Buchung" fest, ob Sie Teilnehmer:innen auch ohne Buchungsauftrag aufnehmen können. Die Einzelheiten zeigt Schritt 5 der Anleitung [Einen Kurs in mehreren Durchführungen planen](../course_planner_courses/course_planner_courses.de.md#offer).

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 9: Mitglieder aufnehmen {: #add_members}

Nehmen Sie eine Teilnehmer:in einmal in die Durchführung auf, sieht sie alle Kurse des Lehrgangs. Wer nur ein Modul belegt, erhält nur diesen Teil. Beides geschieht im selben Assistenten:<br>
`Course Planner > Durchführungen > "Titel der Durchführung" > Tab "Mitglieder" > Teilnehmer:innen hinzufügen`

Im Menü neben dem Button fügen Sie Betreuer:innen, Klassenlehrer:innen, Kursbesitzer:innen und Elementbesitzer:innen hinzu. Im Assistenten wählen Sie zuerst die Personen. Im Schritt "Mitgliedschaft" legen Sie fest:

- **Standard oder Mit Bestätigung**: "Standard" macht die Mitgliedschaft sofort aktiv, "Mit Bestätigung" legt sie als ausstehend an.
- **Anwenden auf**: Die Option mit dem Titel der Durchführung und dem Zusatz "und enthaltene Elemente" nimmt die Person in die ganze Durchführung auf. Mit "einzelne Elemente" wählen Sie einen Teilbereich, zum Beispiel ein Modul.

Im letzten Schritt "Benachrichtigung" ist der Schalter "E-Mail-Benachrichtigung" eingeschaltet. Soll die Person keine E-Mail erhalten, schalten Sie ihn dort aus.

Für ein einzelnes Element gibt es einen zweiten Weg: Im Tab "Struktur" öffnet der Eintrag "Mitgliederverwaltung" im Menü der 3 Punkte das Element mit seinem Tab "Mitglieder". Dort steht derselbe Assistent zur Verfügung.

Mehr zum Tab "Mitglieder" finden Sie im Benutzerhandbuch unter:<br>
[Tab Mitglieder >](../../manual_user/area_modules/Course_Planner_Implementations/Members.de.md#tab_members)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Schritt 10: Nächste Durchführung als Kopie {: #copy}

Den Lehrgang im nächsten Herbst bauen Sie nicht neu, Sie kopieren die bestehende Durchführung. Die Aktion "Element kopieren" finden Sie im Menü der 3 Punkte in der Liste der Durchführungen:<br>
`Course Planner > Produkte > "Titel des Produkts" > Tab "Durchführungen" > 3 Punkte > Element kopieren`<br>
Dasselbe Menü gibt es unter `Course Planner > Durchführungen`. Im Menü oben rechts in der geöffneten Durchführung fehlt der Eintrag.

Der Assistent "Element kopieren" übernimmt die ganze Struktur. Im Schritt "Allgemeine Einstellungen" geben Sie Titel und Kennzeichen der neuen Durchführung ein und wählen, was mitkommt:

| Feld | Auswahl |
|---|---|
| Kursinhalt | "Kopieren", "Wiederverwenden" oder "Nicht kopieren" |
| Eigenständige Termine | "Kopieren" oder "Nicht kopieren" |
| To-dos | "Standard", "Nur To-dos" oder "Nicht kopieren" |
| Raumplanung | "Kopieren" oder "Nicht kopieren" |
| Betreuer:innen | "Standard", "Nur Mitgliedschaft" oder "Nicht kopieren" |
| Klassenlehrer:innen / Kursbesitzer:innen / Elementbesitzer:innen | "Inklusive Mitgliedschaft" oder "Nicht kopieren" |

Teilnehmer:innen übernimmt die Kopie nie, die neue Durchführung startet ohne sie. Bei "Kursinhalt" verwendet "Kopieren" ein Kurstemplate wieder oder kopiert einen Kurs ohne Template. "Wiederverwenden" teilt den Kurs mit der bisherigen Durchführung. Termine der neuen Durchführung liegen dann im selben Kurs wie die der bisherigen.

Im Schritt "Übersicht Elemente" verschieben Sie mit dem Button "Alle Daten schieben" alle Datumsangaben gemeinsam, zum Beispiel um ein Jahr. Im Dialog wählen Sie unter "Verschiebung nach" ein neues "Datum" oder eine Anzahl "Tage". Hat die Vorlage keinen Durchführungszeitraum, zeigt "Bezugsdatum (frühestes)" keinen Wert, und Sie verschieben mit "Tage". Hat die Durchführung Angebote, folgt ein Schritt "Angebote".

Planen Sie viele Durchführungen auf einmal, legen Sie sie alternativ mit dem Excel-Import an. Organisationen, Elementtypen und Fachbereiche müssen dafür bereits bestehen. Wie das geht, zeigt das Benutzerhandbuch unter:<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../course_planner_courses/course_planner_courses.de.md)<br>
[Course Planner: Übersicht >](../../manual_user/area_modules/Course_Planner/index.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Course Planner: Durchführungen >](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md)

**Weiterführend**<br>
[Course Planner: Produkte >](../../manual_user/area_modules/Course_Planner_Products.de.md)<br>
[Course Planner: Termine >](../../manual_user/area_modules/Course_Planner_Events.de.md)<br>
[Course Planner: Reports >](../../manual_user/area_modules/Course_Planner_Reports/index.de.md)

[zum Seitenanfang ^](#plan_and_run_curriculum_with_course_planner)
