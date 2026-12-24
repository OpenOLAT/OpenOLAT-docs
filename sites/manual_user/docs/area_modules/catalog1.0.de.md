# Katalog 1.0 {: #catalog_1}

!!! warning "Katalog 2.0 löst den Katalog 1.0 ab"

    Der Katalog 1.0 ist veraltet. Er wird nicht mehr weiterentwickelt und in einer der nächsten Versionen vollständig entfernt. Richten Sie neue Kataloge mit dem [Katalog 2.0](catalog2.0/index.de.md) ein.

    Sie nutzen noch den Katalog 1.0, wenn die Kurseinstellungen den Tab "Katalog" mit dem Button "In Katalog einfügen" zeigen. Das [Bild im Abschnitt "Kurs in den Katalog 1.0 eintragen"](#enter_course) zeigt beides. Der Katalog 2.0 öffnet stattdessen mit einem Suchfeld im Kopfbereich. Welche Version aktiv ist, legen Systemadministrator:innen in der System-Administration fest: `Administration > Module > Katalog > Segment "Einstellungen"`.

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

Kurse können jederzeit in den Katalog eingetragen werden. Wer einen Kurs dort sieht, hängt von der Kursrolle der Person, von der Freigabe und vom Veröffentlichungsstatus des Kurses ab:

Kursrolle| Freigabe| Kurs im Katalog sichtbar
---|---|---
Besitzer:in der Lernressource| Privat, Buchbar, Offen| immer sichtbar
Betreuer:in der Lernressource| Privat, Buchbar, Offen| immer sichtbar, Zugang ab "Freigabe Betreuer:innen"
Teilnehmer:in der Lernressource| Privat, Buchbar, Offen| immer sichtbar, Zugang ab "Veröffentlicht"
Alle OpenOlat-Benutzer:innen| Offen| "Veröffentlicht" oder "Beendet"
Alle OpenOlat-Benutzer:innen| Buchbar, Angebot ohne eigene Bedingung| "Veröffentlicht" oder "Beendet"
Alle OpenOlat-Benutzer:innen| Buchbar, Angebot mit "Benutzerdefinierte Bedingung"| in den Status, die im Angebot gewählt sind, und immer bei "Beendet"
Gäste| Offen & Gastzugang aktiviert| "Veröffentlicht"

### Beispiel: privater Kurs in Vorbereitung {: #beispiel}

Eine Kursbesitzer:in trägt einen Kurs im Katalog ein. Der Kurs hat den Status "Vorbereitung" und steht bei der Freigabe auf "Privat" (Mitgliederverwaltung durch Administration).

In diesem Fall sehen nur Kursbesitzer:innen und die eingetragenen Mitglieder den Kurs im Katalog. Betreuer:innen betreten ihn ab dem Status "Freigabe Betreuer:innen", Teilnehmer:innen ab "Veröffentlicht".

## Einschreibung vor der Veröffentlichung ermöglichen {: #anmelden-uber-den-katalog}

Interessierte können sich über den Katalog in einen Kurs eintragen, bevor er veröffentlicht ist. Als Kursbesitzer:in konfigurieren Sie den Kurs dafür so:

1. Lassen Sie den Kursstatus auf "Vorbereitung".
2. Fügen Sie den Kurs im Tab "Katalog" dem Katalog hinzu, siehe [Kurs in den Katalog 1.0 eintragen](#enter_course).
3. Erstellen Sie im Tab "Freigabe" ein Angebot vom Typ "Frei verfügbar": `Kurs > Administration > Einstellungen > Tab "Freigabe"`.
4. Wählen Sie im Angebot bei "Verfügbar wenn" die Option "Benutzerdefinierte Bedingung".
5. Wählen Sie bei "Status ist" den Status "Vorbereitung". Wählen Sie zusätzlich "Veröffentlicht", wenn sich Interessierte auch nach der Veröffentlichung eintragen sollen.
6. Entfernen Sie das Häkchen bei "Automatisches Buchen". Damit sehen Interessierte vor dem Eintragen Ihre Angebotsbeschreibung.
7. Optional: Setzen Sie ein Enddatum, wenn die Einschreibung zeitlich begrenzt ist.

Benutzer:innen lesen danach die Infoseite des Kurses und tragen sich ein. Kursbesitzer:innen sehen alle eingetragenen Personen in der Mitgliederverwaltung des Kurses, entfernen einzelne Personen bei Bedarf oder kontaktieren sie per E-Mail. Zugriff auf Inhalte und Kursbausteine erhalten die Teilnehmenden, sobald die Kursbesitzer:innen den Kurs auf "Veröffentlicht" setzen.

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
