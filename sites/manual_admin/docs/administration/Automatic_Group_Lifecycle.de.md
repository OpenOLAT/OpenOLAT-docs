# Automatischer Gruppen-Lebenszyklus {: #group_lifecycle}

Gruppen, die niemand mehr besucht, räumt der Gruppen-Lebenszyklus auf: Nach Fristen, die Systemadministrator:innen festlegen, inaktiviert er sie und löscht sie danach, automatisch oder manuell. Eine Gruppe durchläuft dabei fünf Stationen: Erstellung, Status "Aktiv", Inaktivierung, Löschung und unwiderrufliche Löschung. Die letzten drei sind die Schritte des Gruppen-Lebenszyklus. Konten und Kurse haben je einen eigenen Lebenszyklus mit anderem Auslöser: den [automatischen Kontolebenszyklus](Life_cycles_-_Administration/Account_Lifecycle.de.md) und den [Kurs-Lebenszyklus](Automatic_Course_Lifecycle.de.md).

![Fünf Stationen des Gruppen-Lebenszyklus, von der Erstellung bis zur unwiderruflichen Löschung](assets/automatic_grouplifecycle_v1_de.png){ class="lightbox" title="Lebenszyklus einer Gruppe" }



## Gruppenstatus überprüfen [:octicons-tag-16:{ title="ab Release 16.1 (OO-5190)" }](https://track.frentix.com/issue/OO-5190)

Welche Gruppen bald inaktiviert oder gelöscht werden, sehen Gruppenverwalter:innen und Administrator:innen unter "Gruppen" in der Hauptnavigation. Über ihrer Ansicht stehen zwei Schaltflächen nebeneinander, die Segmente "Gruppen" und "Gruppenverwaltung". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Den Status der Gruppen zeigt das Segment "Gruppenverwaltung".

![Drei Statuspfeile mit Methode und Frist, darunter die Filter Aktiv, Länger ohne Aktivität, Zu inaktivieren und Innerhalb Reaktionsfrist](assets/automatic_group_lifecycle_groupmanagement_v1_de.png){ class="shadow lightbox" title="Segment Gruppenverwaltung im Bereich Gruppen" }

Ein Klick auf einen der drei Pfeile listet die Gruppen des jeweiligen Status auf:

* "I. Aktive Gruppen"
* "II. Inaktive Gruppen"
* "III. Gelöschte Gruppen"

Unterhalb der Pfeile grenzen Filter die Liste weiter ein. Bei aktiven Gruppen sind es:

* "Länger ohne Aktivität": Gruppen, die in den nächsten 30 Tagen zur Inaktivierung anstehen oder schon fällig sind. Ist eine Reaktionsfrist eingestellt, zählen die 30 Tage bis zu deren Beginn.
* "Zu inaktivieren": Gruppen, die jemand von Hand inaktivieren soll. Der Filter erscheint nur bei manueller Inaktivierung.
* "Innerhalb Reaktionsfrist": Gruppen, deren Verantwortliche schon benachrichtigt sind. Der Filter erscheint nur, wenn eine Reaktionsfrist eingestellt ist.

Die Reaktionsfrist ist die eingestellte Anzahl Tage zwischen der Benachrichtigung und der Inaktivierung. Ist sie bei manueller Inaktivierung eingestellt, steht im Filter "Zu inaktivieren" in der Zeile jeder Gruppe "Inaktivierung starten". Ein Klick darauf verschickt die Benachrichtigung, danach läuft die Frist.

Bei inaktiven und gelöschten Gruppen zeigen "Länger inaktiv" und "Länger gelöscht" auf dieselbe Weise die Gruppen, deren nächster Schritt in den nächsten 30 Tagen ansteht oder schon fällig ist.

Die Zusatzinformationen in den drei Pfeilen beschreiben die Konfiguration, die Systemadministrator:innen für diesen Schritt eingerichtet haben.


## Konfiguration

Systemadministrator:innen können den Verlauf des Gruppen-Lebenszyklus in der System-Administration konfigurieren unter:<br>
`Administration > Lebenszyklen > Gruppen`

![Menüpunkt Gruppen unter Lebenszyklen markiert, rechts die drei Statuspfeile, die die Konfiguration zusammenfassen](assets/automatic_group_lifecycle_admin_v1_de.png){ class="shadow lightbox" title="Menü Lebenszyklen der System-Administration" }

Die drei Pfeile oben auf der Konfigurationsseite fassen die Einstellungen zusammen. Dieselben Pfeile sehen Gruppenverwalter:innen und Administrator:innen im Segment "Gruppenverwaltung" unter "Gruppen" in der Hauptnavigation.

