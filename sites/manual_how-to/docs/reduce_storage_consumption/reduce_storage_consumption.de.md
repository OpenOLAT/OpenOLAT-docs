# Mit welchen Massnahmen kann ich den Speicherverbrauch reduzieren? {: #reduce_storage_consumption}

??? abstract "Ziel und Inhalt dieser Anleitung"

    Speicherplatz ist bei grossen Mengen ein Kostenfaktor. Ausserdem geht es darum, Ordnung zu halten. Unbegrenzter Speicherplatz verleitet zu unkontrolliertem Sammeln. Eine Begrenzung hilft dabei, Prioritäten zu setzen.

??? abstract "Zielgruppe"

    [ ] Autor:innen [ ] Betreuer:innen  [ ] Teilnehmer:innen  [x] Administrator:innen [x] Systemadministrator:innen

    [ ] Anfänger:innen [x] Fortgeschrittene  [x] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * Erfahrung als Administrator:in und/oder Systemadministrator:in


### A) Speicherverbrauch bei der Entstehung einschränken
1) Quotas einrichten<br>
2) Versionierung einrichten<br>
3) Autor:innen betreuen<br>

### B) Unbenötigte Dateien löschen
4) Dateien endgültig löschen<br>
5) grosse Dateien finden und löschen<br>
6) Lebenszyklen einrichten<br>

---

## Massnahme 1: Quotas einrichten

<h3 id="what_are_quotas">a) Was sind Quotas?</h3>

Durch Quotas kann die maximale Speichergrösse und das Upload-Limit für bestimmte Ordner definiert und angepasst werden.

Wie viel Platz ein Ordner höchstens erhält, legen Personen mit einer administrativen Rolle fest, und sie erhöhen den Wert bei Bedarf. Die Standardwerte für jede Art von Ordner legen Systemadministrator:innen in der System-Administration fest:<br>
`Administration > Core-Konfiguration > Dateien und Ordner > Tab "Quotas"`<br>
Für die persönlichen Dateien und das Media Center unterscheiden die Standardwerte zusätzlich nach der Rolle der Person.

Einen eigenen Wert für einen Ordner eines Kurses, etwa den Ablageordner oder einen Kursbaustein "Ordner", tragen Administrator:innen, Systemadministrator:innen und Lernressourcenverwalter:innen direkt im Kurs ein:<br>
`Kurs > Administration > Dateien > Speicherverbrauch anzeigen > Aktion "Quota anpassen"`

<br>

<h3> b) Wo und durch wen werden Quotas festgesetzt?</h3>

