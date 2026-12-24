# Gruppenmitglied werden {: #group_membership}

Es gibt verschiedene Möglichkeiten, wie Personen Mitglied in einer Gruppe werden können. Dabei tauchen folgende Fragen auf:

**Wer trägt das Mitglied in die Gruppe ein?**

Möglich sind:

1)	Die Person trägt sich selbst ein 
2)	Die Gruppenbetreuer:in trägt Mitglieder ein
3)	Administrative Rollen wie Benutzerverwalter:innen oder Gruppenverwalter:innen fügen Personen hinzu
4)	Automatische Zuordnung durch ein externes System

**Wo erfolgt die Zuordnung?**

Möglich sind:

* a)	Direkt in der Gruppe 
* b)	In einem zur Gruppe zugehörigen Kurs 
* c)	In weiteren OpenOlat System-Bereichen
* d)	Ausserhalb von OpenOlat

Beide Aspekte können wie folgt miteinander kombiniert werden:

## 1a) Die Person trägt sich selbst in die konkrete Gruppe ein {: #by_yourself}

![Markierter Button "Beitreten" bei einer buchbaren Gruppe mit Zugangscode in der Liste der veröffentlichten Gruppen](assets/group_membership_offer_v1_de.png){ class="shadow lightbox" title="Tab Veröffentlichte Gruppen im Bereich Gruppen" }

Dafür hinterlegen Gruppenbetreuer:innen in der Gruppe ein Angebot, unter: `Gruppe > Administration > Freigabe`

![Button "Angebot hinzufügen" mit den Optionen Zugangscode und Frei verfügbar, darunter der Hinweis, dass noch kein Angebot erstellt ist](assets/Gruppe_Freigabe.png){ class="shadow lightbox" title="Tab Freigabe der Gruppe" }

Für das Angebot stehen mehrere Optionen zur Verfügung: 

"Frei verfügbar" erstellt eine Buchung ohne Passwort. Interessierte kommen nach der Buchung direkt in die Gruppe. Bei der Option "Zugangscode" wird ein Passwort für den Zugang hinterlegt und die Person muss bei der Buchung das zuvor mitgeteilte Passwort eingeben. Das bietet sich an, wenn nicht jeder Zugang zu einer Gruppe erhalten soll, sich die Personen aber selbst eintragen sollen. Je nach Konfiguration der Systemadministrator:innen steht auch noch die Option "PayPal Checkout" zur Verfügung. Mit diesem Angebot ist die Ressource mit PayPal kostenpflichtig buchbar. 

![Auswahl zwischen den Angeboten Frei verfügbar und Zugangscode sowie dem kostenpflichtigen PayPal Checkout](assets/Gruppe_Angebot_hinzufuegen.png){ class="shadow lightbox" title="Dialog Angebot hinzufügen" }

**Wo finden Benutzer:innen Gruppen die sie buchen können?**

Gruppen mit Angeboten finden Benutzer:innen im Tab "Veröffentlichte Gruppen". Mit einem Klick auf "Beitreten" buchen sie ein Angebot und werden Mitglied der Gruppe.

![Markierter Button "Beitreten" bei einer buchbaren Gruppe mit Zugangscode in der Liste der veröffentlichten Gruppen](assets/group_membership_offer_v1_de.png){ class="shadow lightbox" title="Tab Veröffentlichte Gruppen im Bereich Gruppen" }


### Überbuchung {: #overbooking}