**Beispiel: Ansicht für Gruppenverwalter:innen**

![Drei Statuspfeile mit markierten Beispielwerten: Inaktivierung nach 660 Tagen ohne Besuch, Löschung nach 6 Tagen, unwiderrufliche Löschung nach 2 Tagen](assets/automatic_group_lifecycle_example1_v1_de.png){ class="shadow lightbox" title="Segment Gruppenverwaltung mit Beispielwerten" }

  *  **aktiv:** Die Gruppe wird benutzt und es hat sie jemand innerhalb der eingestellten Frist noch besucht. Im Beispiel sind es 660 Tage ohne Besuch, der Standardwert ist 400 Tage.

  *  **inaktiv:** Die Gruppe ist inaktiv. Eine Mail wird verschickt (falls so konfiguriert). Reaktiviert niemand die Gruppe, wird sie nach der eingestellten Anzahl Tage im Status "Inaktiv" gelöscht, im Beispiel nach 6 Tagen.

  *  **gelöscht:** Im Status "Gelöscht" lässt sich die Gruppe wiederherstellen. Betreuer:innen, Teilnehmer:innen und Verknüpfungen zu Kursen stellt OpenOlat dabei wieder her, die Warteliste und die Zuordnungen zu Lernbereichen und Prüfungsmodi nicht. Im Beispiel wird die Gruppe nach 2 Tagen unwiderruflich gelöscht.

Die Konfiguration umfasst vier Abschnitte.

### Konfiguration automatische Methoden {: #automatic_methods}

Hier können Sie Gruppen definieren, welche bei den automatischen Methoden berücksichtigt oder explizit ausgeschlossen werden.

**Optionen:**

* "Berücksichtigte Gruppen": "Alle Gruppen" oder "Nur Gruppen ohne eingebundene Kurse"
* "Explizit ausgeschlossene Gruppen": "Extern verwaltete Gruppen"

### Inaktivierung {: #inactivation}

Bei der Inaktivierung wird der Status der Gruppe von "Aktiv" auf "Inaktiv" gestellt und die Mitglieder können nur noch schreibgeschützt auf die Gruppe zugreifen. Inaktive Gruppen können vollständig reaktiviert werden. Ausser den Gruppenverwalter:innen im Segment "Gruppenverwaltung" reaktivieren auch die Betreuer:innen ihre Gruppe selbst: `Gruppen > "Ihre Gruppe" > Administration > Tab "Gruppen-Lebenszyklus" > "Reaktivieren"`.

**Optionen:**

* "Inaktivierung nach": Anzahl der Tage, die eine Gruppe ohne Besuch im Status "Aktiv" verbleibt, bis sie inaktiviert wird
* "Karenzfrist Reaktivierung": die Karenzfrist (Schonfrist), also die Anzahl der Tage nach einer Reaktivierung, in denen der Gruppen-Lebenszyklus die Gruppe nicht erneut inaktiviert (Standardwert: 30 Tage)
* "Methode": automatische oder manuelle Inaktivierung, jeweils mit oder ohne Reaktionsfrist
* "Reaktionsfrist": Anzahl der Tage zwischen der Benachrichtigung über die bevorstehende Inaktivierung und der Inaktivierung
* Benachrichtigungen über bevorstehende Inaktivierung
* Benachrichtigungen über erfolgte Inaktivierung

Reaktionsfrist und Karenzfrist liegen an verschiedenen Stellen im Ablauf. Die Reaktionsfrist läuft vor der Inaktivierung: In dieser Zeit können die benachrichtigten Personen reagieren, bevor OpenOlat die Gruppe inaktiviert. Die Karenzfrist beginnt erst nach einer Reaktivierung und schützt die Gruppe so lange vor einer erneuten Inaktivierung.

### Löschung {: #soft_deletion}

Beim Löschen werden alle Mitglieder aus der Gruppe und die Verknüpfungen auf Kurse entfernt. Alle restlichen Daten bleiben erhalten und sind einsehbar. Die Gruppe kann wiederhergestellt werden.

**Optionen:**

* "Löschung nach": Anzahl der Tage, die eine Gruppe im Status "Inaktiv" verbleibt, bis sie gelöscht wird
* "Methode": automatische oder manuelle Löschung, jeweils mit oder ohne Reaktionsfrist
* "Reaktionsfrist": Anzahl der Tage zwischen der Benachrichtigung über die bevorstehende Löschung und der Löschung
* Benachrichtigungen über bevorstehende Löschung
* Benachrichtigungen über erfolgte Löschung