Grundsätzlich werden die Quotas in der System-Administration festgelegt, unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner`<br>
Im Einzelfall werden Quotas je nach betroffenem Bereich in den dortigen Werkzeugen eingestellt.<br>
Beispiel: Quota für Gruppenordner -> Administration der Gruppe<br>
Beispiel: Quota für bestimmte Benutzer:innen -> Benutzerverwaltung

<br>

Eine Quota für einen einzelnen Ordner übersteuert den Standardwert der System-Administration. Ändern können sie nur Personen mit einer administrativen Rolle: Administrator:innen und Systemadministrator:innen, bei Kursen zusätzlich Lernressourcenverwalter:innen, bei Gruppenordnern Gruppenverwalter:innen, bei den persönlichen Dateien und dem Media Center einer Person Rollenverwalter:innen und Benutzerverwalter:innen. Kursbesitzer:innen ohne eine solche Rolle sehen die Quota in der Auswertung Speicherverbrauch.

Eine eigene Quota lässt sich beispielsweise an diesen Orten einstellen:

* für den Kursbaustein "Ordner", wenn als Ablageort "Automatisch generierter Ordner" gewählt ist:<br>
`Kurs > Administration > Kurseditor > Kursbaustein "Ordner" > Tab "Ordnerkonfiguration" > Button "Ordner verwalten" > Menü mit den drei Punkten > "Quota bearbeiten"`
* für den Ablageordner eines Kurses:<br>
`Kurs > Administration > Dateien > Ablageordner > Menü mit den drei Punkten > "Quota bearbeiten"`
![Eintrag Quota bearbeiten im Menü mit den drei Punkten](assets/quota_ablageordner_v2_de.png){ class="shadow lightbox" title="Ablageordner unter Dateien in der Kurs-Administration" }
* für alle Ordner eines Kurses mit eigener Quota in einer einzigen Übersicht, darunter auch den Kursbaustein "Teilnehmer:innen Ordner". Die Auswertung Speicherverbrauch zeigt, wie viel Speicher jeder Ordner belegt, und trägt in diesen Zeilen die Aktion "Quota anpassen":<br>
`Kurs > Administration > Dateien > Speicherverbrauch anzeigen > Aktion "Quota anpassen"`

<br>

Die Quotas für die persönlichen Dateien und das Media Center einer bestimmten Benutzer:in stellen Administrator:innen, Rollenverwalter:innen und Benutzerverwalter:innen in der Benutzerverwaltung ein. Der Tab "Quota" führt dafür zwei Zeilen, "Persönliche Dateien" und "Media Center", je mit der Aktion "Quota editieren":<br>
`Benutzerverwaltung > "Benutzername" > Tab "Quota" > Aktion "Quota editieren"`

![Zeilen Persönliche Dateien und Media Center mit Grösse, Quota, Upload Limite und Aktion Quota editieren, die Zeile Media Center markiert](assets/quota_benutzer_v2_de.png){ class="shadow lightbox" title="Tab Quota eines Kontos in der Benutzerverwaltung" }

Was die beiden Zeilen zeigen und wann eine eigene Quota den Standardwert übersteuert, beschreibt der Abschnitt [Quota](../../manual_admin/usermanagement/Configure_User.de.md#quota) im Administrationshandbuch.

<br>

Die Quota für Gruppenordner wird in der Gruppenadministration eingestellt. Sie kann eingestellt werden, sobald ein Gruppenordner aktiviert wurde.<br>
`Gruppe > Administration > Tab "Werkzeuge" > Option "Ordner" > Bereich "Quota editieren"`
![Bereich Quota editieren mit Pfad, Quota und Upload Limite erscheint nach Aktivieren des Ordners](assets/quota_gruppenordner_v2_de.png){ class="shadow lightbox" title="Tab Werkzeuge der Gruppenadministration" }

<br>

Die Kursbausteine "Forum", "Dateidiskussion", "Aufgabe", "Gruppenaufgabe", "Seite" und "Themenbörse" belegen Speicher ohne eigene Grenze. Ihr Verbrauch erscheint in der Auswertung Speicherverbrauch unter dem Filter "Intern ohne Quota". Wie die Auswertung aufgebaut ist, beschreibt die Seite "Ablageordner" im Abschnitt ["Speicherverbrauch"](../../manual_user/learningresources/Storage_folder.de.md#storage_usage).

<br>

Die Standardwerte und die übrigen Quotas richten Systemadministrator:innen in der System-Administration ein, unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner`

Mehr dazu finden Sie im Administrationshandbuch unter:<br>
["Dateien und Ordner"](../../manual_admin/administration/Files_and_Folders.de.md)

<br>

---

## Massnahme 2: Versionierung einrichten

<h3> a) Wie funktioniert die Versionierung?</h3>

OpenOlat kann zu allen Dokumenten (Word, Excel, HTML, Bilder, Videos, usw.) frühere Versionen aufbewahren.
Die maximale Anzahl der Versionen kann definiert werden.

Bei eingeschalteter Versionierung werden Dateien nicht überschrieben, sondern als neue Version (auch Revision genannt) angelegt. Ältere Versionen eines Dokumentes können heruntergeladen und bei Bedarf wiederhergestellt werden. Werden Dateien gelöscht, so erscheinen sie in der Liste der gelöschten Dateien und können wiederhergestellt werden. Ist die Versionierungsfunktion eingeschaltet, so können Dateien auch gesperrt werden, z.B. wenn eine Person an einem Dokument arbeitet und verhindern möchte, dass eine andere Person zwischenzeitlich eine neue Version erstellt.

Die Versionierung ist in allen Ordnern des Systems vorhanden:

* "Persönliche Dateien"
* Gruppenordner
* Kursordner
* Ressourcenordner
* Kursbaustein "Ordner"

<br>

<h3> b) Wo und durch wen wird die Versionierung eingerichtet?</h3>