Wird die Gruppengrösse begrenzt, können Teilnehmer:innen, die sich in eine Gruppe eintragen wollen, in der schon alle Plätze besetzt sind, auf eine Warteliste genommen werden. (Siehe [Gruppen erstellen](Create_Groups.de.md#vorgesehene-anzahl-teilnehmende)).

Bei Überbuchung erscheinen entsprechende Hinweise, z.B.:

![Hinweis "Freie Plätze für Gruppenteilnehmende: -1 von 3 (überbucht)" über der Mitgliederliste](assets/group_membership_overbooking1_v1_de.png){ class="shadow lightbox" title="Tab Mitglieder der Gruppe" }

[Zum Seitenanfang ^](#group_membership)

## 2a) Gruppenbetreuer:innen tragen Personen direkt in die Gruppe ein {: #add_groupmember}

Als Gruppenbetreuer:in wählen oder erstellen Sie die gewünschte Gruppe und öffnen darin: `Gruppe > Administration > Mitglieder`. Dort fügen Sie mit "Mitglied hinzufügen" weitere Teilnehmende und Betreuende hinzu.

![Button "Mitglied hinzufügen" mit dem Eintrag "Externe Mitglieder einladen" über der Mitgliederliste, darüber die Einstellungen zur Anzeige der Mitglieder](assets/Gruppe_Mitglied_hinzufuegen1.png){ class="shadow lightbox" title="Tab Mitglieder der Gruppe" }

OpenOlat Autor:innen stehen zusätzlich noch die "Massensuche" beim Hinzufügen der Mitglieder zur Verfügung. Auf diesem Weg können rasch Personen, deren OpenOlat ID oder E-Mail-Adresse bekannt ist, direkt hinzugefügt werden.
Ferner haben Autor:innen die Möglichkeit, auch externe Mitglieder, die aktuell noch kein OpenOlat-Konto haben, in die Gruppe einzuladen. Hierfür müssen die konkreten E-Mail-Adressen der Personen eingetragen werden.

### Eine Person in mehrere Gruppen eintragen {: #add_several_groupmembers}

Gruppenbetreuer:innen können eine Person auch direkt in mehrere Gruppen eintragen, z.B. wenn zu einem Studiengang eine Zuordnung zu mehreren Gruppen notwendig ist. Gehen Sie dafür in den Gruppenbereich und wählen Sie alle Gruppen aus, denen die Person hinzugefügt werden soll. Voraussetzung ist, dass Sie auch Betreuer:in dieser Gruppen sind. Es erscheinen mehrere Buttons.

![Drei ausgewählte Gruppen, darüber die Buttons für die Auswahl, darunter "Konten verwalten"](assets/Mehrere_Gruppen_waehlen.png){ class="shadow lightbox" title="Tab Meine Gruppen im Bereich Gruppen" }

Wählen Sie hier "Konten verwalten". Es öffnet sich ein Popup-Menü, in dem die Mitglieder aller selektierten Gruppen gemeinsam aufgeführt sind. Mit "Betreuer:in hinzufügen" und "Teilnehmer:in hinzufügen" tragen Sie weitere Personen in alle gewählten Gruppen ein. Mit "Auf Warteliste setzen" kommen die Personen stattdessen auf die Warteliste dieser Gruppen.

![Buttons "Betreuer:in hinzufügen", "Teilnehmer:in hinzufügen" und "Auf Warteliste setzen" über den Mitgliedern der ausgewählten Gruppen](assets/group_membership_manage_members_v1_de.png){ class="shadow lightbox" title="Dialog Konten verwalten · 2026.12.18" }

Fehlt noch die Bestätigung eines neuen Mitglieds, sehen Sie das unter `Gruppe > Administration > Mitglieder`. In der Spalte "Rolle" steht dann zum Beispiel "Gruppenteilnehmer:in (Bestätigung ausstehend)". Ist die Gruppe mit einem Kurs verbunden, steht dieselbe Angabe auch unter `Kurs > Administration > Mitgliederverwaltung`. Ob eine Bestätigung nötig ist, hängt von Ihrer systemweiten Rolle ab, zum Beispiel Autor:in oder Gruppenverwalter:in. Systemadministrator:innen legen das für jede dieser Rollen im [Modul Gruppen](../../manual_admin/administration/Modules_Groups.de.md#accept_membership) fest.

![Markierte Rolle "Gruppenteilnehmer:in (Bestätigung ausstehend)" bei einem neu hinzugefügten Mitglied](assets/group_membership_confirm_when_several_members_added_v1_de.png){ class="shadow lightbox" title="Tab Mitglieder der Gruppe" }

[Zum Seitenanfang ^](#group_membership)

## 1b) Die Person trägt sich im Rahmen eines Kurses in eine Gruppe ein

Kurse und Gruppen können miteinander verbunden sein. Verbunden heisst, die Gruppe ist dem Kurs zugeordnet. Im Kurs verbinden Sie eine Gruppe in der [Mitgliederverwaltung](../learningresources/Members_management.de.md#section_groups) unter `Kurs > Administration > Mitgliederverwaltung > Gruppen` mit "Gruppe erstellen" oder "Gruppe hinzufügen". In der Gruppe geht es umgekehrt unter `Gruppe > Administration > Kurse` mit "Kurs hinzufügen", beschrieben in der [Gruppenadministration](Group_Administration/index.de.md#courses). Die Mitgliederliste des Kurses führt die Mitglieder einer verbundenen Gruppe mit der Rolle "Gruppenteilnehmer:innen" oder "Gruppenbetreuer:innen".

Ist eine Gruppe mit einem Kurs verbunden, können sich Personen auch an bestimmten Stellen innerhalb des Kurses in eine Gruppe eintragen.

Konkret funktioniert das über die Kursbausteine ["Einschreibung"](../learningresources/Course_Element_Enrolment.de.md) und ["Themenvergabe"](../learningresources/Course_Element_Topic_Assignment.de.md). Die beiden Kursbausteine gehen dabei unterschiedlich vor:

- **Einschreibung**: Die Teilnehmenden wählen aus Gruppen, die es vor der Einschreibung schon gibt. Die Autor:in wählt sie im Tab "Konfiguration" des Kursbausteins unter den Gruppen des Kurses aus oder legt dort neue an. Die Teilnehmenden schreiben sich mit "Einschreiben" in eine dieser Gruppen ein und sind damit Mitglied.
- **Themenvergabe**: OpenOlat legt zu jedem neuen Thema automatisch eine Gruppe an. Wer ein Thema erhält, wird Mitglied dieser Gruppe, je nach Konfiguration sofort oder erst, wenn die Themenverantwortlichen die Person akzeptieren. Themenverantwortliche sind die Personen, die für ein Thema zuständig sind und die Bewerbungen dafür annehmen.

![Liste der Lerngruppen mit belegten Plätzen, Status und den Links "Einschreiben" und "Austragen" je Gruppe](assets/group_membership_course_enrollment_v1_de.png){ class="shadow lightbox" title="Kursbaustein Einschreibung im Kurs · 2026.12.18" }

[Zum Seitenanfang ^](#group_membership)




## 2b) Kursbesitzer:innen tragen Personen in eine kursbezogene Gruppe ein

Wie unter 1b) beschrieben, verbinden Kursbesitzer:innen eine Gruppe in der Mitgliederverwaltung des Kurses mit dem Kurs. Dasselbe dürfen Personen mit dem Recht ["Mitglieder-Verwaltung"](../learningresources/Members_management.de.md#right_members_management), das Kursbesitzer:innen im Bereich "Rechte" der Mitgliederverwaltung vergeben. Dort erstellen sie unter `Kurs > Administration > Mitgliederverwaltung > Gruppen` mit "Gruppe erstellen" eine neue Gruppe oder verbinden mit "Gruppe hinzufügen" eine bestehende Gruppe.

![Buttons "Gruppe erstellen" und "Gruppe hinzufügen" über der Liste der Gruppen des Kurses](assets/Kurs_Mitgliederverwaltung.png){ class="shadow lightbox" title="Untermenü Gruppen der Mitgliederverwaltung" }

Über den angezeigten Gruppennamen gelangt man zur Gruppe und kann dann wie unter 2a) beschrieben als Gruppenbetreuer:in Personen hinzufügen.

Eine andere Möglichkeit im Kurs ist der Weg über die Mitgliederliste des Kurses: `Kurs > Administration > Mitgliederverwaltung > Mitglieder`. Hier kann man eine oder mehrere Kursmitglieder den mit dem Kurs verbundenen Gruppen zuordnen.

![Kursrollen eines Mitglieds und darunter die Gruppen des Kurses mit je einer Checkbox für Betreuer:in, Teilnehmer:in und Warteliste](assets/group_membership_edit_member_groups_v1_de.png){ class="shadow lightbox" title="Dialog Mitglied bearbeiten in der Mitgliederverwaltung · 2026.12.18" }

Wählt man z.B. mehrere Kursmitglieder aus, können sie über den erscheinenden Button "Bearbeiten" allen im Kurs zur Verfügung stehenden Gruppen als Teilnehmer:innen oder als Betreuer:innen zugeordnet werden.

![Drei Schritte Mitglied bearbeiten, Änderungen überprüfen und E-Mail-Benachrichtigung, dazu je Gruppe Häkchen und Kreuz für Betreuer:in, Teilnehmer:in und Warteliste](assets/MehrereMitglieder_bearbeiten.png){ class="shadow lightbox" title="Dialog Mitglied bearbeiten für mehrere Kursmitglieder" }

Die Änderungen werden anschliessend zur Überprüfung nochmals angezeigt und eine E-Mail-Benachrichtigung kann ebenfalls verschickt werden.


[Zum Seitenanfang ^](#group_membership)

## 3c) Von Personen mit OpenOlat-Systemrollen zugeordnet

Auch bestimmte Personen, die nicht selbst Gruppenbetreuer:in einer Gruppe sind, können auf administrativer Ebene Personen zu Gruppen hinzufügen. Hierzu zählen Personen mit der OpenOlat Rolle Gruppenverwalter:in, Benutzerverwalter:in oder Administrator:in.

### Gruppenmitgliedschaft in der Benutzerverwaltung hinzufügen {: #add_groupmembers_in_usermanagement}

Benutzerverwalter:innen können nach Aufruf der Kartei einer bestimmten Person im Tab "Gruppen" die vorhandenen Gruppenmitgliedschaften einsehen und neue hinzufügen.

![Markierter Tab "Gruppen" mit dem Button "Zu Gruppen hinzufügen", noch ohne Gruppenmitgliedschaft](assets/group_membership_by_user_management_v1_de.png){ class="shadow lightbox" title="Kontokartei in der Benutzerverwaltung" }

### Gruppenmitgliedschaft in der Gruppenverwaltung hinzufügen

Gruppenverwalter:innen und Administrator:innen sehen im Bereich "Gruppen" zusätzlich das Segment "Gruppenverwaltung" mit allen Gruppen. Wählen Sie dort die Gruppen aus und klicken Sie auf "Konten verwalten". Wie Sie danach Personen hinzufügen, beschreibt [Eine Person in mehrere Gruppen eintragen](#add_several_groupmembers).

![Drei Phasen des Gruppen-Lebenszyklus, darunter die Gruppen mit der Anzahl Betreuer:innen und Teilnehmer:innen](assets/group_membership_group_management_v1_de.png){ class="shadow lightbox" title="Segment Gruppenverwaltung im Bereich Gruppen · 2026.12.18" }

[Zum Seitenanfang ^](#group_membership)


## 4d) Automatisch erstellte Gruppenmitgliedschaften - managed {: #add_groupmembers_automatically}

!!! info "Kontakt"

    Bei Fragen wenden Sie sich an Ihre Organisation.

Werden in einem anderen System (z.B. einer HR-Software) bereits bestimmte Personen in Gruppen zusammengefasst, können diese Gruppenmitgliedschaften auch in OpenOlat abgebildet werden. Dazu benötigt es allerdings eine Middleware (Syncher), die dann automatisiert Benutzer:innen bestimmten OpenOlat-Gruppen zuordnen kann.

[Zum Seitenanfang ^](#group_membership)


---


## Mitgliedschaftsanfragen annehmen oder ablehnen [:octicons-tag-16:{ title="ab Release 20.3 (OO-9156)" }](https://track.frentix.com/issue/OO-9156){:target="_blank"} {: #reservation}

Wurden Sie einem Kurs, einer Gruppe oder einem Bildungsprodukt mit Reservierungspflicht zugewiesen, erscheint im Gruppenbereich automatisch die Hinweisbox **"Anfragen zur Mitgliedschaft akzeptieren"**. Die Box ist klappbar und zeigt eine Kartenansicht mit je einem Eintrag pro Gruppe.

Die Hinweisbox wird eingeblendet, solange ausstehende Anfragen vorliegen. Sie informiert Sie darüber, dass Sie zu einer Gruppe eingeladen wurden, und fordert Sie auf, die Mitgliedschaftsanfrage anzunehmen oder abzulehnen.

**Beispielansicht** der Hinweisbox einer eingeladenen Person:
![Hinweisbox "Anfragen zur Mitgliedschaft akzeptieren" mit den Buttons "Akzeptieren" und "Ablehnen"](assets/groups_membership_request_v1_de.png){ class="shadow lightbox" title="Dialog beim ersten Anmeldevorgang" }

Für jede ausstehende Anfrage stehen folgende Aktionen zur Verfügung:

- **Akzeptieren** (Haken-Symbol): Nimmt die Mitgliedschaftsanfrage an. Sie werden als Mitglied in die Gruppe aufgenommen.
- **Ablehnen** (X-Symbol, rot): Lehnt die Mitgliedschaftsanfrage ab.
- **Details**: Öffnet eine Lightbox mit der Beschreibung und der Mitgliedschaftsliste der Gruppe.

!!! note "Hinweis"

    Die Hinweisbox erscheint auch beim ersten Login, wenn sowohl Kurs- als auch Gruppenanfragen ausstehend sind. In diesem Fall sehen Sie beide Panels (Kurs und Gruppe) gleichzeitig. Mit der Aktion "Später" können Sie die Bearbeitung auf einen späteren Zeitpunkt verschieben.

Mitgliedschaftsanfragen können auch direkt auf der Infoseite eines Kurses oder Bildungsprodukts angenommen oder abgelehnt werden. Die Hinweisbox ist dort nicht kollabierbar.

Für Systemadministrator:innen: [Systemweite Konfiguration der Einladung >](../../manual_admin/administration/Modules_Groups.de.md#data_privacy)

[Zum Seitenanfang ^](#group_membership)


---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Gruppen erstellen >](Create_Groups.de.md)<br>
[Mitgliederverwaltung >](../learningresources/Members_management.de.md)<br>
[Gruppenadministration >](Group_Administration/index.de.md)<br>
[Kursbaustein "Einschreibung" >](../learningresources/Course_Element_Enrolment.de.md)<br>
[Kursbaustein "Themenvergabe" >](../learningresources/Course_Element_Topic_Assignment.de.md)<br>
[Modul Gruppen >](../../manual_admin/administration/Modules_Groups.de.md)

**Weiterführend**<br>
[Gruppenwerkzeuge >](Using_Group_Tools.de.md)<br>
[Gruppe verlassen >](Leave_a_Group.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](LTI_Share_groups.de.md)

[Zum Seitenanfang ^](#group_membership)