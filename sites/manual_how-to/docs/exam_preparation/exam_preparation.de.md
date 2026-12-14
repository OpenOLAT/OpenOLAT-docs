# Wie bereite ich eine Online-Prüfung vor? {: #exam_preparation}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Sie haben bereits einen Kurs mit einem Test-Kursbaustein erstellt und wollen nun eine Prüfung durchführen.<br>
    Damit Sie für mögliche Probleme gewappnet sind, zeigt Ihnen die folgende Auflistung, wo und wie Sie Vorkehrungen treffen können.

??? abstract "Zielgruppe"

    [x] Autor:innen [x] Betreuer:innen  [ ] Teilnehmer:innen

    [x] Anfänger:innen [x] Fortgeschrittene  [ ] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * ["Wie erstelle ich meinen ersten OpenOlat-Kurs?"](../my_first_course/my_first_course.de.md)
    * ["Wie gehe ich vor, wenn ich einen Test erstelle?"](../test_creation_procedure/test_creation_procedure.de.md)


---

## Ausgangssituation {: #initial_situation}

Sie haben bereits

- einen Kurs erstellt (siehe ["Wie erstelle ich meinen ersten OpenOlat-Kurs?"](../my_first_course/my_first_course.de.md)),
- in diesem Kurs einen Kursbaustein "Test" eingefügt (siehe ["5. Kursbausteine hinzufügen"](../my_first_course/my_first_course.de.md#add_course_elements)),
- eine Test-Lernressource mit allen Fragen fertiggestellt und in den Kursbaustein eingefügt
(siehe ["6. Kursbausteine konfigurieren und Lernressourcen hinzufügen"](../my_first_course/my_first_course.de.md#configure_course_elements)).

Jetzt geht es darum, mit diesem Kurs/Test eine Prüfung zu planen und durchzuführen. Damit Sie für mögliche Probleme gewappnet sind, zeigt Ihnen die folgende Auflistung, wo eventuell ein Stolperstein liegt und wie Sie Vorkehrungen treffen können.

[zum Seitenanfang ^](#exam_preparation)

---

## Wie konfiguriere ich meine Prüfung? {: #config_exam}

Die Einstellungen (Konfiguration) einer Prüfung legen Sie an verschiedenen Stellen und auf verschiedenen Ebenen fest.

![Vier verschachtelte Ebenen mit eigener Konfiguration: Kurs, Kursbaustein, Lernressource und Frage](assets/exam_preparation_overview_v1_de.png){ class="shadow lightbox" title="Ebenen der Prüfungskonfiguration" }

Ebene **Kurs**<br>
Auf dieser Ebene wird z.B. festgelegt, wann der Gesamtkurs als "bestanden" gilt.<br>
`Kurs > Administration > Einstellungen`

Ebene **Kursbaustein**<br>
Für Prüfungen wird der Kursbaustein "Test" verwendet. Innerhalb eines Kurses kann es mehrere Test-Kursbausteine geben, z.B. einen Einstiegstest, Tests pro Themengebiet und einen Abschlusstest. Jeder Test-Kursbaustein kann anders konfiguriert werden, z.B. ob OpenOlat automatisch bewertet oder eine Person von Hand.<br>
`Kurs > Administration > Kurseditor > "Kursbaustein"`, dort in den verschiedenen Tabs

Ebene **Lernressource**<br>
Eine Test-Lernressource kann in verschiedenen Kursbausteinen verwendet werden. Alle Einstellungen (z.B. die Anzahl erlaubter Versuche) werden dann in den jeweiligen Kursbaustein übernommen, können dort aber übersteuert werden.<br>
`Autorenbereich > "Test-Lernressource" > Administration > Einstellungen`

Ebene **Frage**<br>
Auf Ebene einer Frage werden z.B. Feedbacks definiert.<br>
`Autorenbereich > "Test-Lernressource" > Administration > Testeditor > "Frage"`, dort in den verschiedenen Tabs

[zum Seitenanfang ^](#exam_preparation)

---


## Wie melden sich die Teilnehmenden zur Prüfung an? {: #exam_registration}

Melden sich die Teilnehmenden selbst zur Prüfung oder zu einem von mehreren Prüfungsterminen an, verbinden Sie den Kursbaustein "Einschreibung" mit dem Prüfungsmodus. Mit der Anmeldung wird die Person Teilnehmer:in einer Gruppe, und der Prüfungsmodus gilt für genau diese Gruppe.

1. Fügen Sie den Kursbaustein [Einschreibung](../../manual_user/learningresources/Course_Element_Enrolment.de.md) in den Kurs ein: `Kurs > Administration > Kurseditor > Kursbausteine einfügen`.
2. Legen Sie im Tab "Konfiguration" unter "Lerngruppen" mit "Erstellen" je Prüfungstermin eine Gruppe an.
3. Begrenzen Sie bei jeder Gruppe die Plätze mit "Vorgesehene Anzahl Teilnehmende", bei Bedarf mit "Warteliste": `Gruppe > Administration > Beschreibung`.
4. Publizieren Sie den Kurs. Die Teilnehmenden melden sich im Kursbaustein mit "Einschreiben" an.
5. Wählen Sie im [Prüfungsmodus](../../manual_user/learningresources/Assessment_mode.de.md) im Tab "Zugang" unter "Teilnehmende" die Option "Nur Gruppenteilnehmende" und über "Gruppen auswählen" die Gruppe des Termins: `Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus"`.

Finden mehrere Prüfungstermine gleichzeitig statt, legen Sie je Gruppe einen eigenen Prüfungsmodus an.

[zum Seitenanfang ^](#exam_preparation)

---


## Kann ich die Prüfung zur Probe einmal durchspielen? {: #test_run}

Als Autor:in möchten Sie verständlicherweise einen fertiggestellten Test zunächst selbst einmal probeweise aufrufen oder durch jemanden kontrollieren lassen. Dies führt jedoch zu einem Problem:

Sobald ein Test einmal von Prüfungsteilnehmer:innen ausgefüllt und abgeschlossen wurde, werden Ergebnisse gespeichert. Wenn anschliessend der Test z.B. um eine Frage erweitert wird, haben diese Teilnehmer:innen eine andere Version bearbeitet und abgeschlossen. Sie haben möglicherweise den Test nach der neuen erweiterten Version nicht bestanden, konnten aber die zusätzlich hinzugefügten Fragen gar nie sehen und beantworten. Im Nachhinein geänderte Tests wären Urkundenfälschung und OpenOlat lässt deshalb keine Bearbeitung einmal benutzter Tests zu.

Solange Sie als Autor:in in die Teilnehmeransicht wechseln und keine Ergebnisse speichern, gilt der Test als "unbenutzt".<br>
Wenn Sie Ihren Test aber probeweise "unter realen Bedingungen" oder durch ausgewählte Personen probeweise ausfüllen lassen, gilt die Test-Lernressource als "benutzt" und kann nicht mehr abgeändert werden. Dessen sollten Sie sich bewusst sein.

Möchten Sie dennoch einen Probelauf mit Ihrem Test machen, bleibt Ihnen als Ausweg, eine Kopie der Test-Lernressource zu erstellen und mit dieser zu testen. So bleibt der eigentliche Test "unbenutzt" und Sie können die Lernressource weiterhin verändern. 

Mehr Informationen zum Vorgehen finden Sie hier:<br>
[Wie wechsle ich einen Test aus? >](../../manual_how-to/exchange_tests/exchange_tests.de.md)<br>

[zum Seitenanfang ^](#exam_preparation)

---

## Wie wird die Prüfung gestartet und beendet? {: #start_end_exam}

Der Start und die Dauer der Prüfung wird durch die Angaben in der Konfiguration des [Prüfungsmodus](../../manual_user/learningresources/Assessment_mode.de.md) bestimmt.

Ein Prüfungsmodus kann automatisch oder manuell aktiviert und deaktiviert werden. Dies wird von Autor:innen voreingestellt.
Für automatischen Start und Ende muss ein entsprechendes Zeitfenster eingerichtet werden unter:<br>
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus"`

Soll eine Person die Prüfung von Hand starten, zum Beispiel die Aufsicht im Prüfungsraum, wählen Sie bei "Art des Beginns/Endes" die Option "Manuell". Ab dem Prüfungstag startet sie die Prüfung mit dem Button "Prüfung starten" im Bewertungswerkzeug oder mit dem Button "Starten" in der Prüfungsverwaltung:<br>
`Kurs > Administration > Bewertungswerkzeug`<br>
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus"`<br>
Nach dem Start steht an derselben Stelle der Button "Prüfung beenden" bzw. "Beenden". Nach dem Klick wechselt der Status des Prüfungsmodus auf "Beendet".

Betreuer:innen sehen diese Buttons nur mit einem zusätzlichen Recht. Wer die Buttons sieht und welches Recht die Aufsicht braucht, beschreibt der Abschnitt [Wer eine Prüfung manuell starten und beenden kann](../../manual_user/learningresources/Assessment_mode.de.md#start_stop_rights).

[zum Seitenanfang ^](#exam_preparation)

---

## Wie hängen die Zeiten einer Prüfung zusammen? {: #exam_times}

Planen Sie eine Online-Prüfung, legen Sie vier Zeitangaben an verschiedenen Stellen in OpenOlat fest. Jede steuert einen anderen Teil des Ablaufs, und aufeinander abgestimmt verhindern sie, dass eine Prüfung zu früh endet.

![Zeitstrahl der Prüfungszeiten: mit Zusatzzeit enden Test und Prüfungsmodus für eine Person später](assets/exam_preparation_times_timeline_v1_de.svg){ class="shadow lightbox" title="Die Zeiten einer Prüfung im Überblick" }

- **Prüfungsmodus**: Beginn und Ende legen fest, wie lange die Teilnehmenden in OpenOlat nur die Prüfung erreichen. Die Vorlaufzeit sperrt OpenOlat schon vor dem Beginn, die Nachlaufzeit noch nach dem Ende. Endet der Prüfungsmodus automatisch, schliesst OpenOlat laufende Tests nicht ab. Beim manuellen Beenden zieht OpenOlat die laufenden Tests ein, solange im Dialog "Prüfung beenden" die vorausgewählte Option "Tests für beendete Prüfungen automatisch einziehen" gesetzt bleibt.<br>
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus"`
- **Testzeitraum**: In diesem Zeitraum können die Teilnehmenden den Test starten. Zur Bis-Zeit beendet OpenOlat den Test, auch wenn die Zeitbeschränkung noch nicht abgelaufen ist.<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Test" > Tab "Test-Konfiguration" > "Testzeitraum festlegen"`
- **Zeitbeschränkung**: So lange dauert ein Testversuch höchstens. Sie wird in der Test-Lernressource festgelegt und kann im Kursbaustein übersteuert werden.
- **Verlängerung und Nachteilsausgleich**: Beide geben einer einzelnen Person mehr Zeit. Für diese Person enden der Test und der Prüfungsmodus um dieselbe Zeit später, auch nach der Bis-Zeit des Testzeitraums. Haben Sie beides vergeben, zählen die Minuten zusammen. Ein Nachteilsausgleich gilt für jeden Testversuch der Person, eine Verlängerung nur für den laufenden Testversuch.<br>
`Kurs > Administration > Bewertungswerkzeug > Kursbaustein "Test" > Tab "Teilnehmer:innen"`

!!! info "Wichtig"

    Endet der Testzeitraum vor dem Prüfungsmodus, beendet OpenOlat den Test zur Bis-Zeit, obwohl der Prüfungsmodus noch aktiv ist. Stimmen Sie deshalb Testzeitraum und Prüfungsmodus aufeinander ab.

[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn Teilnehmende zu spät erscheinen? {: #participants_too_late}

Ihre Reaktion auf diese Situation hängt davon ab, wie Sie die Prüfung geplant und konfiguriert haben.

- Wurde ein automatischer Beginn und ein automatisches Beenden der Prüfung eingerichtet?
- Kommen alle Teilnehmenden zu spät oder handelt es sich um eine Einzelperson? 

Wenn **alle** Prüfungsteilnehmer:innen später beginnen, kann evtl. noch das voreingestellte automatische Beenden der Prüfung angepasst werden. Dann gelten für alle Teilnehmenden die gleichen Einstellungen. Bei manuellem, verspätetem Start bleibt die konfigurierte Dauer gleich, das Ende verschiebt sich entsprechend nach hinten.

Kommen **einzelne Teilnehmer:innen** zu spät, liegt es im Ermessen der Aufsichtsperson, individuelle Verlängerung zu gewähren. 

**Vorgehen Variante 1:**

- Öffnen Sie das Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug`.
- Wählen Sie dort den Test-Kursbaustein.
- Als Betreuer:in finden Sie im Tab "Teilnehmer:innen" alle Prüfungsteilnehmer:innen mit ihrem Status angezeigt.
- Selektieren Sie bei allen betroffenen Personen die Checkbox in der ersten Spalte. Sobald mindestens eine Person ausgewählt ist, werden Ihnen über der Liste zusätzliche Buttons angezeigt.
- Wählen Sie den Button "Verlängern".
- Geben Sie die Verlängerungszeit in Minuten an. 

!!! info "Hinweis zur Verlängerungszeit"

    Die Verlängerungszeit kann nur Personen gewährt werden, die den Test bereits gestartet haben.<br> 
    Sie gilt für alle ausgewählten Personen gleich.

- Für Einzelpersonen finden Sie unter den 3 Punkten am Ende einer Zeile auch die Option "Testzeit verlängern". 

**Vorgehen Variante 2:**

Sie können die Prüfung auch wie geplant durchführen und Sie lassen auch eine automatische Beendigung durch OpenOlat zu. Nach dem Beenden können alle nicht betroffenen Personen den Prüfungsraum verlassen. Anschliessend können Sie als Betreuer:in im Bewertungswerkzeug für die betreffenden Einzelpersonen die geschlossene Prüfung manuell erneut öffnen und sie nach einer bestimmten Zeit auch manuell beenden.

[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn technische Störungen auftreten? {: #technical_problems}

!!! info "Kontakt"

    Bei Fragen wenden Sie sich an Ihre Organisation. Das gilt auch, wenn es sich eindeutig um ein Problem in OpenOlat handelt. Bei grossen Teilnehmerzahlen informieren Sie Ihre Organisation am besten schon vor der Prüfung über den Termin.

Wenn technische Störungen auftreten, ist es wichtig, die genaue Ursache zu kennen. Es ist zu unterscheiden zwischen Fehlern in der Infrastruktur (ausserhalb von OpenOlat) und Problemen, die in OpenOlat selbst auftreten könnten. 

- **Stromausfall**<br>
Von Stromausfall an den Geräten der Prüfungsteilnehmer:innen ist das OpenOlat-System selbst nicht betroffen, da es auf anderen Servern läuft und im Browser angezeigt wird. In OpenOlat ist gesichert, was mit dem letzten Speichervorgang gespeichert wurde. Beim erneuten Aufruf ist der zuletzt gespeicherte Zustand wieder vorhanden.

- **Unterbrechungen im WLAN**<br>
Bei Netzwerkstörungen muss evtl. die verfügbare Prüfungszeit manuell verlängert werden um die Ausfallzeit zu kompensieren. (Vorgehen wie beschrieben unter ["Was tue ich, wenn Teilnehmende zu spät erscheinen?"](#participants_too_late).) Um schon vorher mögliche Störungen einschätzen zu können, kann einige Tage vorher schon ein sogenannter "Stress-Test" im gleichen Raum durchgeführt werden, bei dem z.B. eine mangelhafte Bandbreite des WLAN entdeckt werden kann. 

- **Zugriff auf das Internet**<br>
Ist für alle Prüfungsteilnehmer:innen der Zugriff auf OpenOlat unterbrochen, probieren Sie aus, ob auch andere Websites nicht erreichbar sind. Wenn ja, deutet das möglicherweise auf eine Störung beim Internet-Provider. Wenden Sie sich in diesem Fall für weitere Abklärungen an Ihren Techniker vor Ort.

- **Probleme in OpenOlat**<br>
Informationen zum Betriebsstatus der Webserver von frentix können Sie jederzeit abrufen unter [https://www.openolat.com/betriebsstatus/](https://www.openolat.com/betriebsstatus/).

[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn Teilnehmende bei einer laufenden Prüfung von zu Hause aus Fragen / Probleme haben? {: #communication}

Um diese mögliche Situation von vornherein zu entschärfen, kommunizieren Sie am besten schon vor Beginn der Prüfung, was die Teilnehmer:innen in einem solchen Fall tun sollen. <br>
Machen Sie sich als Betreuer:in dazu mit den Möglichkeiten von OpenOlat zur [Kommunikation während einer Prüfung](../../manual_how-to/communication_during_exam/communication_during_exam.de.md) vertraut.<br>
Evtl. können Sie auch im Prüfungskurs selbst einen Hinweis auf das Vorgehen im Notfall und eine Anleitung ergänzen. 

[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn Teilnehmende einen Test versehentlich zu früh beenden und ihn nicht mehr starten können? {: #reset_trials}

Wurde konfiguriert, dass nur 1 Lösungsversuch möglich ist, kann es passieren, dass Teilnehmende nach einem versehentlichen (zu frühen) Beenden den Test nicht mehr starten können. Gehen Sie in diesem Fall folgendermassen vor:

- Öffnen Sie das Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug`.
- Wählen Sie dort den Test-Kursbaustein.
- Als Betreuer:in finden Sie im Tab "Teilnehmer:innen" alle Prüfungsteilnehmer:innen mit ihrem Status angezeigt.
- Klicken Sie bei der betreffenden Person auf die 3 Punkte am Ende der Zeile.
- Sie finden dort die Option "Anzahl Versuche zurücksetzen".

[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn der Prüfungsmodus fehlerhaft konfiguriert ist? {: #wrong_config_assessment_mode}

Ein Prüfungsmodus wird erstellt und eingerichtet unter<br>
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus"`<br>
Solange der Prüfungsmodus noch nicht gestartet wurde, kann er dort bearbeitet werden. 
Bei einer bereits laufenden Prüfung ist eine nachträgliche Bearbeitung des Prüfungsmodus nicht mehr ohne weiteres möglich.

Empfehlungen:

- Ändern Sie während einer laufenden Prüfung möglichst nichts, was alle Teilnehmenden trifft.
- Bevor Sie einen laufenden Prüfungsmodus für alle Prüfungsteilnehmer:innen abändern, können Sie evtl. die Wirkung Ihrer Änderung an einem Testaccount prüfen.
- Wenn möglich, sollten Sie lieber die Prüfung sauber beenden, korrekt neu aufsetzen und den Versuch für die Betroffenen zurücksetzen.<br>

Vorgehen:

1. Prüfung beenden<br> (Bei "Manuell" mit dem Button "Prüfung beenden" im Bewertungswerkzeug, durch eine Person, die die Prüfung auch starten darf, siehe [Wer eine Prüfung manuell starten und beenden kann](../../manual_user/learningresources/Assessment_mode.de.md#start_stop_rights).)
2. Neuen, korrekten Prüfungsmodus mit manuellem Start/Beenden anlegen.<br> Achtung: Der Button zum Starten ("Starten" in der Prüfungsverwaltung, "Prüfung starten" im Bewertungswerkzeug) erscheint erst am Tag, an dem der Prüfungsmodus beginnt. Für einen sofortigen Neustart als Beginn eine unmittelbar bevorstehende Zeitangabe machen und bei "Art des Beginns/Endes" die Option "Manuell" wählen.<br>


!!! tip "Tipp"

    Als Vorbereitung für den Notfall können Sie einen Prüfungsmodus kopieren. Legen Sie eine **Kopie** der Prüfungskonfiguration **mit späterem Startzeitpunkt** an. Diese ist wieder editierbar und die Einstellungen können dort neu eingerichtet werden. Es darf aber nicht vergessen werden, diesen Ersatz-Prüfungsmodus bei erfolgreichem Durchlauf der regulär geplanten Prüfung wieder zu löschen.

!!! warning "Nicht empfohlen"

    Der Prüfungsmodus wird auch beendet, wenn der gesamte Kurs beendet oder gelöscht wird. Dies ist jedoch ein Nebeneffekt und kein sauberer Weg. 


[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn die Testdauer/der Zeitraum fehlerhaft konfiguriert ist? {: #wrong_config_period}

Zunächst muss geklärt werden, was unter Testdauer/Zeitraum verstanden werden kann:<br>
A) die Angaben im Kursbaustein<br>
B) die Angabe im Prüfungsmodus

<h3>A) Angaben im Kursbaustein Test</h3>

`Kurs > Administration > Kurseditor > "Kursbaustein" > Tab "Lernpfad"`<br>
Jeder Kursbaustein in einem Lernpfadkurs kann eine Angabe zur Freigabe enthalten. Es kann ein Zeitfenster angegeben werden, in dem auf den Kursbaustein zugegriffen werden kann. Die Angabe "Zu bearbeiten bis" definiert, bis wann der Kursbaustein geöffnet werden kann. Ist ein Kursbaustein geöffnet und wird bearbeitet, während die Frist abläuft, bleibt der Baustein weiter geöffnet und kann weiter bearbeitet werden. OpenOlat beendet den Zugriff nicht automatisch.<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Test" > Tab "Test-Konfiguration"`<br>
Hier finden Sie einen Toggle-Button "Testzeitraum festlegen". Während diesem Testzeitraum kann der Test gestartet werden. Sobald die Bis-Zeit erreicht ist, wird der Test automatisch beendet. Dies auch dann, wenn die definierte Testzeit noch nicht aufgebraucht ist.

Änderungen im Kurseditor in diesen Tabs während einer laufenden Prüfung sollten vermieden werden. Empfehlenswert ist in der Regel die Verwendung des Prüfungsmodus. Während eines aktiven Prüfungsmodus sind übrige Aktivitäten in OpenOlat unterbunden. Wird lediglich eine Freigabe und Zugriffsmöglichkeit im Kursbaustein konfiguriert, können weiterhin andere Kurse in OpenOlat aufgerufen werden.

<h3>B) Angabe im Prüfungsmodus</h3>

`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus"`

Diese Angabe bezieht sich auf die Phase, in der der Prüfungsmodus aktiv ist. Also die Zeitspanne, in der die Prüfungsteilnehmer:innen in OpenOlat ausschliesslich diese Prüfung bearbeiten können.

Wurde ein Prüfungsmodus bereits gestartet, kann die Dauer nicht mehr geändert werden. Bei einem automatischen Start wird auch automatisch gemäss der eingestellten Zeit beendet. Bei einem manuellen Start wird auch manuell beendet und Sie können Dauer und Ende des Prüfungsmodus selbst bestimmen. 

<h3>Verlängerung der Testzeit</h3>

Im Fall einer automatischen Beendigung des Prüfungsmodus kann die Prüfungszeit für Teilnehmer:innen, die den Test gestartet haben, verlängert werden.

- Wählen Sie als Betreuer:in den Test-Kursbaustein.
- Wählen Sie den Tab "Teilnehmer:innen".
- Selektieren Sie in der ersten Spalte alle Checkboxen der Teilnehmer:innen, die eine Verlängerung erhalten sollen.
- Sobald mindestens eine Checkbox markiert ist, erscheint über der Liste auch der Button "Verlängern".
- Wenn Sie "Verlängern" geklickt haben, können Sie im Popup-Fenster angeben um wie viele Minuten die Testzeit verlängert werden soll.

Für Einzelpersonen finden Sie die Option zur Testzeitverlängerung auch unter den 3 Punkten am Ende einer Zeile der Teilnehmerliste.

!!! info "Wichtig"

    Beachten Sie, dass eine Verlängerung nur bei Personen gegeben werden kann, die den Test bereits gestartet haben. (Wird ein Test z.B. bereits korrigiert, kann die Bearbeitungszeit nicht mehr verlängert werden.)


Als weitere legitime Möglichkeit zur Verlängerung der Testzeit können Sie den Nachteilsausgleich verwenden. Sie finden die Option "Nachteilsausgleich hinzufügen" ebenfalls unter den 3 Punkten am Ende einer Zeile.

!!! info "Wichtig"

    Verlängerung und Nachteilsausgleich verlängern für die betroffene Person auch den Prüfungsmodus. Für alle übrigen Teilnehmenden endet der Prüfungsmodus zur geplanten Zeit.<br>
    Beenden Sie die Prüfung manuell, zeigt der Dialog "Prüfung beenden" die Teilnehmer:innen mit Verlängerung und mit Nachteilsausgleich getrennt an. Deren Prüfung beendet OpenOlat nur, wenn Sie sie dort ausdrücklich auswählen.

Wie die Zeiten zusammenwirken, zeigt die Grafik unter ["Wie hängen die Zeiten einer Prüfung zusammen?"](#exam_times).

!!! note "Hinweis"

    Bei manuellem, verspätetem Start bleibt die konfigurierte Dauer gleich, das Ende verschiebt sich entsprechend nach hinten.


[zum Seitenanfang ^](#exam_preparation)

---


## Was tue ich, wenn Testfragen fehlerhaft waren und nachträglich eine Anpassung vorgenommen werden soll? {: #questions_with_mistakes}

Ist eine Prüfung bereits von einigen Teilnehmer:innen bearbeitet worden, kann die Prüfung bzw. eine Frage selbst nicht mehr abgeändert werden.

* Handelt es sich um einen einfachen Fehler (z.B. Schreibfehler), der problemlos allen Teilnehmenden noch kommuniziert werden kann, bietet sich eine Information an alle Prüfungsteilnehmer:innen an. Entweder mündlich im Prüfungsraum oder auch z.B. im Prüfungs-Chat. (Siehe [Kommunikation während einer Prüfung](../../manual_how-to/communication_during_exam/communication_during_exam.de.md)). 

* Kann eine Frage wegen des Fehlers gar nicht gelöst werden, bleibt der Ausweg, dass alle Teilnehmer:innen z.B. die vorgesehene volle Punktzahl für diese Frage erhalten. Dazu bewerten Sie die Frage im Bewertungswerkzeug von Hand. Informieren Sie während der laufenden Prüfung die Teilnehmer:innen und bewerten Sie die Frage dann wie angekündigt. Es empfiehlt sich, die Vergabe der Punkte mit einem entsprechenden Kommentar zur Begründung zu ergänzen.<br> 
(Siehe ["So bewerten Sie die Lösungen ausgehend von einem bestimmten Kursbaustein"](../../manual_user/learningresources/Assessment_of_learners.de.md#assess_solutions)). 

* Ist der Test so fehlerhaft, dass die Test-Lernressource ausgewechselt werden sollte?<br>
Beachten Sie in diesem Fall die Anleitung ["Wie wechsle ich einen Test aus?"](../../manual_how-to/exchange_tests/exchange_tests.de.md).

[zum Seitenanfang ^](#exam_preparation)

---

## Was kann ich gegen Betrugsversuche tun? {: #fraud_attempts}

Betrugsversuche während einer Prüfung lassen sich nie zu 100% ausschliessen. Bei Prüfungen in einem gemeinsamen Raum haben deshalb die Aufsichtspersonen eine besondere Verantwortung. 

Wenn es der Prüfungsstoff zulässt, werden oft auch "Open Book Prüfungen" durchgeführt, an denen die Benutzung von Hilfsmitteln grundsätzlich erlaubt ist. Die Prüfungszeit wird dann aber so begrenzt, dass keine Zeit zum "Just-in-time-Lernen" bleibt.

Seitens OpenOlat kann zu Beginn einer Prüfung den Teilnehmenden vorab eine Erklärung zur Bestätigung vorgelegt werden. Insbesondere muss z.B. die Verwendung von KI-Tools klar geregelt sein. Evtl. kann z.B. zur Bedingung gemacht werden, dass die Prüfungsteilnehmer:innen der Überwachung und Protokollierung des gesamten Datenverkehrs von und zu ihrem Rechner während der Prüfung zustimmen müssen.

Eine Erklärung kann für einzelne Kurse in OpenOlat (in diesem Fall den Kurs mit der Prüfung) eingerichtet werden unter:<br>
`Kurs > Administration > Einstellungen > Tab "Nutzungsbedingungen"`<br>
Siehe auch [Kursspezifische Nutzungsbedingungen >](../../manual_user/basic_concepts/Terms_Of_Use.de.md#terms_of_use_course)<br>

Um nach dem Start eines Tests alle anderen Aktivitäten in OpenOlat zu unterbinden, verwenden Sie einen [Prüfungsmodus](../../manual_user/learningresources/Assessment_mode.de.md).

Um nach dem Start eines Tests auch alle sonstigen Aktivitäten auf dem Rechner der Prüfungsteilnehmer:innen einzuschränken, verwenden Sie den [Safe Exam Browser (SEB)](../../manual_how-to/SEB/SEB.de.md).

In einem Prüfungsmodus können Sie den Zugang auch auf bestimmte IP-Adressen einschränken. So kann die Teilnahme an der Prüfung auf die ausschliessliche Nutzung von Geräten in einem Prüfungsraum begrenzt werden.

[zum Seitenanfang ^](#exam_preparation)

---

## Was tue ich, wenn der Test versehentlich ein zweites Mal gestartet wurde, aber der erste Versuch bewertet werden soll? {: #asses_other_attempts}

Es kann vorkommen, dass Prüfungsteilnehmer:innen versehentlich einen nicht vollständig bearbeiteten Test beendet haben und dann den Test ein zweites Mal starten. Ein Neustart wird als zweiter Versuch gespeichert, bei dem wieder ganz von vorne begonnen werden kann. Die Einträge des vorangehenden Versuchs werden nicht übernommen. Alle Versuche werden jedoch gespeichert und können von Betreuer:innen und Kursbesitzer:innen im Bewertungswerkzeug eingesehen werden.

- Wählen Sie als Betreuer:in oder Kursbesitzer:in den Kurs.
- Öffnen Sie das Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug`.
- Wählen Sie den betreffenden Test-Kursbaustein.
- Wählen Sie den Tab "Teilnehmer:innen".
- Öffnen Sie die Übersicht der betreffenden Person durch Klick auf einen Namen.
- Es werden alle Testversuche dieser Person angezeigt. 
- Klicken Sie beim zweiten Testversuch auf die 3 Punkte am Ende der Zeile und wählen Sie "Annullieren".
- Wählen Sie im Dialog "Annullieren und Resultat übertragen". OpenOlat übernimmt dann das Resultat des ersten Versuchs in die Bewertung.

[zum Seitenanfang ^](#exam_preparation)

---

## Wie kann ich die Einsichtnahme in die Prüfungsergebnisse vorbereiten? {: #assesment_inspection}

Um nach einer Prüfung individuelle Prüfungseinsichten für Teilnehmer:innen von Tests erstellen zu können, müssen Sie die [Prüfungseinsicht](../../manual_user/learningresources/Assessment_inspection.de.md) entsprechend konfigurieren unter:<br>
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungseinsicht"`<br>
Hier können Sie z.B. die Dauer, die Resultatanzeige, sowie Einschränkungen festlegen.

Betreuer:innen können dann im Bewertungswerkzeug mit diesen Vorgaben für einzelne Teilnehmer:innen Einsichtnahmen terminieren.

[zum Seitenanfang ^](#exam_preparation)

---


## Checkliste {: #checklist}

- [x] Regeln zur Prüfung erstellt? (Erlaubtes und Unerlaubtes)
- [x] Prüfungsteilnehmer:innen über die Regeln informiert? (Nutzungsbedingungen eines Kurses definiert?)
- [x] Kommunikation während der Prüfung vorher geklärt? (z.B. Verwendung des Prüfungs-Chats)
- [x] Verfahren zum Starten und Beenden der Prüfung vorab geklärt? (Automatisch? Manuell? Durch wen, mit welchem Recht?)
- [x] Instruktion zum Beenden der Prüfung gegeben? 
- [x] Probeklausur durchgeführt? Mit allen Prüfungsteilnehmer:innen?
- [x] Anmeldung zur Prüfung eingerichtet? (Kursbaustein "Einschreibung", eine Gruppe je Prüfungstermin)
- [x] Prüfungsmodus konfiguriert?
- [x] Safe Exam Browser konfiguriert?
- [x] Bei sehr grosser Teilnehmerzahl: Ihre Organisation vorab über den Prüfungstermin informiert?
- [x] Ist nach der Prüfung eine Prüfungseinsicht vorgesehen/eingerichtet?

[zum Seitenanfang ^](#exam_preparation)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../my_first_course/my_first_course.de.md)<br>
[Wie gehe ich vor, wenn ich einen Test erstelle? >](../test_creation_procedure/test_creation_procedure.de.md)<br>
[Kursbaustein "Einschreibung" >](../../manual_user/learningresources/Course_Element_Enrolment.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](../../manual_user/learningresources/Assessment_mode.de.md)<br>
[Wie wechsle ich einen Test aus? >](../../manual_how-to/exchange_tests/exchange_tests.de.md)<br>
[Betriebsstatus >](https://www.openolat.com/betriebsstatus/)<br>
[Kommunikation während einer Prüfung >](../../manual_how-to/communication_during_exam/communication_during_exam.de.md)<br>
[Lernende bewerten >](../../manual_user/learningresources/Assessment_of_learners.de.md)<br>
[Nutzungsbedingungen >](../../manual_user/basic_concepts/Terms_Of_Use.de.md)<br>
[Wie bereite ich eine Prüfung mit dem Safe Exam Browser (SEB) vor? >](../../manual_how-to/SEB/SEB.de.md)<br>
[Prüfungsverwaltung: Prüfungseinsicht >](../../manual_user/learningresources/Assessment_inspection.de.md)

**Weiterführend**<br>
[Kursbaustein "Test" >](../../manual_user/learningresources/Course_Element_Test/index.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../../manual_user/learningresources/Assessment_tool_overview/index.de.md)

[zum Seitenanfang ^](#exam_preparation)
