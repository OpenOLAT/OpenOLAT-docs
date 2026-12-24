# Kursbaustein "Microsoft Teams" {: #microsoft_teams}

## Steckbrief

Name | Microsoft Teams
---------|----------
Icon | :o_icon_o_vc_icon:
Verfügbar seit | Release 15.4
Funktionsgruppe | [Kommunikation und Kollaboration](Course_Elements/Communication_and_Collaboration/index.de.md)
Verwendungszweck | Integration der Webkonferenz-Software Microsoft Teams
Bewertbar | nein
Spezialität / Hinweis | Microsoft Teams ist eine kommerzielle Software. Ihre Organisation braucht dafür eine Lizenz, und Systemadministrator:innen schalten das Modul "Microsoft Teams" ein.


:octicons-device-camera-video-24: **Video-Einführung**: [Microsoft Teams](<https://www.youtube.com/embed/eyHOaF-ujuE>){:target="_blank"}

Für ein Online-Treffen mit Microsoft Teams öffnen Teilnehmende den Kursbaustein im Kurs. Dort sehen sie die Liste der Online-Termine und öffnen einen davon mit "Auswählen":

![Teilnehmende sehen in der Liste "Aktuelle und zukünftige Online-Termine" Name, Beginn und Ende und öffnen einen Online-Termin mit "Auswählen"](assets/course_element_microsoft_teams_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Microsoft Teams in der Kursansicht · 2026.12.24" }

## Funktionen der Software  {: #software_functions}

Microsoft Teams ermöglicht virtuelle Räume für synchrone Online-Termine mit Webcam- und Audio-Unterstützung.

## Systemvoraussetzungen {: #system_requirements}

MS Teams läuft als App und im Browser. Für Online-Termine im Browser unterstützt Microsoft die Browser Microsoft Edge, Google Chrome, Firefox und, mit Einschränkungen, Safari. Firefox braucht dafür das Plugin OpenH264. Im Browser zeigt ein Online-Termin nur einen Videostrom, auf Mobilgeräten empfiehlt Microsoft die App. Welche Versionen gelten, steht bei Microsoft: [Microsoft Learn: Limits and specifications for Microsoft Teams (englisch)](https://learn.microsoft.com/en-us/microsoftteams/limits-specifications-teams){:target="_blank"}

!!! tip "Empfehlung"

    Für alle Funktionen, insbesondere die Breakout-Räume, empfiehlt sich die MS Teams **Desktop-App** unter Windows oder macOS. Im Webbrowser sowie unter Linux, iOS und Android fehlen einzelne Funktionen.

## Rollen in MS Teams {: #teams_roles}

In einem Online-Termin mit MS Teams gibt es drei Rollen:

| Rolle | Wer | Rechte |
|-------|-----|--------|
| **Organizer** | Genau ein Konto pro Online-Termin, je nachdem, wer zuerst startet:<br>Besitzer:in oder Betreuer:in startet: diese Person<br>Teilnehmer:in startet: keine Betreuer:in | Breakout-Räume erstellen, Einstellungen in MS Teams, volle Kontrolle |
| **Presenter** | Alle Personen gemäss der Einstellung "Moderator:in" des Online-Termins (siehe [Moderator-Optionen im Detail](#moderator_options)) | Bildschirm teilen, Inhalte verwalten |
| **Attendee** | Alle übrigen Teilnehmenden | Zuhören und zuschauen |

!!! warning "Achtung: Der erste Start entscheidet über die Rolle Organizer"

    Startet eine Besitzer:in oder Betreuer:in den Online-Termin als Erste, erhält sie automatisch die Rolle Organizer, unabhängig von der Einstellung "Moderator:in" in OpenOlat. Startet eine Teilnehmer:in als Erste, wird keine Betreuer:in Organizer. Betreuer:innen können in diesem Online-Termin dann keine Breakout-Räume erstellen. Die Rolle Organizer lässt sich nachträglich weder in OpenOlat noch in Microsoft Teams ändern oder neu vergeben.

    Das gilt auch für permanente Reservierungen (Online-Termine ohne Datum): Wer als Besitzer:in oder Betreuer:in zuerst startet, bleibt dauerhaft Organizer. Nur diese Person hat Zugriff auf erweiterte Funktionen wie Breakout-Räume, auch wenn die Betreuung wechselt. Soll eine andere Person als Organizer auftreten, legen Sie einen neuen Online-Termin an.

## Online-Termine anlegen bei geschlossenem Kurseditor [:octicons-tag-16:{ title="ab Release 15.4 (OO-5124)" }](https://track.frentix.com/issue/OO-5124) {: #closed_editor_configuration}

Damit Teilnehmende einen Online-Termin mit Microsoft Teams direkt aus dem Kurs betreten können, legen Besitzer:innen und Betreuer:innen des Kurses dafür Online-Termine an. Das geschieht im laufenden Kurs, nicht im Kurseditor. Öffnen sie den Kursbaustein "Microsoft Teams", stehen über seiner Ansicht zwei Schaltflächen nebeneinander, die Segmente "Online-Termine" und "Terminverwaltung". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Die Auswahl "Online-Termin hinzufügen" steht im Segment "Terminverwaltung":<br>
`Kursbaustein "Microsoft Teams" > Segment "Terminverwaltung" > Online-Termin hinzufügen`

### Varianten beim Anlegen von Online-Terminen {: #meeting_variants}

Die Auswahl "Online-Termin hinzufügen" bietet vier Varianten an:

  * **Online-Termin hinzufügen**: ein einzelner Online-Termin mit Beginn und Ende.
  * **Permanente Reservierung hinzufügen**: ein Online-Termin ohne Datum, der dauerhaft offen steht. Die Variante erscheint nur, wenn die System-Administration die Option [Online-Termine ohne Datum/permanent](../../manual_admin/administration/Teams_module.de.md#permanent_meetings) auf "Ein" belassen hat. "Ein" ist der Standard. [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9666)" }](https://track.frentix.com/issue/OO-9666)
  * **Täglich wiederkehrende Online-Termine hinzufügen**: ein Online-Termin pro Werktag, Montag bis Freitag, in einer gewählten Zeitspanne.
  * **Wöchentlich wiederkehrende Online-Termine hinzufügen**: ein Online-Termin pro Woche in einer gewählten Zeitspanne.

![Geöffnete Auswahl Online-Termin hinzufügen mit vier Varianten, markiert ist Permanente Reservierung hinzufügen](assets/course_element_microsoft_teams_add_meeting_v1_de.png){ class="shadow lightbox" title="Segment Terminverwaltung im Kursbaustein Microsoft Teams · 2026.10.05" }

Jede Variante legt eigenständige Online-Termine an, bei wiederkehrenden Terminen einen je Datum. Im Segment "Terminverwaltung" öffnet der Link "Bearbeiten" jeden Online-Termin einzeln. Ist ein Online-Termin samt Nachlaufzeit vorbei, steht dort "Ansehen". Der Link "Löschen" entfernt einen Online-Termin nach einer Rückfrage. Mehrere Online-Termine löschen Sie gemeinsam, indem Sie sie ankreuzen und dann "Löschen" wählen.

## Online-Termin hinzufügen: Die Einstellungen im Detail {: #add_meeting}

### Konfiguration Online-Termin

!!! info "Kontakt"

    Die Karten "Teilnehmer:innen können den Termin eröffnen" erscheinen nur, wenn Ihre Organisation in der Serverkonfiguration ein Microsoft-Konto für das Eröffnen durch Teilnehmende hinterlegt hat. Für eine Änderung wenden Sie sich an Ihre Organisation.

Beim einzelnen Online-Termin genügen vier Angaben: Name, Beginn, Ende und wer moderiert. Mit den übrigen Feldern passen Sie den Online-Termin an, etwa für externe Personen oder für eine Aufzeichnung. "Speichern" legt den Online-Termin im Kurs an. Das Beispiel enthält zusätzlich eine Beschreibung, einen Zugang für externe Personen sowie Vorlauf- und Nachlaufzeit:

![Ausgefülltes Beispiel für einen Online-Termin mit Beginn, Ende, Vorlauf- und Nachlaufzeit, die Terminaufzeichnung ist aus, als Moderator:in gilt die Rolle Betreuer:in / Besitzer:in](assets/course_element_microsoft_teams_config_v1_de.png){ class="shadow lightbox" title="Dialog Online-Termin hinzufügen · 2026.12.24" }

  *  **Name**: Unter diesem Namen steht der Online-Termin in der Liste. Pflichtfeld.
  *  **Erstellt durch**: Der Name der Person, die den Online-Termin anlegt, wird automatisch angezeigt.
  *  **Beschreibung**: Teilnehmende lesen sie in der Detailansicht, bevor sie dem Online-Termin beitreten.
  *  **Hauptmoderator:in**: Hier tragen Sie den Namen einer Person ein. Vorbelegt ist der Name der Person, die den Online-Termin anlegt. Die Rolle Presenter in Microsoft Teams vergeben Sie mit dem Feld "Moderator:in" (siehe [Rollen in MS Teams](#teams_roles)).
  *  **Gäste**: Das Kontrollkästchen "erlauben" lässt nicht angemeldete Personen am Online-Termin teilnehmen. Diese Option erscheint, sobald der Kurs öffentlich zugänglich und der Gastzugang aktiviert ist.
  *  **Zugang externe Benutzer:innen**: Hier öffnen Sie den Online-Termin für Personen ohne OpenOlat-Konto. Tragen Sie ein frei wählbares Kennzeichen ein, ein Wort ohne Sonderzeichen, das noch kein anderer Online-Termin trägt. OpenOlat erzeugt daraus einen Link, den Sie mit externen Personen teilen, z. B. per E-Mail. Besitzer:innen und Betreuer:innen finden ihn auf der Seite des Online-Termins unter "Link für externe Benutzer:innen", bis der Online-Termin beendet ist. Dort zeigen Sie ihn auch als QR-Code, siehe [Links kopieren und als QR-Code weitergeben](../basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982)
  *  **Raumbuchungen anzeigen**: Öffnet einen Kalender mit den Online-Terminen der Instanz, in dem Sie belegte Zeiten prüfen.
  *  **Terminaufzeichnung**: Schaltet die Aufzeichnung für diesen Online-Termin ein oder aus. Der Schalter erscheint nur, wenn die System-Administration die Funktion eingeschaltet hat. Was die Einstellung bewirkt und welche Felder dazukommen, steht im Abschnitt [Terminaufzeichnung](#meeting_recording).
  *  **Teilnehmer:innen können den Termin eröffnen** :octicons-tag-16:{ title="ab Release 15.4.1 (OO-5250)" }: Bestimmt, ob Teilnehmende den Online-Termin starten dürfen, ohne dass eine Betreuer:in anwesend ist. Zur Wahl stehen zwei Karten. "Nicht erlaubt" ist vorausgewählt. Mit "Erlaubt" starten auch Teilnehmende. Empfohlen ist "Erlaubt" nur für Treffen ohne Betreuer:in, zum Beispiel einer Lerngruppe; ist eine Betreuer:in vorgesehen, bleibt es bei "Nicht erlaubt" und sie startet selbst. Teilnehmende müssen zum Starten in OpenOlat über "Microsoft Azure AD" mit einem Microsoft-Konto der Organisation angemeldet sein. Schritt für Schritt beschreibt das die Anleitung [Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.de.md) Vier Punkte sind dabei wichtig:
      * **Moderator:in**: Das Feld muss auf "Organisation" oder "Alle" stehen. Beim Anlegen oder Bearbeiten eines einzelnen Online-Termins bietet es mit "Erlaubt" nur diese beiden an. War "Rolle Betreuer:in / Besitzer:in" gewählt, wechselt die Auswahl auf "Alle".
      * **Breakout-Räume:** Eröffnet eine Teilnehmer:in den Online-Termin, stehen den Betreuer:innen keine [Breakout-Räume](#breakout_rooms) zur Verfügung. Die Oberfläche nennt sie hier "Gruppenräume".
      * **Terminaufzeichnung:** Ist sie eingeschaltet, steht die Auswahl fest auf "Nicht erlaubt". Schalten Sie die Terminaufzeichnung aus, wählen Sie "Erlaubt" danach neu.
      * **Wiederkehrende Online-Termine:** Auch mit "Erlaubt" muss eine Besitzer:in oder Betreuer:in täglich oder wöchentlich wiederkehrende Online-Termine starten. Versucht es eine Teilnehmer:in, erscheint die Fehlermeldung "Organizer fehlt". Sollen Teilnehmende starten, legen Sie einzelne Online-Termine oder eine permanente Reservierung an.
  *  **Moderator:in**: Bestimmt, wer in MS Teams die Rolle Presenter erhält (siehe [Rollen in MS Teams](#teams_roles)). Pflichtfeld.

!!! info "Kontakt"

    Die Karten "Teilnehmer:innen können den Termin eröffnen" erscheinen, sobald Ihre Organisation in der Serverkonfiguration ein Microsoft-Konto dafür hinterlegt hat. Für eine Änderung wenden Sie sich an Ihre Organisation.

#### Moderator-Optionen im Detail {: #moderator_options}

| OO-Einstellung | Wer wird Presenter in Teams |
|---|---|
| **Rolle Betreuer:in / Besitzer:in** | Nur Kursbetreuer:innen und -besitzer:innen; alle anderen Teilnehmenden werden Attendees |
| **Organisation** | Alle Benutzer:innen der Azure-Organisation erhalten beim Beitritt automatisch die Rolle Presenter. Gemeint ist die Organisation bei Microsoft, nicht eine Organisation in OpenOlat |
| **Alle** | Alle Teilnehmenden werden Presenter |

!!! info "Wichtig"

    Die Einstellungen eines Online-Termins lassen sich nur ändern, solange er noch nicht gestartet wurde. Danach zeigt das Formular die Einstellungen nur noch an. Sollen andere Moderator-Einstellungen gelten, legen Sie einen neuen Online-Termin an.

### Bei Online-Terminen mit Datum {: #meeting_with_date}

  *  **Beginn**: Datum und Uhrzeit, zu der der Online-Termin beginnt.
  *  **Vorlaufzeit (Min.)**: Zeit in Minuten vor dem Beginn, in der Besitzer:innen und Betreuer:innen den Online-Termin bereits starten und betreten können. Für Teilnehmende öffnet der Online-Termin erst zum Beginn.
  *  **Ende**: Datum und Uhrzeit, zu der der Online-Termin endet.
  *  **Nachlaufzeit (Min.)**: Zeit in Minuten nach dem Ende, um die sich der Online-Termin für alle Personen verlängern lässt.

!!! info "Wichtig"

    Bei täglich oder wöchentlich wiederkehrenden Online-Terminen legen Sie zusätzlich "Start wiederkehrendes Datum" und "Ende wiederkehrendes Datum" fest. Im nächsten Schritt listet der Assistent alle Termine dieser Zeitspanne auf. Dort lassen sich einzelne Termine löschen oder über "Online-Termin hinzufügen" ergänzen.

In der Konfiguration eines Online-Termins öffnet der Link "Raumbuchungen anzeigen" beim Anlegen und beim Bearbeiten einen Kalender mit allen Microsoft Teams Online-Terminen der Instanz, die ein Datum haben. Permanente Reservierungen ohne Datum erscheinen darin nicht. Trotz der Beschriftung zeigt der Kalender keine Raumbuchungen aus dem Modul "Räume", sondern nur Online-Termine. Bei täglich oder wöchentlich wiederkehrenden Online-Terminen steht der Button "Raumbuchungen anzeigen" in Schritt 2 des Assistenten über der Liste der Termine. Das erleichtert es, zeitliche Engpässe bzw. eine starke Auslastung des Systems frühzeitig zu erkennen und gegebenenfalls einen anderen Termin zu wählen.

## Terminaufzeichnung [:octicons-tag-16:{ title="ab Release 21.1 (OO-9665)" }](https://track.frentix.com/issue/OO-9665) {: #meeting_recording}

Wer einen Online-Termin aufzeichnet, will die Aufzeichnung danach den Teilnehmenden zeigen, ohne Dateien zu verschicken. Mit der Terminaufzeichnung holt OpenOlat die fertige Aufzeichnung aus Microsoft Teams ab, legt sie beim Online-Termin ab und zeigt sie dort an. Wer sie sehen darf, bestimmen Sie über Rollen. Ist in der System-Administration bei "Aufzeichnungen automatisch löschen" eine Zahl Tage eingetragen, löscht OpenOlat die Aufzeichnung danach automatisch.

Die Terminaufzeichnung gehört zum Online-Termin, nicht zum Kursbaustein. Sie wirkt darum an allen Orten gleich, an denen Online-Termine mit Microsoft Teams entstehen: Kursbaustein "Microsoft Teams", "Kurs Termine", Kursbaustein "Terminplanung", Gruppen und Betreuer:innen-Chat.

Voraussetzung ist, dass die System-Administration die Funktion "Terminaufzeichnung" eingeschaltet hat, siehe [Modul Microsoft Teams](../../manual_admin/administration/Teams_module.de.md#meeting_recording). Sonst fehlen die Einstellungen im Online-Termin, und OpenOlat holt keine Aufzeichnung ab. Eine Aufzeichnung, die jemand direkt in Microsoft Teams startet, bleibt dann in Microsoft Teams.

### Einstellungen im Online-Termin {: #recording_settings}

Beim Anlegen oder Bearbeiten eines Online-Termins legen Sie fest, ob und wie er aufgezeichnet wird. Die Standardwerte kommen aus der System-Administration, Sie können sie je Online-Termin ändern.

  *  **Terminaufzeichnung**: Mit "Ein" darf der Online-Termin aufgezeichnet werden. Alle Personen müssen dann vor dem Betreten auf der Seite des Online-Termins "Ich bin einverstanden" ankreuzen, und die Auswahl "Teilnehmer:innen können den Termin eröffnen" steht fest auf "Nicht erlaubt". OpenOlat merkt sich die Zustimmung beim Beitritt für diesen Online-Termin und kreuzt sie beim nächsten Aufruf vor. Für Personen, die als Gast angemeldet sind, gilt das nicht. Mit "Aus" wird nichts aufgezeichnet, und die Seite des Online-Termins zeigt keine Aufzeichnungen.
  *  **Aufzeichnung starten**: "Automatisch, sobald der Online-Termin beginnt" oder "Manuell durch die Sitzungsleitung". Die Einstellung wirkt beim ersten Start des Online-Termins. Wer ihn zum ersten Mal startet, sieht neben dem Button "Online-Termin starten" das Kontrollkästchen "Aufzeichnung automatisch starten". Es ist nach dieser Einstellung vorbelegt und lässt sich vor dem Start ändern. Danach zeigt die Seite allen Personen den Button "Meeting beitreten" und kein Kontrollkästchen mehr, auch wenn das Meeting in Microsoft Teams schon beendet ist.
  *  **Aufzeichnung automatisch veröffentlichen für**: Die Rollen, die die Aufzeichnung nach dem Online-Termin sehen: "Besitzer:innen / Betreuer:innen", "Teilnehmer:innen des Kurses / der Gruppe", "Alle Teilnehmer:innen des Online-Termins (ausser Gäste)" und "Gäste". Ist keine Rolle angekreuzt, veröffentlicht OpenOlat die Aufzeichnung nicht automatisch. Sie publizieren sie dann nach dem Online-Termin von Hand.

Die beiden Felder "Aufzeichnung starten" und "Aufzeichnung automatisch veröffentlichen für" erscheinen erst, wenn die Terminaufzeichnung eingeschaltet ist.

Das Bild zeigt nur den unteren Teil des Formulars. Die übrigen Felder, zum Beispiel den Link "Raumbuchungen anzeigen", beschreibt der Abschnitt [Online-Termin hinzufügen: Die Einstellungen im Detail](#add_meeting).

![Terminaufzeichnung auf Ein, darunter Aufzeichnung starten und vier Rollen zum Veröffentlichen, die Karte Nicht erlaubt fest gewählt](assets/course_element_microsoft_teams_recording_settings_v1_de.png){ class="shadow lightbox" title="Unterer Teil des Dialogs Online-Termin hinzufügen · 2026.10.05" }

### Aufzeichnungen nach dem Online-Termin {: #recordings_list}

Wer nach dem Online-Termin die Aufzeichnung ansehen oder freigeben will, findet sie auf der Seite des Online-Termins in der Liste "Aufzeichnungen". OpenOlat holt Aufzeichnungen einmal pro Stunde aus Microsoft Teams ab, frühestens 15 Minuten nach dem Ende des Online-Termins. Online-Termine ohne Datum kommen bei jedem Abholen an die Reihe. Bis eine Aufzeichnung in der Liste steht, zeigt sie "Es ist zur Zeit noch keine Aufzeichnung für diesen Online-Termin vorhanden".

Schneller geht es für den Organizer, also die Person, die den Online-Termin zuerst gestartet hat (siehe [Rollen in MS Teams](#teams_roles)). Ruft sie die Seite mit ihrer Microsoft-Anmeldung auf, fragt OpenOlat sofort bei Microsoft Teams nach und trägt vorhandene Aufzeichnungen gleich in die Liste ein. Öffnen lässt sich eine so eingetragene Aufzeichnung erst nach dem stündlichen Abholen, weil OpenOlat die Datei dabei ablegt.

Die Liste zeigt je Aufzeichnung "Name", "Beginn", "Ende" und den Link "Öffnen". "Öffnen" zeigt die Aufzeichnung in OpenOlat an, dort lässt sie sich auch herunterladen. Der Link erscheint, sobald OpenOlat die Datei abgeholt hat, und nur, wenn die Aufzeichnung für eine Rolle der Person veröffentlicht ist. Das gilt auch für Besitzer:innen und Betreuer:innen.

Das Bild zeigt die Seite eines Online-Termins kurz nach dem Ende: Die Aufzeichnung steht in der Liste, die Spalte "Öffnen" ist noch leer. Darüber stehen der Hinweis "Aufzeichnungen" mit "Ich bin einverstanden" und der Button "Meeting beitreten". Neben dem Button steht in Klammern der Name aus Ihrem Microsoft-Konto, unter dem Sie beitreten, nicht Ihr Name in OpenOlat.

![Hinweis Aufzeichnungen mit Ich bin einverstanden über dem Button Meeting beitreten, darunter eine Aufzeichnung noch ohne Link Öffnen](assets/course_element_microsoft_teams_recording_start_page_v1_de.png){ class="shadow lightbox" title="Seite eines Online-Termins mit Terminaufzeichnung · 2026.10.05" }

Besitzer:innen und Betreuer:innen sehen zusätzlich die Spalte "Veröffentlichen" ("Publizieren") und je Aufzeichnung das Menü "Weitere Aktionen" am Zeilenende. Ist in der System-Administration bei "Aufzeichnungen automatisch löschen" eine Zahl Tage eingetragen, zeigt ihnen die Spalte "Wird nicht automatisch gelöscht" (Schloss-Symbol), welche Aufzeichnungen davon ausgenommen sind.

Der Link "Veröffentlichen" in der Zeile einer Aufzeichnung öffnet das Fenster "Veröffentlichen für:" mit denselben vier Rollen wie im Online-Termin. Angekreuzt sind die Rollen, für die die Aufzeichnung bereits veröffentlicht ist. Der Button "Veröffentlichen" ("Publizieren") übernimmt die Auswahl. So geben Sie eine Aufzeichnung nachträglich frei oder ziehen die Freigabe zurück.

![Vier Rollen zum Publizieren, angekreuzt nur Besitzer:innen / Betreuer:innen, darunter der Button Publizieren](assets/course_element_microsoft_teams_recording_publish_v1_de.png){ class="shadow lightbox" title="Fenster Veröffentlichen für in der Liste Aufzeichnungen · 2026.10.05" }

Das Menü "Weitere Aktionen" einer Aufzeichnung bietet drei Aktionen:

  *  **Öffnen**: zeigt die Aufzeichnung an, sobald OpenOlat die Datei abgeholt hat. Vorher bewirkt die Aktion nichts. Anders als der Link in der Liste hängt sie nicht davon ab, für welche Rollen die Aufzeichnung veröffentlicht ist.
  *  **Aufzeichnung nicht löschbar**: nimmt die Aufzeichnung vom automatischen Löschen aus, zum Beispiel eine Vorlesung, die dauerhaft gebraucht wird. Für eine so markierte Aufzeichnung steht an derselben Stelle "Aufzeichnung löschbar", das die Ausnahme wieder aufhebt.
  *  **Löschen**: löscht die Aufzeichnung nach einer Rückfrage endgültig. Der Online-Termin bleibt bestehen.

![Drei Aktionen einer Aufzeichnung: Öffnen, Aufzeichnung nicht löschbar und Löschen](assets/course_element_microsoft_teams_recording_actions_v1_de.png){ class="shadow lightbox" title="Menü Weitere Aktionen in der Liste Aufzeichnungen · 2026.10.05" }

## Breakout-Räume {: #breakout_rooms}

Breakout-Räume erstellt und verwaltet nur der Organizer eines Online-Termins (siehe [Rollen in MS Teams](#teams_roles)). Damit Sie Breakout-Räume nutzen können, starten Sie den Online-Termin als Besitzer:in oder Betreuer:in selbst. Hat eine Teilnehmer:in ihn zuerst gestartet, können Betreuer:innen in diesem Online-Termin keine Breakout-Räume erstellen. Wie Sie das vor dem Anlegen abwägen, steht in der Anleitung [Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.de.md#step_2)

**Unterstützte Plattformen:** Breakout-Räume stehen nur in der Teams Desktop-App unter Windows und macOS zur Verfügung: nicht im Webbrowser und nicht auf mobilen Geräten.

**Einschränkungen bei der Teilnehmerzuweisung:** Folgende Personen können Breakout-Räumen nicht zugewiesen werden:

  * Personen mit einem Teams-Free-Account
  * Personen auf nicht unterstützten Geräten (z.B. CVI-Konferenzgeräte)
  * Offline-Teilnehmende oder Personen mit veralteter Teams-Version

**Weitere Einschränkungen:** Breakout-Räume sind nicht verfügbar bei abgesagten oder gelöschten Online-Terminen, in privaten oder geteilten Kanälen sowie bei entsprechenden Admin-Richtlinien.

**Kapazität:** Pro Online-Termin sind maximal 300 Teilnehmende möglich. Sind es mehr, schaltet Microsoft Teams die Breakout-Funktion automatisch ab. Räume verfallen nach 60 Tagen Inaktivität.

## Anzeige im Kurskalender {: #calender_view}

Wer die Online-Termine des Kurses im Blick behalten will, findet sie im Kurskalender: OpenOlat trägt jeden Online-Termin mit Datum, der im Kursbaustein angelegt wird, automatisch dort ein. Der Kalendereintrag enthält einen Link, der direkt zum Online-Termin führt. Teilnehmende können den Kurskalender abonnieren.

!!! info "Wichtig"
    Im Kurskalender erscheinen nur Termine mit einem definierten Start- und Enddatum. Permanente Reservierungen ohne Datum werden im Kalender nicht angezeigt.

  :octicons-device-camera-video-24: **Video-Einführung**: [Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}

## Online-Termin starten {: #start_meeting}

Damit Teilnehmende einem Online-Termin beitreten können, muss ihn zuerst jemand starten. Das macht eine Besitzer:in oder Betreuer:in des Kurses auf der Seite des Online-Termins: Segment "Online-Termine", dann "Auswählen". Dafür muss sie in OpenOlat mit ihrem Microsoft-Konto der Organisation angemeldet sein, siehe [Modul Microsoft Teams: Voraussetzungen](../../manual_admin/administration/Teams_module.de.md#prerequisites). Dann zeigt die Seite den Button "Online-Termin starten". Er ist ab dem Beginn abzüglich der Vorlaufzeit aktiv, bei Online-Terminen ohne Datum jederzeit. Läuft der Online-Termin bereits, heisst der Button "Meeting beitreten". Daneben steht der Name, unter dem die Person beitritt.

Teilnehmende starten den Online-Termin auf derselben Seite, wenn "Teilnehmer:innen können den Termin eröffnen" auf "Erlaubt" steht und sie mit ihrem Microsoft-Konto der Organisation angemeldet sind. Für sie ist der Button "Online-Termin starten" ab dem Beginn aktiv, bei Online-Terminen ohne Datum jederzeit. Täglich oder wöchentlich wiederkehrende Online-Termine muss eine Besitzer:in oder Betreuer:in starten. Schritt für Schritt: [Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams?](../../manual_how-to/teams_participants_open/teams_participants_open.de.md)

Ohne Microsoft-Anmeldung zeigt die Seite auch Besitzer:innen und Betreuer:innen die Warnung "Sie müssen sich mit einem Microsoft Azure Konto einloggen, um neue MS Teams Meetings eröffnen zu können." Der Button "Meeting beitreten" bleibt dann gesperrt, bis jemand mit Microsoft-Anmeldung den Online-Termin gestartet hat. Daneben steht "(als Gast)".

![Woran Sie die fehlende Microsoft-Anmeldung erkennen: Warnung zur Anmeldung mit einem Microsoft Azure Konto, darunter der gesperrte Button Meeting beitreten mit dem Zusatz als Gast](assets/course_element_microsoft_teams_join_v2_de.png){ class="shadow lightbox" title="Online-Termin aus Sicht der Besitzer:innen · 2026.11.30" }

Dürfen Teilnehmende den Online-Termin eröffnen, sehen auch sie ohne Microsoft-Anmeldung diese Warnung.

## Sicht der Teilnehmenden {: #participant_perspective}

Ruft ein:e Teilnehmer:in den Kursbaustein auf, erscheint die Liste "Aktuelle und zukünftige Online-Termine". Gibt es vergangene Online-Termine, folgt darunter die Liste "Vergangene Online-Termine". Online-Termine ohne Datum sind in der Spalte "Ohne Datum" markiert und stehen immer in der ersten Liste. Ein Klick auf "Auswählen" öffnet die Seite des jeweiligen Online-Termins. Besitzer:innen und Betreuer:innen sehen dieselben Listen im Segment "Online-Termine", daneben das Segment "Terminverwaltung".

![Liste Aktuelle und zukünftige Online-Termine mit vier Online-Terminen, drei davon ohne Datum, je mit Link Auswählen](assets/course_element_microsoft_teams_overview_v1_de.png){ class="shadow lightbox" title="Segment Online-Termine aus Sicht der Besitzer:innen · 2026.10.05" }

Welchen Button Teilnehmende auf der Seite des Online-Termins sehen, hängt davon ab, ob der Online-Termin schon läuft:

| Button | Bedeutung |
|---|---|
| "Meeting beitreten" | Der Online-Termin ist gestartet. Ein Klick öffnet ihn in Microsoft Teams in einem neuen Fenster. |
| "Meeting beitreten", gesperrt | Noch niemand hat den Online-Termin gestartet. |
| "Online-Termin starten" | Noch niemand hat den Online-Termin gestartet, und die Teilnehmer:in darf ihn mit ihrer Microsoft-Anmeldung selbst starten. |

Neben dem Button steht der Name, unter dem die Person beitritt. Ohne Microsoft-Anmeldung in OpenOlat steht dort "(als Gast)", unabhängig vom Gastzugang des Kurses. Wer den Online-Termin wann startet, steht im Abschnitt [Online-Termin starten](#start_meeting). Ob Teilnehmende ihn auch ohne Betreuer:in eröffnen dürfen, bestimmt die Einstellung "Teilnehmer:innen können den Termin eröffnen" (siehe [Online-Termin hinzufügen: Die Einstellungen im Detail](#add_meeting)).

Ist für den Online-Termin die Terminaufzeichnung eingeschaltet und der Button aktiv, steht über dem Button der Abschnitt "Aufzeichnungen": "Dieser Online-Termin kann aufgezeichnet werden. Die Aufzeichnung kann nach dem Online-Termin in OpenOlat veröffentlicht werden." Den Online-Termin betreten Sie erst, wenn Sie "Ich bin einverstanden" angekreuzt haben. Nach dem Online-Termin erscheint die Aufzeichnung auf derselben Seite in der Liste "Aufzeichnungen". Mit "Öffnen" sehen Sie sie an, sofern sie für Ihre Rolle veröffentlicht ist. Gäste sehen eine Aufzeichnung nur, wenn die Rolle "Gäste" gewählt ist. Details: [Terminaufzeichnung](#meeting_recording).

!!! info "Wichtig"

    Bei beendeten Online-Terminen ist der Beitritt nicht mehr möglich. Die Seite des Online-Termins zeigt dann "Der Online-Termin wurde bereits beendet."

## Bei Problemen {: #troubleshooting}

Bei Fragen zur Bedienung von Microsoft Teams hilft die Microsoft-Hilfe weiter:

[Microsoft-Hilfe: Problembehandlung in Microsoft Teams](https://support.microsoft.com/de-de/teams/platform/troubleshoot-in-microsoft-teams){:target="_blank"}

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kommunikation und Kollaboration >](Course_Elements/Communication_and_Collaboration/index.de.md)<br>
[Microsoft Learn: Limits and specifications for Microsoft Teams (englisch)](https://learn.microsoft.com/en-us/microsoftteams/limits-specifications-teams){:target="_blank"}<br>
[Modul Microsoft Teams >](../../manual_admin/administration/Teams_module.de.md)<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams? >](../../manual_how-to/teams_participants_open/teams_participants_open.de.md)<br>
[Microsoft-Hilfe: Problembehandlung in Microsoft Teams](https://support.microsoft.com/de-de/teams/platform/troubleshoot-in-microsoft-teams){:target="_blank"}

**Weiterführend**<br>
[Virtuelle Klassenzimmer >](../basic_concepts/Virtual_classrooms.de.md)<br>
[Kursbaustein "Zoom" >](zoom/index.de.md)<br>
[Termine und Absenzen >](../basic_concepts/Events_and_Absences.de.md)<br>
[Gruppenwerkzeuge >](../groups/Using_Group_Tools.de.md)

**youtube**<br>
[Microsoft Teams](<https://www.youtube.com/embed/eyHOaF-ujuE>)<br>
[Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>)

[Zum Seitenanfang ^](#microsoft_teams)
