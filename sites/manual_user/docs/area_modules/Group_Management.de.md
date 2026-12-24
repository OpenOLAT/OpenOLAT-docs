# Gruppenverwaltung {: #group_management}

Im Menü Gruppen finden Sie alle Gruppen, in denen Sie Betreuer:in oder Teilnehmer:in sind, und die Gruppen, denen Sie beitreten können. Sie öffnen es mit einem Klick auf "Gruppen" in der Hauptnavigation.

![Tabs Favoriten, Meine Gruppen, Inaktive Gruppen, Veröffentlichte Gruppen und Suche, dazu der Button Gruppe erstellen](assets/group_management_menu_participants_v1_de.png){ class="shadow lightbox" title="Menü Gruppen in der Hauptnavigation" }


Über die Tabs lassen Sie sich Ihre Gruppen, Ihre favorisierten Gruppen, Ihre inaktiven Gruppen und alle veröffentlichten Gruppen anzeigen oder suchen gezielt nach einer Gruppe. Mit dem Button "Gruppe erstellen" legen Sie eine neue Gruppe an, sofern Sie Gruppen erstellen dürfen, siehe [Wer kann eine Gruppe erstellen?](../groups/Create_Groups.de.md#found_a_group)

* **Favoriten**: Hier finden Sie die Gruppen, die Sie als Favorit gekennzeichnet haben.

* **Meine Gruppen**: Hier finden Sie alle aktiven Gruppen, in denen Sie Mitglied sind, egal in welcher Rolle.

* **Inaktive Gruppen**: Hier finden Sie Ihre Gruppen mit dem Status "Inaktiv". Eine inaktive Gruppe ist nur noch lesbar: Die Mitglieder sehen sie weiterhin, können in ihren Werkzeugen aber nichts mehr ändern. Inaktiv wird eine Gruppe, wenn eine Betreuer:in sie inaktiviert oder wenn der [Gruppen-Lebenszyklus](../../manual_admin/administration/Automatic_Group_Lifecycle.de.md) sie nach einer bestimmten Zeit ohne Aktivität inaktiviert. Den Gruppen-Lebenszyklus und seine Fristen richten Systemadministrator:innen in der System-Administration ein.

* **Veröffentlichte Gruppen**: Alle Gruppen, die mit einem Angebot veröffentlicht wurden, können hier eingesehen und ausgewählt werden. Die Tabelle gewährt eine Übersicht über die Anzahl freier Plätze, die Art des Angebots und, soweit festgelegt, die Buchungskosten. Gruppen können direkt aus der Tabelle heraus mit einem Klick auf die Links "Beitreten" oder "Warteliste eintragen" belegt werden. Ein Angebot richten die Betreuer:innen einer Gruppe in der Gruppenadministration ein, siehe [Tab Freigabe](../groups/Share/index.de.md#booking).

* **Suche**: Hier können Sie gezielt nach einer bestimmten Gruppe suchen.

## Werkzeuge zum Verwalten

Eine einzelne Gruppe öffnen Sie in jeder Liste mit einem Klick auf ihren Namen.

Sollen mehrere Gruppen gemeinsam bearbeitet werden, können in der ersten Spalte die betreffenden Checkboxen ausgewählt werden. Durch Klick auf die Checkbox in der Titelzeile werden alle Gruppen an- bzw. abgewählt. Dadurch erscheinen Buttons zur gemeinsamen Bearbeitung direkt über der Liste.

![Zwei ausgewählte Gruppen und darüber die Buttons Duplizieren, Zusammenführen, Konten verwalten, Konfigurieren, E-Mail versenden, Inaktivieren und Löschen](assets/group_management_my_groups_v2_de.png){ class="shadow lightbox" title="Tab Meine Gruppen im Menü Gruppen · 2026.12.07" }

Nach Auswahl einer oder mehrerer Gruppen können Sie folgende Aktionen ausführen:

* **Duplizieren**: Das Duplizieren von Gruppen erspart Ihnen die einzelne manuelle Konfiguration der [Gruppenwerkzeuge](../groups/Using_Group_Tools.de.md), wenn diese in allen Gruppen identisch sein sollen.
* **Zusammenführen**: Ausgewählte Gruppen werden zu einer Gruppe zusammengeführt, nachdem Sie im folgenden Dialog die Zielgruppe ausgewählt haben. Die Mitglieder der übrigen Gruppen kommen in die Zielgruppe, die übrigen Gruppen werden gelöscht. Dazu müssen mindestens 2 Gruppen ausgewählt werden.
* **Konten verwalten**: Sie entfernen Mitglieder aus den ausgewählten Gruppen, fügen Benutzer:innen als Betreuer:innen oder Teilnehmer:innen hinzu oder setzen sie auf die Warteliste.
* **Konfigurieren**: Legen Sie für die ausgewählten Gruppen fest, welche Werkzeuge in der Gruppe verwendet werden. In einem nächsten Schritt können Sie die Gruppen noch mit Kursen verbinden. Die Mitglieder einer verbundenen Gruppe sind damit auch Mitglieder des Kurses.
* **E-Mail versenden**: Versenden Sie E-Mails auf diese Weise an mehrere Gruppen gleichzeitig.
* **Inaktivieren**: Die Gruppe erhält den Status "Inaktiv" und ist nur noch lesbar. Diesen Schritt führt auch der Gruppen-Lebenszyklus aus, wenn eine Gruppe länger nicht benutzt wird.
* **Löschen**: Die Gruppe erhält den Status "Gelöscht". Gruppenverwalter:innen finden sie im Segment "Gruppenverwaltung" unter "III. Gelöschte Gruppen". Dort können sie die Gruppe reaktivieren oder unwiderruflich löschen, oder der Gruppen-Lebenszyklus löscht sie nach seiner Frist unwiderruflich. Ist die Gruppe mit einem Kurs verbunden, wird nur die Gruppe gelöscht, nicht der Kurs.

!!! info "Wichtig"

    Die Aktionen wirken nur auf die ausgewählten Gruppen, in denen Sie Betreuer:in sind. Eine ausgewählte Gruppe, in der Sie nur Teilnehmer:in sind, lässt OpenOlat aus. Die Buttons "Duplizieren", "Zusammenführen", "Inaktivieren" und "Löschen" erscheinen zudem nur, wenn Sie Gruppen erstellen dürfen.

---

## Gruppenverwaltung für Gruppenverwalter:innen

Haben Sie die Rolle Gruppenverwalter:in oder Administrator:in, stehen im Menü Gruppen oben zwei Schaltflächen nebeneinander, die Segmente "Gruppen" und "Gruppenverwaltung". Das aktive Segment ist hervorgehoben, ein Klick auf das andere wechselt die Ansicht darunter. Die Rolle Gruppenverwalter:in gilt organisationsweit und wird in der Benutzerverwaltung vergeben, siehe [Rollen zuweisen](../basic_concepts/Assign_Roles.de.md).

Die drei Pfeile oben im Segment "Gruppenverwaltung" zeigen die drei Schritte des Gruppen-Lebenszyklus: aktive, inaktive und gelöschte Gruppen. Jeder Pfeil nennt die eingestellte Methode und die Frist bis zum nächsten Schritt. Die Methode ist automatisch oder manuell, mit oder ohne Reaktionsfrist. Die Reaktionsfrist sind die Tage zwischen der Warnung per E-Mail und dem Schritt. Tabs wie "Länger ohne Aktivität" oder "Zu inaktivieren" grenzen die Liste darunter weiter ein.

![Die drei Schritte des Gruppen-Lebenszyklus, Aktive, Inaktive und Gelöschte Gruppen, je mit Methode und Frist](assets/group_management_menu2_groupmanager_v2_de.png){ class="shadow lightbox" title="Segment Gruppenverwaltung im Menü Gruppen · 2026.12.07" }

Hier sehen Gruppenverwalter:innen zusätzlich alle Gruppen des Systems, veröffentlichte wie nicht veröffentlichte, und können diese Gruppen im selben Umfang verwalten, wie Gruppenbetreuer:innen ihre eigenen Gruppen.

Gruppenverwalter:innen können zudem Gruppen ohne Mitglieder und ohne verbundenen Kurs finden und löschen. Auch können sie die Schritte des Gruppen-Lebenszyklus von Hand starten, etwa die Inaktivierung oder die Löschung, und inaktive oder gelöschte Gruppen reaktivieren. Mehr Informationen finden Sie auf der Seite [Automatischer Gruppen-Lebenszyklus](../../manual_admin/administration/Automatic_Group_Lifecycle.de.md) im Administrationshandbuch.

Darüber hinaus können Gruppenverwalter:innen auch die Quota, also den maximalen Speicherplatz, des Werkzeugs "Ordner" einer Gruppe ändern, sofern das Werkzeug in der Gruppe eingeschaltet ist:<br>
`Gruppe > Ordner > Menü mit den drei Punkten > "Quota bearbeiten"`

![Eintrag Quota bearbeiten im Menü mit den drei Punkten der Ordner-Toolbar](assets/Grupppe_Ordner_Gruppenbetreuer.png){ class="shadow lightbox" title="Werkzeug Ordner einer Gruppe" }

[Zum Seitenanfang ^](#group_management)

---


## Weiterführende Informationen {: #further_information}

[Gruppen erstellen >](../groups/Create_Groups.de.md)<br>
[Automatischer Gruppen-Lebenszyklus >](../../manual_admin/administration/Automatic_Group_Lifecycle.de.md)<br>
[Gruppenadministration >](../groups/Group_Administration/index.de.md)<br>
[Gruppe freigeben >](../groups/Share/index.de.md)<br>
[Gruppenwerkzeuge >](../groups/Using_Group_Tools.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../basic_concepts/Assign_Roles.de.md)<br>
[Lebenszyklen: Übersicht >](../../manual_admin/administration/Life_cycles_-_Administration/index.de.md)

[Zum Seitenanfang ^](#group_management)
