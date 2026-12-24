# Prüfungsverwaltung: Prüfungsmodus {: #Assessment_mode}

!!! note "Hinweis"

    Die Konfiguration des Prüfungsmodus finden Sie in der Prüfungsverwaltung des Kurses: `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungsmodus"`.


## Was versteht man unter "Prüfungsmodus"? [:octicons-tag-16:{ title="ab Release 10.2 (OO-1349)" }](https://track.frentix.com/issue/OO-1349)

Ein Prüfungsmodus ist eine Prüfungskonfiguration, mit der Teilnehmende Tests und Prüfungen während einer festgelegten Zeit in einem geschützten Modus ablegen.

Während dieser Zeit erreichen die Teilnehmenden in OpenOlat nur den Kurs der Prüfung. Ist im Tab "Einschränkungen Kursbaustein" der Schalter "Zugriff auf Kursbaustein einschränken" eingeschaltet, sehen sie darin nur die dort ausgewählten Kursbausteine. Ist er ausgeschaltet, sehen sie den ganzen Kurs. Alle weiteren Funktionen in OpenOlat, wie andere Kurse, Gruppen, Notizen etc., blendet OpenOlat während der Prüfungsdauer (Laufzeit des Prüfungsmodus) aus. Nur ein Logout ist während der Prüfung möglich.

