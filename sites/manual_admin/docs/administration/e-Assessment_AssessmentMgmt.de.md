# e-Assessment Administration: Prüfungsverwaltung {: #assessment_mgmt}

Wer Prüfungen für die ganze Instanz betreut, schaltet hier Prüfungsmodus und Prüfungseinsicht ein, behält alle Prüfungsmodi im Blick und stellt die Vorlagen für den Safe Exam Browser bereit. Systemadministrator:innen finden die Prüfungsverwaltung in der System-Administration unter:<br>
`Administration > e-Assessment > Prüfungsverwaltung`

Ist Prüfungsmodus oder Prüfungseinsicht eingeschaltet, stehen über der Ansicht bis zu vier Schaltflächen nebeneinander, die Segmente "Prüfungsverwaltung Konfiguration", "Prüfungsmodus", "Safe-Exam-Browser-Konfiguration" und "Safe-Exam-Browser-Versionen". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## Prüfungsverwaltung Konfiguration [:octicons-tag-16:{ title="ab Release 18.2.2 (OO-7637)" }](https://track.frentix.com/issue/OO-7637)  {: #tab_config}

Die Prüfungsverwaltung umfasst die Konfiguration des **Prüfungsmodus** und die Konfiguration der **Prüfungseinsicht**. Beides kann hier separat aktiviert/deaktiviert werden.

Die übrigen Segmente hängen von diesen beiden Schaltern ab: Das Segment "Prüfungsmodus" erscheint nur bei eingeschaltetem Prüfungsmodus. Die Segmente "Safe-Exam-Browser-Konfiguration" und "Safe-Exam-Browser-Versionen" erscheinen, sobald der Prüfungsmodus oder die Prüfungseinsicht eingeschaltet ist. Sind beide ausgeschaltet, zeigt die Seite direkt die Konfiguration.

![Schalter Prüfungsmodus einschalten und Prüfungseinsicht einschalten, beide eingeschaltet](assets/e-assessment_mgmt_tab_config_v2_de.png){ class="shadow lightbox" title="Segment Prüfungsverwaltung Konfiguration in der System-Administration · 2026.12.24" }

