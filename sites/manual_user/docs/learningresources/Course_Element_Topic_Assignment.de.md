# Kursbaustein "Themenvergabe"  {: #topic_assignment}

## Steckbrief

Name | Themenvergabe
---------|----------
Icon | :o_icon_o_projectbroker_icon:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | [Andere](Course_Elements/Other/index.de.md)
Verwendungszweck | Ausschreibung, Auswahl und Betreuung von Themen zur Bearbeitung durch die Kursteilnehmer:innen
Bewertbar | nein
Spezialität / Hinweis |



Mit dem Kursbaustein "Themenvergabe" schreiben Sie Themen aus, zum Beispiel für Semesterarbeiten, und Teilnehmende bewerben sich dafür im Kurs. Die Betreuung können Sie dabei verteilen: Themenverantwortliche, zum Beispiel Betreuer:innen, schreiben eigene Themen aus und betreuen die Personen, die ein Thema erhalten.

Als Besitzer:in des Kurses bestimmen Sie, wer Themen ausschreiben darf, mit welchen Angaben die Themen beschrieben sind und wie viele Themen jede Person wählen kann. Themenverantwortliche tragen Sie im Kurseditor im Tab "Verantwortliche" ein, auf Wunsch auch Teilnehmende (siehe [Weitere Einstellungen der Themenvergabe](#persons)). Teilnehmende sehen die Themen in einer Tabelle und bewerben sich dort mit "Wählen".

![Teilnehmende sehen je Thema die verantwortliche Person, den Umfang und den Status "Frei" und bewerben sich mit "Wählen" für höchstens ein Thema](assets/course_element_topic_assignment_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Themenvergabe aus Sicht der Teilnehmenden · 2026.12.24" }

## Editoransicht

### Themenvergabe konfigurieren

Im Tab "Konfiguration" bestimmen Sie, wie viele Themen Teilnehmende wählen, ob ihre Wahl sofort gilt, welche Angaben ein Thema trägt und ob es Fristen gibt.

`Kurs > Administration > Kurseditor > Kursbaustein "Themenvergabe" > Tab "Konfiguration"`

Der Tab hat die drei Bereiche "Konfiguration", "Zusätzliche Felder" und "Termine". Jeder Bereich hat einen eigenen Button "Speichern". Speichern Sie deshalb einen Bereich, bevor Sie zum nächsten wechseln. Die Änderungen gelten im Kurs, sobald Sie ihn [publizieren](Using_additional_Course_Editor_Tools.de.md#publish).

![Höchstens ein Thema pro Person, Annahme durch die Themenverantwortlichen, zusätzliches Feld "Umfang" mit zwei Werten, unter "Termine" Einschreibetermin und Abgabetermin eingeschaltet](assets/course_element_topic_assignment_config_v2_de.png){ class="shadow lightbox" title="Kurseditor, Themenvergabe, Tab Konfiguration · 2026.12.24" }

#### Anzahl Themen pro Teilnehmer:in limitieren? {: #topics_per_participant}

Mit dieser Option geben Sie an, wie viele Themen eine Person in diesem Kursbaustein höchstens wählt.

#### Themenverantwortliche müssen Teilnehmer:innen akzeptieren {: #accept_participants}

Mit dieser Option bewerben sich Teilnehmende zuerst als Kandidat:innen, und die Themenverantwortlichen entscheiden, wer das Thema erhält. Ohne diese Option gilt die Wahl sofort, solange Plätze frei sind. Schalten Sie die Option später aus, akzeptiert OpenOlat alle bisherigen Kandidat:innen sofort. Das lässt sich nicht rückgängig machen.

#### Nur ein Thema erlaubt (Akzeptierte Teilnehmer:innen werden automatisch aus allen anderen Themen ausgetragen) {: #one_topic_only}

Mit dieser Option bewerben sich Teilnehmende für mehrere Themen und erhalten eines davon: Sobald sie für ein Thema akzeptiert sind, trägt OpenOlat sie aus den anderen aus. Die Option erscheint, sobald "Themenverantwortliche müssen Teilnehmer:innen akzeptieren" eingeschaltet ist.

#### Zusätzliche Felder {: #additional_fields}

Mit "Feld hinzufügen" ergänzen Sie bis zu fünf eigene Angaben zu den Themen, zum Beispiel den Umfang der Arbeit. Unter "Name" steht die Bezeichnung des Feldes. Unter "Wert" geben Sie die Auswahlmöglichkeiten ein, getrennt durch Strichpunkte oder Zeilenumbrüche. Themenverantwortliche wählen dann einen Wert aus. Bleibt "Wert" leer, geben sie selbst einen Text ein. Mit "Erscheint in der Tabelle" sehen Teilnehmende die Angabe schon in der Themenübersicht, sonst erst in der Beschreibung des Themas.

#### Einschreibetermin {: #registration_deadline}

Mit dieser Option legen Themenverantwortliche für jedes Thema fest, in welchem Zeitraum Teilnehmende es wählen und abwählen. Themenverantwortliche tragen Teilnehmende auch ausserhalb dieses Zeitraums ein und aus. Mit "Erscheint in der Tabelle" steht der Termin in der Themenübersicht.

#### Abgabetermin {: #due_date}

Mit dieser Option legen Themenverantwortliche für jedes Thema fest, in welchem Zeitraum Teilnehmende Dateien in den [Abgabeordner](#persons) hochladen. Mit "Erscheint in der Tabelle" steht auch dieser Termin in der Themenübersicht.

---

### Weitere Einstellungen der Themenvergabe  {: #persons}

**Themenverantwortliche ernennen - Tab "Verantwortliche"**

  Im Tab "Verantwortliche" fügen Sie die Personen hinzu, die Themen ausschreiben und betreuen dürfen. Diese Personen brauchen keine Autorenrechte.

  Die hinzugefügten Personen erscheinen in der Gruppe "Zuständig für dieses Thema". Über die Aktion "Benutzer:in hinzufügen" :o_icon_o_icon_add_member: öffnen Sie den Dialog zum Hinzufügen einer weiteren Person [:octicons-tag-16:{ title="ab Release 20.3.1 (OO-9307)" }](https://track.frentix.com/issue/OO-9307){:target="_blank"}.

  Entfernen Sie Themenverantwortliche, die bereits Themen ausgeschrieben haben, betreuen sie diese weiterhin, können aber keine neuen Themen ausschreiben.

  Importieren Sie den Kursbaustein "Themenvergabe" aus einem anderen Kurs, trägt OpenOlat die importierende Person automatisch als verantwortliche Person der importierten Themen ein, sofern sie Mitglied des Zielkurses ist. Ist die importierende Person kein Mitglied des Zielkurses, haben die importierten Themen keine verantwortliche Person [:octicons-tag-16:{ title="ab Release 20.2.2 (OO-9184)" }](https://track.frentix.com/issue/OO-9184){:target="_blank"}.

* **Rolle der Themenverantwortlichen**

  Trägt Sie die Besitzer:in des Kurses im Tab "Verantwortliche" ein, schreiben Sie selbst Themen aus und betreuen sie. Öffnen Sie die Kursansicht und navigieren Sie zur Themenvergabe. Als verantwortliche Person haben Sie Zugriff auf die zugehörigen Ordner. Zudem editieren Sie das Thema, verwalten die Teilnehmenden des Themas und fügen weitere Themenverantwortliche hinzu.

* **Ordner - Tab "Teilbausteine"**

  Hier schalten Sie den Abgabeordner und den Rückgabeordner einzeln zu. In den Abgabeordner laden Teilnehmende ihre Dateien hoch, die dann für die Themenverantwortlichen zugänglich sind. In den Rückgabeordner legen die Themenverantwortlichen Dateien für die Teilnehmenden.

* **Bestätigung der Abgabe - Tab "Abgabe"**

  Der Tab ist aktiv, wenn der Abgabeordner eingeschaltet ist. Optional geben Sie einen Text ein, den OpenOlat der teilnehmenden Person nach erfolgreicher Abgabe der Datei in einem Fenster zeigt. Ohne eigenen Text zeigt OpenOlat sinngemäss: Hiermit wird bestätigt, dass Meier Hubert (hmeier) die Datei "test.html" am 21.09.04 um 00:14:42 hochgeladen hat.

  Wählen Sie die Option _Text zusätzlich als E-Mail verschicken_, schickt OpenOlat der teilnehmenden Person nach erfolgreicher Abgabe zusätzlich eine E-Mail mit dem Bestätigungstext.

## Kursansicht {: #topic_assignment_runtime}

### Thema erstellen

Als Besitzer:in des Kurses oder als Themenverantwortliche richten Sie neue Themen ein. Tragen Sie Teilnehmende als Themenverantwortliche ein, stellen diese selbst Themenvorschläge in den Kurs, zum Beispiel für die weitere Gestaltung des Kurses oder für mögliche Hausarbeiten und Referate.

Klicken Sie auf "Thema erstellen" und geben Sie Titel und Beschreibung des Themas ein. Je nach Konfiguration der Themenvergabe beschreiben Sie das Thema mit weiteren Angaben, legen die Einschreibe- und Abgabefrist fest, bestimmen, wie viele Teilnehmende Ihr Thema wählen dürfen, und laden bei Bedarf Dateien als Anhang hoch. Zudem legen Sie fest, ob Teilnehmende ein Thema wieder abwählen dürfen und ob die Themenverantwortlichen bei Auswahl und Abwahl eine E-Mail erhalten.

!!! tip "Tipp"

    Wollen Sie später die Konfiguration ändern, klicken Sie auf den Titel des Themas. Dort editieren oder löschen Sie das Thema. Akzeptieren Sie die Teilnehmenden manuell, ändern Sie dort auch den Themenstatus von "Frei" auf "Belegt" oder umgekehrt.

### Thema erstellen und bearbeiten im Detail

* **Titel:**

  Hier geben Sie den Titel des Themas ein. Themenverantwortliche können ihn später ändern.

* **Verantwortlich:**

  Hier stehen die Themenverantwortlichen. Ein Klick auf einen Namen öffnet die Visitenkarte der Person, über die Sie sie kontaktieren.

!!! info "Wichtig"

    Legen Sie ein Thema an, erscheinen Sie automatisch als themenverantwortliche Person. Im Tab "Verwaltung Benutzer:innen" übertragen Sie diese Rolle einer anderen Person oder ernennen weitere Themenverantwortliche.

* **Beschreibung:**

  Im Feld "Beschreibung" tragen Sie Detailinformationen zum Thema ein.

* **Themenstatus:**

  In diesem Feld zeigt OpenOlat automatisch den Themenstatus an.

  Akzeptieren Sie Teilnehmende manuell, sehen Sie als Themenverantwortliche einen eigenen Status: "Teilnehmer:in prüfen" heisst, dass Bewerbungen offen sind, "Keine Teilnehmer:innen zu prüfen", dass gerade keine vorliegen. "Teilnehmer:in akzeptiert" steht dort, sobald alle Plätze vergeben sind oder Sie das Thema auf "Belegt" gesetzt haben.

* **Anzahl Bewerber limitieren? / Anzahl Plätze limitieren?:**

  Akzeptieren die Themenverantwortlichen die Teilnehmenden manuell, begrenzen sie hier, wie viele Personen sich bewerben. Gilt die Wahl sofort, begrenzen sie die Anzahl Plätze.

* **Abmelden von Thema erlauben?:**

  Ist die Option aktiviert, können Teilnehmende ein Thema wieder abwählen, bei manueller Annahme bis sie akzeptiert sind. Nach Ablauf der Einschreibefrist ist das Abwählen in jedem Fall gesperrt.

* **Zusätzliche Felder:**

  Hat die Besitzer:in des Kurses im Kurseditor zusätzliche Felder eingerichtet (siehe oben), stehen sie den Themenverantwortlichen hier zur Verfügung. Je nach Feld wählen die Themenverantwortlichen einen Wert aus einem Drop-down-Menü oder geben selbst Text ein.

* **Einschreibetermin:**

  Ist der Termin im Editor eingerichtet, legen Themenverantwortliche hier eine Einschreibefrist fest. Nur in dieser Zeitspanne lässt sich ein Thema wählen oder abwählen. Vor und nach der Frist sind die Links "Wählen" und "Abwählen" deaktiviert, und Teilnehmende können sich nicht in Ihr Thema ein- und austragen. Themenverantwortliche können Teilnehmende vor und nach der Frist manuell ein- oder austragen.

* **Abgabetermin:**

  Ist der Termin im Editor eingerichtet, legen Themenverantwortliche eine Abgabefrist fest. Nur in dieser Zeitspanne lassen sich Dokumente in den Abgabeordner hochladen.

* **Anhang:**

  Im Feld "Anhang" laden die Themenverantwortlichen eine Datei hoch, zum Beispiel ein umfangreiches Dokument zum Thema. Mehrere Dateien laden Sie als ZIP-Datei hoch.

* **E-Mail-Benachrichtigung bei Themen Auswahl/Abwahl:**

  Mit dieser Option erhalten Sie eine E-Mail, wenn Teilnehmende Ihr Thema wählen oder abwählen.

![Themenstatus "Teilnehmer:in prüfen", darunter markiert die Buttons Thema editieren, Thema löschen und Themenstatus auf "Belegt" setzen](assets/course_element_topic_assignment_topic_description_v1_de.png){ class="shadow lightbox" title="Tab Beschreibung eines Themas · 2026.11.03" }

Über "Thema editieren" gelangen Sie in den Bearbeitungsmodus und ändern die aufgeführten Felder.

Klicken Sie auf "Thema löschen", um Ihr Thema aus der Themenvergabe zu entfernen.

Wählen Sie "Themenstatus auf "Belegt" setzen", wenn keine weiteren Teilnehmenden das Thema wählen sollen.

Über "Themenstatus auf "Frei" setzen" öffnen Sie ein Thema erneut zur Wahl, auch wenn sich bereits Teilnehmende eingeschrieben und Sie diese akzeptiert haben.

!!! info "Wichtig"

    Die beiden letzten Schaltflächen erscheinen nur, wenn die Besitzer:in des Kurses die Themenvergabe so konfiguriert hat, dass Themenverantwortliche die Teilnehmenden manuell akzeptieren.

## Tabs "Ordner" und "Verwaltung Benutzer:innen" [:octicons-tag-16:{ title="ab Release 20.3.1 (OO-9307)" }](https://track.frentix.com/issue/OO-9307){:target="_blank"} {: #folder_user_management}

### Teilnehmende verwalten

Ist im Kurseditor die Option ["Themenverantwortliche müssen Teilnehmer:innen akzeptieren"](#accept_participants) eingeschaltet, entscheiden Sie als themenverantwortliche Person, wer Ihr Thema erhält. Bewirbt sich jemand, steht das Thema auf der Startseite der Themenvergabe auf "Teilnehmer:in prüfen".

![Markierte Spalte Themenstatus: zwei Themen mit "Teilnehmer:in prüfen", ein Thema ohne Bewerbung mit "Keine Teilnehmer:innen zu prüfen"](assets/course_element_topic_assignment_check_participants_v1_de.png){ class="shadow lightbox" title="Startseite der Themenvergabe · 2026.11.03" }

Klicken Sie auf den Titel des Themas und öffnen Sie den Tab "Verwaltung Benutzer:innen". Er ist in Gruppen gegliedert: In "Zuständig für dieses Thema" stehen die Themenverantwortlichen, in "Akzeptierte Teilnehmer:innen" die Personen, die das Thema erhalten haben. Ist die Option eingeschaltet, kommt die Gruppe "Kandidaten" mit den Bewerbungen dazu.

![Unter "Kandidaten" stehen zwei Bewerbungen, darunter die Buttons "Als Teilnehmer:in übernehmen" und "Entfernen"; die Gruppe "Akzeptierte Teilnehmer:innen" ist noch leer](assets/course_element_topic_assignment_user_management_v2_de.png){ class="shadow lightbox" title="Thema, Tab Verwaltung Benutzer:innen · 2026.12.24" }

Markieren Sie unter "Kandidaten" die Personen, denen Sie das Thema vergeben, und klicken Sie auf "Als Teilnehmer:in übernehmen". OpenOlat verschiebt sie in die Gruppe "Akzeptierte Teilnehmer:innen". Markieren Sie danach die übrigen Kandidat:innen und klicken Sie auf "Entfernen". Bei beiden Schritten wählen Sie, ob OpenOlat die Personen per E-Mail benachrichtigt.

Sie können den Vorgang wiederholen, bis alle Plätze vergeben sind. Wollen Sie die Bewerbungen vorher beenden, setzen Sie den Themenstatus im Tab "Beschreibung" mit dem Button auf "Belegt".

Sie können Personen auch selbst eintragen: In der Gruppe "Akzeptierte Teilnehmer:innen" fügen Sie mit "Teilnehmer:in hinzufügen" :o_icon_o_icon_add_member: eine Person hinzu, mit "Import" mehrere auf einmal. In der Gruppe "Zuständig für dieses Thema" ergänzen Sie mit "Benutzer:in hinzufügen" weitere Themenverantwortliche und tragen sie mit "Entfernen" wieder aus.

### Dateien herunterladen und zurückgeben

Im Tab "Ordner" finden Sie im Abschnitt "Abgabeordner" alle Dateien, die Teilnehmende abgegeben haben. Im Abschnitt "Rückgabeordner" geben Sie korrigierte Dateien zurück. Für jede teilnehmende Person steht dazu ein Unterordner bereit.

Abonnieren Sie den Abgabeordner Ihres Themas, damit OpenOlat Sie über neu eingereichte Dateien benachrichtigt und Sie nicht selbst nachsehen müssen. [:octicons-tag-16:{ title="ab Release 10.3 (OO-1404)" }](https://track.frentix.com/issue/OO-1404)

## Themen einer Themenvergabe verwalten

Der Kursbaustein "Themenvergabe" kommt innerhalb eines OpenOlat-Kurses zum Einsatz. Die Besitzer:in eines Kurses konfiguriert den Kursbaustein nach Bedarf und bestimmt die Themenverantwortlichen. Als themenverantwortliche Person bieten Sie den Teilnehmenden Themen zur Auswahl an und verwalten die Teilnehmenden Ihrer Themen. Die Teilnehmenden reichen schriftliche Arbeiten über den Abgabeordner ein, und Sie geben ihnen die korrigierten Arbeiten über den Rückgabeordner zurück.

## :o_icon_o_projectbroker_icon: Arbeiten mit der Themenvergabe

### Thema auswählen {: #select}

In der Themenvergabe stellen Themenverantwortliche Themen zur Verfügung, zum Beispiel für Semesterarbeiten, Referate, Webinare oder Projekte. Je nach Konfiguration wählen Sie ein oder mehrere Themen aus, laden Dateien hoch und sehen die Dateien, die Ihnen die Themenverantwortlichen zurückgegeben haben.

### Tabellenübersicht Themenvergabe

Als Teilnehmer:in sehen Sie in der Tabelle die ausgeschriebenen Themen und weitere Informationen, etwa die Namen der Verantwortlichen, den Einschreibe- und Abgabezeitraum oder die Anzahl der freien Plätze. Ihr gewünschtes Thema wählen Sie mit "Wählen". Je nach Konfiguration wählen Sie ein oder mehrere Themen aus.

**Themenstatus**: Steht der Themenstatus auf "Frei", tragen Sie sich für ein Thema ein, sofern Sie die maximal mögliche Anzahl Themen noch nicht gewählt haben. Das ist möglich, bis die maximale Anzahl Plätze oder das Ende der Einschreibefrist erreicht ist. Steht der Themenstatus auf "Belegt", können sich bei diesem Thema keine weiteren Teilnehmenden eintragen. Haben Sie bereits ein Thema gewählt und müssen die Themenverantwortlichen Sie noch akzeptieren, steht der Themenstatus auf "Provisorisch zugewiesen". Sobald die Themenverantwortlichen Sie akzeptieren, wechselt der Themenstatus auf "Definitiv zugewiesen". Ist die Themenvergabe ohne manuelle Akzeptanz konfiguriert, gilt Ihre Wahl sofort, und der Themenstatus steht auf "Zugewiesen".

Sobald Ihre Wahl definitiv ist, sehen Sie den Eintrag in der Tabelle und finden rechts oben den Link zur Gruppe mit dem Titel Ihres Themas (eventuell erscheint der Eintrag erst nach dem nächsten Login). Sie können ein Thema nur abwählen, wenn die Themenverantwortlichen es für dieses Thema erlauben. Müssen sie die Teilnehmenden akzeptieren, geht das nur, solange Sie noch nicht akzeptiert sind und das Thema nicht auf "Belegt" steht. Besteht eine Einschreibefrist, können Sie sich nach deren Ablauf nicht mehr austragen.

Möglicherweise sehen Sie nicht alle aufgeführten Angaben, weil die Themenverantwortlichen nicht alle Funktionen verwenden.

Klicken Sie auf ein Thema, um weitere Informationen dazu zu erhalten.

### Themendetails

**Thema**: Hier steht die Bezeichnung des Themas.

**Verantwortlich**: Hier stehen die Themenverantwortlichen. Ein Klick auf einen Namen öffnet die Visitenkarte der Person, über die Sie sie kontaktieren.

**Beschreibung**: Im Feld "Beschreibung" finden Sie, sofern angegeben, Detailinformationen zum Thema.

**Zusätzliche Felder**: Eventuell finden Sie weitere Informationen in Zusatzfeldern.

**Einschreibetermin**: Haben die Themenverantwortlichen eine Einschreibefrist festgelegt, wählen oder abwählen Sie ein Thema nur in dieser Zeitspanne. Vor und nach der Einschreibefrist können die Themenverantwortlichen Sie manuell ein- oder austragen.

**Abgabetermin**: Bis zu diesem Datum reichen Sie Dateien im Ordner der Themenvergabe ein.

**Anhang**: Im Feld "Anhang" stellen die Themenverantwortlichen eine Datei bereit.

### Einreichungsprozess

Optional verwaltet die Themenvergabe auch Einsendungen.

**Dateien in den Abgabeordner der Themenvergabe hochladen**

Klicken Sie auf den Titel des Themas. Im Tab "Ordner" finden Sie den Abgabeordner. Je nach Konfiguration ist die Abgabe termingebunden, und Sie laden Dateien nur innerhalb der Abgabefrist hoch. Genaue Informationen zu den Terminen finden Sie im Tab "Beschreibung".

**Dateien aus dem Rückgabeordner herunterladen**

Im Tab "Ordner" finden Sie im Abschnitt "Rückgabeordner" die Dateien, die Ihnen die Themenverantwortlichen zurückgegeben haben.

Sind Sie als themenverantwortliche Person eingetragen, schreiben Sie selbst Themen aus. Mehr dazu finden Sie unter [Weitere Einstellungen der Themenvergabe](#persons), zum Akzeptieren und Betreuen der Teilnehmenden unter [Tabs "Ordner" und "Verwaltung Benutzer:innen"](#folder_user_management).

## Weiterführende Informationen {: #further_information}

[Andere >](Course_Elements/Other/index.de.md)<br>
[Kurseditorwerkzeuge >](Using_additional_Course_Editor_Tools.de.md)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "Themenbörse" >](Course_Element_Topic_Broker/index.de.md)<br>
[Kursbaustein "Aufgabe" >](Course_Element_Task/index.de.md)

[Zum Seitenanfang ^](#topic_assignment)
