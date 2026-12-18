# Wie erstelle ich eine Formular-Lernressource? {: #create_form}

## 1. Was ist in OpenOlat ein Formular? {: #step1}

Ein OpenOlat-Formular ist eine Seite, die von Benutzer:innen interaktiv ausgefüllt werden kann. Typischerweise sind Fragen zu beantworten, indem etwas angekreuzt wird oder eine Antwort als Text eingegeben wird.

Die Angaben können anonym oder personenbezogen gespeichert werden.

Berechtigte Personen haben Zugriff auf die gemachten Angaben und können Auswertungen abrufen.

Formular-Lernressourcen erstellen Personen mit der Rolle Autor:in im Autorenbereich.

---

## 2. Kursbaustein und Lernressource {: #step2}

Ein OpenOlat-Kurs ist aus Kursbausteinen zusammengesetzt. Die meisten Kursbausteine sind Behälter, in die eine Lernressource eingefügt wird.

![Kurs aus drei Kursbausteinen, der Kursbaustein vom Typ Formular enthält die Formular-Lernressource](assets/grafik_kurs_formular_v1_de.png){ width=300px class="lightbox" title="Kursbaustein und Lernressource" }

In dieser Anleitung wird die Erstellung der Formular-**Lernressource** beschrieben.
Für die Verwendung der Lernressource in verschiedenen Kursbausteinen gibt es weitere Anleitungen.

!!! note "Hinweis"

    Es gibt eine Lernressource "Formular" und einen Kursbaustein "Formular". Die Lernressource ist das Formular, der Kursbaustein bindet es in einen Kurs ein. Eine Formular-Lernressource kann in OpenOlat an unterschiedlichen Stellen verwendet werden (siehe nächster Abschnitt).

    In früheren OpenOlat-Versionen wurden Formular-Lernressourcen als **Fragebogen** bezeichnet. Sie basierten auf dem Standard QTI 1.2, der inzwischen nicht mehr unterstützt wird.


[Zum Seitenanfang ^](#create_form)

---

## 3. Wo werden Formular-Lernressourcen verwendet?  {: #step3}

![Eine Formular-Lernressource in den Kursbausteinen Formular, Umfrage und Bewertung, in einer Portfoliovorlage und stand-alone](assets/grafik_5_formulare_v1_de.png){ width=400px class="lightbox" title="Verwendungsorte einer Formular-Lernressource" }

a) Formular-Lernressource im **Kursbaustein Formular**

b) Formular-Lernressource im **Kursbaustein Umfrage**

c) Formular-Lernressource im **Kursbaustein Bewertung**

d) Formular-Lernressource **im Portfolio**

e) Formular-Lernressource **Stand-alone**


[Zum Seitenanfang ^](#create_form)

---

## 4. Was kann ein Formular?  {: #step4}

<h3> a) Wie sieht ein Formular aus?</h3>

In Formularen stehen verschiedene Fragetypen zur Verfügung: 

* Rubrik 
* Einzelauswahl
* Mehrfachauswahl
* Textblock
* Datum / Zeit
* Datei hochladen

Eine Rubrik ist ein Raster aus Zeilen und Spalten: Die Zeilen tragen die Kriterien oder Aussagen, die Spalten die Stufen einer gemeinsamen Bewertungsskala. Ein Textblock ist ein Eingabefeld, in das die Teilnehmenden ihre Antwort schreiben.

Je nach Zielsetzung können damit Formulare ganz unterschiedlich gestaltet werden. Hier ein Beispiel in der Teilnehmeransicht:

![Formular mit zwei Rubriken zur Unterrichtsbeurteilung, zwei Texteingabefeldern und den Feldern Vorname und Nachname](assets/formular_dozentenbeurteilung_v1_de.png){ class="shadow lightbox" title="Formular in der Teilnehmeransicht" }

<br>

<h3> b) Woraus besteht ein Formular?</h3>	

Jedes Formular besteht aus einer Seite mit einer oder mehreren Fragen bzw. anderen Elementen (z.B. Titel). Die einzelnen Elemente können im Editor angewählt und dann bearbeitet werden. Teilweise wird ein Popup (Inspektor-Fenster) mit Einstellmöglichkeiten dazu angezeigt.

