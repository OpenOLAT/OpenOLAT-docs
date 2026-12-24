# Anonyme Gäste und externe Benutzer:innen {: #guests_and_externals}

Nicht jede Person, die OpenOlat nutzen soll, hat ein eigenes Konto. Neben den registrierten Benutzer:innen kennt OpenOlat dafür zwei weitere [Benutzertypen](../../manual_user/basic_concepts/User_Types.de.md):

* **Gäste** öffnen OpenOlat anonym, ohne Konto, und nutzen nur die Angebote, die für Gäste freigegeben sind.
* **Externe Benutzer:innen** erhalten per E-Mail eine Einladung in einen bestimmten Kurs, eine Gruppe, ein Portfolio oder ein Projekt. Hat die Person noch kein Konto, entsteht es mit der Einladung. Ein solches Konto gilt 180 Tage ab dem Tag der Einladung und wird danach inaktiv. Eine neue Einladung setzt einen neuen "Kontoablauf". Hat die Person schon ein Konto mit derselben E-Mail-Adresse, nutzt die Einladung dieses Konto.

Hier legen Sie fest, ob und für welche Bereiche OpenOlat diese Zugänge erlaubt. Die Einstellungen finden Sie mit der Rolle Systemadministrator:in in der System-Administration unter:<br>
`Administration > Login > Anonyme und externe Benutzer:innen`

Über der Ansicht stehen zwei Schaltflächen nebeneinander, die Segmente "Anonyme:r Benutzer:in (Gast)" und "Externe Benutzer:innen". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter.

## Anonyme Gäste [:octicons-tag-16:{ title="ab Release 10.2 (OO-1362)" }](https://track.frentix.com/issue/OO-1362) {: #guests}

Im Segment "Anonyme:r Benutzer:in (Gast)" entscheiden Sie, auf welchen Wegen Gäste OpenOlat ohne Konto betreten und ob sie suchen dürfen. Gäste kommen auf zwei Wegen herein: über den Button "Gastzugang" auf der Login-Seite und über den Link "Externer Link - Gast" eines Kurses. Jeder Weg hat sein eigenes Häkchen. Welche Kurse Gäste öffnen, legt jeder Kurs mit seinem Angebot fest, siehe [Gastzugang](../../manual_user/basic_concepts/guest_access.de.md).

![Drei Häkchen entscheiden, ob Gäste sich auf der Login-Seite anmelden, Kurslinks öffnen und die Volltextsuche nutzen](assets/login_anonymous_external_user_tab1_v3_de.png){ class="shadow lightbox" title="Segment Anonyme:r Benutzer:in (Gast) im Menü Login · 2026.12.18" }

#### Gastlogin auf Login-Seite {: #guest_login}

Mit diesem Häkchen zeigt die Login-Seite den Button "Gastzugang". Darüber melden sich Gäste ohne Konto an.

#### Links für Gast {: #guest_links}

Ein Kurs mit dem Angebot "Gastzugang" zeigt im Kasten "Angebot für Gäste" den Link "Externer Link - Gast". Mit diesem Häkchen öffnet dieser Link den veröffentlichten Kurs direkt für Gäste, auch ohne den Button auf der Login-Seite.

#### Volltextsuche für Gast {: #guest_search}

Mit diesem Häkchen durchsuchen Gäste systemweit die Kurse, die für sie freigegeben sind.