### Unwiderrufliche Löschung {: #permanent_deletion}

Beim unwiderruflichen Löschen wird die Gruppe vollständig entfernt.

**Optionen:**

* "Unwiderrufliches Löschen nach": Anzahl der Tage, die eine Gruppe im Status "Gelöscht" verbleibt, bis sie unwiderruflich gelöscht wird
* "Methode": automatische oder manuelle Löschung

## Beispiele zum zeitlichen Verlauf eines Statuswechsels

Die vier Beispiele zeigen den Statuswechsel automatisch oder manuell, jeweils ohne und mit Reaktionsfrist. Mit Reaktionsfrist geht eine Benachrichtigung zu Beginn der Frist hinaus, in allen Fällen eine beim Statuswechsel, sofern konfiguriert.

Die Beispiele rechnen mit 720 Tagen bis zum Statuswechsel und 10 Tagen Reaktionsfrist. Die gelbe Phase umfasst die 30 Tage vor dem Statuswechsel oder vor dem Beginn der Reaktionsfrist: In dieser Zeit listet je nach Status der Filter "Länger ohne Aktivität", "Länger inaktiv" oder "Länger gelöscht" die Gruppe. Die rote Phase ist die Zeit, bis jemand den Schritt von Hand auslöst. Bei manueller Methode mit Reaktionsfrist beginnt die Reaktionsfrist, wenn jemand "Inaktivierung starten" oder "Löschen starten" wählt.

![Vier Zeitverläufe eines Statuswechsels, automatisch oder manuell, je ohne und mit Reaktionsfrist](assets/automatic_group_lifecycle_example_config_v1_de.svg){ class="lightbox" title="Zeitverläufe eines Statuswechsels · 2026.12.01" }



## Ausschluss einer Gruppe vom Gruppen-Lebenszyklus [:octicons-tag-16:{ title="ab Release 17.1 (OO-5887)" }](https://track.frentix.com/issue/OO-5887)

Gruppenbetreuer:innen haben die Möglichkeit, ihre Gruppe aus den automatischen Methoden explizit auszuschliessen. Das heisst, dass alle Aktionen im Gruppen-Lebenszyklus manuell angestossen werden müssen. Sie finden die Option unter:<br>
`Gruppe > Administration > Gruppen-Lebenszyklus`

![Markierte Checkbox Von den automatischen Methoden ausschliessen, darunter Status, Methode und Inaktivierungstermin, Tab Gruppen-Lebenszyklus](assets/automatic_group_lifecycle_groupcoach_v1_de.png){ class="shadow lightbox" title="Tab Gruppen-Lebenszyklus einer Gruppe" }

!!! info "Wichtig"

    Ist die Option bereits aktiviert und schreibgeschützt, gehört die Gruppe zu einem bestimmten Gruppentyp (extern verwaltet oder mit eingebundenen Kursen), welcher in der System-Administration unter `Administration > Lebenszyklen > Gruppen` bereits global ausgeschlossen wurde.



## Wer bekommt die Benachrichtigungen?

Sobald durch die eingestellten Bedingungen eine automatische Benachrichtigung ausgelöst wird, prüft OpenOlat in dieser Reihenfolge, an wen die Benachrichtigung als Mail verschickt wird:

1. Hat die Gruppe Gruppenbetreuer:innen, erhalten alle Gruppenbetreuer:innen die Mail.
2. Hat die Gruppe keine Gruppenbetreuer:innen, ist aber in Kurse eingebunden, erhalten alle Besitzer:innen dieser Kurse die Mail.
3. Trifft beides nicht zu, wird niemand benachrichtigt.


![Entscheidungsbaum der Benachrichtigung: Gruppenbetreuer:innen, sonst Besitzer:innen der Kurse, sonst niemand](assets/automatic_group_lifecycle_mailcascade_v2_de.svg){ class="lightbox" title="Empfänger:innen der Benachrichtigung" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Automatischer Kontolebenszyklus >](Life_cycles_-_Administration/Account_Lifecycle.de.md)<br>
[Automatischer Kurs-Lebenszyklus >](Automatic_Course_Lifecycle.de.md)

**Weiterführend**<br>
[Lebenszyklen: Übersicht >](Life_cycles_-_Administration/index.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../../manual_how-to/lifecycle/lifecycle.de.md)<br>
[Gruppenverwaltung >](../../manual_user/area_modules/Group_Management.de.md)

[Zum Seitenanfang ^](#group_lifecycle)