![Rubrik im Formulareditor mit geöffnetem Inspektor-Fenster für Typ, Schritte und Pflicht, darüber das Menü Administration des Formulars mit markiertem Eintrag Formulareditor](assets/formular_dozentenbeurteilung_editor_v2_de.png){ class="shadow lightbox" title="Rubrik-Element im Formulareditor · 2026.09.28" }

<br>

<h3> c) Wie funktioniert ein Formular? </h3>

Wenn Teilnehmende eine Antwort in das Formular eingegeben haben, werden die Eingaben pro Teilnehmer:in gespeichert.<br>
Ausnahme: Es wurde eine anonyme Umfrage erstellt.

Die Antworten können von berechtigten Personen eingesehen werden.<br>
Wer berechtigt ist, kann konfiguriert werden, siehe [8. Formulare konfigurieren](#step8).

Klicken Betreuer:innen im Kurs auf den Kursbaustein "Formular", sehen sie nicht das Formular wie die Teilnehmenden, sondern die Liste der Teilnehmer:innen mit Status und Abgabedatum. Der Status zeigt, wie weit jemand ist: "Nicht gestartet", "Gestartet" oder "Ausgefüllt". Die Spalte "Anmeldename" sehen in der Voreinstellung nur Personen mit einer Systemrolle wie Autor:in oder Administrator:in, Betreuer:innen ohne eine solche Rolle sehen sie nicht. Welche Rollen den Anmeldenamen sehen, legt die Administration von OpenOlat fest. Aus der Liste öffnen Betreuer:innen die einzelnen Formulare, mit "Daten exportieren" laden sie die Angaben herunter.<br>

![Betreuende sehen im Kursbaustein Formular die Liste der Teilnehmer:innen mit Status und Abgabedatum und laden die Angaben mit Daten exportieren herunter](assets/formular_dozentenbeurteilung_tn_b_v2_de.png){ class="shadow lightbox" title="Kursbaustein Formular aus Sicht der Betreuenden · 2026.11.27" }

!!! info "Frageregeln"

    Eine **Verzweigung** ist über **Frageregeln** ebenfalls möglich: "Wenn Frage xy so beantwortet, dann ..."

    Sie finden das Icon zur Erstellung der Regeln in der Kopfzeile des Formulareditors.

    ![Symbol Frageregeln in der Kopfzeile des Formulareditors, rechts neben dem Menü Administration des Formulars](assets/formular_frageregeln1_v2_de.png){ class="shadow lightbox" title="Kopfzeile des Formulareditors · 2026.11.10" }


[Zum Seitenanfang ^](#create_form)

---

## 5. Formulare erstellen/editieren  {: #step5}

Eine Formular-Lernressource gestalten Sie im Formulareditor. Sie öffnen ihn von verschiedenen Stellen aus:

<h3>a) Autorenbereich > neues Formular erstellen</h3>

Sie können eine Formular-Lernressource direkt im Autorenbereich erstellen und ihre Elemente im Formulareditor hinzufügen, ganz ohne Kurs. Anschliessend können Sie beim Editieren eines Kurses auf diese vorbereitete Formular-Lernressource zugreifen und sie in einen Kursbaustein einbinden.

![Menü Erstellen im Autorenbereich mit markiertem Eintrag Formular, links daneben der Button Datei importieren](assets/formular_lernressource_neu_v2_de.png){ class="shadow lightbox" title="Autorenbereich · 2026.11.10" } 

<br>

<h3>b) Autorenbereich > Tab "Meine Einträge" > vorhandenes Formular wählen > Formulareditor</h3>

Besteht die Formular-Lernressource schon, ist aber noch leer? Da wir dann eine Formular-**Lernressource** editieren, ist sie im Autorenbereich unter dem Tab "Meine Einträge" zu finden. (Unter "Meine Kurse" werden nur Kurse aufgeführt.) Nutzen Sie zur Suche in grossen Datenbeständen die Filter.

Zum Editieren klicken Sie auf den Titel und öffnen dann `Formular > Administration > Formulareditor`. Alternativ wählen Sie im Menü mit den 3 Punkten am Ende der Zeile den Eintrag "Formulareditor".

