# Katalog 1.0 {: #catalog_1}

!!! warning "Katalog 2.0 löst den Katalog 1.0 ab"

    Der Katalog 1.0 ist veraltet. Er wird nicht mehr weiterentwickelt und in einer der nächsten Versionen vollständig entfernt. Richten Sie neue Kataloge mit dem [Katalog 2.0](catalog2.0/index.de.md) ein.

    Sie nutzen noch den Katalog 1.0, wenn die Kurseinstellungen den Tab "Katalog" mit dem Button "In Katalog einfügen" zeigen. Das [Bild im Abschnitt "Kurs in den Katalog 1.0 eintragen"](#enter_course) zeigt beides. Der Katalog 2.0 öffnet stattdessen mit einem Suchfeld im Kopfbereich. Welche Version aktiv ist, legen Systemadministrator:innen in der System-Administration fest: `Administration > Module > Katalog > Tab "Einstellungen"`.

:octicons-device-camera-video-24: **Video-Einführung**: [Katalog](<https://www.youtube.com/embed/LiqkkT06hWo>){:target="_blank"}

:octicons-device-camera-video-24: **Video-Einführung**: [Kurs in Katalog eintragen](<https://www.youtube.com/embed/hc5yJAPIX9s>){:target="_blank"}

## Funktionsweise des Katalog 1.0

Im Katalog 1.0 können Kursbesitzer:innen ihre Kurse eintragen und diese so sichtbar machen. Zusätzlich besteht die Möglichkeit, über den Katalog die Infoseite des jeweiligen Kurses aufzurufen und sich vorab zu orientieren, ohne einen Kurs betreten oder buchen zu müssen.

Je nach Konfiguration lassen sich Kurse direkt über den Katalog buchen oder sie dienen als Übersicht für Kurse, in die Teilnehmende bereits eingetragen sind.

Der Katalog lässt sich zudem nutzen, um Strukturen einer Hochschule oder Weiterbildungseinrichtung abzubilden. Dadurch entsteht ein schneller Überblick über buchbare Angebote und bereits zugeordnete Kurse.

**Verwaltung durch Katalogverwalter:innen:**

Administrator:innen oder Katalogverwalter:innen bereiten die Struktur des Katalogs vor und können auch die Reihenfolge der Einträge ändern.

![Kategorie Vorlagen mit Unterkategorie und sechs veröffentlichten Lernressourcen, darüber Daten ändern, Verschieben, Ordnen und Verwalter:innen ernennen](assets/Katalogverwaltung1.png){ class="shadow lightbox" title="Kategorie im Menü Katalogverwaltung" }

Kursbesitzer:innen können dann ihre Kurse innerhalb der vordefinierten Struktur verknüpfen.


## Kurs in den Katalog 1.0 eintragen {: #enter_course}

Um einen Kurs dem Katalog hinzuzufügen, öffnen Sie als Kursbesitzer:in den Tab "Katalog" der Kurseinstellungen:<br>
`Kurs > Administration > Einstellungen > Tab "Katalog"`

Klicken Sie auf den Button "In Katalog einfügen" und navigieren Sie zur gewünschten Position im Katalog.

![Button In Katalog einfügen und die Tabelle, welche Rolle den Kurs in welchem Status im Katalog sieht](assets/Katalog1a.jpg){ class="shadow lightbox" title="Tab Katalog in den Kurseinstellungen" }

Anschliessend wird angezeigt, für wen der Kurs im aktuellen Zustand sichtbar ist. Sie können den Vorgang auch wiederholen und so mehrere Katalogeinträge für einen Kurs anlegen.

**Weitere Einstellungen:**

Gehen Sie nun als Kursbesitzer:in in den Tab "Freigabe", um die gewünschten weiteren Einstellungen festzulegen:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe"`

![Status Veröffentlicht und Tab Freigabe markiert, darunter der Verwendungszweck Eigenständig und der Zugang für Teilnehmer:innen](assets/Einstellungen_Tab_Freigabe1.jpg){ class="shadow lightbox" title="Tab Freigabe in den Kurseinstellungen" }

!!! tip "Tipp"

    Häufig ist es sinnvoll, den Kurs erst als letzten Schritt in den Katalog einzutragen, nämlich dann, wenn der Kurs fertiggestellt ist und der Zugang für die Lernenden freigegeben werden soll.

    Setzen Sie den Status des Kurses auf "Veröffentlicht", damit die Teilnehmenden den Kurs auch betreten können.


## Wer sieht was im Katalog 1.0?

Kurse können jederzeit in den Katalog eingetragen werden, sind jedoch nicht in jedem Fall für alle sichtbar oder zugänglich. Die Sichtbarkeit im Katalog wird durch mehrere Faktoren beeinflusst, darunter die Kursrolle der aufrufenden Person, der Veröffentlichungsstatus des Kurses sowie die Art der Kursfreigabe, etwa privat oder buchbar.

Benutzerrolle| Freigabeeinstellung| Publikationsstatus
---|---|---
Besitzer:in der Lernressource| Privat, Buchbar, Offen| immer sichtbar
Betreuer:in der Lernressource| Privat, Buchbar, Offen| "Freigabe Betreuer", "Veröffentlicht" oder "Beendet"
Teilnehmer:in der Lernressource| Privat, Buchbar, Offen| "Veröffentlicht" oder "Beendet"
Alle OpenOlat Benutzer:innen| Buchbar, Offen| "Veröffentlicht" oder "Beendet"
Gäste| Offen & Gastzugang aktiviert| "Veröffentlicht" oder "Beendet"

Hier noch ein Beispiel wie sich die Einstellungen der Konfiguration auf den Katalog auswirken:

### Beispiel

Eine Kursbesitzer:in trägt einen Kurs im Katalog ein. Der Kurs hat den Status "Vorbereitung" und steht bei der Freigabe auf "Privat Mitgliederverwaltung durch Administration".

In diesem Fall wird der Kurs im Katalog für Kursbesitzer:innen sowie für alle eingetragenen Mitglieder angezeigt. Der Kurs selbst kann jedoch noch nicht betreten werden, da er weiterhin den Status "Vorbereitung" hat. Erst nach der Veröffentlichung ist der Zugriff für die Mitglieder auch über den Katalog möglich.

Personen, die nicht Mitglied im Kurs sind, sehen den Kurs im Katalog *nicht* und können den Kurs nicht betreten, sich nicht eintragen und ihn auch nicht buchen.

## Anmelden über den Katalog

Soll ein Kurs im Katalog erscheinen, damit sich Interessierte in den Kurs eintragen können, sollten Sie ihn wie folgt konfigurieren.

* Den Kurs wie oben beschrieben im Tab "Katalog" dem Katalog hinzufügen

* Im Tab "Freigabe" ein Angebot vom Typ "frei verfügbar" einrichten
Optional kann bei der Konfiguration ein Enddatum gesetzt werden, wenn die Einschreibung zeitlich begrenzt sein soll.
Zusätzlich empfiehlt sich eine Angebotsbeschreibung sowie das Entfernen des Hakens bei "Automatisch buchen"

* Der Kursstatus muss auf "Vorbereitung" stehen und darf nicht auf "Veröffentlicht" gesetzt sein

So können sich Benutzer:innen die Infoseite des Kurses durchlesen und sich in den Kurs eintragen.
Kursbesitzer:innen sehen alle eingetragenen Personen in der Mitgliederverwaltung des Kurses und können einzelne Personen bei Bedarf wieder entfernen oder per E-Mail kontaktieren. Ein Zugriff auf Inhalte und Kursbausteine ist für die Teilnehmenden aber noch nicht möglich. Dieser wird erst freigeschaltet, wenn der Kurs von den Kursbesitzer:innen auf "Veröffentlicht" gesetzt wird.

## So gelangen Benutzer:innen zum Katalog

Benutzer:innen können den Katalog 1.0 über das obere Menü aufrufen und zur gewünschten Stelle navigieren.

![Kategorie Lernerlebnispfade mit vier Kursen, je Kurs der Lernfortschritt in Prozent oder der Status Bestanden und die Buttons Mehr erfahren und Öffnen](assets/Katalog_Lernerlebnispfad.png){ class="shadow lightbox" title="Kategorie im Katalog 1.0" }

Die Darstellung ist sowohl als Listen- als auch als Tabellenansicht möglich. Angezeigt werden dabei jeweils weitere Informationen z.B. zum Lernfortschritt in Lernerlebnispfaden, dem Durchführungsformat, dem Zeitabschnitt, ob der Kurs bereits bestanden wurde sowie weitere Informationen, die in den Kurseinstellungen hinterlegt wurden. Über den Button "Mehr erfahren" gelangen Benutzer:innen zur Infoseite des Kurses.


!!! warning "Katalog 2.0 löst den Katalog 1.0 ab"

    Der Katalog 1.0 wird nicht mehr weiterentwickelt und in einer der nächsten Versionen vollständig entfernt. Richten Sie neue Kataloge mit dem [Katalog 2.0](catalog2.0/index.de.md) ein. Wie Sie dort Angebote erstellen, beschreibt die Seite [Katalog 2.0: Angebote](catalog2.0_angebote.de.md).

[Zum Seitenanfang ^](#catalog_1)

---


## Weiterführende Informationen {: #further_information}

[Katalog 2.0: Übersicht >](catalog2.0/index.de.md)<br>
[Katalog 2.0: Angebote >](catalog2.0_angebote.de.md)<br>
[Kurseinstellungen >](../learningresources/Course_Settings/index.de.md)<br>
[Allgemeine Funktionen: Infoseite >](../learningresources/General_Functions_Infopage/index.de.md)

**youtube**<br>
[Katalog](<https://www.youtube.com/embed/LiqkkT06hWo>)<br>
[Kurs in Katalog eintragen](<https://www.youtube.com/embed/hc5yJAPIX9s>)

[Zum Seitenanfang ^](#catalog_1)
