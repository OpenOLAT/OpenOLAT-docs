# Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? {: #lifecycles}

??? abstract "Ziel und Inhalt dieser Anleitung"

    Sie sollten mit dieser Anleitung

    * wissen, was man in OpenOlat unter Lebenszyklen versteht,
    * in der Lage sein, die Lebenszyklen einzurichten.

??? abstract "Zielgruppe"

    [ ] Autor:innen [ ] Betreuer:innen  [ ] Teilnehmer:innen  [x] Administrator:innen [x] Systemadministrator:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * Erfahrung als Administrator:in und/oder Systemadministrator:in

OpenOlat kennt vier Lebenszyklen. Drei davon richten Systemadministrator:innen in der System-Administration unter `Administration > Lebenszyklen` ein:

* **Gruppen-Lebenszyklus**
* **Kurs-Lebenszyklus**
* **Automatischer Kontolebenszyklus**

Der vierte, der **Durchführungs-Lebenszyklus**, gehört zum Course Planner und wird dort eingerichtet, siehe [Durchführungs-Lebenszyklus](#implementation_lifecycle).

OpenOlat überwacht, ob eine Gruppe länger nicht besucht wurde, ob sich an einem Konto lange niemand mehr angemeldet hat und ob das Kursende eines Kurses überschritten ist. Bei Gruppen und Konten kann OpenOlat die betroffenen Personen vor jedem Schritt per E-Mail benachrichtigen, damit sie reagieren können. Den Schritt führt OpenOlat danach automatisch aus, oder eine berechtigte Person löst ihn manuell aus. Kurse beendet und löscht OpenOlat nach den eingestellten Fristen automatisch, soweit die Schritte eingeschaltet sind. Berechtigte Personen können einen Kurs auch von Hand beenden und löschen.



## Auslöser und Schritte {: #lifecycle_stages}

Jeder Lebenszyklus hat einen eigenen Auslöser und eigene Schritte:

| Lebenszyklus | Auslöser | Schritte |
|---|---|---|
| Gruppen-Lebenszyklus | Tage ohne Besuch durch Gruppenbetreuer:innen oder Gruppenteilnehmer:innen | Inaktivierung, Löschung, Unwiderrufliche Löschung |
| Kurs-Lebenszyklus | Kursende, also das Enddatum des Durchführungszeitraums | Status "Beendet", Status "Papierkorb", "Endgültig löschen" |
| Automatischer Kontolebenszyklus | letzte Anmeldung | Deaktivierung, Löschung |
| Durchführungs-Lebenszyklus | Durchführungszeitraum oder Statuswechsel | Statuswechsel, zum Beispiel auf "Bestätigt" oder "Beendet". Gelöscht wird nichts. |

Am Beispiel des Gruppen-Lebenszyklus:

- **Inaktivierung**<br>
Bei der Inaktivierung wird der Status der Gruppe von "Aktiv" auf "Inaktiv" gestellt und die Gruppenmitglieder können nur noch schreibgeschützt auf die Gruppe zugreifen. Inaktive Gruppen und inaktive Konten können vollständig reaktiviert werden. Danach gilt die Karenzfrist (Schonfrist): eine Anzahl Tage, in denen der Lebenszyklus sie nicht erneut inaktiviert. Für Gruppen stellen Systemadministrator:innen sie in der System-Administration ein, für Konten ist sie Teil der Serverkonfiguration.
- **Löschung**<br>
Beim Löschen werden alle Mitglieder aus der Gruppe und die Verknüpfungen auf Kurse entfernt. Alle restlichen Daten bleiben erhalten und sind einsehbar. Die Gruppe kann wiederhergestellt werden.
- **Unwiderrufliche Löschung**<br>
Beim unwiderruflichen Löschen wird die Gruppe vollständig entfernt.

[Zum Seitenanfang ^](#lifecycles)

---


## Wo und wie werden die Lebenszyklen eingerichtet? {: #lifecycle_setup}

### Generelle Aktivierung und Einstellung {: #lifecycle_activation}

Systemadministrator:innen aktivieren die Lebenszyklen und legen fest, welche Benachrichtigungen und Schritte OpenOlat automatisch ausführt. Sie finden die Einstellungen in der System-Administration unter:<br>
`Administration > Lebenszyklen`

Diese Voreinstellungen gelten für das ganze System. Einzelne Gruppen nehmen ihre Betreuer:innen mit "Von den automatischen Methoden ausschliessen" unter `Gruppe > Administration > Gruppen-Lebenszyklus` davon aus, einzelne Konten schützt der Status "Aktiv und nicht löschbar" vor der Löschung.

Das Bild zeigt als Beispiel den Bereich "Kontoablauf" auf der Seite `Administration > Lebenszyklen > Konto`.

![Markierter Bereich Kontoablauf mit Erklärtext und täglicher Ausführungszeit, darunter die Ja/Nein-Auswahl für die Benachrichtigung](assets/lifecycle_benutzer_admin_v2_de.png){ class="shadow lightbox" title="Bereich Kontoablauf auf der Seite Konto" }

[Zum Seitenanfang ^](#lifecycles)

---


### Gruppen-Lebenszyklus [:octicons-tag-16:{ title="ab Release 16.1 (OO-5190)" }](https://track.frentix.com/issue/OO-5190) {: #group_lifestyle}

Gruppenverwalter:innen betreuen den Gruppen-Lebenszyklus auf Grundlage der Voreinstellungen in der System-Administration, unter:<br>
`Gruppen > Tab "Gruppenverwaltung"`

Klicken Sie unter `Gruppen > Tab "Gruppenverwaltung"` auf die grossen Pfeile mit der Beschreibung der Schritte. Die Beschreibungen auf den Pfeilen geben die Voreinstellungen aus der System-Administration wieder.

* Im ersten Schritt, dem Pfeil "I. Aktive Gruppen", finden Sie alle aktiven Gruppen aufgelistet.
* Ist die Inaktivierung auf manuell gestellt, sehen Sie im Filter "Zu inaktivieren" dieses Pfeils die zur Inaktivierung vorgeschlagenen Gruppen, gemäss den Regeln aus der System-Administration.
* Selektieren Sie eine oder mehrere Gruppen, erscheinen Buttons oberhalb der Liste.
* Mit den Buttons über der Liste oder dem Link am Ende einer Listenzeile können Sie nun konkrete einzelne Gruppen inaktivieren oder mit "Inaktivierung starten" über die bevorstehende Inaktivierung informieren. Eine gestartete Inaktivierung nehmen Sie mit "Inaktivierung abbrechen" zurück.

![Drei Pfeile für aktive, inaktive und gelöschte Gruppen mit den eingestellten Fristen, darunter der markierte Reiter Zu inaktivieren mit den Buttons zum Inaktivieren](assets/lifecycle_gruppen_aktiv_v1_de.png){ class="shadow lightbox" title="Schritt Aktive Gruppen im Tab Gruppenverwaltung" }

<br>

* Im zweiten Schritt, dem Pfeil "II. Inaktive Gruppen", finden Sie alle bereits inaktiven Gruppen aufgelistet.
* Inaktive Gruppen aktivieren Sie hier mit "Reaktivieren" wieder, gleich ob OpenOlat oder eine Person sie inaktiviert hat. Betreuer:innen reaktivieren ihre Gruppe auch selbst, im Tab "Gruppen-Lebenszyklus" in der Administration der Gruppe.

![Zweiter Pfeil Inaktive Gruppen aktiv, die Liste zeigt Inaktiviert am und Löschungsdatum, der Button Reaktivieren steht rechts](assets/lifecycle_gruppen_inaktiv_v1_de.png){ class="shadow lightbox" title="Schritt Inaktive Gruppen im Tab Gruppenverwaltung" }

<br>

* Im dritten Schritt, dem Pfeil "III. Gelöschte Gruppen", finden Sie alle gelöschten Gruppen aufgelistet.
* Diese Liste entspricht dem "Papierkorb". Die Gruppen werden hier automatisch oder manuell unwiderruflich gelöscht. Mit "Wiederherstellen" holen Sie eine Gruppe in den Status "Aktiv" oder "Inaktiv" zurück.

![Dritter Pfeil Gelöschte Gruppen aktiv, die Liste nennt Gelöscht am und Datum Unwiderrufliches Löschen](assets/lifecycle_gruppen_geloescht_v1_de.png){ class="shadow lightbox" title="Schritt Gelöschte Gruppen im Tab Gruppenverwaltung" }

[Zum Seitenanfang ^](#lifecycles)

---


### Kurs-Lebenszyklus {: #course_lifecycle}

Den Kurs-Lebenszyklus können alle Personen nutzen, die Zugriff auf den Autorenbereich haben.

Grundlage sind die Voreinstellungen in der System-Administration unter `Administration > Lebenszyklen > Kurse`:

![Die drei Schritte Beendet, Löschen (Papierkorb) und Endgültig löschen mit Frist und Einheit, darunter die erzwungene Benachrichtigung der Besitzer:innen](assets/lifecycle_kurs_admin_v1_de.png){ class="shadow lightbox" title="Seite Kurse in der System-Administration" }

<br>

* Kurse mit dem Status "Papierkorb" werden im Reiter "Gelöscht" des Autorenbereichs gesammelt.
* Sobald Sie einen Kurs ausgewählt und die Checkbox am Beginn der Zeile markiert haben, erscheinen über der Liste weitere Buttons. Sie können hier einen Kurs wiederherstellen. Endgültig löschen können ihn Administrator:innen und Lernressourcenverwalter:innen.
* Auch durch Klick auf die 3 Punkte am Ende einer Zeile gelangen Sie zu den Optionen für das Wiederherstellen oder dauerhafte Löschen.

!!! warning "Achtung"

    "Wiederherstellen" holt den Kurs mit seinem Inhalt zurück, mit dem Status "Beendet". Schon beim Verschieben in den Papierkorb entfernt OpenOlat die Mitglieder ausser den Besitzer:innen, die Verknüpfungen mit Gruppen und mit Elementen im Course Planner, die Katalogeinträge, das "Angebot für Gäste" und die Angebote "Ohne Buchung". Diese kommen nicht zurück. Was genau entfällt, steht unter [Was beim Löschen entfernt wird](../../manual_user/learningresources/Course_Delete.de.md#removed_on_delete).

![Reiter Gelöscht mit Kursen im Status Papierkorb, die Buttons Wiederherstellen und Dauerhaft löschen sowie dieselben Aktionen im Menü mit den drei Punkten](assets/lifecycle_kurs_autorenbereich_v1_de.png){ class="shadow lightbox" title="Reiter Gelöscht im Autorenbereich" }

Wie Systemadministrator:innen die Fristen konfigurieren, die Auswirkungen im Bestätigungsdialog prüfen und den laufenden Prozess verfolgen, beschreibt das Administrationshandbuch unter [Automatischer Kurs-Lebenszyklus](../../manual_admin/administration/Automatic_Course_Lifecycle.de.md).

[Zum Seitenanfang ^](#lifecycles)

---


### Automatischer Kontolebenszyklus [:octicons-tag-16:{ title="ab Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460) {: #user_account_lifecycle}

Den automatischen Kontolebenszyklus können alle Personen nutzen, die Zugriff auf die Benutzerverwaltung haben.

Grundlage sind die Voreinstellungen in der System-Administration:

![Markierter Bereich Automatischer Kontolebenszyklus mit Erklärtext und Ausführungszeit, darunter der eingeschaltete Schalter und die Frist](assets/lifecycle_benutzer2_admin_v2_de.png){ class="shadow lightbox" title="Bereich Automatischer Kontolebenszyklus auf der Seite Konto" }

<br>

Die Konfiguration steht in zwei getrennten Bereichen. Der Bereich "Kontoablauf" greift, wenn ein Konto sein hinterlegtes Ablaufdatum erreicht. Der Bereich "Automatischer Kontolebenszyklus" greift, wenn sich niemand mehr am Konto anmeldet. Es greift, was zuerst eintritt. [:octicons-tag-16:{ title="ab Release 21.1 (OO-8382)" }](https://track.frentix.com/issue/OO-8382)

Damit endet die Nutzung eines Kontos in drei Schritten. Der Kontoablauf steht für sich, Deaktivierung und Löschung bilden den automatischen Kontolebenszyklus:

* **Kontoablauf**: Das Ablaufdatum wird pro Konto hinterlegt. Ist es erreicht, deaktiviert OpenOlat das Konto.
* **Deaktivierung**: Meldet sich eine Person die eingestellte Anzahl Tage nicht an, wird ihr Konto automatisch oder manuell deaktiviert.
* **Löschung**: Bleibt das Konto die eingestellte Anzahl Tage inaktiv, wird es automatisch oder manuell gelöscht. Je nach Konfiguration lässt sich die Löschung auch ausschliesslich manuell auslösen.

Zu jedem Schritt können Benachrichtigungsmails konfiguriert werden, vor oder nach dem Schritt.

Wie weit ein einzelnes Konto in diesen Schritten fortgeschritten ist, zeigt der Reiter "Konto" der Person, siehe [Kontoeinstellungen verwalten](../../manual_admin/usermanagement/Configure_User.de.md#automatic_user_lifecycle).

!!! info "Konfiguration in der System-Administration"

    Die Mailbenachrichtigungen für alle drei Schritte sowie Fristen und Automatisierung von Deaktivierung und Löschung stellen Sie in der System-Administration ein unter:<br>
    `Administration > Lebenszyklen > Konto`<br>
    [Details zum automatischen Kontolebenszyklus](../../manual_admin/administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)

[Zum Seitenanfang ^](#lifecycles)

---


### Durchführungs-Lebenszyklus [:octicons-tag-16:{ title="ab Release 20.0 (OO-8092)" }](https://track.frentix.com/issue/OO-8092) {: #implementation_lifecycle}

Wer im Course Planner Durchführungen plant, möchte, dass eine Durchführung zum richtigen Zeitpunkt startet und abschliesst, ohne jeden Statuswechsel von Hand zu setzen. Eine Durchführung durchläuft dafür die Status "Vorbereitung", "Provisorisch" und "Bestätigt" bis "Beendet" oder "Abgebrochen". Bei ihren Elementen, zum Beispiel Semestern oder Modulen, steht statt "Provisorisch" und "Bestätigt" der Status "Aktiv" zur Wahl. Ändern Sie den Status einer Durchführung, können Sie die enthaltenen Elemente im selben Schritt mitändern. Aus "Bestätigt" wird dabei bei den Elementen "Aktiv". Beide Abläufe zusammen sind der Durchführungs-Lebenszyklus. Anders als die drei anderen Lebenszyklen löscht er nichts, und er steht in der System-Administration nicht unter `Administration > Lebenszyklen`.

Die Status lassen sich von Hand setzen oder über die Automatisierung. Zeitgesteuerte Regeln der Automatisierung beziehen sich auf den Beginn oder das Ende des Durchführungszeitraums, andere greifen bei einem Statuswechsel. Systemadministrator:innen hinterlegen die Regeln je Elementtyp in der System-Administration unter:<br>
`Administration > Module > Course Planner > Tab Elementtypen` [:octicons-tag-16:{ title="ab Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

Jede Durchführung übernimmt die Regeln ihres Elementtyps oder überschreibt sie, siehe [Automatisierung konfigurieren](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation). [:octicons-tag-16:{ title="ab Release 21.0 (OO-9578)" }](https://track.frentix.com/issue/OO-9578)

[Zum Seitenanfang ^](#lifecycles)

---

## Benachrichtigungen {: #lifecycle_messages}

Damit nichts unbeabsichtigt gelöscht wird, informiert OpenOlat die betroffenen Personen vor und nach den einzelnen Schritten, sofern konfiguriert.

**Benachrichtigungs-Einstellungen für Kurse:**<br>
Systemadministrator:innen können erzwingen, dass Besitzer:innen eine E-Mail erhalten, wenn jemand ihren Kurs von Hand beendet oder löscht. Der automatische Kurs-Lebenszyklus ändert den Status ohne E-Mail.

**Benachrichtigungs-Einstellungen für Gruppen und Konten:**<br>
Bei Konten heisst der erste Schritt Deaktivierung. Zusätzlich gibt es für Konten Benachrichtigungen vor und nach dem Kontoablauf.

- Mail mit Ankündigung der Inaktivierung
- Reaktionsfrist auf die Ankündigung der Inaktivierung
- Frei definierbarer Benachrichtigungstext zur Ankündigung der Inaktivierung
- Mail mit der Information, dass die Inaktivierung vorgenommen wurde
- Frei definierbarer Benachrichtigungstext nach der Inaktivierung

- Mail mit Ankündigung der Löschung
- Reaktionsfrist auf die Ankündigung der Löschung
- Frei definierbarer Benachrichtigungstext zur Ankündigung der Löschung
- Mail mit der Information, dass die Löschung vorgenommen wurde
- Frei definierbarer Benachrichtigungstext nach der Löschung

- jeweils optionale Mail-Kopie an beliebige Adressen

[Zum Seitenanfang ^](#lifecycles)

---


## Checkliste {: #checklist}

**Gruppen-Lebenszyklus**

- [x] durch Systemadministrator:innen: generelle Aktivierung und Konfiguration in der System-Administration unter `Administration > Lebenszyklen > Gruppen`
- [x] durch Gruppenverwalter:innen: Gruppen inaktivieren, reaktivieren, löschen und wiederherstellen unter `Gruppen > Tab "Gruppenverwaltung"`
- [x] Benachrichtigung der betroffenen Personen konfigurieren

**Kurs-Lebenszyklus**

- [x] durch Systemadministrator:innen: generelle Aktivierung und Konfiguration in der System-Administration unter `Administration > Lebenszyklen > Kurse`
- [x] durch Administrator:innen und Lernressourcenverwalter:innen: unter `Autorenbereich > Tab "Gelöscht"` Kurse markieren und endgültig löschen
- [x] Benachrichtigung der Besitzer:innen erzwingen, wenn jemand einen Kurs von Hand beendet oder löscht

**Automatischer Kontolebenszyklus**

- [x] durch Systemadministrator:innen: generelle Aktivierung und Konfiguration in der System-Administration unter `Administration > Lebenszyklen > Konto`
- [x] durch alle Personen, die Zugriff auf die Benutzerverwaltung haben: Konten ohne Anmeldung finden unter `Benutzerverwaltung > Konten löschen > Tab "Konten ohne Aktivität"`, manuell deaktivieren unter `Benutzerverwaltung > "Konto der Person" > Reiter "Konto"`, manuell löschen unter `Benutzerverwaltung > Konten löschen`
- [x] Benachrichtigung der betroffenen Personen konfigurieren

**Durchführungs-Lebenszyklus**

- [x] durch Systemadministrator:innen: Regeln der Automatisierung je Elementtyp in der System-Administration unter `Administration > Module > Course Planner > Tab Elementtypen`
- [x] je Durchführung: Regeln des Elementtyps übernehmen oder überschreiben unter `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Einstellungen > Automatisierung`

[Zum Seitenanfang ^](#lifecycles)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Löschen (eines Kurses/einer Lernressource) >](../../manual_user/learningresources/Course_Delete.de.md)<br>
[Automatischer Kurs-Lebenszyklus >](../../manual_admin/administration/Automatic_Course_Lifecycle.de.md)<br>
[Kontoeinstellungen verwalten >](../../manual_admin/usermanagement/Configure_User.de.md)<br>
[Automatischer Kontolebenszyklus >](../../manual_admin/administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)<br>
[Durchführungen: Einstellungen - Automatisierung >](../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md)

**Weiterführend**<br>
[Automatischer Gruppen-Lebenszyklus >](../../manual_admin/administration/Automatic_Group_Lifecycle.de.md)<br>
[Benutzer:in löschen >](../../manual_admin/usermanagement/Delete_User.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)

[Zum Seitenanfang ^](#lifecycles)