![Tab Meine Einträge mit dem Filter Typ Formular, das Menü unter den 3 Punkten einer Zeile ist geöffnet und der Eintrag Formulareditor markiert](assets/formular_lernressource_editieren_v2_de.png){ class="shadow lightbox" title="Tab Meine Einträge im Autorenbereich · 2026.09.28" } 

<br>

<h3>c) Kurs > Administration > Kurseditor > Kursbaustein > Tab für Lerninhalt (z.B. Tab "Umfrage") > Buttons "Auswählen", "Erstellen" und "Import" </h3>

Wenn Sie im Kurseditor einen Kursbaustein eingefügt haben (z.B. den Kursbaustein "Umfrage"), dann muss dort unter dem Tab "Umfrage" eine Lernressource eingefügt werden. Beim Kursbaustein "Formular" heisst dieser Tab "Formular". Solange keine Lernressource gewählt ist, zeigt der Tab "Noch keine Umfrage ausgewählt". Mit "Auswählen" wählen Sie eine vorhandene Formular-Lernressource im Dialog "Formular auswählen", siehe [Lernressource auswählen](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource). Mit "Import" bringen Sie eine als ZIP-Datei exportierte Formular-Lernressource ein. Ist keine Formular-Lernressource vorbereitet, erstellen Sie mit "Erstellen" direkt hier eine neue.

![Ohne ausgewähltes Formular bietet der Tab Umfrage die drei Wege Auswählen, Erstellen und Import](assets/kurseditor_umfrage_ohne_formular_v3_de.png){ class="shadow lightbox" title="Kursbaustein Umfrage ohne Formular · 2026.12.17" } 

<br>

<h3>d) Kurs > Administration > Kurseditor > Kursbaustein > Tab für Lerninhalt > Button "Lernressource bearbeiten"</h3>

Ist bereits eine Formular-Lernressource in den Kursbaustein eingebunden, öffnen Sie sie im Kurseditor mit dem Button "Lernressource bearbeiten". In der geöffneten Lernressource wählen Sie `Formular > Administration > Formulareditor`. Hat das Formular noch keinen Inhalt, führt auch der Button "Formulareditor" auf der leeren Seite dorthin.

![Tab Umfrage mit eingebundenem Formular und markiertem Button Lernressource bearbeiten](assets/kurseditor_umfrage_formular_bearbeiten_v2_de.png){ class="shadow lightbox" title="Kursbaustein Umfrage mit Formular · 2026.11.10" } 


!!! tip "Tipp"

    Da die Lernressource Formular sehr unterschiedlich verwendet werden kann, ist es sinnvoll, schon beim Titel die spätere Verwendung zu berücksichtigen, zum Beispiel mit einem passenden Kürzel am Anfang. Das erleichtert später das Auffinden und Zuordnen.

