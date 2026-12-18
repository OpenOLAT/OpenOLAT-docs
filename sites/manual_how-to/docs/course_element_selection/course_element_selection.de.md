# Wie verwende ich den Kursbaustein Auswahl? {: #how_do_i_use_course_element_selection}

Diese Anleitung zeigt Ihnen, wie Sie in Ihrem Kurs den Teilnehmer:innen eine Wahlmöglichkeit zwischen verschiedenen Pflicht-Kursbausteinen einrichten.

!!! tip "Tipp"

    Wenn die Teilnehmer:innen keine Pflicht-Kursbausteine erledigen sollen, sondern grundsätzlich freie Wahl haben, wählen Sie im Tab "Lernpfad" bei "Durchführung" die Option "Freiwillig". Den Tab "Lernpfad" und den Kursbaustein "Auswahl" gibt es nur in Lernpfadkursen:<br>
    `Kurs > Administration > Kurseditor > "Kursbaustein" > Tab "Lernpfad"`

## Welche Art Auswahl sollen die Kursteilnehmer:innen treffen können? {: #examples}

* Wahl zwischen verschiedenen Pflichtaufgaben
    - Die Teilnehmer:innen sollen x aus y Aufgaben erledigen müssen.
    - Typischerweise soll der gleiche Aufgabentyp (Kursbaustein-Typ) mehrfach angeboten werden.
    - Bei gleichem Aufgabentyp mit je gleicher Punktzahl kann die individuelle Aufgabenwahl auf faire Art für die Gesamtbewertung des Kurses berücksichtigt werden.
* Wahl zwischen verschiedenen Vertiefungsthemen
    - Die Kursteilnehmer:innen sollen 1 oder mehrere Themen bearbeiten müssen, aber selbst aus einer vorgegebenen Auswahl ein oder mehrere Themen wählen können.
    - Wurde das Vertiefungsthema gewählt, kann es durch die Kursteilnehmer:innen nicht mehr gewechselt werden. (Lediglich Betreuer:innen können dies noch.)
* Wahl zwischen verschiedenen komplexeren Arbeitsaufträgen (Projektarbeiten) innerhalb eines Kurses
    - Unterhalb des Kursbausteins "Auswahl" werden in Strukturbausteinen oder mit Kursbausteinen "Aufgabe" ganze Pakete mit Arbeitsaufträgen und Material bereit gestellt.
    - Die Kursteilnehmer:innen können ein Thema wählen, das sie dann bearbeiten müssen.
    - Jedem/jeder Kursteilnehmer:in werden dann **nur** diejenigen Kursbausteine im Kursmenü angezeigt, die zum gewählten Thema gehören. 



##  Voraussetzung

Der Kursbaustein "Auswahl" wird innerhalb eines OpenOlat-Kurses eingebunden. Wenn Sie noch keinen Kurs erstellt haben, steht im Kapitel "[Wie erstelle ich meinen ersten OpenOlat-Kurs](../my_first_course/my_first_course.de.md)", wie Sie vorgehen müssen, bevor Sie mit Hilfe der folgenden Anleitung diesen Kursbaustein einfügen.


## Schritt 1: Kurseditor öffnen und Kursbaustein "Auswahl" einfügen 

a) Gehen Sie in den **Autorenbereich** und suchen Sie dort den Kurs, in den der Kursbaustein "Auswahl" eingefügt werden soll.


b) Öffnen Sie den gewünschten Kurs im Kurseditor: `Kurs > Administration > Kurseditor`. Im Kurseditor bearbeiten Sie die Struktur des Kurses, also seine Kursbausteine und deren Konfiguration. Die Teilnehmenden sehen Ihre Änderungen erst, wenn Sie den Kurs publizieren, siehe Schritt 4.

c) Wählen Sie die Stelle im Kursmenü, an der der Baustein hinzugefügt werden soll. Kursbausteine werden immer unterhalb des aktuell ausgewählten Kursbausteins eingefügt. 

d) Klicken Sie in der Kopfzeile des Editors auf **"Kursbausteine einfügen"** und wählen Sie im Popup mit der Auswahlliste den Kursbaustein "Auswahl". Alternativ tippen Sie den Namen des Kursbausteins in das Feld "Quick-Add" daneben und wählen ihn aus der Vorschlagsliste.

Damit ist der Kursbaustein schon dem Kurs hinzugefügt.

e) Vergeben Sie nun noch einen passenden **Titel** im Tab "Titel und Beschreibung" und speichern Sie den Kursbaustein.  

