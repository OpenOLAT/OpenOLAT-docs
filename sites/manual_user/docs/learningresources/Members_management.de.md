# Mitgliederverwaltung {: #members_management}

Wer einen Kurs betreut, will wissen, wer daran teilnimmt, und legt fest, wer im Kurs welche Rolle und welche Rechte hat. Das alles erledigen Sie in der Mitgliederverwaltung: Sie zeigt alle Mitglieder und Gruppen des Kurses. Hier vergeben Sie Kursrollen und zusätzliche Rechte, kontaktieren Mitglieder, organisieren die Gruppen des Kurses, sehen die [Buchungsaufträge](#section_booking_orders) und verwalten die Einwilligungen zu kursbezogenen Nutzungsbedingungen und zur Datenschutzerklärung. Sie öffnen die Mitgliederverwaltung unter:<br>
`Kurs > Administration > Mitgliederverwaltung`

Die Mitgliederverwaltung öffnen Kursbesitzer:innen, Lernressourcenverwalter:innen und Administrator:innen, [Principals](../basic_concepts/Roles/index.de.md#org) sowie Mitglieder mit dem Recht "Mitglieder-Verwaltung" oder "Gruppen-Verwaltung" (siehe [Vergabe zusätzlicher Rechte](#additional_rights)). Welche Bereiche erscheinen, hängt von der Rolle ab: Die Bereiche "Course Planner" und "Rechte" sehen nur Kursbesitzer:innen, Lernressourcenverwalter:innen, Administrator:innen und Principals.

![Markierter Eintrag Mitgliederverwaltung im Menü Administration eines Kurses](assets/members_management_open_v1_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses" }



## Bereich "Mitglieder" {: #section_members}

Wenn Sie die Mitgliederverwaltung öffnen, befinden Sie sich im Bereich "Mitglieder". Wer nur das Recht "Gruppen-Verwaltung" hat, landet im Bereich "Gruppen". Dort sehen Sie eine tabellarische Übersicht aller Personen, die Zugriff auf den Kurs oder die Lernressource haben. Über die Reiter zeigen Sie alle oder ausgewählte Kursmitglieder an, zum Beispiel nur Betreuer:innen oder nur Teilnehmende. Mit den Filtern grenzen Sie zusätzlich nach Rolle, Kontotyp oder Herkunft ein.

Sie können die Rollenzuordnung der Personen bearbeiten, sie aus dem Kurs entfernen oder ihnen eine E-Mail senden. Ausserdem können Sie die Mitgliederdaten als Excel-Tabelle exportieren.

![Bereich Mitglieder mit Vorfiltern nach Rolle und Herkunft sowie Tabelle mit Rolle, Institution und letztem Besuch](assets/Mitglieder20.png){ class="shadow lightbox" title="Bereich Mitglieder der Mitgliederverwaltung" }

Hat der Kurs viele Teilnehmende, finden Sie ein bestimmtes Mitglied über das Suchfeld.

Welche Spalten die Liste zeigt, wählen Sie über das Zahnrad-Menü. Mit einem Klick auf einen Spaltentitel sortieren Sie die Liste nach dieser Spalte.

### Vordefinierte Filter [:octicons-tag-16:{ title="ab Release 20.3 (OO-8514)" }](https://track.frentix.com/issue/OO-8514){:target="_blank"} {: #origin_filters}

Über die Reiter oberhalb der Tabelle stehen folgende Vorfilter zur Verfügung:

* **Alle**
* **Besitzer:innen**
* **Betreuer:innen**
* **Teilnehmer:innen**
* **Warteliste**
* **Herkunft: Kurs**
* **Herkunft: Gruppe**
* **Herkunft: CPL** (CPL steht für Course Planner; sichtbar, wenn der Kurs mit dem Course Planner verbunden ist)
* **Suche**: hebt die Vorfilter auf, zeigt ein grosses Suchfeld und blendet alle Filter ein

Im erweiterten Filterpanel (Pfeil-Symbol) lässt sich die Auswahl zusätzlich modifizieren nach:

* **Rolle**: Besitzer:innen, Betreuer:innen, Teilnehmer:innen, Warteliste
* **Kontotyp**: Registrierte Benutzer:innen, Externe Benutzer:innen
* **Herkunft**: Kurs, Gruppe, Course Planner
* **Gruppe**: Auswahl unter den im Kurs verwendeten Gruppen
* **CPL-Element**: Auswahl unter den im Kurs verwendeten Course-Planner-Elementen

Die Spalte "Herkunft" zeigt, über welchen Weg eine Person Mitglied des Kurses wurde (Kurs, Gruppe oder Course Planner).

### Beitritt, erster und letzter Besuch [:octicons-tag-16:{ title="ab Release 21.1.5 / 21.2.1 (OO-10226)" }](https://track.frentix.com/issue/OO-10226){:target="_blank"} {: #member_visits}

Wollen Sie wissen, wer den Kurs noch nie geöffnet hat, etwa um diese Personen gezielt anzuschreiben, sehen Sie das direkt in der Liste der Mitglieder. Drei Spalten zeigen, seit wann eine Person dabei ist und ob sie den Kurs schon genutzt hat:

* **Beitritt**: das Datum, an dem die Person Mitglied wurde.
* **Erster Besuch**: das Datum, an dem die Person den Kurs zum ersten Mal geöffnet hat. Die Spalte ist standardmässig ausgeblendet; Sie blenden sie über das Zahnrad-Menü ein.
* **Letzter Besuch**: das Datum, an dem die Person den Kurs zuletzt geöffnet hat. Die Spalte erscheint, wenn eine Ihrer [Organisationsrollen](../basic_concepts/Roles/index.de.md#org), also eine Rolle Ihres Kontos und unabhängig von Ihrer Rolle im Kurs, den letzten Besuch anderer Personen sehen darf, standardmässig zum Beispiel Autor:in. Welche Rollen das sind, legen Systemadministrator:innen im [Modul Datenschutz](../../manual_admin/administration/Modules_Privacy.de.md#settings) fest.

So finden Sie die Mitglieder, die noch nie im Kurs waren: Blenden Sie "Erster Besuch" ein und klicken Sie auf den Spaltentitel. Die Personen ohne Datum stehen danach in beiden Sortierrichtungen am Ende der Liste; sie haben den Kurs noch nie geöffnet. Um ihnen zu schreiben, wählen Sie sie mit den Checkboxen am Zeilenanfang aus und klicken über der Liste auf "E-Mail".

Administrator:innen sehen dieselben Daten für alle Kurse einer Person in der Benutzerverwaltung, im Reiter "Lernressourcen" des Kontos, siehe [Kontoeinstellungen verwalten](../../manual_admin/usermanagement/Configure_User.de.md).

### Detailansicht einer Person {: #member_details}

Wollen Sie mehr über ein Mitglied wissen, etwa seit wann es im Kurs ist oder über welche Gruppe es dazukam, öffnen Sie seine Detailansicht. Klicken Sie dazu auf den Vor- oder Nachnamen der Person oder auf das Plus-Symbol am Anfang ihrer Zeile. Die Zeile klappt auf und zeigt die Detailansicht direkt in der Tabelle.

Oben stehen Profilbild und Name der Person, daneben kleine Buttons, etwa für die Visitenkarte und für eine E-Mail. Bei Personen, die Sie als Besitzer:in, Betreuer:in oder Klassenlehrer:in betreuen, steht dort auch der Button "In Coaching öffnen" mit dem Coaching-Symbol. Er öffnet die Detailansicht der Person im Coaching, in einem neuen Browser-Tab. Unter welchen Bedingungen der Button erscheint, beschreibt [Coaching - Personen: Teilnehmer:innen](../area_modules/Coaching_People/Participants.de.md#person_detail_view). [:octicons-tag-16:{ title="ab Release 21.2 (OO-9951)" }](https://track.frentix.com/issue/OO-9951){:target="_blank"}

![Button In Coaching öffnen in der aufgeklappten Zeile einer Person, neben den Symbolen für Visitenkarte, E-Mail und Chat](assets/members_management_detail_coaching_v1_de.png){ class="shadow lightbox" title="Detailansicht einer Person in der Mitgliederverwaltung des Kurses · 2026.12.10" }

Zu den Angaben zur Person gehört der "Kontotyp". Hat die Person den Kurs schon einmal geöffnet, kommt "Erster Kursaufruf" dazu: das Datum, an dem sie den Kurs zum ersten Mal geöffnet hat, also dasselbe Datum wie in der Spalte "Erster Besuch". Darf Ihre Rolle den [letzten Besuch](#member_visits) anderer Personen sehen, kommen "Zuletzt geöffnet" (dasselbe Datum wie in der Spalte "Letzter Besuch") und "Anzahl Kursaufrufe" dazu, sobald die Person den Kurs geöffnet hat. Mit dem Button "Mitglied bearbeiten" ändern Sie die Kursrollen der Person, siehe [Mitglied bearbeiten](#edit_user_info).

Darunter folgt für jeden Weg, über den die Person Mitglied wurde, ein eigener Abschnitt. Die Spalte "Erstellt" nennt das Datum, seit dem die Person auf diesem Weg dabei ist:

* **Herkunft: Kurs**: Spalten Rolle, Erstellt
* **Herkunft: Gruppe**: Spalten Rolle, Gruppe, Erstellt
* **Herkunft: Course Planner**: Spalten Rolle, Element (der Teil des Angebots im Course Planner, zu dem der Kurs gehört, etwa eine Durchführung), Kennzeichen, Produkt, Erstellt

### Excel-Export der Herkunft [:octicons-tag-16:{ title="ab Release 20.3.1 (OO-9435)" }](https://track.frentix.com/issue/OO-9435){:target="_blank"} {: #origin_export}

Im Excel-Export der Mitgliederliste werden in der Spalte "Herkunft" alle zugehörigen Gruppen und Course-Planner-Elemente vollständig namentlich (kommagetrennt) ausgegeben. Jede Person steht dort in einer Zeile.

Brauchen Sie die Rolle einer Person in jeder einzelnen Gruppe und in jedem Element des Course Planner, etwa um den Einsatz der Betreuer:innen abzurechnen, nutzen Sie den Export "Mitgliedschaften". Er trennt die Rollen in eigene Blätter und hat für jede Gruppe und jedes Element eine eigene Spalte mit der Rolle. Mehr dazu unter [Mitgliedschaften](Course_Archiving/index.de.md#memberships).


### Mitglied bearbeiten {: #edit_user_info}

Soll eine Person im Kurs eine weitere Rolle erhalten oder eine Rolle abgeben, öffnen Sie in ihrer [Detailansicht](#member_details) mit dem Button "Mitglied bearbeiten" den gleichnamigen Dialog. Oben zeigt er die Angaben zur Person mit den kleinen Buttons neben dem Namen, bei einer von Ihnen betreuten Person auch mit "In Coaching öffnen" (Bedingungen siehe [Coaching - Personen: Teilnehmer:innen](../area_modules/Coaching_People/Participants.de.md#person_detail_view)). Darunter setzen oder entfernen Sie die Häkchen bei den Kursrollen und bestätigen mit "OK".

![Kontotyp, Datum des ersten und des letzten Öffnens und Anzahl Kursaufrufe der Person, darunter Checkboxen für die Kursrollen Besitzer:in, Betreuer:in und Teilnehmer:in](assets/members_management_edit_member_v1_de.png){ class="shadow lightbox" title="Dialog Mitglied bearbeiten in der Mitgliederverwaltung des Kurses · 2026.12.10" }

Es gibt drei spezifische Kursrollen:

  * **Besitzer:in**<br>
Besitzer:innen haben alle Rechte innerhalb eines Kurses und können auf alle Menüs der [Kurs-Administration](Administration/index.de.md) zugreifen. Sie legen die Kursstruktur an und erstellen in der Regel den OpenOlat Kurs. Die Person, die einen Kurs anlegt, ist automatisch Kursbesitzer:in. Kursbesitzer:innen können dem Kurs auch weitere Besitzer:innen hinzufügen.

  *  **Betreuer:in**<br>
Betreuende begleiten in der Regel den laufenden Kurs. Kursbetreuer:innen haben Zugriff auf das Bewertungswerkzeug, die To-dos, die Statistiken und die "Datenerhebungsvorschau", eine Liste der kommenden Datenerhebungen zu diesem Kurs. Sofern ein Unterlagenordner für Betreuende aktiviert wurde, öffnen sie ihn unter `Kurs > Administration > Unterlagen Betreuer:innen`. Betreuende bewerten auch direkt im Kurs. Je nach Konfiguration im Kurseditor haben sie eventuell auch Zugriff auf weitere Optionen und Funktionen bestimmter Kursbausteine.

  *  **Teilnehmer:in**<br>
Teilnehmer:innen sind in der Regel die Lernenden bzw. Personen, die an einem Online-Kurs teilnehmen. Sie nutzen, was die Besitzer:innen für sie bereitstellen. Einzelne Menüs der Kurs-Administration öffnen sie, wenn sie dafür ein [zusätzliches Recht](#additional_rights) erhalten.
In [Lernpfadkursen](Learning_path_course/index.de.md) zeigt ihnen die [Toolbar](Course_Settings_Toolbar.de.md) rechts oben ihren Fortschritt in Prozent.

Ein Kursmitglied kann in einem Kurs mehrere Rollen gleichzeitig besitzen. In diesem Fall sieht die Person in der Toolbar des Kurses die Option "Rolle", mit der sie die Rolle wechselt und den Kurs aus der Perspektive der jeweiligen Kursrolle betrachtet.

Besitzt die Person noch darüber hinausgehende [Organisationsrollen](../basic_concepts/Roles/index.de.md#org), wie Lernressourcenverwalter:in, Kursplaner:in oder Administrator:in, stehen auch diese unter "Rolle" zur Wahl, und die Person sieht den Kurs aus der Perspektive dieser Rolle.

![Aktive Rolle Teilnehmer:in, im geöffneten Menü stehen Besitzer:in, Betreuer:in und Kursplaner:in zur Wahl](assets/Rollenwechsel_20.jpg){ class="shadow lightbox" title="Rollenwechsel-Menü in der Toolbar" }


### Mitglieder hinzufügen {: #add_members}

Personen können auf verschiedene Arten einem Kurs hinzugefügt werden:


* durch manuelles Eintragen durch die Kursbesitzer:innen<br>
* durch Buchungsaufträge von Lernenden (siehe [Zugangskonfiguration](../learningresources/Access_configuration.de.md))<br>
* durch das Hinzufügen einer OpenOlat-Gruppe. Alle Gruppenmitglieder werden dabei automatisch dem Kurs hinzugefügt.<br>
* über eine Durchführung im Course Planner, die den Kurs verwendet


### Manuelles Eintragen durch Kursbesitzer:innen {: #add_members_manually}

Mit dem Button "Mitglied hinzufügen" suchen Sie nach bestimmten Personen mit einem OpenOlat-Konto oder verwenden die Massensuche. Ein Assistent führt Sie durch die Schritte zum Hinzufügen neuer Kursmitglieder.

Die Massensuche bietet sich an, wenn Sie den Anmeldenamen, die E-Mail-Adresse oder die Institutionsnummer der Personen kennen. Auf diesem Weg fügen Sie auch viele Personen auf einmal dem Kurs hinzu.

Personen ohne OpenOlat-Konto nehmen Sie mit der Option "Externe Mitglieder einladen" unter dem Pfeil neben "Mitglied hinzufügen" auf. Das Konto der eingeladenen Personen ist standardmässig 180 Tage gültig.

![Button Mitglied hinzufügen mit Zusatzoption Externe Mitglieder einladen in der Mitgliederverwaltung](assets/Mitglieder_hinzufuegen_20.jpg){ class="shadow lightbox" title="Button Mitglied hinzufügen in der Mitgliederverwaltung" }

!!! tip "Tipp"

    Im letzten Schritt des Assistenten formulieren Sie eine E-Mail an die neuen Mitglieder. Im E-Mail-Text verwenden Sie auch Variablen:<br>
    ($courseDescription, $courseName, $courseRef, $courseUrl, $courseLocation, $email, $firstName, $lastName, $userName)

Für Systemadministrator:innen: [Systemweite Konfiguration der Einladung (E-Mail, Mitgliedschaft akzeptieren) >](../../manual_admin/administration/Modules_Groups.de.md#data_privacy)

[Zum Seitenanfang ^](#members_management)

---


## Bereich "Gruppen" {: #section_groups}

Hier sehen Sie die Gruppen des Kurses und verschaffen sich schnell einen Überblick über Teilnehmerzahl, Warteliste oder Zugang. Sie können dem Kurs bereits bestehende OpenOlat-Gruppen hinzufügen oder neue Gruppen erstellen. Vorhandene Gruppen können auch wieder aus dem Kurs entfernt werden.

Ein Klick auf einen Gruppennamen oder auf "Ändern" öffnet die Gruppe. Sie gelangen damit direkt in die Administration der Gruppe und bearbeiten die Gruppe dort.

Gruppen können in einem OpenOlat-Kurs unterschiedliche Funktionen haben. Typische Beispiele sind:

  * Bündelung von Einzelpersonen für selektive Freigaben
  * Gruppen für Gruppenarbeiten (kooperative Aktionen)
  * Gruppen für die Organisation des kursbezogenen Rechtemanagements

Ferner können bestimmte Kursbausteine automatisch Gruppen erstellen, zum Beispiel die [Themenvergabe](../learningresources/Course_Element_Topic_Assignment.de.md).

Wie Gruppen generell erstellt und konfiguriert werden, und wie man Gruppenmitglieder verwaltet, wird im Kapitel "[Gruppen](../groups/index.de.md)" behandelt.

[Zum Seitenanfang ^](#members_management)

---


## Bereich "Course Planner" {: #section_course_planner}

Verwendet eine Durchführung im [Course Planner](../area_modules/Course_Planner/index.de.md) den Kurs, zeigt der Bereich "Course Planner" die Elemente, zu denen der Kurs gehört, je mit Produkt und der Anzahl Kursbesitzer:innen, Betreuer:innen und Teilnehmer:innen. Die Mitglieder dieser Elemente verwalten Sie im Course Planner, nicht hier.

![Bereich Course Planner in der Mitgliederverwaltung mit Elementen und deren Anzahl Besitzer:innen, Betreuer:innen und Teilnehmer:innen](assets/Course_Planner_Mitgliederverwaltung.png){ class="shadow lightbox" title="Bereich Course Planner der Mitgliederverwaltung" }

[Zum Seitenanfang ^](#members_management)

---


## Bereich "Buchungsaufträge" {: #section_booking_orders}

Hat ein Kurs [Angebote](../learningresources/Access_configuration.de.md) mit Buchung, also "Frei verfügbar", "Zugangscode" oder "PayPal Checkout", zeigt der Bereich "Buchungsaufträge" alle Buchungsaufträge dieses Kurses, jeden mit seinem Status. Die Reiter über der Liste grenzen sie nach Status ein. Was die Status bedeuten und welcher Reiter welche Status zeigt, beschreibt [Angebotsarten: Status der Buchungsaufträge](Offer_Types.de.md#order_status). Ob Sie hier einen Status ändern können, beschreibt [Status von Hand ändern](Offer_Types.de.md#order_status_change).

Buchungsaufträge gibt es nur bei einem Kurs mit dem Verwendungszweck "Eigenständig", der ein solches Angebot hat. Den Bereich zeigt die Mitgliederverwaltung nur, wenn die Zugangskontrolle eingeschaltet ist.

![Reiter Alle, Offen, Erledigt, Bezahlt, Storniert und Fehler, die Filter Status, Angebotstyp und Angebot, darunter eine Buchung über Frei verfügbar im Status Erledigt](assets/members_management_booking_orders_v1_de.png){ class="shadow lightbox" title="Bereich Buchungsaufträge der Mitgliederverwaltung" }

[Zum Seitenanfang ^](#members_management)

---


## Bereich "Einladungen" {: #section_invitations}

Der Bereich zeigt alle Personen, die Sie über die Option "Externe Mitglieder einladen" (siehe [Manuelles Eintragen durch Kursbesitzer:innen](#add_members_manually)) zum Kurs eingeladen haben. Er erscheint, sobald der Kurs mindestens eine Einladung hat.

[Zum Seitenanfang ^](#members_management)

---


## Bereich "Rechte" {: #section_rights}

Häufig sollen Mitglieder zusätzliche Rechte erhalten, ohne volle Besitzrechte oder eine weitere Kursrolle. Das erledigen Sie im Bereich "Rechte" der Mitgliederverwaltung. Sie vergeben die Rechte dort nicht je Person, sondern je Rolle im Kurs und je Rolle in einer Gruppe.

Dort stehen zuerst die Kursbetreuer:innen und Kursteilnehmer:innen, danach alle Gruppen des Kurses, unterteilt in Betreuer:innen und Teilnehmer:innen. Für jede dieser Zeilen kreuzen Sie die Rechte an.

Ein Recht gilt dabei nie für eine einzelne Funktion, sondern immer für ein ganzes Werkzeug, zum Beispiel den Kurseditor mit allen Möglichkeiten oder das ganze Bewertungswerkzeug.

Alle Personen, die in der jeweiligen Gruppe in der entsprechenden Rolle eingetragen sind, verwenden das Werkzeug danach mit allen Optionen im ganzen Kurs. Die Kursrechte einer Gruppe gelten immer nur für diesen einen Kurs.

Statt jemanden als Besitzer:in einzutragen, vergeben Sie besser gezielt einzelne Rechte; das ist oft schon aus Datenschutzgründen sinnvoll oder notwendig. Soll eine Person nur ein bestimmtes Werkzeug nutzen und sonst nicht betreuen, vergeben Sie das Recht am besten an die Teilnehmenden einer Gruppe, nicht an deren Betreuer:innen: Als Gruppenbetreuer:in erhält die Person weitere Berechtigungen.

!!! warning "Achtung"

    Gruppenbetreuer:innen erhalten grundsätzlich auch Zugang zum [Bewertungswerkzeug](Assessment_tool_overview/index.de.md) und können alle Mitglieder der Gruppe auch bewerten. Ferner dürfen sie die betreuten Gruppen ändern und haben Zugriff auf alles, was im Kurs für Betreuende freigegeben ist.


### Vergabe zusätzlicher Rechte {: #additional_rights}

Was Betreuer:innen ohne diese Rechte im Kurs dürfen, beschreibt der Abschnitt [Die Rolle Betreuer:in](../basic_concepts/Roles/index.de.md#coach).

Folgende Kursrechte können an Kursbetreuer:innen, Kursteilnehmer:innen und an die Betreuer:innen oder Teilnehmer:innen einer Gruppe vergeben werden:


#### Gruppen-Verwaltung {: #right_group_management}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses. Dazu kommen alle Aktionen aus dem Bereich "Gruppen" der Mitgliederverwaltung, also zum Beispiel Gruppen erstellen, zum Kurs hinzufügen oder entfernen und E-Mails an Gruppen verschicken, sowie die Aktionen aus dem Bereich "Einwilligungen".

#### Mitglieder-Verwaltung {: #right_members_management}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses. Dazu kommen alle Aktionen der Bereiche "Mitglieder", "Gruppen", "Buchungsaufträge", "Einladungen" und "Einwilligungen" der Mitgliederverwaltung, nicht aber die Bereiche "Rechte" und "Course Planner".

#### Kurseditor {: #right_course_editor}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses.<br>
Mit diesem Recht können auch Personen ohne Autorenrolle den Kurseditor mit allen dazu gehörenden Funktionalitäten verwenden. Darüber hinaus stehen ihnen weitere Menüs wie "Dateien", "Erinnerung", "Prüfungsverwaltung" und "Lernbereich" zur Verfügung. In der Prüfungsverwaltung starten und beenden Mitglieder mit diesem Recht auch eine Prüfung mit manuellem Start.

#### Datenarchivierung {: #right_archiving}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses mit dem Eintrag "Archivierung & Reports": `Kurs > Administration > Archivierung & Reports`. Mitglieder haben Zugriff auf alle Bereiche der [Archivierung](Course_Archiving/index.de.md) und damit auf sämtliche Kursdaten. Sie können Kursinhalte wie Forenbeiträge oder Testergebnisse aller Teilnehmenden archivieren.<br>
Wägen Sie die Vergabe dieses Rechts aus Datenschutzgründen sorgfältig ab.


#### Bewertungs-Werkzeug {: #right_assessment_tool}

Es erscheint zusätzlich das Menü "Administration" des Kurses mit dem [Bewertungswerkzeug](Assessment_tool_overview/index.de.md).<br>
Auch ohne als Betreuer:in im Kurs eingetragen zu sein, können so Mitglieder sämtliche Leistungen der Teilnehmenden bewerten und kommentieren. Mit diesem Recht starten und beenden sie im Bewertungswerkzeug auch eine Prüfung mit manuellem Start, siehe [Wer eine Prüfung manuell starten und beenden kann](../learningresources/Assessment_mode.de.md#start_stop_rights).

!!! info "Wichtig"

    Zugang zur Bewertung in der Kursansicht erhalten sie damit aber nicht.

    Erhalten Gruppenbetreuer:innen dieses Recht, sehen sie im Bewertungswerkzeug alle Teilnehmer:innen des Kurses, nicht nur die Teilnehmenden ihrer Gruppe. Sie bewerten alle und können Bewertungsdaten zurücksetzen.

#### Glossar-Werkzeug {: #right_glossary_tool}

Dieses Recht erlaubt es den Mitgliedern, das Glossar des Kurses zu bearbeiten. Das ist nur sinnvoll, wenn dem Kurs ein [Glossar](Glossary/index.de.md) zugeordnet ist. Die Mitglieder öffnen es über das Werkzeug "Glossar" in der Toolbar.

#### Statistiken {: #right_statistics}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses.<br>
Mitglieder mit diesem Recht erhalten Zugriff auf alle für diesen Kurs zur Verfügung stehenden Statistikbereiche, also Kursstatistiken, Fragebogen Statistiken und Teststatistiken. Die Daten können angezeigt und heruntergeladen werden.

#### Prüfungsmodus {: #right_assessment_mode}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses mit der Prüfungsverwaltung.<br>
Mitglieder dürfen neue [Prüfungskonfigurationen](../learningresources/Assessment_mode.de.md) einrichten, bearbeiten und löschen. In der Prüfungsverwaltung starten und beenden sie auch eine Prüfung mit manuellem Start, siehe [Wer eine Prüfung manuell starten und beenden kann](../learningresources/Assessment_mode.de.md#start_stop_rights).

#### Kurs Datenbank {: #right_course_db}

Wer dieses Recht hat, sieht zusätzlich das Menü "Administration" des Kurses.<br>
Mitglieder können dort Kursdatenbanken erstellen, zurücksetzen, löschen und exportieren.

[Zum Seitenanfang ^](#members_management)

---


## Bereich "Einwilligungen" [:octicons-tag-16:{ title="ab Release 15.0 (OO-4455)" }](https://track.frentix.com/issue/OO-4455){:target="_blank"} {: #consent}

Sind kursbezogene Nutzungsbedingungen oder die kursbezogene Datenschutzerklärung [aktiviert](Course_Settings_Disclaimer.de.md), listet dieser Bereich die gespeicherten Einwilligungen der einzelnen Benutzer:innen auf. Ausgewählte Einwilligungen widerrufen oder löschen Sie hier. Beim Widerruf setzt OpenOlat die Einwilligung zurück, der Eintrag bleibt aber erhalten. Löscht jemand eine Benutzer:in in OpenOlat, entfernt OpenOlat auch alle ihre kursbezogenen Einwilligungen.

[Zum Seitenanfang ^](#members_management)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Modul Datenschutz >](../../manual_admin/administration/Modules_Privacy.de.md)<br>
[Kontoeinstellungen verwalten >](../../manual_admin/usermanagement/Configure_User.de.md)<br>
[Coaching - Personen >](../area_modules/Coaching_People/index.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](Course_Archiving/index.de.md)<br>
[Kurs-Administration: Übersicht >](Administration/index.de.md)<br>
[Lernpfadkurs - Überblick >](Learning_path_course/index.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)<br>
[Modul Gruppen >](../../manual_admin/administration/Modules_Groups.de.md)<br>
[Kursbaustein "Themenvergabe" >](../learningresources/Course_Element_Topic_Assignment.de.md)<br>
[Gruppen >](../groups/index.de.md)<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Angebotsarten >](Offer_Types.de.md)<br>
[Bewertungswerkzeug - Übersicht >](Assessment_tool_overview/index.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](../learningresources/Assessment_mode.de.md)<br>
[Glossar >](Glossary/index.de.md)<br>
[Kurseinstellungen - Tab Nutzungsbedingungen >](Course_Settings_Disclaimer.de.md)

**Weiterführend**<br>
[Rollen und Rechte: Rollen zuweisen >](../basic_concepts/Assign_Roles.de.md)<br>
[Rollen und Rechte: Übersicht >](../basic_concepts/Roles_Rights/index.de.md)<br>
[Kurseinstellungen >](Course_Settings/index.de.md)<br>
[Kurseinstellungen - Tab Optionen >](../learningresources/Course_Settings_Options.de.md)

[Zum Seitenanfang ^](#members_management)