!!! tip "Tipp"

    Wenn Sie im Autorenbereich eine ganz neue Formular-Lernressource erstellen, führt OpenOlat Sie nach der Eingabe des Titels zu den Einstellungen der Lernressource, Tab "Metadaten".
    Hier können Sie gleich Einstellungen festlegen, zum Beispiel eine Lizenz hinterlegen. Sie können aber auch später jederzeit wieder darauf zugreifen. Mehr dazu unter [8. Formulare konfigurieren](#step8).

!!! info "Wichtig"

    Wurde ein Formular bereits benutzt (von Teilnehmenden geöffnet oder ausgefüllt), bestehen Einschränkungen bei der Bearbeitung. (Siehe unten: [9. Formulare ändern](#step9))


[Zum Seitenanfang ^](#create_form)

---

## 6. Formulare im Editor gestalten  {: #step6}

Sobald Sie über `Formular > Administration > Formulareditor` den Formulareditor geöffnet haben, sehen Sie das vorgegebene **Layout** mit einer Spalte. Über den Button "Neues Layout einfügen" fügen Sie weitere Layouts ein. <br>
Ein Layout meint hier ein **Raster**. Sie können mehrere solcher Layouts hintereinander einfügen.

![Neues Formular im Formulareditor mit dem vorgegebenen einspaltigen Layout, markiert sind der Eintrag Formulareditor in der Krümelnavigation und der Button Neues Layout einfügen](assets/formular_editor_1_v2_de.png){ class="shadow lightbox" title="Neue Formular-Lernressource im Formulareditor · 2026.09.28" } 
![Button Neues Layout einfügen mit geöffneter Auswahl von neun Layouts](assets/formular_editor_3_v2_de.png){ class="shadow lightbox" title="Layoutauswahl im Formulareditor · 2026.11.10" } 

<br>

In die Felder des Layouts fügen Sie nun die Inhalte ein, zum Beispiel Titel, Texte und Einzelauswahl.

Wenn Sie das Layout nachträglich ändern wollen, klicken Sie auf das kleine Zahnrad am Layout. Im Inspektor wählen Sie im Tab "Layout" eine andere Vorlage.

![Zahnrad eines zweispaltigen Layouts öffnet den Inspektor mit dem Tab Layout zum Austauschen der Vorlage](assets/formular_editor_4_v2_de.png){ class="shadow lightbox" title="Tab Layout im Formulareditor · 2026.11.10" } 

<br>

Fügen Sie nun Titel, Texte und die verschiedenen Fragen hinzu. Starten Sie am besten mit einem Titel und einem kurzen Einstiegstext im Element "Text", der die Teilnehmenden informiert. Anders als der Fragetyp "Textblock" zeigt das Element "Text" nur Text an, ohne Eingabefeld.

![Fenster Inhalt hinzufügen mit den Gruppen Text, Fragetypen, Organisatorisch, Medien und Andere & Design](assets/formular_editor_6_v2_de.png){ class="shadow lightbox" title="Fenster Inhalt hinzufügen im Formulareditor · 2026.11.09" } 

<br>

Klicken Sie jeweils im Feld des Layouts auf "Inhalt hinzufügen" und verwenden Sie dann die angebotenen Optionen.<br>
Zum Beispiel für ein "Titel"-Element.

![Titel-Element mit Text im Formular, im Fenster Titel die Auswahl der Grösse](assets/formular_editor_8_v2_de.png){ class="shadow lightbox" title="Titel-Element im Formulareditor · 2026.11.10" } 

Bei einem "Rubrik"-Element sind die Optionen wesentlich vielfältiger. Es gilt aber immer das gleiche Vorgehensprinzip:

* Wählen Sie ein Element.
* Die angezeigten Optionen gelten für das aktuell selektierte Element.

Beim Rubrik-Element zeigt der Inspektor die Tabs "Generell", "Erweitert", "Stil" und "Layout". Im Tab "Generell" legen Sie unter anderem "Typ", "Schritte" und "Pflicht" fest, im Tab "Erweitert" den Namen der Rubrik, den "Skalentyp" und die Wertebereiche. Alle Optionen beschreibt die Seite [Das Formular-Element Rubrik](../../manual_user/learningresources/Form_Element_Rubric.de.md).

![Rubrik mit drei Fragen in Bearbeitung, daneben das Fenster Rubrik mit den Tabs Generell, Erweitert, Stil und Layout und Optionen wie Typ, Schritte und Pflicht](assets/formular_editor_11_v2_de.png){ class="shadow lightbox" title="Optionen eines Rubrik-Elements · 2026.11.10" } 

<br>

<h3>Editieren beenden </h3>

* Wiederholen Sie den Vorgang, bis das Formular fertiggestellt ist.
* Alternativ zum Button "Inhalt hinzufügen" können Sie auch bei einem bereits hinzugefügten Inhalt auf das Icon mit den 3 Punkten klicken und dann "Davor hinzufügen" oder "Danach hinzufügen" wählen. Sie sehen wieder die Auswahl aller Elemente. 
* Falls Sie wiederkehrende Elemente verwenden wollen, können Sie diese auch duplizieren.
* Wollen Sie die Reihenfolge der Elemente ändern, können Sie diese einfach per drag and drop verschieben.

Wenn Sie fertig sind **schliessen Sie den Editor indem Sie auf den Titel des Formulars in der Krümelnavigation klicken**. Das Formular ist jetzt gespeichert und Sie sehen das Formular aus der Perspektive der Teilnehmenden.


[Zum Seitenanfang ^](#create_form)

---

## 7. Formulare testen  {: #step7}

Um als Autor:in ein Formular zu testen, wählen Sie im Menü "Rolle" unter "Wechseln zu" die "Teilnehmer:innenansicht":

![Menü Rolle mit dem Eintrag Teilnehmer:innenansicht unter Wechseln zu](assets/formular_rollenwechsel_v2_de.png){ class="shadow lightbox" title="Rollenwechsel in der Formular-Lernressource · 2026.11.10" } 

<br>

!!! warning "Eingeschränkte Bearbeitungsmöglichkeit nach Datenerfassung"

    Wenn andere (Nicht-Besitzer:innen) testen, werden deren eingegebene Daten gespeichert und ein Formular ist danach nur noch eingeschränkt änderbar. So ist eine nachträgliche Manipulation ausgeschlossen.

    Das gilt auch für Sie als Besitzer:in: Öffnen Sie im Kurs unter `Rolle > Wechseln zu > Teilnehmer:innenansicht` einen Kursbaustein "Umfrage", ist das Formular danach nur noch eingeschränkt änderbar, auch wenn Sie nichts eingeben. Der Formulareditor zeigt dann die Meldung "Die Ressource wird bereits verwendet. Die Bearbeitung ist beschränkt." Eingeschränkt heisst: Elemente lassen sich nicht mehr hinzufügen, duplizieren, löschen oder verschieben. Öffnen Sie den Kursbaustein dagegen ohne Rollenwechsel in Ihrer Rolle "Besitzer:in", sehen Sie in der Voreinstellung die Resultate der Umfrage, und das Formular bleibt frei bearbeitbar.

    Ist die Bearbeitung bereits beschränkt, weil andere oder Sie selbst das Formular als Teilnehmer:in geöffnet haben, erstellen Sie eine Kopie der Lernressource unter `Formular > Administration > Kopieren`, ändern die Kopie und binden sie in einen neuen Kursbaustein ein.

<br>

!!! tip "Tipp, wenn ein 'Nicht zugänglich' erscheint"

    Wenn Sie als Autor:in einen Kurs publiziert haben und ihn danach aufrufen, kann es vorkommen, dass der Kursbaustein mit der Formular-Lernressource nicht zugänglich ist.

    Oft liegt es daran, dass Autor:innen das Formular gemäss der voreingestellten Konfiguration nicht selbst ausfüllen dürfen, weil sie Besitzer:innen, aber keine Teilnehmenden sind. Im Kursbaustein "Umfrage" zum Beispiel ist im Tab "Umfrage" unter "Teilnahme durch" nur die Rolle "Teilnehmer:innen" voreingestellt. Besitzer:innen sehen dort die Resultate, wenn sie unter "Resultate sichtbar für" ausgewählt sind, wie in der Voreinstellung. Sonst ist der Kursbaustein für sie nicht zugänglich.

    Mit dem Wechsel zur "Teilnehmer:innenansicht" im Menü "Rolle" des Kurses umgehen Sie dies. Beachten Sie dabei die Warnung oben: Danach ist das Formular nur noch eingeschränkt änderbar.


[Zum Seitenanfang ^](#create_form)

---

## 8. Formulare konfigurieren  {: #step8}

<h3>Wo werden Konfigurationen vorgenommen?</h3>

Schon beim Erstellen einer neuen Formular-Lernressource gelangen Sie nach der Angabe eines Titels zu den Einstellungen. Sie können dort die Lernressource konfigurieren.
Oft überspringt man diese Eingabefelder zunächst. Die Einstellungen können jederzeit wieder aufgerufen werden und bearbeitet werden.

Auch beim Erstellen der Fragen haben Sie Einstellungen vorgenommen. Sie haben einzelne Fragen konfiguriert. Die Konfigurationen können also auf unterschiedlichen Ebenen vorgenommen werden:

![Konfiguration auf vier Ebenen: Kurs, Kursbaustein, Lernressource Formular und einzelne Frage](assets/grafik_konfigurationsebenen_v1_de.png){ width=450px class="lightbox" title="Ebenen der Konfiguration" }


**Konfiguration des Kurses:**<br>
`Kurs > Administration > Einstellungen`

**Konfiguration des Kursbausteins:**<br>
`Kurs > Administration > Kurseditor > "Kursbaustein" > Tabs des Kursbausteins`

**Konfiguration der Lernressource:**<br>
`Formular > Administration > Einstellungen`

**Konfiguration einer Frage:**<br>
Öffnen Sie das Formular im Formulareditor: `Formular > Administration > Formulareditor`. Mit Klick auf ein Element wechseln Sie in den Editiermodus, und die zugehörigen Optionen erscheinen.

<br>

<h3>Was kann konfiguriert werden?</h3>

Eine vollständige Aufzählung aller Konfigurationsmöglichkeiten über alle Ebenen hinweg wäre an dieser Stelle zu umfangreich. Die wichtigsten Möglichkeiten betreffen

* das Aussehen des Formulars und der Fragen
* wer das Formular ausfüllen darf
* in welchem Zeitraum das Formular ausgefüllt werden kann
* ob die Angaben anonym erfasst werden oder personalisiert 
* wer die Eintragungen und Auswertungen sehen darf
* ...

!!! info "Anonym oder personalisiert?"

    Sie können Formulare anonym oder mit Angabe des Namens ausfüllen lassen.
    Standardmässig erfasst ein Formular keine personalisierten Angaben. Mit dem Element "[Angaben zur befragten Person](../../manual_user/learningresources/Form_Elements/index.de.md#form_element_info)" ist das Formular nicht mehr anonym, und Sie werten die Antworten personenbezogen aus.
    ![Fenster Inhalt hinzufügen mit markiertem Element Angaben zur befragten Person in der Gruppe Organisatorisch](assets/formular_editor_12_v2_de.png){ class="shadow lightbox" title="Element Angaben zur befragten Person im Formulareditor · 2026.11.09" } 


!!! tip "Hinweis zur Freigabe"

    Wenn Sie das Formular in Kursbausteinen verwenden wollen, brauchen Sie den Tab "Freigabe" der Lernressource Formular **nicht** weiter einzurichten. Die Einrichtung des Tabs "Freigabe" ist vorrangig relevant, wenn Sie die Lernressource stand-alone verwenden wollen.

!!! tip "Zu beachten, wenn der Lernpfad verwendet wird"

    Verwenden Sie den Lernpfad? Wenn ja, achten Sie darauf, dass nicht die Konfiguration vorhergehender Kursbausteine oder des obersten Kursknotens die Bearbeitung unerwünscht einschränkt. Z.B. durch sequenzielle Lernschritte oder wenn der vorhergehende Kursbaustein zwingend abgearbeitet werden muss, bevor man zum Formular gelangt.


[Zum Seitenanfang ^](#create_form)

---


## 9. Formulare ändern  {: #step9}

Sobald eine Formular-Lernressource in einen Kursbaustein eingebunden wurde und eine Teilnehmer:in das Formular ausgefüllt hat, existieren Daten.
Das heisst aber auch, dass das Formular nach der ersten Benutzung nicht mehr verändert werden darf. Das würde sonst beliebige nachträgliche Manipulationen ermöglichen.

**Sobald ein Formular im Kurs eingebunden und aufgerufen wurde, kann das Formular deshalb nur noch eingeschränkt geändert werden.**

**Nicht mehr möglich** ist z.B. das Ergänzen von weiteren Fragen oder Frageregeln.

**Möglich** ist z.B. noch die Änderung des Namens einer Rubrik:

* Klicken Sie im Formulareditor die betreffende Rubrik an, um sie zu editieren.
* Wählen Sie im Inspektor-Popup den Tab "Erweitert".
* Ändern Sie im Feld "Name" den Namen der Rubrik. Ebenfalls änderbar bleiben "Anzeige des Namens", "Positive Bewertung" und die Wertebereiche "Ungenügend", "Neutral" und "Gut". Das Feld "Skalentyp" ist gesperrt.

![Meldung zur beschränkten Bearbeitung, im Tab Erweitert der Rubrik ist das Feld Name markiert](assets/formular_eingeschr_bearbeitung_v2_de.png){ class="shadow lightbox" title="Formulareditor bei bereits verwendetem Formular · 2026.11.10" }


[Zum Seitenanfang ^](#create_form)

---

## Beispiele

### Beispiel 1: Umfrage zur Unterrichtsqualität {: #example1}

Merkmale:

* oft Einzelauswahl, um zu einer eindeutigen Stellungnahme zu nötigen
* anonym
* das Beispiel unten nutzt Rubriken vom Typ "Diskret mit Slider"

![Fragen mit Schiebereglern von kaum bis sehr und ein Texteingabefeld für vermisste Themen](assets/form_example1_v1_de.png){ class="shadow lightbox" title="Beispiel Umfrage zur Unterrichtsqualität" }

[OpenOlat-Lernressource zum Download](assets/OOAcademy_FB_V1.zip)

---

### Beispiel 2: Mitarbeiterbefragung {: #example2}

Merkmale:

* personalisiert
* oft Texteingabe, z.B. persönliche Ziele der Mitarbeitenden
* weniger Fragen mit Antwort richtig / falsch

---

### Beispiel 3: Umfrage zur Kundenzufriedenheit {: #example3}

Merkmale:

* oft Ampelsystem, da es die Beantwortung vereinfacht und wenig Aufwand für Kund:innen bedeutet

---

### Beispiel 4: Beurteilung der mündlichen Präsentation in Englisch {: #example4}

Merkmale:

* personalisiert
* themenunabhängige Beurteilungskriterien
* Formularoptionen müssen für die beurteilenden Prüfer:innen schnell erfassbar sein

![Rubrik mit den Stufen Sehr gut bis Benötigt Verbesserung und einer Beschreibung der Kriterien je Stufe](assets/form_example4_v1_de.png){ class="shadow lightbox" title="Beispiel Beurteilung einer Präsentation" }

[OpenOlat-Lernressource zum Download](assets/Muendliche_Praesentation__Beurteilung.zip)

---

### Beispiel 5: Rubrik im Peer Review {: #example5}

Merkmale:

* Formular enthält (ausser Titel u.ä) meist nur 1 Rubrik-Element

![Rubrik mit einer Skala von -- bis ++ und einem Kommentarfeld pro Frage](assets/form_example5_v1_de.png){ class="shadow lightbox" title="Beispiel Formular zum Peer-Review" }

[OpenOlat-Lernressource zum Download](assets/Musterformular_PeerReview.zip)

[Zum Seitenanfang ^](#create_form)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbausteine im Kurseditor >](../../manual_user/learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Das Formular-Element Rubrik >](../../manual_user/learningresources/Form_Element_Rubric.de.md)<br>
[Formular-Elemente >](../../manual_user/learningresources/Form_Elements/index.de.md)

**Weiterführend**<br>
[Formulare - Übersicht >](../../manual_user/learningresources/Form/index.de.md)<br>
[Der Formulareditor >](../../manual_user/learningresources/Form_Editor/index.de.md)<br>
[Frageregeln in Formularen >](../../manual_user/learningresources/Form_Question_Rules.de.md)<br>
[Formulare in Kursen >](../../manual_user/learningresources/Forms_in_Courses.de.md)<br>
[Kursbaustein "Formular" >](../../manual_user/learningresources/Course_Element_Form.de.md)<br>
[Kursbaustein "Umfrage" >](../../manual_user/learningresources/Course_Element_Survey.de.md)<br>
[Formular als Rubrik-Bewertung >](../../manual_user/learningresources/Forms_in_Rubric_Scoring.de.md)<br>
[Kursbaustein "Aufgabe" >](../../manual_user/learningresources/Course_Element_Task/index.de.md)<br>
[Formular in der Portfolio 2.0 Vorlage >](../../manual_user/learningresources/Forms_in_the_ePortfolio_template.de.md)<br>
[Wie führe ich ein Peer-Review durch? >](../peer_review/peer_review.de.md)

[Zum Seitenanfang ^](#create_form)
