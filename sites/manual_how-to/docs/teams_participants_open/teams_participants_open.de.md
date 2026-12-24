# Wie starten Teilnehmende einen Online-Termin mit Microsoft Teams? {: #teams_participants_open}


??? abstract "Ziel und Inhalt dieser Anleitung"

    Mit Hilfe dieser Anleitung richten Sie einen Online-Termin mit Microsoft Teams so ein, dass eine Gruppe ihn ohne Betreuer:in selbst startet. Sie erfahren, wann sich das empfiehlt, was die Organisation dafür bereitstellt, welche Einstellungen Sie wählen und was sich für Betreuer:innen ändert, wenn eine Teilnehmer:in startet.


??? abstract "Zielgruppe"

    [x] Besitzer:innen [x] Betreuer:innen  [x] Teilnehmer:innen

    [x] Anfänger:innen [x] Fortgeschrittene  [ ] Expert:innen


??? abstract "Erwartete Vorkenntnisse"

    * Sie sind Besitzer:in oder Betreuer:in eines Kurses mit dem [Kursbaustein "Microsoft Teams" >](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md)<br>
    * Für Teilnehmende genügt [Schritt 5](#step_5)


---

## Warum Teilnehmende starten lassen? {: #why}

Eine Lerngruppe will sich am Abend online treffen, die Betreuer:in ist nicht dabei. Ohne besondere Einstellung bleibt der Button auf der Seite des Online-Termins für die Lerngruppe gesperrt, bis eine Besitzer:in oder Betreuer:in den Online-Termin startet. Für ein solches Treffen können Sie den Teilnehmenden das Starten erlauben. Dann trifft sich die Lerngruppe selbstständig.

[Zum Seitenanfang ^](#teams_participants_open)

---

## Schritt 1: Voraussetzungen klären {: #step_1}

Damit Teilnehmende einen Online-Termin starten können, müssen drei Dinge gegeben sein:

* **Microsoft Teams ist freigegeben:** Die System-Administration hat das Modul "Microsoft Teams" eingeschaltet und für den Ort freigegeben, an dem Sie den Online-Termin anlegen, zum Beispiel für den Kursbaustein.
* **Die Teilnehmenden haben ein Microsoft-Konto der Organisation:** Sie melden sich in OpenOlat über "Microsoft Azure AD" an. Die Anmeldung mit OpenOlat-Benutzername und Passwort genügt zum Starten nicht.
* **Ein Microsoft-Konto für das Eröffnen ist hinterlegt:** Die Organisation hinterlegt in der Serverkonfiguration von OpenOlat eines ihrer Microsoft-Konten. Erst damit erscheint die Einstellung, mit der Sie Teilnehmenden das Starten erlauben.

Ob das Konto hinterlegt ist, sehen Sie im Formular des Online-Termins ([Schritt 4](#step_4)): Fehlt dort die Einstellung "Teilnehmer:innen können den Termin eröffnen", fehlt das Konto.

!!! info "Kontakt"

    Fehlt eine der drei Voraussetzungen, wenden Sie sich an Ihre Organisation. Was die System-Administration einrichtet, steht unter [Modul Microsoft Teams: Voraussetzungen](../../manual_admin/administration/Teams_module.de.md#prerequisites).

[Zum Seitenanfang ^](#teams_participants_open)

---

## Schritt 2: Entscheiden, ob Teilnehmende starten dürfen {: #step_2}

Ist für den Online-Termin eine Betreuer:in vorgesehen? Die Antwort bestimmt, was Sie bei "Teilnehmer:innen können den Termin eröffnen" wählen.

!!! tip "Empfehlung: Nur eine Gruppe ohne Betreuer:in startet selbst"

    * **Eine Betreuer:in ist vorgesehen:** Wählen Sie "Nicht erlaubt". Die Betreuer:in startet selbst und meldet sich dafür über "Microsoft Azure AD" an.
    * **Keine Betreuer:in ist vorgesehen:** Wählen Sie "Erlaubt". Die Gruppe startet selbst.

| Szenario | Einstellung | Grund |
|---|---|---|
| Lerngruppe, Austausch untereinander | "Erlaubt" | Die Gruppe beginnt, ohne auf eine Betreuer:in zu warten |
| Unterricht, Sprechstunde, Prüfungsvorbereitung und jeder andere Online-Termin mit Betreuer:in | "Nicht erlaubt" | Die Betreuer:in wird Organizer und behält Breakout-Räume, Aufzeichnung und die Kontrolle in Microsoft Teams |

Wer einen Online-Termin als Erstes startet, bestimmt, wer in Microsoft Teams Organizer wird. Der Organizer hat die volle Kontrolle über den Online-Termin und kann als Einziger Breakout-Räume erstellen. Das sind getrennte Räume für Kleingruppen, OpenOlat nennt sie in der Einstellung "Gruppenräume". Das Diagramm zeigt, was sich mit der Einstellung ändert:

![Startet mit Erlaubt eine Teilnehmer:in, gibt es keine Breakout-Räume für Betreuer:innen und keine Terminaufzeichnung](assets/teams_participants_open_organizer_v1_de.svg){ class="shadow lightbox" title="Wer startet und wer Organizer wird · 2026.12.24" }

!!! warning "Breakout-Räume nur, wenn Betreuer:innen starten"

    Startet eine Teilnehmer:in, wird keine Betreuer:in Organizer. Betreuer:innen können in diesem Online-Termin dann keine Breakout-Räume erstellen, auch wenn sie später beitreten. Die Rolle Organizer lässt sich nachträglich nicht ändern.

Mit "Erlaubt" zählt, wer zuerst startet: Eine Betreuer:in wird nur Organizer, wenn sie schneller ist als alle Teilnehmenden.

[Zum Seitenanfang ^](#teams_participants_open)

---

## Schritt 3: Online-Termin anlegen {: #step_3}

Sie legen den Online-Termin im laufenden Kurs an, nicht im Kurseditor. Öffnen Sie den Kursbaustein und klicken Sie im Tab "Terminverwaltung" auf "Online-Termin hinzufügen". Es öffnet sich eine Auswahl von Varianten:<br>
`Kursbaustein "Microsoft Teams" > Terminverwaltung > Online-Termin hinzufügen`

Damit Teilnehmende starten können, wählen Sie eine dieser zwei Varianten:

* **Online-Termin hinzufügen:** für ein Treffen mit festem Datum. Füllen Sie die Felder "Name", "Beginn" und "Ende" aus.
* **Permanente Reservierung hinzufügen:** für eine Lerngruppe, die sich immer wieder trifft. Der Online-Termin hat kein Datum und steht jederzeit offen. Füllen Sie das Feld "Name" aus. Die Variante erscheint, wenn die System-Administration sie zulässt.

!!! info "Wichtig"

    Eine Besitzer:in oder Betreuer:in muss täglich oder wöchentlich wiederkehrende Online-Termine starten, auch wenn "Erlaubt" gewählt ist. Versucht es eine Teilnehmer:in, erscheint die Fehlermeldung "Organizer fehlt". Für regelmässige Treffen einer Lerngruppe legen Sie deshalb einzelne Online-Termine oder eine permanente Reservierung an.

**In einer Gruppe** öffnen Sie statt des Kursbausteins das Werkzeug "Microsoft Teams" im Menü der Gruppe. Die Schritte sind dieselben. Eine Ausnahme gilt, wenn in der Gruppe alle Mitglieder Online-Termine verwalten dürfen: Dann genügt den Mitgliedern die Anmeldung über "Microsoft Azure AD", und wer zuerst startet, wird selbst Organizer. Mehr dazu unter [Gruppenwerkzeuge](../../manual_user/groups/Using_Group_Tools.de.md).

[Zum Seitenanfang ^](#teams_participants_open)

---

## Schritt 4: Teilnehmenden das Eröffnen erlauben {: #step_4}

Trifft sich die Gruppe ohne Betreuer:in, erlauben Sie den Teilnehmenden das Starten. Im Formular des Online-Termins gehen Sie in dieser Reihenfolge vor:

1. Stellen Sie "Terminaufzeichnung" auf "Aus", falls der Schalter vorhanden ist. Bei eingeschalteter Terminaufzeichnung steht die nächste Auswahl fest auf "Nicht erlaubt".
2. Wählen Sie bei "Teilnehmer:innen können den Termin eröffnen" die Karte "Erlaubt". Das ist auch nötig, wenn Sie die Terminaufzeichnung eben erst ausgeschaltet haben: Gewählt ist dann noch "Nicht erlaubt".
3. Wählen Sie bei "Moderator:in", wer in Microsoft Teams seinen Bildschirm teilen und Inhalte verwalten darf (Rolle Presenter). Bei einem neuen Online-Termin ist mit "Erlaubt" schon "Alle" gewählt.
      * "Organisation": alle Personen mit einem Microsoft-Konto der Organisation.
      * "Alle": sämtliche Teilnehmenden.
4. Klicken Sie auf "Speichern".

![So dürfen Teilnehmende starten: Terminaufzeichnung aus, Karte Erlaubt gewählt, Moderator:in auf Alle](assets/teams_participants_open_settings_v1_de.png){ class="shadow lightbox" title="Dialog Online-Termin hinzufügen · 2026.12.24" }

Prüfen Sie die Einstellungen vor dem ersten Start. Sobald jemand den Online-Termin gestartet hat, zeigt das Formular sie nur noch an. Sollen danach andere Einstellungen gelten, legen Sie einen neuen Online-Termin an.

Geben Sie den Teilnehmenden danach den Link zu [Schritt 5](#step_5) weiter.

[Zum Seitenanfang ^](#teams_participants_open)

---

## Schritt 5: Als Teilnehmer:in starten {: #step_5}

Dieser Schritt richtet sich an Teilnehmende.

1. Melden Sie sich in OpenOlat über "Microsoft Azure AD" mit dem Microsoft-Konto Ihrer Organisation an. Sind Sie schon mit OpenOlat-Benutzername und Passwort angemeldet, melden Sie sich zuerst ab.
2. Öffnen Sie im Kurs den Kursbaustein für Microsoft Teams, im Bild heisst er "Lerngruppe online". In einer Gruppe öffnen Sie das Werkzeug "Microsoft Teams".
3. Klicken Sie beim Online-Termin auf "Auswählen".
4. Klicken Sie auf "Online-Termin starten". Microsoft Teams öffnet sich in einem neuen Tab.

![Der Button Online-Termin starten zeigt, dass Sie als Teilnehmer:in den Online-Termin selbst eröffnen können](assets/teams_participants_open_start_v1_de.png){ class="shadow lightbox" title="Seite des Online-Termins für Teilnehmende · 2026.12.24" }

**Ab wann?** Teilnehmende können ab der Zeit starten, die beim Online-Termin als Beginn steht. Besitzer:innen und Betreuer:innen können je nach Einstellung schon einige Minuten früher starten (Vorlaufzeit). Eine permanente Reservierung starten Sie jederzeit.

**Heisst der Button "Meeting beitreten" und lässt sich anklicken?** Dann hat schon jemand gestartet. Klicken Sie darauf, um dazuzukommen.

**Ist der Button gesperrt (grau) oder erscheint eine Fehlermeldung?** Diese Tabelle zeigt, woran es liegt:

| Das sehen Sie | Grund | Das hilft |
|---|---|---|
| "Meeting beitreten" gesperrt, darüber die Warnung "Sie müssen sich mit einem Microsoft Azure Konto einloggen, um neue MS Teams Meetings eröffnen zu können." | Sie sind ohne Microsoft-Konto angemeldet | Abmelden und über "Microsoft Azure AD" neu anmelden, oder warten, bis jemand anderes gestartet hat |
| "Meeting beitreten" gesperrt, ohne Warnung | Teilnehmende dürfen diesen Online-Termin nicht eröffnen | Warten, bis eine Besitzer:in oder Betreuer:in gestartet hat |
| "Online-Termin starten" gesperrt | Der Online-Termin hat noch nicht begonnen | Ab dem Beginn die Seite neu öffnen |
| Fehlermeldung "Organizer fehlt" nach dem Klick auf "Online-Termin starten" | Der Online-Termin gehört zu täglich oder wöchentlich wiederkehrenden Terminen | Warten, bis eine Besitzer:in oder Betreuer:in gestartet hat |

[Zum Seitenanfang ^](#teams_participants_open)

---

## Schritt 6: Rollen im Online-Termin kennen {: #step_6}

Hat eine Teilnehmer:in gestartet, sind die Rollen in Microsoft Teams so verteilt:

* **Organizer** ist keine Betreuer:in. Betreuer:innen können in diesem Online-Termin deshalb keine Breakout-Räume erstellen.
* **Presenter** sind die Personen gemäss der Einstellung "Moderator:in". Sie teilen ihren Bildschirm und verwalten Inhalte.
* **Betreuer:innen** treten jederzeit über "Meeting beitreten" bei.

Brauchen Sie als Betreuer:in doch Breakout-Räume, legen Sie einen neuen Online-Termin mit "Nicht erlaubt" an und starten ihn selbst. Mehr zu den Rollen steht unter [Rollen in MS Teams](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md#teams_roles).

[Zum Seitenanfang ^](#teams_participants_open)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Microsoft Teams" >](../../manual_user/learningresources/Course_Element_Microsoft_Teams.de.md)<br>
[Modul Microsoft Teams >](../../manual_admin/administration/Teams_module.de.md)<br>
[Gruppenwerkzeuge >](../../manual_user/groups/Using_Group_Tools.de.md)

**Weiterführend**<br>
[Virtuelle Klassenzimmer >](../../manual_user/basic_concepts/Virtual_classrooms.de.md)<br>
[Wie richte ich zweckmässig Gruppen ein? >](../purpose_of_groups/purpose_of_groups.de.md)

[Zum Seitenanfang ^](#teams_participants_open)
