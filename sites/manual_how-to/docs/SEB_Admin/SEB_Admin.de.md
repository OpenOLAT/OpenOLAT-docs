# Wie richte ich als Systemadministrator:in den Safe Exam Browser (SEB) systemweit ein? {: #SEB_admin}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Die folgende Anleitung zeigt Ihnen, wie Sie als Systemadministrator:in den SEB einrichten.

??? abstract "Zielgruppe"

    [x] Autor:innen [ ] Betreuer:innen  [ ] Teilnehmer:innen [ ] Administrator:innen [x] Systemadministrator:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * [Wie bereite ich eine Prüfung mit dem SEB vor? (für Autor:innen) >](../../manual_how-to/SEB/SEB.de.md)



---


## Der SEB - Was ist das? {: #SEB_description}

Statt eine Online-Prüfung mit Browsern wie Edge, Firefox, Safari oder Chrome durchzuführen, kann zum Aufruf der OpenOlat-Online-Prüfung der [Safe Exam Browser](http://www.safeexambrowser.org) zur Pflicht gemacht werden. Dieser spezielle Browser ermöglicht es, dass während des Prüfungszeitraums die Möglichkeit andere Websites aufzurufen oder Funktionen wie Copy&Paste deaktiviert sind (Kioskmodus). Dadurch wird die Verwendung unerlaubter Quellen während einer Prüfung unterbunden. 

In einem Kurs unter `Kurs > Administration > Prüfungsverwaltung` kann ein [Prüfungsmodus](../../manual_user/learningresources/Assessment_mode.de.md) konfiguriert werden, der Bedingungen (Zeitfenster usw.) einer Prüfung festlegt. Im Rahmen eines [Prüfungsmodus](../../manual_user/learningresources/Assessment_mode.de.md) kann auch bestimmt werden, ob der SEB verwendet werden soll. Wird diese Option aktiviert, kann direkt dort in OpenOlat eine Konfiguration des SEB vorgenommen und eine Konfigurationsdatei zum Versand an die Teilnehmer:innen erzeugt werden. 

!!! info "Der SEB ist ein externes Tool"

    Der Safe Exam Browser wird nicht von der frentix GmbH entwickelt, deshalb können wir weder Garantien übernehmen noch direkt Einfluss auf die Funktionalität nehmen. Auch unser Support beschränkt sich auf die OpenOlat-seitigen Konfigurationsmöglichkeiten zum Aufruf dieses externen Tools.


[Zum Seitenanfang ^](#SEB_admin)

---


## Wo und wie richte ich als Systemadministrator:in den SEB in OpenOlat ein? {: #SEB_setup}

Bevor Autor:innen und Betreuer:innen den Safe Exam Browser in einem Prüfungsmodus verwenden können, müssen Systemadministrator:innen den SEB in OpenOlat systemweit aktivieren.

Diese Vorkonfiguration liegt in der System-Administration, und die System-Administration öffnet nur die Rolle Systemadministrator:in.

Auch alle Rechner, auf denen Prüfungen mit dem SEB durchgeführt werden sollen, müssen den SEB installiert haben. Hier fällt Ihnen als Systemadministrator:in ggf. eine beratende und unterstützende Aufgabe zu.

[Zum Seitenanfang ^](#SEB_admin)

---

### Schritt 1: Evtl. SEB installieren {: #SEB_installation} 

!!! note "Hinweis"

    Es ist nicht zwingend erforderlich, dass Sie als Systemadministrator:in selbst den Safe Exam Browser auf Ihrem Rechner installiert haben. Lediglich alle an einer Prüfung Beteiligten benötigen diesen Browser. Für Testzwecke und Beratung ist es jedoch eventuell hilfreich, wenn auch Sie als Systemadministrator:in den SEB installiert haben.

Für jedes Betriebssystem gibt es einen eigenen Safe Exam Browser (Windows, macOS, iOS).

Laden Sie den Browser auf der [Website des Herstellers (ETH Zürich)](http://www.safeexambrowser.org/) herunter und installieren Sie ihn.

!!! tip "Tipp"

    Achten Sie darauf, welche Version des SEB Sie installieren.
    Später kann in der Konfigurationsdatei eine bestimmte SEB-Version verlangt werden. Die Teilnehmer:innen müssen die entsprechende Safe Exam Browser-Version bei sich dann installiert haben.

[Zum Seitenanfang ^](#SEB_admin)

---

### Schritt 2: Prüfungsmodus einschalten {: #activate_assessment_mode}

Der Safe Exam Browser wird immer im Rahmen eines Prüfungsmodus verwendet. Deshalb ist die Aktivierung des Prüfungsmodus Voraussetzung. Sie nehmen diese in der System-Administration vor unter:<br>
`Administration > e-Assessment > Prüfungsverwaltung > Tab "Prüfungsverwaltung Konfiguration"`

![Schalter "Prüfungsmodus einschalten" eingeschaltet im Tab Prüfungsverwaltung Konfiguration](assets/SEB_Admin_step2_v1_de.png){ class="shadow lightbox" title="Prüfungsverwaltung in der System-Administration" }

[Zum Seitenanfang ^](#SEB_admin)

---


### Schritt 3: Mindestversion des SEB festlegen {: #SEB_min_version} 

Als Systemadministrator:in können Sie systemweit die Verwendung einer bestimmten Mindestversion des Safe Exam Browsers erzwingen. Prüfungsteilnehmende mit einer älteren SEB-Version sehen dann den Hinweis "Bitte aktualisieren Sie den Safe Exam Browser" mit der Mindestversion für ihr Betriebssystem. Nach dem Update starten sie die Prüfung erneut. Mehr dazu: [Hinweise zum Safe Exam Browser](../../manual_user/learningresources/Assessment_mode.de.md#seb_dialogs)

Es kann pro Betriebssystem eine eigene Mindestversion festgelegt werden.

Die Einstellung nehmen Sie in der System-Administration vor unter:<br>
`Administration > e-Assessment > Prüfungsverwaltung > Tab "Safe-Exam-Browser-Versionen"`

![Schalter "Mindest SEB Version erzwingen" eingeschaltet, mit den Mindestversionen für Windows, Mac und iOS](assets/SEB_Admin_step3_v1_de.png){ class="shadow lightbox" title="Tab Safe Exam Browser Versionen" }


!!! note "Hinweis"

    Vom SEB werden in unregelmässigen Zeitabständen neue Versionen veröffentlicht. Prüfen Sie nach einer neuen Version, ob Sie die Mindestversion anheben wollen. Sie ändern sie am gleichen Ort.

[Zum Seitenanfang ^](#SEB_admin)

---


### Schritt 4: Abklärung, welche Bedingungen der SEB systemweit setzen soll {: #SEB_clarify_requirements} 

Informieren Sie sich auf der [Website des Herstellers (ETH Zürich)](http://www.safeexambrowser.org/) über die verfügbaren Funktionen und klären Sie die gewünschten Anforderungen mit den Personen ab, die für die Durchführung der Prüfungen verantwortlich sind.

[Zum Seitenanfang ^](#SEB_admin)

---

### Schritt 5: Konfiguration vollständig manuell oder mit Vorlage? {: #SEB_config_process} 

Die Konfiguration des SEB kann gemacht werden

- vollständig manuell im Kurs (durch Autor:innen)
- mit Vorlage (bereitgestellt durch Systemadministrator:innen)

Klären Sie als Systemadministrator:in mit den Prüfungsverantwortlichen ab, ob und welche Vorlagen benötigt werden.

[Zum Seitenanfang ^](#SEB_admin)

---


### Schritt 6: SEB-Konfigurationsvorlage bereitstellen {: #SEB_config_file} 

Sollen Konfigurationsvorlagen verwendet werden (Abklärung Schritt 5), können nun die in Schritt 4 gemachten Abklärungen in verschiedenen Konfigurationsvorlagen beschrieben und abgelegt werden. In der System-Administration unter
`Administration > e-Assessment > Prüfungsverwaltung > Tab "Safe-Exam-Browser-Konfiguration"` können Sie auf 2 Arten eine Konfigurationsvorlage bereitstellen:

- durch Erstellen einer Vorlage direkt in OpenOlat
- durch Import einer .seb-Datei

![Buttons "Vorlage erstellen" und "SEB-Datei importieren" markiert](assets/SEB_Admin_step6_create_import_v1_de.png){ class="shadow lightbox" title="Tab Safe Exam Browser Konfiguration" }

#### Variante 1:

Sie können eine neue SEB-Konfigurationsvorlage selbst direkt in OpenOlat anlegen. Wählen Sie dazu den Button "Vorlage erstellen".
Die einstellbaren Optionen finden Sie hier beschrieben: [SEB-Konfigurationsvorlage](../../manual_admin/administration/e-Assessment_AssessmentMgmt.de.md#tab_seb)

#### Variante 2: 

Alternativ können Sie auch eine unverschlüsselte .seb-Datei als Vorlage importieren.<br> 
Öffnen Sie den SEB und erstellen/speichern/exportieren Sie dort die SEB Konfigurationsdatei.

#### Liste der Vorlagen

Alle erstellten oder importierten Konfigurationsvorlagen werden unter dem Tab "Safe-Exam-Browser-Konfiguration" aufgelistet und können durch Systemadministrator:innen bearbeitet, aktiviert/deaktiviert oder als Standard gesetzt werden.

!!! info "Spalten der Vorlagenliste"

    ![Vorlagenliste mit den Spalten Name, Typ, Status, Standard und #Verwendungen](assets/SEB_Admin_step6_list_v1_de.png){ class="shadow lightbox" title="Tab Safe Exam Browser Konfiguration" }

    **Spalte Typ**<br>
    Sie sehen in dieser Spalte, wie die Vorlage entstanden ist:<br>
    Formular -> Diese Vorlage wurde direkt in OpenOlat erstellt (siehe Variante 1)<br>
    SEB-Datei -> Diese Vorlage wurde importiert (Variante 2). 

    **Spalte Status**<br>
    Eine Konfigurationsvorlage kann entweder den Status "Aktiv" oder "Inaktiv" haben.

    **Spalte "Standard"**<br>
    Dieser Spalte entnehmen Sie, welche Vorlagen Sie via 3-Punkte-Icon als Standard gesetzt haben.

    **Spalte Verwendungen**<br>
    Hier wird Ihnen angezeigt, wie oft eine Vorlage bereits von Autor:innen in Prüfungskursen verwendet wird. 

    **Spalte Bearbeiten (Icon)**<br>
    Der Klick auf eines der Bearbeiten-Icons öffnet das Popup-Fenster, in dem die Konfigurationsoptionen seitens OpenOlat angezeigt werden.

    **3 Punkte**<br>
    Der Klick auf ein 3-Punkte-Icon zeigt die Optionen

    - Bearbeiten
    - Als Standard setzen
    - Deaktivieren


[Zum Seitenanfang ^](#SEB_admin)

---


### Schritt 7: Evtl. Modul Termine und Absenzen aktivieren {: #SEB_module_events}

Für alle, die mit dem [Modul "Termine und Absenzen"](../../manual_admin/administration/Modules_Events_and_Absences.de.md) arbeiten:<br>
Der Prüfungsmodus und die SEB-Konfiguration können auch direkt auf einem Termin konfiguriert werden.

Als Systemadministrator:in nehmen Sie die grundsätzliche Aktivierung des Moduls "Termine und Absenzen" in der System-Administration vor unter: `Administration > Module > Termine und Absenzen > Tab Konfiguration`.<br>
In diesem Tab legen Sie im Abschnitt "Konfiguration auf Kursebene" mit der Einstellung ["Safe Exam Browser - Art der Benutzung"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#seb_type_of_use) fest, woher Prüfungen aus Terminen die Einstellungen des Safe Exam Browser beziehen: "Mit manuellen Keys" oder "Aus Vorlage (empfohlen)". Ausserdem bestimmen Sie dort, ob es eine herunterladbare Konfigurationsdatei gibt.

Kursbesitzer:innen aktivieren/erstellen normalerweise die SEB-Konfiguration unter<br> 
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus" > Modus auswählen und Icon zum Bearbeiten klicken > Tab "Safe Exam Browser"`<br> Siehe [Erstellung der Konfigurationsdatei >](#create_config_file)<br>
Über `Kurs > Administration > Termine und Absenzen > Tab Termine` entsteht ein Prüfungsmodus aus einem Termin. Dessen Dialog ist kürzer und hat keine Auswahl "SEB-Konfiguration": [Prüfungsmodus aus einem Termin](../../manual_user/learningresources/Assessment_mode.de.md#exam_from_event)

- Nachdem Sie einen Termin erstellt haben, wählen Sie bei diesem unter den 3 Punkten die Option "Als Prüfung markieren".
(Wurde der Termin bereits als Prüfung markiert, erhalten Sie unter den 3 Punkten die Option "Prüfung editieren".)
- In der Maske, die sich daraufhin öffnet, aktivieren Sie den Toggle-Button "Safe Exam Browser verwenden".
- Sobald der SEB aktiviert ist, können Sie eine der bereitgestellten Konfigurationen auswählen.

!!! note "Hinweis"

    Der Umschalter im Modul "Termine und Absenzen" steuert ausschliesslich den Weg über einen Termin. Ein direkt angelegter Prüfungsmodus ignoriert ihn vollständig.


!!! note "Hinweis"

    In OpenOlat gibt es verschiedene Termine:<br> 
    Ein Termin kann (z.B. in Projekten) mehrere zugeordnete Eigenschaften haben.<br>
    Daneben gibt es auch Termine, die lediglich Kalendereinträge sind.<br>
    Im Zusammenhang mit dem Modul "Termine und Absenzen" haben Sie es immer mit Terminen der ersten Kategorie zu tun, bei denen weitere Eigenschaften angehängt sind.


[Zum Seitenanfang ^](#SEB_admin)

---



## Support-Wissen für Systemadministrator:innen {: #SEB_support}

Als Systemadministrator:in sollen Sie möglicherweise Fragen von Autor:innen beantworten. Deshalb sind nachstehend einige Prozessschritte beschrieben, die Sie als Systemadministrator:in nicht selbst ausführen müssen, sondern die Autor:innen. Als Ansprechpartner:in und Expert:in für OpenOlat sollten Sie jedoch auch dieses Hintergrundwissen haben. Informieren Sie sich auch in der Anleitung für Autor:innen:<br>
[Wie bereite ich eine Prüfung mit dem SEB vor?](../../manual_how-to/SEB/SEB.de.md)

### (durch Kursbesitzer:in) Prüfungsmodus erstellen {: #create_assessment_mode}

Als Autor:in des OpenOlat-Prüfungskurses erstellen Sie einen Prüfungsmodus unter<br> 
`Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus" > Button "Prüfungsmodus hinzufügen"`

[Zum Seitenanfang ^](#SEB_admin)

---

### (durch Kursbesitzer:in) Erstellung der Konfigurationsdatei {: #create_config_file}

Autor:innen erstellen im Kurs (ggf. mit Hilfe der Konfigurationsvorlage) eine Konfigurationsdatei 
unter `Kurs > Administration > Prüfungsverwaltung > Tab "Konfiguration Prüfungsmodus" > Modus auswählen/bearbeiten > Tab "Safe Exam Browser"`

Siehe [Schritt 4: Konfiguration (für Kursbesitzer:innen) >](../../manual_how-to/SEB/SEB.de.md#SEB_configuration)

[Zum Seitenanfang ^](#SEB_admin)

---

### (verschiedene Rollen) Termin als Prüfung markieren {: #mark_course_as_assessment}

Einen Termin als Prüfung markieren können

- Kursbesitzer:innen
- Betreuer:innen und Dozent:innen (im Kurs eingetragen bzw. als Dozent:in an Terminen hinterlegt)
- Klassenlehrer:innen
- Kursplaner:innen
- Personen mit dem Kursrecht "Kurseditor"

Principals sehen die Terminliste, erhalten den Eintrag aber nicht.

Den Eintrag "Als Prüfung markieren" finden Sie im 3-Punkte-Menü eines Termins, und zwar an drei Orten: in der Kurs-Toolbar beim Icon "Termine", unter `Kurs > Administration > Termine und Absenzen` und für Dozent:innen zusätzlich unter `Coaching > Termine / Absenzen > Tab "Termine"`.

Voraussetzungen, damit sie angezeigt wird, sind:

- Der Prüfungsmodus muss systemweit aktiviert sein, in der System-Administration unter: `Administration > e-Assessment > Prüfungsverwaltung`. Ohne diese Aktivierung erscheint die Option bei niemandem.
- Die Option "Termin kann als Prüfung markiert werden" muss für den Kurs gelten: in den Kurseinstellungen unter `Kurs > Administration > Einstellungen > Tab Durchführung`, wenn der Kurs die Standardkonfiguration überschreibt, sonst als Vorgabe in der System-Administration unter `Administration > Module > Termine und Absenzen`.
- Der Termin ist kein Online-Meeting. (Bei BBB-/Teams-Terminen wird "Als Prüfung markieren" ausgeblendet.)

Die vollständige Beschreibung steht im Benutzerhandbuch: [Wenn "Als Prüfung markieren" fehlt](../../manual_user/learningresources/Toolbar_Events.de.md#mark_as_exam_missing)

!!! note "Hinweis"

    Betreuer:innen können Termine weder erstellen noch bearbeiten, das können nur Besitzer:innen. Das Markieren als Prüfung ist ein eigenes Recht und steht ihnen trotzdem zur Verfügung.

[Zum Seitenanfang ^](#SEB_admin)

---

### (durch Kursbesitzer:in) Verteilung der Konfigurationsdatei an die Teilnehmer:innen {: #config_distribution}

**Variante 1: Herunterladen durch Teilnehmer:innen**<br> 
Wird es von den Kursbesitzer:innen so konfiguriert, kann die Konfigurationsdatei durch die Prüfungsteilnehmer:innen bei gestartetem Prüfungsmodus aus OpenOlat heruntergeladen werden. 

**Variante 2: Herunterladen und verschicken durch Kursbesitzer:innen**<br>
Wird das Herunterladen durch die Teilnehmer:innen untersagt, besteht die Downloadmöglichkeit für Teilnehmer:innen nicht mehr, für Autor:innen jedoch weiterhin. Die Kursbesitzer:innen können die Konfigurationsdatei jederzeit herunterladen und sie an die Prüfungsteilnehmer:innen verschicken. <br>
Siehe [Schritt 6: Konfiguration herunterladen (für Kursbesitzer:innen) >](../../manual_how-to/SEB/SEB.de.md#download_SEB_configfile)


!!! warning "Achtung"

    Immer wenn Änderungen an der Konfiguration vorgenommen werden, wird ein neuer Konfigurationskey erzeugt. Wird dieser mit der Konfigurationsdatei an die Prüfungsteilnehmenden verteilt, ist jedes Mal die Konfigurationsdatei neu zu verteilen. Es ist also nicht ratsam, wenige Minuten vor der Prüfung noch die Konfiguration zu verändern. 

[Zum Seitenanfang ^](#SEB_admin)

---

### Key {: #SEB_key} 

Damit nur der richtige abgeriegelte Browser auf die Prüfung zugreifen darf, braucht es einen Nachweis. Dieser Nachweis kann auf zwei Arten geliefert werden:

**Variante A, "Mit manuellen Keys":**<br>
Es wird von Hand ein Schlüssel (Key) hinterlegt. Das ist eine Art Passwort/Prüfsumme. Nur wer diesen Schlüssel kennt, kommt in die Prüfung.<br>
Die Eingabe eines systemweiten Vorgabewertes ist in der System-Administration möglich unter `Administration > Module > Termine und Absenzen > Tab Konfiguration > im Feld "Safe Exam Browser Key"`. (Das Feld wird angezeigt, sobald als Art der Benutzung "manuelle Keys" gewählt wurde.)<br> 
Kursbesitzer:innen finden diesen Schlüssel dann im Kurs unter `Kurs > Administration > Einstellungen > Tab Durchführung > im Feld "Safe Exam Browser Key"`. (Das Feld wird angezeigt, sobald systemweit ein manueller Key vorgegeben wurde.)<br>


**Variante B, "Aus Vorlage (empfohlen)":**<br>
Eine Konfigurationsvorlage kann den Schlüssel auch mitbringen. Statt eines manuell hinterlegten Schlüssels wird ein Schlüssel benutzt, der in einer fertigen Konfigurationsvorlage enthalten ist. Das ist die von OpenOlat empfohlene, komfortablere Methode.<br>
Ob der Key in der Vorlage enthalten sein soll, wird in der System-Administration festgelegt unter `Administration > Module > Termine und Absenzen > Tab Konfiguration > "Safe Exam Browser - Art der Benutzung"`

[Siehe Schritt 7 ^](#SEB_module_events)

[Zum Seitenanfang ^](#SEB_admin)

---


### (durch Kursbetreuer:in) Eingriff während eine Prüfung mit dem SEB läuft {: #SEB_intervention}

Grundsätzlich sollte bei laufendem Prüfungsmodus möglichst nicht mehr eingegriffen werden. Ist es aus zwingenden Gründen aber erforderlich, erfolgt der Eingriff über den [Prüfungsmodus](../../manual_user/learningresources/Assessment_mode.de.md).

[Zum Seitenanfang ^](#SEB_admin)

---


## Checkliste {: #SEB_checklist}

- [x] SEB von Hersteller-Website heruntergeladen?
- [x] Prüfungsmodus im e-Assessment aktiviert?
- [x] Abgeklärt, ob eine Mindestversion des SEB verwendet werden soll?
- [x] Sind die gewünschten Anforderungen (Möglichkeiten des SEB) mit den Prüfungsverantwortlichen abgeklärt?
- [x] Soll die Konfiguration vollständig manuell oder mit Vorlage erfolgen?
- [x] Kann/soll eine unverschlüsselte .seb-Datei als Vorlage importiert werden?
- [x] SEB-Konfigurationsvorlage erstellt?
- [x] Link zum Download (Installation) des SEB an Prüfungsverantwortliche kommuniziert? (Zur Weitergabe an die Teilnehmer:innen)
- [x] Durch Kursbesitzer:in Konfigurationsdatei zur Verteilung an die Teilnehmer:innen erstellt?
- [x] Wurden alle Prüfungsteilnehmer:innen aufgefordert, den SEB auf ihrem Rechner zu installieren?
- [x] Wenn für die Prüfung gesonderte Rechner zur Verfügung gestellt werden: Sind alle Rechner mit einem SEB ausgestattet?
- [x] Wird mit dem Modul "Termine und Absenzen" gearbeitet?
- [x] Wurde festgelegt, ob der Safe Exam Browser mit manuellen Keys oder Keys in der SEB-Config benutzt werden soll?

[Zum Seitenanfang ^](#SEB_admin)

---


## Weiterführende Informationen {: #further_information}

[Website des Herstellers >](http://www.safeexambrowser.org)<br>
[Wie bereite ich eine Prüfung mit dem SEB vor? (für Autor:innen) >](../../manual_how-to/SEB/SEB.de.md)<br>
[Prüfungsmodus >](../../manual_user/learningresources/Assessment_mode.de.md)<br>
[Prüfungseinsicht >](../../manual_user/learningresources/Assessment_inspection.de.md)<br>
[e-Assessment Administration: Prüfungsverwaltung (Administrationshandbuch) >](../../manual_admin/administration/e-Assessment_AssessmentMgmt.de.md)<br>
[Prüfungsverwaltung durch Kursbesitzer:innen und Betreuer:innen >](../../manual_user/learningresources/Assessment_Management/index.de.md)<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../../manual_user/learningresources/Course_Settings_Execution.de.md)<br>
[Toolbar: Termine >](../../manual_user/learningresources/Toolbar_Events.de.md)

[Zum Seitenanfang ^](#SEB_admin)