[Zum Seitenanfang ^](#guests_and_externals)

---


## Externe Benutzer:innen [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-5208)" }](https://track.frentix.com/issue/OO-5208) {: #externals}

!!! info "frentix-Kund:innen"

    Die Gültigkeit von 180 Tagen für das Konto externer Benutzer:innen ist Teil der Serverkonfiguration. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Im Segment "Externe Benutzer:innen" schalten Sie die Einladung für jeden Bereich einzeln ein: Kurs, Gruppen, Portfolio und Projekt. Für Kurse und Gruppen legen Sie zusätzlich fest, wann Kursbesitzer:innen und Gruppenbetreuer:innen mit der Rolle Autor:in selbst einladen. Dieses Segment öffnet auch der Link "Login > Anonyme und externe Benutzer:innen" im [Modul Kurs](Modules_Course.de.md#course_related_configuration) unter `Administration > Module > Kurs`.

![Einladungen sind für Kurs, Gruppen, Portfolio und Projekt einzeln erlaubt, Kurs und Gruppen haben zusätzlich Felder zu Rolle und Autorenrecht](assets/login_anonymous_external_user_tab2_v3_de.png){ class="shadow lightbox" title="Segment Externe Benutzer:innen im Menü Login · 2026.12.18" }

!!! tip "Tipp"

    Eine Liste aller externen Benutzer:innen aus allen Bereichen finden Sie unter `Benutzerverwaltung > Kontotypen > Externe Konten`, siehe [Kontosuche](../usermanagement/Search_Users.de.md#account-types).

### Kurs

Externe Benutzer:innen nehmen an einem Kurs teil, sobald jemand sie in der [Mitgliederverwaltung](../../manual_user/learningresources/Members_management.de.md#add_members_manually) des Kurses mit "Externe Mitglieder einladen" einlädt. Hier legen Sie fest, ob Einladungen in Kurse erlaubt sind und wann Kursbesitzer:innen selbst einladen.

#### Einladung externe Benutzer:innen {: #course_invitation}

Mit diesem Häkchen sind Einladungen in Kurse erlaubt. Erst dann erscheinen die beiden folgenden Felder.

#### Rolle kann einladen {: #course_role_invite}

Sobald Einladungen in Kurse erlaubt sind, laden Administrator:innen und Lernressourcenverwalter:innen externe Benutzer:innen in die Kurse ihrer Organisation ein. Das Recht gehört zu diesen beiden Rollen, das Häkchen bei "Lernressourcenverwalter:in" ändert daran nichts.

#### Besitzer:in mit Autorenrecht kann einladen {: #course_owner_invite}

Hier legen Sie fest, wann Kursbesitzer:innen mit der Rolle Autor:in selbst einladen:<br>
**Für alle Kurse aktiviert**: in jedem Kurs, den sie besitzen.<br>
**Muss pro Kurs aktiviert werden**: nur in Kursen, in denen eine Administrator:in oder Lernressourcenverwalter:in vorher die Option "Einladung externer Benutzer:innen für Kursbesitzer:innen mit Autorenrecht aktivieren" einschaltet. Sie steht unter `Kurs > Administration > Einstellungen > Optionen`, siehe [Kurseinstellungen - Tab Optionen](../../manual_user/learningresources/Course_Settings_Options.de.md).

### Gruppen

Externe Benutzer:innen werden Mitglied einer Gruppe, sobald jemand sie im Tab "Mitglieder" der [Gruppenadministration](../../manual_user/groups/Group_Administration/index.de.md#members) mit "Externe Mitglieder einladen" einlädt. Hier legen Sie fest, ob Einladungen in Gruppen erlaubt sind und wann Gruppenbetreuer:innen selbst einladen.

#### Einladung externe Benutzer:innen {: #group_invitation}

Mit diesem Häkchen sind Einladungen in Gruppen erlaubt. Erst dann erscheinen die beiden folgenden Felder.

#### Rolle kann einladen {: #group_role_invite}

Sobald Einladungen in Gruppen erlaubt sind, laden Administrator:innen und Gruppenverwalter:innen externe Benutzer:innen in Gruppen ein. Das Recht gehört zu diesen beiden Rollen, das Häkchen bei "Gruppenverwalter:in" ändert daran nichts.

#### Betreuer:in mit Autorenrecht kann einladen {: #group_coach_invite}

Hier legen Sie fest, wann Gruppenbetreuer:innen mit der Rolle Autor:in selbst einladen:<br>
**Für alle Gruppen aktivieren**: in jeder Gruppe, die sie betreuen.<br>
**Muss pro Gruppe aktiviert werden**: nur in Gruppen, in denen eine Administrator:in oder Gruppenverwalter:in vorher die Option "Einladung externer Benutzer:innen für Gruppenbetreuer:innen mit Autor:innen-Rolle aktivieren" einschaltet. Sie steht unter `Gruppen > "Gruppenname" > Administration > Optionen`, siehe [Gruppenadministration](../../manual_user/groups/Group_Administration/index.de.md#options).

### Portfolio [:octicons-tag-16:{ title="ab Release 11.2.3 (OO-2549)" }](https://track.frentix.com/issue/OO-2549)

#### Einladung externe Benutzer:innen {: #portfolio_invitation}

Mit diesem Häkchen sind Einladungen im Bereich "Portfolio" erlaubt. Eine Mappe, also die Sammlung, in der eine Person ihre Portfolioarbeit ordnet, lässt sich dann mit "Einladung hinzufügen" für externe Personen freigeben, siehe [Rollen zuweisen](../../manual_user/basic_concepts/Assign_Roles.de.md#role_assignment_invitee).

### Projekt

#### Einladung externe Benutzer:innen {: #project_invitation}

Mit diesem Häkchen sind Einladungen in Projekte erlaubt. Externe Personen kommen dann über "Externe Mitglieder einladen" in der [Mitgliederverwaltung des Projekts](../../manual_user/area_modules/Project_Member_Management.de.md) dazu.

[Zum Seitenanfang ^](#guests_and_externals)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Rollen und Rechte: Benutzertypen >](../../manual_user/basic_concepts/User_Types.de.md)<br>
[Rollen und Rechte: Gastzugang >](../../manual_user/basic_concepts/guest_access.de.md)<br>
[Modul Kurs >](Modules_Course.de.md)<br>
[Kontosuche >](../usermanagement/Search_Users.de.md)<br>
[Mitgliederverwaltung >](../../manual_user/learningresources/Members_management.de.md)<br>
[Kurseinstellungen - Tab Optionen >](../../manual_user/learningresources/Course_Settings_Options.de.md)<br>
[Gruppenadministration >](../../manual_user/groups/Group_Administration/index.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../../manual_user/basic_concepts/Assign_Roles.de.md)<br>
[Projekte: Mitgliederverwaltung >](../../manual_user/area_modules/Project_Member_Management.de.md)

**Weiterführend**<br>
[Login: Übersicht >](Login/index.de.md)<br>
[Selbstregistration >](Login_Self-Registration.de.md)

[Zum Seitenanfang ^](#guests_and_externals)