[Zum Seitenanfang ^](#assessment_mgmt)

---


## Prüfungsmodus  {: #tab_mode}

Als Systemadministrator:in können Sie sich einen Überblick über alle in Ihrer OpenOlat-Instanz angelegten Prüfungsmodi verschaffen.

Die Suche filtert nach "ID", "Name", "Beginn Datum" und "End Datum". Die Tabelle zeigt je Prüfungsmodus die Spalten "Status", "Kurs", "Titel", "Beginn", "Ende", "Vorlauf", "Nachlauf" und "Für".

![Suchfelder ID, Name, Beginn Datum und End Datum, darunter die Tabelle aller angelegten Prüfungsmodi](assets/e-assessment_mgmt_tab_modes_v2_de.png){ class="shadow lightbox" title="Segment Prüfungsmodus in der System-Administration · 2026.12.24" }

[Zum Seitenanfang ^](#assessment_mgmt)

---


## Safe-Exam-Browser-Konfiguration [:octicons-tag-16:{ title="ab Release 20.3 (OO-9159)" }](https://track.frentix.com/issue/OO-9159)  {: #tab_seb}

Verwalten Sie Safe-Exam-Browser-Konfigurationsvorlagen, die auf Prüfungsmodi angewendet werden können.

![Buttons Vorlage erstellen und SEB-Datei importieren sowie die Vorlagenliste](assets/e-assessment_mgmt_tab_seb_v3_de.png){ class="shadow lightbox" title="Segment Safe-Exam-Browser-Konfiguration in der System-Administration · 2026.12.24" }

### Die Vorlagenliste {: #die-vorlagenliste-im-tab-safe-exam-browser-konfiguration }

Die Vorlagenliste zeigt alle angelegten SEB-Konfigurationsvorlagen. Welche Spalten Sie sehen, wählen Sie über das Zahnradsymbol.

Die Spalte "Typ" zeigt, ob eine Vorlage als "Formular" (in OpenOlat konfiguriert) oder als importierte "SEB-Datei" vorliegt.

#### Vorlage hinzufügen / bearbeiten

Mit dem Button **"Vorlage erstellen"** legen Sie eine neue SEB-Konfigurationsvorlage an. Bestehende Vorlagen öffnen Sie mit **"Bearbeiten"** im 3-Punkte-Menü, der Dialog trägt dann den Titel "Vorlage bearbeiten". Das Formular enthält "Name" und "Status" der Vorlage und die Einstellungen des Safe Exam Browser, die der [Tab "Safe Exam Browser"](../../manual_user/learningresources/Assessment_mode.de.md#tab-safe-exam-browser) des Prüfungsmodus erklärt.

#### Name {: #name }

Unter diesem Namen wählen Autor:innen die Vorlage im Prüfungsmodus aus.

#### Status {: #status }

Legt fest, ob die Vorlage für Autor:innen auswählbar ist: **Aktiv** oder **Inaktiv**.

### SEB-Datei importieren [:octicons-tag-16:{ title="ab Release 20.3.7 (OO-9660)" }](https://track.frentix.com/issue/OO-9660)

Wir unterscheiden zwei Arten von Vorlagen:

- **Formular**: Die Konfiguration wird über die einzelnen Felder des Formulars in OpenOlat gepflegt (wie unter **"Vorlage erstellen"** beschrieben).
- **SEB-Datei**: Eine vollständige, unverschlüsselte `.seb`-Konfigurationsdatei wird importiert und deckt den vollen Funktionsumfang des Safe Exam Browser ab.

Für den Import verwenden Sie die Aktion **"SEB-Datei importieren"**. OpenOlat liest die Konfiguration aus der Datei, zeigt sie schreibgeschützt an und berechnet den Config Key automatisch. Die Datei darf nicht verschlüsselt oder passwortgeschützt sein.

![Felder Name, Status, SEB-Quelldatei und Hinweis für Autoren, die SEB-Quelldatei hervorgehoben, darunter die Prüfungsmodus-spezifische Konfiguration](assets/e-assessment_mgmt_seb_import_v1_de.png){ class="shadow lightbox" title="Dialog SEB-Datei importieren" }

Bei einer SEB-Datei-Vorlage stehen zusätzlich zur Verfügung:

#### SEB-Quelldatei {: #seb_source_file }

Die importierte `.seb`-Datei.

#### Hinweis für Autoren {: #hint_for_authors }

Ein optionaler Text, der Autor:innen bei der Verwendung der Vorlage im Prüfungsmodus angezeigt wird.

#### Prüfungsmodus-spezifische Konfiguration {: #mode_specific_configuration }

Die Felder "Herunterladbare Konfigurationsdatei", "Hinweis für Teilnehmende", "Beenden von SEB erlauben" und "Beenden/Entsperren-Kennwort" dienen als Standardwerte. Sie lassen sich bei jeder Verwendung der Vorlage überschreiben.

### Standardvorlage festlegen

Genau eine Vorlage muss als Standard markiert sein. Verwenden Sie die Aktion **"Als Standard setzen"**, um eine andere Vorlage als Standard zu definieren. Die Standardvorlage ist automatisch vorausgewählt, sobald der Safe Exam Browser im Prüfungsmodus eingeschaltet wird.

### Vorlagen aktivieren / deaktivieren

Deaktivierte Vorlagen stehen bei der Konfiguration eines Prüfungsmodus nicht mehr zur Auswahl.

!!! info "Vorlagen löschen"
    Eine Vorlage lässt sich nur löschen, wenn die Spalte "#Verwendungen" den Wert 0 zeigt und die Vorlage nicht als Standard gesetzt ist. Eine verwendete Vorlage, die nicht Standard ist, können Sie stattdessen *deaktivieren*.


[Zum Seitenanfang ^](#assessment_mgmt)

---


## Safe-Exam-Browser-Versionen [:octicons-tag-16:{ title="ab Release 20.3.7 (OO-9660)" }](https://track.frentix.com/issue/OO-9660)  {: #tab_seb_versions}

In diesem Segment können Sie systemweit eine minimale Version des Safe Exam Browser verlangen. So laufen Prüfungen nur mit SEB-Versionen, die Sie freigeben. Dazu schalten Sie ["Mindest SEB Version erzwingen"](#enforce_min_seb_version) ein.

![Schalter Mindest SEB Version erzwingen ausgeschaltet](assets/e-assessment_mgmt_tab_version_v2_de.png){ class="shadow lightbox" title="Segment Safe-Exam-Browser-Versionen in der System-Administration · 2026.12.24" }

Öffnen Teilnehmende eine Prüfung oder eine Prüfungseinsicht mit einer älteren Version, sehen sie statt des Startbuttons den Hinweis "Bitte aktualisieren Sie den Safe Exam Browser".

### Mindest SEB Version erzwingen {: #enforce_min_seb_version }

Aktivieren Sie dazu **"Mindest SEB Version erzwingen"**. Anschliessend legen Sie die geforderte Version je Betriebssystem getrennt fest, zum Beispiel 3.10.1:

![Schalter eingeschaltet, darunter die Felder Minimal Version Windows, Mac und iOS mit je einer Versionsnummer](assets/e-assessment_mgmt_tab_version_on_v2_de.png){ class="shadow lightbox" title="Segment Safe-Exam-Browser-Versionen, Mindestversion erzwungen · 2026.12.24" }

Der Hinweis an die Teilnehmenden nennt die Mindestversion, die Sie hier für ihr Betriebssystem eintragen. Erkennt OpenOlat das Betriebssystem nicht, nennt er die höchste der drei Versionen. Was die Teilnehmenden dann tun, steht unter [Hinweise zum Safe Exam Browser](../../manual_user/learningresources/Assessment_mode.de.md#seb_dialogs).

#### Minimal Version Windows {: #min_version_windows }

Geforderte Mindestversion für Teilnehmende, die den Safe Exam Browser unter Windows starten.

#### Minimal Version Mac {: #min_version_mac }

Geforderte Mindestversion für Teilnehmende, die den Safe Exam Browser unter Mac starten.

#### Minimal Version iOS {: #min_version_ios }

Geforderte Mindestversion für Teilnehmende, die den Safe Exam Browser unter iOS starten.

[Zum Seitenanfang ^](#assessment_mgmt)

---

## Weiterführende Informationen {: #further_information}

[Prüfungsverwaltung: Übersicht >](../../manual_user/learningresources/Assessment_Management/index.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](../../manual_user/learningresources/Assessment_mode.de.md)<br>
[Prüfungsverwaltung: Prüfungseinsicht >](../../manual_user/learningresources/Assessment_inspection.de.md)<br>
[Wie richte ich als Systemadministrator:in den Safe Exam Browser (SEB) systemweit ein? >](../../manual_how-to/SEB_Admin/SEB_Admin.de.md)<br>
[Modul Termine und Absenzen >](Modules_Events_and_Absences.de.md)

[Zum Seitenanfang ^](#assessment_mgmt)