!!! tip "Tipp"

    Wenn Sie den Kurseditor bereits jetzt schliessen, wird im Kursmenü der Kursbaustein zwar angezeigt, aber er ist noch unvollständig. Es fehlen noch die Kursbausteine, aus denen die Kursteilnehmer:innen auswählen sollen. Diese Kursbausteine müssen Sie als Autor:in noch bereit stellen. Es erscheint ein entsprechender Warnhinweis.

[zum Seitenanfang ^](#how_do_i_use_course_element_selection)

---

## Schritt 2: Die wählbaren Kursbausteine zur Verfügung stellen  

a) Fügen Sie die Kursbausteine, die Sie zur Auswahl anzeigen wollen, einzeln ein: Klicken Sie in der Kopfzeile des Editors auf **"Kursbausteine einfügen"** und wählen Sie im Popup mit der Auswahlliste einen Kursbaustein, oder nutzen Sie das Feld "Quick-Add". Wiederholen Sie den Schritt für jeden weiteren Kursbaustein.

b) Ziehen Sie im Kursmenü nacheinander die Kursbausteine mit gedrückter Maustaste auf den Auswahl-Kursbaustein. Dadurch werden sie dem Auswahl-Kursbaustein untergeordnet. Die später für die Teilnehmer:innen verfügbare Auswahl bezieht sich auf diese untergeordneten Kursbausteine.

**Beispiel: Für die Teilnehmer:innen stehen später 4 Kursbausteine zur Auswahl**

![Kursmenü mit dem Baustein Auswahl und den vier untergeordneten Bausteinen Dateidiskussion 1 bis 4](assets/selection_authoring2_v1_de.png){ class="shadow lightbox" title="Kursmenü im Kurseditor" }  

[zum Seitenanfang ^](#how_do_i_use_course_element_selection)

---

## Schritt 3: Konfiguration des Kursbausteins "Auswahl"  

a) Wählen Sie links im Kursmenü den Kursbaustein "Auswahl" und bestimmen Sie nacheinander in den zugehörigen Tabs die Konfiguration.

b) Im Tab "Konfiguration" bestimmen Sie, wie viele der untergeordneten Kursbausteine die Kursteilnehmer:innen später auswählen müssen.

**Beispiel: Die Kursteilnehmer:innen müssen 2 der 4 angebotenen Kursbausteine "Dateidiskussion" auswählen und bearbeiten**

![Feld "Auswahl pro Teilnehmer:in" mit dem Wert 2 im Kursbaustein Auswahl](assets/selection_authoring_tab_config_v1_de.png){ class="shadow lightbox" title="Tab Konfiguration im Kurseditor" }  

Im Kurs wählen die Teilnehmer:innen ihre beiden Kursbausteine im Kursbaustein "Auswahl". Nach der Wahl fügt OpenOlat die gewählten Kursbausteine in ihr Kursmenü ein. Das Kursmenü unterhalb des Kursbausteins "Auswahl" ist so für jede Person individuell: Es zeigt nur die Kursbausteine, die sie gewählt hat.<br> 
Siehe [Der Kursbaustein "Auswahl", Abschnitt "Auswahl treffen"](../../manual_user/learningresources/Course_Element_Selection.de.md#selection_participant) 


!!! info "Hinweis zur Konfiguration der untergeordneten Kursbausteine"

    In den untergeordneten Kursbausteinen ist im Tab "Lernpfad" bei "Durchführung" jeweils die Option "Ausgenommen" voreingestellt und kann nicht geändert werden. Ein ausgenommener Kursbaustein erscheint nicht im Kursmenü der Teilnehmer:innen. Erst wenn eine Person ihn im Kursbaustein "Auswahl" wählt, fügt OpenOlat ihn in ihr Kursmenü ein.
    Siehe [Der Kursbaustein "Auswahl", Abschnitt "Auswahl einrichten"](../../manual_user/learningresources/Course_Element_Selection.de.md#selection_setup)


c) Abschliessend muss der Kurs **publiziert** und der Kurseditor geschlossen werden, damit die Änderungen sichtbar werden. 

[zum Seitenanfang ^](#how_do_i_use_course_element_selection)

---

## Schritt 4: Kurs publizieren und Kurs-Status auf "Veröffentlicht" ändern  

Gehen Sie dazu vor, wie in ["Wie erstelle ich meinen ersten OpenOlat-Kurs"](../my_first_course/my_first_course.de.md) beschrieben.

Der Kursbaustein "Auswahl" ist nun eingebunden und Teilnehmende können aus mehreren Kursbausteinen selbst Pflicht-Bausteine wählen.

[zum Seitenanfang ^](#how_do_i_use_course_element_selection)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../my_first_course/my_first_course.de.md)<br>
[Kursbaustein "Auswahl" >](../../manual_user/learningresources/Course_Element_Selection.de.md)

[Zum Seitenanfang ^](#how_do_i_use_course_element_selection)

---