Die Versionierung stellen Systemadministrator:innen in der System-Administration ein, unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner`, Tab "Konfiguration"

<br>

<h3> c) Wie kann die Versionierung helfen, Speicherbedarf zu sparen?</h3>

Die Anzahl der gespeicherten Versionen kann angepasst werden. Wird jetzt beispielsweise von 5 Versionen auf 2 Versionen geändert, sind pro Dokument 3 Versionen überflüssig. Einmal gespeicherte Versionen werden jedoch nicht direkt gelöscht. Wenn Sie die Anzahl wieder auf 5 Versionen stellen, werden sie wieder sichtbar. Um diese Versionen ganz zu löschen, klicken Systemadministrator:innen im selben Tab "Konfiguration" auf den Button "Versionen aufräumen". Anschliessend können die Versionen nicht mehr wiederhergestellt werden.

---

## Massnahme 3: Autor:innen betreuen

Wo mehrere Personen zusammenarbeiten, braucht es eine gewisse Organisation und Abstimmung der einzelnen Arbeiten. Das gilt auch für die Autorentätigkeit in OpenOlat.

**Beispiel:**<br>
OpenOlat bietet einen Fragenpool. Dort können Fragen gesammelt und mehrfach wiederverwendet werden. Das spart Arbeit, aber es braucht auch eine gewisse Koordination. In OpenOlat gibt es deshalb die Rolle Poolverwalter:in. Es ist ratsam, dass Poolverwalter:innen dafür sorgen, dass nicht nur neue Fragen erstellt werden, sondern auch die verschiedenen Entwürfe und Vorversionen (in Absprache mit den Autor:innen) wieder gelöscht werden.

**Beispiel:**<br>
Im Autorenbereich sammeln sich erfahrungsgemäss im Lauf der Zeit ebenfalls viele Entwurfs-Versionen von Kursen und Lernressourcen an, die eigentlich nicht mehr benötigt werden.
Gelegentliches Aufräumen sollte auch hier von einer verantwortlichen Person initiiert werden.

---

## Massnahme 4: Dateien endgültig löschen

Wenn Dateien in OpenOlat gelöscht werden, heisst das in vielen Fällen, dass sie zunächst in einen "Papierkorb" gelangen. Die Dateien können aus dem Papierkorb zurückgeholt und wiederhergestellt werden. Erst wenn sie (nach nochmaliger Bestätigung) endgültig gelöscht werden, sind sie nicht mehr verfügbar.

Der Speicherplatz wird bei Dateien "im Papierkorb" weiterhin benötigt. Erst das endgültige Löschen reduziert den benötigten Speicherplatz.

<br>

<h3> Löschen von Kursen/Lernressourcen</h3>

Werden im Autorenbereich Kurse oder Lernressourcen gelöscht, erscheinen sie nicht mehr unter "Meine Einträge", sondern im Tab "Gelöscht":<br>
`Autorenbereich > Tab "Gelöscht"`<br>
Dieser Tab entspricht dem Papierkorb und dem Schritt vor dem endgültigen Löschen.
Dort sehen die jeweiligen Besitzer:innen sowie Lernressourcenverwalter:innen und Administrator:innen die gelöschten Lernressourcen. Diese Personen können sie mit dem Button "Wiederherstellen" zurückholen.
Endgültig löschen können nur Administrator:innen und Lernressourcenverwalter:innen. Sie markieren die Lernressourcen in diesem Tab und klicken auf den Button "Dauerhaft löschen".

!!! warning "Achtung"

    "Wiederherstellen" holt die Lernressource mit ihrem Inhalt zurück. Schon beim Löschen entfernt OpenOlat die Mitglieder ausser den Besitzer:innen, die Verknüpfungen mit Gruppen und mit Elementen im Course Planner, die Katalogeinträge, das "Angebot für Gäste" und die Angebote "Ohne Buchung". Diese kommen nicht zurück. Was genau entfällt, steht unter [Was beim Löschen entfernt wird](../../manual_user/learningresources/Course_Delete.de.md#removed_on_delete).

![Einen gelöschten Kurs markieren und mit dem Button Dauerhaft löschen endgültig entfernen](assets/reduce_storage_consumption_course_deleted_v1_de.png){ class="shadow lightbox" title="Tab Gelöscht im Autorenbereich, Ansicht für Administrator:innen · 2026.12.23" }

<br>

<h3> Endgültiges Löschen durch Systemadministrator:innen</h3>

Systemadministrator:innen können einzelne Dateien im Papierkorb gezielt endgültig löschen. Es muss also nicht der gesamte "Papierkorb" auf einmal geleert werden. Sie finden die Dateien in der System-Administration unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner > Tab "Papierkorb"`<br>
Für eine einzelne Datei klicken Sie auf "Löschen" am Ende der Zeile. Für mehrere Dateien markieren Sie die Zeilen und klicken auf den Button "Endgültig löschen". Beide Aktionen löschen die Dateien endgültig.

![Gelöschte Dateien mit Grösse, Löschdatum und Aktion Löschen je Zeile, darüber der Button Endgültig löschen für die markierten Zeilen](assets/trash_final_delete_v1_de.png){ class="shadow lightbox" title="Tab Papierkorb unter Dateien und Ordner" }

