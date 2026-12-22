# Toolbar: Mein Kurs {: #my_course}


Im Menü "Mein Kurs" rechts in der Toolbar des Kurses finden Sie alles, was Ihre eigenen Daten im geöffneten Kurs betrifft: Leistungsnachweis, To-dos, Notizen und mehr.

Das Bild zeigt das Menü in der Rolle Teilnehmer:in mit allen Einträgen, die Teilnehmende erhalten können. "Vergebene Badges" fehlt darin, weil diesen Eintrag nur Rollen erhalten, die Badges vergeben, etwa Besitzer:innen, siehe [Vergebene Badges](#issued_badges).

![Das geöffnete Menü Mein Kurs einer Teilnehmerin zeigt Leistungsnachweis, To-dos, Meine Badges, Notizen, Bookmark und Einwilligung, darunter die eigene Gruppe und abgesetzt Kurs verlassen](assets/toolbar_my_course_v3_de.png){ class="shadow lightbox" title="Menü Mein Kurs in der Toolbar, Sicht Teilnehmer:in · 2026.11.12" }


## Wie wird das Icon "Mein Kurs" in der Toolbar angezeigt bzw. entfernt? {: #display_icon}

"Mein Kurs" erscheint automatisch, sobald mindestens einer seiner Einträge verfügbar ist, und verschwindet wieder, wenn keiner mehr verfügbar ist.

Welche Einträge das Menü zeigt, hängt von den Einstellungen des Kurses und zum Teil von Ihrer Rolle im Kurs ab: "Leistungsnachweis", "To-dos", "Meine Badges" und "Kurs verlassen" erhalten Teilnehmer:innen, "Vergebene Badges" erhalten Besitzer:innen, Administrator:innen, Lernressourcenverwalter:innen und Betreuer:innen, die Badges vergeben dürfen, siehe [Vergebene Badges](#issued_badges). Diese Einträge zeigt das Menü immer für die Rolle, in der Sie den Kurs gerade geöffnet haben. "Notizen", "Bookmark", "Einwilligung" und Ihre Gruppen hängen nicht von der Rolle ab. Haben Sie im Kurs mehrere Rollen, wechseln Sie die Rolle in der Toolbar unter ["Rolle"](../basic_concepts/Roles/index.de.md#role_switch).

Läuft im Kurs ein [Prüfungsmodus](Assessment_mode.de.md), bleiben im Menü nur "Bookmark", "Einwilligung" und Ihre Gruppen. Die Gruppen lassen sich während der Prüfung nicht öffnen.

[Zum Seitenanfang ^](#my_course)

---


## Wie füge ich einen Eintrag in "Mein Kurs" hinzu? {: #display_entries}

Die Einträge unter "Mein Kurs" erscheinen automatisch, sobald die zugehörige Funktion im Kurs verfügbar oder eingeschaltet ist. Von Hand fügen Sie keinen Eintrag hinzu.

**Beispiel:**<br>
Ist im Kurs der Leistungsnachweis eingeschaltet, erscheint unter "Mein Kurs" der Eintrag "Leistungsnachweis".

[Zum Seitenanfang ^](#my_course)

---


## Was kann in "Mein Kurs" angezeigt werden? {: #entries}

Unter "Mein Kurs" finden Sie, was Sie im aktuellen Kurs persönlich betrifft. Welche der folgenden Einträge erscheinen, hängt von den Einstellungen des Kurses und von Ihrer Rolle im Kurs ab.

* [**Leistungsnachweis**](#evidence_of_achievement): Ihre Bewertungen im Kurs und, falls eingeschaltet, das [Zertifikat](Course_Settings_Assessment/index.de.md#section_certificate) des Kurses.
* [**To-dos**](#to-dos): die aktuellen To-dos des Kurses.
* [**Meine Badges**](#my_badges): Ihre Badges aus diesem Kurs.
* [**Vergebene Badges**](#issued_badges): die im Kurs vergebenen Badges, für Kursbesitzer:innen und berechtigte Betreuer:innen.
* [**Notizen**](#notes): Ihre Notizen zum Kurs, die nur Sie lesen.
* [**Bookmark**](#bookmark): Mit einem Bookmark erscheint der Kurs im Tab "Favoriten" Ihrer Kursliste.
* [**Einwilligung**](#terms_of_use): Haben Sie Nutzungsbedingungen oder einer Datenschutzerklärung des Kurses zugestimmt, lesen Sie sie hier nach und widerrufen bei Bedarf Ihre Einwilligung.
* [**Gruppen**](#groups): die Gruppen des Kurses, in denen Sie Mitglied sind oder auf der Warteliste stehen.
* [**Kurs verlassen**](#leave_course): Sie tragen sich selbst aus dem Kurs aus.

[Zum Seitenanfang ^](#my_course)

---


### Leistungsnachweis {: #evidence_of_achievement}

Der Leistungsnachweis zeigt Ihnen, was Sie im Kurs erreicht haben: die bewerteten Kursbausteine wie Tests und Aufgaben, Ihre Punkte und weitere Angaben. Den Eintrag gibt es, sobald die Besitzer:innen des Kurses den Leistungsnachweis oder das Zertifikat eingeschaltet haben.

![Ihr Leistungsnachweis zeigt Erfolgsstatus, Punkte und Fortschritt im Kurs und listet jeden bewerteten Kursbaustein mit Punkten und Status auf](assets/toolbar_my_course_evidence_of_achievement_v1_de.png){ class="shadow lightbox" title="Leistungsnachweis eines Kurses · 2026.11.09" }

Hat der Kurs Ihnen ein [Zertifikat](Course_Settings_Assessment/index.de.md#section_certificate) ausgestellt, laden Sie es ebenfalls unter "Leistungsnachweis" herunter. Betreuer:innen des Kurses sehen die Zertifikate im [Coaching](../area_modules/Coaching/index.de.md).

Stellt OpenOlat das Zertifikat nach dem erfolgreichen Abschluss automatisch aus, erhalten Sie dazu eine E-Mail.

!!! note "Hinweis"

    Leistungsnachweise und Zertifikate aus allen Ihren Kursen finden Sie im persönlichen Menü unter ["Leistungsnachweise"](../personal_menu/Evidence_of_Achievements.de.md).

[Mehr über Leistungsnachweise >](../personal_menu/Evidence_of_Achievements.de.md)

[Zum Seitenanfang ^](#my_course)

---


### To-dos [:octicons-tag-16:{ title="ab Release 18.2.0 (OO-7039)" }](https://track.frentix.com/issue/OO-7039) {: #to-dos}

Die To-dos zeigen Ihnen, was im Kurs gerade zu tun ist. Einen Teil erzeugt OpenOlat aus den [Aufgaben-Kursbausteinen](../learningresources/Course_Element_Task/index.de.md): Ein solches To-do fordert Sie zum nächsten Schritt im Aufgabenablauf auf, etwa eine Aufgabe auszuwählen oder eine Lösung abzugeben. Daneben weisen Betreuer:innen allen Teilnehmenden oder einzelnen Personen eigene To-dos zu. Haben Sie eine Aktion erledigt, ändern Sie den Status des To-dos.

Alle Ihre To-dos, auch die aus anderen Kursen, sehen Sie in den ["Persönlichen Werkzeugen"](../personal_menu/To-Dos.de.md). Dort erstellen Sie auch eigene To-dos.

[Mehr über To-dos >](../basic_concepts/To_Dos_Basics.de.md)<br>
[Mehr über To-dos in einem Kurs >](../learningresources/Course_todos.de.md)

[Zum Seitenanfang ^](#my_course)

---

### Meine Badges [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #my_badges}

Ist im Kurs der Schalter "Badges vergeben" eingeschaltet, erhalten Teilnehmende den Eintrag "Meine Badges". Er zeigt alle Badges, die Sie in diesem Kurs erhalten haben.

[Mehr über Badges >](../personal_menu/OpenBadges.de.md)

[Zum Seitenanfang ^](#my_course)

---

### Vergebene Badges {: #issued_badges}

Unter "Vergebene Badges" sehen Sie, welche Badges der Kurs an wen vergeben hat. Den Eintrag gibt es, wenn im Kurs der Schalter "Badges vergeben" eingeschaltet ist: `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"`. In den Rollen Besitzer:in, Administrator:in und Lernressourcenverwalter:in sehen Sie ihn dann ohne weitere Einstellung. Betreuer:innen sehen ihn nur, wenn im selben Abschnitt unter "Manuelle Vergabe von Badges ermöglichen" auch "für Betreuer:innen" angekreuzt ist.

Das Bild zeigt das Menü in der Rolle Besitzer:in. "Vergebene Badges" steht an erster Stelle; die Einträge für Teilnehmende wie "Leistungsnachweis", "To-dos" und "Meine Badges" fehlen, "Notizen", "Bookmark" und die Gruppe bleiben.

![Im Menü Mein Kurs einer Kursbesitzerin steht Vergebene Badges an erster Stelle, links davon zeigt die Toolbar die Rolle Besitzer:in](assets/toolbar_my_course_issued_badges_v1_de.png){ width="296" class="shadow lightbox" title="Menü Mein Kurs in der Toolbar, Sicht Besitzer:in · 2026.11.12" }

[Mehr über das Vergeben von Kurs-Badges >](OpenBadges/Award_Course_Badges.de.md)

[Zum Seitenanfang ^](#my_course)

---


### Notizen {: #notes}

In jedem Kurs halten Sie eigene Notizen fest. Unter "Notizen" sehen, bearbeiten und drucken Sie Ihre Notizen zu diesem Kurs.

[Mehr über Notizen >](../personal_menu/Notes.de.md)

[Zum Seitenanfang ^](#my_course)

---


### Bookmark {: #bookmark}

Mit einem Bookmark finden Sie den Kurs schneller wieder: Als Teilnehmer:in finden Sie ihn unter `Kurse > Meine Kurse > Tab "Favoriten"`, als Betreuer:in oder Besitzer:in unter `Coaching > Kurse > Tab "Favoriten"`.

[Zum Seitenanfang ^](#my_course)

---


### Einwilligung [:octicons-tag-16:{ title="ab Release 15.0 (OO-4455)" }](https://track.frentix.com/issue/OO-4455) {: #terms_of_use}

Verlangt der Kurs zu Beginn Ihre Einwilligung in Nutzungsbedingungen oder Datenschutzbestimmungen, lesen Sie diese hier jederzeit nach. Den Eintrag sehen Sie, sobald Sie eingewilligt haben.

[Mehr über Nutzungsbedingungen >](../basic_concepts/Terms_Of_Use.de.md)

[Zum Seitenanfang ^](#my_course)

---


### Gruppen {: #groups}

Sind Sie über eine Gruppe im Kurs, als Gruppenteilnehmer:in oder Gruppenbetreuer:in, steht die Gruppe mit ihrem Namen im Menü, abgesetzt unter den übrigen Einträgen. Ein Klick öffnet die Gruppe direkt. Stehen Sie auf der Warteliste einer Gruppe, zeigt der Eintrag hinter dem Namen Ihre Position auf der Warteliste und lässt sich nicht anklicken.

[Zum Seitenanfang ^](#my_course)

---


### Kurs verlassen [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9272)" }](https://track.frentix.com/issue/OO-9272) {: #leave_course}

Brauchen Sie einen Kurs nicht mehr, tragen Sie sich mit "Kurs verlassen" selbst aus. OpenOlat beendet sofort Ihre Kurs- oder Gruppenmitgliedschaft, je nachdem, worüber Sie im Kurs sind. Danach haben Sie keinen Zugriff mehr auf den Kurs. Hat der Kurs ein offenes Angebot, buchen Sie ihn auf seiner [Infoseite](General_Functions_Infopage/index.de.md) erneut. Für einen erneuten Zugriff ohne offenes Angebot wenden Sie sich an die Betreuer:innen des Kurses oder der Gruppe.

Austreten können nur Teilnehmende, nicht Betreuer:innen oder Besitzer:innen. Die Besitzer:innen des Kurses lassen das Austreten mit der Einstellung "Teilnehmer:innen können austreten" zu: `Kurs > Administration > Einstellungen > Tab "Freigabe"`.

![Der Eintrag Kurs verlassen steht im Menü Mein Kurs abgesetzt unter einer Trennlinie](assets/toolbar_my_course_leave_menu_v1_de.png){ class="shadow lightbox" title="Menü Mein Kurs in der Toolbar" }

**Wann ist "Kurs verlassen" verfügbar?**

"Kurs verlassen" erscheint nur, wenn folgende Bedingungen erfüllt sind:

- Die aktive Rolle ist "Teilnehmer:in". Haben Sie im Kurs mehrere Rollen, wählen Sie diese Rolle in der Toolbar unter ["Rolle"](../basic_concepts/Roles/index.de.md#role_switch).
- Der Kurs hat den Verwendungszweck "Eigenständig" (siehe [Kurseinstellungen - Tab Freigabe](Course_Settings_Share/index.de.md#section_usage)). Verwaltet stattdessen der Course Planner den Kurs (Verwendungszweck "Verwendung im Course Planner"), steht "Kurs verlassen" nicht zur Verfügung.
- Unter ["Teilnehmer:innen können austreten"](Course_Settings_Share/index.de.md#section_share_leave) ist "Jederzeit" oder "Nach Kursenddatum oder Status "Beendet"" gewählt, nicht "Nie": `Kurs > Administration > Einstellungen > Tab "Freigabe"`.
- Im Kurs läuft gerade kein [Prüfungsmodus](Assessment_mode.de.md).

Ist die Option "Nach Kursenddatum oder Status "Beendet"" gewählt, erscheint "Kurs verlassen" schon, ist aber ausgegraut, bis der Durchführungszeitraum abgelaufen ist oder der Kurs den Status "Beendet" hat.

Sind Sie über eine gebuchte Durchführung im Course Planner im Kurs, stornieren Sie stattdessen die Buchung auf der Infoseite der Durchführung, wenn das Angebot es erlaubt. Die Schaltfläche "Buchung stornieren" steht dort je nach Durchführung im Kasten "Mein Bildungsprodukt" oder, bei einer Durchführung vom Typ Einzelkurs, im Kasten "Mein Kurs" der Infoseite, siehe [Infoseite: Buchung stornieren](General_Functions_Infopage/My_Educational_Product.de.md#cancel_booking). [:octicons-tag-16:{ title="ab Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397) Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs. Bei ihr öffnet der Link "Infoseite" in der Toolbar die Infoseite der Durchführung direkt. [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977)

**Zusätzliche Bedingungen bei einer Gruppenmitgliedschaft**

Sind Sie über eine Gruppe im Kurs, entscheidet zusätzlich die Gruppe darüber, ob "Kurs verlassen" erscheint. Alle folgenden Bedingungen müssen erfüllt sein:

- In der Gruppe ist unter `Gruppe > Administration > Tab "Mitglieder"` die Option "Teilnehmer:innen können Gruppe verlassen" angekreuzt.
- Die Gruppe ist nur mit diesem einen Kurs verbunden. Eine Gruppe, die mehrere Kurse bedient, lässt sich nicht über einen einzelnen Kurs verlassen.
- Wird die Gruppe von einem [Kursbaustein Einschreibung](Course_Element_Enrolment.de.md) verwendet, ist dort "Austragen erlaubt" gesetzt.

**Bestätigungsdialog**

Nach Klick auf "Kurs verlassen" erscheint ein Bestätigungsdialog mit folgendem Warntext:

> "Sie verlassen diesen Kurs. Dadurch verlieren Sie Ihre Kurs- oder Gruppenmitgliedschaft und haben keinen Zugriff mehr auf diesen Kurs."

Der Dialog nennt unter "Kurs" den betroffenen Kurs. Um den Austritt abzuschliessen, kreuzen Sie unter "Bestätigung" die Checkbox "Kurs verlassen" an und klicken auf "Verlassen".

![Warnung über den Verlust der Mitgliedschaft, Kursname, Checkbox Kurs verlassen unter Bestätigung, Button Verlassen](assets/toolbar_my_course_leave_dialog_v1_de.png){ class="shadow lightbox" title="Bestätigungsdialog zum Verlassen eines Kurses" }

[Zum Seitenanfang ^](#my_course)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Prüfungsverwaltung: Prüfungsmodus >](Assessment_mode.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)<br>
[Coaching - Übersicht >](../area_modules/Coaching/index.de.md)<br>
[Persönliche Erfolge/Leistungen: Leistungsnachweise >](../personal_menu/Evidence_of_Achievements.de.md)<br>
[Kursbaustein "Aufgabe" >](../learningresources/Course_Element_Task/index.de.md)<br>
[Persönliche Werkzeuge: To-dos >](../personal_menu/To-Dos.de.md)<br>
[To-dos: Grundlagen >](../basic_concepts/To_Dos_Basics.de.md)<br>
[To-dos im Kurs >](../learningresources/Course_todos.de.md)<br>
[Persönliche Erfolge/Leistungen: Badges >](../personal_menu/OpenBadges.de.md)<br>
[Kurs-Badges vergeben >](OpenBadges/Award_Course_Badges.de.md)<br>
[Persönliche Werkzeuge: Notizen >](../personal_menu/Notes.de.md)<br>
[Nutzungsbedingungen >](../basic_concepts/Terms_Of_Use.de.md)<br>
[Allgemeine Funktionen: Infoseite >](General_Functions_Infopage/index.de.md)<br>
[Infoseite: Mein Bildungsprodukt >](General_Functions_Infopage/My_Educational_Product.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](Course_Settings_Share/index.de.md)<br>
[Kursbaustein "Einschreibung" >](Course_Element_Enrolment.de.md)

**Weiterführend**<br>
[Badges >](OpenBadges/index.de.md)<br>
[Toolbar >](Course_Settings_Toolbar.de.md)<br>
[Persönliche Werkzeuge >](../personal_menu/Personal_Tools/index.de.md)

[Zum Seitenanfang ^](#my_course)