Der Prüfungsmodus wirkt nur in OpenOlat. Den Computer selbst sperrt der Safe Exam Browser: Er versetzt ihn in den sogenannten Kioskmodus, in dem die Teilnehmenden keine unerlaubten Quellen nutzen. Ob eine Prüfung den Safe Exam Browser verlangt, legen Sie im [Tab "Safe Exam Browser"](#tab-safe-exam-browser) fest.

---


## Prüfungsmodus hinzufügen {: #add_assessment_mode}

Einen Prüfungsmodus erstellen und konfigurieren Sie in der Prüfungsverwaltung des Kurses:

1. Öffnen Sie den Kurs, in dem die Prüfung stattfindet.
2. Wählen Sie `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungsmodus"`.
3. Klicken Sie auf "Prüfungsmodus hinzufügen".
4. Füllen Sie im Dialog "Prüfungsmodus erstellen" Titel, Beginn, Ende, Vorlaufzeit, Nachlaufzeit und Art des Beginns/Endes aus und klicken Sie auf "Erstellen". Was die Felder bedeuten, beschreibt der Abschnitt [Tab "Allgemein"](#tab_general). OpenOlat öffnet danach die Einstellungen der Prüfung in Tabs, die die folgenden Abschnitte beschreiben.

Führt der Kurs Termine, machen Sie einen Termin auch direkt zur Prüfung: [Prüfungsmodus aus einem Termin](#exam_from_event)

![Segment "Konfiguration Prüfungsmodus" und Button "Prüfungsmodus hinzufügen" markiert](assets/assessment_management_create_exam_setting_v3_de.png){ class="shadow lightbox" title="Seite Prüfungsverwaltung im Kurs · 2026.10.22" }

Im Segment "Konfiguration Prüfungsmodus" sehen Sie alle für einen Kurs bereits abgehaltenen, laufenden oder geplanten Prüfungen. Die Liste zeigt je Prüfung Titel, Beginn, Ende, Status, "Art des Beginns/Endes", Vorlauf und Nachlauf, in der Spalte "Für" die Teilnehmenden. Zuerst ist der Filter "Relevant" aktiv, der beendete Prüfungen ausblendet. Diese finden Sie mit den Filtern "Beendet" oder "Alle".

Die Einstellungen einer Prüfung ändern Sie, bis die Prüfung beendet ist. Einzelne Felder im Tab "Allgemein" sperrt OpenOlat früher: "Beginn" und "Vorlaufzeit", sobald die Prüfung läuft, "Titel" und "Beschreibung" ab der Nachlaufzeit. Ob und mit welcher Konfiguration die Prüfung den Safe Exam Browser verlangt, legen Sie im [Tab "Safe Exam Browser"](#tab-safe-exam-browser) fest, solange die Prüfung den Status "Geplant" hat.

![Liste der Prüfungsmodi mit Filtern nach Status, darin eine geplante Prüfung mit dem Button "Starten" und eine Prüfung in der Nachlaufzeit, je mit Vorlauf, Nachlauf und Zielgruppe](assets/assessment_management_exam_settings_overview_v3_de.png){ class="shadow lightbox" title="Segment Konfiguration Prüfungsmodus · 2026.10.22" }

Sie erstellen einen Prüfungsmodus vor der Prüfung. Er enthält

* eine Start- und Endzeit,
* auf Wunsch Vor- und Nachlaufzeiten,
* die Teilnehmenden, für die die Prüfung gilt.

Ein Prüfungsmodus kann gelten

* nur für die Teilnehmenden des Kurses,
* nur für die Teilnehmenden ausgewählter Gruppen,
* nur für die Teilnehmenden ausgewählter Produkte des [Course Planner](../area_modules/Course_Planner/index.de.md), sofern das Modul Course Planner eingeschaltet ist; im Course Planner plant Ihre Organisation ihr Bildungsangebot als Produkte mit Durchführungen,
* oder für die Teilnehmenden des Kurses und der ausgewählten Gruppen oder Produkte.

Dadurch ist es möglich, zeitgleich unterschiedlich konfigurierte Prüfungen für verschiedene Gruppen desselben Kurses abzuhalten.

Neben den Teilnehmenden legen Sie im Tab "Einschränkungen Kursbaustein" fest, ob die Teilnehmenden während der Prüfung nur ausgewählte Kursbausteine sehen und welchen Kursbaustein sie beim Start zuerst sehen ("Startbaustein").<br>
Des Weiteren kann der Zugang zur Prüfung auf spezifische IP-Adressen beschränkt oder die Nutzung des [Safe Exam Browsers](http://www.safeexambrowser.org) vorausgesetzt werden.

!!! tip "Tipp"

    Für den Prüfungsmodus wird bevorzugt ein herkömmlicher Kurs empfohlen. Einen Lernpfadkurs erkennen Sie im Kurseditor daran, dass ein Kursbaustein den Tab "Lernpfad" zeigt statt der Tabs "Sichtbarkeit" und "Zugang". Verwenden Sie einen Lernpfadkurs, prüfen Sie im Tab "Lernpfad" der Kursbausteine der Prüfung, dass sie zur Prüfungszeit offen sind: Das "Freigabedatum" liegt vor der Prüfung, die Frist "Zu bearbeiten bis" danach, und bei einer sequenziellen Abfolge der Lernschritte sind die obligatorischen Kursbausteine davor erledigt. Mehr dazu unter [Lernpfadkurs - Kurseditor](Learning_path_course_Course_editor.de.md#tab_learning_path).

    Im herkömmlichen Kurs haben Sie ausserdem die Möglichkeit, im Kurseditor bei einem Kursbaustein in den Tabs "Sichtbarkeit" und "Zugang" die Option "Nur im Prüfungsmodus" zu wählen: `Kurs > Administration > Kurseditor`. Der Kursbaustein ist dann nur sichtbar beziehungsweise zugänglich, während für die Person eine Prüfung läuft. Diese Option steht in Lernpfadkursen nicht zur Verfügung.

!!! info "Vor- und Nachlaufzeit auf 0 setzen"

    Beim Erstellen eines neuen Prüfungsmodus sind Vor- und Nachlaufzeit mit je 10 Minuten vorbelegt. Beide Felder sind Pflichtfelder. Dieser Vorschlagswert lässt sich pro Prüfungsmodus frei überschreiben: auch auf 0, wenn OpenOlat vor bzw. nach der Prüfung nicht gesperrt werden soll. Die 10 Minuten sind fest vorgegeben; tragen Sie die 0 deshalb in jedem Prüfungsmodus einzeln ein. Einen anderen Vorgabewert übernimmt nur ein Prüfungsmodus aus einem Termin: Er erhält Vor- und Nachlaufzeit aus den Vorgabewerten des Kurses oder der System-Administration, siehe [Prüfungsmodus aus einem Termin](#exam_from_event).

---


## Tab "Allgemein" {: #tab_general}

![Tab "Allgemein" mit den gerahmten Feldern Titel, Beschreibung, Beginn, Vorlaufzeit, Ende, Nachlaufzeit und Art des Beginns/Endes, in denen Sie Zeitraum und Ablauf der Prüfung festlegen](assets/assessment_management_create_exam_setting_tab_general_v2_de.png){ class="shadow lightbox" title="Tab Allgemein einer Prüfung · 2026.12.02" }

Titel und Beschreibung sehen die Teilnehmenden im Fenster "Aktuelle Prüfung", das sie über die Prüfung informiert. Daneben legen Sie in diesem Tab fest:

**Beginn**: Legen Sie hier Datum und Uhrzeit für den Beginn der Prüfung fest.

**Vorlaufzeit**: Die Vorlaufzeit in Minuten sperrt OpenOlat während der angegebenen Dauer vor Prüfungsbeginn für die Personen, für die die Prüfung gilt. Sie sehen dann nur das Fenster "Aktuelle Prüfung"; den Button "Zur Prüfung" darin klicken sie erst ab dem Beginn an.

**Ende**: Legen Sie hier Datum und Uhrzeit für das Ende der Prüfung fest.

**Nachlaufzeit**: Geben Sie eine Nachlaufzeit in Minuten an, bleibt OpenOlat während dieser Dauer im Anschluss an die Prüfung noch gesperrt.

Vorlaufzeit und Nachlaufzeit regeln, wie lange OpenOlat gesperrt ist, nicht wie lange der Test dauert. Wie Prüfungsmodus, Testzeitraum, Zeitbeschränkung und Verlängerung zusammenwirken, zeigt [Wie hängen die Zeiten einer Prüfung zusammen?](../../manual_how-to/exam_preparation/exam_preparation.de.md#exam_times)

**Art des Beginns/Endes**: Wählen Sie, ob die Prüfung "Automatisch" zur konfigurierten Zeit beginnt und endet oder "Manuell". Bei "Manuell" startet und beendet eine Person die Prüfung am Prüfungstag selbst. Wer das darf, beschreibt der Abschnitt [Wer eine Prüfung manuell starten und beenden kann](#start_stop_rights).

---


## Tab "Einschränkungen Kursbaustein"

![Eingeschalteter Schalter "Zugriff auf Kursbaustein einschränken" mit dem gewählten Kursbaustein und dem Startbaustein](assets/assessment_management_create_exam_setting_tab_element_restriction_v2_de.png){ class="shadow lightbox" title="Tab Einschränkungen Kursbaustein einer Prüfung · 2026.10.22" }

**Zugriff auf Kursbaustein einschränken**: Um die Prüfung auf ausgewählte Kursbausteine des betroffenen Kurses zu beschränken, schalten Sie hier den Schalter ein, und klicken Sie dann auf die Schaltfläche "Kursbausteine auswählen". Es öffnet sich eine Liste aller Kursbausteine des Kurses. Wählen Sie die Kursbausteine aus, die den Teilnehmenden während der Prüfung angezeigt werden sollen. Alle anderen Kursbausteine blendet OpenOlat für die Dauer der Prüfung aus. Ist der Schalter eingeschaltet, wählen Sie mindestens einen Kursbaustein, sonst meldet OpenOlat beim Speichern "Bitte wählen Sie die entsprechenden Kursbausteine."

Ob Sie den Zugriff einschränken, entscheiden Sie je Prüfung. Ist der Schalter ausgeschaltet, erreichen die Teilnehmenden während der Prüfung den ganzen Kurs wie sonst auch: alle Kursbausteine, die ihnen auch ausserhalb der Prüfung offenstehen. Ausserhalb des Kurses bleibt OpenOlat in beiden Fällen gesperrt, und in der Vor- und Nachlaufzeit sehen die Teilnehmenden nur das Fenster "Aktuelle Prüfung". Einzelne Kursbausteine nur während der Prüfung zeigen, ohne die übrigen auszublenden, können Sie im herkömmlichen Kurs auch mit der Option "Nur im Prüfungsmodus", siehe den Tipp im Abschnitt [Prüfungsmodus hinzufügen](#add_assessment_mode).

**Startbaustein**: Soll den Teilnehmenden ein bestimmter Kursbaustein direkt beim Start angezeigt werden, klicken Sie auf "Kursbaustein auswählen" und wählen einen Kursbaustein aus. Ist "Zugriff auf Kursbaustein einschränken" eingeschaltet, stehen nur die Kursbausteine zur Wahl, die Sie dort ausgewählt haben, weil die übrigen während der Prüfung ausgeblendet sind. Ist der Schalter ausgeschaltet, ist jeder Kursbaustein des Kurses wählbar. Wählen Sie bei eingeschaltetem Schalter danach andere Kursbausteine aus, sodass der Startbaustein nicht mehr darunter ist, meldet OpenOlat beim Speichern unter dem Startbaustein: Der Startbaustein muss unter "Zugriff auf Kursbaustein einschränken" ausgewählt werden. [:octicons-tag-16:{ title="ab Release 20.2.1 (OO-9147)" }](https://track.frentix.com/issue/OO-9147)

Ohne Startbaustein öffnet der Button "Zur Prüfung" im Fenster "Aktuelle Prüfung" den Kurs, ohne einen bestimmten Kursbaustein anzusteuern. Die Teilnehmenden wählen den Kursbaustein dann selbst im Kurs.

---


## Tab "Zugang"

![Checkbox "Einschränkung auf IP-Adressen", die vier Optionen unter "Teilnehmende" und die Checkbox "Prüfungskonfiguration auch bei Betreuenden anwenden"](assets/assessment_management_create_exam_setting_tab_access_v2_de.png){ class="shadow lightbox" title="Tab Zugang einer Prüfung · 2026.10.22" }

**Einschränkung auf IP-Adressen**: Um eine Ausführung der Prüfung nur an bestimmten Computern oder Orten zuzulassen, markieren Sie hier die Checkbox und tragen dann im Feld "Zulässige IP-Adressen" je Zeile eine Angabe ein: eine einzelne Adresse wie 192.168.1.20, einen Bereich wie 192.168.1.1-192.168.1.50 oder ein Netz wie 192.168.1.0/24. Die Adressen sollten Sie von Ihrer Informatik-Abteilung erhalten können. Sie können dadurch z.B. verhindern, dass Teilnehmende eine Prüfung von zuhause ablegen.

**Teilnehmende**: Hier legen Sie fest, für welche Teilnehmenden die Prüfung gültig ist. Wählen Sie aus den folgenden Optionen aus:

* "Nur Kursteilnehmende": die Teilnehmer:innen des Kurses, auch wenn sie über den Course Planner eingetragen sind. Mitglieder von Gruppen des Kurses gehören nur dazu, wenn sie zugleich Teilnehmer:innen des Kurses sind.
* "Nur Gruppenteilnehmende"
* "Nur CPL Teilnehmende", sofern das Modul Course Planner eingeschaltet ist. CPL steht für Course Planner.
* "Teilnehmer:innen des Kurses und der ausgewählten Gruppen", bei eingeschaltetem Course Planner "Teilnehmer:innen des Kurses und der ausgewählten Gruppen oder Produkte"

Ist eine Option mit Gruppen ausgewählt, wählen Sie über die Schaltflächen "Gruppen auswählen" oder "Lernbereiche auswählen" die betroffenen Gruppen aus. Ein Lernbereich fasst mehrere Gruppen des Kurses zusammen; wählen Sie ihn, gilt die Prüfung für alle Gruppen darin. Gilt die Prüfung für Teilnehmende des Course Planner, wählen Sie die Produkte über die Schaltfläche "Produkt auswählen" aus. Bei "Nur Gruppenteilnehmende" ist mindestens eine Gruppe oder ein Lernbereich Pflicht, bei "Nur CPL Teilnehmende" mindestens ein Produkt, bei der Option mit Kurs und Gruppen mindestens eine Gruppe, ein Lernbereich oder ein Produkt.

**Prüfungskonfiguration auch bei Betreuenden anwenden**: Ist diese Option gewählt, gilt der Prüfungsmodus auch für die Betreuer:innen der gewählten Teilnehmenden: für die Betreuer:innen des Kurses, der gewählten Gruppen oder der gewählten Produkte, je nach Option unter "Teilnehmende". Wie die Teilnehmenden erreichen sie während der Prüfung in OpenOlat nur noch die Prüfung. Soll eine Betreuer:in als Aufsicht die Prüfung manuell starten, lassen Sie die Option ausgeschaltet: [Wer eine Prüfung manuell starten und beenden kann](#start_stop_rights)

!!! note "Hinweis"

    Für Kursbesitzer:innen gilt der Prüfungsmodus nicht. Sie arbeiten während der Prüfung normal in OpenOlat weiter, auch in ihrem Kurs.

---


## Tab "Safe Exam Browser" [:octicons-tag-16:{ title="ab Release 20.3 (OO-9159)" }](https://track.frentix.com/issue/OO-9159) {: #tab-safe-exam-browser}

![Tab "Safe Exam Browser" mit dem gerahmten, ausgeschalteten Schalter "Safe Exam Browser verwenden"; die weiteren Felder erscheinen erst nach dem Einschalten](assets/assessment_management_create_exam_setting_tab_seb_v2_de.png){ class="shadow lightbox" title="Tab Safe Exam Browser einer Prüfung · 2026.12.02" }

**Safe Exam Browser verwenden**: Der Prüfungsmodus allein beschränkt, was die Teilnehmenden in OpenOlat erreichen. Der [Safe Exam Browser](http://www.safeexambrowser.org) (SEB) sichert zusätzlich den Computer ab, indem er ihn in den sogenannten Kioskmodus versetzt. So können Teilnehmende während der Prüfung keine unerlaubten Quellen nutzen. Öffnen die Teilnehmenden die Prüfung ohne SEB, teilt OpenOlat ihnen mit, dass die Prüfung den SEB braucht und was sie als Nächstes tun: [Hinweise zum Safe Exam Browser](#seb_dialogs). Erst wenn OpenOlat im Safe Exam Browser geöffnet ist, können sie die Prüfung ablegen. Wenn Sie zum ersten Mal eine Prüfung mit dem SEB einrichten, führt Sie die Anleitung zur [Vorbereitung einer Prüfung mit dem Safe Exam Browser](../../manual_how-to/SEB/SEB.de.md) durch den ganzen Ablauf, von der Installation des SEB auf den Rechnern der Teilnehmenden bis zum Beenden der Prüfung.

![Markierte Auswahl SEB-Konfiguration mit Aus Vorlage (empfohlen), Benutzerdefiniert und Mit manuellen Keys, darunter Vorlage, Vorlage Typ und Prüfungsmodus-spezifische Konfiguration](assets/assessment_management_create_exam_setting_tab_seb_fields_v2_de.png){ class="shadow lightbox" title="Tab Safe Exam Browser einer Prüfung · 2026.10.02" }

**SEB-Konfiguration** [:octicons-tag-16:{ title="ab Release 20.3.10 / 21.0.4 (OO-9730)" }](https://track.frentix.com/issue/OO-9730): Legen Sie fest, woher der Safe Exam Browser seine Einstellungen für diese Prüfung bezieht. Drei Arten stehen zur Auswahl:

- **Aus Vorlage (empfohlen)**: Die Einstellungen kommen aus einer Vorlage. Über den Konfigurationsschlüssel, eine Kennung, die aus den Einstellungen berechnet wird, prüft OpenOlat, ob der Safe Exam Browser der Teilnehmenden mit genau dieser Konfiguration läuft.
- **Benutzerdefiniert**: Sie erstellen eine eigene Konfiguration für diese Prüfung. Ist die als Standard markierte Vorlage ein Formular (siehe "Vorlage Typ" unten), sind ihre Werte vorbelegt, sonst die Standardwerte von OpenOlat.
- **Mit manuellen Keys**: Sie verwenden eine eigene SEB-Datei, die ausserhalb von OpenOlat gepflegt wird, und tragen deren Safe Exam Browser Keys im Feld "Safe Exam Browser Keys" ein. Den Key einer Datei, den Browser Exam Key, zeigt der Safe Exam Browser in seinen Einstellungen im Bereich "Exam": unter Windows im Konfigurationswerkzeug des SEB, unter macOS in den Einstellungen des SEB. Der Key ändert sich mit jeder Einstellung der Datei und mit der Version des SEB. Mehrere Keys trennen Sie mit einem Zeilenumbruch.

Die Wahl gilt nur für diese Prüfung. Die Einstellung "Safe Exam Browser - Art der Benutzung" der System-Administration wirkt nicht auf sie, sondern nur auf Prüfungen, die aus einem Termin entstehen: [Prüfungsmodus aus einem Termin](#exam_from_event)

**Vorlage**: Erscheint bei "Aus Vorlage (empfohlen)". Mit den beiden Schaltflächen wählen Sie die Quelle der Vorlage:

- **System**: Wählen Sie im Dropdown eine der aktiven Konfigurationsvorlagen, die Systemadministrator:innen in der System-Administration bereitstellen. Die Vorlage, die sie dort mit "Als Standard setzen" markiert haben, ist vorausgewählt. Wurde eine gespeicherte Vorlage nachträglich deaktiviert, bleibt sie ausgewählt, bis eine andere Vorlage gewählt wird. Die Prüfung läuft weiter mit den Einstellungen dieser Vorlage; deaktiviert ist die Vorlage nur für die Auswahl in weiteren Prüfungen.
- **Eigenes**: Laden Sie mit "Hochladen" eine eigene SEB-Datei hoch. Eine SEB-Datei erstellen Sie mit dem Safe Exam Browser selbst: unter Windows mit seinem Konfigurationswerkzeug, unter macOS in seinen Einstellungen. OpenOlat liest die Einstellungen aus der Datei, berechnet den Konfigurationsschlüssel und zeigt die Einstellungen schreibgeschützt an. Die Datei darf nicht verschlüsselt sein. Ist sie verschlüsselt oder mit einem Passwort geschützt, meldet OpenOlat beim Hochladen: "Die Konfigurationsdatei kann nicht gelesen werden. Bitte stellen Sie sicher, dass die Datei nicht verschlüsselt oder passwortgeschützt ist."

!!! tip "Voraussetzung"
    Die Vorlagenauswahl "System" steht nur zur Verfügung, wenn in der System-Administration unter `Administration > e-Assessment > Prüfungsverwaltung > Segment "Safe-Exam-Browser-Konfiguration"` mindestens eine aktive Vorlage angelegt ist.

**Vorlage Typ**: Zeigt, ob die Vorlage ein "Formular" oder eine "SEB-Datei" ist. Ein Formular haben Systemadministrator:innen in OpenOlat Feld für Feld ausgefüllt, eine SEB-Datei haben sie hochgeladen. Bei einem Formular steht daneben der Button "Kopie erstellen und anpassen": Er übernimmt die Werte der Vorlage in eine Konfiguration "Benutzerdefiniert", die Sie für diese Prüfung ändern können.

**Hinweis für Autoren**: Haben Systemadministrator:innen in der gewählten Vorlage einen Hinweis für die Personen hinterlegt, die Prüfungen einrichten, erscheint er hier.

Unter der Überschrift "Prüfungsmodus-spezifische Konfiguration" stehen die Einstellungen, die für genau diese Prüfung gelten:

**Herunterladbare Konfigurationsdatei**: Legt fest, ob Teilnehmende die SEB-Konfigurationsdatei für diese Prüfung selbst herunterladen können. Öffnen sie die Datei, startet der Safe Exam Browser direkt mit der Prüfung. Das Feld erscheint bei "Aus Vorlage (empfohlen)" und "Benutzerdefiniert".

- **"Ja"**: Das Fenster "Aktuelle Prüfung", in dem OpenOlat die Teilnehmenden über die Prüfung informiert, zeigt ihnen den Button "Konfigurationsdatei herunterladen". Er erscheint, wenn sie OpenOlat ohne den Safe Exam Browser öffnen, und beim Hinweis "Der Safe Exam Browser nutzt eine andere Konfiguration".
- **"Nein"**: Die Teilnehmenden erhalten die Datei von Ihnen oder von der Aufsicht. Läuft ihr Safe Exam Browser mit einer anderen Konfiguration, verweist der Hinweis sie an die Prüfungsaufsicht.

Was die Teilnehmenden im Fenster sehen und jeweils tun, beschreibt der Abschnitt [Hinweise zum Safe Exam Browser](#seb_dialogs).

Die Konfigurationsdatei der Prüfung laden Personen mit Zugriff auf die Prüfungsverwaltung in der Liste der Prüfungen in der Spalte "SEB" herunter: `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungsmodus"`. Sie schicken die Datei den Teilnehmenden, oder die Aufsicht startet damit den Safe Exam Browser auf den Prüfungsrechnern.

**Hinweis für Teilnehmende**: Ein Text, den die Teilnehmenden im Fenster "Aktuelle Prüfung" sehen, über dem Button "Zur Prüfung" und unter jedem der [Hinweise zum Safe Exam Browser](#seb_dialogs). Schreiben Sie hier zum Beispiel, wie die Teilnehmenden die Aufsicht erreichen.

**Beenden von SEB erlauben**: Erlaubt den Prüfungsteilnehmenden, den Safe Exam Browser nach Abgabe der Prüfung zu beenden. Ist die Option ausgeschaltet, verlassen sie den Safe Exam Browser nach dem Ende der Prüfung mit dem Button "SafeExamBrowser schliessen" im Fenster "Aktuelle Prüfung". Diesen Button zeigt OpenOlat, wenn in den Detaileinstellungen der Konfiguration "Link um SEB nach der Prüfung zu verlassen" eingeschaltet ist. [:octicons-tag-16:{ title="ab Release 20.3.9 / 21.0.3 (OO-9740)" }](https://track.frentix.com/issue/OO-9740)

**Beenden/Entsperren-Kennwort**: Erscheint, wenn "Beenden von SEB erlauben" eingeschaltet ist. Mit diesem Kennwort beenden die Teilnehmenden den Safe Exam Browser. Sie oder die Aufsicht geben es ihnen bekannt, zum Beispiel wenn sie den Prüfungsraum verlassen. [:octicons-tag-16:{ title="ab Release 20.3.9 / 21.0.3 (OO-9743)" }](https://track.frentix.com/issue/OO-9743)

- **Bei "Benutzerdefiniert"**: Das Kennwort gehört zur eigenen Konfiguration der Prüfung.
- **Bei einer SEB-Datei, aus dem System oder hochgeladen**: Das Kennwort überschreibt das Kennwort der Datei für genau diese Prüfung. Unter dem Feld steht dann der Hinweis "Überschreibt das Passwort der Vorlage. Der Config Key wird automatisch neu berechnet." Der Config Key ist der Konfigurationsschlüssel. Die Teilnehmenden brauchen danach die Konfigurationsdatei mit dem neuen Kennwort. Läuft ihr Safe Exam Browser noch mit der alten Datei, meldet OpenOlat ["Der Safe Exam Browser nutzt eine andere Konfiguration"](#seb_dialogs).
- **Kennwort während der Prüfung nachsehen**: Bei einer SEB-Datei sieht die Aufsicht das Kennwort im Bewertungswerkzeug unter `Kurs > Administration > Bewertungswerkzeug`. Der Bereich "Prüfungsmodus" zeigt bei der Prüfung "Beenden-Passwort vorhanden", das Augen-Symbol ("Passwort ansehen") blendet das Kennwort ein. Bei einem Formular und bei "Benutzerdefiniert" geben Sie der Aufsicht das Kennwort vor der Prüfung.

Welcher Wert gilt, hängt von der Vorlage ab:

- **Formular aus dem System**: Die Prüfung übernimmt "Hinweis für Teilnehmende", "Beenden von SEB erlauben" und das Kennwort aus der Vorlage. Diese Felder sind nicht änderbar. Pro Prüfung legen Sie nur "Herunterladbare Konfigurationsdatei" fest.
- **SEB-Datei und "Benutzerdefiniert"**: Die Prüfung speichert ihre eigenen Werte. Beim erneuten Öffnen der Prüfung und nach einem Tabwechsel zeigen die Felder diese gespeicherten Werte, nicht die Werte der Vorlage.

Wählen Sie eine andere Vorlage, ersetzen deren Werte die Werte in den Feldern. Speichern Sie Ihre Eingaben, bevor Sie den Tab wechseln: Beim Wechsel lädt OpenOlat den Tab neu, ungespeicherte Eingaben gehen verloren. [:octicons-tag-16:{ title="ab Release 20.3.9 / 21.0.3 (OO-9741)" }](https://track.frentix.com/issue/OO-9741)

Bei "Mit manuellen Keys" zeigt der Teil "Prüfungsmodus-spezifische Konfiguration" nur "Hinweis für Teilnehmende". Darunter steht das Pflichtfeld "Safe Exam Browser Keys".

Unter der Überschrift "Konfiguration anhand der Vorlage" stehen bei einem Formular und bei "Benutzerdefiniert" die Detaileinstellungen des Safe Exam Browser, darunter der "Konfigurationsschlüssel der gespeicherten Konfiguration". Ändern lassen sie sich nur bei "Benutzerdefiniert". Bei einer SEB-Datei zeigt stattdessen der Abschnitt "Konfiguration anhand der SEB-Datei Vorlage" die Einstellungen der Datei schreibgeschützt an.

![Aus der Vorlage übernommene SEB-Detaileinstellungen wie Browser-Ansichtsmodus, Taskleiste und Konfigurationsschlüssel, schreibgeschützt](assets/assessment_management_create_exam_setting_tab_seb_config_v1_de.png){ class="shadow lightbox" title="Abschnitt Konfiguration anhand der Vorlage" }

---


## Prüfungsmodus aus einem Termin [:octicons-tag-16:{ title="ab Release 14.0 (OO-4045)" }](https://track.frentix.com/issue/OO-4045) {: #exam_from_event}

Findet eine Prüfung zu einem Termin des Kurses statt, machen Sie den Termin direkt zur Prüfung, ohne einen Prüfungsmodus von Grund auf anzulegen. Ein Termin ist eine planbare Unterrichtseinheit mit Datum, Raum und Dozierenden. Termine führt ein Kurs, wenn dort die Termin- und Absenzenverwaltung eingeschaltet ist. Das tun Kursbesitzer:innen in den Kurseinstellungen: [Konfiguration Termin- und Absenzenverwaltung im Kurs](Course_Settings_Execution.de.md#config_event_and_absence_management). Betreuer:innen finden die Termine im Werkzeug "Termine" in der Toolbar des Kurses.

Wählen Betreuer:innen oder Kursbesitzer:innen im 3-Punkte-Menü eines Termins "Als Prüfung markieren", legt OpenOlat einen Prüfungsmodus an und öffnet den Dialog "Prüfung". Den Eintrag zeigt OpenOlat nur, wenn die Option "Termin kann als Prüfung markiert werden" eingeschaltet ist: in den Kurseinstellungen oder, wenn der Kurs die Standardkonfiguration nicht überschreibt, in der System-Administration. Wer den Eintrag erhält und warum er fehlen kann, beschreibt die Seite zur Toolbar: [Termin als Prüfung markieren](../learningresources/Toolbar_Events.de.md#mark_event_as_exam)

Der Dialog ist kürzer als der eines direkt angelegten Prüfungsmodus und hat keine Tabs:

![Dialog mit Titel, Beschreibung, Datum und Zeit samt Vor- und Nachlaufzeit, Teilnehmenden, Kursbausteinen und dem Schalter Safe Exam Browser verwenden](assets/assessment_mode_event_exam_dialog_v1_de.png){ class="shadow lightbox" title="Dialog Prüfung zu einem Termin · 2026.10.02" }

- **Titel** und **Beschreibung**: Der Titel ist ein Pflichtfeld.
- **Datum und Zeit**: übernommen aus dem Termin. In Klammern stehen Vorlaufzeit und Nachlaufzeit in Minuten, zum Beispiel "(-10/+10 Min.)". Woher sie kommen, steht unter dieser Liste.
- **Teilnehmende**: übernommen aus dem Termin.
- **Kursbaustein auswählen**: Pflichtfeld. Mit "Kursbausteine auswählen" legen Sie fest, auf welche Kursbausteine die Teilnehmenden während der Prüfung zugreifen. Anders als bei einem direkt angelegten Prüfungsmodus ist die Einschränkung auf Kursbausteine hier immer eingeschaltet.
- **Safe Exam Browser verwenden**: schaltet den Safe Exam Browser für diese Prüfung ein.
- **Zulässige IP-Adressen**: erscheint, wenn die Vorgabewerte erlaubte IP-Adressen enthalten, und ist nicht änderbar.

Vorlaufzeit, Nachlaufzeit und die zulässigen IP-Adressen übernimmt OpenOlat beim Markieren des Termins aus den Vorgabewerten. Wo diese stehen, hängt von der Einstellung "Standardkonfiguration überschreiben" ab. Sie steht in den Kurseinstellungen im Abschnitt "Konfiguration Termin- und Absenzenverwaltung im Kurs" unter `Kurs > Administration > Einstellungen > Tab "Durchführung"`:

- **"Ja"**: Es gelten die Felder "Vorlaufzeit", "Nachlaufzeit" und "Erlaubte IP-Adressen" in demselben Abschnitt; "Erlaubte IP-Adressen" erscheint im Dialog als "Zulässige IP-Adressen". Mehr dazu unter [Termin kann als Prüfung markiert werden](Course_Settings_Execution.de.md#event_as_exam).
- **"Nein"**: Es gelten die Vorgaben der System-Administration unter `Administration > Module > Termine und Absenzen`, siehe [Modul Termine und Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md#event_as_exam).

Ändern Sie die Vorgabewerte später, behalten bereits erstellte Prüfungen ihre Werte.

Nach dem Einschalten von "Safe Exam Browser verwenden" zeigt der Dialog keine Auswahl "SEB-Konfiguration". Die Art legt die System-Administration mit der Einstellung ["Safe Exam Browser - Art der Benutzung"](../../manual_admin/administration/Modules_Events_and_Absences.de.md#seb_type_of_use) für alle Prüfungen aus Terminen fest:

- **Aus Vorlage (empfohlen)**: Im Feld "Konfiguration" wählen Sie eine der aktiven Vorlagen, die als Standard markierte ist vorausgewählt. "Bereitgestellte Konfiguration anzeigen" zeigt die Einstellungen der gewählten Vorlage. Ob Teilnehmende die Konfigurationsdatei herunterladen können, legt die System-Administration fest.
- **Mit manuellen Keys**: Das Feld "Safe Exam Browser Keys" zeigt die Keys aus den Vorgabewerten: bei "Standardkonfiguration überschreiben" auf "Ja" aus dem Feld "Safe Exam Browser Key" der Kurseinstellungen, sonst aus der Vorgabe der System-Administration. Im Dialog sind sie nicht änderbar.

![Eingeschalteter Schalter Safe Exam Browser verwenden mit dem Feld Konfiguration und dem Link Bereitgestellte Konfiguration anzeigen](assets/assessment_mode_event_exam_seb_template_v1_de.png){ class="shadow lightbox" title="Dialog Prüfung zu einem Termin · 2026.10.02" }

![Eingeschalteter Schalter Safe Exam Browser verwenden mit dem nicht änderbaren Feld Safe Exam Browser Keys](assets/assessment_mode_event_exam_seb_keys_v1_de.png){ class="shadow lightbox" title="Dialog Prüfung zu einem Termin · 2026.10.02" }

Eine Prüfung aus einem Termin erscheint auch in der Prüfungsverwaltung des Kurses und öffnet dort denselben Dialog. Direkt in der Prüfungsverwaltung angelegte Prüfungsmodi wählen die Art dagegen pro Prüfung im Feld "SEB-Konfiguration", siehe [Tab "Safe Exam Browser"](#tab-safe-exam-browser).

---


## Prüfung durchführen

Teilnehmende, die einer Prüfung zugeteilt sind, werden zu Beginn der Prüfung bzw. zu Beginn der Vorlaufzeit über den Start der Prüfung informiert: OpenOlat zeigt ihnen das Fenster "Aktuelle Prüfung". Verlangt die Prüfung den Safe Exam Browser, prüft OpenOlat ihn in diesem Fenster, siehe [Hinweise zum Safe Exam Browser](#seb_dialogs). Sollte OpenOlat durch eine Nachlaufzeit am Ende der Prüfung noch gesperrt sein, werden die Teilnehmenden ebenfalls darüber informiert.

![Fenster "Aktuelle Prüfung" in der Vorlaufzeit: Kurs, Zeitraum und Sperrhinweise, dazu der Countdown bis zum Prüfungsbeginn und der noch nicht klickbare Button "Zur Prüfung"](assets/assessment_management_exam_info1_v2_de.png){ class="shadow lightbox" title="Fenster Aktuelle Prüfung für Teilnehmende · 2026.12.07" }

Ist bei "Art des Beginns/Endes" die Option "Manuell" gewählt, startet eine Person die Prüfung selbst, zum Beispiel die Aufsicht im Prüfungsraum, sobald alle bereit sind. Dafür zeigt die Übersicht des [Bewertungswerkzeugs](Assessment_tool_overview/index.de.md) im Bereich "Prüfungsmodus" bei der Prüfung den Button "Prüfung starten". Das Bewertungswerkzeug öffnen Sie unter: `Kurs > Administration > Bewertungswerkzeug`. Der Button erscheint ab dem Tag, an dem die Prüfung beginnt, und nicht erst zur konfigurierten Uhrzeit. Wer ihn sieht, beschreibt der Abschnitt [Wer eine Prüfung manuell starten und beenden kann](#start_stop_rights).

![Bewertungswerkzeug und Bereich Prüfungsmodus in der Vorlaufzeit markiert, darin die Zeile "3 von maximal 3 Teilnehmer:innen warten auf Prüfungsstart." über dem Button "Prüfung starten"](assets/assessment_management_exam_coach_v3_de.png){ class="shadow lightbox" title="Übersicht des Bewertungswerkzeugs · 2026.12.07" }

Bei manuellem Start beginnt die Prüfung, sobald jemand "Prüfung starten" klickt, auch vor oder nach der geplanten Uhrzeit. OpenOlat verschiebt das Ende um dieselbe Zeit, die konfigurierte Prüfungsdauer bleibt also gleich. Klickt niemand vorher, beginnt die Vorlaufzeit zur geplanten Zeit vor dem konfigurierten Beginn und dauert, bis jemand "Prüfung starten" klickt. Bis dahin sehen die Teilnehmenden das Fenster "Aktuelle Prüfung", den Button "Zur Prüfung" darin klicken sie noch nicht an. Ohne Vorlaufzeit bleibt OpenOlat bis zum Klick auf "Prüfung starten" offen: Die Prüfung behält den Status "Geplant", und die Teilnehmenden arbeiten normal weiter, auch nach der geplanten Uhrzeit. Beendet ist eine Prüfung mit manuellem Ende erst, wenn jemand "Prüfung beenden" klickt.

Während der Prüfung verfolgen Betreuer:innen den Prüfungsmodus in der Übersicht des Bewertungswerkzeugs.

Im Bewertungswerkzeug bewerten sie auch Aufgaben und Freitextfragen von Tests direkt und geben die Bewertung für die Teilnehmenden frei. So lässt sich eine Prüfung gleich im Anschluss besprechen.


### Hinweise zum Safe Exam Browser [:octicons-tag-16:{ title="ab Release 21.2 (OO-10023)" }](https://track.frentix.com/issue/OO-10023) {: #seb_dialogs}

Verlangt eine Prüfung den Safe Exam Browser (SEB), prüft OpenOlat im Fenster "Aktuelle Prüfung", ob die Teilnehmenden den SEB in der richtigen Version und mit der Konfiguration dieser Prüfung verwenden. Ist alles richtig, erscheint der Button "Zur Prüfung". Sonst sagt ein Hinweis den Teilnehmenden genau, was sie tun. So beheben sie das Problem selbst, und die Aufsicht erkennt am Titel des Hinweises die Ursache.

OpenOlat stellt drei Fragen nacheinander. Das erste Nein bestimmt den Hinweis:

1. Ist OpenOlat im SEB geöffnet?
2. Hat der SEB die verlangte Mindestversion? Diese Frage stellt OpenOlat, wenn Systemadministrator:innen in der System-Administration eine [Mindestversion erzwingen](../../manual_admin/administration/e-Assessment_AssessmentMgmt.de.md#enforce_min_seb_version).
3. Läuft der SEB mit der Konfiguration dieser Prüfung?

![Safe Exam Browser, Mindestversion, Konfiguration: drei Fragen, je ein Hinweis bei Nein, am Ende "Zur Prüfung"](assets/assessment_mode_seb_check_v1_de.svg){ class="shadow lightbox" title="Prüfung des Safe Exam Browser im Fenster Aktuelle Prüfung · 2026.12.22" }

| Hinweis | Bedeutung | Nächster Schritt für Teilnehmende |
| :--- | :--- | :--- |
| "Die Prüfungsumgebung wird geprüft." | OpenOlat prüft den Browser. Das dauert höchstens fünf Sekunden. | Kurz warten, bis der Button "Zur Prüfung" oder ein Hinweis erscheint. |
| "Diese Prüfung braucht den Safe Exam Browser" | OpenOlat ist in einem anderen Browser geöffnet. Der Hinweis erscheint dort auch, wenn der SEB auf dem Computer installiert ist. | **SEB installieren**: "Safe Exam Browser herunterladen" klicken, falls er noch fehlt.<br>**Prüfung starten**: "Konfigurationsdatei herunterladen" klicken und die Datei öffnen. Der SEB startet direkt mit der Prüfung. Fehlt der Button, gibt die Aufsicht die Datei ab. |
| "Bitte aktualisieren Sie den Safe Exam Browser" | Der SEB ist zu alt. Der Text nennt die Mindestversion für das Betriebssystem des Computers. | Den SEB von der [Website des Herstellers](http://www.safeexambrowser.org) aktualisieren und die Prüfung mit der Konfigurationsdatei erneut starten. |
| "Der Safe Exam Browser nutzt eine andere Konfiguration" | Der SEB läuft, aber mit einer anderen Konfigurationsdatei, zum Beispiel mit jener einer früheren Prüfung. | "Konfigurationsdatei herunterladen" klicken und die Datei öffnen. Lehnt der SEB sie ab, hilft der Absatz unter dieser Tabelle. Fehlt der Button, gibt die Aufsicht die Datei ab. |

![Hinweis "Diese Prüfung braucht den Safe Exam Browser" mit den Buttons "Safe Exam Browser herunterladen" und "Konfigurationsdatei herunterladen": So kommen Teilnehmende in die Prüfung](assets/assessment_mode_seb_required_v1_de.png){ class="shadow lightbox" title="Fenster Aktuelle Prüfung ohne Safe Exam Browser · 2026.12.23" }

**Woher die Konfigurationsdatei kommt**: Den Button "Konfigurationsdatei herunterladen" zeigt OpenOlat, wenn im [Tab "Safe Exam Browser"](#tab-safe-exam-browser) der Prüfung "Herunterladbare Konfigurationsdatei" auf "Ja" steht. Bei "Nein" erhalten die Teilnehmenden die Datei von Ihnen oder von der Aufsicht. Auch bei "Mit manuellen Keys" braucht der Start eine Datei: Die Teilnehmenden starten den SEB mit Ihrer eigenen SEB-Datei, die Sie ihnen vor der Prüfung geben. Der Button erscheint bei dieser Art nie.

**Der laufende SEB lehnt die neue Konfigurationsdatei ab**: Die Teilnehmenden beenden den SEB, öffnen OpenOlat in einem anderen Browser und laden die Datei dort herunter. Öffnen sie die Datei, startet der SEB mit der richtigen Konfiguration. Fragt der SEB beim Beenden nach einem Kennwort oder fehlt der Button zum Herunterladen, hilft die Aufsicht.

**Einschränkung auf IP-Adressen**: Ist die Prüfung auf bestimmte IP-Adressen beschränkt, prüft OpenOlat vor den drei Fragen das Netzwerk. Im falschen Netzwerk steht im Fenster "Sie sind nicht im richtigen Netzwerk.", ein Hinweis zum SEB folgt erst im richtigen Netzwerk.


### Wie viele Teilnehmende schon in OpenOlat waren [:octicons-tag-16:{ title="ab Release 15.2 (OO-4766)" }](https://track.frentix.com/issue/OO-4766) {: #participant_count}

Vor und während einer Prüfung wollen Sie wissen, ob alle Teilnehmenden da sind. Dafür zeigt der Bereich "Prüfungsmodus" des Bewertungswerkzeugs bei der Prüfung eine Zeile wie "3 von maximal 20 Teilnehmer:innen warten auf Prüfungsstart." Im Bild der Übersicht des Bewertungswerkzeugs oben steht sie direkt über dem Button "Prüfung starten", dort mit "3 von maximal 3": Alle drei Personen, für die die Prüfung gilt, sind gezählt. Wann das Bewertungswerkzeug den Bereich "Prüfungsmodus" überhaupt zeigt, beschreibt die Seite [Bewertungswerkzeug - Übersicht](Assessment_tool_overview/index.de.md).

* Die zweite Zahl, nach "maximal", zählt alle Personen, für die die Prüfung gilt: die Teilnehmenden, die Sie im Tab "Zugang" unter "Teilnehmende" festgelegt haben, und bei eingeschalteter Option "Prüfungskonfiguration auch bei Betreuenden anwenden" auch deren Betreuer:innen. Bei einer Prüfung aus einem [Termin](#exam_from_event) sind es die Teilnehmenden des Termins.
* Die erste Zahl zählt, wie viele davon schon in OpenOlat waren. Solange die Prüfung den Status "Geplant" hat, zählt jede dieser Personen mit, die gerade in OpenOlat eingeloggt ist, auch ausserhalb des Kurses. Den Status "Geplant" hat die Prüfung vor der [Vorlaufzeit](#tab_general), ohne Vorlaufzeit bis zum Beginn und bei manuellem Start ohne Vorlaufzeit bis zum Klick auf "Prüfung starten". Ab der Vorlaufzeit zählt, wer im Fenster "Aktuelle Prüfung" auf den Start wartet oder die Prüfung mit dem Button "Zur Prüfung" in diesem Fenster schon geöffnet hat. Verlangt die Prüfung den Safe Exam Browser, wartet ab der Vorlaufzeit nur, wer OpenOlat im Safe Exam Browser mit der Konfiguration der Prüfung geöffnet hat.
* Die erste Zahl sinkt nicht, wenn sich eine gezählte Person wieder abmeldet: Wer einmal gezählt ist, bleibt in der Zahl. Wer vor der Vorlaufzeit eingeloggt war, zählt deshalb auch ab der Vorlaufzeit mit, ohne im Fenster "Aktuelle Prüfung" zu warten.

Stimmen beide Zahlen überein, sind alle Personen gezählt, für die die Prüfung gilt. Vor der Vorlaufzeit heisst das nur, dass alle einmal in OpenOlat eingeloggt waren. Ist die zweite Zahl höher, als Ihre Gruppe Mitglieder hat, gilt die Prüfung auch für weitere Teilnehmende des Kurses oder weiterer Gruppen, oder die Betreuer:innen zählen mit (nächster Absatz). Welcher Grund zutrifft, zeigt der Tab "Zugang" der Prüfung: die Option unter "Teilnehmende" und die Option "Prüfungskonfiguration auch bei Betreuenden anwenden". Die Zeile aktualisiert sich von selbst, solange die Seite offen ist.

Ist im Tab "Zugang" die Option "Prüfungskonfiguration auch bei Betreuenden anwenden" eingeschaltet, zählen beide Zahlen auch die Betreuer:innen mit, obwohl die Zeile "Teilnehmer:innen" sagt. Besitzer:innen zählen nicht mit. Die Zahlen sind für alle gleich, die die Zeile sehen: Auch Betreuer:innen, die im Bewertungswerkzeug nur die Teilnehmenden ihrer Gruppen sehen, sehen in der Zeile alle Personen, für die die Prüfung gilt.

Nach dem Start lautet die Zeile zum Beispiel "18 von maximal 20 Teilnehmer:innen nehmen aktuell an der Prüfung teil." Die erste Zahl enthält weiterhin alle, die bisher gezählt wurden: auch wer die Prüfung noch nicht mit "Zur Prüfung" geöffnet hat, wer sie schon abgegeben hat und wer sich wieder abgemeldet hat. Die Zeile sagt also, wer da war, nicht wer gerade schreibt. Wie weit die einzelnen Teilnehmenden mit dem Test sind, zeigt das Bewertungswerkzeug beim Kursbaustein "Test" im Segment "Teilnehmer:innen", in der Spalte "Status", zum Beispiel "Gestartet": [Tests einsehen und bewerten](Course_Element_Test/Test_Results.de.md#assess)

Wann die Zeile erscheint, hängt davon ab, ob Sie die Prüfung starten dürfen ([Wer eine Prüfung manuell starten und beenden kann](#start_stop_rights)):

* Sie dürfen eine Prüfung mit manuellem Start starten: Die Zeile erscheint ab dem Prüfungstag zusammen mit dem Button "Prüfung starten", nach dem Start zusammen mit "Prüfung beenden".
* Die Prüfung startet automatisch, oder Sie haben das Recht zum Starten nicht: Die Zeile erscheint ab der Vorlaufzeit, ohne Vorlaufzeit ab dem Beginn, und bleibt bis zum Ende der Nachlaufzeit.

Dieselbe Zeile zeigen auch:

* das Segment "Prüfungsmodus" im [Kursbaustein "Test"](Course_Element_Test/Test_Results.de.md#assess), wenn Sie den Kursbaustein im Kurs selbst öffnen, für Besitzer:innen und alle Betreuer:innen des Kurses
* das Banner der Prüfung, wenn Sie auf das Info-Symbol neben dem Titel der Prüfung klicken: Es öffnet sich ein Fenster mit Zeitraum, Vor- und Nachlaufzeit und der Zeile.

Das Banner steht oben im Kurs, solange die Prüfung läuft oder in der Vor- oder Nachlaufzeit ist. Personen mit Zugriff auf das Bewertungswerkzeug sehen es, also Besitzer:innen, Betreuer:innen und Mitglieder mit dem Recht "Bewertungs-Werkzeug". Ist im Kurs nur eine Prüfung aktiv, zeigt das Banner Personen mit dem Recht zum Starten auch den Button "Prüfung starten" und nach dem Start "Prüfung beenden".


### Wer eine Prüfung manuell starten und beenden kann {: #start_stop_rights}

Betreuer:innen sehen eine Prüfung mit manuellem Start im Bereich "Prüfungsmodus" des Bewertungswerkzeugs, den Button "Prüfung starten" aber nur mit einem zusätzlichen Recht. Legen Sie deshalb vor dem Prüfungstag fest, wer die Prüfung startet, und geben Sie dieser Person das passende Recht.

Den Button "Prüfung starten" und danach "Prüfung beenden" sehen im Bewertungswerkzeug:

* Personen mit Besitzerrechten am Kurs, also Besitzer:innen, Lernressourcenverwalter:innen und Administrator:innen, dazu Principals, Kursplaner:innen und Klassenlehrer:innen. Was diese Rollen sonst erlauben, beschreibt [Rollen und Rechte: Welche Rollen gibt es?](../basic_concepts/Roles/index.de.md)
* Mitglieder mit dem Recht "Bewertungs-Werkzeug"
* Betreuer:innen, die im Termin der Prüfung unter "Dozent:innen" ausgewählt sind (siehe [Prüfungsmodus aus einem Termin](#exam_from_event))

Mitglieder mit dem Recht "Bewertungs-Werkzeug" und Dozent:innen des Termins finden denselben Button auch im [Kursbaustein "Test"](Course_Element_Test/Test_Results.de.md#assess) im Segment "Prüfungsmodus".

In der Prüfungsverwaltung starten und beenden Personen mit Besitzerrechten und Mitglieder mit dem Recht "Prüfungsmodus" oder "Kurseditor" die Prüfung, mit den Buttons "Starten" und "Beenden" in der Liste der Prüfungen:<br>
`Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungsmodus"`

Die Rechte vergeben Besitzer:innen in der Mitgliederverwaltung, für alle Kursbetreuer:innen oder gezielt für die Betreuer:innen einer Gruppe, zum Beispiel einer Gruppe "Aufsicht":<br>
`Kurs > Administration > Mitgliederverwaltung > Rechte`<br>
Die drei Rechte für den Prüfungsstart geben unterschiedlich viel frei. Was jedes Recht sonst noch erlaubt, beschreibt die Mitgliederverwaltung unter [Vergabe zusätzlicher Rechte](Members_management.de.md#additional_rights).

* **Bewertungs-Werkzeug**: Die Person startet und beendet die Prüfung im Bewertungswerkzeug und arbeitet dort mit allen Funktionen des Werkzeugs.
* **Prüfungsmodus**: Die Person startet und beendet die Prüfung in der Prüfungsverwaltung. Dort legt sie auch Prüfungsmodi an, bearbeitet und löscht sie.
* **Kurseditor**: Die Person verwaltet in der Prüfungsverwaltung die Prüfungen wie mit dem Recht "Prüfungsmodus" und bearbeitet zusätzlich den Kurs im Kurseditor.

!!! info "Wichtig"

    Mit dem Recht "Bewertungs-Werkzeug" sieht eine Betreuer:in im Bewertungswerkzeug alle Teilnehmer:innen des Kurses, nicht nur die Teilnehmenden ihrer Gruppe. Sie bewertet alle und kann Bewertungsdaten zurücksetzen. Wägen Sie deshalb ab, ob die Aufsicht diesen Zugriff braucht oder ob das Recht "Prüfungsmodus" genügt.

Soll eine Betreuer:in die Prüfung starten, lassen Sie im Tab "Zugang" die Option "Prüfungskonfiguration auch bei Betreuenden anwenden" ausgeschaltet. Sonst gilt der Prüfungsmodus auch für sie, und sie erreicht in OpenOlat nur noch die Prüfung.

---

## Prüfung beenden {: #end_exam}

Am Ende der Prüfung sollen die Antworten aller Teilnehmenden gesichert sein, und wer Zusatzzeit hat, soll sie nutzen können. Wie OpenOlat das regelt, hängt davon ab, ob der Prüfungsmodus automatisch oder manuell endet, je nach Einstellung bei "Art des Beginns/Endes" im [Tab "Allgemein"](#tab_general).

Zusatzzeit haben zwei Gruppen von Personen: Personen mit einem Nachteilsausgleich, also zusätzlicher Zeit für einen Test, die ihnen etwa wegen einer Beeinträchtigung zusteht ([Bewertung von Kursbausteinen](Assessment_of_course_modules.de.md)), und Personen mit einer Verlängerung: Ihren laufenden Test haben Betreuende im Bewertungswerkzeug um einige Minuten verlängert ([Tests bewerten](Assessing_tests.de.md)).

Endet die Prüfung automatisch, schliesst OpenOlat laufende Tests nicht ab. Hat jemand einen Test begonnen und nicht abgegeben, kann die Person ihn nach dem Ende im Kursbaustein mit "Test starten" fortsetzen: Es ist derselbe Versuch, die gegebenen Antworten bleiben erhalten, und eine Zeitbeschränkung des Tests läuft weiter. Im Bewertungswerkzeug führt die Detailansicht der Person den Versuch in der Liste "Testversuche" mit dem Status "Laufend", bis die Person ihn abgibt oder Sie ihn einziehen: im Bewertungswerkzeug des Kurses beim Kursbaustein "Test" mit "Tests einziehen". Personen mit Zusatzzeit bleiben über das Ende hinaus in der Prüfung, bis ihre Zusatzzeit abgelaufen ist. Auch ihre Tests zieht OpenOlat dann nicht ein. [:octicons-tag-16:{ title="ab Release 17.0 (OO-6259)" }](https://track.frentix.com/issue/OO-6259)

Endet die Prüfung manuell, beenden sie die Personen, die die Prüfung auch starten dürfen ([Wer eine Prüfung manuell starten und beenden kann](#start_stop_rights)). Dafür gibt es drei Buttons:

- **"Prüfung beenden" im Bewertungswerkzeug**: im Bereich "Prüfungsmodus" der Übersicht, `Kurs > Administration > Bewertungswerkzeug`
- **"Prüfung beenden" im Banner**: im Banner der laufenden Prüfung oben im Kurs
- **"Beenden" in der Prüfungsverwaltung**: in der Liste der Prüfungen, `Kurs > Administration > Prüfungsverwaltung > Segment "Konfiguration Prüfungsmodus"`

Alle drei öffnen denselben Dialog "Prüfung beenden", den der nächste Abschnitt beschreibt.

![Button "Prüfung beenden" im Banner und im Bereich Prüfungsmodus markiert, dort Status Laufend und "0 von maximal 1 Teilnehmer:innen nehmen aktuell an der Prüfung teil."](assets/assessment_management_exam_stop_v2_de.png){ class="shadow lightbox" title="Übersicht des Bewertungswerkzeugs · 2026.10.22" }

Hat die Prüfung eine Nachlaufzeit, beginnt die Nachlaufzeit beim manuellen Beenden mit dem Klick auf "Beenden" im Dialog. OpenOlat setzt das Ende der Prüfung auf den Zeitpunkt des Klicks. Die Übersicht des Bewertungswerkzeugs zeigt dann den Status "Nachlaufzeit" und "Endet um" mit dem Ende der Nachlaufzeit. Die Teilnehmenden sehen im Fenster "Aktuelle Prüfung" den Zeitraum der Prüfung bis zum Klick und den Hinweis, dass sie warten müssen, bis die Nachlaufzeit abgelaufen ist. Ohne Nachlaufzeit ändert OpenOlat das geplante Ende nicht.

Der Prüfungsmodus wird auch beendet, wenn der entsprechende Kurs beendet oder gelöscht wird.


### Dialog "Prüfung beenden" {: #stop_dialog}

Der Dialog zeigt vor dem Klick auf "Beenden", für wen die Prüfung endet und was mit laufenden Tests geschieht.

![Dialog "Prüfung beenden" mit gerahmter, nicht gewählter Option für Teilnehmer:innen mit Nachteilsausgleich und vorausgewählter Option "Tests einziehen": wer mit Zusatzzeit weiterschreibt](assets/assessment_mode_stop_dialog_v1_de.png){ class="shadow lightbox" title="Dialog Prüfung beenden · 2026.12.02" }

Der Text oben im Dialog nennt die Prüfung und eine Zahl, zum Beispiel "2 Teilnehmer:innen nehmen aktuell an der Prüfung teil." Die Zahl zählt alle Personen, für die die Prüfung gilt, auch wer gerade nicht in OpenOlat eingeloggt ist. Unter "Teilnehmer:innen" listet der Dialog die Personen ohne Zusatzzeit; für sie endet die Prüfung mit dem Klick auf "Beenden".

Die Zeile "Tests einziehen" mit dem Häkchen "Tests für beendete Prüfungen automatisch einziehen" erscheint, wenn mindestens eine Person einen Test der Prüfung noch bearbeitet. Das Häkchen ist vorausgewählt. Bleibt es gesetzt, zieht OpenOlat die laufenden Tests der Personen, deren Prüfung endet, rund 30 Sekunden nach dem Klick auf "Beenden" ein. Die bis dahin gegebenen Antworten gelten als abgegeben. Entfernen Sie das Häkchen, bleiben die Tests offen; einziehen lassen sie sich später im Bewertungswerkzeug beim Kursbaustein "Test".

Haben Personen Zusatzzeit, zeigt der Dialog sie in eigenen Bereichen: "Teilnehmer:innen mit Verlängerung" und "Teilnehmer:innen mit Nachteilsausgleich". Jeder Bereich trägt eine Option wie "1 Prüfung ebenfalls beenden" oder "3 Prüfungen ebenfalls beenden", die nicht vorausgewählt ist. Die Zahl nennt die Personen im Bereich, darunter stehen ihre Namen. Der Text oben im Dialog weist darauf hin, dass die Prüfung für Personen mit Zusatzzeit nur bei expliziter Auswahl endet. [:octicons-tag-16:{ title="ab Release 19.1.23 / 20.1.8 (OO-7253)" }](https://track.frentix.com/issue/OO-7253)

Lassen Sie die Option leer, schreiben diese Personen weiter, während die Prüfung für alle anderen endet. OpenOlat beendet ihre Prüfung nicht von selbst, auch nicht nach Ablauf ihrer Zusatzzeit. Sie bleiben im Fenster "Aktuelle Prüfung", bis Sie ihre Prüfung später beenden, mit demselben Button, der diesen Dialog geöffnet hat. Der Button bleibt sichtbar, solange noch Personen mit Zusatzzeit in der Prüfung sind. Der Dialog zeigt dann nur noch die Personen mit Zusatzzeit, und die Zahl oben zählt nur noch sie.

Wählen Sie die Option, endet die Prüfung auch für die Personen dieses Bereichs. Ist das Häkchen bei "Tests einziehen" gesetzt, zieht OpenOlat auch ihre Tests ein.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Safe Exam Browser >](http://www.safeexambrowser.org)<br>
[Lernpfadkurs - Kurseditor >](Learning_path_course_Course_editor.de.md)<br>
[Wie bereite ich eine Online-Prüfung vor? >](../../manual_how-to/exam_preparation/exam_preparation.de.md)<br>
[Wie bereite ich eine Prüfung mit dem Safe Exam Browser (SEB) vor? >](../../manual_how-to/SEB/SEB.de.md)<br>
[Toolbar: Termine >](../learningresources/Toolbar_Events.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](Course_Settings_Execution.de.md)<br>
[Modul Termine und Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)<br>
[e-Assessment Administration: Prüfungsverwaltung >](../../manual_admin/administration/e-Assessment_AssessmentMgmt.de.md)<br>
[Tests auswerten und verwalten >](Course_Element_Test/Test_Results.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Mitgliederverwaltung >](Members_management.de.md)<br>
[Bewertung von Kursbausteinen >](Assessment_of_course_modules.de.md)<br>
[Tests bewerten >](Assessing_tests.de.md)

**Weiterführend**<br>
[Prüfungsverwaltung: Prüfungseinsicht >](Assessment_inspection.de.md)<br>
[Test: Einstellungen >](Test_settings.de.md)<br>
[Kursbaustein "Test" >](Course_Element_Test/index.de.md)

[Zum Seitenanfang ^](#Assessment_mode)