Damit sich der Papierkorb nicht unbemerkt füllt, löscht OpenOlat Dateien nach einer festgelegten Anzahl Tage automatisch endgültig aus dem Papierkorb. Die Frist legen Systemadministrator:innen im Feld "Nach x Tagen aus dem Papierkorb löschen" fest, in der System-Administration unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner > Tab "Konfiguration"`

<br>

<h3> Löschen in den persönlichen Dateien</h3>

Für das endgültige Löschen von Dateien in den "Persönlichen Dateien" im File Hub ist jede Person selbst verantwortlich. Es erscheint eine Abfrage zur Bestätigung. Daraufhin werden die Dateien endgültig gelöscht.

---

## Massnahme 5: Grosse Dateien

Manche Dateiformate (z.B. Videos) benötigen generell mehr Speicherplatz. Deshalb lohnt es sich hier besonders, nicht mehr benötigte Dateien und Versionen zu löschen. Um sie zu finden, bietet OpenOlat ein Hilfsmittel an:

Systemadministrator:innen können in der System-Administration gezielt nach grossen Dateien suchen und sich weitere Details zu diesen Dateien anzeigen lassen, unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner > Tab "Grosse Dateien"`

Die Liste zeigt die grössten Dateien. Ein Klick auf den Eintrag in der Spalte "Kontext" zeigt, wo eine Datei liegt. So entscheiden Sie, welche Dateien gelöscht werden können. Löschen Sie die Datei danach an diesem Ort, zum Beispiel im Ablageordner des Kurses.

![Suchmaske nach Alter, Versionen, Downloads und Mindestgrösse, darunter die grössten Dateien mit Kontext](assets/grosse_dateien_v2_de.png){ class="shadow lightbox" title="Tab Grosse Dateien unter Dateien und Ordner" }

---

## Massnahme 6: Lebenszyklen

Lebenszyklen räumen Gruppen, Kurse und Konten, die niemand mehr nutzt, nach festen Fristen auf und löschen sie zuletzt samt ihren Dateien. So geben sie Speicher frei, ohne dass jemand jedes Objekt einzeln anfassen muss.

Lebenszyklen richten Sie in der System-Administration ein, unter:<br>
`Administration > Lebenszyklen`

Dort gibt es je einen Eintrag für:

* **Gruppen**: den Gruppen-Lebenszyklus
* **Kurse**: den Kurs-Lebenszyklus
* **Konto**: den automatischen Kontolebenszyklus

Jeder Lebenszyklus hat einen eigenen Auslöser: beim Gruppen-Lebenszyklus die letzte Aktivität in der Gruppe, beim Kurs-Lebenszyklus das Kursende, also das Ende des Durchführungszeitraums, beim automatischen Kontolebenszyklus die letzte Anmeldung. Danach setzt OpenOlat Gruppen und Konten in Schritten auf inaktiv und Kurse auf beendet, und es löscht sie zuletzt. Mit einem inaktiven Konto kann sich niemand mehr anmelden. Über die Schritte kann OpenOlat die Betroffenen per E-Mail informieren: bei Gruppen die Betreuer:innen, bei Kursen die Besitzer:innen, bei Konten die Person selbst. Beim Gruppen-Lebenszyklus lässt sich jeder Schritt auch so einstellen, dass Gruppenverwalter:innen ihn von Hand auslösen.

Ausführliche Informationen zu den Lebenszyklen finden Sie unter<br>
["Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten?"](../lifecycle/lifecycle.de.md)

---

## Checkliste

- [x] Quotas eingerichtet?
- [x] Versionierung eingerichtet?
- [x] Autor:innen auf Quota hingewiesen?
- [x] Nach grossen Dateien gesucht und in Absprache mit den Besitzer:innen nicht mehr benötigte gelöscht?
- [x] Alle Benutzer:innen zum Aufräumen ihrer persönlichen Dateien aufgefordert?
- [x] Lebenszyklen eingerichtet?

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kontoeinstellungen verwalten >](../../manual_admin/usermanagement/Configure_User.de.md)<br>
[Ablageordner >](../../manual_user/learningresources/Storage_folder.de.md)<br>
[Dateien und Ordner >](../../manual_admin/administration/Files_and_Folders.de.md)<br>
[Löschen (eines Kurses/einer Lernressource) >](../../manual_user/learningresources/Course_Delete.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../lifecycle/lifecycle.de.md)

**Weiterführend**<br>
[Kursbaustein "Ordner" >](../../manual_user/learningresources/Course_Element_Folder.de.md)<br>
[Kursbaustein "Teilnehmer:innen Ordner" >](../../manual_user/learningresources/Course_Element_Participant_Folder.de.md)<br>
[Media Center: Konzept >](../../manual_user/basic_concepts/Media_Center_Concept/index.de.md)

[Zum Seitenanfang ^](#reduce_storage_consumption)
