# Lebenszyklen: Übersicht {: #lifecycles}

![Die drei Einträge Gruppen, Kurse und Konto stehen unter dem Menüpunkt Lebenszyklen: Menü Lebenszyklen in der System-Administration](../assets/admin_lifecycles_overview_v1_de.png){ class="shadow lightbox aside-left-lg" }

Unter `Administration > Lebenszyklen` stellen Sie in der System-Administration drei der vier Lebenszyklen von OpenOlat ein: den Gruppen-Lebenszyklus, den Kurs-Lebenszyklus und den automatischen Kontolebenszyklus. Jeder hat einen eigenen Auslöser und eigene Schritte.

Der vierte, der Durchführungs-Lebenszyklus, steht nicht in diesem Menü. Er führt die Durchführungen des Course Planners durch ihre Status und löscht nichts. Seine Regeln legt der Elementtyp fest, die einzelne Durchführung kann sie überschreiben, siehe [Automatisierung konfigurieren](../../../manual_user/area_modules/Course_Planner_Implementations.de.md#tab_settings_automation). [:octicons-tag-16:{ title="ab Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

## Steckbrief

Name | Lebenszyklen
---------|----------
Verfügbar seit | Release 16.1 (2021)

---

## Gruppen [:octicons-tag-16:{ title="ab Release 16.1 (OO-5190)" }](https://track.frentix.com/issue/OO-5190) {: #lifecycle_groups}

Gruppen, die niemand mehr besucht, inaktiviert und löscht der [Gruppen-Lebenszyklus](../Automatic_Group_Lifecycle.de.md) nach Fristen, die Sie in der System-Administration unter `Administration > Lebenszyklen > Gruppen` festlegen. Er läuft in drei Schritten ab:

* Inaktivierung
* Löschung
* Unwiderrufliche Löschung

Auslöser ist die Zeit ohne Besuch durch die Gruppenbetreuer:innen oder Gruppenteilnehmer:innen. Der Gruppen-Lebenszyklus gilt wahlweise für alle Gruppen oder nur für Gruppen ohne eingebundene Kurse, also Gruppen, die mit keinem Kurs verknüpft sind. Extern verwaltete Gruppen lassen sich zusätzlich ausschliessen.

Schritte und Einstellungen beschreibt die Seite [Automatischer Gruppen-Lebenszyklus](../Automatic_Group_Lifecycle.de.md).

[Zum Seitenanfang ^](#lifecycles)



## Kurse {: #lifecycle_courses}

Kurse, deren Kursende vorbei ist, beendet und löscht der [Kurs-Lebenszyklus](../Automatic_Course_Lifecycle.de.md). In der System-Administration legen Sie dafür unter `Administration > Lebenszyklen > Kurse` fest:

* ob und wann ein Kurs automatisch in den Status "Beendet" versetzt wird,
* wann er in den Papierkorb verschoben wird,
* und wann er endgültig gelöscht wird.

Die Fristen zählen ab dem Kursende, also dem Enddatum des Durchführungszeitraums, beim endgültigen Löschen ab dem Tag, an dem der Kurs in den Papierkorb kam.

Zusätzlich lässt sich die Benachrichtigung der Besitzer:innen erzwingen, wenn jemand einen Kurs von Hand beendet oder löscht, im Autorenbereich wie im Kurs selbst. Der automatische Kurs-Lebenszyklus ändert den Status ohne E-Mail.

Schritte, Konfiguration, Bestätigung vor dem Speichern und Statusanzeige beschreibt die Seite [Automatischer Kurs-Lebenszyklus](../Automatic_Course_Lifecycle.de.md).

[Zum Seitenanfang ^](#lifecycles)



## Konto [:octicons-tag-16:{ title="ab Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460) {: #lifecycle_accounts}

Konten, an denen sich lange niemand mehr anmeldet, deaktiviert und löscht der automatische Kontolebenszyklus. Sie konfigurieren ihn in der System-Administration unter:<br>
`Administration > Lebenszyklen > Konto`

### Kontoablauf und automatischer Kontolebenszyklus [:octicons-tag-16:{ title="ab Release 21.1 (OO-8382)" }](https://track.frentix.com/issue/OO-8382) {: #account_expiration_and_lifecycle}

Die Konfiguration steht in zwei getrennten Bereichen. Der Bereich "Kontoablauf" legt die Benachrichtigungen für Konten fest, die ihr hinterlegtes Ablaufdatum erreichen. Erreicht ein Konto das Datum, deaktiviert OpenOlat es unabhängig von diesen Benachrichtigungen. Dieses Datum wird pro Konto gesetzt, etwa für Gastdozierende oder befristete Projektmitarbeit. Der Bereich "Automatischer Kontolebenszyklus" steuert dagegen, was mit Konten geschieht, die über längere Zeit nicht mehr benutzt werden. Hier zählt nicht ein Datum, sondern die letzte Anmeldung.

Beide Prozesse haben eigene Auslöser und eigene Benachrichtigungen. Es greift, was zuerst eintritt: Ein Konto wird durch seinen Kontoablauf deaktiviert, auch wenn die eingestellte Anzahl Tage ohne Anmeldung noch lange nicht erreicht ist.

Liegt das Ablaufdatum vor dem Termin der automatischen Inaktivierung, nennt die Angabe "Tage bis Inaktivierung" im Reiter "Konto" deshalb das Ablaufdatum. Sie zeigt immer den nächsten fälligen Termin, nicht nur die Tage bis zur Deaktivierung wegen fehlender Anmeldung.

Jeder der beiden Bereiche nennt in seinem Erklärtext die Uhrzeit, zu der OpenOlat den jeweiligen Prozess täglich ausführt.

Ein Konto durchläuft dabei die Zustände aktiv, reaktiviert in der Karenzfrist (Schonfrist), inaktiv und gelöscht. Welche Angaben ein Konto in welchem Zustand zeigt, beschreibt die Seite [Kontoeinstellungen verwalten](../../usermanagement/Configure_User.de.md#automatic_user_lifecycle).

![Die beiden Prozesse mit ihren Auslösern, darunter die Zustandskette von aktiv bis gelöscht und die drei Orte der Angaben](../assets/admin_lifecycle_account_processes_v1_de.svg){ class="shadow lightbox" title="Kontoablauf und automatischer Kontolebenszyklus" }

### Die drei Schritte im Überblick {: #lifecycle_accounts_variants}

Drei Schritte beenden die Nutzung eines Kontos: der Kontoablauf, die Deaktivierung und die Löschung. Die Tabelle nennt zu jedem Schritt den Auslöser, den Ort der Einstellung und die Benachrichtigung.

| Schritt | Auslöser | Wo Sie es einstellen | Mailbenachrichtigung | Version |
|---------|----------|----------------------|----------------------|---------|
| Kontoablauf | Das hinterlegte Ablaufdatum des Kontos ist erreicht. | Das Datum setzen Sie pro Konto in der Benutzerverwaltung: beim Erstellen unter `Benutzerverwaltung > Konto erstellen` oder nachträglich unter `Benutzerverwaltung > "Konto der Person" > Reiter "Konto"`. Auch die Aktionen "Konten importieren" und "Temporäres Konto erstellen" in der Benutzerverwaltung sowie die Aktion "Kontoeinstellungen ändern" für ausgewählte Konten in der Kontosuche setzen es. | Vor und nach dem Kontoablauf, im Bereich "Kontoablauf" | :octicons-tag-16:{ title="ab Release 15.4" } |
| Deaktivierung | Die Person meldet sich die eingestellte Anzahl Tage nicht an. | Automatisch: Schalter "Konten nach Inaktivität deaktivieren" und Feld "Anzahl Tage vor Deaktivierung" in der System-Administration unter `Administration > Lebenszyklen > Konto`. Manuell: Status "Inaktiv" unter `Benutzerverwaltung > "Konto der Person" > Reiter "Konto"`. | Vor und nach der Deaktivierung, im Bereich "Automatischer Kontolebenszyklus" | :octicons-tag-16:{ title="ab Release 15.1" } |
| Löschung | Das Konto bleibt nach der Deaktivierung die eingestellte Zeit inaktiv. | Automatisch: Schalter "Inaktive Konten löschen" und Feld "Anzahl Tage vor Löschung" in der System-Administration unter `Administration > Lebenszyklen > Konto`. Manuell: Aktion "Konten löschen" unter `Benutzerverwaltung > Konten löschen`. | Vor und nach der Löschung, im Bereich "Automatischer Kontolebenszyklus" | :octicons-tag-16:{ title="ab Release 15.1" } |

!!! info "Wichtig"
    Der Bereich "Kontoablauf" konfiguriert nur die Benachrichtigungen. Ein systemweites Ablaufdatum gibt es nicht: Das Datum trägt jedes Konto einzeln.

Zu jedem Schritt formulieren Sie eine eigene Benachrichtigung und legen im Feld "Anzahl Tage vor Mailbenachrichtigung" fest, wie viele Tage vor dem Schritt OpenOlat sie versendet. Diese Tage sind die Reaktionsfrist. Die Löschung im letzten Schritt läuft automatisch, wenn der Schalter "Inaktive Konten löschen" eingeschaltet ist. Ist er ausgeschaltet, löschen Sie Konten ausschliesslich manuell.

### Deaktivierung und Reaktivierung {: #account_reactivation}

Wer ein Konto deaktiviert oder ein deaktiviertes Konto sucht, trifft in der Oberfläche auf drei Wörter. Sie bezeichnen dieselbe Sache aus drei Blickwinkeln:

| Wort | Was es bezeichnet | Wo es steht |
|------|-------------------|-------------|
| deaktivieren, Deaktivierung | Die Aktion: OpenOlat oder eine Person setzt das Konto auf inaktiv. | Schalter "Konten nach Inaktivität deaktivieren", Felder "Anzahl Tage vor Deaktivierung" und "E-Mail vor Deaktivierung" |
| Inaktivierung | Der Zeitpunkt, an dem die Aktion ausgeführt wird oder wurde. | Spalten "Tage bis Inaktivierung" und "Inaktivierungsdatum", Filter "Inaktivierung" in der Kontosuche |
| Inaktiv | Der Status des Kontos nach der Deaktivierung. | Feld "Status" im Reiter "Konto", Filter-Tab "Inaktiv" in der Kontosuche |

Die Deaktivierung setzt den Kontostatus auf "Inaktiv". Die Person kann sich nicht mehr anmelden. Das Konto selbst bleibt vollständig erhalten. Passwort, Profil, Rollen, Gruppenmitgliedschaften und Kursdaten bleiben unverändert.

Die Reaktivierung setzt den Kontostatus zurück auf "Aktiv". Die Person meldet sich mit dem bisherigen Passwort an. Ein neues Passwort ist nicht nötig.

Ein Konto reaktivieren Sie manuell unter:<br>
`Benutzerverwaltung > "Konto der Person" > Reiter "Konto"`

Meldet sich die Person über Shibboleth an, reaktiviert OpenOlat das inaktive Konto automatisch.

#### Karenzfrist {: #grace_period}

!!! info "frentix-Kund:innen"
    Die Dauer der Karenzfrist ist Teil der Serverkonfiguration. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Ist die automatische Deaktivierung eingeschaltet, hat die Person nach einer Reaktivierung Zeit, sich anzumelden. Diese Zeit ist die Karenzfrist: Der automatische Kontolebenszyklus deaktiviert das Konto in dieser Zeit nicht erneut, auch wenn die letzte Anmeldung länger zurückliegt als eingestellt. Der Reiter "Konto" weist die verbleibenden Tage mit dem Zusatz "(Karenzfrist)" aus. Meldet sich die Person bis zum Ende der Karenzfrist nicht an, läuft der automatische Kontolebenszyklus wieder wie gewohnt: mit Benachrichtigung und Reaktionsfrist, sofern eingestellt, und danach mit der Deaktivierung. [:octicons-tag-16:{ title="ab Release 15.2.3 (OO-4925)" }](https://track.frentix.com/issue/OO-4925)

Reaktivieren Sie ein Konto, dessen Ablaufdatum vorbei ist, ändern oder entfernen Sie im Reiter "Konto" auch das Ablaufdatum. Sonst deaktiviert OpenOlat das Konto beim nächsten täglichen Lauf erneut, auch während der Karenzfrist.

Die Karenzfrist dauert standardmässig 30 Tage und gilt für alle Konten. Eine Änderung gilt erst ab dem nächsten Neustart.

Die Karenzfrist ist nicht dasselbe wie die Reaktionsfrist. Die Reaktionsfrist läuft vor einem Schritt, zwischen der Benachrichtigung und dem Schritt. Die Karenzfrist beginnt erst mit der Reaktivierung.

### Löschung und gelöschte Konten {: #account_deletion}

Die Deaktivierung lässt die Daten stehen. Erst die Löschung entfernt sie: Sie löscht das Passwort unwiederbringlich und trägt die Person aus allen Gruppen und Rollen aus, siehe [Benutzer:in löschen](../../usermanagement/Delete_User.de.md).

Der Datensatz selbst bleibt anonymisiert bestehen. OpenOlat ersetzt den Anmeldenamen durch eine ID der Form "del_884736" und setzt den Status auf "Gelöscht". Das ist nötig, weil Objekte wie Forenbeiträge weiterhin auf das Konto verweisen. Die anonymisierten Konten finden Sie unter:<br>
`Benutzerverwaltung > Status > Gelöschte Konten`

Ein Konto mit dem Status "Aktiv und nicht löschbar" nimmt der automatische Kontolebenszyklus von der Löschung aus. Diesen Status setzen Sie im Feld "Status" unter `Benutzerverwaltung > "Konto der Person" > Reiter "Konto"`.


[Zum Seitenanfang ^](#lifecycles)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: Durchführungen >](../../../manual_user/area_modules/Course_Planner_Implementations.de.md)<br>
[Automatischer Gruppen-Lebenszyklus >](../Automatic_Group_Lifecycle.de.md)<br>
[Automatischer Kurs-Lebenszyklus >](../Automatic_Course_Lifecycle.de.md)<br>
[Kontoeinstellungen verwalten >](../../usermanagement/Configure_User.de.md)<br>
[Benutzer:in löschen >](../../usermanagement/Delete_User.de.md)

**Weiterführend**<br>
[Kontosuche >](../../usermanagement/Search_Users.de.md)<br>
[Konto erstellen >](../../usermanagement/Create_User.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../../../manual_how-to/lifecycle/lifecycle.de.md)<br>
[Modul Course Planner >](../Modules_Course_Planner.de.md)

[Zum Seitenanfang ^](#lifecycles)
