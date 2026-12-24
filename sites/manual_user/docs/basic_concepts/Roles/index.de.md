# Rollen und Rechte: Welche Rollen gibt es? {: #roles} 

Welche Bereiche und Funktionen eine Person in OpenOlat nutzt, bestimmen ihre Rollen. Wer weiss, was jede Rolle erlaubt, gibt jeder Person genau die Rechte, die sie für ihre Arbeit braucht. Jede Rolle gilt in einem bestimmten Bereich:

![Vier Bereiche, in denen Rollen gelten: Organisation, Kurs mit Gruppe, Course Planner und Beziehungen, je mit dem Ort, an dem die Rolle vergeben wird](../assets/roles_areas_overview_v1_de.svg){ class="shadow lightbox" title="Rollen nach Bereich" }

Im Course Planner gelten zusätzlich die Rollen Produktbesitzer:in (vergeben beim Produkt), Elementbesitzer:in und Klassenlehrer:in (beide vergeben beim Element). Ihre Rechte beschreibt die Seite [Course Planner: Übersicht](../../area_modules/Course_Planner/index.de.md#roles_rights).

## Organisationsrollen {: #org} 

Organisationsrollen geben einer Person Rechte, die in ihrer ganzen Organisation gelten, etwa zum Erstellen von Kursen oder zum Verwalten von Konten. Drei davon sind Systemrollen und gelten für das gesamte System: Poolverwalter:in, Gruppenverwalter:in und Systemadministrator:in. Alle Organisationsrollen vergeben Sie in der Benutzerverwaltung:<br>
`Benutzerverwaltung > "Name der Person" > Rollen`<br>
Dort kreuzen Sie die Rollen im Feld "Rollen in "Name der Organisation"" an.

![Das Feld Rollen in einer Organisation mit aufgeklappter Auswahlliste, in der Sie Rollen wie Autor:in oder Kursplaner:in ankreuzen](../assets/roles_rights_system_roles_v4_de.png){ class="shadow lightbox" title="Tab Rollen in der Benutzerverwaltung · 2026.12.22" }

OpenOlat ordnet die Rollen in der Benutzerverwaltung nach Aufgabe: Inhalte, Personen, einzelne Verwaltungsbereiche, Benutzerverwaltung, Administration. Die Grafik fasst sie zur Übersicht in diese fünf Gruppen, OpenOlat zeigt sie als eine durchgehende Liste. Hat ein Konto in der Organisation schon eigene Rollen, stehen diese im Tab "Rollen" zuoberst. Die gestrichelten Rollen in der Grafik gehören zu einem Modul. Die [Kontosuche](../../../manual_admin/usermanagement/Search_Users.de.md#organizational-roles) zeigt sie, sobald das Modul eingeschaltet ist, der Tab "Rollen" zeigt sie immer. [:octicons-tag-16:{ title="ab Release 21.2 (OO-8266)" }](https://track.frentix.com/issue/OO-8266)

![Sechzehn Organisationsrollen in fünf Gruppen, von Inhalte über Personen bis Administration](../assets/roles_organisation_roles_order_v1_de.svg){ class="shadow lightbox" title="Reihenfolge der Organisationsrollen · 2026.12.22" }

Welche Bereiche der Hauptnavigation eine Rolle öffnet, zeigt die Seite [Rollen und ihre Arbeitsbereiche](../Roles_Home_Areas.de.md). Das erlaubt jede Rolle:

* **Autor:in**: Autor:innen erstellen Kurse und weitere Lernressourcen wie Tests, Videos und Portfoliovorlagen. Dafür öffnen sie den Autorenbereich in der Hauptnavigation. Dort finden sie alle Kurse und Lernressourcen, auf die sie Zugriff haben. Die Rolle erhalten häufig Lehrende oder E-Learning-Verantwortliche.
* **Lernressourcenverwalter:in**: Lernressourcenverwalter:innen verwalten die Kurse und Lernressourcen ihrer Organisation, auch ohne dort als Besitzer:in eingetragen zu sein. Sie haben automatisch Besitzerrechte (Vollzugriff) für alle Kurse und Lernressourcen, die der eigenen Organisation angehören (siehe [Administrative Freigabe](../../learningresources/Access_configuration.de.md#administrative-release)). Im Status "Beendet" oder "Gelöscht" haben sie nur Lesezugriff. Im Autorenbereich finden sie diese Kurse und Lernressourcen und können sie kopieren und exportieren.
* **Poolverwalter:in**: Poolverwalter:innen verwalten den [Fragenpool](../../area_modules/Question_Bank/index.de.md). Im Fragenpool öffnen sie den Bereich "Administration". Die Rolle ist eine Systemrolle und gilt für das gesamte System.
* **Linienvorgesetzte:r**: Linienvorgesetzte verfolgen [im Coaching](../../area_modules/Coaching_People/Line_Managers.de.md#linemanager_educationmanager) den Lernfortschritt der Personen ihrer Organisation: `Coaching > Personen`. Was sie dort sehen und tun dürfen, zum Beispiel ausstehende Kursbuchungen akzeptieren oder eine Person in eine Durchführung einbuchen, legen Systemadministrator:innen je Organisation in der System-Administration mit [Rechten](../../../manual_admin/administration/Modules_Organisations.de.md#edit_linemanager) fest. Zusätzlich kann OpenOlat sie automatisch benachrichtigen, wenn eine Person ihrer Organisation ein Zertifikat erhält.
* **Ausbildungsverantwortliche:r**: Ausbildungsverantwortliche haben Rechte für ihre Organisation und alle Organisationen darunter. Sie haben Rechte [im Coaching](../../area_modules/Coaching_People/Line_Managers.de.md#linemanager_educationmanager), auch wenn sie dort nicht als Betreuer:in eingetragen sind, und übernehmen administrative Aufgaben, zum Beispiel Buchungsaufträge kontrollieren oder Konten sperren.
* **Kursplaner:in**: Kursplaner:innen arbeiten im [Course Planner](../../area_modules/Course_Planner/index.de.md). Sind Kursplaner:innen einer Organisation zugeordnet, haben sie nur Zugang zum Course Planner dieser Organisation.
* **Projektverwalter:in**: Projektverwalter:innen verwalten alle Projekte ihrer Organisation. Im Menüpunkt "Projekte" öffnen sie zusätzlich das Segment "Administration" und erreichen dort diese Projekte mit Mitgliederverwaltung und Konfiguration.
* **Absenzenverwalter:in**: Absenzenverwalter:innen verwalten die Absenzen ihrer Organisation. Dafür öffnen sie in der Hauptnavigation den Menüpunkt "Absenzenverwaltung".
* **Qualitätsverwalter:in**: Qualitätsverwalter:innen steuern das Qualitätsmanagement. Im Menüpunkt "Qualitätsmanagement" verwalten sie sämtliche Einstellungen und Objekte wie Fragebögen, Datenerhebungsgeneratoren und das Analysewerkzeug.
* **Selectusverwalter:in**: Selectusverwalter:innen verwalten die Berufungsverfahren ihrer Organisation. Im Menüpunkt "Selectus" legen sie Ausschreibungen an, bearbeiten, kopieren und archivieren sie und stellen die Kommissionen zusammen. Die Rolle wirkt nur, wenn das Modul "Selectus" eingeschaltet ist.
* **Benutzerverwalter:in**: Benutzerverwalter:innen verwalten die Konten ihrer Organisation in der [Benutzerverwaltung](../../../manual_admin/usermanagement/index.de.md), die sie als Menüpunkt in der Hauptnavigation öffnen. Sie erstellen Konten, bearbeiten sie und setzen sie inaktiv. Sie vergeben die Rollen Benutzer:in und Autor:in.
* **Rollenverwalter:in**: Rollenverwalter:innen verwalten die Rollen der Personen ihrer Organisation. Sie öffnen die Benutzerverwaltung über einen eigenen Menüpunkt in der Hauptnavigation und sehen dort alle Konten der eigenen Organisationen. Ausser den Rollen Principal, Administrator:in und Systemadministrator:in vergeben, ändern und entfernen sie alle Rollen.
* **Gruppenverwalter:in**: Gruppenverwalter:innen verwalten alle Gruppen. Im Menüpunkt "Gruppen" öffnen sie zusätzlich das Segment ["Gruppenverwaltung"](../../area_modules/Group_Management.de.md). Die Rolle ist eine Systemrolle und gilt für das gesamte System.
* **Principal**: Principals sehen viele Bereiche des Systems, aber nur lesend.
* **Administrator:in**: Administrator:innen haben in ihrer Organisation die Rechte aller administrativen Rollen, etwa von Benutzerverwalter:in, Lernressourcenverwalter:in und Kursplaner:in, und öffnen deren Bereiche wie Benutzerverwaltung, Katalogverwaltung und Course Planner. Ihr Zugriff gilt für die Organisation, in der sie die Rolle haben, und für deren Unterorganisationen. Für die System-Administration brauchen sie zusätzlich die Rolle Systemadministrator:in. Administrator:innen können Benutzer:innen löschen und zudem weiteren Personen das Recht für die Katalogverwaltung einräumen.
* **Systemadministrator:in**: Systemadministrator:innen konfigurieren und überwachen das System technisch. Dafür haben sie Zugriff auf die System-Administration. Die Rolle ist eine Systemrolle und gilt für das gesamte System.

!!! note "Hinweis"

    Meist genügt eine Kombination aus Benutzer:in, Autor:in und Administrator:in oder Systemadministrator:in. Weitere Rollen kommen hinzu, wenn die Organisation entsprechend gegliedert ist oder bestimmte Werkzeuge wie den [Course Planner](../../area_modules/Course_Planner/index.de.md) nutzt.

    Bei Fragen zur Rollenvergabe wenden Sie sich an den Support Ihrer OpenOlat-Instanz.


### Auf eine Organisation begrenzen [:octicons-tag-16:{ title="ab Release 13.0 (OO-3302)" }](https://track.frentix.com/issue/OO-3302) {: #orgunit} 

Gliedert sich Ihre Instanz in mehrere Organisationen, erhält eine Person in jeder Organisation die Rollen, die sie dort braucht. Voraussetzung ist, dass das Modul "Organisationen" eingeschaltet ist.

Eine Person kann Mitglied mehrerer Organisationen sein und in jeder andere Rollen haben.

Auf eine Organisation begrenzen lassen sich diese Rollen:

* Benutzer:innen
* Autor:innen
* Lernressourcenverwalter:innen
* Linienvorgesetzte
* Ausbildungsverantwortliche
* Kursplaner:innen
* Projektverwalter:innen
* Absenzenverwalter:innen
* Qualitätsverwalter:innen
* Selectusverwalter:innen
* Benutzerverwalter:innen
* Rollenverwalter:innen
* Principals
* Administrator:innen

Systemadministrator:innen, Gruppenverwalter:innen und Poolverwalter:innen sind Systemrollen. Sie gelten für das gesamte System, auch wenn sie in einer untergeordneten Organisation vergeben werden.

Wie Sie Rollen je Organisation vergeben, beschreibt die Seite [Rollenzuweisung organisationsspezifischer Rollen](../Assign_Roles.de.md#role_assignment_orgunit).

!!! info "Ohne Modul Organisationen"

    Ist das Modul "Organisationen" ausgeschaltet, gehören alle Personen automatisch zur einzigen Organisation der Instanz, und alle Rollen gelten für diese Organisation.

[Zum Seitenanfang ^](#roles)


---

## Kursrollen {: #course} 

Wer in einem Kurs lehrt, betreut oder lernt, erhält dort mindestens eine von drei Kursrollen: Besitzer:in, Betreuer:in oder Teilnehmer:in. Sie vergeben die Kursrollen unter:<br>
`Kurs > Administration > Mitgliederverwaltung`<br>
Neue Mitglieder tragen Sie dort mit "Mitglied hinzufügen" ein.

Welche Kursrolle eine Person erhalten kann, hängt von ihrem Konto ab. Die Mitgliederverwaltung zeigt das Konto im Filter "Kontotyp":

* **Besitzer:in**: nur registrierte Benutzer:innen, also Personen mit einem regulären Konto in einer Organisation.
* **Betreuer:in** und **Teilnehmer:in**: registrierte Benutzer:innen und externe Benutzer:innen. Externe Benutzer:innen laden Sie in der Mitgliederverwaltung mit "Externe Mitglieder einladen" ein (siehe [Mitgliederverwaltung](../../learningresources/Members_management.de.md)). Ihr Konto entsteht mit der Einladung. Einladungen in Kurse erlauben Systemadministrator:innen in der System-Administration unter `Administration > Login > Anonyme und externe Benutzer:innen > Segment "Externe Benutzer:innen"`. Dann laden Administrator:innen und Lernressourcenverwalter:innen in den Kursen ihrer Organisation ein. Kursbesitzer:innen mit der Rolle Autor:in laden ein, wenn Systemadministrator:innen das für alle Kurse festlegen. Sonst schaltet eine Administrator:in oder Lernressourcenverwalter:in es im einzelnen Kurs frei. Mehr dazu: [Besitzer:in mit Autorenrecht kann einladen (Administrationshandbuch)](../../../manual_admin/administration/Guest_and_invitation.de.md#course_owner_invite). Die Option "Einladung externer Benutzer:innen für Kursbesitzer:innen mit Autorenrecht aktivieren" steht unter:<br>
`Kurs > Administration > Einstellungen > Tab "Optionen"`

Ohne Mitgliedschaft öffnen zwei Gruppen einen Kurs wie Teilnehmer:innen: [Gäste](../guest_access.de.md) ohne OpenOlat-Konto, wenn ein herkömmlicher Kurs (Kursdesign "Klassisch") einen Gastzugang anbietet, und angemeldete Personen, wenn der Kurs ein "Angebot ohne Buchung" hat (siehe [Zugangskonfiguration / Freigabe](../../learningresources/Access_configuration.de.md#offer)).

![Welche Kontotypen welche Kursrolle erhalten, dazu Gäste und Angebot ohne Buchung als Zugang ohne Mitgliedschaft](../assets/roles_rights_course_members_v2_de.svg){ class="shadow lightbox" title="Kursmitglieder nach Rolle" }

Die Rollen einer Person, die schon Mitglied ist, ändern Sie in der Mitgliederverwaltung über "Mitglied bearbeiten" im Menü ihrer Zeile.

![Im Dialog Mitglied bearbeiten kreuzen Sie die Kursrollen Besitzer:in, Betreuer:in und Teilnehmer:in an und darunter die Rolle in jeder Gruppe des Kurses](../assets/roles_course_member_edit_v1_de.png){ class="shadow lightbox" title="Dialog Mitglied bearbeiten in der Mitgliederverwaltung · 2026.10.21" }


### Besitzer:in {: #owner}

Besitzer:innen haben alle Rechte im Kurs. Sie bearbeiten den Kurs, verwalten die Mitglieder und können den Kurs löschen.

:octicons-device-camera-video-24: **Video-Einführung**: [Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>){:target="_blank"}


### Betreuer:in {: #coach}

Betreuer:innen begleiten und bewerten die Teilnehmenden, den Kurs selbst gestalten sie nicht. Sie haben Zugriff auf das [Bewertungswerkzeug](../../learningresources/Assessment_tool_overview/index.de.md) des Kurses und auf "Teststatistiken" und "Fragebogen Statistiken". Den Kurs bearbeiten sie nicht im Kurseditor, und sie können ihn nicht löschen. Im Bewertungswerkzeug sehen sie die Teilnehmer:innen, die direkt im Kurs eingetragen sind. Teilnehmer:innen einer Gruppe oder einer Durchführung sehen sie nur, wenn sie auch dort Betreuer:in sind.

Brauchen Betreuer:innen weitere Rechte, haben Besitzer:innen zwei Wege:

* **Für den ganzen Kurs** geben sie Werkzeuge frei unter:<br>
`Kurs > Administration > Mitgliederverwaltung > Rechte`
* **Für einen einzelnen Kursbaustein** schalten sie Rechte in dessen Konfiguration ein, meist im Block "Berechtigungen":<br>
`Kurs > Administration > Kurseditor > "Kursbaustein"`

Was hier für Betreuer:innen steht, gilt auch für Gruppenbetreuer:innen einer Gruppe, die dem Kurs zugeordnet ist, und für Betreuer:innen einer Durchführung im Course Planner. Gruppenbetreuer:innen sehen dabei nur die Teilnehmenden ihrer Gruppe. Den Kurs sehen Betreuer:innen ab dem Status "Freigabe Betreuer:innen" (siehe [Rechte der Kursrollen](../Authorisation_Concept.de.md)).

!!! warning "Zugriff Bewertungswerkzeug"

    Soll eine Person das Bewertungswerkzeug nicht öffnen, geben Sie ihr weder im Kurs noch in einer Gruppe oder Durchführung die Rolle Betreuer:in.


### Mehr Rechte in Kursbausteinen {: #coach_rights}

In den folgenden Kursbausteinen dürfen Betreuer:innen mehr als Teilnehmende. Die Spalte "Standard" zeigt, wie das Recht eingestellt ist:

* **ein**: Das Recht gilt immer.
* **ein, abschaltbar**: Das Recht ist eingeschaltet. Besitzer:innen schalten es im Block "Berechtigungen" des Kursbausteins aus.
* **nach Freigabe**: Das Recht gilt erst, wenn Besitzer:innen es in der Konfiguration des Kursbausteins einschalten.

Besitzer:innen stellen diese Rechte im Kurseditor ein:<br>
`Kurs > Administration > Kurseditor > "Ihr Kursbaustein"`<br>
Die Einzelheiten beschreibt die Seite des Kursbausteins.

| Kursbaustein | Was Betreuer:innen mehr dürfen | Standard |
|---|---|---|
| [Adobe Connect](../../learningresources/Course_Element_Adobe_Connect.de.md) | Meetings moderieren | ein |
| [Aufgabe](../../learningresources/Course_Element_Task/index.de.md) | Abgaben korrigieren und bewerten, Fristen verlängern, Dokumente herunterladen | ein |
| [Auswahl](../../learningresources/Course_Element_Selection.de.md) | Auswahl der betreuten Teilnehmenden einsehen | ein |
| [Bewertung](../../learningresources/Course_Element_Assessment.de.md) | Betreute Teilnehmende bewerten | ein |
| [BigBlueButton](../../learningresources/bigbluebutton/index.de.md) | Meetings verwalten und moderieren | ein |
| [Blog](../../learningresources/Course_Element_Blog.de.md) | Recht "Moderator": alle Beiträge bearbeiten und löschen | ein, abschaltbar |
| [Checkliste](../../learningresources/Course_Element_Checklist.de.md) | Checklisten der betreuten Teilnehmenden einsehen und bewerten | ein |
| [Dateidiskussion](../../learningresources/Course_Element_File_Dialog.de.md) | Recht "Moderator": Beiträge anderer bearbeiten und löschen | ein, abschaltbar |
| [Dokument](../../learningresources/Course_Element_Document.de.md) | Recht "Bearbeiten": Dokument bearbeiten | nach Freigabe |
| [Formular](../../learningresources/Course_Element_Form.de.md) | Daten exportieren, einzelne Teilnahmen zurücksetzen und wieder öffnen | ein |
| [Forum](../../learningresources/Course_Element_Forum.de.md) | Recht "Moderator": Beiträge anderer bearbeiten und löschen, nach Person filtern | ein, abschaltbar |
| [GoToMeeting](../../learningresources/Course_Element_GoToMeeting.de.md) | Meetings moderieren | ein |
| [Gruppenaufgabe](../../learningresources/Course_Element_Grouptask.de.md) | Wie bei "Aufgabe", nur als Betreuer:in einer Gruppe, die dem Kursbaustein zugewiesen ist | ein |
| [HTML-Seite](../../learningresources/Course_Element_HTML_Page.de.md) | Seite bearbeiten mit "Betreuer:innen erlauben Seite zu editieren" | nach Freigabe |
| [Kalender](../../learningresources/Course_Element_Calendar.de.md) | Recht "Termine bearbeiten" | ein, abschaltbar |
| [Liste der Teilnehmer:innen](../../learningresources/Course_Element_Participant_List.de.md) | E-Mail an alle senden, Liste herunterladen und drucken | ein |
| [LTI-Seite](../../learningresources/Course_Element_LTI_Page.de.md) | Start mit der LTI-Rolle aus der Einstellung "Betreuer:innen"; bewerten, wenn der Kursbaustein bewertbar ist | ein |
| [Microsoft Teams](../../learningresources/Course_Element_Microsoft_Teams.de.md) | Meetings verwalten und moderieren | ein |
| [Mitteilungen](../../learningresources/Course_Element_Notifications.de.md) | Rechte "Mitteilung verfassen" und "Mitteilungen verwalten" | ein, abschaltbar |
| [OpenMeetings](../../learningresources/Course_Element_OpenMeetings.de.md) | Meetings moderieren | ein |
| [Ordner](../../learningresources/Course_Element_Folder.de.md) | Recht "Vollzugriff": hochladen, Ordner anlegen, löschen | ein, abschaltbar |
| [Podcast](../../learningresources/Course_Element_Podcast.de.md) | Recht "Moderator": alle Beiträge bearbeiten und löschen | ein, abschaltbar |
| [Portfolioaufgabe](../../learningresources/Course_Element_Portfolio_Task.de.md) | Vorschau; bewerten, wenn der Kursbaustein bewertbar ist | ein |
| [SCORM 1.2](../../learningresources/Course_Element_SCORM_Learning_Content.de.md) | Inhalt als Vorschau starten; bewerten, wenn der Kursbaustein bewertbar ist | ein |
| [Seite](../../learningresources/Course_Element_Page.de.md) | Recht "Seite editieren" | nach Freigabe |
| [Struktur](../../learningresources/Course_Element_Structure.de.md) | Zeigt der Kursbaustein eine Seite an: Seite bearbeiten mit "Betreuer:innen erlauben Seite zu editieren" | nach Freigabe |
| [Teilnehmer:innen Ordner](../../learningresources/Course_Element_Participant_Folder.de.md) | Abgabe- und Rückgabeordner der betreuten Teilnehmenden | ein |
| [Terminplanung](../../learningresources/Course_Element_Appointment_Scheduling.de.md) | Rechte "Anlass bearbeiten" und "Termine bearbeiten" für Anlässe, bei denen sie als Organisator:in eingetragen sind | ein, abschaltbar |
| [Test](../../learningresources/Course_Element_Test/index.de.md) | Korrigieren, Test einziehen, annullieren | ein |
| [Themenbörse](../../learningresources/Course_Element_Topic_Broker/Topic_Broker_Coaching.de.md) | Teilnehmer:innen, Themen und Aktivitätslog einsehen; mit den Rechten "Thema bearbeiten" und "Teilnehmer:innen bearbeiten" auch bearbeiten | ein; Bearbeiten nach Freigabe |
| [Übung](../../learningresources/Course_Element_Practice.de.md) | Ergebnisse der betreuten Teilnehmenden einsehen | ein |
| [Umfrage](../../learningresources/Course_Element_Survey.de.md) | Recht "Resultate sichtbar für": Resultate einsehen | ein, abschaltbar |
| [Video-Livestream](../../learningresources/Course_Element_Video_Livestream.de.md) | Segment "Statistik" einsehen; mit "Betreuer:in darf Termine bearbeiten" auch Termine bearbeiten | ein; Bearbeiten nach Freigabe |
| [Videoaufgabe](../../learningresources/Course_Element_Video_Task.de.md) | Alle Versuche abspielen und bewerten | ein |

In den übrigen Kursbausteinen haben Betreuer:innen standardmässig dieselben Rechte wie Teilnehmende. Eine Ausnahme ist der veraltete Kursbaustein "Terminvergabe", der sich nicht mehr hinzufügen lässt: In bestehenden Kursen verwalten Betreuer:innen dort die Termine und die Teilnehmer:innen. Die Kursbausteine "Opencast", "JupyterHub" und "Zoom" übergeben die Rolle an das eingebundene System, und dieses legt fest, was sie dort bewirkt.


### Kurswerkzeuge {: #course_tools}

Welche Werkzeuge des Kurses Betreuer:innen öffnen, hängt davon ab, ob Besitzer:innen ihnen zusätzliche Rechte geben.

**Standardmässig verfügbar**<br>
Im Menü "Administration" des Kurses:

* "Bewertungswerkzeug": die betreuten Teilnehmenden bewerten. Daten zurücksetzen und löschen können Betreuer:innen dort nicht, und eine Prüfung mit manuellem Start sehen sie dort, starten sie aber nicht (siehe unten).
* "To-dos"
* "Teststatistiken" und "Fragebogen Statistiken", wenn der Kurs einen Test oder eine Umfrage enthält: Resultate der betreuten Teilnehmenden
* "Unterlagen Betreuer:innen", wenn die Funktion im Kurs eingeschaltet ist
* "Badges", wenn der Kurs die manuelle Vergabe von Badges für Betreuer:innen erlaubt
* "Datenerhebungsvorschau", wenn das Qualitätsmanagement die Vorschau anbietet

In der Toolbar des Kurses:

* "Termine": Termine einsehen. Absenzen erfassen Betreuer:innen nur bei Terminen, bei denen sie als Dozent:in eingetragen sind.
* "Lernpfad" in Lernpfadkursen: Lernpfade der Teilnehmenden
* "Dokumente": lesen und schreiben, Teilnehmende nur lesen
* "Forum" und "Blog": moderieren
* "Mitteilungen": Mitteilungen verfassen
* "E-Mail": Empfänger:innen frei wählen, auch Teilnehmende
* "BigBlueButton" und "Teams": Meetings verwalten und moderieren

**Zuschaltbar**<br>
Unter `Kurs > Administration > Mitgliederverwaltung > Rechte` geben Besitzer:innen den Betreuer:innen weitere Werkzeuge frei: Gruppen-Verwaltung, Mitglieder-Verwaltung, Kurseditor, Datenarchivierung, Bewertungs-Werkzeug, Glossar-Werkzeug, Statistiken, Prüfungsmodus und Kurs Datenbank. Was jedes Recht freigibt, beschreibt der Abschnitt [Vergabe zusätzlicher Rechte](../../learningresources/Members_management.de.md#additional_rights).

**Kein Zugriff**<br>
Ohne zusätzliche Rechte öffnen Betreuer:innen nicht:

* "Einstellungen" mit allen Tabs, von "Metadaten" bis "Optionen"
* "Mitgliederverwaltung", "Kurseditor", "Dateien", "Lernbereich", "Erinnerung", "Prüfungsverwaltung", "Archivierung & Reports", "Kursstatistiken" und "Kurs DB"
* "Termine und Absenzen" und "Angebotsarten"
* den Status des Kurses und die Aktionen "Kopieren", "Als Lernpfad duplizieren" und "Löschen"
* "Inhalt exportieren". Ausnahme: Hat die Person in der Organisation des Kurses zusätzlich die Rolle Autor:in und erlaubt der Kurs das Herunterladen, sieht sie diese Aktion.

Eine Prüfung mit manuellem Start starten und beenden Betreuer:innen ohne zusätzliches Recht nicht. Den Button "Prüfung starten" sehen sie im Bewertungswerkzeug erst mit dem Recht "Bewertungs-Werkzeug", in der Prüfungsverwaltung mit dem Recht "Prüfungsmodus". Ohne Recht sehen ihn nur Betreuer:innen, die beim Termin der Prüfung als Dozent:in eingetragen sind. Mehr dazu im Abschnitt [Wer eine Prüfung manuell starten und beenden kann](../../learningresources/Assessment_mode.de.md#start_stop_rights).


### Teilnehmer:in {: #participant}

Teilnehmer:innen öffnen den Kurs und bearbeiten die Kursbausteine und Inhalte, die ihnen je nach Konfiguration offenstehen. Weitere Rechte im Kurs haben sie nicht. Ohne Mitgliedschaft öffnen auch Gäste und Personen mit einem "Angebot ohne Buchung" den Kurs wie Teilnehmer:innen (siehe [Kursrollen](#course)).


### Rolle wechseln [:octicons-tag-16:{ title="ab Release 15.0 (OO-4285)" }](https://track.frentix.com/issue/OO-4285) {: #role_switch}

Eine Person kann mehrere Kursrollen haben, zum Beispiel Besitzer:in und Betreuer:in. Im Menü "Rolle" in der Toolbar des Kurses wechselt sie unter "Rollen" zu einer anderen ihrer Rollen und sieht den Kurs so, wie diese Rolle ihn sieht. Besitzer:innen, Betreuer:innen und CPL Klassenlehrer:innen, die nicht zugleich Teilnehmer:in sind, wählen unter "Wechseln zu" die "Teilnehmer:innenansicht".

![Das Menü Rolle zeigt unter Rollen die weiteren Rollen der Person und unter Wechseln zu die Teilnehmer:innenansicht](../assets/roles_course_role_switch_v1_de.png){ class="shadow lightbox" title="Menü Rolle in der Toolbar des Kurses · 2026.10.21" }


[Zum Seitenanfang ^](#roles)

---

## Gruppenrollen {: #groups} 

Arbeitet ein Kurs mit Gruppen, tragen Sie die Mitglieder einer Gruppe als Gruppenbetreuer:innen oder Gruppenteilnehmer:innen ein.

* **Gruppenbetreuer:in**:<br>
Gruppenbetreuer:innen haben im Kurs die Rechte der Rolle [Betreuer:in](#coach). Im Bewertungswerkzeug, in "Teststatistiken" und in "Fragebogen Statistiken" sehen sie nur die Teilnehmer:innen ihrer eigenen Gruppe.

* **Gruppenteilnehmer:in**:<br>
Gruppenteilnehmer:innen haben im Kurs dieselben Rechte wie [Teilnehmer:innen](#participant).

!!! info "Kurs-/Gruppenrollen"

    Kurs- und Gruppenrechte hängen nicht von den Organisationsrollen ab, die eine Person in der Benutzerverwaltung erhalten hat. Auch Personen ohne weitere Rolle können Kursbesitzer:in, Kursbetreuer:in oder Gruppenbetreuer:in sein.

!!! note "Hinweis"

    Gruppenteilnehmer:innen und Gruppenbetreuer:innen sind Rollen innerhalb einer bestimmten Gruppe. Die Rolle Gruppenverwalter:in ist dagegen eine Systemrolle: Wer sie hat, verwaltet die Gruppen des gesamten Systems.

[Zum Seitenanfang ^](#roles)

---

## Zusätzliche Rechte {: #rights}

Brauchen Mitglieder mehr Rechte, als ihre Rolle mitbringt, vergeben Sie zusätzliche Rechte unter:<br>
`Kurs > Administration > Mitgliederverwaltung > Rechte`<br>
Die Rechte lassen sich an Kursbetreuer:innen und Kursteilnehmer:innen vergeben, je Gruppe auch an Gruppenbetreuer:innen und Gruppenteilnehmer:innen.

Den Bereich "Rechte" sehen Personen mit Besitzerrechten am Kurs, also Besitzer:innen, Lernressourcenverwalter:innen und Administrator:innen, dazu Principals und Kursplaner:innen. Gehört der Kurs zu einer Durchführung im Course Planner, sehen ihn auch Produktbesitzer:innen, Elementbesitzer:innen und Klassenlehrer:innen. Betreuer:innen sehen ihn nicht, auch nicht mit dem Recht "Mitglieder-Verwaltung".

![Die neun Rechte von Gruppen-Verwaltung bis Kurs Datenbank, die Sie je Kursrolle und je Rolle in einer Gruppe ankreuzen](../assets/roles_membermanagement_rights_v2_de.png){ class="shadow lightbox" title="Bereich Rechte der Mitgliederverwaltung · 2026.10.21" }

#### Gruppen-Verwaltung {: #group_management}

Mit diesem Recht verwalten Mitglieder die Gruppen des Kurses unter `Kurs > Administration > Mitgliederverwaltung > Gruppen`. Sie ändern und entfernen Gruppen, die bereits zum Kurs gehören, fügen weitere Gruppen hinzu, auf die sie Zugriff haben, oder erstellen neue Gruppen.<br>
[Mehr zu Gruppen >](../../groups/index.de.md)<br>
[Mehr zur Gruppenadministration >](../../groups/Group_Administration/index.de.md)


#### Mitglieder-Verwaltung {: #members_management}

Mit diesem Recht öffnen Mitglieder die Mitgliederverwaltung im Menü "Administration" des Kurses, mit denselben Optionen wie Kursbesitzer:innen, ausser den Bereichen "Rechte" und "Course Planner". Beim Hinzufügen neuer Mitglieder sehen die Mitglieder mit diesem Recht alle registrierten Benutzer:innen.<br>
Das Recht "Mitglieder-Verwaltung" schliesst die Gruppen-Verwaltung ein, auch wenn das Recht "Gruppen-Verwaltung" nicht gesetzt ist.<br>
[Mehr zur Mitgliederverwaltung >](../../learningresources/Members_management.de.md)

!!! warning "Zugriff Mitgliederverwaltung"

    Personen mit dem Recht "Mitglieder-Verwaltung" können sich selbst weitere Rechte geben, andere Mitglieder aus dem Kurs entfernen und deren Rechte einschränken, auch die Rechte der Person, die den Kurs erstellt hat, und der übrigen Besitzer:innen. Mehr dazu auf der Seite [Mitgliederverwaltung](../../learningresources/Members_management.de.md).


#### Kurseditor {: #course_editor}

Mit diesem Recht öffnen Mitglieder den Kurseditor im Menü "Administration" des Kurses. Kursmitglieder wie Betreuer:innen bearbeiten damit den Kurs und konfigurieren oder ergänzen Kursbausteine. Neue Kurse oder Lernressourcen erstellen sie damit nicht. Im selben Menü öffnen sie zusätzlich "Einstellungen", "Dateien", "Lernbereich", "Prüfungsverwaltung", "Erinnerung" und "Termine und Absenzen", die drei letzten nur, wenn die zugehörige Funktion eingeschaltet ist.<br>
Ein Kurs, den eine Person über dieses Recht bearbeitet, ohne Besitzer:in zu sein, erscheint nicht in ihrem Autorenbereich, auch wenn sie sonst Autorenrechte hat. Sie öffnet den Kurs stattdessen in der Hauptnavigation unter "Kurse" und findet den Kurseditor im Menü "Administration". Betreuer:innen und Teilnehmer:innen sehen den Kurs auch in diesem Fall erst, wenn die Besitzer:innen ihn veröffentlicht haben.<br>
[Mehr zum Kurseditor >](../../learningresources/Course_Editor/index.de.md)


#### Datenarchivierung {: #archive_tool}

Mit diesem Recht öffnen Mitglieder "Archivierung & Reports" im Menü "Administration" des Kurses, mit denselben Optionen wie Kursbesitzer:innen.<br>
[Mehr zur Archivierung & Reports >](../../learningresources/Course_Archiving/index.de.md)


#### Bewertungs-Werkzeug {: #assessment_tool}

Das Bewertungswerkzeug gehört zur Grundausstattung aller Betreuer:innen. Mit diesem Recht öffnen es auch weitere Mitglieder im Menü "Administration" des Kurses. Wer das Recht hat, sieht dort alle Teilnehmer:innen des Kurses und kann Daten zurücksetzen und löschen, auch als Betreuer:in. Eine Prüfung mit manuellem Start startet und beendet die Person mit diesem Recht ebenfalls im Bewertungswerkzeug.<br>
[Mehr zum Bewertungswerkzeug >](../../learningresources/Assessment_tool_overview/index.de.md)


#### Glossar-Werkzeug {: #glossary_tool}

Mit diesem Recht fügen Mitglieder über das Glossar-Icon in der Toolbar des Kurses Glossareinträge hinzu und bearbeiten sie. Das Icon erscheint, wenn die Anzeige unter `Kurs > Administration > Einstellungen > Tab "Toolbar"` eingeschaltet und unter `Kurs > Administration > Einstellungen > Tab "Optionen"` ein Glossar ausgewählt oder erstellt ist.<br>
Ist noch kein Glossar angelegt, ist das Glossar-Icon nicht sichtbar, und das Recht allein gibt keinen Zugriff. Damit die Mitglieder das Glossar selbst anlegen, brauchen sie zusätzlich das Recht "Kurseditor". Dann richten sie es unter `Kurs > Administration > Einstellungen > Tab "Toolbar"` und `Tab "Optionen"` ein.<br>
[Mehr zum Glossar >](../../learningresources/Glossary/index.de.md)


#### Statistiken {: #statistics}

Mit diesem Recht öffnen Mitglieder "Kursstatistiken" im Menü "Administration" des Kurses, mit denselben Optionen wie Kursbesitzer:innen.<br>
[Mehr zu Kursstatistiken >](../../learningresources/Statistics_Course.de.md)


#### Prüfungsmodus {: #assessment_mode}

Mit diesem Recht öffnen Mitglieder "Prüfungsverwaltung" im Menü "Administration" des Kurses, mit denselben Optionen wie Kursbesitzer:innen. Die Mitglieder legen dort Prüfungsmodi an, bearbeiten und löschen sie und starten und beenden eine Prüfung mit manuellem Start.<br>
[Mehr zur Prüfungsverwaltung >](../../learningresources/Assessment_Management/index.de.md)


#### Kurs Datenbank {: #course_database}

Mit diesem Recht öffnen Mitglieder "Kurs DB" im Menü "Administration" des Kurses, wenn die Kurs Datenbanken auf der Instanz eingeschaltet sind, mit denselben Optionen wie Kursbesitzer:innen. Die Mitglieder erstellen Kurs Datenbanken, setzen sie zurück, löschen und exportieren sie.

[Zum Seitenanfang ^](#roles)

---


## Selbst definierte Rollen und Beziehungen [:octicons-tag-16:{ title="ab Release 13.2 (OO-3305)" }](https://track.frentix.com/issue/OO-3305) {: #relations} 

Betreut eine Person eine andere über einzelne Kurse hinaus, zum Beispiel als Mentor:in, Lernbegleiter:in oder Vorgesetzte:r, bilden Sie das mit einer Beziehung zwischen den beiden Konten ab. Die Rollen dafür legen Systemadministrator:innen in der System-Administration selbst an:<br>
`Administration > Module > Rolle Person zu Person`<br>
Jede dieser Rollen hat eine Gegenrolle, welche die andere Seite der Beziehung benennt. Systemadministrator:innen statten die Rollen mit eigenen Rechten aus. Wie Betreuende ihre Personen im Coaching begleiten, beschreibt die Seite [Coaching - Personen](../../area_modules/Coaching_People/index.de.md).

Sind die Rollen eingerichtet, verbinden Sie in der Benutzerverwaltung zwei Konten über eine dieser Rollen. Wie das geht, beschreibt die Seite [Beziehungen definieren](../Assign_Roles.de.md#role_assignment_relations).


### Kontorollen {: #account_roles} 

Welche Konten über eine selbst definierte Rolle verbunden sind, sehen Sie in der Benutzerverwaltung unter:<br>
`Benutzerverwaltung > Kontorollen`<br>
Dort stehen jede Rolle und ihre Gegenrolle als eigene Einträge. Ein Klick auf einen Eintrag listet die Konten auf, die diese Rolle in einer Beziehung haben. Der Menüpunkt erscheint, wenn "Rolle Person zu Person" in der System-Administration eingeschaltet und mindestens eine solche Rolle angelegt ist. Mehr dazu im Abschnitt [Kontorollen](../../../manual_admin/usermanagement/Search_Users.de.md#user_roles) der Kontosuche.

[Zum Seitenanfang ^](#roles)

---

## Weiterführende Informationen {: #further_information} 

**Auf dieser Seite erwähnt**<br>
[Course Planner: Übersicht >](../../area_modules/Course_Planner/index.de.md)<br>
[Rollen und ihre Arbeitsbereiche >](../Roles_Home_Areas.de.md)<br>
[Zugangskonfiguration / Freigabe >](../../learningresources/Access_configuration.de.md)<br>
[Coaching - Personen: Linienvorgesetzte und Ausbildungsverantwortliche >](../../area_modules/Coaching_People/Line_Managers.de.md)<br>
[Modul Organisationen >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Benutzerverwaltung >](../../../manual_admin/usermanagement/index.de.md)<br>
[Gruppenverwaltung >](../../area_modules/Group_Management.de.md)<br>
[Fragenpool: Übersicht >](../../area_modules/Question_Bank/index.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../Assign_Roles.de.md)<br>
[Mitgliederverwaltung >](../../learningresources/Members_management.de.md)<br>
[Anonyme Gäste und externe Benutzer:innen >](../../../manual_admin/administration/Guest_and_invitation.de.md)<br>
[Rollen und Rechte: Gastzugang >](../guest_access.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../../learningresources/Assessment_tool_overview/index.de.md)<br>
[Rollen und Rechte: Rechte in Kursen >](../Authorisation_Concept.de.md)<br>
[Kursbaustein "Adobe Connect" >](../../learningresources/Course_Element_Adobe_Connect.de.md)<br>
[Kursbaustein "Aufgabe" >](../../learningresources/Course_Element_Task/index.de.md)<br>
[Kursbaustein "Auswahl" >](../../learningresources/Course_Element_Selection.de.md)<br>
[Kursbaustein "Bewertung" >](../../learningresources/Course_Element_Assessment.de.md)<br>
[Kursbaustein "BigBlueButton" >](../../learningresources/bigbluebutton/index.de.md)<br>
[Kursbaustein "Blog" >](../../learningresources/Course_Element_Blog.de.md)<br>
[Kursbaustein "Checkliste" >](../../learningresources/Course_Element_Checklist.de.md)<br>
[Kursbaustein "Dateidiskussion" >](../../learningresources/Course_Element_File_Dialog.de.md)<br>
[Kursbaustein "Dokument" >](../../learningresources/Course_Element_Document.de.md)<br>
[Kursbaustein "Formular" >](../../learningresources/Course_Element_Form.de.md)<br>
[Kursbaustein "Forum" >](../../learningresources/Course_Element_Forum.de.md)<br>
[Kursbaustein "GoToMeeting" >](../../learningresources/Course_Element_GoToMeeting.de.md)<br>
[Kursbaustein "Gruppenaufgabe" >](../../learningresources/Course_Element_Grouptask.de.md)<br>
[Kursbaustein "HTML-Seite" >](../../learningresources/Course_Element_HTML_Page.de.md)<br>
[Kursbaustein "Kalender" >](../../learningresources/Course_Element_Calendar.de.md)<br>
[Kursbaustein "Liste der Teilnehmer:innen" >](../../learningresources/Course_Element_Participant_List.de.md)<br>
[Kursbaustein "LTI-Seite" >](../../learningresources/Course_Element_LTI_Page.de.md)<br>
[Kursbaustein "Microsoft Teams" >](../../learningresources/Course_Element_Microsoft_Teams.de.md)<br>
[Kursbaustein "Mitteilungen" >](../../learningresources/Course_Element_Notifications.de.md)<br>
[Kursbaustein "OpenMeetings" >](../../learningresources/Course_Element_OpenMeetings.de.md)<br>
[Kursbaustein "Ordner" >](../../learningresources/Course_Element_Folder.de.md)<br>
[Kursbaustein "Podcast" >](../../learningresources/Course_Element_Podcast.de.md)<br>
[Kursbaustein "Portfolioaufgabe" >](../../learningresources/Course_Element_Portfolio_Task.de.md)<br>
[Kursbaustein "SCORM 1.2" >](../../learningresources/Course_Element_SCORM_Learning_Content.de.md)<br>
[Kursbaustein "Seite" >](../../learningresources/Course_Element_Page.de.md)<br>
[Kursbaustein "Struktur" >](../../learningresources/Course_Element_Structure.de.md)<br>
[Kursbaustein "Teilnehmer:innen Ordner" >](../../learningresources/Course_Element_Participant_Folder.de.md)<br>
[Kursbaustein "Terminplanung" >](../../learningresources/Course_Element_Appointment_Scheduling.de.md)<br>
[Kursbaustein "Test" >](../../learningresources/Course_Element_Test/index.de.md)<br>
[Themenbörse betreuen >](../../learningresources/Course_Element_Topic_Broker/Topic_Broker_Coaching.de.md)<br>
[Kursbaustein "Übung" >](../../learningresources/Course_Element_Practice.de.md)<br>
[Kursbaustein "Umfrage" >](../../learningresources/Course_Element_Survey.de.md)<br>
[Kursbaustein "Video-Livestream" >](../../learningresources/Course_Element_Video_Livestream.de.md)<br>
[Kursbaustein "Videoaufgabe" >](../../learningresources/Course_Element_Video_Task.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](../../learningresources/Assessment_mode.de.md)<br>
[Gruppen >](../../groups/index.de.md)<br>
[Gruppenadministration >](../../groups/Group_Administration/index.de.md)<br>
[Kursbausteine im Kurseditor >](../../learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Kurs-Administration: Archivierung & Reports >](../../learningresources/Course_Archiving/index.de.md)<br>
[Glossar >](../../learningresources/Glossary/index.de.md)<br>
[Kursstatistiken >](../../learningresources/Statistics_Course.de.md)<br>
[Prüfungsverwaltung: Übersicht >](../../learningresources/Assessment_Management/index.de.md)<br>
[Coaching - Personen >](../../area_modules/Coaching_People/index.de.md)<br>
[Kontosuche >](../../../manual_admin/usermanagement/Search_Users.de.md)

**Weiterführend**<br>
[Rollen und Rechte: Übersicht >](../Roles_Rights/index.de.md)<br>
[Rollen und Rechte: Benutzertypen >](../User_Types.de.md)

**youtube**<br>
[Voraussetzungen für Autoren](<https://www.youtube.com/embed/L0jc_LBKXLE>)

[Zum Seitenanfang ^](#roles)
